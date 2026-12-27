from fine import *
import catalog as C
from modern import link
def skywalks():
 # Elevated portions, not separate ground floor premises.
 for ix in sorted(C.bridge):
    id=C.index(ix);f=F[id];x,z,X,Z=map(int,f.bounds);u,v=map(int,f.xy)
    m,p,x0,z0=floorframe(f);ed=m-inner(m);j,i=np.nonzero(m);p[Y0,m>0]=b(SD)
    if ix in (366,368,464,469):
        h=17
        # Preserve the existing upper gallery over the carriageway.
        p[Y0+1:Y0+6,m>0]=0
        if ix in (464,469):
            for zz in range(z,Z+1):
                k=np.nonzero(m[zz-z0])[0]+x0
                if len(k):flat(int(k.min()),zz,int(k.max()),zz,0,'gray_concrete' if 8<=zz<=20 else SD)
            for zz in [13,14,15]:flat(x,zz,X,zz,0,'gray_concrete')
            for j in (-1,1):flat(u+j*3,z+1,u+j*3,Z-1,6,SL)
            for end in [z,Z]:
                for hh in (9,13):
                    fill(u-2,hh+1,end-2,u+2,hh+3,end+2,air)
                    flat(u-2,end-2,u+2,end+2,hh,SC)
        else:
            passage(x+1,v-2,X-1,v+2,0,4,SD)
            for xx in (627 if ix==366 else 757,):
                flat(xx-2,z,xx+2,Z,0,'stone')
            for xx in (x,X):
                for hh in (9,13):
                    passage(xx-2,v-1,xx+2,v+1,hh,3,SC)
                for zz in (z,Z):post(xx,zz,1,6,P)
        ent=(u,Z,south)
    elif ix in (359,360,363):
        h=18;p[Y0+1:Y0+5,m>0]=0
        for lev in [5,14]:
            p[Y0+lev,m>0]=b('smooth_stone');p[Y0+lev+4,m>0]=b(T1)
            p[Y0+lev+1:Y0+lev+4,ed>0]=b('light_blue_stained_glass')
            p[Y0+lev+1,ed>0]=b(BR)
            for xx,zz in [(x+1,v),(X-1,v)]:passage(xx-2,zz-1,xx+3,zz+1,lev,3,SD)
        ent=(u,Z,south)
    elif ix==620:
        h=8
        p[Y0+1:Y0+4,m>0]=air
        for y,k in ((4,SC),(8,AN)):p[Y0+y,m>0]=b(k)
        p[Y0+5:Y0+8,ed>0]=b('light_gray_stained_glass')
        p[Y0+5,ed>0]=b(BR)
        for v0 in range(625,689,8):
            u0=int(np.nonzero(m[v0-z0])[0][0])+x0
            post(u0,v0,1,8,P);put(u0+2,8,v0,SL)
        for x1,z1,X1,Z1 in [(-121,618,-120,628),(-118,662,-112,663),(-115,685,-109,687),(-125,676,-117,677)]:passage(x1,z1,X1,Z1,4,3,SC)
        ent=(-118,650,east)
    elif ix==615:
        h=5;ent=(u,Z,south)
        p[Y0+5,m>0]=b('gray_stained_glass')
        for a,c in f.ring[:-1]:
            if get(a,1,c)==0:post(a,c,1,4,WB)
    else:
        h=9;link(x,z,X,Z,4,h,BR,S,SG);ent=(u,Z,south)
    L.special[rect(x0,z0,x0+m.shape[1]-1,z0+m.shape[0]-1)]|=m
    meta(id,'连廊与过街楼',h,2 if h>9 else 1,ent,C.mapped_name(f),'地图层级和相连的主体建筑')
 tables['跨楼通道']=len(C.bridge)
def shelters():
 for k in C.shelter:
    f=F[C.index(k)];x,z,X,Z=map(int,f.bounds);u,v=map(int,f.xy)
    m,p,x0,z0=floorframe(f)
    shed=f['amenity']=='bicycle_parking'
    h=3 if shed else (8 if k==519 else 4)
    e=m-inner(m)
    p[Y0+1:Y0+h,m>0]=air
    p[Y0+h,m>0]=b('cyan_terracotta' if shed else 'light_gray_stained_glass')
    p[Y0+h,e>0]=b('gray_concrete')
    if k==519:p[Y0,m>0]=b('smooth_stone')
    for xx in range(x,X+1,6):
        zs=np.flatnonzero(m[:,xx-x0])
        if not len(zs):continue
        for zq in (zs.min()+z0,zs.max()+z0):post(xx,zq,1,h-1,'iron_bars')
        flat(xx,zs.min()+z0,xx,zs.max()+z0,h,AN)
        put(xx,h,v,SL)
    if shed:
        for xx in range(x+1,X,2):
            if get(xx,1,v)==0:put(xx,1,v,'acacia_fence_gate[facing=north,open=true]');tables['自行车']+=1
        tables['自行车棚']+=1
    elif k in (302,303):
        bench(u,v,south,3);bench(u,v+2,north,3)
    else:
        for jj in range(z+5,Z-3,11):
            for ii in range(x+5,X-3,12):
                if m[jj-z0,ii-x0]:
                    flat(ii-1,jj-2,ii+1,jj+2,1,'blue_concrete');flat(ii-1,jj,ii+1,jj,2,rail('x','white_stained_glass_pane'))
    meta(f.id,'开敞车棚' if shed else '活动雨棚',h,1,(u,Z,south),C.mapped_name(f),'地图用途与卫星俯视')
    L.special[rect(x0,z0,x0+m.shape[1]-1,z0+m.shape[0]-1)]|=m
