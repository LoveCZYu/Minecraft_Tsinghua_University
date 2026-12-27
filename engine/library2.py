"""Three-library ensemble, based on reading-room plans, public photographs and the mapped courtyard."""
from fine import *
from curves import xbar,panel
from landmarks import hip
WEST,NORTH,OLD=20779764,852646108,20779765
def arc(x,z,face,h,r,thick=.45,material=S,depth=.38):
 dx,dz=dirs[face];ux,uz=abs(dz),abs(dx)
 for i in range(16):
    a=pi*(i+.5)/16
    cx=x+.5+r*ux*cos(a)+dx*.68;cz=z+.5+r*uz*cos(a)+dz*.68
    l=r*2*math.tan(pi/32)+.04
    if dz:xbar(cx,h+r*sin(a),cz,l,thick,depth,a+pi*.5,material)
    else:panel([cx,h+r*sin(a),cz],[l,thick,depth],[(0,cos(a),-sin(a)),(0,sin(a),cos(a)),(1,0,0)],material)
 for i in [-1,1]:
    post3(x+.5+r*ux*i+dx*.68,1,z+.5+r*uz*i+dz*.68,thick if ux else depth,h-1,thick if uz else depth,material)
def track(x,z,xx,zz,y,material=SC):
 passage(x,z,xx,zz,y,3,material)
def shelf_place(x,z,xx,zz,h,mode='x',ht=3):
 shelving(x,z,xx,zz,h,mode,4,ht)
 for i in range(x+1,xx,6):
    for j in range(z+1,zz,8):
        if not get(i,h+1,j):put(i,h+4,j,'light[level=13]')
def doorTitle(x,z,y,side,t,cn=True):
 gate(x,z,side,y,2,2,1,'dark_oak',True,cap=NW)
 slabboard(x,y+3,z,side,t,max(3.5,len(t)*.4),scale=1.4)
def glassroof(x1,z1,x2,z2,y):
 flat(x1,z1,x2,z2,y,'light_blue_stained_glass')
 for x in range(x1,x2+1,3):flat(x,z1,x,z2,y,AN)
 for z in range(z1,z2+1,3):flat(x1,z,x2,z,y,AN)
 for x in range(x1+1,x2,3):
    for z in range(z1+1,z2,3):put(x,y+1,z,'light_gray_stained_glass')
def innercourt():
 # Reflecting pool and longitudinal paths inside the east cloister.
 clear(-24,-462,32,-439,17)
 tile(-25,-463,33,-439,0,'polished_granite','smooth_stone',5)
 tile(-10,-440,10,-417,0,'stone_bricks','polished_andesite',4)
 for u in (-13,9):
    for v in (-460,-444):
        flat(u-6,v-2,u+6,v+1,0,grass)
        for j in range(-6,7,2):
            put(u+j,1,v-1,leaves('azalea'))
            put(u+j,1,v,'red_tulip' if j%4 else 'white_tulip')
    for v in [-457,-447]:
        bench(u,v,south if v==-457 else north,5)
 # Long axis points from the Old Library to the West Library entrance.
 flat(-18,-455,16,-449,0,AN)
 flat(-17,-454,15,-450,-2,'cyan_terracotta')
 for u in range(-17,16,4):flat(u,-454,u,-450,-2,'prismarine_bricks')
 fill(-17,-1,-454,15,0,-450,water)
 walls(-18,-455,16,-449,1,1,'smooth_sandstone_slab')
 for x in [-14,-2,10]:
    put(x,-1,-452,'sea_lantern');put(x,0,-452,'dark_prismarine')
    post(x,-452,1,2,'prismarine_wall')
    put(x,3,-452,'light_blue_stained_glass_pane')
 for u in [-21,22]:
    for z in (-459,-443):
        put(u,1,z,AN);post(u,z,2,4,'polished_blackstone_wall')
        put(u,5,z,FG)
 # South approach between two facing wings. Landmark stone is on the approach, not over the basin.
 path3([(-2,-368),(-2,-416),(-2,-442)],0,'smooth_stone',6)
 for z in [-414,-403,-393,-382]:
    for x in (-7,4):
        put(x,1,z,'stone_brick_slab')
        for k in [-1,1]:
            put(x,0,z+k,grass);put(x,1,z+k,'red_tulip')
 fill(-18,1,-409,-10,2,-408,PG);flat(-18,-409,-10,-408,3,'polished_granite_slab')
 sign(-14,1.5,-408,south,'清华大学图书馆',3.4,'#3c231d',0,'seal')
 for i in range(-20,-8):
    put(i,0,-407,grass);put(i,1,-407,'pink_tulip' if i%3 else 'red_tulip')
 for i in (-17,-10):
    for j in (-428,-431):put(i,2,j,'light[level=13]')
 route('总馆内院',-2,-425,north,0,-5)
