package org.tsinghuamap.lift;

import net.fabricmc.api.ModInitializer;
import net.fabricmc.fabric.api.event.lifecycle.v1.ServerLifecycleEvents;
import net.fabricmc.fabric.api.event.lifecycle.v1.ServerTickEvents;
import net.minecraft.block.Block;
import net.minecraft.block.BlockState;
import net.minecraft.block.Blocks;
import net.minecraft.component.DataComponentTypes;
import net.minecraft.entity.Entity;
import net.minecraft.entity.EntityType;
import net.minecraft.entity.decoration.ArmorStandEntity;
import net.minecraft.entity.decoration.DisplayEntity.BlockDisplayEntity;
import net.minecraft.entity.player.PlayerEntity;
import net.minecraft.inventory.SimpleInventory;
import net.minecraft.item.ItemStack;
import net.minecraft.item.Items;
import net.minecraft.nbt.NbtCompound;
import net.minecraft.nbt.NbtFloat;
import net.minecraft.nbt.NbtList;
import net.minecraft.network.packet.s2c.play.EntityPositionS2CPacket;
import net.minecraft.screen.GenericContainerScreenHandler;
import net.minecraft.screen.ScreenHandlerType;
import net.minecraft.screen.SimpleNamedScreenHandlerFactory;
import net.minecraft.screen.slot.SlotActionType;
import net.minecraft.server.MinecraftServer;
import net.minecraft.server.network.ServerPlayerEntity;
import net.minecraft.server.world.ServerWorld;
import net.minecraft.sound.SoundCategory;
import net.minecraft.sound.SoundEvents;
import net.minecraft.text.Text;
import net.minecraft.util.Formatting;
import net.minecraft.util.Identifier;
import net.minecraft.util.WorldSavePath;
import net.minecraft.util.math.BlockPos;
import net.minecraft.util.math.Box;
import net.minecraft.util.math.Vec3d;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;

import java.io.*;
import java.nio.charset.StandardCharsets;
import java.nio.file.*;
import java.util.*;

/** Integrated-server lift controller. All coordinates come from the public campus export. */
public final class CampusLifts implements ModInitializer {
    private static final Logger LOG = LoggerFactory.getLogger("TsinghuaLifts");
    private static final String OUR_ENTITY = "tsinghua_cabin_v1";
    private static final String MANAGED = "qh_modride";
    private static final Map<Long, Shaft> SHAFTS = new HashMap<>();
    private static final Map<UUID, Shaft> OCCUPANTS = new HashMap<>();
    private static final Map<Shaft, Ride> CARS = new LinkedHashMap<>();
    private static final Queue<Request> PENDING = new ArrayDeque<>();
    private static MinecraftServer campus;
    private static Path history;
    private static long key(int x, int z) { return ((long)x << 32) ^ (z & 0xffffffffL); }
    private static final Identifier SIGNATURE = Identifier.of("qinghua","lift/installed");

    record Shaft(String key, String name, int x, int z, String face, int[] stops, String[] names) {
        int index(int y) {
            for (int i=0; i<stops.length; i++) if (stops[i]==y) return i;
            return -1;
        }
        int low() {return stops[0]-1;}
        int high() {return stops[stops.length-1]+1;}
        int dx() {return "east".equals(face)?1:"west".equals(face)?-1:0;}
        int dz() {return "south".equals(face)?1:"north".equals(face)?-1:0;}
        float yaw() {return dx()==1?-90:dx()==-1?90:dz()==1?0:180;}
        BlockPos pos(int y) {return new BlockPos(x,y,z);}
        boolean contains(ServerPlayerEntity p) {
            return p.getBlockX()==x && p.getBlockZ()==z && p.getY()>low()-.1 && p.getY()<high()+.25;
        }
        int level(ServerPlayerEntity p) {
            if (!contains(p)) return -1;
            int y=(int)Math.round(p.getY());
            return Math.abs(p.getY()-y)<.26 ? index(y) : -1;
        }
        Path journal() {return history.resolve(key+".txt");}
    }
    private record Request(Shaft shaft, ServerPlayerEntity player, int from, int to) {}

