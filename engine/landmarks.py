"""Landmark construction. Architectural extents come from the local projected footprints."""
from blocks import *
import land as L
import architecture as A
import sports as S
Q='smooth_quartz';P='quartz_pillar';Qb='quartz_block';Qs='smooth_quartz_slab';Cb='chiseled_quartz_block'
Sb='stone_bricks';An='polished_andesite';Gx='gray_stained_glass';Br='bricks';SS='smooth_sandstone'
DG='deepslate_tiles';DP='polished_deepslate';BG='deepslate_bricks';SL='smooth_stone_slab'
def keep(x,z,a,c):
 L.regionrect(L.special,x,z,a,c)
def mark(name,style,n,h,x,z,side=south):
 for item in info:
    if item['name']==name:
        item.update(category=style,levels=n,height=h,entry=(x,z,side),method='专门建模')
        return
def cornice(x1,z1,x2,z2,y,mat=Q):
 walls(x1,z1,x2,z2,y,y,mat)
def urn(x,z,y=1,flower='red_tulip'):
 put(x,y,z,'polished_andesite')
 put(x,y+1,z,'potted_'+flower)
 for r,s in [(.42,0),(.55,.58),(.62,.82)]:
    post3(x+.5,y+s,z+.5,r*2,.14,r*2,'smooth_sandstone')
def column(x,z,y1,y2,ionic=True):
 post(x,z,y1,y2,P)
 put(x,y1,z,Cb);put(x,y2,z,Cb)
 for h,rad,k in [(y1,1.54,.25),(y1+.65,1.3,.18),(y1+.88,1.18,.2),(y2-.2,1.22,.2),(y2+.72,1.64,.27)]:
    post3(x+.5,h,z+.5,rad,k,rad,Q)
 if ionic:
    for s in (-1,1):
        post3(x+.5+s*.59,y2+.15,z+.5,.43,.49,1.19,'quartz_block')
        post3(x+.5+s*.60,y2+.29,z+1.13,.17,.17,.12,'light_gray_terracotta')
def lanterns(x,z,h=5,t=1):
 post(x,z,1,1,'polished_blackstone')
 post(x,z,2,h-1,'polished_blackstone_wall')
 put(x,h,z,'sea_lantern')
 put(x,h+1,z,'polished_blackstone_slab')
 if t==3:
    for i in [-1,1]:
        put(x+i,h-2,z,rail('x'));put(x+i,h-1,z,'ochre_froglight')
def gate():
 keep(-12,-28,12,20)
 clearspace(-9,-8,9,7)
 tile(-12,-6,12,5,0,'smooth_stone','polished_andesite',6)
 flat(-3,-11,3,6,0,'smooth_stone')
 for side in [-1,1]:
    x=8*side
    post(x,0,1,5,'deepslate_bricks');put(x,1,0,'polished_andesite')
    post(5*side,0,1,7,'deepslate_bricks')
    for i in (3,4):
        post(side*i,0,1,9,'deepslate_bricks')
        for z in (-1,1):
            xx=side*i;column(xx,z,1,8,False)
            post(xx,z,2,7,air)
            for w,l in [(.83,.52),(.71,.71),(.52,.83)]:
                post3(xx+.5,2,z+.5,w,6.04,l,Q)
            for y,w in [(2,1.0),(2.19,.91),(7.65,.93),(7.83,1.06)]:post3(xx+.5,y,z+.5,w,.14,w,SS if y==2.19 else Q)
            for p in [-1,1]:
                post3(xx+.5+p*.34,2.43,z+.5+.27*z,.067,5.22,.065,SS)
    for k in (-1,1):
        post3(x+.5,1,.5+k*.42,1.17,.34,.69,An)
        post3(x+.5,4.43,.5+k*.50,1.22,.39,.29,Q)
        post3(5*side+.5,1,.5+k*.46,1.08,.36,.60,An)
        post3(side*4+.5,8.85,.5+k*1.12,2.52,.24,1.5,Q)
    flat(5*side,0,x,0,5,Q)
    flat(5*side,0,x,0,6,Qs)
    put(side*5,6,0,Q)
    put(side*5,7,0,stair('smooth_quartz',west if side>0 else east))
    put(side*6,6,0,stair('smooth_quartz',west if side>0 else east))
    put(side*6,4,0,stair('smooth_quartz',west if side>0 else east,True))
    put(side*7,4,0,stair('smooth_quartz',east if side>0 else west,True))
    for z in [0,1]:
        for dx in [5,8]:
            c=dx*side+.5
            post3(c,1,.5+(z-.5)*1.05,1.15,.22,.17,An)
            post3(c,4.85,.5+(z-.5)*1.08,1.22,.18,.27,Q)
        for dx in (6,7):
            post3(side*dx+.5,5.74,.5+(z-.5)*1.1,1.04,.17,.30,Q)
    for u in [3,4]:
        post3(u*side+.5,9.02,.5,1.05,.62,2.56,Q)
    put(2*side,6,0,stair('smooth_quartz',east if side>0 else west,True))
    put(1*side,7,0,stair('smooth_quartz',east if side>0 else west,True))
    # Corbels above the smaller openings, and the two projecting capitals.
    for z in [1,-1]:
        for i in [3,4]:
            put(i*side,9,z,'smooth_quartz_slab')
        post3(3.95*side+.5,8.54,z+.5,2.85,.27,1.5,Q)
        post3(3.95*side+.5,9.04,z+.5,2.96,.16,1.6,Q)
    for a in range(11):
        theta=a*pi/20
        cx=.5+side*2.67*math.cos(theta);y=4.2+2.67*math.sin(theta)
        post3(cx,y,.5,.44,.38,1.32,Q)
    for a in (4,5,8):
        put(side*a,1,4,'chiseled_sandstone')
        put(side*a,2,4,'potted_azalea_bush' if a==4 else 'potted_red_tulip')
    for x in [6,8]:
        post3(side*x+.5,5.99,.5,.8,.43,1.06,Q)
 flat(-3,0,3,0,7,Q);flat(-3,0,3,0,8,Q);flat(-4,0,4,0,9,Q)
 flat(-2,0,2,0,10,Qs)
 post3(.5,8.98,.5,9.8,.23,2.28,Q)
 post3(.5,9.35,.5,9.6,.22,2.02,Q)
 post3(.5,7.68,.5,5.6,1.22,1.22,Q)
 for k in [-1,1]:
    front=.5+k*.65
    for i in [-1,1]:post3(.5+i*2.28,7.63,front,.08,1.32,.07,An)
    for y in [7.61,8.92]:post3(.5,y,front,4.66,.07,.07,An)
    for i in range(-11,12):post3(.5+i*.40,9.23,.5+k*1.03,.18,.14,.20,Q)
    label(.5,7.72,front+k*.053,'園 華 清' if k>0 else '清 華 園',4.65,south if k>0 else north,'#181816',0,'seal')
 post3(.5,9.65,.5,5,.48,1.27,Q)
 post3(.5,10.08,.5,2,.18,1.15,Q)
 for x in [-11,11]:
    for z in (-12,3):
        put(x,1,z,'polished_andesite')
        put(x,2,z,'lantern')
 for x in [-9,9]:
    for z in range(-97,-17,17):lanterns(x,z)
 tables['二校门三拱']=1