def lowerplaza():
 # Two openings along the main campus axis and the outer covered porches.
 for x,z,X,Z in [(559,0,571,22),(813,1,824,27)]:
    for xx in range(x,X):
        post(xx,13,1,4,0);post(xx,14,1,4,0)
 for f in [F[C.index(i)] for i in (97,165,193,225,228,357,465,570,577,682)]:
    for xx,zz,typ,rid,delta in C.entrance_hints(f):
        if delta>5:continue
        x,z,X,Z=f.bounds
        candidates=[]
        for side,(dx,dz) in dirs.items():
            for q in range(-3,4):
                u,v=xx+abs(dz)*q,zz+abs(dx)*q
                if not f.g.buffer(.7).contains(L.geo.Point(u,v)):continue
                if not f.g.contains(L.geo.Point(u-dx*2,v-dz*2)):continue
                if f.g.contains(L.geo.Point(u+dx*2,v+dz*2)):continue
                if L.building[v+Z0+dz*3,u+X0+dx*3]:continue
                candidates.append((abs(q),u,v,side))
        if not candidates:continue
        _,u,v,side=min(candidates)
        if min([abs(u-a)+abs(v-c) for id,a,_,c,*rest in entries if id==f.id] or [100])<5:continue
        if f.id in (158112141,79699801) and get(u,3,v)==0:continue
        gate(u,v,side,0,2,3,3,'dark_oak',True,cap=PG,step=SD,id=f.id,src='步道或台阶端点推定',outside=True)
        dx,dz=dirs[side]
        if C.num(f)==225:passage(-397,-477,-394,-462,0,3,PG)
        for j in range(1,6):
            u0=u+dx*j;v0=v+dz*j
            if not L.watermask[v0+Z0,u0+X0]:
                put(u0,0,v0,SD)
                L.zone[v0+Z0,u0+X0]=1
def art():
 # Northeast art museum portals. Portal points at the ends of the covered slit and on its north side.
 id=C.index(376)
 for xx,zz,f in [(997,-63,south),(997,-54,north),(967,-85,north)]:
    gate(xx,zz,f,0,3,3,2,'dark_oak',True,step=SC,id=id,src='馆外入口点位及临街墙面',outside=True)
    board(xx,4,zz,f,'艺术博物馆',5,PG)
 for z in [-50,-69]:
    for x in [954,970,990]:
        flat(x-1,z,x+1,z,1,Q)
        post(x,z,2,4,'prismarine_wall')
        put(x,5,z,'ochre_froglight')
 # An unblocked view toward the main approach to Architecture.
 for xx in (753,776):
    for zz in range(233,245):L.special[zz+Z0,xx-3+X0:xx+4+X0]=1
 # Sixth teaching block central open stairs and reading ledges.
 for x,z in [(420,-216),(431,-215),(420,-148),(431,-148),(423,-167)]:
    flat(x-1,z-1,x+1,z+1,0,grass)
 # West entrance hall of the Physics building follows the service road.
 for xx,zz in [(-208,-811),(-208,-792)]:
    if get(xx,1,zz)==0:plants(xx,zz)
def extra_roofs():
 for ix in C.roof_panels:
    if ix in (69,159,179,174,185,487,310,493):continue
    f=F[C.index(ix)];m,p,x0,z0=floorframe(f)
    if f.id not in floors:continue
    H=floors[f.id][-1];cut=cv2.distanceTransform(m,cv2.DIST_C,3)
    shifted=m.shape[0]>m.shape[1]
    count=0
    for v in range(6,m.shape[0]-6,10 if shifted else 9):
        for u in range(6,m.shape[1]-6,9 if shifted else 10):
            if cut[v,u]<3:continue
            x=x0+u;z=z0+v
            top=0
            for h in range(H+7,H-1,-1):
                if get(x,h,z):top=h;break
            if top<=0 or top>H+4:continue
            if ix in (97,153,226,271,462,466,467,581,682,758,759,761,762):
                if count>=5:break
                flat(x-2,z-1,x+2,z+1,top+1,'light_blue_stained_glass')
                flat(x-1,z,x+1,z,top+2,'light_gray_stained_glass_pane[east=true,west=true]')
            else:
                for a in [-1,0,1]:
                    put(x+a,top+1,z,'daylight_detector')
                    put(x+a,top+1,z-1,'polished_deepslate_slab')
            count+=1
def utility():
 # Public-facing desks, teaching areas and a range of indoor details.
 for ix in (123,165,171,176,177,226,229,241,244,245,248,258,269,270,305,345,355,354,356,358,361,362,365,369,370,431,430,462,465,466,473,570,576,577,579,580,682,684):
    f=F[C.index(ix)];row=next(t for t in info if t['id']==f.id)
    if not row['entry']:continue
    x,z,side=row['entry'];dx,dz=dirs[side]
    for off in [-1,1]:
        u=x-5*dx+3*abs(dz)*off;v=z-5*dz+3*abs(dx)*off
        if f.g.contains(L.geo.Point(u,v)) and get(u,1,v)==0:
            furni(u,1,v,'printer' if off<0 else 'vendor',side)
    if ix==305:
        for j in (1,-1):
            put(x+2*dx,5,z+2*dz,'red_concrete')
            put(x+2*dx+abs(dz)*j,5,z+2*dz+abs(dx)*j,'red_concrete')
        post(x+2*dx,z+2*dz,4,6,'red_concrete')
def build():
 skywalks();shelters();art();lowerplaza();extra_roofs();utility()
