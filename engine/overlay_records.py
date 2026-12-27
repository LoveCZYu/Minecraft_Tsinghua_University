"""Attach a measured silhouette and the reference outline to each local guide record."""
from pathlib import Path
import csv,json
import numpy as np
import cv2
import catalog as C
from geo import buildings
F={f.id:f for f in buildings}
def read(name):return json.loads(Path('work',name+'.json').read_text(encoding='utf8'))
def boundary(points,x,z):
 return 'M'+' '.join(f'{round(a-x,1):g},{round(b-z,1):g}' for a,b in points)+'Z'
def record(items):
 if not Path('work/footprints.json').exists():return
 heights={o['ix']:o for o in read('footprints')}
 ids,ours=np.load('work/ownership.npy',mmap_mode='r')
 signs={r[0]:r for r in read('facades')};cars=read('lifts')
 def asList(r):
    return [r['name'],r['key'],r['floors'],r['origin'],r['note'],r['x'],r['z']]
 # Projected roofs include eaves and canopies. These explanations preserve the distinction from walls.
 note={
  210:'狭长轮廓旁有高架结构。屋面投影可能把邻近设施一起计入。',
  224:'圆顶、护栏和底座与八角形平面不同。圆面由方块和显示构件共同呈现。',
  227:'独立附屋的外挑部分在小尺度下占比较高，现状与用途待核。',
  274:'邻近道路和高架结构。投影的分界有不确定性。',
  326:'工字厅多个院落相接。此记录仅覆盖中央工字形轮廓，东西及南侧院落另计。',
  328:'工字厅南侧门房和院墙相接，边界有重叠。',
  367:'主楼台阶、柱廊、雨棚伸出建筑线。中央参考点不代表正门位置。',
  687:'东南门立柱、门亭和雨棚相连，开敞区域没有连续外墙。',
  750:'狭长的南侧附属楼，屋顶边线与小型门厅的占比较高。'
 }
 audit=[]
 for o in items:
    i=o['i'];g=F[C.index(i)].g;a,b,c,d=map(int,np.rint(g.bounds))
    a-=11;b-=11;c+=12;d+=12
    region=ours[b+1472:d+1472,a+896:c+896]==i
    contours=cv2.findContours(np.uint8(region),cv2.RETR_LIST,cv2.CHAIN_APPROX_SIMPLE)[0]
    house=''.join(boundary(p[:,0],0,0)for p in contours if len(p)>2)
    ref=''.join(boundary(q.coords,a,b) for q in (g.exterior,*g.interiors))
    r=heights.get(i,{});r['refpath']=ref;r['structure']=house
    r['view']=[c-a,d-b]
    r['comment']=note.get(i,'')
    o['cmp']=r
    o['sign']=signs.get(i,[])[2:5]
    o['lifts']=[asList(v)for v in cars if v['ix']==i]
    if o['lifts']:status='有楼层图或通行补设，见逐井说明'
    elif i in C.bridge|C.shelter or o['lv']<=1:status='单层或连廊等构筑物，未另设电梯'
    else:status='模型以楼梯通行，未确认实际有无电梯'
    o['es']=status
    audit.append([i,o['t'],o['zone'],o['lv'],len(o['lifts']),status,' | '.join(g[3]for g in o['lifts']),o['sign'][0],o['sign'][1],r.get('flag'),r['comment']])
 with open('audit/楼层与题字总表.csv','w',encoding='utf-8-sig',newline='')as fp:
    t=csv.writer(fp);t.writerow(['建筑编号','名称','范围','模型地上层数','游戏电梯数','通行方式','井位依据','文字','题字类型','与地图比较','备注']);t.writerows(audit)
