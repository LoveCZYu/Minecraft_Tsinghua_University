from blocks import *
import geo as geo
import re
from shapely.geometry import box
road=mask(); watermask=mask(); zone=mask(); forest=mask(); lawns=mask(); park=mask(); area=mask(); beyond=mask(); building=mask(); plots=mask();flowerbed=mask(); court=mask(); special=mask()
ht=mask().astype('i1')
pave='smooth_stone'
path='andesite'
asphalt='gray_concrete'
treecanopy=np.load('data/canopy.npy')
widths={'primary':12,'secondary':10,'secondary_link':5,'primary_link':5,'tertiary_link':5,'tertiary':8,'service':5,'residential':8,'cycleway':3,'unclassified':6,'footway':2,'pedestrian':4,'steps':2,'path':2,'platform':2}
def width(f):
 w=widths.get(f["highway"],2)
 if f.name=='清华路':w=12
 if f.name in ('学堂路','新民路','至善路','近春路','日新路','熙春路','紫荆路','明德路'):w=9
 if f.id in (83789639,83789640,83789644):w=6
 if f['width'] and re.match(r'^[\d.]+',f['width']):
    try:w=round(float(re.match(r'^[\d.]+',f['width']).group(0)))
    except:pass
 return min(20,max(1,w))
def roadclass(f):
 if f['highway'] in ('steps','footway','path','platform'):return 1
 if f['highway'] in ('cycleway','pedestrian'):return 2
 if f['highway'] in ('service','unclassified'):return 3
 if f['highway'] in ('residential',):return 4
 return 5
def roadline(a,pts,t,w=1):
 cv2.polylines(a,[np.int32(pts)+OFF],False,int(t),max(1,w-1))
