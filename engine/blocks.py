"""Shared voxel volume: Y=0 is the top soil block. +X east, +Z south."""
import numpy as np,cv2,json,math,sys,os,time
from pathlib import Path
from collections import Counter
from functools import lru_cache
from math import ceil,floor,sin,cos,pi,sqrt
import random
rng=random.Random(19110429)
seeded=np.random.default_rng(19110429)
W,H,Y=2176,2560,112
X0,Z0,Y0=896,1472,15
OFF=np.int32([X0,Z0])
GROUND=63
V=np.zeros((Y,H,W),np.uint16)
G=V[Y0]
palette=[];ids={}
def b(s):
 if not isinstance(s,str):return int(s)
 v=ids.get(s)
 if v is None:
    v=len(palette); ids[s]=v;palette.append(s)
 return v
air=b('air');grass=b('grass_block');dirt=b('dirt');stone=b('stone');water=b('water');bedrock=b('bedrock')
G[:]=grass
V[0:Y0-4]=stone
V[Y0-4:Y0]=dirt
info=[];labels=[];speclist=[];trees=[];doors=[];tables=Counter()
north,south,east,west='north','south','east','west'
dirs={south:(0,1),north:(0,-1),east:(1,0),west:(-1,0)}
opp={south:north,north:south,east:west,west:east}
axis={south:'z',north:'z',east:'x',west:'x'}
def label(x,y,z,s,scale=1.0,side=south,color='#fff7e3',bg=0,kind='name'):
 labels.append([float(x),float(y),float(z),s,float(scale),side,color,int(bg),kind])
def span(a,b):return range(min(a,b),max(a,b)+1)
def inside(x,z,r=0):return -X0+r<=x<W-X0-r and -Z0+r<=z<H-Z0-r
def get(x,y,z):return V[Y0+y,z+Z0,x+X0]
def put(x,y,z,t):V[y+Y0,z+Z0,x+X0]=b(t)
def may(x,y,z,t):
 if not V[y+Y0,z+Z0,x+X0]:V[y+Y0,z+Z0,x+X0]=b(t)
def rect(x1,z1,x2,z2):return slice(Z0+min(z1,z2),Z0+max(z1,z2)+1),slice(X0+min(x1,x2),X0+max(x1,x2)+1)
def fill(x1,y1,z1,x2,y2,z2,t):
 V[min(y1,y2)+Y0:max(y1,y2)+Y0+1,min(z1,z2)+Z0:max(z1,z2)+Z0+1,min(x1,x2)+X0:max(x1,x2)+X0+1]=b(t)
def flat(x1,z1,x2,z2,y,t):fill(x1,y,z1,x2,y,z2,t)
def post(x,z,y1,y2,t):V[y1+Y0:y2+Y0+1,z+Z0,x+X0]=b(t)
def walls(x1,z1,x2,z2,y1,y2,t):
 for z in [z1,z2]:fill(x1,y1,z,x2,y2,z,t)
 for x in [x1,x2]:fill(x,y1,z1,x,y2,z2,t)
def dotline(x1,z1,x2,z2):
 n=max(abs(x1-x2),abs(z1-z2))+1
 return np.rint(np.linspace(x1,x2,n)).astype('i'),np.rint(np.linspace(z1,z2,n)).astype('i')
def line(x1,z1,x2,z2,y,t,w=1):
 if w==1 and (x1==x2 or z1==z2):flat(x1,z1,x2,z2,y,t)
 else:cv2.line(V[y+Y0],(x1+X0,z1+Z0),(x2+X0,z2+Z0),b(t),w)
def diag(x,y,z,x2,y2,z2,t):
 n=max(abs(x2-x),abs(y2-y),abs(z2-z))+1
 xx,yy,zz=np.rint(np.linspace([x,y,z],[x2,y2,z2],n)).astype('i').T
 V[yy+Y0,zz+Z0,xx+X0]=b(t)
def disc(x,z,rx,rz,y,t,w=-1):
 cv2.ellipse(V[y+Y0],(x+X0,z+Z0),(int(rx),int(rz)),0,0,360,b(t),w)
def circle(x,z,r,y,t,w=-1):cv2.circle(V[y+Y0],(x+X0,z+Z0),int(r),b(t),w)
def cylinder(x,z,r,y1,y2,t,w=-1):
 for y in range(y1,y2+1):circle(x,z,r,y,t,w)
def slab(t,top=False):
 return t+'_slab[type='+('top' if top else 'bottom')+']'
def stair(t,side=south,up=False):
 return t+'_stairs[facing='+side+',half='+('top' if up else 'bottom')+']'
def log(t='oak',ax='y'):return t+'_log[axis='+ax+']'
def leaves(t):return t+'_leaves[persistent=true,distance=1]'
def vine(t,side):return t+'[facing='+side+',half=bottom,open=true]'
def fence(t='oak',ns=0,ew=0):
 return t+'_fence[north='+str(bool(ns)).lower()+',south='+str(bool(ns)).lower()+',east='+str(bool(ew)).lower()+',west='+str(bool(ew)).lower()+']'
def rail(side,typ='iron_bars'):
 return typ+('[north=true,south=true]' if side in ('z','ns') else '[east=true,west=true]')
