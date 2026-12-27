from blocks import *
from land import geo,court,regionrect,special
white='white_concrete'
green='green_terracotta'
def stadium(x,z,r,half,strokew=8,sideways=False):
 def stripe(r,col,thick=-1):
    a=V[Y0]; c=b(col)
    dx,dz=(half,0) if sideways else (0,half)
    if thick==-1:
        for t in [-1,1]:circle(x+t*dx,z+t*dz,r,0,col)
        flat(x-(dx or r),z-(dz or r),x+(dx or r),z+(dz or r),0,col)
    else:
        for t in [-1,1]:
            if sideways:
                ang=90 if t<0 else -90
                flat(x-half,z+t*r,x+half,z+t*r,0,col)
            else:
                ang=180 if t<0 else 0
                flat(x+t*r,z-half,x+t*r,z+half,0,col)
            cv2.ellipse(a,(x+X0+t*dx,z+Z0+t*dz),(r,r),0,ang,ang+180,c,thick)
 stripe(r+1,'smooth_stone');stripe(r,'red_terracotta')
 for i in range(0,strokew+1,2):
    stripe(r-i,'pink_terracotta' if 0<i<strokew else white,1)
 stripe(r-strokew-1,'green_concrete')
 if not sideways:
    for s in [-1,1]:
        for u in range(strokew):
            flat(x+(r-u)*s,z+half-2*u,x+(r-u)*s,z+half-2*u-1,0,white)
        for u in range(0,strokew+1,2):
            flat(x+(r-u)*s,z+half-10,x+(r-u)*s,z+half,0,white if u in [0,strokew] else 'light_gray_terracotta')
        for v in [-1,1]:
            tower(x+s*(r+3),z+v*(half+3),24)
 else:
    flat(x-half,z-r,x-half,z-r+strokew,0,white)
 regionrect(special,x-(r+half if sideways else r),z-(r if sideways else r+half),x+(r+half if sideways else r),z+(r if sideways else r+half))
 tables['跑道']+=1
def tower(x,z,h):
 post(x,z,1,2,'polished_andesite')
 post(x,z,3,h-3,'iron_block')
 for i in range(-2,3):
    post(x+i,z,h-2,h,'sea_lantern')
 flat(x-2,z,x+2,z,h+1,'smooth_stone_slab')
