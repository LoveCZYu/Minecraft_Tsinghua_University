"""North and west athletic venues; skating and activity hall elevations are referenced to campus grade."""
from fine import *
from curves import xbar,panel
from sports import match
from landmarks import lanterns
def rink():
 # 60 by 30 m ice rink, south entry from the lower lounge.
 y=-14;cx=762;cz=-710
 flat(724,-733,811,-681,y,SC)
 rounded=np.zeros((31,61),'u1')
 cv2.rectangle(rounded,(0,7),(60,23),1,-1);cv2.rectangle(rounded,(7,0),(53,30),1,-1)
 for i in (7,53):
    for j in (7,23):cv2.circle(rounded,(i,j),7,1,-1)
 border=rounded-inner(rounded)
 for zz,xx in zip(*np.nonzero(rounded)):
    x=732+xx;z=-725+zz
    put(x,y,z,'packed_ice')
    if border[zz,xx]:
        put(x,y+1,z,'white_concrete')
        post(x,z,y+2,y+3,'glass')
        put(x,y+4,z,rail('x' if zz in (0,30) else 'z'))
 for u in [-21,-13,0,13,21]:
    flat(cx+u,-724,cx+u,-696,y,'red_concrete' if u in (-21,0,21) else 'blue_ice')
 circle(cx,cz,4,y,'light_blue_concrete',1)
 for i in [-1,1]:
    for j in [-1,1]:
        circle(cx+18*i,cz+7*j,3,y,'pink_terracotta',1)
        put(cx+18*i,y,cz+7*j,'red_terracotta')
    x=cx+26*i
    for w in [-1,1]:post(x,cz+w,y+1,y+2,'red_concrete')
    flat(x,cz-1,x,cz+1,y+2,'red_concrete')
    flat(x+i,cz-1,x+i,cz+1,y+1,rail('z','white_stained_glass_pane'))
 passage(760,-695,764,-695,y,4,'blue_ice')
 for j in [0,1,2,3]:
    for x in range(735,790):
        z=-727-j
        post(x,z,y+1,y+j+1,AN)
        if x%9>1:chair(x,y+j+2,z,south,'blue')
 for j in range(-724,-694,5):
    flat(732,j,793,j,y+8,'sea_lantern')
    flat(732,j+1,793,j+1,y+8,'smooth_quartz_slab[type=top]')
 for i in range(738,792,10):
    flat(i,-726,i,-694,y+7,'iron_block')
 for x in [747,761,775]:
    post(x,-728,y+4,y+7,'black_concrete')
    board(x,y+6,-728,south,'清华大学 · 冰上运动中心',9,DK,'#f1faff',2.2)
 for x in (731,748,767,787):
    for i in range(12):
        post(x+i,-681,y+1,y+2,'light_gray_concrete')
        put(x+i,y+2,-682,'iron_trapdoor[half=top]')
    bench(x+4,-685,north,7)
 for x in [722,806]:lift(x,-686,[-14,-5,0,6],north,'北体育馆')
 for yy in (-14,-5):
    travel(724,-689,east,yy,-5 if yy==-14 else 0,3)
    travel(807,-700,north,yy,-5 if yy==-14 else 0,3)
 # Open aisle to viewing gallery, skate rental, warm-up rooms.
 passage(716,-692,805,-691,y,4,SD)
 for j in range(7):
    furni(740+j,y+1,-687,'counter')
 board(743,y+3,-687,north,'冰具服务',7,DK)
 route('地下冰场',762,-692,north,y,6,'北体育馆')
 route('冰球看台',754,-726,south,y,6,'北体育馆')
