"""Anvil export for Java 1.21.1. Coordinates stay in metres in the visitor's world."""
import os,math,time,sys,zlib,io,json,struct,collections,random
from pathlib import Path
import numpy as np
import nbtlib as n
from functools import lru_cache
import concurrent.futures as cf
from struct import pack
from PIL import Image,ImageDraw,ImageFont
from nbtlib import Compound as C, String as S, Int as I, Float as F, Double as D, Long as L, Byte as B, IntArray as IA, List
X0,Z0,Y0=896,1472,15
base=63
version=3955
out=Path('work/Tsinghua')
def read():
 global meta,vol,palette,listing,statelist
 meta=json.loads(Path('work/model.json').read_text(encoding='utf8'))
 if os.environ.get('QH_FURNISHED')=='1':
    vol=np.load('work/furniture_volume.npy',mmap_mode='r')
    palette=json.loads(Path('work/furniture_palette.json').read_text(encoding='utf8'))
 else:
    vol=np.load('work/volume.npy',mmap_mode='r')
    palette=meta['palette']
 listing=[block(s) for s in palette]
 statelist=[payload(v) for v in listing]
def block(s):
 name,_,p=s.partition('[')
 t=C({'Name':S(name if ':' in name else 'minecraft:'+name)})
 if p:t['Properties']=C({k:S(v) for k,v in [prop.split('=') for prop in p.strip(']').split(',')]})
 return t
def payload(v):
 a=io.BytesIO();v.write(a);return a.getvalue()
def savefile(target,data):
 target.parent.mkdir(exist_ok=True,parents=True)
 f=n.File(data,gzipped=True);f.save(str(target))
def rawstr(s):
 d=s.encode();return pack('>H',len(d))+d
def tag(t,key):return bytes([t])+rawstr(key)
def txt(k,s):return tag(8,k)+rawstr(s)
def sub(k,v):return tag(10,k)+v+b'\0'
def integer(k,v):return tag(3,k)+pack('>i',int(v))
def longnum(k,v):return tag(4,k)+pack('>q',int(v))
def ar(k,v,bits):
 # Mojang's simple bit storage: packed within each 64-bit word, no cross-word indices.
 w=64//bits
 l=len(v)
 a=np.zeros((math.ceil(l/w),w),'u8')
 a.ravel()[:l]=v
 a<<=shifts(bits)
 return tag(12,k)+pack('>i',len(a))+a.sum(1,dtype=np.uint64).astype('>u8').tobytes()