    private static void registry(String file) {
        SHAFTS.clear();
        try (var stream=Objects.requireNonNull(CampusLifts.class.getResourceAsStream(file));
             var input=new BufferedReader(new InputStreamReader(stream,StandardCharsets.UTF_8))) {
            for (String line;(line=input.readLine())!=null;) {
                if(line.isBlank())continue;
                String[] f=line.split("\t");
                var stops=Arrays.stream(f[5].split(",")).mapToInt(Integer::parseInt).toArray();
                var shaft=new Shaft(f[0],f[1],Integer.parseInt(f[2]),Integer.parseInt(f[3]),f[4],stops,f[6].split(","));
                if(!shaft.key.matches("[a-z0-9_]+")||stops.length<2||stops.length>18||shaft.names.length!=stops.length)
                    throw new IOException("Invalid shaft record");
                for(int i=1;i<stops.length;i++) if(stops[i]<stops[i-1]+3)throw new IOException("Overlapping stops "+shaft.key);
                if(SHAFTS.put(key(shaft.x,shaft.z),shaft)!=null) throw new IOException("Duplicate shaft position");
            }
        } catch(IOException e){throw new IllegalStateException("Cannot read lift catalogue",e);}
    }
    @Override public void onInitialize() {
        registry("/shafts.tsv");
        ServerLifecycleEvents.SERVER_STARTED.register(CampusLifts::start);
        ServerLifecycleEvents.SERVER_STOPPING.register(CampusLifts::end);
        ServerTickEvents.START_SERVER_TICK.register(CampusLifts::detect);
        ServerTickEvents.END_SERVER_TICK.register(CampusLifts::move);
        LOG.info("Campus lifts ready: {} shafts. Other worlds remain unchanged.",SHAFTS.size());
    }
    private static void start(MinecraftServer server) {
        if(server.getCommandFunctionManager().getFunction(SIGNATURE).isEmpty())return;
        boolean extended=server.getCommandFunctionManager().getFunction(Identifier.of("qinghua","classrooms")).isPresent();
        boolean seats=server.getCommandFunctionManager().getFunction(Identifier.of("qinghua","seats")).isPresent();
        registry(seats?"/shafts.tsv":extended?"/shafts-v11.tsv":"/shafts-v1.tsv");
        history=server.getSavePath(WorldSavePath.ROOT).resolve("data").resolve("tsinghua_lifts");
        try {
            Files.createDirectories(history);
            for(Shaft s:SHAFTS.values()) if(Files.isRegularFile(s.journal()))restoreSaved(server.getOverworld(),s);
            campus=server;
            LOG.info("Lift controller active in Tsinghua University. {} shafts",SHAFTS.size());
        } catch(Exception e){LOG.error("Could not prepare lift restoration. Using the map controls.",e);}
    }
    private static void end(MinecraftServer server) {
        if(campus!=server)return;
        for(var car:CARS.values())try{car.finish(true);}catch(Exception ex){LOG.error("Deferred car restoration",ex);}
        CARS.clear();OCCUPANTS.clear();PENDING.clear();campus=null;history=null;
    }
    private static void detect(MinecraftServer server) {
        if(server!=campus)return;
        var world=server.getOverworld();
        var keep=new HashMap<UUID,Shaft>();
        for(var p:world.getPlayers()) {
            var s=SHAFTS.get(key(p.getBlockX(),p.getBlockZ()));
            if(s==null||!s.contains(p)||p.isSpectator()||!p.isAlive())continue;
            p.addCommandTag(MANAGED);
            if(CARS.containsKey(s)){keep.put(p.getUuid(),s);continue;}
            int i=s.level(p);
            if(i<0||!world.getBlockState(s.pos(s.stops[i]-1)).isOf(Blocks.GOLD_BLOCK))continue;
            if(p.hasVehicle())continue;
            keep.put(p.getUuid(),s);
            if(OCCUPANTS.get(p.getUuid())==s)continue;
            if(p.currentScreenHandler!=p.playerScreenHandler){keep.remove(p.getUuid());continue;}
            p.openHandledScreen(new SimpleNamedScreenHandlerFactory(
              (id,inventory,who)->new Panel(id,p,s,i),Text.literal(s.name+"   ·   "+s.names[i])));
            p.playSoundToPlayer(SoundEvents.BLOCK_AMETHYST_BLOCK_CHIME,SoundCategory.BLOCKS,.43f,1.25f);
        }
        OCCUPANTS.clear();OCCUPANTS.putAll(keep);
    }
    private static void move(MinecraftServer server) {
        if(server!=campus)return;
        while(!PENDING.isEmpty()){
            Request q=PENDING.remove();
            ServerPlayerEntity p=q.player;Shaft s=q.shaft;
            if(p.isRemoved()||!p.isAlive()||p.hasVehicle()||p.getServerWorld()!=server.getOverworld()||s.level(p)!=q.from)continue;
            p.closeHandledScreen();
            if(q.from==q.to)continue;
            if(CARS.containsKey(s)||server.getOverworld().getPlayers().stream().anyMatch(a->a!=p&&!a.isSpectator()&&s.contains(a))){
                p.sendMessage(Text.literal("请稍候，轿厢正在使用。 · Lift occupied"),true);continue;
            }
            var ride=new Ride(q);
            try {
                if(ride.board())CARS.put(s,ride);
                else p.sendMessage(Text.literal("井内有变化，已保留原方块。 · Shaft unavailable"),false);
            }catch(Exception e){
                LOG.warn("Boarding aborted at {}",s.key,e);
                ride.finish(true);
                p.sendMessage(Text.literal("电梯暂不可用 · Lift unavailable"),true);
            }
        }
        for(var it=CARS.values().iterator();it.hasNext();){
            var ride=it.next();
            try{
                if(ride.step())continue;
                ride.finish(false);
            }catch(Exception e){
                LOG.warn("Returning car to nearest landing",e);
                try{ride.finish(true);}catch(Exception restoreError){LOG.error("Recovery saved for next load",restoreError);}
            }
            it.remove();
        }
    }
    /** Vanilla inventory rendering, read-only. No items are ever moved to player slots. */
    private static final class Panel extends GenericContainerScreenHandler {
        final ServerPlayerEntity owner;final Shaft s;final int current;
        boolean submitted=false;
        Panel(int id,ServerPlayerEntity player,Shaft shaft,int i) {
            super(ScreenHandlerType.GENERIC_9X3,id,player.getInventory(),new SimpleInventory(27),3);
            this.owner=player;s=shaft;current=i;
            for(int k=0;k<27;k++){
                boolean isFloor=k<s.stops.length,here=k==i;
                var item=new ItemStack(here?Items.GOLD_BLOCK:isFloor?(s.stops[k]<64?Items.WARPED_PLANKS:Items.QUARTZ_BLOCK):
                    k==22?Items.BARRIER:Items.GRAY_STAINED_GLASS_PANE);
                String cap=here?s.names[k]+"  ·  当前层 / Here":isFloor?s.names[k]+"  ·  "+
                  (k>i?"↑ 上行 / Up":"↓ 下行 / Down"):k==22?"关 闭 / Close":" ";
                if(isFloor)item.setCount(k+1);
                item.set(DataComponentTypes.CUSTOM_NAME,Text.literal(cap).formatted(here?Formatting.GOLD:
                    isFloor?Formatting.AQUA:Formatting.GRAY));
                getInventory().setStack(k,item);
            }
        }
        @Override public boolean canUse(PlayerEntity p){return p==owner&&s.level(owner)==current&&!submitted;}
        @Override public ItemStack quickMove(PlayerEntity p,int slot){return ItemStack.EMPTY;}
        @Override public void onSlotClick(int slot,int button,SlotActionType action,PlayerEntity who){
            if(who!=owner||submitted)return;
            if(action==SlotActionType.PICKUP && (slot==22||slot>=0&&slot<s.stops.length)){
                submitted=true;
                PENDING.add(new Request(s,owner,current,slot==22?current:slot));
            }
            syncState();
        }
    }