def sundial():
 x,z=18,-118
 keep(10,-125,26,-108)
 circle(x,z,7,0,'stone_bricks');circle(x,z,5,0,'smooth_stone')
 circle(x,z,2,1,'smooth_stone_slab')
 flat(x-1,z-1,x+1,z+1,1,An)
 post3(x+.5,1.96,z+.5,2.1,.23,2.1,'polished_diorite')
 post3(x+.5,2.17,z+.5,1.5,.94,1.5,'andesite')
 post3(x+.5,3.08,z+.5,1.95,.22,1.87,'polished_diorite')
 post3(x+.5,3.28,z+.5,1.08,.34,1.0,'polished_blackstone')
 for i in range(-6,7):
    half=math.sqrt(max(0,1.08**2-(i*.16)**2))
    post3(x+.5,3.81+i*.10,z+.5+i*.124,half*2,.18,.18,'weathered_copper')
 for i in range(10):post3(x+.5,3.82+i*.085,z+.5-i*.075,.08,.15,.12,'blackstone')
 label(x+.5,2.37,z+1.27,'行勝於言',1.16,south,'#202429',0,'seal')
 for i in (-1,1):
    urn(x+4*i,z+2,1,'poppy')
def crown(x,z,r,base,h,mat='exposed_copper',trim='waxed_weathered_copper'):
 prev=r
 for k in range(h+1):
    rr=round(r*math.sqrt(max(0,1-(k/(h+.35))**2)))
    for j in span(rr,prev):circle(x,z,j,k+base,mat,2)
    for a in range(16):
        az=pi*a/8;put(x+round(rr*cos(az)),k+base,z+round(rr*sin(az)),trim)
    prev=rr
 circle(x,z,prev,base+h,trim)
 circle(x,z,2,base+h+1,'polished_deepslate_slab')
 put(x,base+h+1,z,'sea_lantern')
