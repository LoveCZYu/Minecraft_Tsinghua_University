"""Read actual topmost blocks to produce a shaded, north-oriented visitor map."""
from PIL import Image,ImageDraw,ImageFont
import numpy as np,cv2,json,math,csv,collections
from pathlib import Path
from geo import *
from room_names import LG_NAMES
work=Path('work');photos=Path('previews')
d=json.loads((work/'model.json').read_text(encoding='utf8'))
routes=json.loads(Path('data/routes.json').read_text(encoding='utf8'))
top,mt=np.load('work/top.npy')
rgb=np.load('work/rgb.npy')
p=d['palette']
v=np.load('work/reopened.npy',mmap_mode='r')
off=np.int32([896,1472]);top=top.astype('f')
def tint(arr):
 return np.uint8([(*bytes.fromhex(s),) for s in arr])
def mapimage():
 colors=rgb.astype('f')
 for i,s in enumerate(p):
    key=s.split('[')[0]
    v=colors[i]
    if key in ('water','lily_pad'):v=[66,151,167] if key=='water' else [121,168,103]
    elif key=='grass_block':v=[176,199,138]
    elif key in ('short_grass','fern','tall_grass','moss_block','mossy_cobblestone_stairs'):v=[155,183,118]
    elif 'leaves' in s:v=.77*np.array(v)+np.array([23,43,32])
    elif key in ['gray_concrete','stone','andesite','polished_andesite']:v=[148,142,140] if key=='gray_concrete' else [171,163,154]
    elif 'blackstone_brick_stairs' in s or 'deepslate_tile' in s:v=[86,91,97]
    elif key in ('red_nether_brick_stairs','brick_slab','bricks'):v=[184,104,78]
    elif key in ('mud_brick_stairs',):v=[137,132,125]
    elif key in ('blackstone_stairs',):v=[109,131,149]
    elif key in ['smooth_stone','smooth_stone_slab']:v=[207,204,194]
    elif key.endswith('glass') and 'pane' not in key:v=[100,146,167]
    elif 'trodden' in key:v=[133,131,134]
    colors[i]=v
 im=colors[mt]
 # Low-angle shadows cast towards the east-northeast, with subtle ambient occlusion.
 h=top.copy();s=top.copy()
 for i in range(1,50):
    dy=-round(i*.5)
    s=np.maximum(s,np.roll(h,(dy,i),axis=(0,1))-i*1.05)
 shadow=np.clip((s-h)*.52,0,1)
 shadow=cv2.GaussianBlur(shadow,(3,3),.56)
 light=1.046-.215*shadow
 for sigma,power in [(1.3,.12),(3,.10),(9,.051)]:
    avg=cv2.GaussianBlur(h,(0,0),sigma)
    light+=np.clip((h-avg)*power/(sigma*.7),-.077,.035)
 light+=np.clip((h-np.roll(h,1,axis=1))*.06,-.08,.08)+np.clip((h-np.roll(h,-1,axis=0))*.04,-.06,.06)
 a=im*light[:,:,None]*[1.045,1.,.945]
 a+=np.array([0,4,14])[None,None,:]*shadow[:,:,None]
 final=Image.fromarray(a.clip(0,255).astype('u1'))
 final.save(photos/'campus.webp',quality=95,method=5)
 final.resize((680,800),Image.Resampling.LANCZOS).save(work/'atlas.jpg',quality=94)
def useful_entry(f):
 if f['entry']:
    x,z,side=f['entry'];dx,dz=dict(south=(0,1),north=(0,-1),east=(1,0),west=(-1,0))[side]
 else:x,z,dx,dz=f['x'],f['z'],0,1
 # Step away from the wall until a camera and player fit.
 best=(1e9,(int(x),int(top[z+1472,x+896])+64,int(z),180,-5))
 for s in range(3,23):
    for u in [0,-2,2,-5,5]:
        xx=int(x+s*dx+u*dz);zz=int(z+s*dz+u*dx)
        if not (3<xx+896<2173 and 3<zz+1472<2557):continue
        col=v[:,zz+1472,xx+896]
        if col[16] or col[17] or col[18] or p[col[15]].split('[')[0] in ('air','water','lily_pad','iron_bars'):continue
        score=abs(s-10)+abs(u)+min(11,float(top[zz+1472,xx+896]))*.33
        if score<best[0]:best=(score,(xx,64,zz,round(math.degrees(math.atan2(xx-x,z-zz))),-13))
 return list(best[1])
