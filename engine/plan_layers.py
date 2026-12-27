"""Render plan slices and link the saved walk graph to the offline floor guide."""
from pathlib import Path
from room_names import LG_NAMES
import json, re, math
import numpy as np
from PIL import Image,ImageDraw
from walk import codes,X0,Y0,Z0,cardinals
def load(k):return json.loads(Path(k+'.json').read_text(encoding='utf8'))
m=load('work/model');v=np.load('work/reopened.npy',mmap_mode='r')
v2=load('work/v2');ways=load('work/reach');rooms=load('data/rooms');ls=load('work/ledger')
p=m['palette'];names=[s.split('[')[0] for s in p]
floor,air,door,stair=codes(p)
dirp=Path('previews/floors');dirp.mkdir(exist_ok=True)
configs=[
 ('lib','图书馆','西馆内院门',[-94,-553,137,-339],{0:'1F',5:'2F',10:'3F',15:'4F',20:'北馆 5F',-5:'北馆 G'},'北馆连接厅','v010',230),
 ('qz','水磨','求真书院正门',[-751,-424,-578,-137],{0:'首层',-6:'G 层',-12:'LG 层'},'厚德斋门厅','v000',213),
 ('lan','澜园','东侧街面',[12,250,86,308],{0:'1F 市场',5:'2F 餐厅',10:'3F 餐厅'},'二层餐厅','v030',542),
 ('gym','北体育馆','南侧广场',[653,-752,831,-648],{0:'1F 门厅',6:'2F 网球',-5:'B1 训练',-14:'B2 冰场'},'冰球场','v090',194)]
def colour(t):return list(bytes.fromhex(t))
def grid(box,h,code):
 x,z,X,Z=box
 sl=v[:,z+Z0:Z+1+Z0,x+X0:X+1+X0]
 a,b,c=sl[h+15:h+18];H,W=a.shape
 base=np.zeros((H,W,3),np.uint8);base[:]=colour('efedeb')
 way=air[b]&air[c]&floor[a]
 base[way]=colour('fffaf0')
 for j,nam in enumerate(names):
    if nam=='grass_block' or 'grass' in nam or 'moss' in nam:base[a==j]=colour('d3e4ce')
    if nam in ['water','ice','blue_ice','packed_ice']:base[a==j]=colour('b6dde7')
    if nam in ['red_concrete','red_wool','red_terracotta']:base[a==j]=colour('d9a4a5')
    if nam in ['green_concrete','green_wool','green_terracotta']:base[a==j]=colour('a9d4c2')
    if nam in ['gray_concrete','andesite','gravel','stone','stone_bricks']:base[a==j]=colour('dbd9d0')
    if nam in ['polished_andesite','polished_diorite','polished_granite','smooth_stone']:base[a==j]=colour('ece4d4')
    if 'planks' in nam:base[a==j]=colour('f3e5cd')
 def flag(fn):return np.array([fn(n) for n in names],bool)
 leaf=flag(lambda n:'leaves' in n or '_log' in n)
 glass=flag(lambda n:'glass' in n or 'ice' in n)
 desks=flag(lambda k:k.endswith(('_stairs','_fence_gate','_trapdoor','_slab','_bars','_pane','_fence','_wall','_carpet')) or 'shelf' in k or k in ('lectern','chest','cauldron','flower_pot','barrel','iron_bars','ladder'))
 # Top of a two-block section, with some furnishings picked up by the lower cut.
 wall=(~air[c])&(~air[b]);base[~air[b]&~wall]=colour('b2a18d')
 base[wall]=colour('554e58')
 base[desks[b] | desks[c]]=colour('bda789')
 base[glass[b] | glass[c]]=colour('80a9b2')
 base[leaf[b] | leaf[c]]=colour('789773')
 base[door[b]|door[c]]=colour('268b73')
 base[(stair[a]>0)|(stair[b]>0)|(stair[c]>0)]=colour('ca9471')
 # Excluded ground below the actual floor slab.
 if h<0:
    inert=flag(lambda n:n in ('stone','dirt','deepslate','bedrock','grass_block','clay'))
    base[inert[a]&inert[b]&inert[c]]=colour('e4e3de')
 base[flag(lambda n:n=='gold_block')[a]]=colour('e2ad3f')
 S=9 if W>120 else 18
 img=Image.fromarray(base).resize((W*S,H*S),Image.Resampling.NEAREST)
 dr=ImageDraw.Draw(img,'RGBA')
 for i in range(-x%10,W,10):dr.line([(i*S,0),(i*S,H*S)],(42,24,52,17))
 for i in range(-z%10,H,10):dr.line([(0,i*S),(W*S,i*S)],(42,24,52,17))
 # Light edges on walls distinguish them from furniture.
 for r,s in zip(*np.nonzero(wall&~np.roll(wall,1,axis=1))):dr.line(((s*S,r*S),(s*S,(r+1)*S)),(20,14,22,65),width=1)
 for r,s in zip(*np.nonzero(wall&~np.roll(wall,1,axis=0))):dr.line(((s*S,r*S),((s+1)*S,r*S)),(20,14,22,65),width=1)
 img.save(dirp/(code+'_'+str(64+h)+'.png'),optimize=True)
 return [W,H]
