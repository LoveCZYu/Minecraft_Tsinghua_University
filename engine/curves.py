"""Fine-scale curved elements using the vanilla display transform. No extra mod is required."""
from blocks import *
from scipy.spatial.transform import Rotation
def panel(center,size,axes,t):
 basis=np.asarray(axes,dtype='f8').T
 origin=np.array(center,dtype='f8')-basis@(np.array(size,dtype='f8')*.5)
 q=Rotation.from_matrix(basis).as_quat()
 oriented.append(([round(float(x),5) for x in origin],[round(float(x),5) for x in size],[round(float(x),7) for x in q],b(t)))
def xbar(cx,cy,cz,length,depth,width,angle,t):
 panel([cx,cy,cz],[length,depth,width],[(cos(angle),sin(angle),0),(-sin(angle),cos(angle),0),(0,0,1)],t)
def shell(x,z,r,cy,rise,segments,rows,t,trim):
 # Ellipsoidal copper panels. A stepped core remains visible at long game distances.
 for i in range(rows):
    lo=i*pi/(2*rows);hi=(i+1)*pi/(2*rows)
    r0,r1=r*cos(lo),r*cos(hi); y0=cy+rise*sin(lo);y1=cy+rise*sin(hi)
    span=math.hypot(y1-y0,r0-r1)
    ry=(r0-r1)/span;nr=(y1-y0)/span
    half=(r0+r1)/2;yy=(y0+y1)/2;seg=segments if i<rows-2 else segments//2
    w=2*r0*math.tan(pi/seg)*1.014
    for j in range(seg):
        a=2*pi*j/seg
        rotation=[(-sin(a),0,cos(a)),(cos(a)*nr,ry,sin(a)*nr),(-cos(a)*ry,nr,-sin(a)*ry)]
        v=(.016 if j%2 else 0)
        panel([x+.5+(half+v)*cos(a),yy+v,z+.5+(half+v)*sin(a)],[w,.35,span+.18],rotation,t)
    for j in range(segments//2):
        a=2*pi*j/(segments//2)
        rotation=[(-sin(a),0,cos(a)),(cos(a)*nr,ry,sin(a)*nr),(-cos(a)*ry,nr,-sin(a)*ry)]
        pos=half+.255*nr
        panel([x+.5+pos*cos(a),yy+.255*ry,z+.5+pos*sin(a)],[.11,.15,span+.16],rotation,trim)
def refine_dome():
 x,z=13,-303
 clearspace_y=(x-13,z-13,x+13,z+13)
 fill(x-13,22,z-13,x+13,32,z+13,air)
 for y in range(22,29):
    r=int(8.9*sqrt(max(0,1-((y-21)/7.6)**2)))
    if y==28:r=2
    circle(x,z,max(1,r),y,'waxed_weathered_copper')
    if y<28:circle(x,z,max(0,r-3),y,air)
 post(x,z,22,28,'chain')
 for y in [20,21]:
    for dz in range(-14,15):
        for dx in range(-14,15):
            dist=math.hypot(dx,dz)
            if dist>=10.68:put(x+dx,y,z+dz,air)
            elif dist>8.21:put(x+dx,y,z+dz,'bricks' if y==20 else 'polished_andesite')
 circle(x,z,10,19,'bricks',3)
 circle(x,z,9,21,'tuff_bricks',1)
 shell(x,z,9.15,22.0,7.5,36,7,'waxed_weathered_copper','waxed_oxidized_cut_copper')
 post3(x+.5,29.51,z+.5,1.35,.29,1.35,'oxidized_copper')
 for j in range(36):
    a=j*pi/18
    center=(x+.5+10.25*cos(a),21.92,z+.5+10.25*sin(a))
    panel(center,(1.89,.52,.56),[(-sin(a),0,cos(a)),(0,1,0),(-cos(a),0,-sin(a))],'polished_andesite')
 # A deep colonnade entablature and interior screen.
 for sx in [6,10,16,20]:
    for d in [-1,1]:
        post3(sx+.5+d*.46,4.05,-281.5,.26,6.85,.8,'quartz_pillar')
 label(13.5,7.69,-320.92,'清 华 园',5,south,'#5f2a61',0,'seal')
 label(13.5,6.86,-320.92,'1 9 1 1',1.85,south,'#785779')
 # Lower level of the backstage loft.
 for xx in (-1,27):
    for zz in range(-312,-294,6):
        put(xx,8,zz,'polished_granite')
def observatory_cap():
 x,z=-439,-400
 fill(x-5,27,z-5,x+5,39,z+5,air)
 circle(x,z,5,27,'polished_andesite',2)
 circle(x,z,5,28,'iron_bars',1)
 for y in range(28,32):circle(x,z,[4,3,2,1][y-28],y,'polished_andesite',1)
 shell(x,z,4.36,27.6,4.65,20,5,'iron_block','polished_andesite')
 for i in range(12):
    a0=pi*i/12;a1=pi*(i+1)/12
    y0=27.6+4.89*sin(a0);y1=27.6+4.89*sin(a1)
    z0=4.71*cos(a0);z1=4.71*cos(a1)
    l=math.hypot(y1-y0,z1-z0)
    axes=[(1,0,0),(0,(z0-z1)/l,(y1-y0)/l),(0,(y0-y1)/l,(z0-z1)/l)]
    panel((x+.5,(y0+y1)*.5,z+.5+(z0+z1)*.5),(1.18,.25,l+.11),axes,'polished_deepslate')
def gatearch():
 # Three archivolts with chamfered keystones.
 for s in (-1,1):
    for cx,r,y,k,depth in [(0.5,2.69,4.25,16,.37),(-6,1.1,3.18,10,.22),(7,1.1,3.18,10,.22)]:
        a0=pi/k
        for i in range(k):
            angle=(i+.5)*a0
            xbar(cx+cos(angle)*r,y+sin(angle)*r,.5+s*.737,2*r*math.tan(a0*.5)+.08,depth,.24,angle+pi*.5,'smooth_quartz')
    for c in [-6,7]:
        for a in [-1,1]:post3(c+a*1.105,1,.5+s*.736,.224,2.25,.24,'smooth_quartz')
    for a in (-1,1):
        post3(.5+2.67*a,1,.5+s*.736,.32,3.35,.21,'smooth_quartz')
        post3(.5+2.67*a,4,.5+s*.75,.56,.3,.35,'smooth_quartz')
    post3(.5,6.74,.5+s*.765,.48,.60,.27,'chiseled_quartz_block')
def gymtruss():
 # Steel-bow apex and slender cross-braces above the sports centre.
 for z in (-366,-328):
    for j in range(-50,50,2):
        a=j;b=j+2
        h=7+28*(1-(a/50)**2);hh=7+28*(1-(b/50)**2)
        ang=math.atan2(hh-h,b-a)
        bar=math.hypot(hh-h,b-a)+.21
        xbar(699.5+j+1,(hh+h)/2+1.5,z+.5,bar,1.58,3.25,ang,'white_concrete')
        xbar(699.5+j+1,(hh+h)/2-.9,z+.5,bar,.38,3.41,ang,'iron_block')
        if j%4==0 and abs(j)<44:
            xbar(699.5+j+1,(hh+h)/2+.08,z+2.1,3.2,.21,.28,ang+.59,'light_gray_concrete')
def walkbridge():
 # Deck rails on the stone arch leading to Jinchun Island.
 for j in range(23):
    f=lambda i: (round(5*sin(pi*i/23))*.5+1.91,-424.5+5*i/23,-197.5+i)
    h,x,z=f(j);h2,x2,z2=f(j+1)
    d=np.array([x2-x,h2-h,z2-z])
    u=d/np.linalg.norm(d); right=np.cross([0,1,0],u);right=right/np.linalg.norm(right)
    up=np.cross(u,right)
    for s in [-1,1]:
        panel([(x+x2)/2+3*s,(h+h2)/2,(z+z2)/2],[.29,.22,np.linalg.norm(d)+.15],[right,up,u],'smooth_quartz')
 # White rhythmic balusters with low stone post caps.
def banner(x,z,y,h):
 post(x,z,y,y+1,'polished_andesite')
 post(x,z,y+2,y+h,'iron_bars')
 post3(x+.5,y+2,z+.5,.175,h-1,.175,'iron_block')
 post3(x+.5,y+h+.98,z+.5,.31,.35,.31,'gold_block')
 top=y+h+.66
 def wave(a):return .37*sin(a*1.77)+.16*sin(a*2.84)
 # Thin adjoining panels preserve the 3:2 proportions without gaps between blocks.
 for j in range(30):
    u=.2*j;w0=wave(u);w1=wave(u+.2)
    a=math.atan2(w1-w0,.2)
    panel((x+.59+u+.10,top-2.-.062*u,z+.5+(w0+w1)*.5),[math.hypot(.2,w1-w0)+.018,4,.09],[(cos(a),0,sin(a)),(0,1,0),(-sin(a),0,cos(a))],'red_concrete')
 for u,v,r in [(1,1,.6),(2,.4,.2),(2.4,.8,.2),(2.4,1.4,.2),(2,1.8,.2)]:
    for side in (-1,1):
        for j in range(5):
            theta=(pi/2 if u==1 else math.atan2(v-1,1-u))+2*pi*j/5
            a=u+.46*r*cos(theta); yy=top-v+.46*r*sin(theta)-.062*a
            xbar(x+.59+a,yy,z+.5+wave(a)+side*.097,r*.93,r*.304,.064,theta,'yellow_concrete')
def add():
 refine_dome();observatory_cap();gatearch();gymtruss();walkbridge()
 tables['弧面装饰构件']=len(oriented)
