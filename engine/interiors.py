"""Individually laid out interior scenes, small wings and architectural details."""
from blocks import *
from landmarks import keep,SS,An,Br,P,Q,Gx,hip
import land as L
def wblock():
 for f in L.geo.buildings:
    if f.name not in [f'紫荆学生公寓{i}号楼' for i in range(14,18)]:continue
    m,x0,z0=localpoly(f,4)
    piece=V[:,z0+Z0:z0+Z0+m.shape[0],x0+X0:x0+X0+m.shape[1]]
    d=cv2.distanceTransform(m,cv2.DIST_C,3)
    h=50
    yy,xx=np.indices(m.shape,dtype='i')
    # Leave glazed entry cores but open up the bicycle level.
    zone=(d>0)&(np.abs(xx-m.shape[1]//2)>5)
    piece[Y0+1:Y0+3,zone]=air
    piece[Y0,zone]=b('polished_andesite')
    posts=zone&(((xx%6==0)&(yy%5==0))|((d==1)&(xx%5==0)))
    piece[Y0+1:Y0+3,posts]=b('white_concrete')
    piece[Y0+3,d>0]=b('smooth_stone')
    lights=(xx%6==2)&(yy%6==2)&zone
    piece[Y0+3,lights]=b('sea_lantern')
    rack=(d>=3)&zone&~posts&(xx%8>=2)&(yy%6==2)&(xx%2==0)
    piece[Y0+1,rack]=b('bamboo_fence_gate[facing=south,open=true,powered=false,in_wall=false]')
    tables['自行车']+=int(rack.sum());tables['W楼架空单车库']+=1
    # Light horizontal spandrels and dark glass core.
    for y in range(1,15):
        elev=round(y*3.35);piece[Y0+elev,d==1]=b('white_concrete')
    # Simple flat light cornices, no vents on the white end walls.
    for item in info:
        if item['id']==f.id:item.update(levels=15,method='架空层及十四层居住区',height=54)
    for u,v in [(x0+11,z0+12),(x0+m.shape[1]-13,z0+10)]:
        if L.building[v+Z0,u+X0]:flat(u-2,v-2,u+2,v+2,54,Q)
 # W-shaped landscaped court paths. Follow the negative spaces between the wings.
 for x in (364,449,533):
    z=-1260
    for r in (14,9,5):
        a=mask()
        cv2.circle(a,(x+X0,z+Z0),r,1,2)
        ok=(a>0)&(L.building==0)&(L.road==0)
        G[ok]=b('stone_bricks' if r>5 else 'smooth_stone');L.zone[ok]=1
    for i in range(6):
        u=x+round(10*math.cos(i*pi/3));v=z+round(10*math.sin(i*pi/3))
        if not L.building[v+Z0,u+X0] and get(u,1,v)==0:bench(u,v,south if v<z else north,3)
def dormitory():
 # A representative four-person room with loft beds in Zijing 8.
 x0=420;z0=-1102
 for i in range(7):
    lo=round(i*3.2);hi=round((i+1)*3.2)
    fill(424,lo+1,-1103,525,hi-1,-1101,air)
    flat(424,-1103,525,-1101,lo,'polished_diorite')
    for xx in range(429,524,6):
        if 465<=xx<=481:continue
        for s in [-1,1]:
            z1=-1102+s*2;z2=-1102+s*9
            fill(xx-2,lo+1,z1,xx+2,hi-1,z2,air)
            flat(xx-2,z1,xx+2,z2,lo,'birch_planks')
            fill(xx-3,lo+1,z1,xx-3,hi-1,z2,'white_terracotta')
            flat(xx-3,z1,xx+2,z1,lo+1,'white_terracotta')
            flat(xx-3,z1,xx+2,z1,lo+2,'white_terracotta')
            if hi-lo>3:flat(xx-3,z1,xx+2,z1,lo+3,'white_terracotta')
            door(xx,lo+1,z1,south if s<0 else north,'birch')
            for dx in [-2,2]:
                x=xx+dx
                for j in [4,8]:
                    zc=-1102+s*j
                    put(x,lo+1,zc,'oak_planks')
                    put(x,lo+1,zc+s,'bookshelf')
                    flat(x,zc,x,zc+s,lo+2,'white_terracotta')
                    put(x,lo+2,zc+s,'light_blue_wool')
                    put(x-dx//2,lo+1,zc,stair('birch',east if dx<0 else west))
                put(x,lo+1,-1102+s*6,'stripped_oak_log')
                put(x,lo+2,-1102+s*6,'oak_planks')
            put(xx,lo,-1102+s*6,'sea_lantern')
        put(xx,lo,-1102,'sea_lantern')
 # Mark the visitor's room on the ground level.
 post(422,-1102,1,2,air);post(423,-1102,1,2,air)
 for u in (429,435,441):
    for zz in (-1104,-1100):
        if u==429:post(u,zz,1,2,air)
        plaque(u+1,2,zz,south if zz==-1104 else north,'0'+str(101+(u-429)//3+(zz==-1100)),1.1,'#253342')
def classroom():
 # First classroom building. Timber desks, blackboards and a centre aisle.
 for lo,hi in [(0,4),(4,9),(9,13)]:
    for zz in (-74,-62,-47,-34):
        if lo>0 and zz in (-62,-47):continue
        fill(-33,lo+1,zz-5,-24,hi-1,zz+4,air)
        flat(-33,zz-5,-24,zz+4,lo,'oak_planks')
        fill(-33,lo+1,zz-5,-24,hi-1,zz-5,SS)
        fill(-33,lo+1,zz+5,-24,hi-1,zz+5,SS)
        fill(-23,lo+1,zz-5,-23,hi-1,zz+5,'white_terracotta')
        fill(-32,lo+1,zz-5,-26,lo+2,zz-5,'green_terracotta')
        put(-29,lo+1,zz-3,'lectern[facing=south]')
        for x in [-32,-31,-30,-28,-27,-26]:
            for z in range(zz-1,zz+4,2):
                put(x,lo+1,z,'spruce_planks')
                put(x,lo+1,z+1,stair('oak',south))
                if x%3==0:put(x,lo+2,z,'heavy_weighted_pressure_plate')
        for j in [-3,3]:
            post(-23,zz+j,lo+1,lo+2,air)
            if j<0:door(-23,lo+1,zz+j,east,'dark_oak',opened=True)
        for xx in (-31,-26):
            for z in (-3,1,3):put(xx,hi,zz+z,'sea_lantern')
        label(-28.5,lo+1.74,zz-3.95,'自强不息    厚德载物',2.2,south,'#fffdeb')
    fill(-22,lo+1,-82,-21,hi-1,-27,air)
    flat(-22,-82,-21,-27,lo,'polished_andesite')
    for z in range(-81,-27,5):put(-22,lo,z,'sea_lantern')
 for i in range(4):post(-22+i,-55,1,2,air)
def seats():
 # 882 seat places. Each paired model is one metre across.
 target=b('crimson_stairs[facing=south,half=bottom]')
 room=V[Y0+1:Y0+15,1472-317:1472-288,896-2:896+29]
 for x in range(6,21):
    put(x,3,-315,'crimson_stairs[facing=south,half=bottom]')
 # Close the backs of the flanking rows and fit continuous side rails.
 for zz in (-293,-292,-291,-290):
    for x in (4,22):post(x,zz,3,8,'dark_oak_planks')
 chairs=room==target
 tables['大礼堂座席']=int(2*chairs.sum());tables.pop('大礼堂座席方块',None)
 room[chairs]=b('oak_fence_gate[facing=north,open=true,in_wall=false,powered=false]')
 # Floor lights and balcony stair rails.
 for xx in [0,26]:
    for zz in (-312,-306,-300,-295):put(xx,2,zz,'ochre_froglight')
 for xx in (3,23):
    for zz in range(-313,-293,5):put(xx,10,zz,'lantern[hanging=true]')
 # Two level aisles connecting the lobby to the lower stalls.
 for x in (5,21):
    for i in range(4):
        z=-292-i
        fill(x,3,z,x,8,z,air)
        if i>0:put(x,2+i,z,stair('dark_oak',north))
        if i>1:post(x,z,3,1+i,'dark_oak_planks')
def commonroom():
 # Common room in Zijing 8. Keep one accessible lounge by the lobby.
 clearspace(468,-1111,481,-1104,2)
 flat(468,-1111,481,-1104,0,'birch_planks')
 for xx in [469,473,477]:
    flat(xx,-1111,xx+2,-1111,1,'bookshelf')
    flat(xx,-1111,xx+2,-1111,2,'bookshelf')
    flat(xx,-1108,xx+1,-1108,1,'dark_oak_slab')
    flat(xx,-1109,xx+1,-1109,1,stair('warped',north))
    flat(xx,-1107,xx+1,-1107,1,stair('warped',south))
    put(xx,0,-1106,'sea_lantern')
 put(481,1,-1108,'red_concrete');put(481,2,-1108,'red_concrete')
 plaque(481,2,-1108,west,'饮料',1.3)
def mainlobby():
 # Central stair hall and upper gallery.
 fill(681,9,-63,707,13,-48,air)
 walls(682,-62,706,-49,9,9,'polished_granite')
 for zz in [-62,-49]:flat(682,zz,706,zz,10,rail('x'))
 for xx in (682,706):
    flat(xx,-62,xx,-49,10,rail('z'))
    for zz in [-60,-54,-50]:post(xx,zz,4,13,P)
 for j in range(6):
    for xx in (683,701):
        flat(xx,-54-j,xx+4,-54-j,4+j,stair('smooth_quartz',north))
        flat(xx,-60,xx+4,-62,9,'polished_diorite')
        if j<5:
            for xk in [xx,xx+4]:put(xk,5+j,-54-j,'quartz_slab')
 for x in [689,694,699]:
    chain(x,-55,10,14)
    circle(x,-55,1,9,'ochre_froglight')
 flat(691,-62,697,-40,3,'red_wool')
 for z in [-61,-59,-57,-55,-53,-51,-49,-47,-45,-43,-41]:
    for x in (691,697):put(x,3,z,'yellow_terracotta')
 fill(690,4,-66,698,8,-64,air)
 fill(690,1,-67,698,4,-66,air)
 for k in range(3):flat(691,-65-k,697,-65-k,3-k,stair('smooth_quartz',south))
 # Entrance hall: shield on the cross-beam.
 flat(689,-62,699,-62,9,'dark_oak_planks')
 plaque(694,9,-62,south,'自强不息   厚德载物',2.4,'#ffe09d')
def build():
 wblock();dormitory();classroom();seats();commonroom();mainlobby()

def theatre():
 # 23.6 m massing, raised 32.6 m fly tower, and two shallow basement floors.
 x,z=432,-51
 for k in range(5):
    r=round(21*math.sqrt(1-(k/5)**2))
    if k>0:circle(x,z,r,25+k,'air')
 for i in range(26,31):
    for p in (An,'smooth_stone','polished_andesite_slab'):
        crop=V[Y0+i,rect(399,-85,457,-16)[0],rect(399,-85,457,-16)[1]]
        crop[crop==b(p)]=0
 fill(451,24,-71,477,32,-30,'red_terracotta')
 fill(452,24,-70,476,31,-31,air)
 flat(450,-72,478,-29,33,'smooth_stone_slab')
 for u in (457,464,471):
    flat(u-1,-59,u+1,-41,33,'gray_stained_glass')
 for h in (-8,-4):
    flat(409,-70,472,-32,h,'polished_diorite')
    fill(409,h+1,-70,472,h+3,-32,air)
    for u in range(411,472,7):
        for v in range(-68,-32,7):
            post(u,v,h+1,h+3,P)
            put(u+1,h,v,'sea_lantern')
 for s in [-1,1]:
    for j in range(11):
        u=408+j;v=-51+s*21
        fill(u,-7+j,v,u,-4+j,v+s*2,air)
        flat(u,v,u,v+s*2,-8+j,stair('smooth_quartz',east))
 # Oak sidewalls, double seating (north-south paired), decorative corolla and nine smaller lights.
 for v in [-72,-30]:
    fill(413,3,v,471,22,v,'stripped_spruce_wood')
    for u in range(414,466,3):post(u,v+(1 if v<-51 else -1),3,20,'stripped_oak_log')
 for j in [-1,1]:
    for i in range(9):put(451,6+i*2,-51+14*j,'ochre_froglight')
 vicinity=V[Y0+2:Y0+25,1472-71:1472-30,896+410:896+451]
 chairs=vicinity==b(stair('crimson',west))
 vicinity[chairs]=b('crimson_fence_gate[facing=east,open=true,in_wall=false,powered=false]')
 # Information plaque above the apron, and nine metal reflector rings.
 for i in range(9):
    a=2*pi*i/9;xx=434+round(14*cos(a));zz=-51+round(13*sin(a))
    circle(xx,zz,2,21,'gold_block',1)
    circle(xx,zz,1,21,'ochre_froglight')
    for dx in [-2,2]:post(xx+dx,zz,22,24,'chain')
 for i in range(5):
    a=pi*2*i/5
    for j in range(9):
        s=j/8
        for u in [-1,1]:
            xx=434.5+6*s*cos(a)+u*1.34*sin(pi*s)*sin(a)
            zz=-50.5+6*s*sin(a)-u*1.34*sin(pi*s)*cos(a)
            post3(xx,18.4+1.26*s,zz,.74,.29,.74,'ochre_froglight')
    post(434+round(6*cos(a)),-51+round(6*sin(a)),20,24,'chain')
 circle(434,-51,1,18,'pearlescent_froglight')
 post(434,-51,19,24,'chain')
 # Contemporary theatre building name on the western entrance.
 for item in info:
    if item['name']=='新清华学堂':item.update(method='地上四层、地下两层与舞台塔')
def tenth():
 # A short sub-grade axis under the three-pronged lecture hall courts.
 for zz in range(-199,-162):
    for xx in range(447,493):
        if L.building[zz+Z0,xx+X0] or L.road[zz+Z0,xx+X0]:continue
        d=math.hypot(xx-470,zz+184)
        if d<=9 and not V[Y0+1:Y0+4,zz+Z0,xx+X0].any():
            h=-2 if d<6 else -1 if d<8 else 0
            post(xx,zz,h+1,0,air) if h<0 else None
            put(xx,h,zz,'polished_granite' if h==-2 else 'smooth_stone')
 # Set aside the court of the five trees beside the lecture theatres.
 for xx,zz in [(423,-167),(420,-216),(431,-215),(431,-148),(420,-148)]:
    if get(xx,1,zz)==0:put(xx,0,zz,grass)
 # Match the taller planted plinth of the central building halls.
 for item in info:
    if item['name']=='第二教学楼':item.update(method='两层坡顶，檐高约十米半')
    if item['name']=='清华天文台':item.update(height=32)
def finer():
 theatre();tenth()

def circulation():
 # Continuous gently stepped walk from the theatre lobby down the middle aisle.
 for j in range(21):
    xx=412+j
    y=2+min(4,j//3)
    for zz in range(-52,-49):
        if j<18:
            post(xx,zz,3,8,air)
        if 2<j<18:
            post(xx,zz,3,y,'dark_oak_planks')
        if j<12 and j%3==2:
            put(xx,y+1,zz,stair('dark_oak',east))
        if j<18:put(xx,y,zz,'red_wool')
 for xx in range(430,449):
    lev=2+(448-xx)//4
    for zz in (-51,):
        post(xx,zz,lev+1,lev+2,air)
        put(xx,lev,zz,'red_wool')
        if (448-xx)%4==3:put(xx,lev+1,zz,stair('dark_oak',west))
 for xx in [411,412,413,414]:put(xx,2,-51,'red_wool')
 # Ensure a clear exit from the two east shelters.
 for cx in (679,705):
    post(cx,532,1,2,air)
    door(cx,1,532,south,'birch')
 # Exhibition hall depth and the lecture screen.
 for sx in [900,923]:
    for v in (-48,-53):
        flat(sx-3,v,sx+3,v,4,'red_terracotta')
        flat(sx-2,v,sx+2,v,5,'smooth_sandstone')
 for f in info:
    if f['name']=='零零阁':f.update(entry=(-417,-16,south))
    if f['entry'] and f['entry'][0] in [676,704] and f['entry'][1]==530:
        f.update(name='东南门岗亭',levels=1,height=4,category='门房',entry=(679 if f['x']<690 else 705,532,south),method='校门附属')