@lru_cache(None)
def shifts(bits):return np.arange(64//bits,dtype='u8')*bits
def taglist(k,l,typ=10):return tag(9,k)+bytes([typ])+pack('>i',len(l))+b''.join(l)
def field(b):return bytes([int(b)&255])
def biomes(bio):
 return sub('biomes',taglist('palette',[rawstr('minecraft:'+bio)],8))
def prefix(y):return tag(1,'Y')+field(y)
def sect0(y,t='stone',biome='plains'):
 return prefix(y)+biomes(biome)+sub('block_states',taglist('palette',[payload(block(t))]))+b'\0'
def sect(y,blocks,bio='plains'):
 data=blocks.flatten()
 # Compact palette by marking only states used by this section.
 cnt=np.bincount(data,minlength=len(palette))
 ids=np.flatnonzero(cnt)
 data0=taglist('palette',[statelist[i] for i in ids])
 if len(ids)>1:
    mp=np.empty(len(palette),'u2')
    mp[ids]=np.arange(len(ids),dtype=np.uint16)
    data0+=ar('data',mp[data],max(4,(len(ids)-1).bit_length()))
 return prefix(y)+biomes(bio)+sub('block_states',data0)+b'\0'
def prepare():
 global lows,skymap,common,airsec,nonmotion,noleaf,fluidic
 bed=np.full((16,16,16),palette.index('stone'),dtype=np.uint16)
 bed[0]=palette.index('bedrock')
 lows=sect(-4,bed)+b''.join(sect0(y,'stone') for y in range(-3,3))
 airsec=[sect0(y,'air') for y in range(10,20)]
 common=integer('DataVersion',version)+integer('yPos',-4)+txt('Status','minecraft:full')+longnum('LastUpdate',0)+longnum('InhabitedTime',0)+tag(1,'isLightOn')+b'\0'
 common+=taglist('block_ticks',[])+taglist('fluid_ticks',[])+taglist('block_entities',[])+taglist('PostProcessing',[bytes([2])+pack('>i',0)]*24,9)+sub('structures',sub('starts',b'')+sub('References',b''))
 nonmotion=np.array([s.split('[')[0] in ['air','tall_grass','short_grass','light','poppy','cornflower','dandelion','blue_orchid','azure_bluet','red_tulip','pink_tulip','allium','pink_petals','peony','lilac','rose_bush','fern','large_fern','vine','lily_pad','torch','sugar_cane','dead_bush','red_mushroom','brown_mushroom','oxeye_daisy','flowering_azalea','azalea','white_tulip','orange_tulip','lily_of_the_valley'] for s in palette])
 noleaf=np.array(['leaves' in s for s in palette])
 fluidic=np.array([s=='water' for s in palette])
def heightmaps(a):
 # +64 for the bottom of the height range, then one above the highest included block.
 first=(a!=0)&(a!=palette.index('light[level=14]') if 'light[level=14]' in palette else True)
 def highest(mask):return (112+48+64-np.argmax(mask[::-1],axis=0)).astype('u2')
 h=highest(first)
 hm=highest(~nonmotion[a])
 ocean=highest(~(nonmotion|fluidic)[a])
 under=highest(~(nonmotion|noleaf)[a])
 return sub('Heightmaps',b''.join(ar(k,v.ravel(),9) for k,v in [('WORLD_SURFACE',h),('MOTION_BLOCKING',hm),('MOTION_BLOCKING_NO_LEAVES',under),('OCEAN_FLOOR',ocean)]))
def chunk(x,z,t):
 parts=[]
 for j in range(7):
    s=t[j*16:j*16+16]
    if not s.max():parts.append(sect0(j+3,'air'));continue
    parts.append(sect(j+3,s))
 nbt=b'\x0a\0\0'+common+integer('xPos',x)+integer('zPos',z)+tag(9,'sections')+b'\x0a'+pack('>i',24)+lows+b''.join(parts)+b''.join(airsec)+heightmaps(t)+b'\0'
 return zlib.compress(nbt,3)
def region(path,rx,rz,records):
 data=bytearray(8192);stamp=pack('>I',int(time.time()));num=0
 for cx,cz,chunk in records:
    offset=((cx%32)+32*(cz%32))*4
    size=len(chunk)+5
    span=(size+4095)//4096
    if span>255:raise ValueError('Anvil record too large')
    data[offset:offset+4]=pack('>I',len(data)//4096*256+span)
    data[4096+offset:4100+offset]=stamp
    data+=pack('>IB',len(chunk)+1,2)+chunk+bytes(span*4096-size)
    num+=1
 if num:
    p=path/f'r.{rx}.{rz}.mca'
    p.write_bytes(data)
 return num
def export_region(args):
 rx,rz,folder=args
 x1=max(32*rx,-X0//16);z1=max(32*rz,-Z0//16)
 x2=min(32*rx+32,(vol.shape[2]-X0)//16);z2=min(32*rz+32,(vol.shape[1]-Z0)//16)
 def records():
    for z in range(z1,z2):
        a=vol[:,z*16+Z0:z*16+Z0+16,x1*16+X0:x2*16+X0].copy()
        for x in range(x1,x2):yield x,z,chunk(x,z,a[:,:,(x-x1)*16:(x-x1+1)*16])
 return region(folder,rx,rz,records())
def worker():read();prepare()
def writeblocks(path):
 folder=path/'region';folder.mkdir(exist_ok=True,parents=True)
 grid=[(x,z,folder) for z in range((-Z0)//512,(vol.shape[1]-Z0-1)//512+1) for x in range((-X0)//512,(vol.shape[2]-X0-1)//512+1)]
 count=0
 with cf.ProcessPoolExecutor(6,initializer=worker) as pool:
    for j,k in enumerate(pool.map(export_region,grid)):
        count+=k
        if j%6==5:print('Anvil',j+1,'of',len(grid),'regions,',count,'chunks',flush=True)
 print('Terrain:',len(grid),'regions',count,'chunks')
def floats(*v):return List[F](F(el) for el in v)
def writeentities(path):
 folder=path/'entities';folder.mkdir(exist_ok=True,parents=True)
 rng=random.Random(19110429)
 bins=collections.defaultdict(lambda:collections.defaultdict(list))
 def make(x,y,z,typ,scale,angle=0):
    pos=List[D]([D(x),D(base+y),D(z)])
    rot=floats(0.,0.,0.,1.)
    transform=C(dict(left_rotation=rot,right_rotation=rot,translation=floats(0.,0.,0.),scale=floats(*scale)))
    uuid=[rng.randint(-(2**31),2**31-1) for _ in range(4)]
    t=C(dict(id=S('minecraft:'+typ+'_display'),UUID=IA(uuid),Pos=pos,Rotation=floats(angle,0),Motion=List[D]([D(0)]*3),transformation=transform,billboard=S('fixed'),view_range=F(1.6),NoGravity=B(1),Invulnerable=B(1),Silent=B(1),width=F(0),height=F(0),shadow_radius=F(0),shadow_strength=F(0)))
    cx=math.floor(x/16);cz=math.floor(z/16)
    bins[cx//32,cz//32][cx,cz].append(t)
    return t
 for x1,y1,z1,x2,y2,z2,i in meta.get('details',[]):
    t=make(x1,y1,z1,'block',(x2-x1,y2-y1,z2-z1))
    t['block_state']=listing[i]
 for pos,size,quat,i in meta.get('oriented',[]):
    t=make(*pos,'block',size)
    t['transformation']['left_rotation']=floats(*quat)
    t['block_state']=listing[i]
    t['view_range']=F(5)
 for x,y,z,s,scale,face,color,bg,kind in meta['labels']:
    angle={'south':0,'north':180,'east':-90,'west':90}.get(face,face)
    t=make(x,y,z,'text',(scale,scale,scale),angle)
    t['text']=S(json.dumps({'text':s,'color':color,'font':{'seal':'qinghua:calligraphy','ink':'qinghua:inscription'}.get(kind,'minecraft:default')},ensure_ascii=False))
    if kind in ('ink','seal'):t['view_range']=F(3.2)
    t['line_width']=I(800);t['alignment']=S('center');t['background']=I(bg);t['text_opacity']=B(-1)
    t['shadow']=B(0);t['see_through']=B(0);t['default_background']=B(0)
    t['brightness']=C(dict(block=I(11 if kind=='seal' else 9),sky=I(15)))
 for (rx,rz),chunks in bins.items():
    def records():
        for (x,z),ents in chunks.items():
            v=C(dict(DataVersion=I(version),Position=IA([x,z]),Entities=List[C](ents)))
            yield x,z,zlib.compress(b'\x0a\0\0'+payload(v),4)
    region(folder,rx,rz,records())
 print('Entities:',len(meta['details'])+len(meta.get('oriented',[])),'architectural elements,',len(meta['labels']),'captions')
def dimnoise(settings,bio):
 return C(dict(type=S('minecraft:'+settings),generator=C(dict(type=S('minecraft:noise'),settings=S('minecraft:'+bio),biome_source=C(dict(type=S('minecraft:the_end'))) if bio=='end' else C(dict(type=S('minecraft:multi_noise'),preset=S('minecraft:nether')))))))
def level(path):
 layers=List[C]([C(dict(height=I(h),block=S('minecraft:'+s))) for h,s in [(1,'bedrock'),(122,'stone'),(4,'dirt'),(1,'grass_block')]])
 surface=C(dict(biome=S('minecraft:plains'),layers=layers,lakes=B(0),features=B(0),structure_overrides=List[S]([])))
 over=C(dict(type=S('minecraft:overworld'),generator=C(dict(type=S('minecraft:flat'),settings=surface))))
 dims=C({'minecraft:overworld':over,'minecraft:the_nether':dimnoise('the_nether','nether'),'minecraft:the_end':dimnoise('the_end','end')})
 wgs=C(dict(seed=L(19110429),generate_features=B(0),bonus_chest=B(0),dimensions=dims))
 rules=C({k:S(v) for k,v in dict(doDaylightCycle='false',doWeatherCycle='false',keepInventory='true',doFireTick='false',doMobSpawning='false',doMobLoot='false',mobGriefing='false',doTraderSpawning='false',doPatrolSpawning='false',doInsomnia='false',doVinesSpread='false',randomTickSpeed='0',spawnRadius='0',sendCommandFeedback='false',commandBlockOutput='false',fallDamage='false',doTileDrops='false').items()})
 data=C(dict(DataVersion=I(version),version=I(19133),Version=C(dict(Id=I(version),Name=S('1.21.1'),Series=S('main'),Snapshot=B(0))),LevelName=S('清华园 · Tsinghua University'),LastPlayed=L(int(time.time()*1000)),GameType=I(1),hardcore=B(0),allowCommands=B(1),Difficulty=B(0),DifficultyLocked=B(0),initialized=B(1),Time=L(3000),DayTime=L(3000),clearWeatherTime=I(0),rainTime=I(0),raining=B(0),thunderTime=I(0),thundering=B(0),SpawnX=I(0),SpawnY=I(64),SpawnZ=I(16),SpawnAngle=F(180),DragonFight=C(dict(NeedsStateScanning=B(1),DragonKilled=B(0),PreviouslyKilled=B(0))),GameRules=rules,WorldGenSettings=wgs,DataPacks=C(dict(Enabled=List[S]([S('vanilla'),S('file/Qinghua')]),Disabled=List[S]([]))),enabled_features=List[S]([S('minecraft:vanilla')])))
 savefile(path/'level.dat',C(dict(Data=data)))
def export():
 start=time.time()
 read();prepare()
 out.mkdir(exist_ok=True,parents=True)
 if 'terrain' in sys.argv or len(sys.argv)==1:writeblocks(out)
 if 'entities' in sys.argv or len(sys.argv)==1:writeentities(out)
 if 'meta' in sys.argv or len(sys.argv)==1:
    from visitor import create_guide
    create_guide(out,meta,vol)
    level(out)
 print('Export seconds',round(time.time()-start,2))
if __name__=='__main__':export()