def training():
 # Blue and orange glass-backed squash courts, fitness, fencing and table tennis.
 y=-5
 for idx in range(4):
    x=681+idx*8;z=-726
    tile(x,z,x+7,z+11,y,'birch_planks','oak_planks',3)
    walls(x,z,x+7,z+11,y+1,y+4,'orange_terracotta' if idx<2 else 'blue_concrete')
    flat(x,z+1,x,z+10,y+2,'red_terracotta')
    glazewall(x,z+11,x+7,z+11,y+1,y+4,'light_blue_stained_glass',5,AN)
    gate(x+3,z+11,south,y,1,2,0,'birch')
    flat(x+1,z+5,x+6,z+5,y,W0)
    flat(x+3,z+5,x+3,z+10,y,W0)
    board(x+3,y+4,z+11,south,'壁球 0'+str(idx+1),5,DK)
 for u in range(681,712,4):
    for v in [-704,-698,-692]:furni(u,y+1,v,'gym',north)
 for xx in (684,692,700,708):
    flat(xx,-688,xx+1,-680,y,'light_blue_concrete')
 for z in (-709,-690):board(693,-1,z,south,'体能训练  ·  B1',11,WT)
 for zz in range(-723,-692,6):
    for xx in range(741,796,7):
        flat(xx-1,zz-2,xx+1,zz+2,y+1,'blue_concrete')
        flat(xx-1,zz,xx+1,zz,y+2,rail('x','white_stained_glass_pane'))
        flat(xx-1,zz+2,xx+1,zz+2,y+1,'cyan_concrete')
        flat(xx-1,zz-2,xx+1,zz-2,y+1,'cyan_concrete')
        for i in (-2,2):put(xx+i,y+3,zz,'light[level=15]')
 for xx in range(741,802,8):
    for zz in range(-729,-692,7):
        diag(xx,y+1,zz,xx+2,-1,zz,'light_gray_concrete')
        diag(xx+2,-1,zz,xx+4,y+1,zz,'light_gray_concrete')
        flat(xx,zz,xx+5,zz,-1,SL)
 for z in (-717,-709,-700,-693):
    flat(800,z,816,z,y,'white_terracotta')
    flat(800,z+1,816,z+1,y,'white_terracotta')
    flat(807,z,807,z+1,y,'red_wool')
 for i in (0,1):travel(713+i*11,-699,south,-5,0,2)
 for k in (-14,-5):
    for j in range(-730,-681,5):
        for xx in range(682,815,8):
            if k==-14 and -726<=j<=-695 and 732<=xx<=793:continue
            put(xx,k+8 if k==-14 else -1,j,SL)
 # Lower exercise floor and a simulated ski ramp, outside the ice-hall footprint.
 for j in range(24):
    flat(678,-729+j,697,-729+j,-14+j//4,'snow_block')
    for x in (678,697):post(x,-729+j,-14,-13+j//4,'red_concrete')
 for x in (705,712,719):
    for j in range(-727,-703,5):flat(x,j,x+3,j+2,-14,'blue_wool')
 route('乒乓球馆',738,-704,-88,-5,7,'北体育馆')
 route('壁球馆',694,-711,north,-5,0,'北体育馆')
def gym():
 f=byname['北体育馆'];id=f.id
 # Courts and roof masses from campus photo and roof image. Clear only this structure.
 clear(665,-744,825,-667,30)
 L.regionrect(L.special,660,-744,827,-664)
 fill(670,-14,-735,821,-1,-675,0)
 for y in (-14,-5,0):
    flat(670,-735,821,-675,y,SC if y==-14 else WB if y==-5 else SD)
    if y: walls(670,-735,821,-675,y+1,-6 if y==-14 else -1,AN)
 rink();training()
 # South lobby and the full height wall.
 walls(672,-734,822,-675,1,5,W0)
 flat(672,-734,822,-675,6,SD)
 for xx in [687,720,732,775,811]:
    glazewall(xx,-675,xx+9,-675,1,4,'cyan_stained_glass',3,DK)
 for xx in [680,704,743,775,794]:
    for z in [-730,-713,-695,-680]:post(xx,z,1,5,P)
 # East volume: barrel roof, steel crossing trusses and three tennis courts.
 walls(727,-732,820,-682,7,15,SC)
 for z in [-732,-682]:
    glazewall(727,z,820,z,7,11,'gray_stained_glass',4,DK)
    flat(727,z,820,z,12,AN)
 for x in [727,820]:glazewall(x,-730,x,-684,9,13,SG,4,DK)
 for dz in range(-25,26):
    rise=round(5.4*(1-(dz/25)**2))
    flat(726,-707+dz,821,-707+dz,16+rise,'smooth_quartz')
    if dz%6==0:flat(726,-707+dz,821,-707+dz,17+rise,'smooth_quartz_slab')
    for xx in range(731,821,9):
        put(xx,15+rise,-707+dz,'iron_block')
        if dz%6==0:post(xx,-707+dz,13,14+rise,'iron_bars')
        if dz%6==2:put(xx,14+rise,-707+dz,SL)
    for xx in (727,820):post(xx,-707+dz,15,15+rise,SC)
 flat(728,-731,819,-683,6,'blue_terracotta')
 for xx in (741,772,802):
    z=-706
    walls(xx-6,z-12,xx+6,z+12,6,6,W0)
    walls(xx-4,z-12,xx+4,z+12,6,6,W0)
    walls(xx-4,z-6,xx+4,z+6,6,6,W0)
    flat(xx,z-6,xx,z+6,6,W0);flat(xx-7,z,xx+7,z,7,rail('x'))
    for i in (-7,7):post(xx+i,z,7,8,DK)
    for v in range(-722,-688,3):put(xx+10,7,v,'blue_carpet')
 for x in [728,759,788,818]:flat(x,-731,x,-684,13,'iron_bars[north=true,south=true]')
 # West membrane canopy on eight masts, outdoor skating deck below.
 for j in range(10):
    r=round(22*max(.08,(1-j/11)**.7))
    disc(696,-706,r,round(r*1.17),7+j,Q)
 for i in range(8):
    t=i*math.pi/4;x=696+round(20*math.cos(t));z=-706+round(23*math.sin(t))
    post(x,z,1,13,'iron_block')
    diag(696,17,-706,x,12,z,'smooth_quartz')
    diag(696,16,-706,x,12,z,'iron_block')
 disc(696,-706,17,21,6,'light_blue_terracotta')
 disc(696,-706,15,19,6,W0,1)
 for x in (689,703):
    flat(x-3,-710,x+3,-708,6,'red_terracotta');flat(x,-707,x,-700,6,'red_terracotta')
 # Main gym and teaching activity floor.
 flat(733,-732,800,-693,0,WB)
 for xx in (742,764,786):match(xx,-712,7,13,'basketball')
 for x in [738,758,778,798]:flat(x,-733,x,-693,5,SL)
 for z in [-726,-718,-710,-702,-694]:
    bench(804,z,east,5,'warped')
    for x in range(807,819,3):furni(x,1,z,'gym')
 for a,z in [(678,-679),(710,-681),(731,-677)]:
    for x in range(a,a+4):furni(x,1,z,'service')
 # Continuous circulation, including lift openings and stairs between the two main levels.
 fill(715,6,-689,725,14,-677,air);flat(715,-692,726,-675,15,'light_gray_stained_glass')
 fill(716,1,-684,716,14,-676,T1)
 for j in range(2,14,3):flat(716,-684,716,-676,j,PG)
 sign(716,9,-680,east,'体育的迁移价值',3.1,'#6e3024')
 for i in [0,1]:travel(724+i*80,-690,east,0,6,2)
 for xx in (722,806):lift(xx,-686,[-14,-5,0,6],north,'北体育馆')
 for xx in [731,755,785]:gate(xx,-682,south,6,3,3,1,'birch',True)
 # Main stair to the upper vestibule and climbing wall on the SE.
 for xx in (727,733,739):gate(xx,-675,south,0,3,4,2,'dark_oak',True,step=SD,id=id,src='北体育馆外景及南侧广场',outside=True)
 flat(724,-676,743,-670,5,'gray_stained_glass')
 flat(723,-674,744,-674,6,DK)
 board(733,6,-674,south,'北 体 育 馆',11,DK,'#e5e6e5',3.6)
 for xx in range(781,803):
    z=-676
    post(xx,z,1,12,SC)
    for j in range(9):
        h=2+((xx*17+j*11)%40)*.235
        post3(xx+.3+(j%2)*.4,h,z+1.06,.23,.22,.17,['red_concrete',DK,'lime_concrete','blue_concrete','yellow_concrete'][(j+xx)%5])
 for xx in [681,695,711,760]:bench(xx,-669,south,5)
 # Beam lights mark the common path; restore the east and west exits.
 for zz in [-705,-720]:gate(822,zz,east,0,3,3,1,'birch',True,step=SD,id=id,src='侧门推定',outside=True)
 passage(718,-694,820,-692,0,3,SC)
 passage(725,-692,729,-673,0,3,SC)
 for x in (677,693,716,741,760,776,796,818):
    for z in range(-728,-676,8):put(x,5,z,SL)
 route('北体育馆',733,-651,north,0,-14,'北体育馆')
 route('网球馆二层',741,-690,north,6,0,'北体育馆')
 route('攀岩墙',791,-663,north,0,-17,'北体育馆')
 meta(id,'北体育馆 · 运动与冰场',22,2,(733,-675,south),ref='校方体育场馆图文、照片与屋面影像')
 floors[id]=[-14,-5,0,6,16]
def additions():
 # Two south-side stair entries besides the historic eastern colonnade of the West Gym.
 for xx,zz in [(-252,-437),(-235,-423)]:
    gate(xx,zz,south,0,3,3,2,'dark_oak',True,step=AN,id=226623363,src='步道抵达南翼',outside=True)
    board(xx,4,zz,south,'西体育馆',5,BR,'#ffefc9')
    passage(xx-1,zz-6,xx+1,zz-1,0,3,WO)
    passage(xx-1,zz+1,xx+1,zz+5,0,3,AN)
 for x,z in [(632,-685),(644,-685)]:
    gate(x,z,south,0,3,3,2,'dark_oak',True,step=AN,id=79699801,src='台阶及泳馆南侧翼楼',outside=True)
    flat(x-3,z,x+3,z+4,4,'light_gray_stained_glass')
    flat(x-2,z+1,x+2,z+6,0,SC)
 # Two stepped spectator access points and one gallery beneath each concrete stand.
 for ix,x,z,right in [(253,622,-498,True),(255,764,-500,False)]:
    import catalog
    signx=628 if right else 757
    for v in [z-14,z+10]:
        passage(min(x-9,signx-1),v-1,max(x+9,signx+1),v+1,0,3,SD)
        flat(x-6,v-2,x+6,v+2,4,AN)
    for u in [x-2,x+1]:
        fill(u,1,z-37,u+1,4,z+37,air)
        flat(u,z-37,u+1,z+37,4,SL)
    meta(catalog.index(ix),'看台下场馆',16,1,(signx,z-14,east if right else west),ref='平面轮廓和场地通道')