def pack_route(it):
 path=[]
 for x,y,z in it['nodes']:
    if len(path)>=2 and path[-2][::2]==[x,z] and path[-1][::2]==[x,z]:path.pop()
    path.append([x,y+64,z])
 return path
def opts(t):
 if t.startswith('LG') and t in rooms:return 'LG 教学区'
 if t.startswith('G') and t in rooms:return 'G 层公共空间' if t in ['G331C','G347','G318','G278','G196','G197'] else '厚德斋房间'
 return '公共空间'
data={}
routes=load('data/routes')
for short,title,start,box,hs,choice,view,i in configs:
 pano=[]
 for j,(title0,points) in enumerate(routes):
    for k,(nm,x,y,z,yaw,pitch) in enumerate(points):
        if box[0]<=x<=box[2] and box[1]<=z<=box[3] and y-64 in hs:pano.append([nm,x,y,z,f'v{j:02d}{k}'])
 land=[];lifts=[];targets={}
 for h,name in hs.items():grid(box,h,short)
 for x,z,hh,d in v2['elevators']:
    if box[0]<=x<=box[2] and box[1]<=z<=box[3]:
        for h in hh:
            if h in hs and names[v[15+h,z+Z0,x+X0]]=='gold_block':lifts.append([x,64+h,z])
 for name,way in ways[title+'walk'].items():
    if not way:continue
    alt=ways.get(title+'cabin',{}).get(name) or ways[title+'lift'].get(name)
    q=pack_route(way)
    alt=pack_route(alt) if alt and any(a[0]==b[0] and a[2]==b[2] and a[1]!=b[1] for a,b in zip(alt['nodes'],alt['nodes'][1:])) else []
    if short=='lib' and ways['图书馆inside'].get(name):
        inner=ways['图书馆inside'][name]
        if name in ('北馆服务台','北馆连接厅','北馆四楼','西馆二楼','西馆内庭','老馆跨接','西馆通道') and inner['length']<=way['length']+10:q=pack_route(inner)
    end=q[-1];cam=rooms[name][1:] if name in rooms else [*end,180,0]
    if name not in rooms and len(q)>1:
        last=q[-2];cam[-2]=round(math.degrees(math.atan2(last[0]-end[0],end[2]-last[2])))
    nearby=sorted((math.hypot(end[0]-x,end[2]-z),key) for t,x,y,z,key in pano if y==end[1])
    targets[name]=dict(alias=LG_NAMES.get(name),group=opts(name),w=q,l=alt,cmd='/function qinghua:room/'+name.lower() if name in rooms else '',c=cam,scene=(nearby[0][1] if nearby and nearby[0][0]<25 else None))
 if short=='qz':
    for f in ls:
        if f['zone']=='水磨园区':land.append([f['t'],f['x'],64,f['z']])
    land+=[['正门',-590,64,-404],['楼梯 A',-661,64,-378],['至真大道',-660,64,-341],['至美大道',-660,58,-362],['茂源求真大道',-661,52,-310]]
 elif short=='lib':
    land+=[['西馆',-58,64,-452],['北馆',-47,64,-516],['老馆',60,64,-422],['总馆内院',-3,64,-425],['内院入口',-25,64,-451]]
    for h in (64,69,74):land.append(['北馆连廊',-35,h,-484])
 elif short=='lan':
    land+=[['生鲜市场',38,64,285],['澜园',43,69,287],['澜园',43,74,287]]
 else:
    land+=[['冰场',761,50,-710],['乒乓球',753,59,-710],['壁球',694,59,-719],['网球',751,70,-706],['大厅',754,64,-690]]
 data[short]=dict(name=title,start=start,box=box,hs={h+64:v for h,v in hs.items()},deflt=choice,scene=view,ix=i,labels=land,lifts=lifts,routes=targets,pano=pano)
from class_layers import add as class_guide
class_guide(data,grid,pack_route)
print('Guide floor slices',sum(len(t['hs']) for t in data.values()),'routes',sum(len(t['routes']) for t in data.values()),'with lift',sum(1 for t in data.values() for q in t['routes'].values() if q['l']))
Path('work/ways.json').write_text(json.dumps(data,ensure_ascii=False,separators=(',',':')),encoding='utf8')
