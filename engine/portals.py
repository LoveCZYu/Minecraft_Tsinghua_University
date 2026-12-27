"""Building specific secondary entrances and access treatment. Do not turn arcades into sealed boxes."""
from fine import *
from walk import codes
import catalog as C
from scipy import ndimage
from shapely.geometry import Point
from collections import defaultdict
resident={'公寓','家属楼','家属红楼','宿舍','紫荆','留学生'}
annexes=C.shelter|C.bridge|{95,253,255,302,303,306,382,410,613}
specials={22,193,194,224,228,230,231,232,233,244,254,315,326,334,339,357,367,376,535,541,542,687,688}
extraex=[]
distance=None
newnav={}
def remember(i,x,z,f,y=0,w=2,evidence='根据建筑照片和主轴位置复原'):
 entries.append((C.index(i),x,y,z,f,w,evidence))
def landmarks():
 remember(232,13,-286,south,2,3)
 remember(232,8,-286,south,2,3)
 remember(232,18,-286,south,2,3)
 for u in [674,682,690,694,698,706,714]:remember(367,u,-39,south,3)
 remember(254,699,-311,south,6,6)
 remember(254,699,-302,south,0,6)
 remember(339,59,-136,south,0,3)
 remember(339,161,-141,south,0,3)
 remember(357,399,-51,west,2,4)
 remember(326,-110,-155,south,0,3)
 remember(315,-202,-161,south)
 remember(224,-439,-395,south,0,1)
 remember(22,643,-1237,south,0,3)
 remember(228,-216,-460,east,0,3)
 remember(376,912,-43,south,0,3)
 remember(193,597,-669,south,0,4)
 remember(570,376,233,south,0,4)
 remember(682,440,520,south,0,5)
 for x,z,face in [(945,-44,west),(967,-85,north)]:L.regionrect(L.special,x-3,z-5,x+3,z+5)
 for i in (95,382):
    f=F[C.index(i)]
    a,z,x1,z1=f.bounds;u,v=f.xy
    name='附中操场看台' if i==95 else '加油站雨棚'
    meta(f.id,'体育看台' if i==95 else '开敞雨棚',10 if i==95 else 5,1,(x1,v,east),name,'地图功能和屋盖')
def occupied():
 e=(L.watermask>0)|(L.court>0)|(L.building>0)
 return e
def build_candidates(f,xmin=4):
 m,x,z=localpoly(f,6)
 d=cv2.distanceTransform(m,cv2.DIST_C,3)
 rows,cols=np.nonzero(d==1)
 res=[]
 for face,(dx,dz) in dirs.items():
    fl=(m[rows+dz,cols+dx]==0)&(m[rows+2*dz,cols+2*dx]==0)&(d[rows-2*dz,cols-2*dx]>=2)
    ux,uz=abs(dz),abs(dx)
    a=cols[fl];c=rows[fl]
    w=((d[c+uz,a+ux]==1)&(d[c-uz,a-ux]==1)).astype('i')
    near=(d[c+2*uz,a+2*ux]==1)&(d[c-2*uz,a-2*ux]==1)
    w+=near
    a+=x;c+=z
    ok=np.ones(len(a),dtype=bool)
    for k in range(1,xmin+1):ok&=(L.building[Z0+c+dz*k,X0+a+dx*k]==0)&(L.watermask[Z0+c+dz*k,X0+a+dx*k]==0)
    a=a[ok];c=c[ok];w=w[ok]
    if not len(a):continue
    scores=w*2.-.2*distance[c+Z0+4*dz,a+X0+4*dx]
    for i,j,k,r,dist in C.entrance_hints(f):
        if dist<6:scores+=np.maximum(0.,45-4*(abs(a-i)+abs(c-j)))
    for i,j,k,sc in zip(a,c,w,scores):res.append((float(sc),int(i),int(j),face,int(k)))
 return res
