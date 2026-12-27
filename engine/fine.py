"""Dimensioned details for the second edition. Coordinates follow the metre grid in blocks.py."""
from blocks import *
import land as L
from geo import buildings
import re
F={f.id:f for f in buildings}
BR='bricks';Q='smooth_quartz';T='light_gray_terracotta';T1='white_terracotta';S='smooth_sandstone';W0='white_concrete'
AN='polished_andesite';SD='smooth_stone';PG='polished_granite';BC='gray_concrete';P='quartz_pillar';SG='light_gray_stained_glass';BL='gray_stained_glass';DK='polished_deepslate';WT='warped_planks'
WB='stripped_birch_wood';WO='oak_planks';NW='spruce_planks';FG='ochre_froglight';SL='sea_lantern';SC='polished_diorite'
byname={f.name:f for f in buildings if f.name}
book=Counter();points=[];connections=[];entries=[];elevators=[];passages=[];flights=[];markers=[];floors={}
def meta(id,style,height,layers,entry,name=None,ref=''):
 for row in info:
    if row['id']==id:
        row.update(category=style,height=height,levels=layers,entry=entry,method='专项重建',source=ref)
        if name:row['name']=name
def clear(x1,z1,x2,z2,h=48,depth=0):
 fill(x1,depth+1,z1,x2,h,z2,0)
 L.regionrect(L.special,x1,z1,x2,z2)
def passage(x,z,xx,zz,y=0,h=3,ground=None):
 fill(x,y+1,z,xx,y+h,zz,0)
 if ground is not None:flat(x,z,xx,zz,y,ground)
def facing(f):return {east:-90,west:90,south:0,north:180}[f]
def sign(x,y,z,f,text,scale=1.5,c='#fff6db',bg=0,kind='name'):
 plaque(x,y,z,f,text,scale,c,bg,kind)
def board(x,y,z,f,text,w=5,t=DK,c='#fff1c2',scale=1.9):
 dx,dz=dirs[f];r=(w-1)//2
 flat(x-r*dz,z-r*dx,x+r*dz,z+r*dx,y,t)
 sign(x,y,z,f,text,min(scale,(w-.18)/(.25*max(1,len(text)))),c)
def slabboard(x,y,z,f,text,span=4,c='#fff6eb',t=DK,scale=1.7):
 dx,dz=dirs[f];u=x+.5+.56*dx;v=z+.5+.56*dz
 post3(u,y+.13,v,span if not dx else .13,.73,span if not dz else .13,t)
 scale=min(scale,max(.64,(span-.12)/(.24*len(text))))
 label(u+.087*dx,y+.49-.112*scale,v+.087*dz,text,scale,f,c)
def strip(x,z,x2,z2,y,col=SL,step=6):
 for i in range(x,x2+1,step):
    for j in range(z,z2+1,step):
        if get(i,y,j)!=air and get(i,y-1,j)==air:put(i,y,j,col)
def ceiling(x,z,x2,z2,y,beam=SL):
 for j in range(z,z2+1,6):
    for i in range(x,x2+1,8):
        if get(i,y-1,j)==0:
            if get(i,y,j) and get(i+1,y,j):flat(i,j,i+1,j,y,beam)
            else:put(i,y-1,j,'light[level=14]')
def glazewall(x,z,xx,zz,lo,hi,t=SG,step=4,frame=BC):
 fill(x,lo,z,xx,hi,zz,t)
 if x==xx:
    for k in range(min(z,zz),max(z,zz)+1,step):post(x,k,lo,hi,frame)
 else:
    for k in range(min(x,xx),max(x,xx)+1,step):post(k,z,lo,hi,frame)
def room(x,z,xx,zz,lo,h,material=T1,roof=None,ground=None):
 walls(x,z,xx,zz,lo+1,lo+h-1,material)
 if ground:flat(x,z,xx,zz,lo,ground)
 if roof:flat(x,z,xx,zz,lo+h,roof)
def gate(x,z,face,y=0,width=2,h=3,depth=1,t='dark_oak',open_=True,cap=None,step=None,name=None,id=None,src='',outside=False):
 dx,dz=dirs[face];a=(width-1)//2
 for i in range(-a,width-a):
    u=x+i*abs(dz);v=z+i*abs(dx)
    for j in range(-depth,depth+1):
        post(u+dx*j,v+dz*j,y+1,y+h,air)
        if step is not None:put(u+dx*j,y,v+dz*j,step)
    if t and (i==-a or i==width-a-1):
        hinge='left' if (i==-a)==(face in (south,west)) else 'right'
        door(u,y+1,v,face,t,hinge,open_)
        if h>2:post(u,v,y+3,y+h,SG)
    elif t and width>2 and h>2:post(u,v,y+3,y+h,SG)
    if cap:put(u,y+h+1,v,cap)
 if name:slabboard(x,y+h+1,z,face,name,max(3,width+1))
 if id is not None:
    rec=(int(id),int(x),int(y),int(z),face,width,src)
    (entries if outside else connections).append(rec)
 return (x,z,face)
