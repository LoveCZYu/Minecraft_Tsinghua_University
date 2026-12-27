"""Direct comparison of exported columns and vector building boundaries. Not a ground survey."""
from pathlib import Path
from geo import *
import catalog as C
import csv,sys
from scipy.ndimage import distance_transform_edt,label
from PIL import Image, ImageDraw,ImageFont
off=(896,1472);X0,Z0=off
def read(p):return json.loads(Path('work/'+p+'.json').read_text(encoding='utf8'))
meta=read('model');m={i['id']:i for i in meta['info']};p=meta['palette']
F={f.id:f for f in buildings};v=np.load('work/reopened.npy',mmap_mode='r')
R=Path('audit');R.mkdir(exist_ok=True)
def tab(n,cols,rows):
 with (R/(n+'.csv')).open('w',encoding='utf-8-sig',newline='') as f:
    w=csv.writer(f);w.writerow(cols.split('|'));w.writerows(rows)
def roofmask():
 occ=np.zeros(v.shape[1:],np.uint8)
 def solid(name):
    n=name.split('[')[0]
    if n in ('air','water','dirt','grass_block','coarse_dirt','gravel','short_grass','moss_block','lily_pad','light','lantern','chain','iron_bars','mossy_cobblestone','mossy_cobblestone_stairs','oak_stairs','spruce_stairs','jungle_stairs','mangrove_stairs','birch_stairs','dark_oak_stairs'):return False
    return not n.endswith(('_log','_wall','_button','_leaves','_sapling','_wood','_fence','_fence_gate','_pane','_door','_trapdoor','_carpet','_torch','_flower'))
 good=np.array([solid(k) for k in p])
 for y in range(3,97):
    a=v[15+y]
    if a.any():occ[good[a]]=y
 mask=(occ>0).astype('u1')
 n,idx,stats,_=cv2.connectedComponentsWithStats(mask,connectivity=8)
 mask=mask&(stats[idx,cv2.CC_STAT_AREA]>=9)
 np.save('work/silhouette.npy',np.stack((occ,mask)))
 return occ,mask
def raster():
 ids=np.zeros((2560,2176),'i4')
 for r in C.rows:
    g=F[r['id']].g;x,z,X,Z=map(int,np.rint(g.bounds))
    w,h=X-x+1,Z-z+1
    i,j=np.meshgrid(np.arange(w)+x,np.arange(h)+z)
    pts=S.intersects_xy(g,i,j)
    ids[z+Z0:Z+Z0+1,x+X0:X+X0+1][pts]=r['ix']
 return ids
