"""Build teaching rooms from calibrated room anchors. The room names and relative layout have
public references. Furniture, exact door widths and block heights are interpretive.
"""
from fine import *
import catalog as C
from walk import codes
from teaching_fit import style,front_wall,sidewalls
from collections import defaultdict
import numpy as np, json,math,cv2,heapq
from pathlib import Path
from shapely.geometry import Polygon
from scipy import ndimage as nd
from shapely import intersects_xy
room_specs=json.loads(Path('data/classrooms.json').read_text(encoding='utf8'))
lookup={C.num(f):f for f in F.values() if f.id in C.byid}
refs={268:'自强科技楼 5 号楼',465:'舜德楼',333:'西阶',346:'旧经管',371:'东阶',468:'建筑馆',345:'五教',580:'明理楼',581:'技术科学楼',462:'建华楼',335:'二教',336:'一教',339:'清华学堂',340:'旧水利馆',235:'新水利馆',352:'四教',354:'三教',355:'三教',358:'六教',361:'六教',362:'六教',570:'法律图书馆'}
def mapped(index):
 f=lookup[index];a,z,c,d=map(int,f.bounds)
 w,u=np.mgrid[z-5:d+6,a-5:c+6]
 return a-5,z-5,intersects_xy(f.g,u,w)
def shell():
 # The first teaching building has two stair groups opposite its classroom strip.
 # Remove the provisional stair and its old oak bench grid on the two illustrated floors.
 a,z,shape=mapped(336)
 inner1=inner(shape.astype('u1')).astype(bool)
 wing=V[:,Z0+z:Z0+z+shape.shape[0],X0+a:X0+a+shape.shape[1]]
 for y in [0,4,9]:
    wing[Y0+y,inner1]=b(SD)
 for y in [1,2,3,5,6,7,8]:
    wing[Y0+y,inner1]=air
 for v in [-68,-49]:
    flight(-32,v,south,0,4,2,'smooth_quartz',False)
    flight(-32,v,south,4,9,2,'smooth_quartz',False)
    for y in (0,4,9):
        for j in (v-1,v+5):
            for u in (-33,-30):
                if not get(u,y+2,j):put(u,y+2,j,'light[level=15]')
 floors[lookup[339].id]=[0,6,11]
 # Level 0 at A and the publicly mapped lower level of the Law Library.
 for index in (362,570,462):
    f=lookup[index];a,z,m=mapped(index);V0=V[:,Z0+z:Z0+z+m.shape[0],X0+a:X0+a+m.shape[1]]
    m=m.astype('u1');ed=m-inner(m)
    V0[Y0-5,m>0]=b(SC);V0[Y0-4:Y0,m>0]=0;V0[Y0-4:Y0,ed>0]=b(T1)
    V0[Y0,m>0]=np.where(V0[Y0,m>0]==0,b(SD),V0[Y0,m>0])
    floors[f.id]=[-5]+floors[f.id]
    for j,i in zip(*np.nonzero(inner(m))):
        if i%5==1 and j%5==1:V0[Y0-1,j,i]=b(SL)
 # One continuous, lit stair from the public entry area to each lower corridor.
 flight(501,-154,east,-5,0,3,'smooth_quartz',False)
 flight(368,203,east,-5,0,2,'smooth_quartz',False)
 flight(380,148,south,-5,0,2,'smooth_quartz',False)
 for x,z,w in [(501,-154,'零层  ·  6A'),(368,203,'B1  ·  法律图书馆')]:
    board(x+6,3,z,south,w,5,DK,'#f2e1c0',1.3)
 # The fifth-floor seminar wing occupies the east return only.
 a,z,c,d=271,-158,288,-141
 fill(a,17,z,c,21,d,air)
 flat(a,z,c,d,17,SC);flat(a,z,c,d,21,'smooth_stone')
 walls(a,z,c,d,18,20,T1)
 for u in (a,c):
    for v in range(-156,-141,4):
        fill(u,19,v,u,20,v+1,BL)
 for x in range(a+2,c,5):
    for w in range(z+2,d,5):put(x,21,w,SL)
 flight(273,-153,south,13,17,2,'smooth_quartz',False)
 floors[lookup[352].id]=[0,4,8,13,17,21]
 for f0 in info:
    n=C.byid[f0['id']]['ix']
    if n in (354,352):
        f0.update(levels=4 if n==354 else 5,height=18 if n==354 else 21,method='按校方教室图调整，四教顶层仅设东翼' if n==352 else '校方三段四层教室编号，原地图标注三层')
    if n in refs:
        f0['source']='校方教室导览及楼层示意、原始建筑轮廓。房间关系按图拟合。'
        if n in (268,465,333,371):f0['source']='校方全景支持教室、家具和部分楼层。门及室内平面位置为游戏布置。'
 # The south-east chamfer at 6A looks over an entrance staircase.
 # Its actual width is not surveyed. Preserve a level accessible route along the side.
 for u in [511,512,513]:
    z0=next(z for z in range(-136,-169,-1) if get(u,1,z)!=0 and get(u,2,z)!=0)
    if -157<=z0<=-143:
        passage(u,z0-3,u,z0+3,0,3,SD)
        if u in (511,513):door(u,1,z0,south,'dark_oak','left' if u==511 else 'right',True)
 board(512,5,-145,south,'第六教学楼  ·  裕元楼',11,'red_terracotta','#feeaca',1.94)

