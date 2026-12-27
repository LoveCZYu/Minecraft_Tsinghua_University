"""Dining halls, shops in Zhaolanyuan and campus services."""
import catalog as C
from fine import *
from landmarks import hip
# index, above ground, basement, facade, approach, side, dining chair material
recipes={
1:(1,0,T1,-408,-1223,south,'oak'),
64:(3,1,T1,184,-1073,south,'blue'),
69:(4,1,W0,412,-1156,south,'lounge'),
77:(2,0,T1,713,-1154,south,'gray'),
82:(2,0,SD,852,-990,south,'blue'),
98:(2,0,BR,-151,-839,south,'oak'),
119:(1,0,BR,233,-776,south,'blue'),
159:(3,1,T1,-153,-632,south,'red'),
174:(2,0,BR,219,-606,west,'oak'),
179:(3,1,BR,323,-528,west,'white'),
185:(1,0,SC,398,-619,south,'blue'),
310:(2,0,T1,-272,-222,south,'lounge'),
313:(1,0,W0,-246,-116,east,'oak'),
418:(1,0,BR,-164,28,south,'red'),
487:(2,0,AN,-438,280,east,'white'),
493:(1,0,'brown_terracotta',-405,273,east,'oak'),
674:(2,0,T1,202,583,west,'gray'),
724:(1,0,T1,-201,702,south,'blue'),
784:(2,0,BR,943,855,south,'red')}
sites=set(recipes)|{535,541,542,308}
def namedoor(f,x,z,face,title,y=0,sz=3,style=DK,proof='入口方向依街道和照片估计'):
 m,x0,z0=localpoly(f,5)
 if face in (north,south):
    run=np.flatnonzero(m[:,x-x0]);z=z0+int(run[0 if face==north else -1])
 else:
    run=np.flatnonzero(m[z-z0,:]);x=x0+int(run[0 if face==west else -1])
 dx,dz=dirs[face]
 if title:
    for u in range(-4,5):
        for j in range(2):
            put(x+dz*u+dx*j,y+4,z+dx*u+dz*j,style)
    for u in (-3,3):post(x+u*dz+dx,z+u*dx+dz,y+1,y+3,style)
    plaque(x+dx,y+4,z+dz,face,title,min(2.48,29/max(1,len(title))),'#fff3dc')
    for u in (-2,2):put(x+u*dz+dx,y+3,z+u*dx+dz,FG)
 gate(x,z,face,y,sz,3,2,'dark_oak',True,step=SD,id=f.id,src=proof,outside=True)
 for k in range(2,9):
    u=x+dx*k;v=z+dz*k
    if L.road[v+Z0,u+X0] or L.watermask[v+Z0,u+X0] or L.building[v+Z0,u+X0]:break
    for i in [-1,0,1]:
        q=u+i*abs(dz);r=v+i*abs(dx);put(q,y,r,'smooth_stone')
        L.zone[r+Z0,q+X0]=1
 return (x,z,face)