def westwing():
 f=F[WEST]; hs=[0,5,10,15,20]
 blockwing(f,hs,BR,S,BL,AN,WO,4,SD,1)
 keep=(-85,-479,-10,-392);L.regionrect(L.special,*keep)
 # Office wings and low-pitched roofs. One court is open, the main reading hall is rooflit.
 for bounds in [(-84,-477,-65,-462),(-79,-462,-66,-436),(-82,-436,-69,-393),(-69,-411,-39,-396),(-39,-423,-25,-394),(-40,-436,-26,-420),(-39,-477,-25,-463),(-66,-475,-42,-461)]:
    a,c,g,k=bounds;hip(a,c,g,k,20,'stone_bricks',3.4,False)
 clear(-68,-424,-41,-413,26)
 tile(-68,-424,-41,-413,0,SD,'polished_granite',5)
 for x in [-65,-45]:
    for z in [-421,-416]:
        circle(x,z,2,0,grass);post(x,z,1,5,'oak_log')
        circle(x,z,3,5,leaves('oak'));circle(x,z,2,6,leaves('oak'))
 for x in [-59,-53]:bench(x,-415,north,3)
 for side,z in [(south,-425),(north,-411)]:
    for y in hs[:-1]:glazewall(-62,z,-46,z,y+2,y+4,'light_gray_stained_glass',4,BR)
    gate(-55,z,side,0,3,3,1,'dark_oak',True,name='内庭',id=WEST,src='庭院两侧通行口示意')
 # Public four-level floor plan. Calculated positions are rounded to the metre.
 for k,h in enumerate(hs[:-1]):
    track(-39,-477,-34,-395,h)
    track(-73,-434,-34,-431,h)
    track(-74,-470,-33,-468,h)
    track(-69,-407,-34,-405,h)
    track(-74,-457,-72,-432,h)
    for x in [-68,-40]:
        fill(x,h+1,-461,x,h+4,-438,T1)
        glazewall(x,-458,x,-440,h+2,h+3,SG,5,BR)
        doorTitle(x,-450,h,east if x==-68 else west,['书库','A 阅览区','阅览廊','培训区'][k])
    for z in [-461,-438]:
        glazewall(-67,z,-41,z,h+1,h+4,SG,4,BR)
        gate(-54,z,south if z==-438 else north,h,2,3,0,'spruce')
    # Partitions follow the two wing corridors.
    for linez in [-467,-435,-429,-404]:
        fill(-68,h+1,linez,-41,h+4,linez,T1)
    # The north walkway borders the western stacks and crosses to the North Section.
    for x in [-68,-55,-42]:
        gate(x,-467,north,h,2,2,1,'dark_oak')
    for x in [-67,-54,-43]:
        gate(x,-435,south,h,2,2,1,'dark_oak')
        gate(x,-429,north,h,2,2,1,'dark_oak')
        gate(x,-404,north,h,2,2,1,'dark_oak')
    for xx in (-69,-41):
        track(xx-1,-436,xx+1,-425,h)
        track(xx-1,-411,xx+1,-402,h)
    shelf_place(-78,-432,-73,-397,h,'x')
    shelf_place(-66,-402,-43,-398,h,'z')
    shelf_place(-77,-460,-74,-439,h,'x')
    shelf_place(-64,-473,-46,-471,h,'z')
    if k==0:
        shelf_place(-65,-458,-43,-440,h,'z')
        for u,q,roomid in [(-55,-429,'125'),(-55,-404,'119'),(-71,-430,'131'),(-71,-403,'129')]:
            sign(u,3,q,north,'科技图书 '+roomid,1.65,'#713229')
    if k==1:
        sign(-52,8,-467,north,'216  科技图书',1.65,'#643334')
        sign(-49,8,-429,north,'227  科技图书',1.65,'#643334')
    # East rooms 109–115, 211–221 and the music library.
    for j,zz in enumerate(range(-424,-398,7)):
        nr=[[109,111,113,115],[213,217,219,221],[303,305,307,309],[401,401,401,401]][k][j]
        fill(-33,h+1,zz,-27,h+4,zz,T1)
        fill(-33,h+1,zz,-33,h+4,zz+6,T1)
        doorTitle(-33,zz+3,h,west,'西'+str(nr))
        if k<3:deskrows(-31,zz+1,-28,zz+4,h,'computer' if k==2 else 'desk','gray',4,3)
    # Seats and strip lighting along the stacked glass staircases.
    for v in range(-459,-439,5):
        bench(-34,v,east,3)
        put(-35,h+4,v,'light[level=14]')
    for z in (-443,-461,-408):
        for x in (-71,-37):put(x,h+4,z,'light[level=14]')
 # Glass reading hall, the floor runs through on level 2; the level 3 ring looks into it.
 fill(-67,6,-460,-41,22,-439,air)
 flat(-67,-460,-41,-439,5,'light_blue_terracotta')
 glassroof(-66,-460,-41,-439,20)
 for x in [-66,-42]:
    for z in [-459,-454,-449,-444,-440]:
        post(x,z,6,19,BR)
 for y in [10,15]:
    for x0,z0,x1,z1 in [(-67,-460,-41,-457),(-67,-442,-41,-439),(-67,-457,-64,-442),(-44,-458,-41,-442)]:flat(x0,z0,x1,z1,y,'smooth_quartz')
    for x in [-64,-44]:
        flat(x,-457,x,-442,y+1,rail('z','light_gray_stained_glass_pane'))
        for z in range(-455,-443,3):
            put(x,y-1,z,leaves('azalea'))
            put(x,y,z,'ochre_froglight')
    for z in [-457,-442]:flat(-64,z,-44,z,y+1,rail('x','light_gray_stained_glass_pane'))
    for z in (-440,-459):
        for x in range(-64,-43,4):put(x,y,z,'sea_lantern')
 for x in [-62,-59,-51,-48]:
    for z in range(-455,-443,3):
        for i in (0,1):
            furni(x+i,6,z,'study',south);chair(x+i,6,z+1,north,'blue')
 for x in (-65,-43):
    for z in range(-457,-440,4):chain(x,z,15,19)
 flat(-57,-459,-52,-458,6,BR)
 for i in range(-58,-49):furni(i,6,-458,'service')
 for z in [-455,-450,-445]:
    flat(-67,z,-41,z,19,NW)
    for x in [-60,-54,-48]:put(x,19,z,SL)
 # East entrance and arch facing the pool. One enters from the quadrangle here.
 clear(-28,-463,-25,-438,21)
 fill(-28,1,-463,-26,18,-438,BR)
 for z in range(-461,-438,4):fill(-28,3,z,-26,15,z+1,BL)
 flat(-29,-464,-25,-437,18,S)
 for j in (-460,-456,-446,-442):
    post(-25,j,1,16,S)
    post3(-24.3,3,j+.5,.41,12,.42,S)
    for y in [5,10,15]:flat(-27,j,-25,j+2,y,PG)
 fill(-29,1,-456,-25,15,-446,BR)
 glazewall(-25,-454,-25,-448,1,11,BL,3,DK)
 passage(-36,-454,-23,-448,0,4,SC)
 fill(-27,5,-454,-26,11,-448,BL)
 fill(-25,5,-454,-25,11,-448,SG)
 for z in [-455,-447]:
    fill(-26,1,z,-24,12,z,PG)
    post(-23,z,1,11,S)
 for z in [-454,-448]:
    post(-24,z,1,9,DK)
    post(-23,z,1,9,PG)
 arc(-24,-451,east,8,3.35,.62,S,.55)
 # Door pairs align with the opening in the east wall shown in the university floor plan.
 for z0 in [-454,-452,-450]:
    gate(-25,z0,east,0,2,3,0,'dark_oak',True,cap=DK,id=WEST,src='西馆 F1 入口和东面实景',outside=True)
 for z in (-451,-452):
    post(-25,z,1,2,air)

 flat(-26,-454,-23,-448,4,DK)
 flat(-25,-454,-22,-448,5,'light_gray_stained_glass')
 slabboard(-23,6,-451,east,'图书馆 · 西馆',6.5,'#ffeda9',DK,2.2)
 for a in (-447,-456):
    for j in [-30,-32]:furni(j,1,a,'service',east)
 # Keep a level path through the entrance, reading lobby and north corridor.
 track(-40,-452,-26,-450,0)
 track(-36,-483,-34,-441,0)
 for h in [0,5,10]:
    fill(-40,h+1,-481,-30,h+4,-478,T1)
    for x in [-40,-30]:post(x,-480,h+1,h+4,P)
    passage(-37,-485,-33,-475,h,3,SC)
    gate(-36,-480,north,h,4,3,2,'dark_oak',True,step=SC,id=WEST,src='馆方西馆及北馆楼层图')
    slabboard(-35,h+4,-478,south,'北馆  李文正馆  ↑',7,'#fff2c8',DK,1.7)
    slabboard(-35,h+4,-481,north,'西馆  逸夫馆  ↑',7,'#fff2c8',DK,1.7)
 # Public stair halls. Upward flights run alongside an unobstructed return aisle.
 for y in [0,5,10]:
    travel(-31,-458,south,y,y+5,3)
    travel(-75,-408,south,y,y+5,2)
 lift(-38,-465,[0,5,10,15],east,'西馆')
 # Stationary furniture and the music room.
 for z in [-427,-430,-433]:
    for x in range(-20,-13,3):furni(x,11,z,'computer',south);chair(x,11,z+1,north,'gray')
 slabboard(-23,13,-427,west,'音乐馆 306',4)
 for xx in (-17,-16):furni(xx,11,-435,'piano',south)
 # Extra glazing hall on the short transverse pavilion.
 fill(-24,4,-437,-11,13,-421,air)
 walls(-24,-437,-11,-421,4,12,BR)
 for z in range(-435,-422,4):fill(-11,4,z,-11,10,z+1,BL)
 flat(-25,-438,-10,-420,12,S);hip(-25,-438,-10,-420,13,'stone_bricks',2.85,False)
 for z in range(-434,-423,4):
    fill(-20,3,z,-16,10,z+1,air)
 for h in [0,5,10]:
    if h:flat(-24,-436,-12,-422,h,WO)
    passage(-28,-430,-20,-428,h,min(3,12-h),SC)
 # Southern courtyard entry, stairs and signs. This is distinct from the east public door.
 for z in range(-425,-410):
    for x in (-62,-47):
        if z not in (-425,-411):put(x,0,z,SD)
 # Main route on the steps-free strip from inside the court.
 clear(-24,-454,-19,-448,3)
 flat(-24,-454,-19,-448,0,SC)
 route('西馆内院门',-11,-447,74,0,-13)
 route('西馆二层大厅',-54,-444,north,5,-14)
 route('西馆通往北馆',-35,-474,north)
 route('西馆露天内庭',-54,-420,south)
 meta(WEST,'逸夫馆 · 中庭和四层阅览区',23,4,(-25,-451,east),'西馆（逸夫馆）','清华大学图书馆西馆四张楼层图及馆舍风貌')