def football(x,z,w,l,sideways=False):
 def pos(u,v):return (x+v,z+u) if sideways else (x+u,z+v)
 def rect(a,d,c,e,t=white,y=0):flat(*pos(a,d),*pos(c,e),y,t)
 def edge(a,d,c,e,t=white,y=0):walls(*pos(a,d),*pos(c,e),y,y,t)
 for j in range(-l+1,l,6):rect(-w+1,j,w-1,min(l-1,j+5),'green_wool' if ((j+l)//6)%2 else green)
 edge(-w,-l,w,l)
 rect(-w,0,w,0);circle(x,z,max(3,round(l*.17)),0,white,1)
 for s in [-1,1]:
    end=l*s; r=max(2,round(w*.11))
    edge(-round(w*.58),end,round(w*.58),end-s*round(l*.31))
    edge(-round(w*.27),end,round(w*.27),end-s*round(l*.1))
    rect(0,end-s*round(l*.21),0,end-s*round(l*.21))
    rect(-r,end,r,end,white,3)
    for u in [-r,r]:
        post(*pos(u,end),1,3,white)
        diag(*pos(u,end)[:1],3,pos(u,end)[1],pos(u,end+2*s)[0],1,pos(u,end+2*s)[1],white)
        xx,zz=pos(w*(u//r),end)
        post(xx,zz,1,1,'bamboo_fence');put(xx,2,zz,'yellow_wool')
    for y in [1,2]:rect(-r,end+s*2,r,end+s*2,rail('z' if sideways else 'x','white_stained_glass_pane'),y)
 tables['足球场']+=1
def match(x,z,w,l,sport,sideways=False):
 def pos(u,v):return (x+v,z+u) if sideways else (x+u,z+v)
 def seg(a,d,c,e,t=white,y=0):flat(*pos(a,d),*pos(c,e),y,t)
 def edge(a,d,c,e,t=white,y=0):walls(*pos(a,d),*pos(c,e),y,y,t)
 ax='z' if sideways else 'x'
 wall=rail(ax,'white_stained_glass_pane')
 if sport=='basketball':
    seg(-w,-l,w,l,'cyan_terracotta')
    circle(x,z,3,0,'orange_terracotta');circle(x,z,3,0,white,1)
    for s in (-1,1):
        c=pos(0,(l-1)*s)
        cv2.ellipse(G,(c[0]+X0,c[1]+Z0),(min(w-1,6),min(w-1,6)),0,((90 if s>0 else -90) if sideways else (180 if s>0 else 0)),((270 if s>0 else 90) if sideways else (360 if s>0 else 180)),b(white),1)
        seg(-2,l*s,2,(l-4)*s,'red_terracotta')
        edge(-2,l*s,2,(l-4)*s)
        post(*pos(0,l*s),1,4,'prismarine_wall')
        seg(-1,s*(l-1),1,s*(l-1),wall,4)
        put(*[pos(0,s*(l-2))[0],3,pos(0,s*(l-2))[1]],'acacia_trapdoor[half=top]')
    tables['篮球场']+=1
 elif sport in ('tennis','volleyball'):
    tennis=sport=='tennis'
    seg(-w,-l,w,l,'blue_terracotta' if tennis else 'orange_terracotta')
    if tennis:
        edge(-w+1,-l,w-1,l)
        edge(-w+1,-l//2,w-1,l//2)
        seg(0,-l//2,0,l//2)
    else:
        for s in (-1,1):seg(-w,s*3,w,s*3)
    seg(-w,0,w,0,rail(ax,'gray_stained_glass_pane'),1 if tennis else 2)
    for s in (-1,1):post(*pos(w*s,0),1,2 if tennis else 3,'iron_bars')
    tables['网球场' if tennis else '排球场']+=1
 edge(-w,-l,w,l)
 seg(-w,0,w,0)
def courts(x1,z1,x2,z2,n,m,sport,sideways=False):
 dx=(x2-x1)/n;dz=(z2-z1)/m
 flat(x1,z1,x2,z2,0,'green_concrete' if sport=='tennis' else 'red_terracotta' if sport=='basketball' else 'light_blue_terracotta')
 regionrect(special,x1,z1,x2,z2)
 for u in range(n):
    for v in range(m):
        w,l=(dz,dx) if sideways else (dx,dz)
        mw,ml={'basketball':(7,13),'tennis':(6,12),'volleyball':(5,9)}[sport]
        match(round(x1+(u+.5)*dx),round(z1+(v+.5)*dz),max(3,min(mw,int(w*.5)-1)),max(5,min(ml,int(l*.5)-1)),sport,sideways)
 for x in (x1,x2):
    fill(x,1,z1,x,3,z2,rail('z'))
    for z in range(z1,z2,9):post(x,z,1,3,'green_concrete')
    for z in range(z1+8,z2,30):tower(x,z,10)
 for z in (z1,z2):
    fill(x1,1,z,x2,3,z,rail('x'))
    for x in range(x1,x2,10):post(x,z,1,3,'green_concrete')
    for u in range(n):
        x=round(x1+(u+.5)*dx)
        fill(x-1,1,z,x+1,2,z,air)
def stand(x,z1,z2,side,n,roof=True):
 # x is the front edge, side extends away from the pitch.
 flat(x,z1,x+side*(n+3),z2,0,'stone_bricks')
 for i in range(n+2):
    xx=x+side*i;hh=i//2+1
    fill(xx,1,z1,xx,hh,z2,'smooth_stone')
    if i%2==1:
        for z in range(z1+2,z2-1):
            if (z-z1)%16 not in (0,1):put(xx,hh+1,z,stair('warped' if ((z-z1)//16)%2 else 'dark_oak',east if side>0 else west))
    else:
        flat(xx,z1,xx,z2,hh+1,'smooth_stone_slab')
 x2=x+side*(n+1)
 if roof:
    for z in range(z1+1,z2,10):
        post(x2,z,n//2+1,n//2+8,'quartz_pillar')
        diag(x2,n//2+6,z,x+side*3,n//2+9,z,'iron_block')
        put(x2-side*3,n//2+6,z,'sea_lantern')
    for k in range(n+2):
        h=n//2+9-k//5
        flat(x+side*k,z1,x+side*k,z2,h,'smooth_quartz_slab' if k%2 else 'smooth_quartz')
def swimming(x,z,w,l,inside=False,deck=0):
 for d in range(3):
    flat(x-w-2,z-l-2,x+w+2,z+l+2,deck-d,'white_concrete')
 for v in [-1,-2]:flat(x-w,z-l,x+w,z+l,deck+v,water)
 flat(x-w,z-l,x+w,z+l,deck,air)
 flat(x-w,z-l,x+w,z+l,deck-3,'light_blue_concrete')
 for i in range(-w+1,w,3):
    flat(x+i,z-l+1,x+i,z+l-1,deck-3,'blue_concrete')
    for j in range(-l+1,l,2):put(x+i,deck-1,z+j,'yellow_concrete' if abs(j)>l-6 else 'red_concrete')
    put(x+i,deck+1,z+l+1,'smooth_quartz_slab')
    put(x+i,deck+1,z-l-1,'smooth_quartz_slab')
 for xx in [x-w+1,x+w-1]:
    for zz in [z-l+1,z+l-1]:
        post(xx,zz,deck-3,deck-3,'sea_lantern')
 tables['泳池']+=1
def facilities():
 for f in geo.polygons:
    if f['leisure']=='pitch' and f['sport'] in ('table_tennis','handball','climbing','gateball','skateboard','futsal') and f.g.area<4500:
        geom(G,f,b('lime_terracotta' if f['sport'] in ('gateball','futsal') else 'smooth_stone'))
 for x,z,r,l,w in [(693,-498,51,39,10),(-157,-461,47,39,8),(474,-975,52,38,10),(-181,-1015,46,2,6)]:
    stadium(x,z,r,l,w)
 for x,z,w,l in [(693,-498,34,52),(-157,-461,34,54),(474,-975,34,52),(-181,-1006,30,22)]:
    football(x,z,w,l)
 stadium(-120,544,34,34,6,True);football(-120,544,24,38,True)
 from sitefit import mapped_stand
 mapped_stand(253,-1);mapped_stand(255,1)
 mapped_stand(95,-1,False)
 stand(-207,-501,-397,-1,5,False)
 stand(529,-1018,-933,1,5,False)
 courts(549,-1071,678,-984,7,2,'tennis')
 courts(687,-1056,721,-987,2,2,'basketball')
 courts(550,-971,620,-906,4,2,'basketball')
 courts(645,-649,750,-612,6,1,'basketball')
 courts(550,-595,601,-568,3,1,'volleyball')
 courts(550,-566,601,-522,2,3,'basketball',True)
 courts(550,-477,601,-431,2,3,'basketball',True)
 courts(550,-429,601,-405,3,1,'volleyball')
 courts(788,-442,844,-406,3,1,'volleyball')
 courts(555,-390,595,-296,2,3,'tennis')
 courts(789,-391,839,-289,3,3,'tennis')
 courts(-460,-357,-418,-320,2,1,'tennis')
 courts(-257,-535,-223,-504,2,1,'basketball')
 courts(-303,-535,-258,-501,1,1,'volleyball',True)
 courts(-206,-1096,-139,-1068,4,1,'basketball')
 courts(-136,421,-102,461,2,1,'tennis')
 courts(-24,535,1,573,1,1,'tennis')
 courts(955,834,976,865,1,1,'basketball')
 courts(204,733,300,778,5,1,'basketball')
 # Baseball diamond and infield.
 flat(788,-590,846,-447,0,'green_wool')
 pts=np.int32([[816,-458],[789,-525],[790,-563],[804,-585],[828,-585],[844,-558],[846,-525]])+OFF
 cv2.fillPoly(G,[pts],b('green_terracotta'))
 path3([(816,-458),(789,-527)],0,white);path3([(816,-458),(845,-527)],0,white)
 pts=[(816,-458),(797,-477),(816,-496),(835,-477),(816,-458)]
 path3(pts,0,'terracotta',3);circle(816,-477,4,0,'terracotta')
 for x,z in pts:flat(x-1,z-1,x+1,z+1,0,white)
 for x in [787,847]:
    for z in range(-588,-447,22):post(x,z,1,6,'iron_bars')
    fill(x,1,-588,x,5,-447,rail('z'))
 tile(-481,-12,-326,80,0,'smooth_stone','polished_andesite',7)
 swimming(-352,24,13,24);swimming(-406,39,30,18)
 for x in range(-469,-352,6):bench(x,70,north,5,'warped')
 for y in range(1,5):
    flat(-417,-3,-398,-3,y,'smooth_quartz')
    flat(-417,-3,-417,12,y,'smooth_quartz')
 plaque(-408,3,-3,south,'西湖游泳池',2.4,'#20516d')
 # School and campus playground equipment.
 for x,z in [(-102,614),(-95,614),(150,-570),(156,-570),(387,-625),(393,-625)]:
    flat(x-1,z-2,x+1,z+2,1,'blue_concrete')
    flat(x-1,z,x+1,z,2,rail('x','white_stained_glass_pane'))
 tables['棒球场']=1
 status(f'Sports: {tables}')
