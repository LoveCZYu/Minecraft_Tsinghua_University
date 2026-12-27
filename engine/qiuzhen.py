"""Qiuzhen Academy at Shuimo. 11 ground buildings, G + LG, measured wings and source-plan room ordering."""
from fine import *
from room_names import LG_NAMES
from curves import panel
from landmarks import hip
from shapely.geometry import Point
G1=-6;LG=-12
titles=['至正楼','中和楼','格物楼','致知楼','至真楼','至诚楼','知言楼','知远楼','立德楼','立言楼','立功楼']
coords=[(-712,-355,south),(-677,-399,north),(-668,-327,east),(-668,-279,east),(-668,-237,east),(-664,-184,east),(-633,-398,north),(-653,-322,west),(-655,-270,west),(-654,-227,west),(-654,-179,west)]
others=[1524471815,1594693181,20777223,20777224,23115021]
red='red_concrete';gold='yellow_terracotta';jade='green_terracotta'
endpoints=[]
def plaque2(x,z,h,f,txt,width=4):
 slabboard(x,h,z,f,txt,width,'#fff9e7','red_terracotta',1.46)
def aisle(x,z,X,Z,h=-6,surface=SC,cap=5):
 passage(x,z,X,Z,h,cap,surface)
def zone_sign(x,z,y,t):
 board(x,y,z,south,t,7,'red_terracotta','#fff5e4',2.28)
def label_room(x,z,h,face,title,w=4):
 plaque2(x,z,h+3,face,title,w)
 markers.append((title,x,z,h,face))
def roombox(r,base,color,height=5,material='white_concrete'):
 x,z,X,Z=r
 walls(x,z,X,Z,base+1,base+height,material)
 if X-x>1 and Z-z>1:flat(x+1,z+1,X-1,Z-1,base,'birch_planks')
 walls(x,z,X,Z,base+height,base+height,color)
 for xx in range(x+2,X,5):
    for zz in range(z+2,Z,5):put(xx,base+height,zz,SL)
def entry(r,which,pos,y,text,material='birch',width=1):
 a,b,c,d=r
 if which in (west,east):x=a if which==west else c;z=min(d-width,max(b+1,pos))
 else:z=b if which==north else d;x=min(c-width,max(a+1,pos))
 gate(x,z,which,y,width,2,1,material,False,step=SD)
 label_room(x,z,y,which,text,max(1.6,min(5,len(text)*.36)))
 endpoints.append([text,x+dirs[which][0],z+dirs[which][1],y,which])
 return x,z
def seminar(x,z,xx,zz,y,style='desk'):
 if xx-x<3 or zz-z<3:return
 cx,cz=(x+xx)//2,(z+zz)//2
 if xx-x>=zz-z:
    for u in range(x+1,xx,2):
        furni(u,y+1,cz,style)
        chair(u,y+1,cz+1,north,'gray');chair(u,y+1,cz-1,south,'red')
    chalk(x-1,cz,y,east,min(5,zz-z-1),'∫  f(x) dx')
 else:
    for v in range(z+1,zz,2):
        furni(cx,y+1,v,style,east)
        chair(cx+1,y+1,v,west,'white');chair(cx-1,y+1,v,east,'red')
    chalk(cx,z-1,y,south,min(5,xx-x-1),'a² + b² = c²')
def classroom(r,no):
 x,z,X,Z=r;cx=(x+X)//2;cz=(z+Z)//2
 color=jade if no<=13 else 'red_terracotta' if no<=31 else gold
 roombox(r,LG,color)
 if no in (7,19,36):
    if no==19:
        furni(x+2,LG+1,z+1,'study');chair(x+2,LG+1,z+2,north,'lounge')
        post(X-1,z+1,LG+1,LG+2,'bookshelf')
    else:seminar(x+1,z+1,X-1,Z-1,LG)
    return
 face=south if Z-z>=X-x else east
 if face==south:
    chalk(cx,z,LG,south,max(1,min(7,X-x-3)),'f(x)  =  Σ aₙ xⁿ' if X-x>7 else '∇²φ = 0')
    if Z-z>7:put(cx,LG+1,z+2,'lectern[facing=south]')
    deskrows(x+2,z+(3 if Z-z>7 else 1),X-2,Z-2,LG,'desk','blue' if no<=13 else 'red' if no<=31 else 'gray',3,4,north)
 else:
    chalk(x,cz,LG,east,max(1,min(7,Z-z-3)),'eⁱπ + 1 = 0')
    deskrows(x+1,z+1,X-2,Z-1,LG,'desk','gray',3,5,west)