def northwing():
 f=F[NORTH]
 hs=[-5,0,5,10,15,20,24]
 # Sunken south terrace, western reading annex and smaller upper floors.
 blockwing(f,hs,BR,T1,'cyan_stained_glass',T,SC,5,SD,1)
 clear(-87,-533,17,-529,34)
 for x1,z1,x2,z2,y in [(-86,-505,-46,-476,13),(-45,-490,1,-480,13),(2,-490,15,-479,8)]:
    clear(x1,z1,x2,z2,30,y)
 for x1,z1,x2,z2 in [(-85,-504,-69,-478),(-70,-501,-45,-488)]:
    flat(x1,z1,x2,z2,13,SD);hip(x1,z1,x2,z2,14,'stone_bricks',4,False)
 for i in range(-64,-45,4):flat(i,-498,i+1,-492,15,'glass')
 flat(-40,-490,-30,-480,13,BR)
 # Image-confirmed curtain wall and recessed main doorway on the north side of the north wing.
 fill(-45,1,-529,4,20,-528,'cyan_stained_glass')
 for u in range(-45,6,4):
    post(u,-530,1,20,BR)
    post3(u+.5,1,-530.25,.68,19,.36,PG)
 for y in (5,10,15,20):
    flat(-45,-530,4,-528,y,T1 if y==20 else 'brown_terracotta')
 for x in (-45,14):
    glazewall(x,-518,x,-491,1,19,'cyan_stained_glass',4,BR)
    for y in [5,10,15,20]:flat(x,-518,x,-491,y,T1)
 for j in range(9):
    x=5+j;z=-528+j
    fill(x-1,1,z,x,19,z,'cyan_stained_glass')
    if j%3==0:post(x,z,1,20,BR)
    for y in [5,10,15,20]:flat(x-1,z,x,z,y,T1)
 for k in range(3):
    flat(-46-k,-531,-43-k,-520,20+k,'smooth_sandstone_slab')
 # Clerestory and fifth-floor setback.
 clear(-46,-532,15,-522,28,20)
 flat(-46,-531,4,-521,20,T1)
 walls(-43,-521,10,-491,21,23,BR)
 for z in [-521,-491]:glazewall(-40,z,7,z,21,23,SG,4,BR)
 flat(-44,-522,11,-490,24,'smooth_stone')
 for x in (-44,12):
    for z in range(-517,-491,5):post(x,z,1,20,BR)
 # Keep a stepped glazed four-storey lightwell above the service counter.
 fill(-29,4,-517,-18,18,-508,air)
 flat(-30,-518,-17,-507,18,'light_blue_stained_glass')
 for h in (5,10,15):
    for z in [-518,-507]:flat(-30,z,-17,z,h+1,rail('x','glass_pane'))
    for x in [-30,-17]:flat(x,-517,x,-508,h+1,rail('z','glass_pane'))
    for x in [-28,-23,-18]:
        put(x,h,-518,SL);put(x,h,-507,SL)
 fill(-27,6,-516,-19,26,-509,air);glassroof(-28,-517,-18,-508,24)
 for q in range(-26,-17,2):flat(q,-516,q,-510,24,SG)
 # Main foyer, revolving-door vestibule, self-service desks and exhibitions.
 tile(-40,-527,1,-492,0,SC,SD,6)
 fill(-22,1,-531,-8,4,-525,air)
 for z in (-529,-525):
    glazewall(-22,z,-9,z,1,4,SG,5,DK)
    for xx in [-18,-14]:gate(xx,z,north,0,3,3,1,'dark_oak',True,cap=DK,id=NORTH if z==-529 else None,src='北馆一层图及 OSM 入口点',outside=True)
 # Main gap at mapped front door, clear side pillars.
 passage(-17,-534,-14,-522,0,3,SC)
 fill(-17,4,-530,-14,4,-525,DK)
 for x in (-18,-14):
    door(x,1,-529,north,'dark_oak','left',True)
 flat(-23,-534,-8,-529,5,DK)
 flat(-21,-533,-10,-529,6,'gray_stained_glass')
 for x in (-22,-9):
    post(x,-533,1,4,DK)
    post3(x+.5,1,-533.65,.2,3.9,.2,'iron_block')
 for x in range(-21,-9,3):put(x,5,-532,FG)
 flat(-32,-531,-23,-530,4,T1);fill(-32,1,-531,-23,4,-530,T1)
 sign(-27.5,2.48,-531,north,'李文正馆',4,'#432b22',0,'seal')
 sign(-27.5,1.44,-531,north,'北 馆   NORTH LIBRARY',1.33,'#341e19')
 tile(-42,-550,6,-535,0,PG,SD,5)
 for x in (-22,-9):
    for z in range(-545,-534):
        put(x,0,z,'red_wool')
 flat(-21,-540,-10,-530,0,'red_wool')
 for x in (-24,-7):
    for z in [-541,-535]:
        put(x,1,z,Q);put(x,2,z,leaves('flowering_azalea'))
 # Copy area at entrance. Service sign, lounge, stairs and open study desks.
 for z in range(-516,-504):
    furni(-35,1,z,'service',east)
    if z%2:chair(-37,1,z,east,'gray')
 for x in [-41,-39]:furni(x,1,-522,'printer',south)
 for z in (-511,-508):furni(-14,1,z,'computer',west)
 for x in range(-27,-18,3):furni(x,1,-519,'printer',south)
 board(-38,3,-516,south,'总服务台',5,DK,'#f1e7c4',1.7)
 for z in [-523,-505]:couch(-27,z,0,south if z==-523 else north,6)
 for x in [-29,-18,-5]:
    for z in [-522,-506]:plants(x,z)
 for x1,z1,x2,z2 in [(-26,-501,0,-495),(-10,-518,-1,-508)]:
    for x in range(x1+1,x2,4):
        flat(x,z1+1,x+1,z1+2,1,WB)
        flat(x,z1+1,x+1,z1+2,2,'glass')
        put(x,3,z1+1,'light[level=14]')
    slabboard(x1+2,3,z1, north,'展览区',3)
 for j in [-502,-498]:
    for x in range(-65,-52,3):
        furni(x,1,j,'computer',south);chair(x,1,j+1,north,'gray')
 # North hall G floor: separate service access and the reading bookshop.
 shelf_place(-42,-526,-31,-507,-5,'z')
 shelf_place(-12,-521,4,-506,-5,'z')
 deskrows(-31,-504,-14,-495,-5,'study','red',4,5)
 for x in range(-79,-54,5):flat(x,-499,x,-490,-4,'bookshelf')
 for x in range(-61,-37,3):furni(x,-4,-497,'desk',south)
 for z in (-499,-495):glazewall(-65,z,-47,z,-4,-2,SG,4,NW)
 # Bookshop opens into the recessed court via the north-west spur.
 fill(-66,-4,-523,-46,3,-502,air)
 tile(-66,-524,-46,-502,-5,SD,AN,4)
 walls(-67,-524,-46,-502,-5,0,'stone_bricks')
 glazewall(-67,-501,-47,-501,-4,-1,BL,4,DK)
 gate(-55,-501,north,-5,3,3,2,'dark_oak',True,step=WO,id=NORTH,src='北馆 G 层下沉广场与书店',outside=True)
 slabboard(-55,-1,-501,north,'邺架轩 · 阅读体验书店',7)
 for u in range(-63,-60):
    for i in range(5):
        z=-519-i
        put(u,-4+i,z,stair('stone_brick',north))
        post(u,z,-3+i,2,air)
 passage(-63,-528,-61,-524,0,3,SD)
 # Coffee shop, corner glass and open stair landing.
 tile(2,-490,13,-480,0,'oak_planks',NW,6)
 for x in range(3,13,3):furni(x,1,-488,'service',south)
 for x in (4,8,11):
    for z in (-484,-482):
        furni(x,1,z,'desk',south);chair(x+1,1,z,west)
 for h in [0,5]:
    if h:flat(2,-489,14,-480,5,Q)
    glazewall(14,-495,14,-480,h+1,min(h+4,8),BL,4,DK)
 flat(2,-490,14,-480,9,SD)
 gate(14,-485,east,0,2,3,1,'dark_oak',True,name='咖啡厅',id=NORTH,src='北馆一层平面图东南角',outside=True)
 # Upper floors: reading zones, books, quiet rooms, study counters, courtyards.
 for j,h in enumerate([5,10,15,20]):
    fz=-520 if h==20 else -525
    deskrows(-39,fz,4,-520,h,'study','oak',4,5)
    shelf_place(-41,-517,-32,-505,h,'z')
    shelf_place(-13,-517,-7,-506,h,'z')
    deskrows(-26,-503,-5,-494,h,'study','oak',4,6)
    for z in range(-516,-494,4):
        for x in [2,5]:
            furni(x,h+1,z,'study',north);chair(x,h+1,z-1,south)
    for i in [0,1,2]:
        z=-516+7*i
        if h==20:continue
        room(8,z,13,z+6,h,5,Q)
        glazewall(8,z,8,z+6,h+1,h+3,SG,5,WT)
        doorTitle(8,z+2,h,west,['研讨室','研读间','阅览座'][i])
        furni(11,h+1,z+2,'computer');chair(11,h+1,z+3,north)
    for x,z,name in [(-38,-519,'A  阅览区'),(-13,-519,'B  阅览区'),(5,-504,'C  阅览区'),(-21,-504,'D  阅览区')]:
        if h==20 and name.startswith('D'):continue
        board(x,min(h+3,23),z,south,name,5,NW,'#f5d99e',1.5)
    if h in [5,10]:
        for u in range(-64,-44,4):
            room(u,-500,u+4,-489,h,5,Q)
            doorTitle(u+1,-489,h,south,'研读间')
            furni(u+2,h+1,-497,'computer')
            chair(u+2,h+1,-496,north)
 for y in [-5,0,5,10,15]:
    travel(-33,-505,north,y,y+5,3)
    travel(5,-508,north,y,y+5,2)
 for y in [0,5,10]:
    track(-36,-491,-33,-479,y)
    passage(-36,-493,-33,-482,y,3,SC)
    # Space for both sides of the western junction.
    for z in range(-504,-492):passage(-34,z,-33,z,y,3,SC)
    ceiling(-37,-490,-33,-484,y+5,SL)
    for z in range(-491,-479,3):
        for x in (-40,-30):
            post(x,z,y+1,y+4,BR);post(x,z+1,y+1,y+4,BL)
 for yy in (0,5,10):gate(-36,-487,south,yy,3,3,0,'dark_oak',True,step=SC,id=NORTH,src='北馆平面图西馆连接处')
 lift(-2,-517,hs[:-1],west,'北馆')
 # Welcoming central staircase to the second-level landing, from north to south.
 travel(-13,-505,south,0,5,4)
 for x in [-14,-9]:
    for j in range(5):put(x,j+2,-505+j,'gray_stained_glass_pane[north=true,south=true]')
 strip(-39,-525,11,-491,5,SL)
 route('北馆正门',-15,-550,south,0,-16)
 route('北馆服务大厅',-21,-522,10,0,-14)
 route('北馆下沉书店',-54,-512,south,-5,-3)
 route('北馆通往西馆',-35,-493,south)
 meta(NORTH,'李文正馆 · 北馆五层及 G 层',25,5,(-15,-529,north),'北馆（李文正馆）','北馆楼层图、校方实景、OSM 正门')
