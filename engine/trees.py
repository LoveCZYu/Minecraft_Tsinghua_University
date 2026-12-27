"""Scatter planted rows and individual trees within the aligned observed canopy field."""
from blocks import *
import land as L
from scipy.ndimage import maximum_filter
from functools import lru_cache
canopy=np.roll(L.treecanopy,(4,1),(0,1))
spec={
'槐':('oak','oak','spruce',1.0),
'杨':('birch','birch','birch',.66),
'悬铃木':('dark_oak','oak','jungle',1.08),
'柏':('spruce','spruce','mangrove',.62),
'松':('spruce','spruce','mangrove',.94),
'柳':('oak','mangrove','spruce',1.11),
'银杏':('oak','birch','spruce',.83),
'樱':('cherry','cherry','spruce',1.05),
'花':('oak','flowering_azalea','spruce',.89),
'山桃':('cherry','cherry','spruce',.93),
'檐柏':('spruce','spruce','mangrove',.56)}
@lru_cache(None)
def shape(species,h,variant):
 woody,leaf,fork,rscale=spec[species]
 r=random.Random(h*131+variant*191+sum(map(ord,species)))
 radius=max(1.35,min(6.35,h*.31+.42)*rscale)
 if species=='檐柏':radius=1.48
 if species=='柳':radius=max(radius,3.3)
 leaves_id=b(leaves(leaf));logid=b(log(woody))
 m={};branches={};ri=np.random.default_rng(h*719+variant*53)
 trunk=max(3,round(h*r.uniform(.54,.68)))
 if species in ('松','柏','檐柏'):trunk=h-1
 if species in ('柳','花','樱','山桃'):trunk=max(2,int(h*.45))
 def tuft(cx,cy,cz,u,v,w):
    dx=ceil(u);dy=ceil(v);dz=ceil(w)
    for y in range(max(2,cy-dy),min(h,cy+dy)+1):
        for z in range(cz-dz,cz+dz+1):
            for x in range(cx-dx,cx+dx+1):
                ratio=((x-cx)/u)**2+((y-cy)/v)**2+((z-cz)/w)**2
                if ratio<.69 or ratio<1.28 and r.random()<(1.28-ratio)*1.55:m[x,y,z]=leaves_id
 if species in ('松','柏','檐柏'):
    for y in range(2 if species!='松' else max(3,h//4),h+1):
        radius_y=(1-y/h)**.68*radius*1.13+.36
        if species=='松':radius_y*=1 if (h-y)%3!=1 else .73
        if species=='檐柏':radius_y=1.34 if y<h-1 else .85
        for z in range(-ceil(radius_y),ceil(radius_y)+1):
            for x in range(-ceil(radius_y),ceil(radius_y)+1):
                if x*x+z*z<=radius_y*radius_y*r.uniform(.78,1.32):m[x,y,z]=leaves_id
    m[0,h,0]=leaves_id
 else:
    mid=h*.72
    vert=max(1.4,h*.26)
    if species in ('银杏','杨'):vert=h*.34;mid=h*.68
    tuft(0,round(mid),0,radius*.76,vert,radius*.75)
    k=r.randint(4,7)
    for j in range(k):
        a=2*pi*j/k+r.uniform(-.30,.30)
        d=r.uniform(.39,.72)*radius
        yy=round(mid+vert*r.uniform(-.42,.38))
        xx=round(d*math.cos(a));zz=round(d*math.sin(a))
        tuft(xx,yy,zz,max(1.1,radius*r.uniform(.50,.7)),max(1.4,vert*r.uniform(.55,.89)),max(1.1,radius*r.uniform(.47,.71)))
    for dx,dz,face in [(1,0,east),(-1,0,west),(0,-1,north),(0,1,south)]:
        if r.random()<.14:continue
        length=max(1,round(radius*.67))
        yb=max(3,trunk-r.randrange(1,max(2,h//5)))
        for j in range(1,length+1):
            if yb+j-1>=h-1:break
            branches[j*dx,yb+j-1,j*dz]=b(fork+'_fence_gate[facing='+face+',open=true,powered=false,in_wall=false]')
        x=length*dx;z=length*dz
        if yb+length-1<=h:tuft(x,yb+length-1,z,1.55,1.6,1.55)
    if species=='柳':
        for j in range(23):
            a=j*2*pi/23
            d=radius*r.uniform(.74,1.05)
            x=round(d*math.cos(a));z=round(d*math.sin(a))
            ty=int(mid)
            for y in range(r.randint(1,max(2,h//3)),ty+1):
                if y>=3 or r.random()>.16:m[x,y,z]=leaves_id
            for j in range(1,3):m[x-round(j*math.cos(a)),ty,z-round(j*math.sin(a))]=leaves_id
    m[0,h,0]=leaves_id
 m.update(branches)
 for y in range(1,trunk+1):m[0,y,0]=logid
 for y in range(trunk+1,h+1):m[0,y,0]=leaves_id
 return np.array([(*key,v) for key,v in m.items()],dtype='i').T
def garden_slopes():
 h=L.ht.astype('i')
 paths=(L.road>0)&(L.road<3)
 sm=mask()
 for dz,dx,face in [(-1,0,north),(0,-1,west),(1,0,south),(0,1,east)]:
    nh=np.roll(h,(-dz,-dx),(0,1))
    e=(h>=0)&(nh==h+1)&(sm==0)&(L.building==0)&(L.watermask==0)
    z,x=np.nonzero(e)
    y=h[z,x]+Y0
    ok=(V[y+1,z,x]==0)&(V[y+2,z,x]==0)&np.isin(V[y,z,x],[grass,b('stone_bricks'),b('andesite'),b('moss_block')])
    xx=x[ok];zz=z[ok];yy=y[ok]
    sm[zz,xx]=1
    V[yy+1,zz,xx]=np.where(paths[zz,xx],b('mossy_stone_brick_stairs[facing='+face+']'),b('mossy_cobblestone_stairs[facing='+face+']'))
 tables['草坡与坡道斜面']=int(sm.sum())
 return sm
def grow():
 slope=garden_slopes()
 # Keep trees off structures, roads, signs, roofs, running tracks and ceremonial sight lines.
 reserved=(L.special>0)|(L.building>0)|(L.road>0)|(L.zone>0)|(L.watermask>0)|(L.court>0)|(slope>0)|(L.lawns>0)
 z,x=np.indices((H,W),dtype='i')
 hh=L.ht.astype('i')+Y0
 groundok=np.isin(V[hh,z,x],[grass,b('coarse_dirt'),b('moss_block'),b('dirt')])
 for i in [1,2,3,4,5,6,8]:reserved|=V[hh+i,z,x]!=0
 allowed=(~reserved)&groundok
 allowed[:14]=False;allowed[-14:]=False;allowed[:,:14]=False;allowed[:,-14:]=False
 allowed&=L.outer(L.building,1)==0
 allowed&=L.outer((L.road>=3).astype('u1'),1)==0
 for args in [(-15,-247,45,-114),(-6,-112,6,11),(664,-50,719,563),(680,501,701,592),(339,683,359,739),(10,-289,16,-246),(-118,-252,-101,-142),(-435,-79,-411,-67)]:
    L.regionrect(allowed,*args,False)
 # CHM and OSM are independent. Fit only within valid planting sites.
 road_distance=cv2.distanceTransform((L.road==0).astype('u1'),cv2.DIST_L2,3)
 shore=cv2.distanceTransform((L.watermask==0).astype('u1'),cv2.DIST_L2,3)
 obstruction=cv2.distanceTransform((~(L.building>0)).astype('u1'),cv2.DIST_L2,3)
 busy=mask()
 light=seeded.random((H,W),dtype='f')
 handles=[]
 def add(xx,zz,h,t,forced=False,r0=0):
    x=int(xx)+X0;z=int(zz)+Z0
    if not inside(xx,zz,13):return
    if forced:
        if L.watermask[z,x] or L.road[z,x]>=3 or L.building[z,x]:return
        y=int(hh[z,x])
        if V[y+1:y+6,z,x].any() or busy[z,x]:return
    elif not allowed[z,x] or busy[z,x]:return
    if 34<xx<62 and -141<zz<-109 or (-21<xx<-3 and -213<zz<-200) or (452<xx<485 and -1095<zz<-1076):return
    h=max(4,min(h,24));dy=int(hh[z,x]);rscale=spec[t][3]
    cv2.circle(busy,(x,z),int(r0 or max(3,min(10,h*.49*rscale+.92))),1,-1)
    handles.append((int(xx),int(zz),int(h),t,dy-Y0))
 # Landmark trees and promenade rows.
 for f in L.geo.nodes:
    if f['natural']!='tree':continue
    xx,zz=f.xy
    if not inside(xx,zz,12):continue
    h=int(canopy[zz+Z0,xx+X0])
    t='银杏' if '银杏' in f.name else '柏' if '柏' in f.name else '槐'
    if '国槐' in f.name:h=19
    if f.name:h=max(13,h)
    add(xx,zz,max(7,h),t,True)
 for xx in (-7,7):
    for zz in range(-91,-19,9):
        tall=rng.randint(13,18)
        if xx<0 and abs(zz+55)<5:continue
        add(xx,zz,tall,'银杏',True,6)
 for xx in (-11,43):
    for zz in range(-240,-119,12):add(xx+round((-185-zz)*-.045),zz,rng.randint(11,18),rng.choice(['悬铃木','槐','松']),True,8)
 for xx in [643,650,738,745]:
    for zz in range(-25,4,10):add(xx,zz,rng.randint(8,14),'松',True,5)
 for xx in [662,721]:
    for zz in range(44,407,10):
        if min(abs(zz-p) for p in [146,245,382])>10:add(xx,zz,rng.randint(14,21),'杨' if zz%3 else '银杏',True,6)
 for xx in [-15,40]:
    for zz in [-312,-292,-275,-252]:add(xx,zz,12,'松',True,6)
 for xx,zz in [(-127,-252),(-100,-251),(-172,-258),(-195,-258),(-90,-252),(-162,-286),(-117,-291),(-80,-283),(-450,-96),(-443,-74),(-391,-74),(-407,-73),(-349,-76),(-362,-183),(-415,-180),(-332,-83),(-154,-75)]:
    add(xx,zz,rng.randint(10,16),'柳',True,8)
 for xx,zz in [(36,-67),(43,-67),(32,-81),(21,-63),(-89,-79),(-106,-43),(-193,-34),(-411,-137),(-400,-121),(112,-501),(149,-538),(149,-518)]:
    add(xx,zz,rng.randint(5,9),'樱',False)
 # Integrated crown-height peaks, then fill gaps where the observed canopy warrants it.
 a=canopy.astype('f');a=cv2.GaussianBlur(a,(5,5),.91)
 q=a+light*.78
 q[~allowed]=0
 q[obstruction<2.4]*=.52
 peak=(q>=cv2.dilate(q,np.ones((5,5),'u1')))&(q>3.45)
 zs,xs=np.nonzero(peak)
 ix=np.argsort(-q[zs,xs]);counts=0
 for j in ix:
    x=xs[j];z=zs[j]
    if busy[z,x]:continue
    xx=x-X0;zz=z-Z0
    if not L.area[z,x] and not (0<zz<945 and -370<xx<1070) and rng.random()<.31:continue
    h=max(5,min(23,round(float(a[z,x])+.7)))
    if road_distance[z,x]<3:h=max(7,h)
    if obstruction[z,x]<3:h=min(11,h)
    if shore[z,x]<7 and h>=7:t=rng.choice(['柳','柳','杨','槐'])
    elif -270<xx<0 and -332<zz<98:t=rng.choice(['柏','槐','悬铃木','槐','松','槐','银杏'])
    elif road_distance[z,x]<6:
        t='银杏' if abs(xx)<21 and zz>-102 else '悬铃木' if -11<zz<138 else ('杨' if (xx//150+zz//180)%3 else '槐')
    elif h<7:t=rng.choice(['花','槐','槐','柏','柏','槐','松','樱'] if L.park[z,x] else ['柏','檐柏','槐','槐','花'])
    else:t=rng.choice(['槐','悬铃木','柏','松','杨','银杏','槐','槐'])
    add(xx,zz,h,t)
 # Bush and low canopy clusters.
 under=(canopy>2)&allowed&(busy==0)&(light<.015)
 for z,x in zip(*np.nonzero(under)):
    if busy[z,x]:continue
    if canopy[z,x]>5:
        add(x-X0,z-Z0,min(13,int(canopy[z,x])),rng.choice(['柏','槐','松','杨','花']))
    elif light[z,x]<.006:
        put(x-X0,hh[z,x]-Y0+1,z-Z0,leaves('azalea' if x%4 else 'flowering_azalea'))
 # Stamp trunks and boughs before filling background grass.
 for ix,(xx,zz,h,t,off) in enumerate(handles):
    x=xx+X0;z=zz+Z0
    kind=rng.randrange(4)
    a0,a1,a2,mat=shape(t,h,kind)
    if (xx,zz) in {(-24,-534),(-365,-1056),(82,-753),(79,-752),(219,-96),(806,43),(400,403),(-67,629),(-55,-1263),(393,-669),(397,-668),(861,-683),(861,-690),(197,-319),(137,-169),(-328,656),(-323,657),(458,869),(457,874),(706,756),(-59,-15),(-594,332),(-588,331),(534,811)}:continue
    yy=a1+off+Y0;xx1=x+a0;zz1=z+a2
    ok=(V[yy,zz1,xx1]==0)&(L.building[zz1,xx1]==0)&((a1>=4)|((L.road[zz1,xx1]==0)&(L.zone[zz1,xx1]==0))|((a0==0)&(a2==0)))
    V[yy[ok],zz1[ok],xx1[ok]]=mat[ok]
    if get(xx,off+1,zz):trees.append((xx,zz,h,t))
 tables['树木']=len(trees)
 tables['斜枝']=int(sum(n for k,n in zip(palette,np.bincount(V[Y0+2:Y0+24].ravel(),minlength=len(palette))) if k.startswith(('spruce_fence_gate','mangrove_fence_gate','jungle_fence_gate','birch_fence_gate'))))
 # Understory and pocket meadows. Dense flowers only in mapped flowerbeds.
 z,x=np.indices((H,W),dtype='i')
 bare=(V[hh,z,x]==grass)&(V[hh+1,z,x]==0)&(V[hh+2,z,x]==0)&(L.road==0)&(L.special==0)&(L.court==0)&(L.zone==0)&(L.lawns==0)
 u=seeded.random((H,W),dtype='f')
 turf=bare&(u<np.where((L.park+L.forest)>0,.18,.055))
 cut=(light>.55)&(treecanopy_local()>5)
 V[hh[turf]+1,z[turf],x[turf]]=np.where(cut[turf],b('fern'),b('short_grass'))
 fl=bare&((u<.0024)|((L.flowerbed>0)&(u<.53))|((L.park>0)&(u<.012))|((shore<3)&(u<.035)))
 groups=cv2.resize(seeded.random((H//10,W//10),dtype='f'),(W,H),interpolation=cv2.INTER_CUBIC)
 mat=np.array([b(n) for n in ['cornflower','poppy','oxeye_daisy','pink_tulip','allium','dandelion','azure_bluet','lily_of_the_valley','red_tulip','white_tulip']])
 V[hh[fl]+1,z[fl],x[fl]]=mat[(groups[fl]*10).astype('i').clip(0,9)]
 tables['花卉']=int(fl.sum())
 status('Trees: '+str(Counter(t for x,z,h,t in trees)))
def treecanopy_local():return canopy
