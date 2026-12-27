package org.tsinghuamap.lift;

import java.util.ArrayList;
import java.util.List;
import net.fabricmc.api.ClientModInitializer;
import net.fabricmc.fabric.api.client.event.lifecycle.v1.ClientTickEvents;
import net.minecraft.client.MinecraftClient;
import net.minecraft.client.gui.DrawContext;
import net.minecraft.client.gui.screen.ingame.GenericContainerScreen;
import net.minecraft.entity.player.PlayerInventory;
import net.minecraft.item.Items;
import net.minecraft.screen.GenericContainerScreenHandler;
import net.minecraft.screen.slot.SlotActionType;
import net.minecraft.text.Text;

/** Optional passenger panel. Server-only installations keep the standard container screen. */
public final class LiftPanel implements ClientModInitializer {
    @Override public void onInitializeClient() {
        ClientTickEvents.END_CLIENT_TICK.register(client->{
            if (client.player==null||client.currentScreen==null||
                    client.currentScreen.getClass()!=GenericContainerScreen.class)return;
            var previous=(GenericContainerScreen)client.currentScreen;
            var menu=previous.getScreenHandler();
            if(menu.getInventory().size()!=27)return;
            var cancel=menu.getSlot(22).getStack();
            if(!cancel.isOf(Items.BARRIER)||!cancel.getName().getString().equals("关 闭 / Close"))return;
            client.setScreen(new CarScreen(menu,client.player.getInventory(),previous.getTitle()));
        });
    }

    public static final class CarScreen extends GenericContainerScreen {
        private final List<Integer> buttons=new ArrayList<>();
        private final String[] captions=new String[18];
        private final String location;
        private String here="";
        private int columns,rows,hover=-1;
        private boolean sent;
        public CarScreen(GenericContainerScreenHandler container,PlayerInventory inventory,Text title){
            super(container,inventory,title);
            location=title.getString().split("   ·   ")[0];
            for(int i=0;i<18;i++){
                var stack=container.getSlot(i).getStack();
                if(stack.isOf(Items.GRAY_STAINED_GLASS_PANE))continue;
                captions[i]=stack.getName().getString().split(" ")[0];
                if(stack.isOf(Items.GOLD_BLOCK))here=captions[i];
                buttons.add(i);
            }
            columns=buttons.size()<=4?2:buttons.size()<=9?3:4;
            rows=(buttons.size()+columns-1)/columns;
        }
        private int step(){return Math.min(39,Math.max(22,(height-101)/Math.max(1,rows)));}
        private int cardY(){return (height-(step()*rows+96))/2;}
        private int cardWidth(){return 214;}
        private int cardX(){return (width-cardWidth())/2;}
        private int xFor(int i){return width/2+((2*(i%columns)+1-columns)*43)/2;}
        private int yFor(int i){return cardY()+66+(rows-1-i/columns)*step()+step()/2;}
        private void disc(DrawContext ctx,int x,int y,int radius,int color){
            for(int h=-radius;h<=radius;h++){
                int d=(int)Math.sqrt(radius*radius-h*h);
                ctx.fill(x-d,y+h,x+d+1,y+h+1,color);
            }
        }
        private int hit(double x,double y){
            for(int i=0;i<buttons.size();i++)
                if(Math.hypot(x-xFor(i),y-yFor(i))<Math.min(17,step()/2))return i;
            if(Math.abs(x-width/2.0)<61 && Math.abs(y-cardY()-step()*rows-82)<10)return 22;
            return -1;
        }
        @Override public void render(DrawContext ctx,int mx,int my,float delta){
            int x=cardX(),y=cardY(),w=cardWidth(),h=step()*rows+96;
            hover=hit(mx,my);
            ctx.fill(0,0,width,height,0x79221A21);
            ctx.fill(x-4,y-3,x+w+5,y+h+5,0xAA161519);
            ctx.fill(x,y,x+w,y+h,0xffc7c9c9);
            ctx.fill(x+2,y+2,x+w-2,y+h-2,0xffbabbbb);
            ctx.fill(x+4,y+4,x+w-4,y+h-4,0xffdcdedd);
            ctx.fill(x+9,y+9,x+w-9,y+56,0xff242427);
            ctx.fill(x+10,y+10,x+w-10,y+11,0xff453b41);
            String banner=location.length()>13?location.substring(0,13):location;
            ctx.drawText(textRenderer,banner,x+18,y+19,0xfffcf9e9,false);
            ctx.drawText(textRenderer,"TSINGHUA   /   LIFT",x+18,y+37,0xffaeabad,false);
            ctx.drawCenteredTextWithShadow(textRenderer,here,x+w-34,y+27,0xffffc570);
            int r=Math.min(15,step()/2-2);
            for(int j=0;j<buttons.size();j++){
                int px=xFor(j),py=yFor(j),i=buttons.get(j);
                boolean current=here.equals(captions[i]);
                disc(ctx,px,py+1,r+1,0xff79767a);
                disc(ctx,px,py,r,current?0xffefb054:hover==j?0xff67d6e0:0xfff2f3f3);
                disc(ctx,px,py,r-2,hover==j?0xff2a454c:0xff292c31);
                ctx.drawCenteredTextWithShadow(textRenderer,captions[i],px,py-4,current?0xffffcb76:hover==j?0xffb9ffff:0xfff3f4f5);
            }
            String footer=hover>=0&&hover<18?"前往  "+captions[buttons.get(hover)]+"   ·   Select":"返回   /   ESC";
            ctx.drawText(textRenderer,footer,width/2-textRenderer.getWidth(footer)/2,y+h-18,hover==22?0xff772f40:0xff373337,false);
        }
        @Override public boolean mouseClicked(double x,double y,int b){
            if(b!=0||sent||client==null||client.interactionManager==null)return true;
            int j=hit(x,y);if(j<0)return true;
            sent=true;
            client.interactionManager.clickSlot(getScreenHandler().syncId,j==22?22:buttons.get(j),0,SlotActionType.PICKUP,client.player);
            return true;
        }
        @Override public boolean mouseReleased(double x,double y,int b){return true;}
        @Override public boolean mouseDragged(double x,double y,int b,double dx,double dy){return true;}
        @Override public boolean keyPressed(int key,int scancode,int modifiers){
            if(key==256||key==69)close();
            return true;
        }
    }
}