def flight(x,z,side,y,high,width=3,t='smooth_quartz',hand=True):
 """Flight placed above the lower floor, clear through the upper slab and both landings."""
 dx,dz=dirs[side];n=high-y
 def pt(a,i):return x+dx*a+abs(dz)*i,z+dz*a+abs(dx)*i
 for j in range(width):
    for k in range(-1,n+1):
        xx,zz=pt(k,j)
        if k<0:
            post(xx,zz,y+1,y+3,air)
            if get(xx,y,zz)==0:put(xx,y,zz,SC)
        elif k==n:
            put(xx,high,zz,SC);post(xx,zz,high+1,high+3,air)
        else:
            post(xx,zz,y+k+2,high+3,air)
            if k:put(xx,y+k,zz,AN)
            put(xx,y+k+1,zz,stair(t,side))
 if hand:
    for j in [-1,width]:
        for k in range(n):
            xx,zz=pt(k,j);put(xx,y+k+1,zz,SC)
            if k and get(xx,y+k,zz)==0:put(xx,y+k,zz,AN)
            put(xx,y+k+2,zz,rail(axis[side]))
 flights.append((x,z,side,y,high,width))
def travel(x,z,side,lo,hi,width=3,t='smooth_quartz'):
 # Deliberately leave a side aisle so the top landing feeds the following flight.
 flight(x,z,side,lo,hi,width,t,False)
 dx,dz=dirs[side]
 for a in range(-2,hi-lo+3):
    for j in (-2,-1,width,width+1):
        xx=x+dx*a+abs(dz)*j;zz=z+dz*a+abs(dx)*j
        for h in [lo,hi]:
            if get(xx,h,zz)==0:put(xx,h,zz,SC)
            post(xx,zz,h+1,h+2,air)
    if 0<=a<hi-lo:
        for j in (-1,width):
            xx=x+dx*a+abs(dz)*j;zz=z+dz*a+abs(dx)*j
            put(xx,hi+1,zz,rail(axis[side]))
def lift(x,z,hs,face=south,caption='电梯'):
 # Gold call pads and a shift-to-select teleport between floors, implemented by the world's data pack.
 dx,dz=dirs[face]
 fill(x-1,hs[0]+1,z-1,x+1,hs[-1]+3,z+1,'iron_block')
 for level in hs:
    post(x,z,level+1,level+3,air);put(x,level,z,'gold_block');put(x,level+3,z,'sea_lantern')
    post(x+dx,z+dz,level+1,level+2,air)
    for a in (2,3):
        xx=x+a*dx;zz=z+a*dz
        post(xx,zz,level+1,level+2,air)
        if not get(xx,level,zz):put(xx,level,zz,SC)
    board(x+dx,level+3,z+dz,face,caption,3,DK,'#ffe695',1.28)
 elevators.append([int(x),int(z),list(map(int,hs)),face])
def floorframe(g,pad=4):
 m,x0,z0=localpoly(g,pad);j,i=m.shape
 return m,V[:,z0+Z0:z0+Z0+j,x0+X0:x0+X0+i],int(x0),int(z0)
def blockwing(f,hs,mat=BR,corn=S,glass=BL,base=AN,wood=WO,pace=4,roof=SD,sill=1):
 m,p,x,z=floorframe(f)
 edge=(m-inner(m)).astype(bool)
 cut=m.astype(bool)
 zz,xx=np.nonzero(edge)
 g=cv2.GaussianBlur(m.astype('f'),(3,3),0)
 gx=cv2.Sobel(g,cv2.CV_32F,1,0)[zz,xx];gz=cv2.Sobel(g,cv2.CV_32F,0,1)[zz,xx]
 q=np.where(abs(gx)<abs(gz),xx,zz)
 inside=(cv2.filter2D(m,-1,np.ones((3,3),'u1'))[zz,xx]>=5)
 wi=inside&((q-4)%pace>0)&((q-4)%pace<=pace-2)
 p[Y0+hs[0]+1:Y0+hs[-1]+1,cut]=0
 for h,H0 in zip(hs,hs[1:]):
    p[Y0+h,cut]=b(wood)
    p[Y0+h+1:Y0+H0,edge]=b(mat)
    p[Y0+h+1+sill:Y0+H0,zz[wi],xx[wi]]=b(glass)
    p[Y0+h,edge]=b(corn if h else base)
 p[Y0+hs[-1],cut]=b(roof);p[Y0+hs[-1],edge]=b(corn)
 p[Y0+hs[-1]+1,edge]=b('smooth_stone_slab')
 o=inner(m,2).astype(bool)
 iz,ix=np.nonzero(o)
 ok=((ix%6==2)&(iz%6==2))
 for h in hs[1:]:p[Y0+h,iz[ok],ix[ok]]=b(SL)
 floors[f.id]=hs