    private static char encode(BlockState b) {
        if(b.isAir())return '.';
        if(b.isOf(Blocks.IRON_BLOCK))return 'i';
        if(b.isOf(Blocks.GOLD_BLOCK))return 'g';
        if(b.isOf(Blocks.SEA_LANTERN))return 'l';
        return '?';
    }
    private static BlockState decode(char c) {
        return (switch(c){case 'g'->Blocks.GOLD_BLOCK;case 'i'->Blocks.IRON_BLOCK;
            case 'l'->Blocks.SEA_LANTERN;default->Blocks.AIR;}).getDefaultState();
    }
    private static String scan(ServerWorld w,Shaft s){
        var builder=new StringBuilder();
        for(int y=s.low();y<=s.high();y++)builder.append(encode(w.getBlockState(s.pos(y))));
        return builder.toString();
    }
    private static boolean valid(Shaft s,String col){
        if(col.length()!=s.high()-s.low()+1||!col.matches("[.igl]+"))return false;
        for(int h:s.stops)
            if(!col.startsWith("g..",h-1-s.low()))return false;
        return true;
    }
    private static void restore(ServerWorld w,Shaft s,String col) {
        if(!valid(s,col))return;
        for(int y=s.low()+1;y<=s.high();y++){
            var pos=s.pos(y); char c=col.charAt(y-s.low());
            if(c!='.'&&w.getBlockState(pos).isAir())w.setBlockState(pos,decode(c),Block.NOTIFY_LISTENERS);
        }
    }
    private static void restoreSaved(ServerWorld w,Shaft s)throws IOException{
        String data=Files.readString(s.journal(),StandardCharsets.US_ASCII).trim();
        if(!valid(s,data))return;
        w.getChunk(s.x>>4,s.z>>4);
        String now=scan(w,s);
        if(now.charAt(0)!='g'||now.contains("?"))return;
        for(int j=0;j<now.length();j++)if(now.charAt(j)!='.'&&now.charAt(j)!=data.charAt(j))return;
        restore(w,s,data);
        for(Entity e:w.getOtherEntities(null,new Box(s.x-2,s.low()-2,s.z-2,s.x+3,s.high()+4,s.z+3),
                ent->ent.getCommandTags().contains(OUR_ENTITY)&&ent.getCommandTags().contains("qh_"+s.key))){
            e.discard();
        }
        Files.deleteIfExists(s.journal());
    }

