"""Camera views from the exported Anvil files, using a custom schematic palette."""
import json,sys,math,os,re,subprocess,zipfile
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import numpy as np
from functools import lru_cache
meta=json.loads(Path('work/model.json').read_text(encoding='utf8'))
pal=meta['palette']
assets=zipfile.ZipFile('work/Tsinghua/resources.zip')
clrs={
'stone':'8c8b88','grass_block':'81af52','dirt':'87705a','coarse_dirt':'92765a','water':'25708b','lily_pad':'53853b','gravel':'998f82','terracotta':'b27054','clay':'949da1','sugar_cane':'8eb641',
'bricks':'a45845','brick':'a45845','stone_brick':'99958c','stone_bricks':'99958c','polished_granite':'ba8172','granite':'ae7c70','white_terracotta':'dec4ad','light_gray_terracotta':'a38b7c','gray_terracotta':'524644','red_terracotta':'ad4e38','pink_terracotta':'bd705f','cyan_terracotta':'627a7f','blue_terracotta':'53658d','green_terracotta':'6c9143','orange_terracotta':'cf7548','smooth_sandstone':'e8d6ae','chiseled_sandstone':'ddc599','polished_andesite':'999999','andesite':'a09f9b','smooth_stone':'c0beba','polished_diorite':'d0cec8','diorite':'d2d1cc','polished_blackstone':'403c40','polished_blackstone_brick':'464450','deepslate_bricks':'524e4d','deepslate_tiles':'424450','deepslate_tile':'424450','polished_deepslate':'535863',
'iron_block':'dddedb','quartz_pillar':'f6f1e4','quartz_block':'f6f2e8','smooth_quartz':'f3f0e6','quartz':'f2efe7','chiseled_quartz_block':'eee9da','gold_block':'f0bd5c','iron_bars':'757372','chain':'42444b','daylight_detector':'4a5260','lantern':'ffbf61','sea_lantern':'fffadb','ochre_froglight':'fff4be','dark_prismarine':'32554e',
'light_blue_stained_glass':'689bb3','gray_stained_glass':'485561','black_stained_glass':'304153','light_gray_stained_glass':'576472','cyan_stained_glass':'437988','white_stained_glass':'ccdee3','glass':'9eb0bf','oak_planks':'be925d','dark_oak_planks':'674329','spruce_planks':'8b5e3e','warped_planks':'276d71',
'oak_leaves':'508231','mangrove_leaves':'638831','birch_leaves':'82a34b','dark_oak_leaves':'486f2f','spruce_leaves':'2e6444','azalea_leaves':'679734','flowering_azalea_leaves':'91a052','cherry_leaves':'ebabbd','moss_block':'6a923e','oak_log':'62442e','dark_oak_log':'4e3929','spruce_log':'463628','birch_log':'e3dac9','cherry_log':'603f3a','stripped_mangrove_log':'822f28',
'white':'ebe8df','yellow':'ecb72b','blue':'34528f','orange':'e58024','red':'b32f29','black':'222026','lime':'8cbb48','light_gray':'adaeb1','gray':'4e535a','green':'577434','brown':'644330','light_blue':'48a1cb','cyan':'26868e','pink':'ee98a1','exposed':'af7252','purple':'7e4285','purple_concrete':'65378d','waxed_weathered_copper':'829585','waxed_oxidized_cut_copper':'4c6662','oxidized':'3d9988','weathered':'669b81','oak':'b98d59','dark_oak':'603e2a','mangrove':'8b402d','birch':'ddc491','spruce':'936941','crimson':'8e3141','warped':'366f71','azalea':'609437','cornflower':'617ae0','dandelion':'efc248','poppy':'df352f','short_grass':'73a93a','fern':'548f36','bookshelf':'a57e47','tuff':'787872'}
def color(s):
 if s in clrs:return clrs[s]
 for k in sorted(clrs,key=len,reverse=True):
    if k in s:return clrs[k]
 return '968780'