def chair(x,y,z,f,kind='oak'):put(x,y,z,seat(kind,f))
def seat(kind,face):return seating.get(kind,'oak_stairs')+'[facing='+face+']'
seating={'oak':'andesite_stairs','blue':'prismarine_brick_stairs','red':'nether_brick_stairs','gray':'polished_andesite_stairs','lounge':'dark_prismarine_stairs','white':'diorite_stairs'}
furn={'desk':'polished_diorite_stairs','lab':'polished_granite_stairs','computer':'purpur_stairs','study':'end_stone_brick_stairs','meal':'granite_stairs','basin':'sandstone_stairs','vendor':'cut_copper_stairs','gym':'exposed_cut_copper_stairs','piano':'waxed_cut_copper_stairs','service':'waxed_exposed_cut_copper_stairs','nightstand':'waxed_oxidized_cut_copper_stairs','counter':'oxidized_cut_copper_stairs','quiet':'waxed_weathered_cut_copper_stairs','printer':'weathered_cut_copper_stairs','sofa':'red_sandstone_stairs','tabletennis':'mossy_stone_brick_slab','paper':'polished_blackstone_button','lamp':'polished_blackstone_pressure_plate','bed':'stone_stairs','locker':'red_nether_brick_slab'}
from campus_furniture import configure
configure(seating,furn)
def obj(kind,f=south):return furn[kind]+'[facing='+f+']'
def furni(x,y,z,kind,f=south):put(x,y,z,obj(kind,f))
def deskrows(x1,z1,x2,z2,y,kind='study',chairs='oak',step=4,aisle=5,side=south):
 along=side in (north,south)
 dx,dz=dirs[side]
 u1,u2,v1,v2=(x1,x2,z1,z2) if along else (z1,z2,x1,x2)
 for v in range(v1+1,v2+1,step):
    for u in range(u1,u2+1):
        if (u-u1)%aisle==aisle-1:continue
        x,z=(u,v) if along else (v,u)
        if get(x,y+1,z)!=0 or get(x+dx,y+1,z+dz)!=0:continue
        furni(x,y+1,z,kind,side);chair(x+dx,y+1,z+dz,opp[side],chairs)
def shelving(x,z,xx,zz,y,axis0='z',step=4,ht=3):
 for x1 in range(x,xx+1,step if axis0=='z' else 1):
    for z1 in range(z,zz+1,step if axis0=='x' else 1):
        if (z1-z if axis0=='z' else x1-x)%9 in [7,8]:continue
        post(x1,z1,y+1,y+ht,'bookshelf')
def plants(x,z,y=0):
 put(x,y+1,z,'white_terracotta');put(x,y+2,z,leaves('azalea'))
def couch(x,z,y=0,dir0=south,n=4):
 for k in range(n):furni(x+k,y+1,z,'sofa',dir0)
def chalk(x,z,y,f,n=5,eq=''):
 dx,dz=dirs[f];u=abs(dz);v=abs(dx)
 r=n//2
 fill(x-u*r,y+1,z-v*r,x+u*r,y+3,z+v*r,'green_terracotta')
 if eq:sign(x,y+2,z,f,eq,1.35,'#e8f9e9')
def route(title,x,z,face,y=0,pitch=0,section='图书馆'):
 points.append(dict(name=title,section=section,x=int(x),y=64+float(y),z=int(z),a=facing(face) if isinstance(face,str) else face,pitch=pitch))
def unit(label0,x,z,w,l,y,face=south,material=T1,ht=5):
 room(x,z,x+w-1,z+l-1,y,ht,material)
 hx,hz=x+(w-1)//2,z+(l-1)//2
 u,v=dirs[face]
 if u:hx=x+w-1 if u==1 else x
 if v:hz=z+l-1 if v==1 else z
 gate(hx,hz,face,y,2,2,0,'birch',False,name=label0)
 return hx,hz
def finish():
 Path('work/v2.json').write_text(json.dumps(dict(points=points,doors=entries,connections=connections,elevators=elevators,stairs=flights,levels=floors,roomlist=markers),ensure_ascii=False,default=lambda a:int(a)),encoding='utf8')