def regionrect(a,x,z,x2,z2,v=1):a[rect(x,z,x2,z2)]=v
def paint(a,c):G[a>0]=b(c)
def campus():
 for p in geo.multipolys(geo.area):geom(area,geo.Feature(0,{},p))
 for f in geo.buildings:geom(building,f)
 for f in geo.polygons:
    if f['landuse'] in ('forest','orchard') or f['natural']=='wood':geom(forest,f)
    if f['landuse']=='grass' or f.name=='大草坪':geom(lawns,f)
    if f['landuse']=='flowerbed' or f.name=='牡丹园':geom(flowerbed,f)
    if f['leisure'] in ('park','garden'):geom(park,f)
    if f['natural']=='water' or f['waterway']=='riverbank':geom(watermask,f)
    if f['landuse'] in ('residential','education'):geom(plots,f)
    if f['leisure'] in ('pitch','track','swimming_pool'):geom(court,f)
    if f['highway']=='pedestrian' or f['amenity'] in ('parking','bicycle_parking') or f['area:highway'] or f['place']=='square':geom(zone,f,2 if f['amenity'] else 1)
 for f in geo.lines:
    if f['waterway'] in ('stream','canal','river') and f['tunnel']!='culvert' and not f['covered'] and not f['tunnel']:
        roadline(watermask,f.pts,1,4 if f['waterway']!='river' else 7)
 for f in sorted(geo.roads,key=roadclass):
    if f['bridge'] and (f['highway']=='steps' or (f['highway'] in ('footway','cycleway') and abs(f.xy[0])>730 and f.xy[1]<-280)):continue
    roadline(road,f.pts,roadclass(f),width(f))
 # Surrounding plazas, entrance aprons and sandstone walkways.
 for x,z,x2,z2 in [(-6,-287,33,-244),(5,-285,19,-265),(657,-44,729,39),(652,-22,739,31),(868,-27,1050,-12),(877,-38,905,-22),(105,-128,118,-120),(-15,-10,13,10),(-11,-20,11,2),(-8,-37,8,-19),(-28,-395,6,-381),(12,-434,43,-412),(374,-98,409,-6),(388,-117,470,-97),(295,-401,366,-375),(550,-402,837,-393),(681,517,705,596)]:
    regionrect(zone,x,z,x2,z2)
 # Circular carriage drive and front lawns of the central axis.
 cv2.ellipse(road,(693+X0,-4+Z0),(85,83),0,8,172,3,5)
 for x in [655,731]:roadline(road,[(x,50),(x,375)],3,5)
 for x,z in [(12,-258),(18,-117),(694,58),(349,-524)]:
    cv2.circle(zone,(x+X0,z+Z0),10,1,-1)
 # Keep the central lawn unpaved.
 for f in geo.polygons:
    if f.name=='大草坪':geom(zone,f,0)
 # Basin, layered shore and submerged gravel.
 shore=cv2.distanceTransform(1-watermask,cv2.DIST_L2,3)
 wetdist=cv2.distanceTransform(watermask,cv2.DIST_L2,3)
 ri=seeded.random((H,W),dtype=np.float32)
 rim=(shore<1.7)&(watermask==0)
 G[rim]=np.where(ri[rim]>.36,b('stone_bricks'),b('andesite'))
 wet=watermask>0
 V[Y0-2:Y0+1,wet]=air
 deep=np.select([wetdist>=5,wetdist>=2.1,wetdist>0],[4,3,2],0)
 for sy in range(1,6):
    layer=V[Y0-sy];layer[deep>=sy]=water
    p=(deep==sy-1)&wet
    layer[p]=np.where(ri[p]<.31,b('clay'),np.where(ri[p]<.64,b('gravel'),b('mud')))
 ht[wet]=-1
 # Forest floor, lawn borders and forecourts.
 surroundings=outer(building,3)-building
 G[(surroundings>0)&~wet]=b('stone_bricks')
 pp=(plots>0)&(ri<.075)&(G==grass)&(treecanopy<4)
 G[pp]=b('coarse_dirt')
 G[(zone==2)&~wet]=b('andesite')
 G[(zone==1)&~wet]=b('smooth_stone')
 trim=(outer(zone,1)>0)&(zone==0)&~wet
 G[trim]=b('polished_andesite')
 gz,gx=np.ogrid[:H,:W]
 G[(zone==1)&~wet&(((gx-X0)%9==0)|((gz-Z0)%9==0))]=b('stone_bricks')
 # Ground variation at islands, river walks, gardens and the north slope.
 raw=np.zeros((H,W),'f')
 for x,z,xr,zr,h in [(-389,-138,63,43,4.4),(-441,-104,27,23,1.8),(-477,-24,23,51,2.9),(-360,-52,48,31,1.8),(-538,-12,29,65,2.7),(-110,-305,52,23,2.5),(-168,-286,29,22,1.8),(-45,-298,17,20,3.4),(-71,-265,15,13,1.2),(143,-518,38,55,4.2),(163,-459,28,27,2.5),(124,-565,36,27,2.2),(722,-886,64,38,2.3),(822,-839,58,67,3.2),(-102,-63,61,37,1.4),(-370,-221,60,16,1.5),(237,-132,23,13,1.2),(-333,-1047,24,23,2.1)]:
    zz,xx=np.ogrid[-zr:zr+1,-xr:xr+1];v=raw[rect(x-xr,z-zr,x+xr,z+zr)]
    v[:]=np.maximum(v,h*np.maximum(0,1-(zz/zr)**2-(xx/xr)**2)**1.4)
 obstacle=np.maximum.reduce([building,zone,court,(road>=3).astype('u1'),watermask])
 dist=cv2.distanceTransform(1-(obstacle>0).astype('u1'),cv2.DIST_L2,3)
 ground=np.rint(np.minimum(raw,(dist-1).clip(0)*.38)).astype('i1')
 for sy in range(1,int(ground.max())+1):
    p=ground>=sy;V[Y0+sy-1,p]=dirt;V[Y0+sy,p]=grass;ht[p]=sy
 # Streets with granite curbs, stone pavers, cycle paths and road striping.
 walk=outer((road>=4).astype('u1'),2)
 kerb=outer((road>=4).astype('u1'),1)
 G[(walk>0)&(road==0)&~wet]=b('smooth_stone')
 G[(kerb>0)&(road==0)&~wet]=b('polished_andesite')
 G[(outer((road==3).astype('u1'))>0)&(road==0)&~wet]=b('andesite')
 for k,t in [(1,'stone_bricks'),(2,'andesite'),(3,'stone'),(4,asphalt),(5,asphalt)]:
    z,x=np.nonzero(road==k)
    h=ht[z,x].clip(0)
    V[h+Y0,z,x]=b(t);ht[z,x]=h
 # Stone decks, wood footbridges and railings, retaining piers.
 footbridge=(road>0)&(road<3)&wet
 G[footbridge]=b('spruce_planks')
 WETROAD=(road>0)&wet
 bankedge=(outer((road>0).astype('u1'))>0)&(road==0)&wet
 V[Y0-1,WETROAD]=b('stone_bricks')
 V[Y0-1,footbridge]=b('stripped_spruce_log[axis=x]')
 for z,x in zip(*np.nonzero(bankedge)):
    if x<2 or z<2 or z>H-3 or x>W-3:continue
    fw=road[z-1:z+2,x-1:x+2].max()<3
    spanX=bankedge[z,x-1] or bankedge[z,x+1]
    G[z,x]=b('stripped_spruce_log' if fw else 'polished_andesite')
    V[Y0+1,z,x]=b(fence('dark_oak',not spanX,spanX) if fw else rail('x' if spanX else 'z'))
    if (x if spanX else z)%7==0:
        V[Y0-4:Y0+2,z,x]=b('spruce_log' if fw else 'stone_bricks')
        V[Y0+2,z,x]=b('lantern' if fw else 'stone_brick_slab')
 for f in geo.roads:
    if roadclass(f)<4 or f.g.length<12:continue
    xs=[];zs=[]
    for u,v in zip(f.pts,f.pts[1:]):
        xx,zz=dotline(*u,*v);xs.extend(xx[:-1]);zs.extend(zz[:-1])
    xx=np.int32(xs)+X0;zz=np.int32(zs)+Z0
    ok=(xx>=0)&(xx<W)&(zz>=0)&(zz<H)
    dash=(np.arange(len(xx))%9<3) if roadclass(f)==4 else (np.arange(len(xx))%7<3)
    G[zz[ok&dash],xx[ok&dash]]=b('yellow_terracotta' if f['oneway']!='yes' else 'light_gray_concrete')
    if f.g.length>55 and roadclass(f)>=4:
        for idx in [8,len(xx)-10]:
            if idx<4 or idx>len(xx)-5 or not ok[idx]:continue
            x=xx[idx];z=zz[idx]
            if not (12<x<W-12 and 12<z<H-12):continue
            e=abs(xx[idx-4]-xx[idx+4])>abs(zz[idx-4]-zz[idx+4])
            k=width(f)//2
            for u in range(-k+1,k,2):
                for v in range(-1,2):
                    i,j=(z+u,x+v) if e else (z+v,x+u)
                    if road[i,j]>=4:G[i,j]=b('light_gray_concrete')
 # Foundation for pilasters and building courtyards.
 G[building>0]=b('smooth_stone')
 tables['OSM路段']=len(geo.roads)
 tables['校园内道路长度米']=round(sum(f.g.intersection(geo.area).length for f in geo.roads))
 tables['河湖水面方块']=int((wet&(area>0)).sum())
 tables['地图桥梁路段']=sum(bool(f['bridge']) and geo.area.contains(f.g.centroid) for f in geo.roads)
 status(f"Streets, gardens and water: {tables}")