def concertseats(x,z,start,rows,half,y,aisles,step=4,mat='crimson',raised=True):
 c=0
 for j in range(rows):
    zz=z+start+j;yy=y+(j//step if raised else 0)
    for i in range(-half,half+1):
        if yy>=y:post(x+i,zz,y,yy,'red_wool' if any(abs(i-s)<1 for s in aisles) else 'dark_oak_planks')
        if any(abs(i-s)<1 for s in aisles):
            if raised and j%step==step-1:put(x+i,yy+1,zz,stair('dark_oak',south))
        else:put(x+i,yy+1,zz,stair(mat,south));c+=1
 return c
def auditorium():
 x,z=13,-303
 keep(-6,-331,32,-267)
 clearspace(-2,-325,28,-280,34)
 # Cruciform brick wings, raised stone podium and terracotta gables.
 for x1,z1,x2,z2 in [(-2,-314,28,-293),(3,-325,23,-286)]:
    fill(x1,0,z1,x2,2,z2,'polished_andesite')
    flat(x1+1,z1+1,x2-1,z2-1,2,'oak_planks')
    walls(x1,z1,x2,z2,3,14,Br)
    walls(x1,z1,x2,z2,3,3,'polished_granite')
    walls(x1,z1,x2,z2,13,13,SS)
    for k in range(6):
        if x1==-2:
            for dz in [-1,1]:
                zz=z1+2*k if dz<0 else z2-2*k
                flat(x1,zz,x2,zz-dz,14+k,Br)
                for wx in (x1,x2):
                    flat(wx,zz,wx,zz-dz,14+k,'smooth_sandstone_slab')
            for wx in (x1,x2):flat(wx,z1+2*k,wx,z2-2*k,13+k,Br)
        else:
            for sg in [-1,1]:
                xx=x+sg*(10-k*2)
                flat(xx,z1,xx-sg,z2,14+k,Br)
                flat(xx,z1,xx-sg,z1,14+k,Qs)
                flat(xx,z2,xx-sg,z2,14+k,Qs)
            for wz in [z1,z2]:flat(x1+2*k,wz,x2-2*k,wz,13+k,Br)
 # Reopen cross-shaped interior where the gabled wings meet.
 fill(4,3,-324,22,13,-287,air)
 fill(-1,3,-313,27,13,-294,air)
 for i in [-1,1]:
    sx=x+15*i
    for zz in (-310,-303,-296):
        fill(sx,5,zz-2,sx,9,zz+2,Gx);fill(sx,10,zz-1,sx,11,zz+1,Gx)
        post(sx,zz,5,11,'dark_oak_log')
        flat(sx,zz-2,sx,zz+2,8,'dark_oak_wood')
        flat(sx+i,zz-2,sx+i,zz+2,4,'smooth_sandstone_slab[type=top]')
        post(sx,zz+3,4,12,Br)
        for sign in [-1,1]:
            post3(sx+.5+i*.48,5,zz+.5+sign*1.38,.23,5,.13,'brown_terracotta')
    for zz in (-322,-318,-290):
        fill(x+i*10,5,zz-1,x+i*10,10,zz+1,Gx)
        flat(x+i*10,zz-1,x+i*10,zz+1,8,'dark_oak_wood')
    for xx in [x+i*11,x+i*14]:
        post(xx,-293,4,12,'polished_granite')
 for xx in range(5,23,4):
    fill(xx,5,-325,xx+1,10,-325,Gx)
 # Octagonal drum with the exposed curved copper roof.
 for y in range(14,22):
    for ix in range(-12,13):
        for iz in range(-12,13):
            dist=max(abs(ix),abs(iz),(abs(ix)+abs(iz))*.7071)
            if dist<10.8:
                put(x+ix,y,z+iz,air)
            elif dist<12.22:
                put(x+ix,y,z+iz,SS if y==20 else Br)
 for r,y,t in [(12,20,'polished_andesite'),(12,21,'stone_bricks'),(11,22,'waxed_weathered_cut_copper')]:circle(x,z,r,y,t,2)
 for a in range(32):
    t=a*pi/16
    put(x+round(11.55*cos(t)),19,z+round(11.55*sin(t)),'ochre_froglight')
 crown(x,z,11,22,6,'waxed_weathered_copper','waxed_oxidized_cut_copper')
 # Lobby, marble front, Ionic columns and high entablature.
 fill(3,0,-292,23,2,-281,'polished_andesite')
 flat(3,-292,23,-281,2,'smooth_stone')
 for sx in [3,23]:
    fill(sx,3,-292,sx,12,-282,Br)
    post(sx,-282,3,13,Br)
    fill(sx,5,-290,sx,9,-288,Gx)
 for xx in [8,13,18]:
    fill(xx-1,3,-286,xx+1,10,-286,'dark_oak_planks')
    fill(xx-1,6,-286,xx+1,9,-286,Gx)
    post(xx,-286,6,9,'dark_oak_log')
    flat(xx-1,-286,xx+1,-286,10,SS)
    for u in [-2,2]:post(xx+u,-286,3,11,SS)
    for i in (-1,0,1):post(xx+i,-286,3,5,air)
    chain(xx,-284,9,11)
 for xx in [6,10,16,20]:
    column(xx,-282,3,11)
    for axisdir in [-1,1]:
        post3(xx+.5+axisdir*.49,4.22,-281.5,.16,6.68,.51,Q)
        post3(xx+.5,4.22,-281.5+axisdir*.49,.51,6.68,.16,Q)
 flat(3,-292,23,-281,12,'smooth_sandstone')
 flat(3,-291,23,-281,13,Br)
 fill(4,12,-282,22,14,-281,Q)
 flat(3,-283,23,-280,15,Qs)
 flat(6,-282,20,-281,15,Q)
 for xx in range(5,22):
    post3(xx+.5,12.08,-279.94,.38,.32,.47,Q)
 for r,y in [(10,12.58),(10,13.89),(11,14.97),(9,15.55)]:
    post3(13.5,y,-279.99,r*2,.15,.34,Q)
 for xx in (5,21):put(xx,13,-281,Cb)
 for i in range(4):
    h=2-i//2
    flat(4,-280+i,22,-280+i,h,Qs if i%2==0 else Q)
    if h==2:flat(4,-280+i,22,-280+i,1,'polished_andesite')
 # Graduated front steps from street to the podium.
 for i in range(5):
    for j in range(-9,10):
        z0=-277-i
        post(x+j,z0,1,2,air)
        if i>=2:put(x+j,1,z0,'polished_diorite')
        put(x+j,1+i//2 if i<4 else 2,z0,'smooth_quartz_slab' if i%2==0 and i<4 else Q)
 for i in (-1,1):
    for dz in range(5):post(x+i*10,-277-dz,1,1+dz//2,An)
    for z0 in [-274,-284]:lanterns(x+12*i,z0,4)
 # Stage, proscenium, curtains, golden trim, raked stalls, central aisle, and balcony.
 fill(4,3,-324,22,4,-317,'dark_oak_planks')
 fill(5,5,-323,21,13,-323,'red_wool')
 fill(7,6,-322,19,11,-322,'white_concrete')
 for sx in [4,5,6,20,21,22]:post(sx,-318,5,13,'red_wool' if sx%2 else 'red_concrete')
 flat(4,-318,22,-318,13,'red_wool')
 flat(5,-318,21,-318,12,'yellow_terracotta')
 for sx in (5,21):
    flat(sx-1,-316,sx+1,-316,3,stair('dark_oak',north));flat(sx-1,-317,sx+1,-317,4,stair('dark_oak',north))
 n=concertseats(x,z,-11,19,8,2,[-5,0,5],6)
 for zz in range(-315,-294):
    for ix in [-9,9]:
        yy=2+min(3,max(0,(zz+314)//6))
        post(x+ix,zz,2,yy,'dark_oak_planks')
 for i in range(5):
    for xx in range(4,23):
        yy=5-i
        if yy<3:continue
        post(xx,-295+i,3,yy,stair('dark_oak',north))
 for side in [-1,1]:
    for u in range(4):
        sx=x+(10+u)*side
        for zz in range(-312,-294):
            put(sx,2,zz,'oak_planks')
            put(sx,3,zz,'red_carpet' if zz%5==0 else stair('crimson',south))
    for i in range(8):
        flat(x+8*side,-287-i,x+9*side,-287-i,3+i,stair('dark_oak',north))
 flat(4,-296,22,-290,9,'dark_oak_planks')
 flat(4,-296,22,-296,10,rail('x'))
 n+=concertseats(x,z,8,4,7,9,[-5,0,5],3)
 for k in range(16):
    a=pi*k/8;cx=x+round(cos(a)*7);cz=z+round(sin(a)*7)
    chain(cx,cz,16,24)
 circle(x,z,4,18,'gold_block',1)
 for i in range(-3,4,2):
    for j in [-1,1]:chain(x+i,z+j*3,16,18)
 post(x,z,18,27,'chain')
 circle(x,z,2,17,'ochre_froglight');circle(x,z,1,16,'sea_lantern')
 for zz in [-289,-297,-311,-317]:
    for sx in [5,21]:put(sx,12,zz,'ochre_froglight')
 mark('大礼堂','大礼堂穹顶',2,29,13,-281)
 tables['大礼堂座席方块']=n+8*sum(j%5!=0 for j in range(-312,-294))

def hallblock(x1,z1,x2,z2,heights,bay=4,mat='white_terracotta',band='smooth_sandstone',glass='light_gray_stained_glass',openbase=False):
 for n,(y1,y2) in enumerate(zip(heights,heights[1:])):
    flat(x1,z1,x2,z2,y1,'polished_diorite')
    walls(x1,z1,x2,z2,y1,y2,mat)
    if n==0 and openbase:
        fill(x1,y1+1,z2,x2,y2-1,z2,air)
    for r in [z1,z2]:
        if openbase and r==z2 and n==0:continue
        for x in range(x1+2,x2-1,bay):
            fill(x,y1+1+(y2-y1>3),r,min(x+bay-3,x2-1),y2-1,r,glass)
            if y2-y1>=5:flat(x,r,x+bay-3,r,y2-2,'gray_terracotta')
    for r in [x1,x2]:
        for z in range(z1+2,z2-1,bay):
            fill(r,y1+1+(y2-y1>3),z,r,y2-1,min(z+bay-3,z2-1),glass)
    for z in range(z1+3,z2-1,7):
        for x in range(x1+4,x2-2,7):put(x,y1,z,'sea_lantern')
    if n>0:
        for z in range(z1+5,z2-3,10):
            for x in range(x1+6,x2-3,12):
                post(x,z,y1+1,y2-1,P)
                for r in (-1,1):
                    flat(x+r*2,z-1,x+r*2,z+1,y1+1,'dark_oak_planks')
                    put(x+r*3,y1+1,z,stair('spruce',east if r==1 else west))
    if y2<heights[-1]:
        for i in range(y2-y1):
            sx=x1+3+i
            flat(sx,z1+2,sx,z1+3,y1+i+1,stair('smooth_quartz',east))
    if n>0:
        for i in range(y1-heights[n-1]):flat(x1+3+i,z1+2,x1+3+i,z1+3,y1,stair('smooth_quartz',east) if i==y1-heights[n-1]-1 else air)
 top=heights[-1]
 flat(x1-1,z1-1,x2+1,z2+1,top,band)
 flat(x1+1,z1+1,x2-1,z2-1,top,'smooth_stone')
 walls(x1-1,z1-1,x2+1,z2+1,top+1,top+1,'smooth_sandstone_slab')
 for z in range(z1+4,z2-1,7):
    for x in range(x1+4,x2-1,7):put(x,top,z,'sea_lantern')
def portal(x,y,z,w,h,side=south,material=SS,glazing=Gx):
 dx,dz=dirs[side]
 for k in span(-w,w):
    u=x+dz*k;v=z+dx*k;top=y+h+round(sqrt(max(0,w*w-k*k)))
    post(u,v,y,top,glazing)
    put(u,top+1,v,material)
    put(u+dx,top+1,v+dz,material)
    if k in [-w,w]:post(u+dx,v+dz,y,top,material)
    if k==0:post(u,v,y,top,'dark_oak_log')
    if y+h>y:put(u,y+h,v,'dark_oak_wood')
def link(x1,z1,x2,z2,y1=6,y2=14,mat='white_terracotta',trim=SS,window=Gx,bay=4):
 flat(x1,z1,x2,z2,y1,trim)
 walls(x1,z1,x2,z2,y1+1,y2-1,mat)
 flat(x1,z1,x2,z2,y2,trim)
 lx=x2-x1>z2-z1
 for i in range(x1+1 if lx else z1+1,x2 if lx else z2,bay):
    for j in range(y1+2,y2-1,4):
        if lx:
            for z in [z1,z2]:fill(i,j,z,min(i+bay-3,x2-1),min(j+2,y2-1),z,window)
            if j+3<y2:flat(x1,z1,x2,z2,j+3,trim)
        else:
            for x in [x1,x2]:fill(x,j,i,x,min(j+2,y2-1),min(i+bay-3,z2-1),window)
            if j+3<y2:flat(x1,z1,x2,z2,j+3,trim)
 if lx:
    for x in [x1,x2]:
        fill(x,y1+1,z1+2,x,y1+3,z2-2,air)
        for z in [z1,z2]:post(x,z,1,y1,P)
    for x in range(x1+3,x2,5):put(x,y1,(z1+z2)//2,'sea_lantern')
 else:
    for z in [z1,z2]:
        fill(x1+2,y1+1,z,x2-2,y1+3,z,air)
        for x in [x1,x2]:post(x,z,1,y1,P)
    for z in range(z1+3,z2,5):put((x1+x2)//2,y1,z,'sea_lantern')
def flag(x,z,y,h,w,run=1):
 post(x,z,y,y+1,'polished_andesite')
 post(x,z,y+2,y+h,'iron_bars[north=false,south=false,east=false,west=false]')
 post3(x+.5,y+h+.93,z+.5,.26,.28,.26,'gold_block')
 for i in range(1,w+1):
    off=round(math.sin(i*.71));u=x+i*run
    post(u,z+off,y+h-round(w*.65)-i//5+1,y+h-i//5,'red_concrete' if i%6<3 else 'red_wool')
    if i in [1,2,3]:
        post3(u+.52,y+h-.28+(i%2)*.29,z+off+1.013,.31 if i==1 else .12,.35 if i==1 else .12,.03,'yellow_concrete')
def main():
 cx=694
 keep(629,-44,755,38);keep(653,-128,735,-71)
 # Four-storey classroom wings, raised corner stair towers and two pairs of glazed bridges.
 for x1,z1,x2,z2 in [(598,-118,615,-104),(598,-18,617,-1),(768,-18,787,-1),(770,-119,788,-105)]:
    hallblock(x1,z1,x2,z2,[17,21],4,SS,SS)
 for x1,z1,x2,z2 in [(617,-63,640,-54),(749,-62,768,-54),(561,-1,571,24),(812,0,825,29)]:
    link(x1,z1,x2,z2,6,17)
 for item in info:
    if item['name'] in ('西主楼','东主楼'):
        item.update(height=22,levels=4,method='主翼四层，角部五层')
 # Rear hall and two rows of windows in front of the lecture space.
 hallblock(675,-105,714,-65,[0,5,10,15,20],4,'white_terracotta',SS)
 for y in range(1,21):
    r=19
    for x in range(-19,20):
        zi=-103-round(16*sqrt(max(0,1-(x/19)**2)))
        if y%5==0:flat(cx+x,zi,cx+x,-103,y,SS)
        post(cx+x,zi,y,y,'light_gray_stained_glass' if x%4 in (1,2) and 2<=y%5<=4 else 'white_terracotta')
        if abs(x)>14:flat(cx+x,zi,cx+x,zi+2,y,SS)
 fill(677,1,-105,712,13,-68,air)
 fill(679,1,-105,710,2,-99,'dark_oak_planks')
 fill(680,3,-105,709,11,-105,'red_concrete')
 fill(685,4,-104,704,10,-104,'white_concrete')
 concertseats(cx,-100,5,22,14,0,[-8,0,8],6,'dark_oak')
 for sx in [680,708]:
    for zz in range(-98,-66,7):post(sx,zz,2,14,P);chain(sx+1,zz,10,14)
 # Three stepped blocks. The central cornice reaches approximately 40 m.
 for side in [-1,1]:
    x1,x2=(640,664) if side<0 else (724,749)
    hallblock(x1,-66,x2,-40,[0,5,9,12,16,19,23,26,30,33],4,'white_terracotta',SS)
    sx=x1 if side<0 else x2-17
    hallblock(sx,-77,sx+17,-39,[0,5,9,13,17,21,25,29,33,36],4,'white_terracotta',SS)
    for t in range(sx+1,sx+18,4):post(t,-38,1,35,SS)
    for t in range(5,34,4):flat(sx,-38,sx+17,-38,t,'smooth_sandstone_slab')
    # End entrances.
    xx=sx+8
    fill(xx-2,1,-40,xx+2,4,-38,air)
    flat(xx-4,-40,xx+4,-36,5,Qs)
    for i in [-3,3]:post(xx+i,-36,1,4,P)
 hallblock(664,-66,724,-39,[0,4,9,12,15,18,21,24,27,30,33,39],4,'white_terracotta',SS,Gx)
 # Carefully spaced limestone fins flanking the blue-grey windows.
 for i in range(15):
    x=666+i*4
    for y in [9,12,15,18,21,24,27,30]:
        fill(x,y+1,-39,x+1,y+2,-39,'light_gray_stained_glass')
        flat(x,-39,x+1,-39,y,'light_gray_terracotta')
        post3(x+1,y+1,-37.97,.10,2,.11,'white_concrete')
    fill(x,34,-39,x+1,38,-39,'cyan_stained_glass')
    flat(x,-39,x+1,-39,36,'light_gray_terracotta')
    post(x-1,-38,9,38,SS)
    if i%2==0:post3(x-.5,9,-36.95,.8,24,.17,SS)
 for y in (9,33,39):flat(663,-39,725,-37,y,Q)
 flat(662,-67,726,-37,40,Qs)
 flat(665,-65,723,-40,40,'smooth_stone_slab')
 for i in range(7):put(669+i*8,40,-49,'daylight_detector')
 # Tall glazed entry lobby, side galleries and an upper-level arcade.
 fill(666,4,-64,722,8,-38,air)
 flat(665,-66,723,-32,3,'polished_diorite')
 for x in range(665,725,4):
    post(x,-34,4,8,P)
    if x in (665,721):post(x+1,-34,4,8,P)
    for z in [-43,-59]:post(x,z,4,8,P)
    fill(x,4,-39,min(x+2,723),8,-39,'light_gray_stained_glass')
    post(x,-39,4,8,'polished_andesite')
    flat(x,-43,x,-39,9,'sea_lantern')
 for x in (674,682,690,694,698,706,714):
    fill(x,4,-40,x+1,7,-38,air)
    for n in [0,1]:door(x+n,4,-39,south,'dark_oak','left' if n==0 else 'right',True)
 for z in (-61,-54,-47):
    for x in [674,685,694,703,714]:
        chain(x,z,7,8)
 flat(663,-38,725,-33,9,Q)
 flat(663,-33,725,-33,10,Qs)
 for z in range(-65,-59):fill(691,4,z,697,7,z,air)
 for i in range(7):
    z=-26-i
    hh=i//2+1
    if hh>1:fill(665,1,z,723,hh-1,z,An)
    if i<6:flat(665,z,723,z,hh,'smooth_quartz_slab' if i%2==0 else Q)
    else:flat(665,z,723,z,3,'polished_diorite')
 for side in [-1,1]:
    for i in range(9):
        x=694+side*30
        post(x,-25-i,1,1+i//2,An)
        if i%3==1:put(x,2+i//2,-25-i,'lantern')
    for j in range(5):
        x=694+side*(32+j*6)
        for z in [-26,-22]:urn(x,z,1,'red_tulip')
 tile(660,-25,728,7,0,'smooth_stone',An,8)
 for x in [661,727,640,748]:
    for z in [-19,-4,28]:lanterns(x,z,6,3)
 for x in [647,741]:
    flat(x-1,-22,x+1,1,0,grass)
    for z in range(-21,1,4):put(x,1,z,leaves('azalea'))
 fill(691,1,-15,697,1,-9,An)
 flat(692,-14,696,-10,2,Qs)
 from curves import banner
 banner(cx,-12,2,22)
 for dx in (-6,6):
    for z in range(-9,8):put(cx+dx,0,z,'polished_granite')
 # Road-facing park, axial lawn and circular plaza.
 flat(674,93,710,391,0,grass)
 for p in [(677,93,678,391),(706,93,707,391),(688,95,688,386),(696,95,696,386)]:
    flat(*p,0,grass)
 for z in [146,147,148,149,245,246,247,248,383,384,385]:
    flat(667,z,717,z,0,'light_gray_concrete')
 for z in [99,126,165,200,230,259,296,331,365]:
    for x in [673,711]:lanterns(x,z,5,3)
 for x in (670,713):
    for z in range(97,386,15):
        if not (139<=z<=152 or 239<=z<=253):hedge(x,z,x,z+6)
 for r in (4,5,8,12,16):
    circle(693,31,r,0,An if r in (5,12) else 'smooth_stone',1)
 mark('中央主楼','主楼台阶与后厅',10,40,694,-26)
 tables['主楼过街楼']=4

def hip(x1,z1,x2,z2,y,base='deepslate_tiles',rise=2.35,lip=True):
 x1,x2=sorted([x1,x2]);z1,z2=sorted([z1,z2])
 sl={'bricks':'brick','deepslate_tiles':'deepslate_tile','stone_bricks':'stone_brick','polished_blackstone_bricks':'polished_blackstone_brick','waxed_oxidized_cut_copper':'waxed_oxidized_cut_copper','polished_deepslate':'polished_deepslate','polished_granite':'polished_granite','mud_bricks':'mud_brick','dark_prismarine':'dark_prismarine'}.get(base,base)
 stop=(min(x2-x1,z2-z1))//2
 for i in range(stop+1):
    h=y+(i//rise);h=int(h)
    a=base if int(i*2/rise)%2 else slab(sl)
    walls(x1+i,z1+i,x2-i,z2-i,h-1,h-1,base)
    walls(x1+i,z1+i,x2-i,z2-i,h,h,a)
    if base in [DG,Br,'stone_bricks','waxed_oxidized_cut_copper']:
        shade={DG:'polished_blackstone_brick',Br:'red_nether_brick','stone_bricks':'mud_brick','waxed_oxidized_cut_copper':'polished_deepslate'}[base]
        upper=bool(int(i*2/rise)%2)
        for z,side in ((z1+i,south),(z2-i,north)):
            flat(x1+i,z,x2-i,z,h,stair(shade,side,upper))
        for x,side in ((x1+i,east),(x2-i,west)):
            flat(x,z1+i,x,z2-i,h,stair(shade,side,upper))
 if lip:
    for x in (x1,x2):
        for z in (z1,z2):
            xs=1 if x==x1 else -1;zs=1 if z==z1 else -1
            put(x,y,z,base);put(x,y+1,z,slab(sl))
            put(x+xs,y,z,base);put(x,y,z+zs,base)
    if x2-x1>=z2-z1:
        flat(x1+stop-1,z1+stop,x2-stop+1,z2-stop,h,base)
        flat(x1+stop-1,z1+stop,x2-stop+1,z2-stop,h+1,slab(sl))
        for x in (x1+stop-1,x2-stop+1):put(x,h+1,z1+stop,base)
    else:
        flat(x1+stop,z1+stop-1,x2-stop,z2-stop+1,h,base)
        flat(x1+stop,z1+stop-1,x2-stop,z2-stop+1,h+1,slab(sl))
 return h
def academy():
 f=next(f for f in L.geo.buildings if f.name=='清华学堂')
 m,x0,z0=localpoly(f,4);d=cv2.distanceTransform(m,cv2.DIST_C,3)
 piece=V[:,z0+Z0:z0+Z0+m.shape[0],x0+X0:x0+X0+m.shape[1]]
 # Gray brick, white pilasters, red tile roof with dormers and diagonal corner porticoes.
 e=d==1;ext=outer(m)-m
 piece[Y0:Y0+12,e]=b('stone_bricks')
 for y in [1,6,11]:piece[Y0+y,e]=b(An if y!=11 else Q)
 for y in [0,6,11]:piece[Y0+y,d>1]=b('spruce_planks')
 for y in [1,6,11]:piece[Y0+y,ext>0]=b('smooth_quartz_slab[type=top]' if y!=6 else 'polished_andesite_slab[type=top]')
 zz,xx=np.nonzero(e)
 gradient=cv2.GaussianBlur(m.astype('f'),(5,5),1.25)
 dx=cv2.Sobel(gradient,cv2.CV_32F,1,0)[zz,xx];dz=cv2.Sobel(gradient,cv2.CV_32F,0,1)[zz,xx]
 face=np.where(abs(dx)>abs(dz),zz,xx)
 ux=np.where(abs(dx)>abs(dz),-np.sign(dx),0).astype('i')
 uz=np.where(abs(dx)>abs(dz),0,-np.sign(dz)).astype('i')
 for y in [2,7]:
    win=np.isin(face%4,[1,2])
    piece[Y0+y:Y0+y+4,zz[win],xx[win]]=b('gray_stained_glass')
    piece[Y0+y+2,zz[win],xx[win]]=b('dark_oak_wood')
    trim=win&(m[zz+uz,xx+ux]==0)
    piece[Y0+y-1,zz[trim]+uz[trim],xx[trim]+ux[trim]]=b('smooth_quartz_slab[type=top]')
    arch=face%4==0
    piece[Y0+y+3,zz[arch]+uz[arch],xx[arch]+ux[arch]]=b('quartz_slab[type=top]')
 A.interiors(piece,m,d,[0,6,11],'老红砖',f,x0,z0)
 A.roof(m,x0,z0,11,'红瓦','brick',f)
 for k in range(8):
    x=75+10*k;z=-134-round((x-70)/21)
    fill(x-1,12,z-3,x+1,13,z-2,Br);put(x,13,z-2,Gx)
    put(x,14,z-2,'brick_slab')
    for j in [-1,1]:put(x+j,13,z-2,stair('brick',west if j==1 else east))
 for x,z,s in [(60,-138,-1),(158,-143,1)]:
    # Oblique facades face the lawns and the south bend.
    def P0(i,j):return x+i+s*j,z-s*i+j
    for i in range(-5,6):
        for j in [0,1]:
            u,v=P0(i,j);post(u,v,1,11,Sb)
            post(u+s,v,1,11,Sb)
            if abs(i)<3:
                post(u,v,1,10,Q)
                post(u+s,v,1,10,Q)
                if abs(i)<2:
                    post(u,v,6,9,Gx);post(u+s,v,6,9,Gx)
        for j in [1,2]:
            u,v=P0(i,j)
            flat(u,v,u+s,v,11,Q)
            flat(u,v,u+s,v,12,Qs)
    for i in [-3,3]:
        u,v=P0(i,2);post(u,v,1,10,Q);post(u, v,6,9,P)
        put(u,10,v,Cb)
    for i in [-2,2]:
        u,v=P0(i,2)
        column(u,v,6,10,False)
    for i in range(-1,2):
        for j in range(-3,4):
            u,v=P0(i,j);post(u,v,1,4,air);post(u+s,v,1,4,air)
            flat(u,v,u+s,v,0,An)
    for i in range(-2,3):
        u,v=P0(i,2)
        flat(u,v,u+s,v,5,Q)
        flat(u,v,u+s,v,6,'quartz_slab')
        flat(u,v,u+s,v,10,Q)
    u,v=P0(0,3)
    label(u+.5+s*.68,10.04,v+.98,'堂 學 華 清',3.75,45 if s==-1 else -45,'#31231f',0,'seal')
    hip(x-6,z-8,x+5,z+3,13,Br,1.3,False)
    for k in range(-3,4):
        u,v=P0(k,2)
        put(u,12,v,Br)
        roof_y=13+round((3-abs(k))*.6)
        post(u,v,12,roof_y,Br)
        post(u+s,v,12,roof_y,Br)
        put(u,roof_y+1,v,'brick_slab')
    for i in (-4,4):
        u,v=P0(i,3)
        put(u,4,v,'lantern[hanging=true]')
    keep(x-7,z-5,x+7,z+8)
 keep(34,-141,65,-108)
 for xx in [69,105,143]:
    for zz in range(-152,-130):
        if get(xx,1,zz)==b(Sb):
            continue
    for gy in [6,11]:put(xx,gy,-141,'sea_lantern')
 mark('清华学堂','青砖红瓦转角门楼',2,17,59,-136)
def westgym():
 keep(-299,-495,-211,-421)
 clearspace(-213,-475,-206,-444,8)
 tile(-213,-475,-206,-444,0,'smooth_stone',An,4)
 for z in (-473,-446):lanterns(-210,z,5)
 hallblock(-289,-481,-221,-437,[0,6,11],4,Br,SS)
 clearspace(-287,-479,-224,-439,10)
 for z in (-488,-429):
    hallblock(-236,z-7,-219,z+7,[0,5,10],4,Br,SS)
    hip(-237,z-8,-218,z+8,11,'stone_bricks',2.5,False)
 hallblock(-296,-476,-287,-442,[0,5,10],4,Br,SS)
 hip(-297,-477,-286,-441,11,'stone_bricks',2,False)
 # Hardwood indoor court, wooden trusses, staggered benches.
 tile(-286,-479,-221,-439,0,'birch_planks','oak_planks',5)
 for xx in [-269,-237]:S.match(xx,-458,8,13,'basketball')
 for x in range(-287,-223,6):
    post(x,-480,1,12,'stripped_spruce_log')
    post(x,-438,1,12,'stripped_spruce_log')
    flat(x,-479,x,-439,10,'spruce_log[axis=z]')
    diag(x,10,-479,x,15,-459,'dark_oak_planks');diag(x,10,-439,x,15,-459,'dark_oak_planks')
    for zz in [-471,-459,-447]:chain(x,zz,8,10)
 for z in (-477,-441):bench(-254,z,north if z>-459 else south,57,'dark_oak')
 hip(-290,-482,-220,-436,12,'stone_bricks',4,False)
 flat(-274,-462,-231,-455,16,'light_blue_stained_glass')
 flat(-271,-461,-234,-456,17,'glass')
 for x in range(-273,-230,4):flat(x,-461,x,-456,17,An)
 # Three high arches towards the track.
 fill(-221,0,-475,-216,11,-444,Br)
 fill(-219,1,-474,-215,5,-445,air)
 for zz in [-470,-460,-450]:
    portal(-216,8,zz,3,1,east,Br,Gx)
    fill(-223,1,zz-1,-214,4,zz+1,air)
    for i in range(6):
        post(-216,zz+i,11,14-i//2,Br)
        post(-216,zz-i,11,14-i//2,Br)
        put(-216,15-i//2,zz+i,'brick_slab');put(-216,15-i//2,zz-i,'brick_slab')
    fill(-219,7,zz-3,-217,11,zz+3,Gx)
 for z in range(-475,-443,3):
    column(-214,z,1,5,False)
 flat(-220,-476,-213,-443,6,SS)
 flat(-213,-476,-213,-443,7,rail('z'))
 plaque(-213,6,-459,east,'西 體 育 館',2.6,'#393426')
 post(-215,-459,14,20,'iron_bars')
 mark('西体育馆','三拱红砖体育馆',2,20,-213,-459,east)
def science():
 # Pediment of the Science Building and high north windows.
 labels[:]=[r for r in labels if r[3]!='科学馆']
 x,z=-23,-207
 fill(x-3,1,z-5,x,13,z+5,Br)
 portal(x,1,z,2,4,east,Br,Gx)
 fill(x-6,1,z-1,x+1,4,z+1,air)
 for a in [-3,3]:
    post(x,z+a,2,11,Br)
    post(x,z+a,1,1,An)
    put(x+1,5,z+a,'lantern[hanging=true]')
 for i in range(-5,6):
    flat(x-4,z+i,x+1,z+i,13+(5-abs(i))//2,Br)
    put(x,14+(5-abs(i))//2,z+i,slab('brick'))
 for i in [-1,1]:
    fill(x,8,z+i*2,x,11,z+i,Gx)
    z1=z+14*i
    flat(-33,z1-4,-32,z1+4,15,An)
    flat(-32,z1-4,-32,z1+4,16,'light_gray_stained_glass')
    flat(-35,z1-5,-32,z1+5,17,'stone_brick_slab')
 plaque(-22,7,z,east,'科 學 館',2.1,'#fff4cf')
 keep(-26,-213,-17,-202)
 for f in info:
    if f['name']=='科学馆':f.update(method='专门建模',entry=(-22,-207,east))
def observatory():
 x,z=-439,-400
 keep(x-8,z-8,x+8,z+8)
 for y in range(28):
    r=5 if y<4 else 4
    circle(x,z,r,y,'white_terracotta' if y%5!=0 else SS)
    if y%5!=0:circle(x,z,r-1,y,air)
    if y%5 in (2,3,4):
        for u,v in dirs.values():
            put(x+u*r,y,z+v*r,'light_blue_stained_glass')
    if y%5==0:
        put(x,y,z,'sea_lantern');put(x+1,y,z,air)
    for i in [-3,3]:
        for j in [-3,3]:
            put(x+i,y,z+j,SS)
    put(x+2,y,z,Q)
    put(x+1,y,z,'ladder[facing=west]')
 for a in [5,23,27]:
    circle(x,z,5,a,SS,2)
 for s in [-1,1]:
    for j in (-2,2):
        post3(x+j+.5,6,z+.5+s*3.95,.65,18,.55,SS)
 # Spiral stair on a small steel spindle.
 for i in range(1,27):
    circle(x,z,3,i,air)
    put(x,i,z,'iron_bars')
    if i%4==0:
        for ss in [-3,3]:put(x+ss,i,z,'sea_lantern')
 ring=[(u,2) for u in range(2,-2,-1)]+[(-2,v) for v in range(2,-2,-1)]+[(u,-2) for u in range(-2,2)]+[(2,v) for v in range(-2,2)]
 for j in range(104):
    u,v=ring[(j+2)%16]
    put(x+u,1+j//4,z+v,'smooth_stone_slab' if j%4<2 else 'smooth_stone')
 for h in [23,26]:circle(x,z,4,h,'smooth_stone',1)
 circle(x,z,4,27,'smooth_stone')
 post(x,z,27,29,'polished_andesite')
 diag(x-2,28,z,x+2,30,z,'gray_concrete')
 for a in range(-4,5):
    y=28+round(sqrt(16-a*a))
    flat(x,a+z,x+1,a+z,y+1,'polished_andesite_slab')
 fill(x-1,1,z+1,x+1,3,z+5,air)
 door(x,1,z+5,south,'spruce')
 plaque(x,4,z+5,south,'天文台',1.7,'#313747')
 mark('清华天文台','观象台',6,32,x,z+5)

def chinese(x1,z1,x2,z2,openhall=False,y=0,side=south,height=5,wall='gray_terracotta',color='red_terracotta'):
 tile(x1-1,z1-1,x2+1,z2+1,y,'smooth_stone',An,6)
 top=height+y
 walls(x1,z1,x2,z2,y+1,top-1,air if openhall else wall)
 for z in [z1,z2]:
    for x in range(x1,x2+1):
        if (x-x1)%4==0 or x==x2:
            post(x,z,y+1,top-1,color)
            put(x,top-1,z,'warped_planks')
        elif not openhall:
            post(x,z,y+2,top-2,'cyan_stained_glass')
            put(x,y+1,z,'dark_oak_planks')
            if x%2==0:post3(x+.5,y+2,z+.5,.12,max(1,height-3),1.15,'dark_oak_planks')
    flat(x1,z,x2,z,top-1,'stripped_mangrove_log[axis=x]')
 for x in [x1,x2]:
    for z in range(z1,z2+1,4):
        post(x,z,y+1,top-1,color)
        put(x,top-1,z,'warped_planks')
 if not openhall:
    cx=(x1+x2)//2;cz=(z1+z2)//2
    for z in [z1,z2]:
        fill(cx-1,y+1,z,cx+1,top-2,z,air)
        for i in [-2,2]:post(cx+i,z,y+1,top-1,'stripped_mangrove_log')
    for x in [x1,x2]:
        post(x,cz,y+1,y+3,air)
        for z in [z1+1,z2-1]:
            for k in range(x1+2,x2-2,5):put(k,y+1,z,stair('dark_oak',north if z==z1+1 else south))
    if z2-z1>5:
        for x in range(x1+2,x2-1,6):
            put(x,y+1,cz,'spruce_planks');put(x,y+2,cz,'potted_bamboo')
 for x in [x1+1,x2-1]:
    for z in [z1+1,z2-1]:chain(x,z,top-2,top-1)
 flat(x1-1,z1-1,x2+1,z2+1,top,'dark_oak_planks')
 for z in [z1-1,z2+1]:
    for x in range(x1-1,x2+2,2):
        put(x,top-1,z,'warped_slab[type=top]')
        if (x-x1)%4==1:put(x,top,z,'waxed_oxidized_copper')
 hip(x1-2,z1-2,x2+2,z2+2,top+1,DG,2.4)
 for x in (x1-2,x2+2):
    for z in (z1-2,z2+2):
        u=1 if x==x1-2 else -1;v=1 if z==z1-2 else -1
        put(x+u,top+1,z+v,DP)
        put(x,top+2,z,'polished_deepslate_slab')
def pavilion(x,z,y=0,r=3,kind='hex',title='',bell=False):
 # Stone dais, painted posts, brackets and lifted corner rafters.
 circle(x,z,r+1,y,'stone_bricks')
 circle(x,z,r,y,'smooth_stone')
 n=6 if kind=='hex' else (8 if kind=='oct' else 4)
 def ring(radius):
    return [(x+round(radius*cos(2*pi*i/n+pi/n*(n==4))),z+round(radius*sin(2*pi*i/n+pi/n*(n==4)))) for i in range(n)]
 p=ring(r)
 for (u,v),(s,t) in zip(p,p[1:]+p[:1]):
    line(u,v,s,t,y+5,'dark_oak_planks');line(u,v,s,t,y+4,'warped_planks')
    if v!=t:line(u,v,s,t,y+1,'mangrove_slab')
 for u,v in p:
    post(u,v,y+1,y+5,'stripped_mangrove_log');put(u,y+1,v,'polished_andesite');put(u,y+5,v,'warped_planks')
    post3(u+.5,y+4.25,v+.5,1.39,.36,1.39,'warped_planks')
    post3(u+.5,y+4.69,v+.5,1.77,.22,1.77,'red_terracotta')
 for j in range(r+3):
    radius=r+2-j
    yy=y+5+round((j/(r+2))**1.6*(r+2))
    pts=np.int32(ring(radius))+OFF
    if radius:cv2.fillPoly(V[Y0+yy],[pts],b('deepslate_tiles'))
    if radius>1:
        cv2.polylines(V[Y0+yy+1],[pts],True,b('deepslate_tile_slab'),1)
    if j<=2:
        for u,v in ring(radius):
            put(u,yy+1,v,DP)
            if not j:put(u,yy+2,v,'polished_blackstone_wall')
 post(x,z,y+6+r,y+8+r,DP)
 put(x,y+9+r,z,'gold_block')
 if bell:
    post(x,z,y+3,y+5,'chain')
    post3(x+.5,y+2,z+.5,1.3,1.48,1.3,'weathered_copper')
    post3(x+.5,y+1.75,z+.5,1.67,.28,1.67,'weathered_copper')
    post3(x+.5,y+1.55,z+.5,.35,.45,.35,'exposed_copper')
 else:chain(x,z,y+4,y+5)
 if title:
    fz=max(v for u,v in p)
    flat(x-1,fz,x+1,fz,y+4,'dark_oak_planks')
    plaque(x,y+4,fz,south,title,min(2.4,11/len(title)),'#ffd879')
 keep(x-r-1,z-r-1,x+r+1,z+r+1)
def lion(x,z):
 flat(x-1,z,x+1,z,1,'smooth_stone_slab')
 put(x,1,z,Cb)
 put(x,2,z,'andesite')
 post3(x+.5,2.8,z+.6,1.13,.84,1.04,'polished_andesite')
 post3(x+.5,2.82,z+1.07,.70,.47,.41,'stone')
 for dx in [-.3,.3]:
    post3(x+.5+dx,2.13,z+.93,.28,.71,.28,'polished_andesite')
    post3(x+.5+dx,3.43,z+.5,.36,.32,.44,'stone')
    post3(x+.5+dx,3.25,z+1.14,.11,.13,.11,'polished_deepslate')
def courtyard():
 # Gongzi Ting. Hall, axial passage and rear pavilion create a literal 工 plan.
 keep(-126,-263,-94,-148)
 for x in [-125,-97]:
    fill(x,1,-244,x,3,-202,Sb)
    flat(x,-244,x,-202,4,'deepslate_tile_slab')
 tile(-124,-232,-98,-225,0,'stone_bricks','andesite',7)
 tile(-125,-213,-97,-196,0,'smooth_stone','polished_andesite',6)
 chinese(-125,-244,-97,-234,False,wall='light_gray_terracotta')
 chinese(-123,-224,-98,-215,False,wall='light_gray_terracotta')
 chinese(-114,-234,-108,-224,True,height=4)
 for x in [-120,-102]:
    for z in [-228,-206]:urn(x,z,1,'azalea_bush')
 for z in (-234,-224):
    fill(-113,1,z,-109,3,z,air)
 flat(-114,-215,-108,-215,4,'dark_oak_planks');plaque(-111,4,-215,south,'工 字 廳',2.95)
 # North-facing waterside terrace and carved white handrails.
 fill(-126,-2,-253,-94,0,-245,An)
 flat(-126,-253,-94,-245,0,'smooth_stone')
 for x in span(-126,-94):
    if abs(x+110)>3:
        put(x,1,-253,'diorite_wall[east=low,west=low,up=false]')
        if x%4==0:post(x,-253,1,2,'polished_diorite');put(x,3,-253,'diorite_slab')
 for i in range(5):
    flat(-113,-253-i,-107,-253-i,0 if i<3 else -1,'smooth_quartz_slab' if i%2==0 else Q)
 for z in [-249,-245]:
    for x in [-123,-97]:lanterns(x,z,3)
 flat(-115,-245,-107,-245,4,'dark_oak_planks');plaque(-111,4,-245,north,'水 木 清 華',3.25,'#ffdda3',0,'seal')
 # Garden entrance facing the main thoroughfare, guardian lions and flanking walls.
 clearspace(-124,-161,-97,-146,11)
 flat(-126,-166,-95,-143,0,'stone_bricks')
 for x1,x2 in [(-145,-119),(-101,-66)]:
    fill(x1,1,-154,x2,3,-154,'andesite')
    flat(x1,-154,x2,-154,4,'deepslate_tile_slab')
    flat(x1,-155,x2,-155,4,'deepslate_tile_slab')
 for z in range(-192,-153):
    if not L.building[z+Z0,-125+X0]:
        post(-125,z,1,3,Sb);put(-125,4,z,'deepslate_tile_slab')
 chinese(-118,-162,-102,-155,True,height=5)
 fill(-111,1,-163,-109,3,-154,air)
 flat(-113,-154,-107,-154,4,'dark_oak_planks')
 plaque(-110,4,-154,south,'園 華 清',3.1,'#ffe69b',0,'seal')
 for x in [-118,-102]:
    lion(x,-150);urn(x+(-3 if x==-102 else 3),-153,1,'azalea_bush')
 for x in (-124,-96):
    for z in range(-212,-195,5):put(x,1,z,leaves('flowering_azalea'))
 mark('工字厅','工字殿与水木清华',1,10,-110,-154)
 # Guyue Tang.
 keep(-230,-194,-171,-156)
 tile(-227,-190,-174,-160,0,Sb,An,6)
 chinese(-225,-189,-177,-183,False,height=4)
 chinese(-226,-181,-219,-163,False,height=4)
 chinese(-183,-181,-175,-163,False,height=4)
 chinese(-216,-168,-187,-162,True,height=4)
 chinese(-211,-179,-191,-174,False,height=4)
 for x1,x2 in [(-226,-205),(-198,-174)]:
    fill(x1,1,-161,x2,3,-161,An)
    flat(x1,-161,x2,-161,4,'deepslate_tile_slab')
 for x in [-204,-199]:
    post(x,-161,1,4,'stripped_mangrove_log')
    put(x,3,-160,'lantern[hanging=true]');put(x,4,-160,'dark_oak_slab[type=top]')
 for x in [-203,-202,-201,-200]:
    post(x,-161,1,3,'cyan_stained_glass')
    put(x,1,-161,'red_terracotta')
    put(x,4,-161,'dark_oak_planks')
 for x in (-202,-201):door(x,1,-161,south,'mangrove','left' if x==-202 else 'right')
 label(-201,4.12,-159.93,'堂 月 古',2.85,south,'#ffc366',0,'seal')
 hip(-207,-163,-196,-159,5)
 for x in (-215,-188):
    for z in (-175,-171):urn(x,z,1,'bamboo')
 mark('古月堂','古月堂院落',1,8,-201,-161)
 # Bell tower on the hill and pavilion across the water.
 for x,z,r,t,kind,bell in [(-37,-312,4,'聞 亭','hex',True),(-70,-272,3,'自 清 亭','hex',False),(-418,-21,4,'零 零 閣','oct',False),(-220,620,2,'鳴 鼓 亭','hex',False),(-350,-152,3,'','hex',False)]:
    y=int(max(0,L.ht[z+Z0,x+X0]))
    if y>0:
        for i in range(y+1):circle(x,z,r+1,i,An)
    clearspace(x-r-1,z-r-1,x+r+1,z+r+1,16) if y==0 else None
    pavilion(x,z,y,r,kind,t,bell)
 mark('零零阁','八角亭',1,12,-418,-17)
 mark('鸣鼓亭','六角亭',1,10,-220,621)
 # Linyi Pavilion with its waterside galleries.
 keep(-441,-98,-409,-69)
 flat(-437,-98,-414,-73,0,'smooth_stone')
 flat(-431,-94,-418,-84,0,grass)
 chinese(-437,-95,-433,-76,True,height=4)
 chinese(-431,-81,-417,-76,True,height=4)
 pavilion(-434,-78,0,4,'square','臨 漪 榭')
 pavilion(-416,-78,0,4,'square','')
 for x in span(-438,-412):
    put(x,1,-73,'diorite_wall[east=low,west=low,up=false]')
    if x%4==0:put(x,2,-73,'diorite_slab')
 mark('临漪榭','湖畔连廊',1,13,-425,-75)
def marblebridge(cx,z1,z2,drift=0):
 length=z2-z1
 for j in range(length+1):
    frac=j/length;v=sin(frac*pi)
    x=cx+round(drift*frac);z=z1+j
    h=round(5*v);yy=h//2
    for dx in range(-3,4):
        u=x+dx
        post(u,z,0,4,air)
        if 1<j<length-1:put(u,-1,z,water)
        post(u,z,yy-1,yy-1,'polished_diorite')
        put(u,yy,z,'smooth_quartz' if h%2==0 else 'smooth_quartz_slab[type=top]')
        if h%2:put(u,yy+1,z,'smooth_quartz_slab')
        if abs(dx)==3:
            if h%2:put(u,yy,z,'smooth_quartz')
            put(u,yy+1,z,'diorite_wall[north=low,south=low,up=false]')
            post3(u+.5,yy+1.13,z+.5,.56,.63,1.03,'polished_diorite')
            if j%3==0:post(u,z,yy+1,yy+2,'polished_diorite');put(u,yy+3,z,'diorite_slab')
            if j in (0,length):put(u,yy+3,z,'lantern')
        if j<3 or j>length-3:post(u,z,-4,yy-1,An)
 keep(cx-8,z1-1,cx+8+drift,z2+1)
def gardens():
 marblebridge(-425,-198,-175,5)
 # Lotus patches follow pond shorelines and avoid the walkways.
 for x,z,rx,rz in [(-410,-190,13,4),(-370,-193,18,5),(-449,-150,9,24),(-476,-96,10,23),(-309,-137,16,27),(-405,-64,38,5),(-334,-59,14,5),(-129,-268,16,6),(-180,-266,13,6),(-92,-271,6,8),(-157,-276,11,4)]:
    for _ in range(rx*rz):
        xx=x+rng.randint(-rx,rx);zz=z+rng.randint(-rz,rz)
        if get(xx,-1,zz)!=water or get(xx,0,zz)!=air:continue
        if ((xx-x)/rx)**2+((zz-z)/rz)**2>1:continue
        put(xx,0,zz,'lily_pad')
        if rng.random()<.088:
            post3(xx+.5,.04,zz+.5,.12,.30,.12,'moss_block')
            post3(xx+.5,.29,zz+.5,.46,.13,.46,'pink_concrete')
            post3(xx+.5,.41,zz+.5,.19,.07,.19,'yellow_wool')
    tables['荷叶水域组']+=1
 for x,z in [(-462,-130),(-318,-137),(-383,-195),(-403,-56),(-135,-259),(-95,-257),(-153,-283),(-200,-261),(-324,-77)]:
    for i in range(9):
        xx=x+rng.randint(-3,3);zz=z+rng.randint(-2,2)
        if get(xx,-1,zz)==water:
            post(xx,zz,-4,rng.randrange(-1,2),rng.choice(['andesite','tuff','stone']))

def build_landmarks():
 gate();sundial();auditorium();academy();science();westgym();observatory();courtyard();gardens();main()
 from modern import modern
 modern()
 tables['单独细化的楼馆及亭阁']=sum(f['method']=='专门建模' for f in info)
 status(f'Landmarks: {len(details)} trim parts, {len(labels)} signs')
