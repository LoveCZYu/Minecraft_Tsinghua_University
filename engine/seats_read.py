"""Summarize a delivered Furniture world by reading its region files and walking the final rooms."""
import collections,json,csv
from pathlib import Path
import numpy as np
from walk import Field,codes,cardinals
from class_layers import read,TITLES
v=np.load('work/furniture_reopened.npy',mmap_mode='r')
p=read('work/furniture_palette')
plain=read('work/model');base=read('work/v2')
rows=list(read('work/classpaths').values())
ranges={r['ix']:r['source']for r in read('work/footprints')}
counts=sum(np.bincount(s.ravel(),minlength=len(p))for s in v)
names=collections.Counter()
for i,block in enumerate(p):
 if ':' in block:names[block.split('[')[0]]+=int(counts[i])
with Path('audit/模组方块.csv').open('w',encoding='utf-8-sig',newline='')as f:
 w=csv.writer(f);w.writerow(['方块','家具存档实际方块数'])
 w.writerows(sorted(names.items()))
print('Block counts',[(t,sum(n for name,n in names.items() if name.endswith(t)))for t in ('chair','stool','desk','sofa','drawer','curtain')],flush=True)
summary=[];miss=[]
for b,title in TITLES.items():
 group=[q for q in rows if q['b']==b]
 x,z,X,Z=ranges[b]
 idx=next(t for t in plain['info'] if t['id']==group[0]['id'])
 a,c,face=idx['entry'];start=(a,0,c)
 span=(x-8,z-8,X+8,Z+8)
 high=max(0,max(t['h'] for t in group))+4
 foot=Field(v,p,span,-6,high);foot.start(start,2)
 cabin=Field(v,p,span,-6,high,lifts=base['elevators'],stairs_allowed=False);cabin.start(start,2)
 for row in group:
    g,k=row['door'];h=row['h'];u,w=row['inside'];i,j=row['outside']
    route=foot.target((u,h,w));other=cabin.target((u,h,w))
    if not route or foot.index(g,h,k)<0 or foot.index(i,h,j)<0:miss.append(row['key'])
    extra=[]
    for a,c,d in row['sidegates']:
        dx,dz=cardinals[d]
        way=foot.target((a-dx,h,c-dz))
        if way and foot.index(a,h,c)>=0 and foot.index(a+dx,h,c+dz)>=0:extra.append((a,c))
    summary.append([b,title,row['cn'],row['key'],int(bool(route)),int(bool(other)),len(row['sidegates']),len(extra),route['length'] if route else ''])
 del foot,cabin
with Path('audit/家具版教室路线.csv').open('w',encoding='utf-8-sig',newline='')as f:
 w=csv.writer(f);w.writerow(['编号','教学楼','房号','存档标识','可步行','可不走楼梯','另一处开口数','另一处可达数','步行估计米数'])
 w.writerows(summary)
print('Furniture readback: rooms',len(summary),'walking',sum(q[4] for q in summary),'no stairs',sum(q[5]for q in summary),'secondary openings',sum(q[7]for q in summary),'of',sum(q[6]for q in summary),'review',miss)