def col(s):return tuple(bytes.fromhex(s.lstrip('#')))
mats=[None]*len(pal)
@lru_cache(None)
def add(c,k):
 mats.append((col(c),k,[]));return len(mats)-1
def solid(box,axis=0,angle=0,pivot=(.5,.5,.5),mid=-1):return [*box,*pivot,axis,angle,mid]
def yawpoint(p,a):
 x,y,z=p
 for _ in range(a):x,z=1-z,x
 return x,y,z
def parts(name,state):
 v=json.loads(assets.read(f'assets/minecraft/blockstates/{name}.json'))['variants']
 for k,value in v.items():
    if all(state.get(t.split('=')[0],'bottom')==t.split('=')[1] for t in k.split(',')):break
 e=json.loads(assets.read('assets/qinghua/models/'+value['model'].split(':')[1]+'.json'))
 res=[];yaw=value.get('y',0)//90
 for el in e['elements']:
    a=yawpoint(np.array(el['from'])/16,yaw);c=yawpoint(np.array(el['to'])/16,yaw)
    low=np.minimum(a,c);hi=np.maximum(a,c)
    rot=el.get('rotation');axis=0;angle=0;pivot=(0,0,0)
    if rot:
        axis=1 if yaw%2==0 else 3;angle=rot['angle']*(1 if yaw<2 else -1)
        pivot=yawpoint(np.array(rot['origin'])/16,yaw)
    t=e['textures'][el['faces']['up']['texture'][1:]]
    t=t.split('/')[-1];shade=color(t);kind=0
    tiles={'claytiles':'505963','bluetiles':'617b96','greentiles':'439e88','bricktiles':'a74b36','greyclay':'90887b'}
    if t in tiles:shade=tiles[t];kind=12
    if 'log' in t:kind=8
    res.append(solid([*low,*hi],axis,angle,pivot,add(shade,kind)))
 return res
def create(i,s):
 name,_,t=s.partition('[');st=dict(z.split('=') for z in t.strip(']').split(',') if z)
 k=0;c=color(name);pieces=[];f=st.get('facing','south')
 def cube(*xyz,shade=None):
    pieces.append(solid(xyz,mid=add(shade,0) if shade else -1))
 if 'glass' in name:k=2
 if name=='light':cube(.49,.49,.49,.50,.50,.50)
 if 'log' in name or 'wood' in name:k=8
 if name=='water':
    k=3;cube(0,0,0,1,.94,1)
 if 'leaves' in name:k=5
 if name in ['grass_block','moss_block']:k=4
 if 'lantern' in name or 'froglight' in name:k=9
 if name in ('brick_slab','bricks','brick_stairs'):k=1
 if name in ('stone_bricks','deepslate_bricks','deepslate_tiles','stone_brick_slab'):k=6
 if name.endswith('_slab'):
    y=.5 if st.get('type')=='top' else 0;cube(0,y,0,1,y+.5,1)
 if name.endswith('stairs') or name.endswith('fence_gate'):
    if f'assets/minecraft/blockstates/{name}.json' in assets.namelist():
        pieces=parts(name,st)
    else:
        h=.5 if st.get('half')=='top' else 0
        cube(0,h,0,1,h+.5,1)
        cube(.5 if f=='east' else 0,.5-h,.5 if f=='south' else 0,.5 if f=='west' else 1,1-h,.5 if f=='north' else 1)
 if name.endswith('door'):
    if 'trap' in name and st.get('open')!='true':
        h=.8 if st.get('half')=='top' else 0;cube(0,h,0,1,h+.2,1)
    elif (f in ['north','south']) !=(st.get('open')=='true'):cube(0,0,.43,1,1,.57)
    else:cube(.43,0,0,.57,1,1)
 if name.endswith('wall') or name.endswith('fence') or name.endswith('bars') or name.endswith('pane') or name=='chain':
    r=.06 if name.endswith('bars') or name.endswith('pane') else .25 if name.endswith('wall') else .04 if name=='chain' else .14
    sideX=st.get('east','false')!='false' or st.get('west','false')!='false'
    sideZ=st.get('north','false')!='false' or st.get('south','false')!='false'
    cube(0 if sideX else .5-r,0,0 if sideZ else .5-r,1 if sideX else .5+r,1,1 if sideZ else .5+r)
 if name=='lantern':
    v=.35 if 'hanging=true' in s else .08
    cube(.29,v,.29,.71,v+.53,.71);cube(.23,v+.49,.23,.77,v+.59,.77,shade='493a2b')
 if name.startswith('potted'):
    cube(.3,0,.3,.7,.32,.7,shade='a9563d');cube(.35,.32,.35,.65,.76,.65,shade='e34268' if 'tulip' in name else '598034')
 if name in ('short_grass','fern','cornflower','oxeye_daisy','dandelion','poppy','allium','lily_of_the_valley','azure_bluet') or name.endswith('tulip'):
    k=7
    if name not in ('short_grass','fern'):
        cube(.45,0,.45,.55,.52,.55,shade='71a444');cube(.32,.45,.31,.65,.78,.68)
        c={'azure_bluet':'f7f8e9','allium':'bd9ed4','oxeye_daisy':'fff2db','lily_of_the_valley':'faf7ea'}.get(name,c)
    else:cube(.25,0,.24,.78,.45,.75)
 if name in ('lily_pad','daylight_detector') or 'carpet' in name or 'pressure_plate' in name:cube(0,0,0,1,.075 if name!='daylight_detector' else .37,1)
 mats[i]=(col(c),k,pieces)
