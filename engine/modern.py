from landmarks import *
from blocks import *
def bandwall(x1,z1,x2,z2,y1,y2,t1,t2):
 for y in range(y1,y2+1):walls(x1,z1,x2,z2,y,y,t1 if y%2 else t2)
def rotunda(x,z,rx,rz,y1,y2,mat,t=1):
 for y in range(y1,y2+1):disc(x,z,rx,rz,y,mat,t)
def museum():
 # TAM. Travertine ribbons and shaded undercroft with north and south exhibition halls.
 keep(877,-88,1041,-14)
 clearspace(882,-86,1037,-26,28)
 t1='pink_terracotta';t2='polished_granite';t3='white_terracotta'
 for x1,z1,x2,z2 in [(889,-85,1036,-63),(892,-55,1037,-28),(883,-80,991,-39)]:
    tile(x1,z1,x2,z2,0,'polished_diorite',An,8)
    bandwall(x1,z1,x2,z2,1,22,t2,t3)
    for y in [6,12,17,22]:
        flat(x1,z1,x2,z2,y,'smooth_stone')
        for x in range(x1+3,x2,6):
            for z in range(z1+3,z2,6):put(x,y,z,'sea_lantern')
 for y in [6,12,17,22]:
    # Glass-backed central gallery.
    flat(922,-63,998,-55,y,'light_gray_stained_glass')
    for x in range(922,996,6):flat(x,-63,x,-55,y,'polished_andesite')
 for y in range(1,23):
    for xx in (889,913,930,950,970):
        for zz in [-64,-55]:
            if y%6:fill(xx,y,zz,xx+7,y,zz,air)
 # West marquee and strip windows.
 for x in range(889,1026,6):
    fill(x,14,-28,x+4,19,-28,Gx);post(x,-27,14,19,t2)
    fill(x,14,-85,x+4,19,-85,Gx)
    if x<952:
        post(x,-27,1,11,t2)
        post3(x+.5,1,-26.5,1.6,9,1.6,t2)
 fill(884,1,-57,940,11,-29,air)
 fill(892,1,-28,949,11,-28,air)
 fill(885,1,-43,946,11,-43,'gray_stained_glass')
 for x in range(885,948,5):post(x,-43,1,11,DP)
 for z in range(-81,-26,6):
    post(884,z,1,11,t2);post(889,z,1,11,t2)
    fill(883,14,z,883,19,z+3,Gx)
 for x in [895,910,925,940]:
    for z in [-39,-31]:post(x,z,1,11,t2)
 for x in [902,912,922]:
    fill(x-1,1,-43,x+1,5,-43,air)
    flat(x-2,-43,x+2,-38,5,'gray_stained_glass')
 for x in [938,953,975,995,1018]:
    for z in [-71,-50]:
        post(x,z,1,21,P)
 # Original geometric exhibits, plinths, and warm top light.
 for floor in [0,6,12,17]:
    for u in range(899,1031,11):
        for v in [-75,-48,-35]:
            if u<950 and v>-56 and floor<12:continue
            flat(u-1,v-1,u+1,v+1,floor+1,'quartz_block')
            n=(u+v+floor)%4
            if n==0:
                put(u,floor+2,v,'cut_copper');put(u,floor+3,v,'amethyst_block')
            if n==1:post(u,v,floor+2,floor+3,'end_stone_brick_wall');put(u,floor+4,v,'flowering_azalea_leaves[persistent=true]')
            if n==2:
                put(u,floor+2,v,'prismarine_wall');put(u,floor+3,v,'waxed_exposed_copper')
            if n==3:put(u,floor+2,v,'red_glazed_terracotta')
 for j in range(22):
    r=j%6
    x=947+r if (j//6)%2==0 else 953-r
    zz=-71+(j//6)*3
    fill(x,j+2,zz,x,j+4,zz+2,air)
    flat(x,zz,x,zz+2,j+1,stair('smooth_quartz',east if (j//6)%2==0 else west))
    if r==5:flat(x,zz,x,zz+5,j+1,'smooth_quartz')
 for x in (978,1002):
    for z in (-76,-43):
        flat(x-5,z-3,x+5,z+3,22,'light_blue_stained_glass')
        flat(x-4,z-2,x+4,z+2,23,'light_gray_stained_glass')
        for i in [-3,0,3]:flat(x+i,z-2,x+i,z+2,23,An)
 for x in (1010,1024):
    for z in (-36,-68):flat(x-2,z-2,x+2,z+2,23,'daylight_detector')
 plaque(1037,16,-41,east,'清华大学艺术博物馆',4.6,'#2e2529')
 plaque(1036,16,-72,east,'TAM',7,'#352d2b')
 plaque(912,7,-43,south,'清华大学艺术博物馆',3.2,'#f3e5bb')
 mark('清华大学艺术博物馆','条纹石墙与架空展厅',4,24,912,-42)
def newhall():
 keep(397,-87,483,-8)
 # The stage-house and circular diamond-windowed foyer.
 mat='red_terracotta';dark='brown_terracotta';glass='cyan_stained_glass'
 hallblock(437,-86,481,-24,[0,6,12,18,23],5,mat,mat,Gx)
 hallblock(437,-24,471,-13,[0,6,12,18,22],5,mat,mat,Gx)
 x,z=432,-51
 for r,lev in [(34,0),(33,1),(32,2)]:circle(x,z,r,lev,An)
 for y in range(3,25):
    circle(x,z,33,y,mat,2)
 for a in range(0,360,9):
    a0=math.radians(a)
    for y in range(4,23):
        width=0
        if 7<=y<=11:width=1.91*(y-6)/5
        if 13<=y<=21:width=2.22*(1-abs(y-17)/5)
        if width:
            for offset in np.arange(-width,width+.04,.38):
                t=a0+offset/33
                for r in (32,32.65,33.25,33.72):
                    put(x+round(cos(t)*r),y,z+round(sin(t)*r),glass)
        if 12<=y<=21 and a%18==0:
            put(x+round(34*cos(a0+.077)),y,z+round(34*sin(a0+.077)),mat)
 for h in [7,10,23]:circle(x,z,33,h,mat,1)
 circle(x,z,33,25,mat)
 circle(x,z,31,25,'smooth_stone')
 circle(x,z,26,26,An)
 for i in range(5):circle(x,z,21-2*i,26+i,'smooth_stone')
 for i in range(12):
    t=i*pi/6
    for r in range(9,23):
        put(x+round(cos(t)*r),26+max(0,(20-r)//2),z+round(sin(t)*r),'polished_andesite_slab')
 # Open interior and west-facing front.
 fill(412,3,-72,475,23,-30,air)
 fill(398,3,-60,402,7,-42,air)
 for j in range(-11,12):
    zz=z+j;xx=x-round(sqrt(33**2-j*j))
    flat(xx-2,zz,xx+2,zz,8,'stripped_birch_wood')
    if j in [-11,-10,-6,-2,2,6,10,11]:post(xx,zz,3,7,'stripped_oak_log')
    for a in range(4):
        flat(395-a,zz,395-a,zz,2-a//2,'stone_brick_slab' if a%2==0 else 'stone_bricks')
    flat(395,zz,400,zz,2,An)
 for v in [-13,13]:
    post(395,z+v,1,8,'polished_granite')
    post3(395.5,8,z+v+.5,1.6,1.8,1.6,'sea_lantern')
    put(395,10,z+v,'gray_concrete')
 plaque(397,8,z,west,'新 清 华 学 堂',3.8,'#fee8b0')
 # Orchestra, hardwood stage, sidestages, two projecting balconies.
 fill(456,1,-70,476,5,-32,'spruce_planks')
 fill(471,6,-69,471,22,-33,'red_concrete')
 for v in range(-68,-34,3):post(470,v,6,22,'red_wool')
 for v in (-67,-35):
    fill(454,5,v-1,458,22,v+1,'dark_oak_wood')
 flat(454,-68,458,-34,22,'dark_oak_wood')
 flat(448,-63,454,-39,2,'black_wool')
 for k in range(3):
    for i in range([29,14,9][k]):
        xx=[448,430,422][k]-i
        yy=2+7*k+i//4
        half=18-(max(0,416-xx)//2)
        for j in range(-half,half+1):
            zz=z+j
            put(xx,yy,zz,'dark_oak_planks')
            put(xx,yy+1,zz,'red_carpet' if j%8==0 else stair('crimson',west))
        if i==0 and k>0:flat(xx,z-half,xx,z+half,yy+1,rail('z'))
 for u in [419,427,435,443,451]:
    for v in [-64,-51,-38]:
        chain(u,v,22,24)
        circle(u,v,1,21,'ochre_froglight')
 mark('新清华学堂','菱窗剧场',4,33,394,-51,west)
def arena():
 x,z=699,-347
 keep(644,-399,754,-294)
 mat='light_gray_concrete';win='gray_stained_glass'
 # Wide podium, oval hall and the two visible structural bow arches.
 fill(648,0,-393,750,5,-302,mat)
 fill(650,1,-391,748,5,-304,air)
 flat(648,-393,750,-302,6,'smooth_stone')
 for r in range(-42,43):
    for i in range(10):
        u=x+r;v=-293-i
        if abs(r)<5:continue
        y=1+i//2
        post(u,v,1,y,An);put(u,y,v,stair('smooth_quartz',north) if i%2==0 else Q)
 for side in [-1,1]:
    fill(x-4,1,z+side*42,x+4,5,z+side*50,air)
    for t in range(5,47,6):post(x+side*t,-302,1,6,P)
 rotunda(x,z,41,36,7,16,mat,2)
 rotunda(x,z,41,36,8,11,win,2)
 rotunda(x,z,42,37,13,15,'light_blue_stained_glass',2)
 for a in range(56):
    t=a*pi/28
    post(x+round(42*cos(t)),z+round(37*sin(t)),7,16,An)
 for j in range(17):
    r=round(41*sqrt(max(0,1-(j/16.3)**2)))
    rz=round(36*r/41)
    prev=round(41*sqrt(max(0,1-(max(0,j-1)/16.3)**2)))
    for k in range(r,prev+1):disc(x,z,k,round(36*k/41),16+j,'smooth_stone',2)
 disc(x,z,11,10,32,'smooth_stone')
 # Twin sweeping steel trusses.
 for dz in [-19,19]:
    for ix in range(-50,51):
        h=round(7+28*(1-(ix/50)**2))
        fill(x+ix,h-1,z+dz-1,x+ix,h+1,z+dz+1,'white_concrete')
        if ix%5==0:post(x+ix,z+dz,max(7,h-6),h-2,'iron_bars')
 for side in [-1,1]:
    fill(x-7,7,z+side*36,x+7,10,z+side*37,air)
    flat(x-10,z+side*35,x+10,z+side*39,11,'gray_stained_glass')
 for i in range(12):
    flat(690,-294-i,708,-294-i,1+i//2,stair('smooth_quartz',north) if i%2==0 else Q)
    if i>=4:flat(690,-294-i,708,-294-i,i//2,'smooth_stone')
 flat(x-11,-305,x+11,-305,11,'smooth_stone')
 plaque(x,11,-305,south,'综 合 体 育 馆',3.8,'#303d4c')
 flat(666,-375,732,-320,6,'birch_planks')
 S.match(x,z,8,14,'basketball',True)
 # Raise only the court pattern and hoops to the podium.
 V[Y0+6:Y0+11, Z0+z-8:Z0+z+9,X0+x-14:X0+x+15]=V[Y0:Y0+5,Z0+z-8:Z0+z+9,X0+x-14:X0+x+15].copy()
 flat(x-14,z-8,x+14,z+8,0,'smooth_stone')
 fill(x-14,1,z-8,x+14,5,z+8,air)
 for side in [-1,1]:
    for i in range(15):
        h=6+i//2;zz=z+side*(15+i)
        for j in range(-23,24):
            if abs(j)>19 and i>11:continue
            post(x+j,zz,6,h,'smooth_stone')
            if not j%9==0:put(x+j,h+1,zz,stair('warped' if i>6 else 'crimson',south if side>0 else north))
    for i in range(12):
        h=6+i//2;xx=x+side*(25+i)
        for j in range(-14,15):
            post(xx,z+j,6,h,'smooth_stone')
            if j%8:put(xx,h+1,z+j,stair('warped' if i>6 else 'crimson',east if side>0 else west))
 for k in range(12):
    t=pi*k/6;xx=x+round(27*cos(t));zz=z+round(21*sin(t))
    chain(xx,zz,19,28);flat(xx-1,zz-1,xx+1,zz+1,18,'sea_lantern')
 fill(696,18,-350,702,21,-344,'black_concrete')
 for dx in [-3,3]:post(699+dx,-347,22,31,'chain')
 plaque(699,19,-344,south,'清华 · 1911',1.6,'#f2cb4a')
 mark('综合体育馆','拱桁架穹顶体育馆',2,36,699,-295)
def aquatic():
 keep(562,-745,827,-663)
 f=next(f for f in L.geo.buildings if f.name=='陈明游泳馆')
 hallblock(564,-742,661,-686,[0,6,12,17],6,'light_gray_concrete',Q,'light_blue_stained_glass')
 clearspace(566,-741,659,-687,16)
 hallblock(577,-690,618,-669,[0,6,12],5,SS,Q)
 for i in range(6):
    for v in range(-690,-685):fill(594,1,v,600,5,v,air)
 fill(594,1,-669,600,5,-669,air)
 S.swimming(600,-715,25,12)
 S.swimming(644,-717,10,11)
 for dx in [-1,1]:
    for i in range(5):
        xx=644+dx*7
        post(xx,-702,1,3+i,SS)
        flat(xx,-710,xx,-702,3+i,'white_concrete')
 for z in range(-741,-686):
    rr=round(6*math.sin(pi*(z+742)/56))
    for h in [rr,rr-1]:flat(563,z,662,z,17+h,'smooth_stone' if z%9 else 'light_blue_stained_glass')
 for xx in range(568,659,7):
    for zz in range(-737,-686,10):chain(xx,zz,15,17)
    for z in [-733,-734,-695]:bench(xx,z,north if z==-695 else south,5,'warped')
 plaque(598,7,-669,south,'陈 明 游 泳 馆',3.5,'#245167')
 mark('陈明游泳馆','游泳与跳水馆',2,23,597,-669)
 # Air-supported gym.
 for i in range(14):
    a=round(25*sqrt(1-(i/14)**2));d=round(15*sqrt(1-(i/14)**2))
    for j in range(a,round(25*sqrt(1-(max(0,i-1)/14)**2))+1):disc(643,-1252,j,d,i+1,'white_concrete',2)
 disc(643,-1252,11,7,15,Q)
 fill(642,1,-1240,644,3,-1236,air)
 flat(626,-1261,659,-1244,0,'cyan_terracotta')
 for xx in range(629,660,6):
    for z in (-1257,-1249):
        flat(xx-1,z-2,xx+1,z+2,1,'blue_concrete')
        flat(xx-1,z,xx+1,z,2,rail('x','white_stained_glass_pane'))
 mark('气膜体育馆','气膜馆',1,15,643,-1237)

def education():
 # Humanities Library atrium: glazed rotunda, book stacks and concentric galleries.
 x,z=354,-343
 for y in range(1,29):
    circle(x,z,13,y,air)
    if y%4==0 and y<=20:
        circle(x,z,15,y,'oak_planks',4)
        circle(x,z,13,y+1,'dark_oak_fence[east=true,west=true]',1)
    if y<20:
        for i in range(24):
            t=i*pi/12
            xx=x+round(16*cos(t));zz=z+round(16*sin(t))
            put(xx,y,zz,'stripped_oak_log')
            if i%3 in (0,1):
                xx=x+round(17*cos(t));zz=z+round(17*sin(t))
                put(xx,y,zz,'bookshelf')
 circle(x,z,15,0,'oak_planks')
 for r in (4,8,12,14):circle(x,z,r,0,'stripped_spruce_wood',1)
 for y in (4,8,12,16,20):
    for k in range(16):
        t=pi*k/8
        put(x+round(cos(t)*14),y,z+round(sin(t)*14),'ochre_froglight')
 for k in range(6):
    r=13-k*2
    for i in range(3):circle(x,z,r+i,21+k,'light_blue_stained_glass',1)
 for k in range(12):
    a=k*pi/6
    for r in range(15):
        put(x+round(cos(a)*r),26-r//2,z+round(sin(a)*r),An)
 circle(x,z,1,26,'glass')
 fill(352,1,-331,356,3,-315,air)
 flat(349,-321,359,-314,4,'dark_oak_planks');plaque(354,4,-314,south,'凯 风 楼',2.1)
 keep(346,-318,361,-311)
 # Law Library: narrow full-height window fins and a two-storey portico.
 for z in [185,233]:
    sign=1 if z==233 else -1
    for xx in range(351,403):
        post(xx,z,1,24,'light_blue_stained_glass')
        post(xx,z+sign,1,25,air)
        if (xx-350)%3==0 and not (373<=xx<=382):
            post(xx,z+sign,1,24,'white_terracotta')
        if (xx-350)%3==0:post(xx,z+sign,17,24,'white_concrete')
        for h in [4,8,12,16,20,24]:
            put(xx,h,z,An)
    flat(350,z+sign,403,z+sign,16,Q)
 fill(368,1,228,385,7,235,air)
 flat(366,228,387,236,8,'smooth_quartz')
 for xx in [367,386]:
    fill(xx,1,230,xx+1,7,235,SS)
 plaque(376,8,236,south,'法律图书馆',3.5,'#322b2b')
 # Six teaching: elevated red bridges between the triangular volumes.
 for y in (5,14):
    for x1,z1,x2,z2 in [(463,-201,471,-195),(443,-186,450,-179),(465,-188,477,-182)]:
        link(x1,z1,x2,z2,y,y+4,'terracotta',Br,'light_blue_stained_glass')
 # Sunken octagonal garden at the science complex.
 cx,cz=-394,-506
 keep(-425,-532,-366,-485)
 def ring8(rx,rz):
    return np.int32([(cx+round(rx*cos(pi/8+i*pi/4)),cz+round(rz*sin(pi/8+i*pi/4))) for i in range(8)])+OFF
 for j in range(7):
    yy=-(j//2)
    pts=ring8(35-2*j,27-2*j)
    for level in range(yy,1):cv2.fillPoly(V[Y0+level],[pts],air)
    cv2.fillPoly(V[Y0+yy],[pts],grass if j>=6 else (b('bricks') if j==0 else b('smooth_stone')))
    if j%2:cv2.polylines(V[Y0+yy],[pts],True,b('moss_block'),2)
 for westside in [-1,1]:
    for xx in range(-3,4):
        for i in range(6):
            put(cx+xx,-i//2,cz+westside*(24-i*2),'stone_brick_slab[type=top]')
 # Distinctive green patinated roofs.
 for f in L.geo.buildings:
    if f.name=='理科楼':
        m,x0,z0=localpoly(f,3);p=V[:,z0+Z0:z0+Z0+m.shape[0],x0+X0:x0+X0+m.shape[1]]
        d=cv2.distanceTransform(m,cv2.DIST_C,3)
        for j in range(4):
            q=(d>j*2)
            p[Y0+21+j,q]=b('waxed_oxidized_cut_copper' if j%2 else 'waxed_oxidized_copper')
            p[Y0+22+j,q]=b('waxed_oxidized_cut_copper_slab')
        for x in range(-419,-366,7):
            post(x,-475,1,4,leaves('oak'));put(x,5,-475,leaves('vine') if False else leaves('azalea'))
 # Lee Shau Kee Science and Technology Building: linked towers with open middle court.
 keep(397,454,486,498)
 for xx in (383,480):
    hallblock(xx,436,xx+25,454,[28,32,36,40,44],5,'white_terracotta',Q,'cyan_stained_glass')
    for i in range(5):flat(xx+3+i*4,435,xx+3+i*4,435,40,'white_concrete')
 clearspace(430,490,451,525,8)
 fill(429,1,493,452,8,495,air)
 for x in (430,451):
    post(x,523,1,8,An);post(x,495,1,8,An)
 flat(429,494,452,526,9,'light_gray_stained_glass')
 for x in range(429,453,4):flat(x,492,x,526,9,An)
 flat(428,525,453,526,10,'white_terracotta')
 plaque(441,10,526,south,'李兆基科技大楼',3,'#29333e')
 for x in [419,467]:
    for z in [462,486]:
        circle(x,z,4,0,'polished_andesite')
        circle(x,z,3,0,grass)
        put(x,1,z,leaves('azalea'))
 link(406,465,482,469,16,20,'white_terracotta',SS,'light_blue_stained_glass')
 # FIT's sheltered south entry.
 fill(589,1,509,602,7,528,air)
 for x in (589,602):post(x,524,1,8,P)
 flat(588,514,603,525,8,'light_gray_stained_glass')
 flat(587,525,604,525,9,'gray_concrete');plaque(595,9,525,south,'FIT  信息科学技术大楼',3)
 # Academy of Arts. Horizontal north wall panels and twin glazed light wells.
 for z in (155,204):
    for xx in range(850,928):
        if L.building[z+Z0,xx+X0]:
            for y in range(4,22,4):put(xx,y,z,An)
 for xx in [890,911]:
    fill(xx,1,157,xx+8,28,169,'gray_stained_glass')
    for i in range(1,29,5):flat(xx,157,xx+8,169,i,'light_gray_concrete')
 plaque(876,15,155,north,'清 华 大 学 美 术 学 院',3.0,'#f7eac7')
 # Campus centre C-shaped curtain wall.
 for i in range(14):
    a=pi*(.33+i*.102)
    u=376+round(cos(a)*36);v=-973+round(sin(a)*36)
    if L.building[v+Z0,u+X0]:post(u,v,1,16,Q)
 for item in info:
    n=item['name']
    if n=='人文社科图书馆（凯风楼）':item.update(height=27,entry=(354,-315,south),method='专门建模')
    if n=='法律图书馆':item.update(height=25,entry=(376,236,south),method='专门建模')
    if n=='李兆基科技大楼':item.update(height=45,entry=(441,526,south),method='专门建模')
    if n=='老馆':item.update(entry=(95,-348,south),method='专门建模')
    if n=='理科楼':item.update(height=25,method='专门建模')
def construction():
 # Published construction envelope. The teaching and activity centre has sunken courts.
 x1,z1,x2,z2=554,-870,736,-766
 keep(549,-876,741,-758)
 tile(551,-875,740,-760,0,'smooth_stone','andesite',8)
 for y in (-12,-8,-4,0):
    flat(x1,z1,x2,z2,y,'polished_diorite')
    if y<0:fill(x1,y+1,z1,x2,y+3,z2,air)
    else:flat(x1,z1,x2,z2,y,grass)
    for x in range(x1+3,x2-1,9):
        for z in range(z1+3,z2-1,9):
            if y<0:
                post(x,z,y+1,y+3,P)
                put(x+1,y,z,'sea_lantern')
                if (x+z)%3==0:flat(x+2,z+2,x+5,z+2,y+1,'oak_planks')
 for x,z,rx,rz in [(590,-819,24,20),(650,-790,17,15),(697,-829,23,18),(643,-848,15,12)]:
    fill(x-rx,-11,z-rz,x+rx,1,z+rz,air)
    for y in (-12,-8,-4,0):
        walls(x-rx-1,z-rz-1,x+rx+1,z+rz+1,y,y,SS)
        for zz in [z-rz,z+rz]:flat(x-rx,zz,x+rx,zz,y+1,rail('x','gray_stained_glass_pane'))
        for xx in [x-rx,x+rx]:flat(xx,z-rz,xx,z+rz,y+1,rail('z','gray_stained_glass_pane'))
    flat(x-rx+2,z-rz+2,x+rx-2,z+rz-2,-12,grass)
    for xx in range(x-rx+3,x+rx-3,7):
        post(xx,z,-11,-6,'oak_log')
        for k in range(-1,2):circle(xx,z,3-abs(k),k-5,leaves('oak'))
    for j in range(13):
        xx=x-rx+j
        fill(xx,-11,z-1,xx,-j,z+1,'smooth_stone')
        flat(xx,z-1,xx,z+1,-j,stair('smooth_quartz',west))
    fill(x-rx,1,z-2,x-rx,2,z+2,air)
 for x,z in [(563,-865),(625,-825),(681,-790)]:
    hallblock(x,z,x+32,z+15,[0,6],6,'light_gray_concrete',Q,'cyan_stained_glass')
    fill(x+13,1,z+15,x+19,4,z+15,air);flat(x+11,z+15,x+21,z+18,5,'light_gray_stained_glass')
 # Construction hoardings. Do not present unverified plans as finished buildings.
 def hoarding(x1,z1,x2,z2,name):
    walls(x1,z1,x2,z2,1,2,'light_gray_concrete')
    walls(x1,z1,x2,z2,3,3,'cyan_terracotta')
    cx=(x1+x2)//2
    fill(cx-3,1,z2,cx+3,3,z2,air)
    flat(cx-7,z2,cx+7,z2,4,'gray_concrete')
    for x in (cx-5,cx+5):post(x,z2,1,3,'gray_concrete')
    plaque(cx,4,z2,south,name+'  ·  建设中',2.4)
 hoarding(551,-875,740,-761,'学生活动中心')
 hoarding(930,0,1058,103,'科学博物馆')
 for item in info:
    if item['id'] in (1371214608,1371214609,1371214611):
        item.update(name='科学博物馆（在建区域）',method='施工区示意')
 for x1,z1,x2,z2 in [(949,10,1007,66),(951,66,1049,85)]:
    for y in [0,6,12,18]:
        flat(x1,z1,x2,z2,y,'smooth_stone')
        if y==18:continue
        for x in range(x1,x2,7):
            for z in range(z1,z2,7):post(x,z,y+1,y+5,'polished_andesite')
    for u in range(x1,x2,3):post(u,z2,1,19,'iron_bars')
    for v in range(0,20,3):flat(x1,z2,x2,z2,v,rail('x'))
 # The school pool construction area.
 # School pool building site is represented in sitefit.py.
 keep(-215,-966,-134,-889)
 tables['施工区示意']=3
def modern():
 museum();newhall();arena();aquatic();education();construction()