def add_side(f,u,v,face,wide,kind,name='',span=3,bare=False):
 dx,dz=dirs[face];h=floors.get(f.id,[0,4])[1]
 cap=max(2,min(3,h-1))
 gate(u,v,face,0,wide,2,min(2,span),'dark_oak' if not bare else 'birch',False,step=SD,id=f.id,src=kind,outside=True)
 for j in range(1,span+1):
    for i in range(wide):
        xx=u-dx*j+i*abs(dz);zz=v-dz*j+i*abs(dx)
        if not L.building[zz+Z0,xx+X0]:continue
        if not 'stairs[facing=' in palette[get(xx,1,zz)] or 'half=bottom' not in palette[get(xx,1,zz)]:
            post(xx,zz,1,2,air)
    if j<=2:
        xx=u+dx*j;zz=v+dz*j;L.zone[zz+Z0,xx+X0]=1
        if not L.road[zz+Z0,xx+X0] and L.ht[zz+Z0,xx+X0]==0:put(xx,0,zz,AN)
 if bare:return
 for i in range(-1,wide+1):
    a=u+dx+i*abs(dz);c=v+dz+i*abs(dx)
    if not L.building[c+Z0,a+X0]:put(a,cap+1,c,'smooth_stone_slab[type=top]')
 if name:
    slabboard(u+dx,cap+1,v+dz,face,name,wide+1.1,'#fff9de',DK,1.46)
 tables['参考道路增设的入口']+=1
def doors_by_address(f,row,cand):
 if not cand:return
 x1,z1,x2,z2=map(int,f.bounds);x,z=map(int,f.xy)
 home=row['category'] in resident and f.g.area>375
 ix=C.num(f);placed=[e for e in entries if e[0]==f.id]
 if not placed:return
 if home:
    longx=x2-x1>z2-z1
    size=(x2-x1 if longx else z2-z1)+1
    if size<38:return
    face=placed[0][4]
    if face not in ((north,south) if longx else (west,east)):
        face=north if longx and row['category'] in ['家属楼','家属红楼'] else south if longx else east
    n=max(2,min(6,round(size/(29 if row['category'] in ['留学生','紫荆'] else 21))))
    if ix in range(17,21):n=2;face=north
    for j in range(n):
        s=(x1 if longx else z1)+size*(j+.5)/n
        opt=sorted([(score-abs((u if longx else v)-s)*.86,u,v,side,w) for score,u,v,side,w in cand if side==face and abs((u if longx else v)-s)<11],reverse=True)
        if not opt:continue
        _,u,v,side,w=opt[0]
        if any((a-u)**2+(c-v)**2<121 for _,a,_,c,*q in placed):continue
        add_side(f,u,v,side,1 if not w else 2,'按楼长和单元间距推定',str(j+1)+' 单元' if row['category'] in ['家属楼','家属红楼','公寓'] else '',4)
        placed.append(entries[-1])
 elif f.g.area>1700 and len(placed)<3:
    # Accept a public approach when a crossing stops close to a large facade.
    cx,cz=f.xy
    alts=[]
    for sc,u,v,side,w in cand:
        if any((a-u)**2+(c-v)**2<16**2 for _,a,_,c,*q in placed):continue
        dx,dz=dirs[side];cost=distance[v+Z0+dz*4,u+X0+dx*4]
        sc-=.16*abs((cx-u) if dz else (cz-v))
        if cost<5 and w and not any(e[4]==side for e in placed):alts.append((sc,u,v,side))
    if alts:
        sc,u,v,side=max(alts)
        add_side(f,u,v,side,2,'与邻近道路接合的辅助门，推定',span=4)
def details():
 global distance
 distance=cv2.distanceTransform((L.road==0).astype('u1'),cv2.DIST_L2,3)
 landmarks()
 for row in info:
    f=F[row['id']];ix=C.num(f)
    if ix in annexes or ix in specials:continue
    if row['method'] in ('专项重建','专门建模','校门附属','施工区示意'):continue
    if row['category'] not in resident and f.g.area<1700:continue
    doors_by_address(f,row,build_candidates(f))
 # Continuously paved main paths at the large passages. Stairs to surrounding open areas.
 for x,z,xx,zz in [(624,-56,630,-69),(755,-65,759,-54),(561,11,570,16),(813,13,824,17)]:
    passage(x,z,xx,zz,0,4,'gray_concrete')
 for xx in [-454,-430,-413]:
    for j in range(2):
        if get(xx+j,1,-328)==0 and not L.watermask[-328+Z0,xx+j+X0]:put(xx+j,0,-328,SD)
 # North and west quadrant room signs and public access to the six old teaching blocks.
 for ix in [334,335,336,345,352,354,355,358,361,362,369,377,466]:
    r=next(a for a in info if a['id']==C.index(ix));x,z,side=r['entry'];dx,dz=dirs[side]
    if ix in [334,336]:continue
    if get(x+2*dx,4,z+2*dz)==0 and get(x+2*dx,3,z+2*dz)==0:
        board(x+dx,4,z+dz,side,r['name'][:10],5,DK)
 status('Entrances: '+str(len(entries)))