def values(ix,level):
 H=floors[lookup[ix].id]
 j=H.index(0)+level-1 if level>0 else 0
 return H[j],H[j+1]
def make_room_plan(mask,dx,dz,r,claimed,guard):
 pts=np.int32(r['ring'])-[dx,dz]
 poly=np.zeros_like(mask,dtype='u1')
 cv2.fillPoly(poly,[np.int32(pts)],1)
 eligible=mask & ~guard & (claimed==0)
 raw=(poly>0)&eligible
 def component(m):
    n,cc,st,cent=cv2.connectedComponentsWithStats(m.astype('u1'),connectivity=4)
    return (cc==(1+st[1:,4].argmax())) if n>1 else np.zeros_like(raw)
 area=component(raw)
 if area.sum()<13 or not cv2.erode(area.astype('u1'),cv2.getStructuringElement(cv2.MORPH_CROSS,(3,3))).any():
    # Widen narrow seminar rooms by a block into adjacent free space where this is possible.
    extended=component((cv2.dilate(poly,np.ones((3,3),'u1'))>0)&eligible)
    if extended.sum()>area.sum():area=extended
 return area
def classrooms(ix,level,rs):
 x0,z0,fp=mapped(ix);h,top=values(ix,level);ny,nx=fp.shape
 V0=V[:,Z0+z0:Z0+z0+ny,X0+x0:X0+x0+nx]
 orig=V0[Y0+h:Y0+top+1].copy();fl,air0,doors0,stair0=codes(palette)
 eligible=inner(fp.astype('u1')).astype(bool)
 guarded=(stair0[orig]>0).any(axis=0)|(doors0[orig]).any(axis=0)
 guarded=(cv2.dilate(guarded.astype('u1'),np.ones((3,3),'u1'))>0)
 # Do not fill holes belonging to indoor stairs or open court rooflights.
 support=fl[orig[0]]&(orig[-1]!=0)
 if ix==352 and level==5:
    w,u=np.mgrid[z0:z0+ny,x0:x0+nx]
    eligible&=(u>271)&(u<288)&(w>-158)&(w<-141)
 if ix==339:
    support=fl[orig[0]]
 for x,z,levels,face in elevators:
    if abs(x-(x0+nx/2))>nx/2+3 or abs(z-(z0+ny/2))>ny/2+3 or h not in levels:continue
    dx,dz=dirs[face]
    for k in range(-1,4):
        u=x-x0+dx*k;w=z-z0+dz*k
        guarded[max(0,w-1):w+2,max(0,u-1):u+2]=True
 for fid,x,H,z,d,n,note in entries:
    if fid!=lookup[ix].id or H!=h:continue
    dx,dz=dirs[d]
    for k in range(-1,5):
        u=x-x0-dx*k;w=z-z0-dz*k
        guarded[max(0,w-1):w+2,max(0,u-1):u+2]=True
 taken=np.zeros_like(fp,dtype='i4')
 masks={};interior={};rows={}
 kernel=cv2.getStructuringElement(cv2.MORPH_CROSS,(3,3))
 for j,r in enumerate(sorted(rs,key=lambda r:Polygon(r['ring']).area),1):
    # Coplanar teaching rooms share a partition. Do not consume a cell twice at every joint.
    occupied=taken.copy()
    if ix in (336,352,361,362,570):
        for known,mask in masks.items():occupied[mask&~interior[known]]=0
    part=make_room_plan(eligible&support,x0,z0,r,occupied,guarded)
    centre=(cv2.erode(part.astype('u1'),kernel)>0)&(taken==0)
    if part.sum()<10 or centre.sum()<2:
        skipped.append((r['key'],int(part.sum()),int(centre.sum())));continue
    taken[part&(taken==0)]=j;masks[j]=part;interior[j]=centre;rows[j]=r
 # Within a documented teaching floor, remove stock partitions and their furniture.
 clearable=eligible&support&~guarded
 if ix in (339,465):clearable&=(cv2.dilate((taken>0).astype('u1'),np.ones((5,5),'u1'))>0)
 if ix==235 and level==4:clearable&=(np.arange(ny)[:,None]+z0<-283)
 if ix==340 or ix==339:clearable&=eligible
 ground=V0[Y0+h]
 V0[Y0+h+1:Y0+top,clearable]=0
 ground[clearable]=b(SD)
 for j,part in masks.items():
    mid=interior[j];wall=part&~mid
    paint=style(rows[j])
    ground[mid]=b(paint['ground'])
    V0[Y0+h+1:Y0+top,wall]=b(paint['wall'])
    skirting='dark_oak_planks'if ix in (335,339)else 'stripped_birch_wood'if ix==352 or (ix==362 and level==0)else paint['wall']
    V0[Y0+h+1,wall]=b(skirting)
    V0[Y0+top-1,wall]=b('smooth_quartz')
 wallfree=(taken==0)&eligible&support
 comps,ids,stats,cents=cv2.connectedComponentsWithStats(wallfree.astype('u1'),connectivity=4)
 for j,r in rows.items():
    mid=interior[j];part=masks[j];wall=part&~mid;gz,gx=np.nonzero(mid);tx=gx.mean();tz=gz.mean()
    candidates=[]
    for v,u in zip(*np.nonzero(wall)):
        for d,(dx,dz) in dirs.items():
            if not mid[v-dz,u-dx] or not eligible[v+dz,u+dx] or not support[v+dz,u+dx]:continue
            out=taken[v+dz,u+dx]
            if out==j:continue
            ss=ids[v+dz,u+dx]
            count=stats[ss,4] if ss else 0
            q=1.3*min(7,math.log(max(1.,count)))-.13*math.hypot(u-tx,v-tz)-30*int(out>0)-5*int(guarded[v+dz,u+dx])
            for k in (1,-1):
                if wall[v+k*abs(dx),u+k*abs(dz)]:q+=.42
            candidates.append((q,int(u),int(v),d))
    if r['cn'].endswith('S') and any(i[3]==west and i[0]>=0 for i in candidates):
        candidates=[item for item in candidates if item[3]==west and item[0]>=0]
    if not candidates:
        skipped.append((r['key'],'no outer wall',int(mid.sum())));continue
    score,U,W,face=max(candidates)
    dx,dz=dirs[face];x=x0+U;z=z0+W
    if score<0:badopen.append(r['key'])
    gate(x,z,face,h,1,2,1,'birch',True,step=SC)
    L0=h+3
    mark=r['cn'].replace('S','研')
    length=min(2.75,max(1.45,len(mark)*.29+.32))
    slabboard(x,L0,z,face,mark,length,'#fff6d8','dark_prismarine' if ix!=339 else 'dark_oak_planks',1.24)
    sidegates=[]
    if ix in (333,346,371,468):
        # The official tours show both sides of these halls. Reserve a second opening away from the first.
        alt=[(q+.53*math.hypot(a-U,c-W),a,c,fd) for q,a,c,fd in candidates if q>0 and abs(a-U)+abs(c-W)>4]
        if alt:
            _,a,c,fd=max(alt);dd,ee=dirs[fd]
            gate(x0+a,z0+c,fd,h,1,2,1,'birch',True,step=SC)
            sidegates.append((x0+a,z0+c,fd))
    # Teacher's wall and seats. Use the long axis instead of the world axes for the desk plan.
    horizontal=gx.ptp()>gz.ptp() if hasattr(gx,'ptp')else np.ptp(gx)>np.ptp(gz)
    if horizontal:
        d=east if U>=tx else west
        ordered=sorted([(u,v) for v,u in zip(gz,gx)],key=lambda point:(abs(point[0]-tx),abs(point[1]-tz)))
    else:
        d=south if W>=tz else north
        ordered=sorted([(u,v) for v,u in zip(gz,gx)],key=lambda point:(abs(point[1]-tz),abs(point[0]-tx)))
    # Choose an uninterrupted run of wall with the whole room in front of it.
    # This avoids placing a narrow board at the corner of a stepped facade.
    config=style(r)
    candidates=[]
    for d0,(su,sv) in dirs.items():
        for w,u in zip(gz,gx):
            if not wall[w-sv,u-su] or abs(w-sv-W)+abs(u-su-U)<=1:continue
            run=1
            while run<7:
                col=u+run*abs(sv);row=w+run*abs(su)
                if not (0<col<nx-1 and 0<row<ny-1 and mid[row,col] and wall[row-sv,col-su]):break
                if abs(row-sv-W)+abs(col-su-U)<=1:break
                run+=1
            midx=u+(run-1)*.5*abs(sv);midz=w+(run-1)*.5*abs(su)
            depth=(tx-midx)*su+(tz-midz)*sv
            perp=abs((midx-tx)*sv+(midz-tz)*su)
            # Keep writing surfaces visible from deeper rows and away from the doorway.
            score=min(run,6)*2.4+min(8,depth)*1.55-perp*1.14+min(2,(U-u)*su+(W-w)*sv)*.43
            if r['cn'].endswith('S') and su<0:score+=2
            if d0==d:score+=.7
            candidates.append((score,run,midx,midz,d0))
    if candidates:
        _,length,midx,midz,d=max(candidates)
        du,dv=dirs[d];horizontal=bool(du)
        rear=(x0+midx-du,z0+midz-dv);u0=int(midx);w0=int(midz)
        ext=min(6.75,length-.18)
        front_wall(r,rear,d,ext,h,top)
    else:
        du,dv=dirs[d];u0,w0=ordered[0]
        rear=(x0+int(u0)-du,z0+int(w0)-dv)
    # Keep a route to the centre aisle free of chair backs.
    free=set()
    for k in range(1,4):
        free.add((U-k*dx,W-k*dz))
    for q0 in range(min(gx),max(gx)+1) if horizontal else range(min(gz),max(gz)+1):
        free.add((q0,round(tz)) if horizontal else (round(tx),q0))
    # Take the aisle around the columns and lift lobbies when they cut across the centre row.
    if r['key']=='j235_407':
        for aisle in (107,118):
            for ww in range(min(gz),max(gz)+1):free.add((aisle-x0,ww))
    if r['key']=='j358_6c300':
        for aisle in (-184,-193):
            for uu in range(min(gx),max(gx)+1):free.add((uu,aisle-z0))
    if r['key']=='j335_402':
        for ww in range(min(gz),max(gz)+1):free.add((-33-x0,ww))
    for a,c,fd in sidegates:
        sy,sz=dirs[fd]
        for k in (1,2,3):free.add((a-x0-sy*k,c-z0-sz*k))
    curtains=sidewalls(r,mid,u0,w0,du,dv,x0,z0,U,W,h,top,free)
    if mid.sum()>16 and not r['cn'].endswith('S'):
        for sgn in (-1,1,-2,2):
            u,v=u0+sgn*abs(dv),w0+sgn*abs(du)
            if mid[v,u] and (u,v) not in free and not get(x0+u,h+1,z0+v):
                furni(x0+u,h+1,z0+v,'lectern',opp[d]);break
    seats=0;fitted=[]
    shift=1 if r['key']in ('j352_4101','j352_4103','j352_4201')else 0
    for u,v in [(int(u),int(v))for v,u in zip(gz,gx)]:
        u2=u+du;v2=v+dv
        if config['tablet']:
            u2,v2=u,v
            if (u,v) in free or ((u-u0)*du+(v-w0)*dv)%2!=1:continue
        elif not mid[v2,u2] or (u,v) in free or (u2,v2) in free or ((u if horizontal else v)-(min(gx) if horizontal else min(gz))-shift)%(2 if r['cn'].endswith('S') else 3)!=(0 if r['cn'].endswith('S') else 1):continue
        if get(x0+u,h+1,z0+v) or get(x0+u2,h+1,z0+v2):continue
        if not config['tablet']:furni(x0+u,h+1,z0+v,'computer' if ix==268 and r['cn'] in ('5310','5312','5313','5314','5316') and (u+v)%3==0 else config['desk'],d)
        material='pearl' if ix==362 and config['chair']=='swivel' and seats%2 else config['chair']
        chair(x0+u2,h+1,z0+v2,opp[d],material)
        fitted.append([x0+u2,z0+v2])
        if config['tablet'] and material=='graphite':
            xx,zz=x0+u2+.5-du*.215,z0+v2+.5-dv*.215
            post3(xx,h+1.743,zz,.47 if du else .69,.064,.47 if dv else .69,'smooth_quartz')
        seats+=1
    if not seats:
        for u,v in [(int(u),int(v))for v,u in zip(gz,gx)]:
            if (u,v)==(U-dx,W-dz):continue
            if get(x0+u,h+1,z0+v)==0:
                if not config['tablet']:furni(x0+u,h+1,z0+v,'computer' if ix==268 and r['cn'] in ('5310','5312','5313','5314','5316') and (u+v)%3==0 else config['desk'],d)
                for face0,(asx,asz) in dirs.items():
                    i=u+asx;k=v+asz
                    if mid[k,i] and (i,k)!=(U-dx,W-dz) and not get(x0+i,h+1,z0+k):
                        chair(x0+i,h+1,z0+k,opp[face0],config['chair']);fitted.append([x0+i,z0+k]);seats=1;break
                break
    # Raise the back rows in stepped lecture rooms. Leave the main aisle and the door at grade.
    tiered=(ix in (358,333,346,371,468,465) or ix==462 and config['desk'] in ('maple','slatewood') or ix==362 and r['cn'][-2:]in ('16','17','18','14','15')and level>=1 or ix==235 and r['cn']=='407' or ix==570 and r['cn'] in ('B105','B110','B122'))
    raised=[]
    if tiered and int(mid.sum())>=54 and top-h>=4:
        limit=max(3,round(((tx-u0)*du+(tz-w0)*dv)*1.06))
        chairs0=set(seating.values());desks0={furn[c]for c in ['ice','maple','slim','chalk','slatewood']}
        for v,u in zip(gz,gx):
            x1,z1=x0+u,z0+v
            if (u-u0)*du+(v-w0)*dv<limit:continue
            if palette[get(x1,h+1,z1)].split('[')[0] not in desks0:continue
            if palette[get(x1+du,h+1,z1+dv)].split('[')[0] not in chairs0:continue
            if any(get(x1+k*du,h+2,z1+k*dv)!=air for k in (0,1)):continue
            if min(abs(U-u-k*du)+abs(W-v-k*dv)for k in (0,1))<3:continue
            for k in (0,1):
                px,pz=x1+k*du,z1+k*dv
                put(px,h+2,pz,get(px,h+1,pz));put(px,h+1,pz,'polished_andesite' if ix!=235 else 'dark_oak_planks')
            raised.append((x1,z1))
    for z00,x00 in zip(gz,gx):
        if x00%4==0 and z00%3==0 and get(x0+x00,top-1,z0+z00)==0:
            put(x0+x00,top-1,z0+z00,'light[level=15]')
    zz,xx=ordered[0][1]+z0+.5,ordered[0][0]+x0+.5
    if get(int(math.floor(xx)),top-1,int(math.floor(zz)))==0:put(int(math.floor(xx)),top-1,int(math.floor(zz)),'light[level=15]')
    post3(xx,top-.155,zz,min(3.2,np.ptp(gx)+.43) if horizontal else .23,.10,min(3.2,np.ptp(gz)+.43) if not horizontal else .23,SL)
    title=refs[ix]+' '+mark if ix not in (333,346,371,468) else mark
    placed.append(dict(r,id=lookup[ix].id,h=int(h),door=[x,z],out=face,inside=[x-dx,z-dz],outside=[x+dx,z+dz],title=title,area=int(mid.sum()),seats=seats,curtains=curtains,fit=config,front=[*rear,d],ceiling=top,raised=len(raised),sidegates=sidegates,chairCells=fitted))