def door(x,y,z,side,wood='dark_oak',hinge='left',opened=False):
 for i,k in enumerate(('lower','upper')):
    put(x,y+i,z,f'{wood}_door[facing={side},half={k},hinge={hinge},open={str(opened).lower()}]')
 doors.append((int(x),int(y),int(z),side))
def hedge(x1,z1,x2,z2,y=1,t='azalea'):
 line(x1,z1,x2,z2,y,leaves(t))
def chain(x,z,y1,y2):
 if y2>y1:post(x,z,y1+1,y2,'chain')
 put(x,y1,z,'lantern[hanging=true]')
def bench(x,z,side=south,n=3,wood='spruce',y=1):
 dx,dz=dirs[side]
 for i in range(-(n//2),n//2+1):
    u,v=x+dz*i,z+dx*i;put(u,y,v,stair(wood,opp[side]))
    if abs(i)==n//2:
        put(u,y,v,wood+'_trapdoor[half=bottom,open=true,facing='+((east if i<0 else west) if dz else (south if i<0 else north))+']')
def plaque(x,y,z,side,name,scale=1.4,color='#fff2bf',bg=0,kind='name'):
 dx,dz=dirs[side]; label(x+.5+dx*.56,y+.49-scale*.109,z+.5+dz*.56,name,scale,side,color,bg,kind)
def tile(x1,z1,x2,z2,y,t,t2,n=5):
 flat(x1,z1,x2,z2,y,t)
 for x in range(x1,x2+1,n):flat(x,z1,x,z2,y,t2)
 for z in range(z1,z2+1,n):flat(x1,z,x2,z,y,t2)
def path3(xz,y,t,w=1):
 cv2.polylines(V[y+Y0],[np.int32(xz)+OFF],False,b(t),w)
def bed(x,z,y,side='north',color='red'):
 dx,dz=dirs[side]
 put(x,y,z,f'{color}_bed[facing={side},part=foot]')
 put(x+dx,y,z+dz,f'{color}_bed[facing={side},part=head]')
def mask():return np.zeros((H,W),np.uint8)
def geom(a,f,val=1):
 ps=[f.ring+OFF]+[np.rint(h.coords).astype(np.int32)+OFF for h in f.g.interiors]
 cv2.fillPoly(a,ps,int(val))
def localpoly(f,pad=3):
 x1,z1,x2,z2=f.bounds; x1-=pad;z1-=pad;x2+=pad;z2+=pad
 o=np.int32([x1,z1]); ma=np.zeros((z2-z1+1,x2-x1+1),np.uint8)
 cv2.fillPoly(ma,[f.ring-o]+[np.rint(h.coords).astype('i')-o for h in f.g.interiors],1)
 # Very narrow jambs and adjoining stair bays retain the enclosing pixel at the facade edge.
 preserve={1123293329,84273996,1067508253,937833948,226668654,226625472,409376797,760873815,1004693617,1059610172,1061382587,226669005,239267040,226936358}
 if 18<=f.g.area<500 and f.id not in preserve:
    import shapely as sh
    u,w=np.indices(ma.shape)
    sampled=sh.intersects_xy(f.g,w+x1,u+z1).astype('u1')
    if sampled.sum()>=14 and cv2.connectedComponents(sampled,connectivity=4)[0]==2:
        ma=sampled
 return ma,int(x1),int(z1)
def outer(m,d=1):return cv2.dilate(m,np.ones((2*d+1,2*d+1),'u1'))
def inner(m,d=1):return cv2.erode(m,np.ones((2*d+1,2*d+1),'u1'),borderValue=0)
def norm(s):return s.replace('（','(').replace('）',')').split('(')[0].strip()
def status(s):print(time.strftime('%H:%M:%S'),s,flush=True)
def persist():
 status(f'Writing volume, {len(palette)} types, {len(labels)} captions, {len(trees)} trees')
 np.save('work/volume.npy',V)
 Path('work/model.json').write_text(json.dumps(dict(palette=palette,details=details,oriented=oriented,info=info,labels=labels,trees=trees,doors=doors,stats=tables),ensure_ascii=False,default=lambda x:int(x)),encoding='utf8')


details=[];oriented=[]
def detail(x1,y1,z1,x2,y2,z2,t):
 # Fractional trim. Axis-aligned vanilla block displays; no collision.
 if x1>x2:x1,x2=x2,x1
 if y1>y2:y1,y2=y2,y1
 if z1>z2:z1,z2=z2,z1
 if min(x2-x1,y2-y1,z2-z1)<.005:return
 details.append((round(float(x1),3),round(float(y1),3),round(float(z1),3),round(float(x2),3),round(float(y2),3),round(float(z2),3),b(t)))
def post3(x,y,z,w,h,d,t):detail(x-w*.5,y,z-d*.5,x+w*.5,y+h,z+d*.5,t)
def ringdetail(x,z,y,r,t,n=12):
 for i in range(n):
    a=2*pi*i/n;post3(x+r*cos(a),y,z+r*sin(a),.22,.18,.22,t)
def clearspace(x1,z1,x2,z2,maxy=24):
 fill(x1,1,z1,x2,maxy,z2,air)
def stamp(x1,z1,x2,z2,y,t):flat(x1,z1,x2,z2,y,t)