def clean_after():
 # Preserve the intended door on both halves of the block; remove approach clutter only.
 n=0
 for id,x,h,z,face,width,source in entries:
    if id not in F:continue
    f=F[id]
    if h!=0 or C.num(f) in specials|annexes:continue
    dx,dz=dirs[face]
    for p in [0,1] if width>=2 else [0]:
        u=x+p*abs(dz);v=z+p*abs(dx)
        if '_door[' not in palette[get(u,h+1,v)]:continue
        for i in range(-2,4):
            a,c=u+dx*i,v+dz*i
            if i==0 or not inside(a,c,4):continue
            if i>0 and L.building[c+Z0,a+X0]>0:continue
            if i<0 and not f.g.buffer(.5).contains(Point(a,c)):continue
            for j in [1,2]:
                name=palette[get(a,h+j,c)]
                if name=='air' or '_door[' in name or name.startswith('light['):continue
                if 'stairs[' in name and 'half=bottom' in name:continue
                if 'log' in name and get(a,5,c):continue
                if ('leaves' in name or 'grass' in name or 'fence' in name or 'flower' in name or 'bamboo' in name or 'stairs[' in name or 'pane' in name or 'bookshelf' in name or 'slab' in name):
                    put(a,h+j,c,air);n+=1
 tables['调整门口遮挡']=n

def targeted():
 # Old court. Maintain the outside wall and add the lateral openings onto the same courtyard.
 for ix,x,z,face in [(325,-118,-172,east),(329,-98,-173,west),(332,-66,-178,east),(238,184,-475,south)]:
    gate(x,z,face,0,2,2,2,'spruce',False,step=SD,id=C.index(ix),src='内院通道补口，位置推定',outside=True)
 for x,z,xx,zz in [(-120,-174,-114,-171),(-102,-174,-96,-171),(-68,-179,-60,-177),(175,-476,186,-473)]:
    passage(x,z,xx,zz,0,2,SD)
 for x in [-118,-98,-66]:door(x,1,{-118:-172,-98:-173,-66:-178}[x],east if x!=-98 else west,'spruce','left',True)
 passage(-122,-164,-121,-161,0,2,SD)
 passage(-93,-164,-92,-161,0,2,SD)
 passage(-76,-155,-75,-150,0,2,SD)
 for u in range(168,176):
    passage(u,-485,u,-484,0,3,SD)
 passage(168,-484,169,-468,0,4,SD)
 passage(169,-469,181,-468,0,3,SD)
 passage(-69,630,-68,635,0,2,AN)
 passage(-72,631,-62,632,0,2,AN)
 gate(-72,632,east,0,2,2,0,'spruce',True)
 passage(-69,627,-50,628,0,2,AN)
 passage(-55,624,-54,629,0,2,AN)
 door(-55,1,624,south,'oak','left',True)
 # Side entrances by the law library and the athletics hall.
 gate(354,185,north,0,2,3,3,'dark_oak',True,step=SC)
 passage(696,-317,702,-308,6,3,SD)
 gate(699,-311,south,6,3,3,2,'dark_oak',True,step=SC)
 for ix,cx in [(687,679),(688,705)]:
    ixid=C.index(ix)
    entries[:]=[d for d in entries if d[0]!=ixid]
    passage(cx-1,530,cx,531,0,2,SC)
    passage(cx,529,cx,534,0,2,SC)
    gate(cx,532,south,0,1,2,1,'birch',True,step=SC,id=ixid,src='门房开口，推定',outside=True)
    for row in info:
        if row['id']==ixid:row.update(entry=(cx,532,south),category='门房',name='东南门岗亭',levels=1,height=4)
 for x,z,side in [(8,-286,south),(13,-286,south),(18,-286,south)]:
    door(x-1,3,z,side,'dark_oak','left',True);door(x+1,3,z,side,'dark_oak','right',True)
 # Remove the shelf blocking the transition out of G room when returning to the upper corridor.
 # A clear pedestrian link from the old section to the common entrance.
 for z in (-451,-450):
    passage(32,z,42,z,0,2,WO)
 gate(34,-451,west,0,2,3,1,'dark_oak',True,step=WO)
 for y in [0,5,10]:
    passage(-36,-481,-34,-479,y,3,SC)
    door(-36,y+1,-480,north,'dark_oak','left',True)
    door(-34,y+1,-480,north,'dark_oak','right',True)
 # Fix the central gate bay and the matching internal entry without changing the link coordinates.
 for dx in [-25,-26]:
    for z in [-451,-452]:post(dx,z,1,2,air)
 for zz in [-454,-449]:
    door(-25,1,zz,east,'dark_oak','left' if zz==-454 else 'right',True)