def evaluate():
 heights,built=roofmask()
 ids=raster();ref=ids!=0
 distance,near=distance_transform_edt(~ref,return_indices=True)
 nearest=ids[tuple(near)]
 del near
 actual=nearest*((built!=0)&(distance<=10))
 # Cells further from a reference than ten metres remain unassigned, reported below.
 distance_to_structure=distance_transform_edt(built==0)
 hq=np.clip(heights,0,96)
 rows=[];hist={};records=[];physical={}
 for r in C.rows:
    i=r['ix'];f=F[r['id']];g=f.g;entry=m[f.id]
    a,b,c,d=map(int,np.rint(g.bounds));a-=11;b-=11;c+=12;d+=12
    reg=np.s_[b+Z0:d+Z0,a+X0:c+X0]
    half=actual[reg]==i;vec=ids[reg]==i
    if not vec.any():continue
    inside=(vec&half).sum();combo=(vec|half).sum()
    cover=float(inside/vec.sum());iou=float(inside/max(1,combo))
    mid=np.array(g.centroid.coords[0])
    if half.any():
        j,k=np.where(half);centroid=np.array([k.mean()+a,j.mean()+b])
        ox,oz=map(float,centroid-mid)
        lo=[int(k.min()+a),int(j.min()+b),int(k.max()+a),int(j.max()+b)]
        roof=int(np.percentile(hq[reg][half],95))
        extra=float(np.mean(distance[reg][half]>1.5))
    else:ox=oz=0.;lo=['']*4;roof=0;extra=0
    missing=float(np.mean(distance_to_structure[reg][vec]>1.5))
    margin=float(np.percentile(distance_to_structure[reg][vec],95))
    gap=round(math.hypot(ox,oz),2)
    zone='水磨' if '求真书院' in entry['category'] else '校界' if entry['in_campus'] else '外围'
    kind=('拆分、接合或开敞结构' if i in C.bridge|C.shelter|{95,253,255,306,410,613} else '施工区' if '施工' in entry['method'] else '常规对照')
    status=('缺口需复查' if not half.any() or missing>.08 else '超出需复查' if extra>.16 or gap>3 or iou<.68 else '含局部差异' if missing>.01 or extra>.03 or gap>1.5 else '与底图接近')
    if kind!='常规对照':status=kind
    rec=dict(ix=i,n=entry['name'],z=zone,ref=round(float(g.area),2),source=f.bounds.tolist(),box=lo,raw=int(half.sum()),gap=gap if half.any() else None,dx=round(ox,2),dz=round(oz,2),above=roof,cover=round(100*cover,1),iou=round(100*iou,1),miss=round(100*missing,1),over=round(100*extra,1),tail=round(margin,2),kind=kind,flag=status)
    physical[i]=rec;records.append(rec)
    rows.append([i,entry['name'],zone,round(float(g.area),2),*f.bounds.tolist(),*lo,rec['raw'],rec['dx'],rec['dz'],rec['gap'],rec['cover'],rec['iou'],rec['miss'],rec['over'],rec['tail'],roof,entry['method'],status])
 tab('轮廓比对','编号|名称|范围|底图平面面积㎡|底图西X|底图北Z|底图东X|底图南Z|模型西X|模型北Z|模型东X|模型南Z|模型投影格数|模型中心偏东米|模型中心偏南米|中心间距米|底图内覆盖%|交并比%|底图内离模型超过1.5米%|模型离底图超过1.5米%|底图到模型距离95分位米|模型主体高度95分位|高度来源|复核标记',rows)
 Path('work/footprints.json').write_text(json.dumps(records,ensure_ascii=False),encoding='utf8')
 print('Comparison',len(rows),collections.Counter(o['flag'] for o in records),flush=True)
 for g in ['校界','水磨','外围']:
    subset=[o for o in records if o['z']==g and o['kind']=='常规对照'];good=[o for o in subset if o['gap']!=None]
    print(g,len(subset),len(good),'median X/Z shift / centroid distance / coverage / 95% / IoU',np.round(np.median([[s[k] for k in ['dx','dz','gap','cover','tail','iou']]for s in good],axis=0),2))
 print('Review',[(e['ix'],e['n'][:7],e['miss'],e['over'],e['gap']) for e in sorted(records,key=lambda o:-(o['miss']+o['over'])) if e['kind']=='常规对照'][:23])
 np.save('work/ownership.npy',np.stack((ids,actual)).astype(np.int16))
 excess=(distance>9)&(heights>=4)&(built>0)
 n,groups,stats,centers=cv2.connectedComponentsWithStats(excess.astype('u1'))
 notes=[(int(A),int(x-X0),int(z-Z0),int(w),int(l)) for j,(x,z,w,l,A) in enumerate(stats) if j and A>24]
 print('Groups outside all footprints',sorted(notes,reverse=True)[:22])
 tab('独立构件与超出部分','面积格|左上X|左上Z|宽|长',sorted(notes,reverse=True))
def route_audit():
 ground=v[15];names=[s.split('[')[0] for s in p]
 paved=np.array([c in ('smooth_stone','polished_andesite','stone','andesite','cobblestone','stone_bricks','polished_diorite','polished_granite','gray_concrete','white_concrete','quartz_block','bricks','light_gray_concrete','gravel','dirt_path','coarse_dirt','red_terracotta','orange_terracotta','smooth_sandstone','grass_path','black_concrete') or c.endswith(('_planks','_slab')) for c in names])
 # Footpaths climb campus slopes. Inspect the surface above each successive dirt layer too.
 av=paved[ground]
 fill=np.array([c in ('grass_block','dirt','gravel','coarse_dirt','moss_block') for c in names])
 terrain=fill[ground]
 for h in (1,2,3,4):
    av|=(terrain & paved[v[15+h]])
    terrain&=fill[v[15+h]]
 dt=distance_transform_edt(~av);q=[]
 for f in roads:
    pts=np.array(f.g.interpolate(0).coords[0])
    if not f.g.intersects(area.union(Polygon(ways[1551980200].g))):continue
    c=f.g.intersection(area.union(Polygon(ways[1551980200].g)))
    if c.length<1:continue
    dist=np.arange(0,c.length,1);pt=S.line_interpolate_point(c,dist)
    xx,zz=np.round(np.array([S.get_x(pt),S.get_y(pt)])).astype(int)
    ok=(xx>=-896)&(zz>=-1472)&(xx<1280)&(zz<1088)
    xx=xx[ok];zz=zz[ok]
    if len(xx)<1:continue
    delta=dt[zz+1472,xx+896]
    q.append([f.id,f.name,f['highway'],round(c.length,1),round(100*np.mean(delta<=1.5),1),round(np.percentile(delta,95),1),int(xx[0]),int(zz[0]),int(xx[-1]),int(zz[-1]),'桥或台阶' if (f['bridge'] or f['highway']=='steps') else '地面投影'])
 tab('道路比对','OSM编号|路名|道路类型|校界及水磨内长度米|地面1.5米内有铺装%|到铺装距离95分位米|首X|首Z|末X|末Z|说明',q)
 print('Roads',len(q),'paved near',round(sum(o[3]*o[4] for o in q)/sum(o[3] for o in q),1),'long gaps',sorted([t[:6]for t in q if t[3]>15 and t[4]<75],key=lambda t:-t[3])[:12])
if __name__=='__main__':
 evaluate()
 route_audit()