def lglevel():
 # Scale derived from the span of the three building rows. Room rectangles and door sides come from PDF vectors.
 data=json.loads(Path('data/lg.json').read_text(encoding='utf8'))
 for r in data:classroom(r['bounds'],int(r['no']))
 # Public court, light shafts, study alcoves and utilities from the plan.
 for a,c,g,q in [(-623,-389,-618,-372),(-634,-321,-621,-313),(-634,-263,-629,-255),(-654,-233,-648,-227),(-635,-216,-627,-209)]:
    walls(a,c,g,q,LG+1,LG+5,'light_gray_stained_glass')
    flat(a+1,c+1,g-1,q-1,LG,'moss_block');flat(a+1,c+1,g-1,q-1,LG+5,SL)
    u,w=(a+g)//2,(c+q)//2;post(u,w,LG+1,LG+3,'birch_log');circle(u,w,1,LG+3,leaves('azalea'))
 for title,x,z,X,Z in [('玻尔区',-617,-397,-611,-390),('伽利略区',-623,-370,-618,-354),('牛顿区',-634,-330,-621,-323),('麦克斯韦区',-617,-321,-607,-314),('爱因斯坦区',-626,-298,-621,-288),('海森堡区',-626,-253,-621,-241),('狄拉克区',-625,-216,-621,-207)]:
    flat(x,z,X,Z,LG,'light_blue_terracotta')
    deskrows(x+1,z+1,X-1,Z-1,LG,'study','gray',3,5)
    board((x+X)//2,LG+4,Z,south,title,5,'dark_prismarine')
 for x,z in [(-641,-375),(-613,-386),(-641,-327),(-641,-258),(-624,-257),(-652,-223),(-612,-192)]:
    fill(x,LG+1,z,x+3,LG+4,z+4,0)
    walls(x,z,x+3,z+4,LG+1,LG+4,T1)
    gate(x+1,z+4,south,LG,1,2,0,'birch',name='洗手间');furni(x+2,LG+1,z+1,'basin')
 for r in data:
    for direction,u in r['doors']:
        x,z=entry(r['bounds'],direction,u,LG,'LG'+r['no'])
        zh,en,zone=LG_NAMES['LG'+r['no']]
        sign(x,LG+4,z,direction,zh,.95,'#322a27')
    n=int(r['no'])
    if n in (1,2,14,18,27,32,44):route('LG'+r['no']+' 教室',x+2*dirs[direction][0],z+2*dirs[direction][1],opp[direction],LG,0,'水磨教学区')
 for title,z,t in [('高斯区  001–013',-386,'green_terracotta'),('黎曼区  014–031',-326,'red_terracotta'),('欧拉区  032–044',-228,'yellow_terracotta')]:
    board(-661,LG+4,z,north,title,9,t)
    board(-661,LG+4,z,south,title,9,t)
    flat(-664,z,-657,z,LG,t)
 # West of the corridor, room groups shown on the global sign.
 rooms=[(-735,-398,-717,-372,'汇贤斋'),(-734,-367,-717,-345,'健身房'),(-734,-341,-726,-326,'台球室'),(-724,-341,-715,-326,'瑜伽室'),(-713,-397,-673,-386,'养气斋'),(-712,-380,-697,-368,'更衣室'),(-713,-341,-686,-329,'洗衣房'),(-693,-370,-671,-333,'达德斋'),(-697,-326,-670,-239,'慎乐斋'),(-697,-196,-670,-157,'达道斋')]
 for x,z,X,Z,t in rooms:
    roombox((x,z,X,Z),LG,'purple_terracotta')
    entry((x,z,X,Z),east,(z+Z)//2,LG,t,'birch',2)
    if t=='健身房':
        for j in range(z+3,Z-2,5):
            for i in range(x+3,X-2,3):furni(i,LG+1,j,'gym')
    elif t=='台球室':
        flat(x+2,z+3,x+5,z+9,LG+1,'green_wool');walls(x+1,z+2,x+6,z+10,LG+1,LG+1,NW)
    elif t=='瑜伽室':
        for i in range(x+2,X-1,2):flat(i,z+3,i,z+7,LG+1,'light_blue_carpet')
    elif t=='洗衣房':
        for i in range(x+1,X-2,2):furni(i,LG+1,z+2,'printer')
    else:
        deskrows(x+2,z+2,X-2,Z-2,LG,'study','oak',4,6)
        for i in range(x+2,X,9):post(i,z+1,LG+1,LG+3,'bookshelf')
    for v in range(z+6,Z-2,14):gate(X,v,east,LG,2,3,0,'birch',True)
 aisle(-685,-339,-684,-332,LG,SD,2)
 # Broad longitudinal route.
 for z in [-390,-342,-298,-240,-177]:
    board(-664,LG+4,z,south,'茂源求真大道  LG',7,'purple_terracotta')
    board(-664,LG+4,z,north,'茂源求真大道  LG',7,'purple_terracotta')
 for z in range(-392,-192,15):
    for x in (-668,-657):
        if not get(x,LG+1,z):post(x,z,LG+1,LG+4,'smooth_quartz')
 for z in [-179,-174,-169,-164,-159]:
    deskrows(-648,z,-612,z+2,LG,'desk','white',3,6)
 zone_sign(-632,-183,LG+4,'自强斋')
 for z in [-383,-356,-307,-233,-197]:
    route('茂源求真大道 '+str(abs(z)),-661,z,south,LG,0,'水磨教学区')
 tables['水磨 LG 课室及休息室']=len(data)
 tables['教学区图示门位']=sum(len(r['doors']) for r in data)
def houde():
 # Calibrate wall positions on the colour-coded study map against the two light shafts and G entrance.
 def xy(u,v):return int(round(-652+(u-337)*.192)),int(round(-397+(v-215)*.202))
 def bounds(u,v,w,t):return (*xy(u,v),*xy(w,t))
 def qu(a,b,c,d):return tuple(map(int,(a,b,c,d)))
 y=G1
 rect0=bounds(337,215,589,1180)
 spec=[
 (1,(337,307,401,508),'purple_concrete'),(2,(405,262,583,410),'magenta_terracotta'),(3,(416,421,583,530),'orange_terracotta'),
 (6,(337,535,401,668),'cyan_concrete'),(5,(441,532,579,615),'cyan_terracotta'),(4,(415,620,580,680),'yellow_terracotta'),
 (7,(439,704,578,790),'green_terracotta'),(8,(448,790,576,990),'cyan_terracotta'),(9,(373,792,445,990),'lime_terracotta'),
 (10,(447,999,575,1178),'orange_terracotta'),(11,(353,1001,444,1173),'light_blue_terracotta')]
 for idx,r,col in spec:
    a,b,c,d=bounds(*r)
    flat(a,b,c,d,y,'smooth_stone')
    walls(a,b,c,d,y,y,col)
    for j in range(b+2,d,6):
        for i in range(a+2,c,5):put(i,y+5,j,SL)
    board((a+c)//2,y+4,b+2,south,f'厚德斋  {idx:02d}区',5,col)
    for z in range(b+6,d-3,6):
        deskrows(a+2,z-1,c-2,z+2,y,'study','gray',4,5)
    if idx in [3,8]:
        for j in range(a+3,a+10,3):furni(j,y+1,b+4,'quiet')
        board(a+6,y+4,b+4,south,'静音舱',4,DK)
 # Circulation: entrance C, north/south gallery, through doors and service alcoves.
 for u,v,w,t in [(403,289,413,666),(335,510,584,522),(330,675,575,700),(408,660,431,803),(429,739,568,752),(439,788,458,985),(372,984,574,997),(437,970,454,1166),(448,1031,548,1044),(492,1040,502,1159)]:
    a,b,c,d=bounds(u,v,w,t);aisle(a,b,c,d,y,SC,3)
 # Fitted offices, booked discussion rooms and carrels. Coordinates from the supplied HOU DE ZHAI poster.
 from room_bounds import houde_bounds
 spaces=houde_bounds()
 for j,r,s in spaces:
    a,b,c,d=r
    if (c-a)<2 or (d-b)<2:continue
    fill(a,y+1,b,c,y+4,d,air)
    roombox(r,y,T1,5)
    if s in (east,west):
        k=c if s==east else a;fill(k,y+1,b+1,k,y+3,d-1,SG)
    else:
        k=d if s==south else b;fill(a+1,y+1,k,c-1,y+3,k,SG)
    if c-a>=5 and d-b>=5:seminar(a,b,c,d,y)
    else:
        xx=a+1 if s!=west else c-1;zz=b+1 if s!=north else d-1
        furni(xx,y+1,zz,'desk')
        ux=xx+1 if xx<c-1 else xx-1 if xx>a+1 else xx
        wz=zz+1 if zz<d-1 else zz-1 if zz>b+1 else zz
        if (ux,wz)!=(xx,zz):chair(ux,y+1,wz,north if wz>zz else south,'gray')
 for j,r,s in spaces:
    a,b,c,d=r
    if (c-a)<2 or (d-b)<2:continue
    entry(r,s,(b+d)//2 if s in (east,west) else (a+c)//2,y,'G%03d'%j)
 # Allow full-width access between study carrels and the bookable rooms.
 aisle(-631,-325,-612,-324,G1,SC,2)
 aisle(-613,-333,-612,-317,G1,SC,2)
 aisle(-634,-228,-621,-227,G1,SC,2)
 aisle(-630,-236,-621,-236,G1,SC,2)
 aisle(-624,-237,-623,-234,G1,SC,2)
 aisle(-630,-214,-621,-214,G1,SC,2)
 aisle(-623,-226,-622,-222,G1,SC,2)
 aisle(-623,-214,-622,-208,G1,SC,2)
 aisle(-630,-210,-626,-208,G1,SC,2)
 # Main gallery. Avoid masking door openings with treatment panels.
 for k in (2,3,4,6,8,9,10,11):
    _,r,col=next(item for item in spec if item[0]==k)
    a,b,c,d=bounds(*r)
    if k in (3,8,11):
        u,w=(a+2,d-3)
        furni(u,y+1,w,'quiet')
        put(u,y+4,w,FG)
 for u,v,w,t in [(513,269,526,337),(447,585,512,610),(451,837,473,862),(449,1063,477,1084)]:
    a,b,c,d=bounds(u,v,w,t)
    fill(a,y+1,b,c,y+5,d,air);walls(a,b,c,d,y+1,y+4,SG)
    flat(a,b,c,d,y,'moss_block');flat(a,b,c,d,y+5,SL)
    post((a+c)//2,(b+d)//2,y+1,y+3,'oak_log');circle((a+c)//2,(b+d)//2,1,y+3,leaves('azalea'))
 # Entrance is inset on the west side; the corridor splits at a glass wall.
 x0,z0=xy(336,728)
 aisle(-655,z0-3,-641,z0+3,y,SC,4)
 gate(-640,-294,west,y,1,2,1,'birch',True)
 for line_z in [-378,-338,-315,-300,-267,-230]:
    for xx in [-649,-642,-612]:
        put(xx,y+4,line_z,'light[level=14]')
 for zz in [-340,-316]:
    gate(-638,zz,south,G1,2,3,0,'birch',True)
 for zz in [-354,-271]:
    furni(-641,y+1,zz,'printer')
    furni(-641,y+1,zz+1,'basin')
 glazewall(-649,z0-3,-649,z0+3,y+1,y+4,SG,5,DK)
 gate(-649,z0,west,y,2,3,1,'dark_oak',True,name='厚德斋')
 for dz in (-3,3):post(-649,z0+dz,y+1,y+4,red)
 for u in [-645,-641]:
    furni(u,y+1,z0+2,'service',north)
 route('厚德斋门厅',-654,z0,east,y,0,'水磨 G 层')
 tables['厚德斋实编号房间']=sum(1 for j,r,s in spaces if min(r[2]-r[0],r[3]-r[1])>=2)

def reception():
 # B1/G programme from the user's illustrated directory. The public walk follows the main spine.
 halls=[
 (-738,-399,-699,-357,'至正斋',south),(-695,-397,-670,-369,'宁静斋',south),
 (-696,-340,-668,-303,'致远斋',east),(-696,-294,-668,-275,'求真工作室',east),
 (-696,-272,-668,-249,'明志斋',east),(-695,-246,-669,-207,'嘉乐斋 · 餐厅',east),
 (-697,-198,-665,-157,'明哲斋',north),(-651,-197,-603,-156,'和乐斋 · 西餐厅',west)]
 for x,z,X,Z,title,side in halls:
    roombox((x,z,X,Z),G1,PG)
    pos=(z+Z)//2 if side in (east,west) else (x+X)//2
    u,v=entry((x,z,X,Z),side,pos,G1,title,'dark_oak',3)
    if side==east:
        glazewall(X,z+1,X,v-2,G1+1,G1+4,SG,4,DK)
        glazewall(X,v+3,X,Z-1,G1+1,G1+4,SG,4,DK)
    if '餐厅' in title:
        for i in range(x+2,X-1):furni(i,G1+1,z+3,'counter')
        for i in range(x+4,X-2,4):furni(i,G1+2,z+3,'meal')
        deskrows(x+3,z+6,X-3,Z-3,G1,'meal','white' if '西' in title else 'red',5,3)
        for zz in range(z+7,Z-3,5):
            for xx in range(x+3,X-3):
                if get(xx,G1+1,zz)==b(obj('meal')) and get(xx,G1+1,zz-1)==air:chair(xx,G1+1,zz-1,south,'lounge')
        for i in range(x+3,X,6):plants(i,Z-1,G1)
        for v0 in range(z+2,Z-2,9):furni(x+1,G1+1,v0,'vendor',east)
    if title=='至正斋':
        # Main lobby lift. Walk past G331C into the offset inner corridor.
        for zz in (-391,-381,-373):
            for xx in (-736,-709):
                unit('研讨室',xx,zz,8,7,G1,east if xx==-736 else west)
                seminar(xx,zz,xx+7,zz+6,G1)
        aisle(-720,-381,-717,-367,G1,SD,3)
        aisle(-720,-383,-711,-380,G1,SD,3);aisle(-714,-397,-711,-380,G1,SD,3)
        roombox((-716,-378,-707,-370),G1,T1)
        entry((-716,-378,-707,-370),west,-374,G1,'G331C')
        seminar(-716,-378,-707,-370,G1)
        roombox((-715,-398,-705,-391),G1,T1)
        entry((-715,-398,-705,-391),south,-712,G1,'G347')
        seminar(-715,-398,-705,-391,G1)
        for xx in [-720,-715]:
            for zz in range(-379,-366):put(xx,-2,zz,SL)
        for xx in (-730,-702):
            for zz in range(-379,-364,5):plants(xx,zz,G1)
        # Link from west undercroft into G avenue.
        aisle(-712,-362,-663,-359,G1,SC,3)
        gate(-699,-361,east,G1,2,3,1,'dark_oak',True,name='至正斋')
        route('至正斋 G347',-712,-386,north,G1,0,'水磨 G 层')
    if title=='宁静斋':
        for xx in range(-693,-673,6):
            unit('研讨室',xx,-395,6,9,G1,south)
            seminar(xx,-395,xx+5,-387,G1)
        roombox((-694,-383,-686,-375),G1,T1);entry((-694,-383,-686,-375),east,-379,G1,'G318')
        seminar(-694,-383,-686,-375,G1)
        for i in (-680,-677,-674):
            deskrows(i,-381,i+1,-373,G1,'desk','white',4)
        aisle(-685,-384,-682,-367,G1,SC,3)
        gate(-684,-369,south,G1,2,3,1,'dark_oak',True,name='宁静斋')
        route('宁静斋 G318',-683,-379,west,G1,0,'水磨 G 层')
    if title=='明志斋':
        for zz in (-270,-262,-255):
            for xx in range(-692,-672,5):
                furni(xx,G1+1,zz,'desk');chair(xx,G1+1,zz+1,north)
        box0=(-695,-270,-686,-263);roombox(box0,G1,T1);entry(box0,east,-266,G1,'G278')
        chalk(-695,-266,G1,east,5,'f(x)')
        aisle(-684,-261,-666,-259,G1)
        route('明志斋 G278',-682,-266,west,G1,0,'水磨 G 层')
    if title=='明哲斋':
        # Main lecture room with two access doors, lobby, and adjoining discussion rooms.
        roombox((-696,-184,-671,-158),G1,BR)
        for q in [-693,-675]:gate(q,-184,north,G1,2,3,1,'dark_oak',True)
        board(-684,-2,-184,north,'求 真 讲 堂',8,NW)
        for z0 in range(-181,-163,2):
            for xx in range(-694,-672):
                if xx in (-693,-684,-683,-675):continue
                chair(xx,G1+1,z0,south,'red' if z0>-173 else 'white')
        flat(-693,-163,-673,-159,G1+1,'spruce_planks')
        fill(-691,-4,-159,-676,-2,-159,'white_concrete')
        sign(-684,-3,-159,north,'清华大学求真书院',3,'#932d3b')
        put(-690,-4,-162,'lectern[facing=north]')
        furni(-673,G1+1,-195,'basin');furni(-672,G1+1,-195,'vendor')
        for num,x0 in [('G196',-695),('G197',-686)]:
            box0=(x0,-197,x0+8,-190);roombox(box0,G1,T1);entry(box0,south,x0+4,G1,num);seminar(*box0,G1)
        aisle(-696,-189,-663,-186,G1,SC,3)
        gate(-665,-188,east,G1,3,3,1,'birch',True,name='明哲斋')
        route('求真讲堂',-684,-180,south,G1,0,'水磨 G 层')
    if title in ('求真工作室','致远斋'):
        for zz in range(z+3,Z-4,8):
            unit('研讨间',x+2,zz,9,7,G1,east)
            seminar(x+2,zz,x+10,zz+6,G1)
        if title=='致远斋':
            deskrows(-682,-336,-672,-306,G1,'computer','gray',4,5)
            aisle(-680,-323,-667,-320,G1,SC,3)
            route(title,-664,v,west,G1,0,'水磨 G 层')
        else:
            for a in range(x+15,x+22):furni(a,G1+1,z+4,'service')
            couch(x+15,Z-3,G1,north,7)
            route(title,-664,v,west,G1,0,'水磨 G 层')
 for z0 in [-395,-362,-316,-284,-251,-222,-185]:
    for face in [north,south]:
        board(-660,G1+4,z0,face,'至 美 大 道   G',7,'red_terracotta')
    for xx in (-666,-655):
        if get(xx,G1+1,z0)==air:post(xx,z0,G1+1,G1+4,P)
 # G303-series rooms and Ningjing have two entry points.
 passage(-695,-362,-670,-358,G1,3,SC)
 passage(-685,-369,-682,-360,G1,3,SC)
def below():
 fill(-741,-12,-402,-600,-1,-151,air)
 for h in [G1,LG]:
    tile(-741,-402,-600,-151,h,SC,SD,7)
    walls(-741,-402,-600,-151,h+1,h+5,'stone_bricks')
    for xx in range(-738,-600,8):
        for zz in range(-400,-151,6):
            flat(xx,zz,xx+1,zz,h+5,SL)
    for x in [-665,-659]:
        for j in range(-400,-151,5):flat(x,j,x,j+2,h+5,SL)
    for zz in range(-394,-152,8):
        for xx in (-738,-698,-669,-653,-602):
            post(xx,zz,h+1,h+5,P)
 # Basement under the western neighbouring buildings is outside the supplied academy programme.
 for h in (G1,LG):
    fill(-741,h+1,-356,-700 if h==G1 else -737,h+5,-153,'stone')
    if h==LG:fill(-739,h+1,-325,-699,h+5,-156,'stone')
 lglevel()
 houde()
 reception()
def surface():
 # The campus map and staircase diagram show the north entrance and the 11 buildings around the main street.
 clear(-749,-415,-599,-146,39)
 tile(-747,-414,-601,-146,0,'smooth_stone',AN,7)
 for a in [-668,-666,-657,-655]:flat(a,-412,a,-155,0,'gray_concrete')
 flat(-744,-405,-591,-401,0,AN)
 for z in [-348,-302,-205]:flat(-747,z-2,-596,z+2,0,AN)
 # Courtyard buildings, unroofed light wells, two levels and restrained roof coping.
 for idx,name in enumerate(titles+[F[n].name for n in others],1):
    f=byname[name] if idx<=11 else F[others[idx-12]]
    g=f.g
    x,z,X,Z=map(int,f.bounds)
    blockwing(f,[0,5,10],BR if idx<=11 else T,T,'light_blue_stained_glass',AN,SC,4,SD,1)
    m,p,x0,z0=floorframe(f)
    dst=cv2.distanceTransform(m,cv2.DIST_C,3)
    ez,ex=np.nonzero(dst==1)
    # Brick screen walls alternate with black mullions and full-height windows.
    q=cv2.GaussianBlur(m.astype('f'),(5,5),1.2)
    dx=cv2.Sobel(q,cv2.CV_32F,1,0)[ez,ex];dz=cv2.Sobel(q,cv2.CV_32F,0,1)[ez,ex]
    r=np.where(abs(dx)>abs(dz),ez+z0,ex+x0)
    main=(r%6<=2)
    for y in (0,5):
        p[Y0+y+1:Y0+y+5,ez[main],ex[main]]=b('light_blue_stained_glass')
        p[Y0+y+1:Y0+y+5,ez[r%6==3],ex[r%6==3]]=b(DK)
        p[Y0+y+3,ez[main],ex[main]]=b(BC)
        p[Y0+y,ez,ex]=b(AN if y==0 else DK)
    p[Y0+10,ez,ex]=b(BC)
    p[Y0+11,ez,ex]=b('smooth_stone_slab')
    if idx in (2,3,4,5,12,14,15,16):
        for v in range(z+4,Z-1,11):
            for j in range(4):
                v0=v+j
                mask1=dst[v0-z0]>=2
                p[Y0+11,v0-z0,mask1]=b('polished_deepslate_slab' if j>0 else 'polished_deepslate')
    for h in f.g.interiors:
        a,b0,c,d=map(round,h.bounds)
        if c-a>3 and d-b0>3:
            tile(a+1,b0+1,c-1,d-1,0,'moss_block',SD,5)
            u,w=(a+c)//2,(b0+d)//2
            post(u,w,1,4,'birch_log')
            circle(u,w,1,4,leaves('azalea'));circle(u,w,1,5,leaves('oak'))
            for v in [b0+1,d-1]:
                flat(a+1,v,c-1,v,0,SD)
    # Fit study / office / residential bays by the actual walls and interior courts.
    for lv in [0,5]:
        for jj in range(z+2,Z-1,5):
            for ii in range(x+2,X-1,5):
                if dst[jj-z0,ii-x0]<3:continue
                if idx in [5,6,7,8,9,10,11] and lv==5:
                    furni(ii,lv+1,jj,'bed',north);furni(ii,lv+1,jj-1,'bed',south)
                    furni(ii-1,lv+1,jj,'nightstand')
                    furni(ii+1,lv+1,jj+1,'study',west)
                    chair(ii,lv+1,jj+1,east,'gray')
                elif idx!=13:
                    furni(ii-1,lv+1,jj,'computer');furni(ii,lv+1,jj,'desk')
                    chair(ii-1,lv+1,jj+1,north,'gray');chair(ii,lv+1,jj+1,north)
                if ii%3==0:post(ii+1,jj-1,lv+1,lv+3,'bookshelf')
        for jj in range(z+8,Z-3,10):
            run=dst[jj-z0,:]>1
            run&=np.arange(len(run))%9>2
            p[Y0+lv+1:Y0+lv+5,jj-z0,run]=b(T1)
            p[Y0+lv+3,jj-z0,run]=b(SG)
    zst,xst=np.unravel_index(np.argmax(dst),dst.shape)
    xst+=x0;zst+=z0
    if dst.max()>=5:travel(xst-2,zst-1,east,0,5,2)
    else:lift(xst,zst,[0,5],south,'二层')
    if idx<=11:
        u,w,side=coords[idx-1]
    else:
        side=east
        zi=(z+Z)//2
        rows=np.flatnonzero(m[zi-z0])
        if not len(rows):continue
        u,w=int(rows[-1]+x0),zi
    # Snap entry to the actual facade on the chosen street.
    if side in (east,west):
        row=np.flatnonzero(m[w-z0]);u=int((row[-1] if side==east else row[0])+x0)
    else:
        col=np.flatnonzero(m[:,u-x0]);w=int((col[-1] if side==south else col[0])+z0)
    cap=f'{idx:02d}  {name}' if idx<12 else ('具身智能与机器人研究院' if f.id==23115021 else '')
    gate(u,w,side,0,2,3,2,'dark_oak',True,cap=DK,id=f.id,src='书院图与楼梯图、院内街巷',outside=True,step=SC)
    if cap:
        plaque2(u,w,4,side,cap,5.25)
        v1,v2=dirs[side]
        for r0 in [-2,2]:
            post(u+abs(v2)*r0,w+abs(v1)*r0,1,4,BR)
        for k in range(3):
            xw=u+abs(v2)*3+v1;zw=w+abs(v1)*3+v2
            put(xw,k+1,zw,red)
        num=str(idx) if idx<=11 else 'ⅰ'
        sign(xw,2,zw,side,num,2.6,'#ffffff')
        if idx<=11:
            route(name,u+v1*5,w+v2*5,opp[side],0,-9,'水磨楼群')
    # Axial ground-floor corridor perpendicular to the entrance.
    fx,fz=dirs[side]
    for k in range(1,45):
        xx,zz=u-k*fx,w-k*fz
        if not g.contains(Point(xx,zz)):break
        passage(xx,zz,xx+abs(fz),zz+abs(fx),0,3,SC)
    meta(f.id,'求真书院 · 水磨园区' if idx<=11 else '聚智园相邻楼',11,2,(u,w,side),name if name else ('清华大学具身智能与机器人研究院' if f.id==23115021 else '水磨聚智园配楼'),'求真书院首层园区图、楼梯图和实景' if idx<=11 else 'OSM 与俯视图')
 tables['求真书院地上独立楼宇']=11

def crossing(x,z,X,Z,axis0='x'):
 # Glass overhead passages like the ones in the route photographs.
 if X<x:x,X=X,x
 if Z<z:z,Z=Z,z
 flat(x,z,X,Z,5,'smooth_quartz')
 flat(x,z,X,Z,10,BC)
 walls(x,z,X,Z,6,9,'light_blue_stained_glass')
 if axis0=='x':
    for xx in range(x,X+1,3):
        for zz in (z,Z):post(xx,zz,6,9,DK)
        put(xx,5,z+2,SL)
    for xx in [x,X]:passage(xx-2,z+2,xx+2,Z-2,5,3,SC)
 else:
    for zz in range(z,Z+1,3):
        for xx in (x,X):post(xx,zz,6,9,DK)
        put(x+2,5,zz,SL)
    for zz in [z,Z]:passage(x+2,zz-2,X-2,zz+2,5,3,SC)
def descent(x,z,face,count,label0,y=0):
 # x,z at upper lip. Geometry is specified bottom-to-top for the stair blocks.
 dx,dz=dirs[face];u=x+5*dx;v=z+5*dz
 for j in range(-1,8):
    for t in range(count):
        x0=x+dx*j+abs(dz)*t;z0=z+dz*j+abs(dx)*t
        post(x0,z0,y-5,y+4,0)
        if j<0:put(x0,y,z0,SD)
        if j>=6:put(x0,y-6,z0,SC)
 for j in range(6):
    for t in (-1,count):
        x0=x+dx*j+abs(dz)*t;z0=z+dz*j+abs(dx)*t
        post(x0,z0,y-5,y,AN)
        put(x0,y+1,z0,rail(axis[face],'gray_stained_glass_pane'))
        if j in (0,5):put(x0,y+2,z0,'polished_blackstone_slab')
 flight(u,v,opp[face],y-6,y,count,'stone_brick',False)
 # Landing at either end, with direction label on the side wall rather than across the stair.
 for t in [-1,count]:
    x0=x+abs(dz)*t-dx;z0=z+abs(dx)*t-dz
    post(x0,z0,y+1,y+2,'red_terracotta')
    sign(x0,y+1.5,z0,opp[face],label0,2.1)
    put(x0,y+3,z0,'lantern')
 tables['水磨室外及下沉楼梯']+=1
def links():
 # Exact side of entry and topology from student directions. Main gate is beyond Zhiyan.
 crossing(-668,-397,-650,-388)
 crossing(-667,-370,-650,-362)
 passage(-665,-402,-656,-353,0,4,SD)
 crossing(-646,-353,-638,-342,'z')
 crossing(-649,-311,-642,-288,'z')
 crossing(-651,-262,-645,-242,'z')
 crossing(-651,-216,-643,-191,'z')
 crossing(-682,-298,-678,-288,'z')
 crossing(-682,-268,-677,-253,'z')
 crossing(-682,-215,-677,-190,'z')
 for left,right in [(-666,-664),(-657,-655)]:
    for zz in [-387,-372,-358,-322,-311,-288,-249,-226,-199,-188,-166]:
        flat(left,zz-1,right,zz+1,0,AN)
        if zz not in (-372,-387):
            for x in range(left,right+1):put(x,1,zz,leaves('azalea'))
 # Paved north pedestrian street and location marker. Open both perimeter gaps after boundary generation.
 passage(-745,-413,-584,-401,0,4,SD)
 for z in (-411,-408,-404,-402):flat(-735,z,-590,z,0,AN)
 for x in range(-737,-591,6):
    for z in [-412,-400]:flat(x,z,x+2,z,0,'light_gray_concrete')
 for x in range(-738,-593,21):
    post(x,-412,1,4,'polished_blackstone_wall')
    put(x,5,-412,'ochre_froglight')
 for xx in [-600,-594]:
    for zz in [-415,-400]:post(xx,zz,1,4,'polished_blackstone')
 fill(-598,1,-397,-598,4,-389,BR)
 sign(-598,2.6,-393,east,'清华大学求真书院',3.3,'#f4e3c4')
 fill(-616,1,-400,-606,2,-399,'polished_granite')
 slabboard(-611,1.55,-400,north,'清华大学求真书院 · 水磨园区',10.7,'#ffe6ac','red_terracotta',2.6)
 for i in range(-616,-605,2):put(i,3,-400,'smooth_stone_slab')
 sign(-598,1.5,-393,east,'SHUIMO  /  水磨园区',1.4,'#fff4e4')
 flat(-613,-409,-591,-406,0,PG)
 for xx in (-692,-682,-671,-649,-624):
    bench(xx,-411,south,3)
 # Gold algebraic surface on the stone plinth by the entry.
 fill(-605,1,-401,-603,2,-399,T)
 for j in range(32):
    angle=j*pi/16;r=1.36+.5*cos(6*angle)
    post3(-603.4+.49*sin(angle*3),4.45+r*sin(angle),-399.5+r*cos(angle),.62,.57,.56,'waxed_exposed_copper' if j%2 else 'gold_block')
 sign(-603,1.6,-400,east,'求 真',1.8,'#713227')
 # Staircases in the student's annotated plan, projected onto the axes between the buildings.
 descent(-663,-378,south,5,'A')
 descent(-677,-347,west,5,'B')
 for z0,l in [(-304,'C'),(-300,'C'),(-296,'C')]:descent(-678,z0,west,3,l)
 descent(-648,-300,east,5,'D')
 descent(-662,-215,south,4,'E')
 descent(-628,-200,east,3,'F')
 descent(-691,-347,east,4,'LG',G1)
 descent(-670,-258,east,4,'LG',G1)
 for x1,z1,x2,z2 in [(-696,-355,-666,-343),(-682,-309,-667,-301),(-650,-348,-619,-345)]:
    # Rest areas near the light courts. The route remains free of benches.
    for xx in range(x1+2,x2-1,7):
        if get(xx,1,z1)==0 and get(xx,0,z1) in (b(SD),b(AN)):
            bench(xx,z1,north,3,'dark_oak')
 # Service desks, floor directories and lifts between indicated levels.
 lift(-718,-369,[G1,0,5],north,'至正楼')
 passage(-720,-366,-718,-354,0,3,SC);passage(-719,-367,-718,-366,0,3,SC)
 gate(-719,-355,south,0,2,3,1,'dark_oak',True,step=SC,name='至正楼')
 for u in [-723,-722,-721]:furni(u,1,-359,'service')
 # Leave both entry routes to the same front desk. At G level, turn towards G331C and G347.
 passage(-719,-362,-710,-359,0,3,SC)
 passage(-719,-379,-717,-371,G1,3,SC)
 passage(-719,-382,-712,-380,G1,3,SC)
 passage(-713,-388,-712,-381,G1,3,SC)
 for f in [north,south]:board(-717,-2,-380,f,'G347 →',4,DK)
 lift(-690,-390,[LG,G1,0,5],south,'中和楼')



 lift(-646,-180,[LG,G1,0,5],east,'立功楼')
 for xx,zz in [(-660,-399),(-659,-343),(-659,-261),(-659,-189)]:
    for v in [north,south]:board(xx,4,zz,v,'至 真 大 道',7,'red_terracotta','#fff0d0',2)
    post(xx-3,zz,1,3,DK);post(xx+3,zz,1,3,DK)
 route('求真书院正门',-590,-404,90,0,-4,'水磨入口')
 route('知言楼前',-602,-409,42,0,-7,'水磨入口')
 route('至真大道',-660,-404,south,0,-2,'水磨入口')
 route('楼梯 A',-661,-381,south,0,25,'水磨入口')
 route('至美大道',-660,-362,south,G1,0,'水磨 G 层')
 route('汇贤斋',-714,-386,west,LG,0,'水磨教学区')
 route('嘉乐斋餐厅',-664,-226,west,G1,0,'水磨 G 层')
 route('和乐斋西餐厅',-656,-176,east,G1,0,'水磨 G 层')
 # Entrance across the campus boundary at the northeast corner.
 passage(-603,-406,-568,-400,0,4,SD)
 L.regionrect(L.special,-749,-419,-582,-145)
 L.regionrect(L.special,-585,-408,-564,-399)
def build():
 surface();below();links()
 for name,x,z,h,face in endpoints:
    dx,dz=dirs[face]
    for j in [-2,-1,0]:
        u=x+j*dx;v=z+j*dz
        if '_door[' not in palette[get(u,h+1,v)]:post(u,v,h+1,h+2,air)
        if not get(u,h,v):put(u,h,v,SC)
    if name in ('宁静斋','至正斋'):door(x-dx,h+1,z-dz,face,'dark_oak','left',True)
 Path('work/qzdoors.json').write_text(json.dumps(endpoints,ensure_ascii=False,default=int),encoding='utf8')
 status(f'Shuimo: {len(endpoints)} room entrances')