def scalepts():
 ledger={k['i']:k for k in json.loads(Path('work/ledger.json').read_text(encoding='utf8'))}
 import catalog as C
 rooms=json.loads(Path('data/rooms.json').read_text(encoding='utf8'))
 sites=[];allrefs=[];dists=[];slices=[]
 for idx,(title,pts) in enumerate(routes):
    for j,(name,x,y,z,angle,pitch) in enumerate(pts):
        sites.append(dict(t=name,x=x,z=z,c=[x,y,z,angle,pitch],v=f'v{idx:02d}{j}',a=title,h=None,inside=True))
 polygons=[];reg={f.id:f for f in buildings}
 for f in d['info']:
    g=reg[f['id']]
    xy=np.rint(g.g.simplify(.45).exterior.coords).astype('i').tolist()
    ix=C.byid[f['id']]['ix']
    e=ledger[ix];best=e['vs'][e['main']]
    en=best[1]
    name=f['name'] or (e['s']+' · ' if e['s'] else '')+'未标名建筑'+' #'+str(ix).zfill(3)
    sites.append(dict(t=name,x=f['x'],z=f['z'],c=en,a=f['category'],h=f['height'],inside=e['zone']!='周边衔接',method=f['method'],foot=xy,levels=f['levels'],b=ix,alias=e['k']+' #'+str(ix).zfill(3),photo=best[0],hi=e['u'],view=e['v'],bird=best[2]=='俯看'))
    f['visit']=en
 for code,loc in sorted(rooms.items()):
    title,x,y,z,yaw,pitch=loc
    area0='LG 教学区' if code.startswith('LG') else 'G 层公共空间' if code in ('G331C','G347','G318','G278','G196','G197') else '厚德斋'
    sites.append(dict(t=code+' · '+(LG_NAMES[code][0] if code in LG_NAMES else area0),x=x,z=z,c=loc[1:],room=code,a='求真书院 · 水磨园区',alias='房间 课室 研讨 水磨 求真书院 '+area0+' '+' '.join(LG_NAMES.get(code,[])),inside=True))
 from class_layers import atlas as class_atlas
 class_atlas(sites)
 names1={'v010':'逸夫馆 西馆内侧的门 西馆内侧门 图书馆西馆 西馆东门 西馆内院门','v020':'图书馆北馆 李文正馆','v023':'图书馆北馆 李文正馆','v030':'澜园 照澜院 兰园 教工餐厅','v090':'北体 北体育馆 冰球场'}
 for loc in sites:
    if 'v' in loc:loc['alias']=loc['a']+' '+names1.get(loc['v'],'')+(' 水磨 求真书院' if loc['a'].startswith(('课室','水磨')) else '')
 for s in json.loads(Path('work/lifts.json').read_text(encoding='utf8')):
    yaw={'south':0,'north':180,'west':90,'east':-90}[s['side']]
    sites.append(dict(t=s['name']+' · 电梯',a='电梯 '+str(len(s['floors']))+' 站',x=s['x'],z=s['z'],c=[s['x'],64,s['z'],yaw,0],alias=s['name']+' 升降 电梯 '+s['key'],lift=s['key'],address=s['ix'],inside=ledger[s['ix']]['zone']!='周边衔接',why=s['origin']))
 pointnames=set(i['t'] for i in sites)
 for f in nodes:
    if not f.name or f.name in pointnames or not area.contains(f.g) or not f['tourism'] in ('artwork','attraction','museum','viewpoint','gallery') and not f['historic']:continue
    x,z=map(int,f.xy)
    pointnames.add(f.name)
    en=useful_entry(dict(entry=(x,z,'south'),x=x,z=z))
    sites.append(dict(t=f.name,x=x,z=z,c=en,a='园中景物',h=None,inside=True))
 for f in roads:
    if f.name and f['highway']=='residential' and f.g.length>63:
        mid=f.g.interpolate(.5,normalized=True)
        a,b=f.g.interpolate(.4,normalized=True),f.g.interpolate(.6,normalized=True)
        k=math.atan2(b.y-a.y,b.x-a.x)
        if k>math.pi/2:k-=math.pi
        if k<-math.pi/2:k+=math.pi
        dists.append([f.name,round(mid.x),round(mid.y),round(k,3)])
 boundary=[ways[1551980200].pts.tolist()]
 for f in multipolys(area):
    boundary.append(np.rint(f.simplify(1).exterior.coords).astype('i').tolist())
 Path('work/atlas.json').write_text(json.dumps(dict(places=sites,border=boundary,roads=dists),ensure_ascii=False,separators=(',',':')),encoding='utf8')
 with open('data/建筑与坐标.csv','w',encoding='utf-8-sig',newline='') as fp:
    writer=csv.writer(fp);writer.writerow(['地图编号','名称','主校界或水磨内','中心 X','中心 Z','外观类型','模拟层数','模拟最高点（米）','高度依据或建模方式','OSM 层数或高度','GBA 原始估值（米）','推荐传送位置'])
    for f in d['info']:
        x,y,z,yaw,pitch=f['visit']
        writer.writerow([f['id'],f['name'],'是' if f['in_campus'] or '求真书院' in f['category'] else '否',f['x'],f['z'],f['category'],f['levels'],f['height'],f['method'],f['source_levels'],f['gba'],f'/tp @s {x+.5:g} {y} {z+.5:g} {yaw} {pitch}'])
 print('atlas places',len(sites),'buildings',len(d['info']),'roads',len(dists))
if __name__=='__main__':mapimage();scalepts()
