"""Join the walkable classroom approaches to the public panorama directory and the two guide views."""
from pathlib import Path
import json,csv,collections
TITLES={336:'第一教学楼',335:'第二教学楼',355:'第三教学楼一、二段',354:'第三教学楼三段',352:'第四教学楼',345:'第五教学楼',362:'第六教学楼 A 区',361:'第六教学楼 B 区',358:'第六教学楼 C 区',339:'清华学堂',462:'建华楼',465:'舜德楼',268:'自强科技楼 5 号楼',235:'新水利馆',340:'旧水利馆',570:'法律图书馆',580:'明理楼',581:'逸夫技术科学楼',333:'西阶梯教室',371:'东阶梯教室',346:'旧经管报告厅',468:'建筑馆报告厅'}
FOCUS={362:'6A101',361:'6B103',358:'6C101',462:'A101',465:'101',268:'5313',235:'407',570:'B105',352:'4101',354:'3102'}
SHORT={336:'一教',335:'二教',355:'三教',354:'三教',352:'四教',345:'五教',362:'六教A',361:'六教B',358:'六教C',339:'学堂',462:'经管新楼',465:'经管',268:'自强楼'}
CHAIRS=dict(swivel='橙色写字板椅',pearl='白色写字板椅',theatre='蓝色软座',lime='绿色座椅',graphite='深灰座椅',shell='浅色座椅',sand='浅木座椅',rose='红色软座',slate='灰色座椅',teal='蓝绿色座椅',classic='深木座椅',purple='紫色座椅')
DESKS=dict(ice='浅蓝桌面',slatewood='深木长桌',maple='木色长桌',chalk='白色桌面',slim='浅木桌面')
FRONT=dict(green='绿板',double='分格绿板',screen='大屏',white='白板')
def read(path):return json.loads(Path(path+'.json').read_text(encoding='utf8'))
def ordered():
 return sorted(read('work/classpaths').values(),key=lambda r:(r['b'],r['level'],r['cn']))
def camera(r):
 x,z=r['outside']
 return [x,64+r['h'],z,dict(east=90,west=-90,south=180,north=0)[r['out']],1]
def atlas(sites):
 for r in ordered():
    x,y,z,a,b=camera(r)
    sites.append(dict(t=r['title'],x=x,z=z,c=[x,y,z,a,b],study=r['key'],sector='t'+str(r['b']),code=r['cn'],a=TITLES[r['b']],alias='教室 课堂 研讨 '+r['cn']+' '+SHORT.get(r['b'],'')+' '+TITLES[r['b']],inside=True))
def fit_note(r):
 fit=r['fit']
 chair=CHAIRS[fit['chair']]
 if fit['chair']=='swivel'and r['b']==362:chair='橙白写字板椅'
 return ' · '.join([chair]+([] if fit['tablet']else[DESKS[fit['desk']]])+[FRONT[fit['board']]]+(['后排抬高']if r['raised']else[]))
def uncertainty(r):
 return {'zone':'楼层和教室实景可查，房间位置按游戏空间估排。','hall':'参考讲台和出入口实景，室内尺寸与门位为估计。'}.get(r.get('placement'),'参考校方平面示意和全景。门位、座位和尺寸为方块近似。')
def add(data,grid,pack_route):
 actual=read('work/seat_points') if Path('work/seat_points.json').is_file()else {}
 aux=read('work/v2');sources=read('data/class_sources')
 by=collections.defaultdict(list);record=[];counts=collections.Counter()
 for r in ordered():by[r['b']].append(r)
 outlines={s['ix']:s for s in read('work/footprints')}
 for ix,title in TITLES.items():
    rows=by[ix];first=rows[0];code='t'+str(ix)
    hs={};levels=aux['levels'][str(first['id'])][:-1]
    needed={h for r in rows for case in ('cabin','foot','path') if r.get(case) for x,h,z in r[case]['nodes']}
    for h in levels:
        if h>max(needed):continue
        caption=(('零层' if ix==362 else 'LG1' if ix==462 else 'B1') if h<0 else str(levels.index(h)-levels.index(0)+1)+'F')
        hs[h+64]=caption
    for h in sorted(needed):hs.setdefault(h+64,'平台 Y'+str(h+64))
    box=outlines[ix]['source'];a,z,X,Z=box
    pts=[(x,w) for r in rows for case in ('cabin','foot','path') if r.get(case) for x,y,w in r[case]['nodes']]
    xall,zall=zip(*pts);box=[min(a,min(xall))-4,min(z,min(zall))-4,max(X,max(xall))+4,max(Z,max(zall))+4]
    for h in hs:grid(box,h-64,code)
    lifts=[]
    for x,w,stops,face in aux['elevators']:
        if not (a<=x<=X and z<=w<=Z):continue
        lifts.extend([x,h+64,w]for h in stops if h+64 in hs)
    routes={}
    for r in rows:
        name=r['cn'];key=r['key']
        if not r['foot']:raise ValueError('Walking route missing for '+key)
        route=pack_route(r['foot']);lift=r['cabin']
        alt=pack_route(lift)if lift and any(a==x and c==z and b!=y for (a,b,c),(x,y,z) in zip(lift['nodes'],lift['nodes'][1:])) else []
        cmd='/function qinghua:study/'+key;source=sources[str(r['plan'])]
        vr=source['viewer']+'#'+r['node']
        routes[name]=dict(group=hs[r['h']+64]+' · '+('研讨室'if name.endswith('S') else '教室和讲堂'),w=route,l=alt,c=camera(r),cmd=cmd,study=key,scene=None,src=vr,original=source['page'],fit=fit_note(r),note=uncertainty(r))
        routes[name]['seated']=any((f/(key+'.jpg')).is_file() for f in (Path('previews/seatviews'),Path('docs/tour/previews/seatviews')))
        record.append([ix,title,name,hs[r['h']+64],*r['door'],r['h']+64,r['out'],actual.get(key,{}).get('placed',r['seats']),fit_note(r),r['foot']['length'],'乘梯'if alt else '同层步行'if r['h']==0 else '仅楼梯',source['page'],vr,cmd,uncertainty(r)])
        counts['rooms']+=1;counts['lift']+=bool(alt);counts['on_grade']+=r['h']==0
    counts['levels']+=len(hs)
    a0,b0=next(iter(routes.values()))['w'][:2]
    import math
    yaw=round(math.degrees(math.atan2(a0[0]-b0[0],b0[2]-a0[2])))
    doors=[d for d in read('work/doors')if d['ix']==ix]
    out=1+min(range(len(doors)),key=lambda j:math.hypot(doors[j]['x']-a0[0],doors[j]['z']-a0[2]))
    data[code]=dict(outside=out,yaw=yaw,name=title,short=SHORT.get(ix,''),start='楼门',box=box,hs=hs,deflt=FOCUS.get(ix,first['cn']),scene=None,ix=ix,labels=[],lifts=lifts,routes=routes,pano=[],teaching=True)
 with Path('audit/教室与实景.csv').open('w',encoding='utf-8-sig',newline='')as fp:
    w=csv.writer(fp);w.writerow(['建筑编号','楼馆','房号','楼层','门 X','门 Z','脚下 Y','门朝向（游戏）','布置座位数（游戏）','家具参考','游戏步行米数','其他走法或仅楼梯','校方介绍','校方全景','游戏命令','范围说明']);w.writerows(record)
 print('Teaching guide',dict(counts),flush=True)
