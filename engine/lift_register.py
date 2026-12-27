"""Single-source lift book, optional Fabric controller configuration and registry."""
from visitor import book,button,writefile,routecmd
from pathlib import Path
import json,collections,csv
import numpy as np
def make(path,meta,v):
 records=json.loads(Path('work/lifts.json').read_text(encoding='utf8'))
 fn=path/'datapacks/Qinghua/data/qinghua/function'
 rows=[];spots=[]
 palettes=meta['palette']
 for r in records:
    x,z,h,ls,k,t,d=(r[key] for key in ('x','z','heights','floors','key','name','side'))
    a=dict(north=180,south=0,west=90,east=-90)[d]
    code='/function qinghua:lift/'+k
    writefile(fn/'lift'/(k+'.mcfunction'),f'tp @s {x+.5} 64 {z+.5} {a} 0')
    spots.append((t,code))
    states=[palettes[int(v[q+15,z+1472,x+896])] for q in range(h[0],h[-1]+3)]
    if any(t not in ('air','gold_block','sea_lantern','iron_block') for t in states):raise ValueError(k)
    rows.append('\t'.join([k,t,str(x),str(z),d,','.join(str(u+64) for u in h),','.join(ls),str(r['ix'])]))
 output=Path('elevator/src/main/resources/shafts.tsv')
 output.parent.mkdir(exist_ok=True,parents=True)
 output.write_text('\n'.join(rows)+'\n',encoding='utf8',newline='\n')
 pages=[['',{'text':'清华园 · 电梯\n\n','bold':True,'color':'dark_purple'},'点楼名到一层轿厢。\n安装升降模组后，\n选楼层即可乘坐。\n\n原版踩金色方块，\n按 T 点击楼层。\n\n部分井位由游戏补设。']]
 for i in range(0,len(spots),6):
    page=['',{'text':f'电梯　{i//6+1:02d}\n\n','color':'dark_purple','bold':True}]
    for t,c in spots[i:i+6]:
        label=t.replace('紫荆学生公寓','紫荆').replace('清华大学','').replace('（',' ').split(' ')[0] if len(t)>11 else t
        page.append(button('› '+label[:10]+'\n\n',c))
    pages.append(page)
 writefile(fn/'lifts.mcfunction',book(pages).replace('title:"清华园导览"','title:"清华园电梯"'))
 # The controller signals only for the current tick. Vanilla reverts automatically when the mod is absent.
 tick=fn/'tick.mcfunction'
 code=tick.read_text(encoding='utf8').replace('tag=!qh_car]','tag=!qh_car,tag=!qh_modride]')
 writefile(tick,code.strip()+'\ntag @a[tag=qh_modride] remove qh_modride')
 writefile(fn/'lift'/'installed.mcfunction','tellraw @s {"text":"清华园　电梯目录","color":"light_purple"}')
 print('Lift book:',len(rows),'shafts',len(pages),'pages')