def oldwing():
 f=F[OLD]
 blockwing(f,[0,6,12,17],BR,S,SG,AN,WO,4,AN,1)
 # The historic lower roof ridges and the east-facing/arched reading rooms.
 for x,z,xx,zz in [(86,-382,105,-350),(82,-392,129,-374),(86,-423,100,-390),(111,-424,128,-390),(34,-463,50,-440),(-23,-478,49,-464),(12,-439,85,-423)]:
    hip(x,z,xx,zz,18,'stone_bricks',2.55,False)
 for floor in [0,6]:
    deskrows(89,-373,101,-355,floor,'study','oak',4,6)
    deskrows(36,-462,47,-440,floor,'desk','oak',4,5)
    shelf_place(114,-417,125,-380,floor,'z')
    shelf_place(90,-409,97,-391,floor,'z')
    deskrows(55,-437,75,-428,floor,'study','red',4,6)
 for h in [0,6,12]:
    passage(-23,-473,45,-470,h,3,WO)
    passage(38,-471,40,-427,h,3,WO)
    passage(16,-432,82,-429,h,3,WO)
    passage(91,-414,94,-377,h,3,WO)
    for i in range(12):
        xx=79+i;zz=-430+round(1.35*i)
        passage(xx-2,zz-1,xx+2,zz+1,h,3,WO)
 # Vaulted windows with drawn burgundy curtains and stone arches.
 for z in range(-460,-440,5):
    fill(34,2,z-1,34,9,z+1,BL)
    for u in (35,49):
        post(u,z+2,1,10,'red_wool')
    arc(34,z,west,8,1.52,.26,S)
 for xx in [90,95,100]:
    fill(xx-1,2,-352,xx+1,9,-352,BL)
    flat(xx-1,-352,xx+1,-352,6,S)
    put(xx,10,-352,BL);arc(xx,-352,south,8.35,1.78,.41,S)
 fill(86,1,-353,104,2,-350,AN)
 for xx in (87,103):
    post(xx,-351,2,13,BR)
    fill(xx,2,-351,xx+1,13,-350,BR)
 flat(86,-353,104,-351,13,S);flat(86,-353,104,-351,14,'stone_brick_slab')
 for j in range(4):
    flat(88,-347-j,102,-347-j,1+j//2,'smooth_stone_slab' if j%2==0 else 'smooth_stone')
 fill(91,3,-356,99,6,-350,air)
 flat(92,-357,98,-350,2,'polished_andesite')
 for zz in (-352,-353):flat(92,zz,98,zz,6,S)
 gate(94,-352,south,2,4,3,1,'dark_oak',True,step=AN,id=OLD,src='老馆正面三拱窗与台阶照片',outside=True)
 for x in [94,95,96]:
    put(x,2,-357,stair('stone_brick',south));put(x,1,-358,stair('stone_brick',south))
 slabboard(95,6,-351,south,'館 書 圖',5,'#442a22',S,2.8)
 for xx in [88,102]:put(xx,3,-348,'lantern')
 for low in [0,6]:
    travel(119,-408,south,low,low+6,3)
    travel(8,-476,east,low,low+6,3)
 # Link from West Section to old stacks. Floor heights differ above ground.
 for h in [0,5,10]:
    passage(-33,-473,-23,-470,h,3,SC)
    gate(-24,-472,west,h,2,3,1,'dark_oak',True,step=WO,id=OLD,src='相邻翼楼，连接门位置估计')
    for j in range(h//5):
        flat(-22+j,-473,-22+j,-470,h+1+j,stair('oak',east))
        fill(-22+j,h+2+j,-473,-22+j,h+4+j,-470,air)
    if h:passage(-21+h//5,-473,-16,-470,h+h//5,3,WO)
 # Additional door opening directly on the central quadrangle.
 gate(34,-451,west,0,3,3,2,'dark_oak',True,step=SD,id=OLD,src='内庭侧对称廊门，位置推断',outside=True)
 for z in [-458,-444]:plants(32,z)
 route('老馆入口',95,-339,north,0,-17)
 route('老馆阅览室',40,-445,north,0,-6)
 meta(OLD,'老馆 · 红砖拱窗与阅览室',22,3,(95,-352,south),'图书馆老馆','老馆馆舍风貌 / 地图轮廓')
def build():
 for id in [WEST,NORTH,OLD]:
    f=F[id];m,p,x,z=floorframe(f);p[Y0+1:Y0+31,m>0]=air
 labels[:]=[r for r in labels if r[3] not in ['逸夫馆','李文正馆','老馆','館 書 圖']]
 innercourt();westwing();northwing();oldwing()
 # The east inner gate is never substituted by the north entrance.
 passage(-25,-452,-17,-450,0,2,SC)
 # Cut an unobstructed common lobby spine. Railings and shelves must not cross it.
 for h in [0,5,10]:
    passage(-35,-503,-34,-451,h,2,SC)
    passage(-39,-452,-25,-450,h,2,SC)
 passage(-35,-503,-19,-503,0,2,SC)
 passage(-21,-523,-19,-503,0,2,SC)
 passage(-20,-524,-15,-522,0,2,SC)
 passage(-16,-533,-15,-522,0,2,SC)
 for id in [WEST,NORTH,OLD]:
    f=F[id];m,_,x,z=floorframe(f)
    L.special[rect(x,z,x+m.shape[1]-1,z+m.shape[0]-1)]|=outer(m,2)
 status('Library ensemble built from the entrance plans')