def join():
 # Connect each room approach and lift hall to the main aisle on its own storey.
 # Existing stairs, windows, exterior walls and elevator shafts cannot be used as shortcuts.
 count=0
 by=defaultdict(list)
 for r in placed:by[r['b'],r['h']].append(r)
 for (ix,h),batch in by.items():
    if ix not in refs:continue
    x0,z0,raw=mapped(ix);ny,nx=raw.shape
    cells=inner(raw.astype('u1')).astype(bool)
    if ix==352 and h==17:
        w,u=np.mgrid[z0:z0+ny,x0:x0+nx]
        cells&=(u>271)&(u<288)&(w>-158)&(w<-141)
    vv=V[15+h:18+h,z0+1472:z0+1472+ny,x0+896:x0+896+nx]
    fl,air0,door0,steps=codes(palette)
    foot=fl[vv[0]] & cells
    free=foot & air0[vv[1]] & air0[vv[2]]
    # Standard stands may be made from stairs, so reserve actual vertical routes as well.
    protect=(steps[vv[0]]>0)|(steps[vv[1]]>0)
    ends=[tuple(t['outside']) for t in batch]
    penalties=np.zeros_like(raw,dtype='u1')
    for t in batch:
        cv2.fillPoly(penalties,[np.int32(np.array(t['ring'])-[x0,z0])],1)
    for x,z,levels,side in elevators:
        if h not in levels or x<x0 or x>=x0+nx or z<z0 or z>=z0+ny:continue
        dx,dz=dirs[side]
        ends.append((x+2*dx,z+2*dz))
        protect[max(0,z-z0-1):z-z0+2,max(0,x-x0-1):x-x0+2]=True
    for fid,x,y,z,side,n,why in entries:
        if fid==lookup[ix].id and y==h:
            dx,dz=dirs[side];ends.append((x-2*dx,z-2*dz))
    for x,z,side,a,c,mwidth in flights:
        if h!=a and h!=c:continue
        dx,dz=dirs[side]
        if h==a:ends.append((x-dx,z-dz))
        if h==c:ends.append((x+(c-a)*dx,z+(c-a)*dz))
    if ix==336 and h==0:ends+=[(-21,-27),(-30,-28)]
    n,cc,st,cen=cv2.connectedComponentsWithStats(free.astype('u1'),connectivity=4)
    if n<2:continue
    biggest=int(1+st[1:,4].argmax())
    reached=cc==biggest
    for x,z in ends:
        u=x-x0;w=z-z0
        if not(0<=u<nx and 0<=w<ny)or not cells[w,u]or reached[w,u]:continue
        queue=[(0,u,w)];prev={};cost={(u,w):0.0};goal=None
        while queue:
            score,g,j=heapq.heappop(queue)
            if cost.get((g,j))!=score:continue
            if reached[j,g]:goal=(g,j);break
            for dx,dz in dirs.values():
                i=g+dx;l=j+dz
                if not(0<=i<nx and 0<=l<ny and foot[l,i]):continue
                if not free[l,i] and protect[l,i]:continue
                delta=1 if free[l,i] else 6 if air0[vv[2,l,i]] else 12
                if penalties[l,i]:delta+=1 if free[l,i] else 13
                alt=score+delta
                if alt<cost.get((i,l),2000):
                    prev[i,l]=g,j;cost[i,l]=alt;heapq.heappush(queue,(alt,i,l))
        if goal is None:continue
        while goal:
            i,l=goal
            if not free[l,i] and not protect[l,i]:
                vv[1:3,l,i]=air;free[l,i]=True;count+=1
            goal=prev.get(goal)
        n,cc0,st,cen=cv2.connectedComponentsWithStats(free.astype('u1'),connectivity=4)
        indices=cc0[reached]
        if len(indices)>0:reached=cc0==indices[0]
 tables['教室门前补通方格']=count

skipped=[];placed=[];badopen=[]
def add():
 plans=defaultdict(list)
 for q in room_specs:plans[q['b'],q['level']].append(q)
 for (ix,h),batch in plans.items():classrooms(ix,h,batch)
 from teaching_halls import finish as halls
 halls(placed)
 join()
 print('Room placement',len(placed),'omitted',len(skipped),skipped,'adjoining',len(badopen),badopen[:9],flush=True)
 tables['校方教室图房号']=len(placed)
 Path('work/teaching.json').write_text(json.dumps(placed,ensure_ascii=False,default=int),encoding='utf8')