def buffet(x,z,X,Z,y,face=south):
 along=face in (north,south)
 rx,rz=dirs[face]
 length=max(X-x,Z-z)+1
 for i in range(length):
    a=x+i if along else x;v=z if along else z+i
    furni(a,y+1,v,'counter',face)
    if i%6==0:post(a,v,y+1,y+4,AN)
    else:
        put(a,y+2,v,'glass_pane[east=true,west=true]' if along else 'glass_pane[north=true,south=true]')
        if i%2:put(a-rx,y+1,v-rz,'smooth_stone')
    if i%6==3:
        board(a,y+3,v,face,('面点','小炒','主食','汤粥','茶饮','风味')[(i//6)%6],5,'dark_prismarine','#fef6df',1.7)
        put(a,y+4,v,FG)
 tables['售餐柜台段']+=1
def dining(x,z,X,Z,y,seat0):
 for v in range(z+1,Z-1,4):
    for u in range(x,X+1):
        if (u-x)%5<3:
            if any(get(u,y+1,q) for q in (v-1,v,v+1)):continue
            furni(u,y+1,v,'meal' if u%4==1 else 'desk')
            chair(u,y+1,v+1,north,seat0);chair(u,y+1,v-1,south,seat0)
    for u in range(x,X+1,10):put(u,y+4,v,'light[level=13]')
def banquet(x,z,y,r=2):
 circle(x,z,r,y+1,'smooth_quartz')
 put(x,y+2,z,'potted_red_tulip')
 for j in range(8):
    a=math.pi*j/4;xx=round((r+1)*math.cos(a));zz=round((r+1)*math.sin(a))
    seat0=east if xx<0 else west
    if abs(xx)<abs(zz):seat0=north if zz>0 else south
    chair(x+xx,y+1,z+zz,seat0,'red')
 chain(x,z,y+3,y+4)
def cooking(f,ix,levels,seat0):
 m,x0,z0=localpoly(f,5)
 d=cv2.distanceTransform(m,cv2.DIST_C,3)
 zc,xc=np.unravel_index(d.argmax(),d.shape)
 cx=int(xc+x0);cz=int(zc+z0)
 x,z,X,Z=map(int,f.bounds)
 for y in levels[:-1]:
    # Find a serving wall along a true run of the floor plan.
    best=None
    for j in range(2,d.shape[0]-2):
        xs=np.flatnonzero(d[j]>=3)
        if len(xs)<10:continue
        for sb in np.split(xs,np.flatnonzero(np.diff(xs)>1)+1):
            if len(sb)<9:continue
            score=len(sb)*.7-min(abs(j-9),abs(j-d.shape[0]+8))*.7
            if best is None or score>best[0]:best=(score,x0+int(sb[0])+1,z0+j,x0+int(sb[-1])-1)
    bz=cz-4
    if best:
        _,a,bz,c=best
        buffet(a,bz,c,bz,y,south if bz<cz else north)
        for u in [a+1,c-1]:
            if c-a>14:furni(u,y+1,bz+(2 if bz<cz else -2),'vendor')
    for zz in range(z+3,Z-2,5):
        if abs(zz-bz)<4:continue
        for xx in range(x+2,X-1):
            if d[zz-z0,xx-x0]<3 or (xx-x)%5>2 or abs(xx-cx)<=2 or abs(zz-cz)<=2:continue
            furni(xx,y+1,zz,'meal' if (xx+zz)%3==0 else 'desk')
            chair(xx,y+1,zz+1,north,seat0)
            chair(xx,y+1,zz-1,south,seat0)
    for zz in range(z+4,Z,8):
        for xx in range(x+3,X,10):
            if d[zz-z0,xx-x0]>3:
                if ix in [119,185]:put(xx,y+4,zz,'cyan_concrete')
                if abs(xx-cx)>3 and abs(zz-cz)>3:
                    post(xx,zz,y+1,y+4,P)
                else:put(xx,y+4,zz,'light[level=14]')
    if y<0:
        for u in range(cx-4,cx+4):furni(u,y+1,cz-4,'counter')
        signtext={64:'清青休闲',69:'紫荆园  B1',179:'清青快餐',159:'天猫校园 · 库迪咖啡'}[ix]
        board(cx,y+3,cz-4,south,signtext,7,'dark_oak_planks')
    if ix==159 and y==0:
        for xx in range(-182,-162,5):
            for zz in [-644,-640,-637]:
                for u in range(xx,xx+3):
                    post(u,zz,1,2,air)
                furni(xx,1,zz,'desk');chair(xx+1,1,zz,west,'lounge')
        board(-172,4,-637,south,'清青咖啡',7,WT)
        board(-154,4,-682,south,'清青永和',7,'red_terracotta')
    if ix==174 and y==5:board(cx,8,cz,south,'清青牛拉',7,DK)
    if ix==179 and y==10:
        board(cx,13,cz,south,'教师餐厅',7,NW)
        for k in (-8,8):
            if d[zc+k,xc]>4:banquet(cx,cz+k,y,2)
    if ix==310 and y==0:
        disc(cx,cz,8,5,4,'lime_terracotta',1)
        disc(cx,cz,7,4,4,'smooth_quartz_slab[type=top]',1)
    if ix==119:
        for zz in range(z+3,Z,5):
            for xx in range(x+3,X,6):
                if d[zz-z0,xx-x0]>2:flat(xx,zz,xx+2,zz,4,'light_blue_concrete')
 # Open cross aisles and trays.
 for y in levels[:-1]:
    for u in range(max(x+2,cx-8),min(X,cx+10)):
        if d[cz-z0,u-x0]>1:passage(u,cz-1,u,cz+1,y,3)
 if len(levels)>2:
    for a in levels[:-2]:travel(cx,cz-2,south,a,a+5,3)
    if d.max()>10:lift(cx+6,cz+3,levels[:-1],west,'电梯')
 return cx,cz
def restaurant(ix,recipe):
 f=F[C.index(ix)];above,sub,mat,x,z,side,seat0=recipe
 levels=list(range(-5*sub,5*above+1,5))
 head=f.name or C.newname.get(ix,'')
 if ix==784:head='融园食堂'
 blockwing(f,levels,mat,AN,BL,PG,SC,5,SD,1)
 cx,cz=cooking(f,ix,levels,seat0)
 top=above*5
 if ix in [64,69]:
    # Glazed banding at both curving dining-room facades.
    x1,z1,x2,z2=map(int,f.bounds)
    m,x0,z0=localpoly(f,4);j,i=np.nonzero(m-inner(m))
    sx=i+x0;sz=j+z0
    good=sz>cz-3 if ix==69 else ((sx>cx)|(sz>cz))
    pz,px=sz[good]+Z0,sx[good]+X0
    for h in range(0,top,5):
        V[Y0+2+h:Y0+5+h,pz,px]=b('cyan_stained_glass')
        V[Y0+h+1,pz,px]=b(W0 if ix==69 else T1)
        for offset in (-1,0,1):
            for v in range(x1+3,x2-2,7):
                if not (sx==v).any():continue
                zmax=int(np.max(sz[sx==v]))
                if offset==0:post(v,zmax,h+1,h+4,mat)
    if ix==69:
        for v in [392,405,418]:
            flat(v,-1200,v+9,-1189,top+1,'daylight_detector')
            for j in range(-1199,-1189,3):flat(v,j,v+9,j,top+1,'light_blue_stained_glass')
    if ix==64:
        for k in range(5):flat(178+k,-1098,195+k,-1088,top+1,'daylight_detector')
 if ix==487:
    for j in range(5):
        r=8-j;flat(-475,270+j,-436,288-j,top+j,'smooth_stone_slab')
        for xx in range(-475,-436,6):flat(xx,270+j,xx,288-j,top+j,'light_blue_stained_glass')
    top+=4
 if ix in [313,418]:
    a,r,X,R=map(int,f.bounds)
    if ix==313:hip(a,r,X,R,top+1,'deepslate_tiles',2.45)
    else:
        m,x0,z0=localpoly(f,4);p=V[:,z0+Z0:z0+Z0+m.shape[0],x0+X0:x0+X0+m.shape[1]]
        d=cv2.distanceTransform(m,cv2.DIST_C,3)
        for j in range(5):p[Y0+top+j,d>=max(1,j*2)]=b('stone_bricks')
    top+=5
 ent=namedoor(f,x,z,side,head,0,3,DK if ix not in [69,159,584] else 'purple_concrete')
 ex,ez,face=ent;dx,dz=dirs[face]
 for j in range(1,12):
    u=ex-dx*j;v=ez-dz*j
    if not f.g.contains(L.geo.Point(u,v)):break
    if abs(cx-u)<4 and cz-2<=v<=cz+3:break
    passage(u,v,u+abs(dz),v+abs(dx),0,3,SC)
 if ix in (64,69,159,174,179,185,487,119):
    # Second public exit selected on the opposite side where the wing has street clearance.
    namedoor(f,cx,cz,opp[side],'',0,2)
 if ix in [64,69,159,174,179,185,487,310,77,82,784,119,313]:
    route(head,ex+dx*9,ez+dz*9,opp[side],0,-16,'食堂')
 if ix in [64,69,159,174,179,119]:
    route(head+' · 堂食',cx-2,cz+1,north,0,3,'餐厅内部')
 meta(f.id,'校园餐饮',top+1,above,ent,head,'校饮食服务中心餐厅图文、OSM、外观影像')
 tables['重建餐厅']+=1
def lan():
 f=F[80716852]
 blockwing(f,[0,5,10,15],BR,'polished_granite',SG,PG,SC,6,SD)
 for x in range(24,68):
    z=round(261+(x-23)*5/45)
    for h in (0,5,10):
        post(x,z,h+1,h+4,BR)
        if x%7!=0:
            post(x,z,h+2,h+4,SG)
            put(x,h+3,z,'gray_stained_glass')
        if x%7==0:post(x,z-1,h+1,h+4,BR)
 for z in range(267,296):
    xx=round(68-(z-266)*3/34)
    for h in [0,5,10]:
        if (z-265)%6==0:
            post(xx,z,h+1,h+4,BR)
        else:post(xx,z,h+2,h+4,SG)
 # Community shopping centre: market on the ground level, Lan Yuan occupying levels two and three.
 tile(26,268,63,292,0,SC,SD,5)
 for z in (271,277,283,289):
    for x in (28,35,47,54):
        flat(x,z,x+4,z+1,1,'spruce_planks')
        for i in range(5):
            put(x+i,2,z,['melon','pumpkin','moss_block','hay_block','red_wool'][(i+z)%5])
            put(x+i,2,z+1,['orange_concrete','lime_wool','green_wool','red_wool','melon'][(i+x)%5])
        flat(x,z,x+4,z+1,4,'birch_slab[type=top]')
 for x in [28,33,38,51]:furni(x,1,268,'service',north)
 for x in [58,62,65]:post(x,267,1,4,P)
 for j,h in enumerate((5,10)):
    tile(25,269,63,292,h,WO if j else SC,SD,8)
    buffet(28,270,53,270,h)
    dining(28,275,52,289,h,'red' if j else 'white')
    for z in (274,285):
        room(54,z,63,z+9,h,5,'stripped_spruce_wood')
        gate(54,z+5,west,h,2,2,0,'dark_oak',True,name='雅间')
        banquet(59,z+4,h,2)
        fill(56,h+2,z,62,h+3,z,SG)
    for x in (27,47):
        for z in [273,291]:
            plants(x,z,h)
    for x in range(28,58,6):put(x,h+4,282,FG)
    board(57,h+3,272,south,'澜园  ·  '+('三层' if j else '二层'),7,NW)
 # Separate east stair lobby serves the upper floors.
 for h in [0,5]:
    travel(61,267,south,h,h+5,2)
 for y in [0,5,10]:
    passage(60,273,65,273,y,3,SC)
    passage(59,266,60,273,y,3,SC)
    passage(26,282,52,283,y,3)
    passage(43,268,46,292,y,3)
 lift(30,292,[0,5,10],north,'澜园')
 e=namedoor(f,63,272,east,'澜园教工餐厅',0,3,'purple_concrete','澜园点位与东面街路，具体开间估计')
 namedoor(f,42,263,north,'清华园社区购物中心',0,4,'red_terracotta','商业街和生鲜市场点位')
 namedoor(f,53,263,north,'菜鲜果美',0,2,'green_terracotta')
 for u in [(63,272,67,273),(41,264,44,270),(52,266,53,269)]:passage(*u,0,3,SC)
 for z in range(268,284):
    xx=round(68-(z-266)*3/34)
    put(xx+1,6,z,'purple_concrete')
 fill(69,6,268,69,7,282,'purple_terracotta');sign(69,6.5,275,east,'澜园   教工餐厅',4.1,'#fffbea')
 for z in range(271,296,3):
    if z in (271,274):continue
    put(70,1,z,'cherry_fence_gate[facing=west,open=true,in_wall=false,powered=false]')
 for x in (28,37,49,59):
    flat(x,273,x+4,286,16,'smooth_stone_slab')
    for z in range(274,286,3):flat(x,z,x+3,z,16,'daylight_detector')
 keep0=(18,254,88,301);L.regionrect(L.special,*keep0)
 meta(f.id,'社区购物中心 · 一层市场及二、三层澜园',16,3,e,'澜园教工餐厅（清华园社区购物中心）','校饮食服务中心、经管学院新员工指南、OSM')
 route('澜园 · 街面',82,280,67,0,-15,'照澜院')
 route('澜园 · 二层',44,282,west,5,4,'照澜院')
 route('澜园 · 三层',44,284,north,10,4,'照澜院')
 route('社区购物中心',44,258,south,0,-9,'照澜院')
 tables['重建餐厅']+=1

def stores():
 f=F[80716853];blockwing(f,[0,5,9,13],BR,T,SG,PG,SC,6,SD)
 # Shopfronts follow the actual slant of the street and GEODATA point order.
 shops=[(-27,-17,'照澜院便利店','green_concrete'),(-16,-2,'中国建设银行','blue_concrete'),(-1,6,'南波碗','lime_terracotta'),(7,15,'霸王茶姬','red_terracotta'),(16,31,'麦当劳','red_concrete'),(32,40,'必胜客','red_terracotta'),(41,54,'同仁堂',DK),(55,66,'李先生牛肉面','red_concrete')]
 for a,c,t,color in shops:
    x=(a+c)//2;z=round(235+.109*(x+34))
    for xx in range(a,c+1):
        zz=round(235+.109*(xx+34))
        post(xx,zz,1,3,SG if xx%4 else DK);post(xx,zz-1,1,3,air)
        flat(xx,zz,xx,zz+1,4,color);put(xx,5,zz+1,'smooth_stone_slab')
        if xx%3==1:put(xx,3,zz+1,'sea_lantern')
    fill(a,1,z-15,a,4,z,BR)
    for xx in range(a+2,c):
        furni(xx,1,z-11,'service' if (xx-a)%5==0 else 'counter')
    if t=='同仁堂':
        shelving(a+2,z-9,c-2,z-3,1,'z',3,2)
        for xx in range(a+2,c-2,3):furni(xx,1,z-7,'desk')
    elif t=='中国建设银行':
        for u in range(a+2,c,3):furni(u,1,z-7,'printer');chair(u,1,z-5,north,'blue')
    elif t=='照澜院便利店':shelving(a+2,z-8,c-2,z-3,0,'z',3,2)
    else:
        dining(a+2,z-9,c-2,z-4,0,'red' if '麦' in t else 'white')
        for xx in range(a+1,c-1,3):put(xx,3,z-11,'ochre_froglight')
        if '茶' in t:
            for xx in range(a+1,c):furni(xx,1,z-6,'counter')
    gate(x,z,south,0,2,3,2,'dark_oak',True,step=SD,id=f.id,src='商户位置对照，具体门扇推定',outside=True)
    passage(x,z-9,x+1,z-2,0,2,SD)
    plaque(x,4,z+1,south,t,min(2.2,(c-a)*3/len(t)),'#ffeb9c' if t in ('麦当劳','同仁堂') else '#ffffff')
    markers.append((t,x,z,0,south))
 for h in (5,9):
    deskrows(-25,215,56,229,h,'desk','gray')
    strip(-24,213,58,229,h+4)
 for y in [0,5]:travel(-13,210,east,y,9 if y else 5,2)
 namedoor(f,9,205,north,'照澜院商业街',0,3,'brown_terracotta')
 for v in [214,221]:
    for xx in [-26,-5,16,37,58]:flat(xx,v,xx+8,v+2,14,'daylight_detector')
 tile(-26,245,64,251,0,AN,SD,7)
 route('照澜院商业街',18,251,north,0,-9,'照澜院')
 meta(f.id,'沿街商业及服务',14,3,(23,241,south),'照澜院商业街 · 北侧商铺','校方校园生活手册、商业评价表及 OSM')
 f=F[80716851];blockwing(f,[0,5,10],T1,PG,'light_gray_stained_glass',AN,SC,5)
 namedoor(f,-8,255,north,'北京银行',0,3,'red_concrete')
 namedoor(f,-25,277,west,'生活服务',0,2,'brown_terracotta')
 for xx in [-21,-14,-7,0,6]:
    for j in range(-2,3):furni(xx+j,1,266,'service',north)
    for z0 in (260,263):
        for k in (-1,0,1):chair(xx+k,1,z0,south,'blue')
 for zz in [260,262,264]:furni(9,1,zz,'printer',west)
 for xx in range(-22,9,4):
    for z0 in [274,280,285]:
        put(xx,2,z0,'light_gray_stained_glass');furni(xx,1,z0,'counter')
        chair(xx,1,z0+1,north,'red')
 deskrows(-22,258,9,285,5,'desk','gray')
 travel(-3,271,south,0,5,2)
 meta(f.id,'银行与生活服务',11,2,(-8,254,north),'照澜院商业街 · 西南侧服务楼','公开商业点位，室内估计')
 f=F[C.index(308)];blockwing(f,[0,5],BR,AN,BL,AN,WO,4);x,z,side=namedoor(f,-376,-91,south,'1911 咖啡',0,2,'dark_oak_planks')
 for xx in range(-381,-370):furni(xx,1,-99,'counter')
 dining(-380,-97,-371,-94,0,'oak')
 hip(-383,-101,-369,-90,5,'stone_bricks',3,False)
 meta(f.id,'咖啡厅',8,1,(x,z,side),'1911 咖啡','OSM 地点及卫星外轮廓')
def build():
 for ix,spec in recipes.items():restaurant(ix,spec)
 stores();lan()
 status('Campus food service and Zhaolan shopping street complete')
