"""Map-led corrections after checking per-outline saved coverage."""
from fine import *
import catalog as C
import shapely as S
from shapely.geometry import Point
def mapped_stand(ix,direction,roof=True):
 f=F[C.index(ix)];a,b,c,d=map(int,f.bounds)
 gx,gz=np.meshgrid(np.arange(a-1,c+2),np.arange(b-1,d+2))
 mask=S.intersects_xy(f.g,gx,gz)
 for j in range(mask.shape[0]):
    span=gx[j][mask[j]]
    if len(span)<2:continue
    z=int(gz[j,0]);xs=span if direction>0 else span[::-1]
    for i,xx in enumerate(xs):
        x=int(xx);h=1+i//2
        put(x,0,z,'stone_bricks')
        post(x,z,1,h,SC if i<3 else SD)
        if i%2 and (z-b)%16>1:put(x,h+1,z,stair('warped' if ((z-b)//16)%2 else 'dark_oak',west if direction>0 else east))
        if i%2==0:put(x,h+1,z,'smooth_stone_slab')
        if roof:
            y=17-round(i*3/max(1,len(xs)-1))
            put(x,y,z,'smooth_quartz_slab' if i%2 else 'smooth_quartz')
            if i==len(xs)-1 and (z-b)%10==2:
                post(x,z,h,14,P);diag(x,14,z,int(xs[1]),16,z,'iron_block')
                put(x-direction*3,14,z,SL)
def edge_sports():
 # The northern service strip and the shallow returns under the west roof and the east court terrace.
 f=F[C.index(194)];a,b,c,d=map(int,f.bounds)
 for z in range(b,d+1):
    for x in range(a,c+1):
        if not f.g.covers(Point(x,z)):continue
        if 672<=x<=822 and -734<=z<=-675:continue
        if -680<=z and 713<=x<=775:continue
        if not get(x,0,z):put(x,0,z,SD)
        if not get(x,6,z):put(x,6,z,SD if z%5 else 'polished_andesite')
        edge=any(not f.g.covers(Point(x+u,z+w)) for u,w in dirs.values())
        if edge:
            if z<-730 or x==823:
                post(x,z,1,5,'light_gray_concrete' if (x+z)%4<2 else 'cyan_stained_glass')
            elif (x+z)%8==0:post(x,z,1,5,'quartz_pillar')
            if z<-734 and (x+z)%7==2:put(x,5,z,SL)
 # The study map describes an active building site at the annexed school's pool.
 # Do not turn the marked site into an operational above-ground swimming hall.
 for x in (-220,-130):
    for z in range(-967,-888,7):post(x,z,1,2,'light_gray_concrete')
 walls(-219,-968,-130,-887,1,2,'light_gray_concrete')
 walls(-219,-968,-130,-887,3,3,'cyan_terracotta')
 for z in range(-965,-888):
    for x in range(-217,-131):
        if get(x,1,z)==0:put(x,0,z,'coarse_dirt' if (x+2*z)%7 else 'gravel')
 fill(-178,1,-887,-173,3,-887,air)
 flat(-181,-887,-170,-887,4,DK)
 for x in (-179,-172):post(x,-887,1,4,DK)
 plaque(-175,4,-887,south,'清华附中游泳馆项目',2.1,'#fffaf1')
def roads():
 # Retain the OSM centreline through main-axis landscaping. Respect changed landuse polygons and athletic surfaces.
 mask0=np.zeros_like(L.road)
 for f in L.geo.roads:
    if f['bridge'] or f['highway'] not in ('pedestrian','cycleway','footway','path','service','residential'):continue
    L.roadline(mask0,f.pts,L.roadclass(f),1 if f['highway'] not in ('cycleway','residential') else 3)
 no=np.zeros_like(mask0)
 for f in L.geo.polygons:
    if f['landuse']=='construction' or f['leisure'] in ('pitch','swimming_pool','track'):geom(no,f)
 permit=(mask0>0)&(L.area>0)&(no==0)&(L.building==0)&(L.watermask==0)
 z,x=np.nonzero(permit)
 h=np.clip(L.ht[z,x].astype(int),0,6)+Y0
 values=V[h,z,x]
 chosen=np.isin(values,[b(n) for n in ('grass_block','dirt','coarse_dirt','gravel','moss_block')])
 z=z[chosen];x=x[chosen];h=h[chosen]
 for k in (1,2):
    rows=np.isin(V[h+k,z,x],[b(n) for n in ('short_grass','tall_grass','fern','dandelion','poppy','allium','oxeye_daisy','cornflower')])
    V[(h+k)[rows],z[rows],x[rows]]=0
 V[h,z,x]=np.where(mask0[z,x]>=3,b('stone'),np.where(mask0[z,x]==2,b('andesite'),b('stone_bricks')))
 tables['按原道路中心线恢复的铺装格']=len(z)
def worksite():
 # The old roof polygon falls inside a more recent campus hospital project site.
 f=F[C.index(382)];m,p,x0,z0=floorframe(f)
 p[Y0+1:Y0+12,m>0]=0
 p[Y0,m>0]=b('gravel')
 for q in info:
    if q['id']==f.id:
        q.update(name='校医院项目范围（旧雨棚点位）',height=0,levels=0,entry=None,method='施工区示意',category='场地变更待核',source='OSM 旧雨棚与校医院项目用地重叠，影像为施工场地')
 for a in list(labels):
    if abs(a[0]+739)<19 and abs(a[2]-14)<20 and a[1]>0:labels.remove(a)
def finish():
 edge_sports();roads();worksite()