def vertical():
 # Target changed floorplans. A straight flight with side return aisle stays navigable
 # when the 3.2 m storey height rounds alternately to three and four voxels.
 import heapq
 restricted=C.seq('17-20 32 70 107 148 175 207 241 336-337 358 463 488 555 556 574 585-587 617 621 623 165 699 754')
 for ix in sorted(restricted):
    f=F[C.index(ix)];lev=floors[f.id][:-1];m,p,x0,z0=floorframe(f,7)
    if len(lev)<2:continue
    hgt=max(np.diff(lev));r=next(t for t in info if t['id']==f.id)
    gx,gz,face=r['entry'];dx,dz=dirs[face];hh,ww=m.shape
    depth=cv2.distanceTransform(m,cv2.DIST_C,3)
    opt=[]
    for sideways in (True,False):
        ext=hgt+4
        box0=(5,ext) if sideways else (ext,5)
        fit=cv2.erode((depth>=2).astype('u1'),np.ones(box0,'u1'))
        j,i=np.nonzero(fit)
        if not len(i):continue
        cost=np.hypot((i+x0-gx),(j+z0-gz))*.63-depth[j,i]*1.8
        if ix==70:cost+=np.abs(i+x0-470)*2
        if ix==336:cost+=np.abs(j+z0+55)
        if ix in [17,18,19,20]:cost+=np.abs(j+z0+1253)*.5
        best=np.argmin(cost)
        opt.append((cost[best],int(i[best]-(ext//2 if sideways else 2)),int(j[best]-(2 if sideways else ext//2)),sideways))
    if not opt:continue
    _,i0,j0,hor=min(opt)
    def xy(a,t):return (i0+x0+(a if hor else t),j0+z0+(t if hor else a))
    for j,h in enumerate(lev):
        for a in range(0,hgt+4):
            for t in range(5):
                x,z=xy(a,t)
                post(x,z,h+1,h+2,air)
                put(x,h,z,SC if t!=0 else 'polished_andesite')
                if a==1 and t==0:put(x,h,z,SL)
    # At grade, open the most direct interior route to the flight without crossing exterior walls.
    source=xy(0,2);x,z=source
    gi,gj=gx-x0,gz-z0;end=None
    costmap=np.full(m.shape,1e9,'f');costmap[z-z0,x-x0]=0
    queue=[(0,x-x0,z-z0)];pred={}
    while queue:
        cost,u,v=heapq.heappop(queue)
        if cost>costmap[v,u]:continue
        if abs(u-gi)+abs(v-gj)<=1:
            end=(u,v);break
        for du,dv in dirs.values():
            ii=u+du;jj=v+dv
            if m[jj,ii]==0 or (depth[jj,ii]<2 and abs(ii-gi)+abs(jj-gj)>3):continue
            t=get(ii+x0,1,jj+z0)
            new=cost+(1 if not t or '_door[' in palette[t] else 4)
            if new<costmap[jj,ii]:
                costmap[jj,ii]=new;pred[ii,jj]=(u,v);heapq.heappush(queue,(new,ii,jj))
    while end:
        u,v=end;x=u+x0;z=v+z0
        if '_door[' not in palette[get(x,1,z)]:post(x,z,1,2,air)
        put(x,0,z,SC)
        end=pred.get(end)
    for zlo,zhi in zip(lev,lev[1:]):
        for a in range(zhi-zlo):
            for t in (1,2):
                x,z=xy(2+a,t)
                post(x,z,zlo+1,zhi,air)
                put(x,zlo+a+1,z,stair('smooth_quartz',east if hor else south))
        x,z=xy(2,1);flights.append((x,z,'east' if hor else 'south',zlo,zhi,2))
    if ix in (17,18,19,20,70):
        ax,az=xy(0,4)
        sp=south if hor else east
        for u,w in [(ax,az),(ax+2 if hor else ax,az if hor else az+2)]:
            if depth[w-z0,u-x0]<3:continue
            # An open metal-lined wall tile alongside the landing doubles as a lift control.
            for h in lev:
                put(u,h,w,'gold_block')
                put(u,h+1,w,air);put(u,h+2,w,air)
                put(u,h+1,w-1 if not hor else w,'air')
                if h==0:plaque(u,h+2,w,sp,'电梯',1.3,'#ffe19b',-14540254)
            elevators.append([u,w,list(map(int,lev)),sp]);break
    tables['补建楼梯间']+=1

def ramps():
 # Main courtyard in front of the West Section. Keep the east-west footways next to the long pool clear.
 for u in range(-18,17):
    for z in (-457,-456,-448,-447):
        if 'trapdoor' in palette[get(u,1,z)] or 'stairs' in palette[get(u,1,z)]:put(u,1,z,0)
        if get(u,1,z)==0:put(u,0,z,'polished_granite' if z%2==0 else SD)
 # Give two complete sides to the bench rather than placing a seat on the arrival mark.
 for x in (-13,9):
    for z in [-460,-444]:
        passage(x-2,z,x+2,z,0,2,SD)
        bench(x,z,south if z<-452 else north,5)
 # West-facing New Tsinghua Hall entrance, with half-metre treads.
 for i in range(5):
    x=392+i
    h=1+i//2 if i<4 else 2
    fill(x,1,-60,x,4,-42,air)
    if h>1:flat(x,-60,x,-42,h-1,AN)
    flat(x,-60,x,-42,h,'smooth_stone_slab' if i in (0,2) else SD)
 for j in range(12):
    z=-294-j
    h=1+j//2
    fill(691,1,z,707,7,z,air)
    if h>1:fill(691,1,z,707,h-1,z,AN)
    flat(691,z,707,z,h,'smooth_quartz_slab' if j%2==0 else Q)
 # Leave the lobby pass through the podium open to the lower gym level.
 passage(696,-308,702,-300,0,3,SD)
 for j in range(12):
    z=-294-j;h=1+j//2
    if h<4:
        if h>1:fill(691,1,z,707,h-1,z,AN)
        flat(691,z,707,z,h,'smooth_quartz_slab' if j%2==0 else Q)
    else:
        flat(691,z,707,z,h,'smooth_quartz_slab' if j%2==0 else Q)
 # Walkable side stair to avoid the overhanging main landing.
 for k in range(12):
    z=-293-k;h=1+k//2
    fill(687,1,z,690,8,z,air)
    if h>1:fill(687,1,z,690,h-1,z,AN)
    flat(687,z,690,z,h,'smooth_quartz_slab' if k%2==0 else Q)
 for xx in range(688,692):passage(xx,-305,xx,-302,0,3,SD)
 # At the lower entrance the secondary door is not part of the stairs.
 passage(668,-306,671,-297,0,3,SD)
 gate(669,-302,south,0,2,3,2,'dark_oak',True,step=SD)
 entries[:]=[e for e in entries if not(e[0]==C.index(254) and e[2]==0)]
 remember(254,669,-302,south,0,2,'体育馆侧门，推定')
 # Access lanes through the low south wings of the main building.
 for xx in (674,682,690,694,698,706,714):
    passage(xx,-43,xx+1,-40,3,3,SC)
    passage(xx,-38,xx+1,-32,3,3,SC)
 # Actual physical openings from both sides of the Qiuzhen gallery. Keep the stairs free of decor.
 for x,z,xx,zz in [(-608,-404,-567,-402),(-662,-400,-660,-381)]:
    passage(x,z,xx,zz,0,3,SD)
