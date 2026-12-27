"""Bookmarks for rooms with public classroom panoramas. The panorama remains with its publisher."""
from pathlib import Path
import json,collections
from visitor import book,button,writefile
from walk import cardinals
def integrate(fn):
 r=json.loads(Path('work/teaching.json').read_text(encoding='utf8'))
 groups=collections.defaultdict(list);titles={268:'自强科技楼5号楼',333:'西阶梯教室',346:'旧经管报告厅',371:'东阶梯教室',468:'建筑馆报告厅',465:'舜德楼',235:'新水利馆',335:'第二教学楼',336:'第一教学楼',339:'清华学堂',340:'旧水利馆',345:'第五教学楼',352:'第四教学楼',354:'三教三段',355:'三教一二段',358:'六教 C 区',361:'六教 B 区',362:'六教 A 区',462:'建华楼',570:'法律图书馆',580:'明理楼',581:'技术科学楼'}
 for row in sorted(r,key=lambda q:(q['b'],q['level'],q['cn'])):
    group=row['b'];groups[group].append(row)
    x,z=row['outside'];face=row['out'];yaw=dict(east=90,west=-90,south=180,north=0)[face]
    writefile(fn/'study'/(row['key']+'.mcfunction'),f"tp @s {x+.5} {row['h']+64} {z+.5} {yaw} 1")
 def link(text,n):
    return {'text':text,'color':'dark_aqua','clickEvent':{'action':'change_page','value':str(n)}}
 def head(t):
    return ['',{'text':t+'\n\n','color':'dark_purple','bold':True}]
 pages=[head('清华园 · 教室'),head('教学楼目录 2 / 3'),head('教学楼目录 3 / 3')];index=0
 for ix in (336,335,355,354,352,345,362,361,358,339,462,235,340,570,580,581,268,465,333,346,371,468):
    sub=groups.get(ix,[])
    if not sub:continue
    p=index//8;index+=1;pages[p].append(link(titles[ix]+'　'+str(len(sub))+'\n',len(pages)+1))
    for n in range(0,len(sub),6):
        leaf=head(titles[ix]+' '+str(n//6+1))
        for j,t in enumerate(sub[n:n+6]):
            code=t['cn'].replace('S','研')
            leaf.append(button(code+('　 ' if j%2==0 else '\n\n'),'/function qinghua:study/'+t['key']))
        if ix in (268,465,333,371):leaf.append({'text':'\n室内位置为估排。','color':'gray'})
        leaf.append(link('\n返回目录',p+1));pages.append(leaf)
 pages[0].append(link('\n更多楼馆 →',2));pages[1].extend([link('\n← 首页  ',1),link('继续 →',3)])
 pages[2].extend([link('\n← 上一页  ',2),link('首页',1)])
 writefile(fn/'classrooms.mcfunction',book(pages).replace('title:"清华园导览"','title:"清华园教室簿"'))
 writefile(fn/'seats.mcfunction','function qinghua:classrooms')
 print('Classroom guide',len(r),'rooms',len(pages),'pages')
