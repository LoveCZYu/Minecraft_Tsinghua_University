"""Inventory of landings after export, using connected walkable components on each storey."""
import json,sys,collections,csv
from pathlib import Path
import numpy as np,cv2
from walk import codes, X0, Y0, Z0
import catalog as C
from geo import buildings
F={f.id:f for f in buildings}
def read(f):return json.loads(Path(f).read_text(encoding='utf8'))
m=read('work/model.json');lifts=read('work/lifts.json')
v=np.load('work/reopened.npy' if 'exported' in sys.argv else 'work/volume.npy',mmap_mode='r')
p=m['palette'];fl,air,door,stairs=codes(p)
meta={C.byid[f['id']]['ix']:f for f in m['info']}
bad=[];records=[]
for r in lifts:
 ix=r['ix'];f=meta[ix];ax,az,bx,bz=f['bounds'];x,z=r['x'],r['z']
 a,c=min(ax-5,x-18),min(az-5,z-18);b,d=max(bx+5,x+18),max(bz+5,z+18)
 for h,layer in zip(r['heights'],r['floors']):
    ground,low,high=v[h+15:h+18,1472+c:1472+d,896+a:896+b]
    valid=fl[ground]&air[low]&air[high]
    n,cc,stats,_=cv2.connectedComponentsWithStats(valid.astype('u1'),connectivity=4)
    k=int(cc[z-c,x-a]);size=0 if not k else int(stats[k,4])
    gold=p[ground[z-c,x-a]]=='gold_block'
    if not gold or size<28:bad.append((r['key'],h,size))
    records.append([ix,f['name'],r['key'],r['name'],x,h+64,z,layer,r['side'],r['origin'],r['note'],size,'/function qinghua:lift/'+r['key']])
print('Lift positions',len(lifts),'buildings',len(set(r['ix'] for r in lifts)),'stops',len(records),'small landing areas',len(bad),bad[:42])
Path('work/landings.json').write_text(json.dumps(records,ensure_ascii=False),encoding='utf8')
Path('audit').mkdir(exist_ok=True)
with open('audit/电梯停层.csv','w',encoding='utf-8-sig',newline='') as fp:
 w=csv.writer(fp);w.writerow('建筑索引 名称 井号 电梯 X 站立Y Z 楼层 朝向 资料情况 说明 同层通行范围格数 一层传送'.split());w.writerows(records)