    private record Part(BlockDisplayEntity shape,double x,double y,double z,int slide) {}
    private static NbtList triple(float x,float y,float z) {
        NbtList tuple=new NbtList();tuple.add(NbtFloat.of(x));tuple.add(NbtFloat.of(y));tuple.add(NbtFloat.of(z));return tuple;
    }
    private static NbtList quaternion(){
        var quat=triple(0,0,0);quat.add(NbtFloat.of(1));return quat;
    }

    private static final class Ride {
        final Shaft s;
        final ServerPlayerEntity p;
        final ServerWorld w;
        final int start,end,ticks;
        final List<Part> parts=new ArrayList<>();
        String saved="";
        int age;
        double pos,seatOffset;
        boolean finished;
        ArmorStandEntity seat;
        static final int WAIT=11;
        Ride(Request q) {
            s=q.shaft;p=q.player;w=p.getServerWorld();start=s.stops[q.from];end=s.stops[q.to];
            ticks=23+(int)(Math.abs(end-start)*5.6);
            pos=start;
        }
        void setup(Entity e){
            e.addCommandTag(OUR_ENTITY);e.addCommandTag("qh_"+s.key);
            e.setNoGravity(true);e.setInvulnerable(true);e.setSilent(true);
        }
        /** Block displays are lightweight car surfaces. The server moves their common pivot and the passenger seat. */
        void part(String material,float u,float y,float f,float width,float height,float depth,int slide){
            double x=s.x+.5+s.dz()*u+s.dx()*f;
            double z=s.z+.5-s.dx()*u+s.dz()*f;
            float sx=s.dx()==0?width:depth,sz=s.dx()==0?depth:width;
            var e=new BlockDisplayEntity(EntityType.BLOCK_DISPLAY,w);
            var data=e.writeNbt(new NbtCompound());
            var block=new NbtCompound();block.putString("Name","minecraft:"+material);
            data.put("block_state",block);
            var transform=new NbtCompound();
            transform.put("translation",triple(0,0,0));transform.put("scale",triple(sx,height,sz));
            transform.put("left_rotation",quaternion());transform.put("right_rotation",quaternion());
            data.put("transformation",transform);data.putInt("teleport_duration",1);data.putFloat("view_range",1.5f);
            var bright=new NbtCompound();bright.putInt("sky",13);bright.putInt("block",14);
            data.put("brightness",bright);e.readNbt(data);setup(e);
            x-=sx*.5;z-=sz*.5;e.setPosition(x,start+y,z);
            if(!w.spawnEntity(e))throw new IllegalStateException("Display unavailable");
            parts.add(new Part(e,x,y,z,slide));
        }
        boolean board() throws IOException{
            saved=scan(w,s);
            if(!valid(s,saved))return false;
            // Crash recovery stores a single column of approved block kinds, never player data.
            var tmp=history.resolve(s.key+".tmp");
            Files.writeString(tmp,saved,StandardCharsets.US_ASCII);
            Files.move(tmp,s.journal(),StandardCopyOption.REPLACE_EXISTING);
            seat=new ArmorStandEntity(w,s.x+.5,start+.04,s.z+.5);
            var tag=seat.writeNbt(new NbtCompound());
            tag.putBoolean("Marker",true);tag.putBoolean("Invisible",true);
            tag.putBoolean("NoBasePlate",true);tag.putBoolean("Small",true);
            seat.readNbt(tag);setup(seat);
            if(!w.spawnEntity(seat))throw new IllegalStateException("Seat unavailable");
            p.setVelocity(Vec3d.ZERO);
            p.networkHandler.requestTeleport(s.x+.5,start+.01,s.z+.5,s.yaw(),4f);
            if(!p.startRiding(seat,true))throw new IllegalStateException("Could not board");
            seatOffset=start+.06-seat.getPassengerRidingPos(p).y+p.getVehicleAttachmentPos(seat).y;
            for(int y=s.low()+1;y<=s.high();y++){
                BlockPos b=s.pos(y);
                if(!w.getBlockState(b).isAir())w.setBlockState(b,Blocks.AIR.getDefaultState(),Block.NOTIFY_LISTENERS);
            }
            part("gold_block",0,-.10f,0,.996f,.11f,.996f,0);
            part("smooth_quartz",0,2.10f,0,.98f,.11f,.99f,0);
            part("sea_lantern",0,2.067f,0,.70f,.04f,.29f,0);
            part("polished_deepslate",0,.02f,-.47f,.95f,2.08f,.052f,0);
            part("stripped_oak_log",0,.07f,-.432f,.85f,.89f,.025f,0);
            for(int j:new int[]{-1,1}){
                part("smooth_stone",j*.476f,.02f,0,.04f,2.08f,.93f,0);
                part("gold_block",j*.435f,.86f,0,.036f,.043f,.80f,0);
                part("iron_block",j*.245f,.01f,.492f,.49f,.61f,.046f,j);
                part("light_blue_stained_glass",j*.245f,.62f,.492f,.49f,1.34f,.032f,j);
                part("iron_block",j*.245f,1.96f,.492f,.49f,.135f,.046f,j);
                part("polished_deepslate",j*.008f,.03f,.458f,.015f,2.05f,.016f,j);
            }
            update(start,1.0);
            p.playSoundToPlayer(SoundEvents.BLOCK_IRON_DOOR_CLOSE,SoundCategory.BLOCKS,.46f,.83f);
            return true;
        }
        private void update(double h,double open){
            seat.setPosition(s.x+.5,h+.04+seatOffset,s.z+.5);
            p.fallDistance=0;p.setVelocity(Vec3d.ZERO);
            if((age&1)==0)p.networkHandler.sendPacket(new EntityPositionS2CPacket(seat));
            for(Part a:parts){
                double shift=.498*a.slide*open;
                a.shape.setPosition(a.x+s.dz()*shift,h+a.y,a.z-s.dx()*shift);
                if((age&1)==0)p.networkHandler.sendPacket(new EntityPositionS2CPacket(a.shape));
            }
        }
        private int closest(){
            int j=0;
            for(int k=1;k<s.stops.length;k++)if(Math.abs(pos-s.stops[k])<Math.abs(pos-s.stops[j]))j=k;
            return j;
        }
        boolean step(){
            if(p.isDisconnected()||!p.isAlive()||p.getServerWorld()!=w||p.getVehicle()!=seat||!seat.isAlive()){
                finish(true);return false;
            }
            age++;
            if(age>ticks+WAIT*2)return false;
            double f=Math.clamp((double)(age-WAIT)/ticks,0,1);
            // Constant cruising velocity, with a five-tick parabolic start and stop.
            double ramp=Math.min(.27,10.0/ticks);
            double t=f<ramp?f*f/(2*ramp):f>1-ramp?(1-ramp)-(1-f)*(1-f)/(2*ramp):f-ramp/2;
            pos=start+(end-start)*t/(1-ramp);
            double door=Math.max(0,Math.max(1.-(double)age/WAIT,(double)(age-WAIT-ticks)/WAIT));
            update(pos,door);
            if(age%4==1){
                int n=(int)(10*f);
                p.sendMessage(Text.literal(s.name+"   "+s.names[closest()]+"  "+(end>start?"↑  ":"↓  ")+
                    "▰".repeat(n)+"▱".repeat(10-n)+"   "+s.names[s.index(end)]).formatted(Formatting.GOLD),true);
            }
            if(age==ticks+WAIT)p.playSoundToPlayer(SoundEvents.BLOCK_NOTE_BLOCK_CHIME.value(),SoundCategory.BLOCKS,.76f,1.15f);
            if(age==ticks+WAIT+3)p.playSoundToPlayer(SoundEvents.BLOCK_IRON_DOOR_OPEN,SoundCategory.BLOCKS,.40f,.90f);
            return true;
        }
        void finish(boolean interrupted) {
            if(finished)return;
            int h=interrupted?s.stops[closest()]:end;
            if(seat!=null&&!seat.isRemoved())seat.setPosition(s.x+.5,h+.04+seatOffset,s.z+.5);
            if(p.getVehicle()==seat&&seat!=null)p.stopRiding();
            for(var part:parts)part.shape.discard();
            if(seat!=null)seat.discard();
            restore(w,s,saved);
            if(!p.isRemoved()&&p.getServerWorld()==w&&p.isAlive()&&
                Math.abs(p.getX()-s.x-.5)<3&&Math.abs(p.getZ()-s.z-.5)<3) {
                p.fallDistance=0;p.setVelocity(Vec3d.ZERO);
                p.networkHandler.requestTeleport(s.x+.5,h+.01,s.z+.5,s.yaw(),0);
                p.sendMessage(Text.literal(s.name+"   ·   "+s.names[s.index(h)]+(interrupted?"   停靠":"   到达  /  Arrived"))
                    .formatted(Formatting.AQUA),true);
                OCCUPANTS.put(p.getUuid(),s);
            }
            finished=true;
            try {
                if(scan(w,s).equals(saved))Files.deleteIfExists(s.journal());
            } catch(IOException e){LOG.warn("Restore entry retained for {}",s.key);}
        }
    }
}
