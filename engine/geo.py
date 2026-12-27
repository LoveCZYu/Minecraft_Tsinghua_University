"""OpenStreetMap data © OpenStreetMap contributors. ODbL. Extract from Geofabrik."""
import json,collections,math,sys
from pathlib import Path
import numpy as np, cv2, shapely as S
from shapely.geometry import Point, LineString,Polygon,box
from shapely.ops import linemerge, polygonize, unary_union
from pyproj import Transformer
from dataclasses import dataclass
N,W,R=json.load(open('data/campus.json',encoding='utf8'))
origin=np.array(dict((i,l) for i,t,l in W)[993282841][:-1]).mean(axis=0)
proj=Transformer.from_crs('EPSG:4326',f'+proj=aeqd +lat_0={origin[1]} +lon_0={origin[0]} +datum=WGS84 +units=m +no_defs',always_xy=True)
theta=math.radians(2.4)
mat=np.array([[math.cos(theta),math.sin(theta)],[math.sin(theta),-math.cos(theta)]])
def project(ll):
 x,y=np.array(ll).T
 return np.asarray(proj.transform(x,y)).T@mat
@dataclass
class Feature:
 id:int
 t:dict
 g:object
 @property
 def name(self):
    return self.t.get('name:zh') or self.t.get('name') or ''
 @property
 def xy(self):
    return np.array(self.g.centroid.coords[0]).round().astype(int)
 @property
 def bounds(self):return np.round(self.g.bounds).astype(int)
 @property
 def ring(self):return np.asarray(self.g.exterior.coords).round().astype(np.int32)
 @property
 def pts(self):return np.asarray(self.g.coords).round().astype(np.int32)
 def __getitem__(self,k):return self.t.get(k,'')
 def __repr__(self):return f'{self.id} {self.name} {self.bounds.tolist()}'
def multipolys(g):
 return [p for p in S.get_parts(g) if p.geom_type=='Polygon' and p.area>0]
def single(g):
 return max(multipolys(g),key=lambda p:p.area,default=Polygon())
def getlines(g):return [g] if g.geom_type=='LineString' else [l for l in S.get_parts(g) if l.geom_type=='LineString']
ways={i:Feature(i,t,LineString(project(l))) for i,t,l in W if len(l)>1}
relations={}
outerids=set()
for i,t,m in R:
 if t.get('type')!='multipolygon':continue
 outer=[j for typ,j,role in m if j in ways and role=='outer']
 inner=[j for typ,j,role in m if j in ways and role=='inner']
 def poly(ids):
    return unary_union(list(polygonize([ways[j].g for j in ids]))).buffer(0)
 g=poly(outer)
 if inner:g=g.difference(poly(inner))
 if g.is_empty:continue
 outerids.update(outer)
 relations[i]=Feature(i,t,g)
campus=relations[7469216].g
finance=Polygon(ways[638127847].g)
area=campus.union(finance)
region=area.buffer(70).union(box(-375,320,1085,949)).union(box(-790,-408,-555,-135)).intersection(box(-851,-1430,1195,1035))
S.prepare(region);S.prepare(area)
nodes=[Feature(i,t,Point(project(l))) for i,t,l in N]
nodes=[f for f in nodes if region.contains(f.g)]
lines=[f for f in ways.values() if region.intersects(f.g)]
polygons=[Feature(f.id,f.t,Polygon(f.g).buffer(0)) for f in lines if f.id not in outerids and f.g.is_closed and len(f.g.coords)>3 and f.t]
polygons.extend([f for f in relations.values() if region.intersects(f.g)])
polygons=[Feature(f.id,f.t,p) for f in polygons for p in multipolys(f.g)]
buildings=[f for f in polygons if f['building'] not in ('','no') and f.g.area>=4 and region.contains(f.g.centroid)]
roads=[f for f in lines if f['highway'] and f['area']!='yes' and not f['tunnel'] and f['highway'] not in ('proposed','construction')]
if __name__=='__main__':
 print('Center',origin,'Area',area.area,'bounds',area.bounds,'buildings',len(buildings),'inside',sum(area.contains(f.g.centroid) for f in buildings))
 print('nodes,lines,polys',len(nodes),len(lines),len(polygons))
 for key,fs in [('building',buildings),('building:levels',buildings),('height',buildings),('highway',roads),('natural',polygons),('landuse',polygons),('leisure',polygons),('sport',polygons),('barrier',lines),('natural',nodes)]:
    print(key,collections.Counter(f[key] for f in fs).most_common(22))
 def report(file,fs,fields):
    with open('work/'+file+'.tsv','w',encoding='utf-8-sig') as out:
        for f in sorted(fs,key=lambda f:f.xy[1]):
            print(f.id,f.name,*f.xy,*f.bounds,round(f.g.area),*(f[k] for k in fields),sep='\t',file=out)
 report('buildings',buildings,['building','building:levels','height','roof:shape','amenity','building:material'])
 report('land',[f for f in polygons if not f['building']],['natural','landuse','leisure','sport','amenity','water','man_made','area','highway'])
 report('points',nodes,['natural','amenity','barrier','tourism','historic','highway','man_made','artwork_type'])
 report('roads',roads,['highway','width','bridge','surface','lanes'])
 print('water',[(f.id,f.name,f.bounds.tolist()) for f in polygons if f['natural']=='water'][:30])
 print('campus',np.array(campus.simplify(6).exterior.coords).round().astype(int).tolist())