def make():
 for i,s in enumerate(pal):create(i,s)
 labels=[];off=0
 fonts=[ImageFont.truetype(k,48) for k in ['C:/Windows/Fonts/msyhbd.ttc','data/fonts/MaShanZheng-Regular.ttf','data/fonts/ZCOOLXiaoWei-Regular.ttf','data/fonts/LXGWWenKai-Regular.ttf']]
 with open('work/glyphs.raw','wb') as raw:
    for x,y,z,text,scale,f,cc,bg,kind in meta['labels']:
        font=fonts[3 if kind in ('seal','ink') and any(c in text for c in '園學勝華·') else {'seal':1,'ink':2}.get(kind,0)]
        w=max(8,math.ceil(font.getlength(text))+4);h=58
        im=Image.new('L',(w,h));ImageDraw.Draw(im).text((w/2,h/2),text,fill=255,font=font,anchor='mm')
        a={'south':0,'north':180,'east':-90,'west':90}.get(f,f)
        raw.write(im.tobytes())
        labels.append([x,y,z,a,w*scale/209,h*scale/209,w,h,add(cc,11),off]);off+=w*h
 with open('work/shape.txt','w',encoding='ascii') as o:
    print(len(mats),file=o)
    for rgb,k,v in mats:
        print(*rgb,k,len(v),file=o)
        for seg in v:print(*seg,file=o)
    print(len(meta['details']),file=o)
    for d in meta['details']:print(*d,file=o)
    print(len(labels),file=o)
    for item in labels:print(*item,file=o)
    from scipy.spatial.transform import Rotation
    print(len(meta.get('oriented',[])),file=o)
    for p,sz,q,i in meta.get('oriented',[]):print(*p,*sz,*Rotation.from_quat(q).as_matrix().T.ravel(),i,file=o)
 np.save('work/rgb.npy',np.uint8([m[0] for m in mats[:len(pal)]]))
def run(shots):
 make()
 Path('work/shots.txt').write_text(shots,encoding='ascii')
 subprocess.run(['work/view.exe'],check=True)
 for line in shots.splitlines():
    if not line.strip():continue
    k=line.split()[0];p=Path('work/'+k+'.ppm')
    im=Image.open(p);im.save('work/'+k+'.jpg',quality=96,subsampling=0)
if __name__=='__main__':run(Path('work/cameras.txt').read_text(encoding='ascii'))
