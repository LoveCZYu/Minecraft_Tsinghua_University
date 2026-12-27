"""Read the saved geometry and entrance catalogue into the local visitor guide and transparent source registers."""
import json, csv, collections, math,re
from pathlib import Path
import numpy as np
from geo import proj,mat,relations,ways,buildings,Polygon,Point
import catalog as C
from room_names import LG_NAMES
cd=dict(south='南',east='东',north='北',west='西')
def read(t):return json.loads(Path(t+'.json').read_text(encoding='utf8'))
def dump(p,x):Path(p).write_text(json.dumps(x,ensure_ascii=False,separators=(',',':')),encoding='utf8')
dest=Path('audit');dest.mkdir(exist_ok=True)
def table(n,heads,data):
 with (dest/(n+'.csv')).open('w',encoding='utf-8-sig',newline='') as fp:
    w=csv.writer(fp);w.writerow(heads.split('|'))
    w.writerows(data)
def tp(c):return '/tp @s '+' '.join('%g'%v for v in (c[0]+.5,c[1],c[2]+.5,c[3],c[4]))
def coords(x,z):
 lon,lat=proj.transform(*(np.array((x,z))@mat.T),direction='INVERSE')
 return [round(lon,6),round(lat,6)]
meta=read('work/model');rows=read('data/outlines');ex=read('work/v2');cams=read('work/entrycams')
doors=read('work/doors');levels=read('work/levels');reach=read('work/reach')
fbyid={r['id']:r for r in meta['info']}
bysrc={f.id:f for f in buildings}
byent=collections.defaultdict(list)
for r in doors:byent[r['ix']].append(r)
qzs=Polygon(ways[1551980200].g)
group=collections.Counter();places=[];sources=[];D=[];E=[];conn=[]
general='https://www.tsinghua.edu.cn/zjqh/xyfg/xydt.htm'
lib='https://lib.tsinghua.edu.cn/'
ld=lib+'en/Space1/Space_Layout.htm'
nd=lib+'en/Space1/Space_Layout/Main_Library_North_Section__Mochtar_Riady_Librar.htm'
lt=lib+'gk/gsfm/'
thu='https://www.tsinghua.edu.cn/'
qs=thu+'info/1177/125741.htm'
foods=thu+'ysfwzx/info/1004/'
foodlinks=[['餐厅资料 '+str(j+1),foods+str(1007+j)+'.htm'] for j in range(3)]
refs={230:[['逸夫馆各层',ld],['西馆实景',lt+'xg.htm']],231:[['李文正馆各层',nd],['北馆实景',lt+'bg.htm']],233:[['老馆实景',lt+'lg.htm']],232:[['大礼堂资料','https://www.hall.tsinghua.edu.cn/column/cdzl_dlt']],224:[['天文台史料','https://www.tsinghua.org.cn/info/1952/16754.htm']],194:[['场馆内外',thu+'info/2965/105213.htm'],['场馆启用',thu+'info/1183/103258.htm']],542:foodlinks+[['生活手册','https://www.is.tsinghua.edu.cn/CampusLife.pdf']],123:[['商业服务点',thu+'smzx/info/1043/2091.htm']]}
overrides={230:'东面中央门组对着内院，门后向北接李文正馆，西侧另有露天庭院。按馆方资料分四层。通道宽度、门扇数与位置取整。',231:'北侧主入口、东侧出入口与下沉庭院分别设置。G 层有书店，另设五个地上楼层，前三层向南接西馆。',233:'南面拱窗与台阶参考馆舍实景，靠庭院的侧门及连接走廊按相邻楼体关系推定。',542:'东侧临街，底层生鲜与社区购物，二、三层为澜园。商户与入口相对位置按地图和学校餐饮资料定位，餐桌和柜台按游戏空间摆放。',194:'冰场、乒乓球区、壁球馆、训练空间与二层网球场分层。南侧设入口组，侧门按外墙位置补配。',185:'公开标注为旧址，当前用途未确认。闻馨园按饮食服务资料另设在观畴园西南角。',253:'看台与下部体育空间叠合。此处的开口未收进独立门点统计。',255:'看台与下部体育空间叠合。此处的开口未收进独立门点统计。'}
keys={230:'图书馆西馆 图书馆逸夫馆 西馆内侧门 西馆内院门 图书馆总馆 逸夫图书馆',231:'图书馆北馆 北馆李文正馆 北馆图书馆 北图',233:'图书馆老馆 老图书馆',542:'澜园 兰园 照澜院 照澜园 清华园社区购物中心 教工食堂',194:'北体 北体育馆 冰场 冰球场'}
firstview={230:'v010',231:'v020',233:'v024',542:'v030',194:'v090',123:'v100',232:'a011'}
byname={nm:f'v{i:02d}{j}' for i,(g,pts) in enumerate(read('data/routes')) for j,(nm,*c) in enumerate(pts)}
from class_layers import TITLES,SHORT,uncertainty
study=collections.defaultdict(list)
for item in read('data/classrooms'):study[item['b']].append(item)
portals=read('data/class_sources')
landmarks=read('data/campus_sources')
for r in rows:
 ix=r['ix'];sid=str(ix);fid=r['id'];f=fbyid[fid];cat=f['category'];name=f['name']
 geo=bysrc[fid]
 isq='求真书院' in cat
 territory='水磨园区' if isq or qzs.contains(geo.g.centroid) else '主校界内' if f['in_campus'] else '周边衔接'
 occupied=bool(r['n'] or name and name not in ('自行车棚','休憩亭','体育活动棚','加油站雨棚'))
 group[territory]+=1;group['未标名']+=not bool(name)
 nm=name or '未标名建筑'
 located=r['sub'][0] if r['sub'] else ''
 nearby=[k[0] for k in r['p'] if k[0] and k[0] not in (nm,r['n'])]
 alt=' '.join(dict.fromkeys(a for a in [r.get('alias'),r['n'] if r['n']!=nm else '',keys.get(ix),located]+nearby if a))
 vn=firstview.get(ix) or byname.get(nm)
 note=overrides.get(ix,C.notes[ix])
 if isq:note='楼名、相邻道路与朝向参考书院首层图和楼梯指引。地上分室、具体门宽与立面按楼体估计。'
 if ix in C.bridge:note='连廊或过街楼，按相接楼翼与道路布置。留出下部通路，不单列独立楼门。'
 elif ix in C.shelter:note='棚架或遮雨空间，开敞边沿通行，不单列独立楼门。'
 ori=(f['source_levels'] or '');obs=levels.get(sid)
 src=f.get('source') or 'OSM 轮廓'
 if not f.get('source') and f['gba']:src+='、GBA 估高'
 special=ix in [230,231,233,194,542] or isq
 links=refs.get(ix,[['书院资料',qs]] if isq else foodlinks if cat=='校园餐饮' else [])
 links=list(links)+landmarks.get(sid,[])
 if ix in study:
    entries0=study[ix]
    alt+=' '+TITLES[ix]+' '+SHORT.get(ix,'')+' '+' '.join(a['cn'] for a in entries0)
    note+=' '+TITLES[ix]+'收录 '+str(len(entries0))+' 处教学空间。'+uncertainty(entries0[0])
    for pid in sorted({str(a['plan'])for a in entries0}):
        page=portals[pid]
        links.append([page['name']+' · 校方全景',page['page']])
 card=geo.g.simplify(.4)
 link='https://www.openstreetmap.org/'+('relation/' if fid in relations else 'way/')+str(fid)
 imgs=cams[sid];entries=byent[ix];entries_out=[]
 for j,e in enumerate(entries):
    y=e['y']+64;xp=e['x'];zp=e['z'];face=cd[e['face']]
    form='门扇' if e['door'] else '开口'
    detail=e['detail']
    where='推定' if any(a in detail for a in ['推定','推断','估计','估算','依街面布置']) else '图文或地图参照'
    group[where]+=1
    loc=[xp,y,zp];view=imgs[j]['c']
    E.append([ix,nm,j+1,*loc,face,form,e['width'],detail,where,'通过' if e['ok'] else '待处理',tp(view),'../previews/doors/'+imgs[j]['tag']+'.jpg'])
    entries_out.append([*loc,face,form,e['width'],detail,where,e['ok']])
 best=min(range(len(entries)),key=lambda j:math.hypot(entries[j]['x']-f['entry'][0],entries[j]['z']-f['entry'][1])) if entries and f['entry'] else 0
 extra=[]
 for idd,x,y,z,face,w,why in ex['connections']:
    if idd!=fid:continue
    extra.append([x,y+64,z,cd[face],why]);conn.append([ix,nm,x,y+64,z,cd[face],w,why])
 pt=imgs[best]['c'];bound=f['bounds']
 lonlat=coords(f['x'],f['z'])
 fl=(obs[1] if obs else ex['levels'].get(str(fid),[])[:-1])
 fl=[h+64 for h in fl]
 flag=bool(obs) and not obs[-1]
 status='平面或实景重点复原' if special else '专门建模' if f['method'] in ('专项重建','专门建模') else '按轮廓及类型复原'
 unnamed=not bool(name)
 D.append([ix,nm,located,territory,cat,alt,*bound,f['x'],f['z'],f['area'],f['levels'],f['height'],ori,f['gba'],f['method'],src,status,len(entries),len(extra),' / '.join(map(str,fl)),('各层可达' if flag else '另见分区路线' if special else '未逐层核对'),tp(pt),note,link,*lonlat])
 places.append(dict(i=ix,study=len(study.get(ix,[])),t=nm,s=located,a=cat,k=alt,zone=territory,u=unnamed,src=src,b=bound,x=f['x'],z=f['z'],h=f['height'],lv=f['levels'],area=f['area'],by=f['method'],ori=ori,gba=f['gba'],sta=status,note=note,links=links,osm=link,geo=lonlat,entries=entries_out,join=extra,fl=fl,check=flag,main=best,vs=[[k['tag'],k['c'],k['style']] for k in imgs],v=vn))
print('Counts',group,len(D),len(E),len(conn),sum(bool(p['entries']) for p in places),sum(p['check'] for p in places))
table('逐栋记录','内部编号|名称|片区|范围|建模类别|别名或邻近服务点|西侧X|北侧Z|东侧X|南侧Z|中心X|中心Z|平面面积约㎡|模型层数|模型高约米|原图层数或高度|遥感估高米|高度或处理方法|资料|建模情况|登记入口点|楼间及内院接点|各层站立Y|普通楼分层检查|推荐视角传送命令|说明|地图原记录|经度|纬度',D)
table('入口清单','内部编号|名称|本楼点序|门口X|站立Y|门口Z|朝外方向|开口形式|设计宽度格|依据|位置性质|内外净空|门前视角传送命令|本地游戏画面',E)
table('相连通道','内部编号|名称|X|站立Y|Z|朝外方向|设计宽度格|资料或估计',conn)
from overlay_records import record
record(places)
dump('work/ledger.json',places)
qrooms=read('data/rooms');qdoors=read('work/qzdoors')
def areaof(n):
 if n.startswith('LG'):return 'LG 教学区'
 if n in ('G331C','G347','G318','G278','G196','G197'):return 'G 层公共空间'
 return '厚德斋'
table('水磨房间','房号|分区|标示名称|英文名称|区域|门外X|站立Y|门外Z|对应门数|游戏指令|备注',[[n,areaof(n),*LG_NAMES.get(n,['','','']),*c[1:4],sum(q[0]==n for q in qdoors),'/function qinghua:room/'+n.lower(),'平面图房间标示为 G052，图例处另写 G053' if n=='G052' else '']for n,c in sorted(qrooms.items())])
table('水磨门口','房号|分区|标示名称|英文名称|区域|门外X|站立Y|门外Z|朝向',[[nm,areaof(nm),*LG_NAMES.get(nm,['','','']),x,h+64,z,cd[face]] for nm,x,z,h,face in qdoors])
trips=[]
for key,vals in reach.items():
 if not key.endswith('walk'):continue
 for nm,path in vals.items():
    if not path:continue
    cv=lambda xyz:' '.join(str(a+(64 if j==1 else 0)) for j,a in enumerate(xyz))
    trips.append([key[:-4],nm,cv(path['start']),cv(path['end']),path['steps'],path['length'],' → '.join(cv(p) for p in path['nodes'])])
table('步行路线','区域|目的地|起点XYZ|终点XYZ|相邻格移动数|参考路径长度米|转折点XYZ',trips)
print('Walking',len(trips),len(qrooms),len(qdoors),len(set(r['id'] for r in rows)),len(fbyid))
html=Path('engine/ledger.html')
if html.exists():Path('catalog.html').write_text(html.read_text(encoding='utf-8-sig').replace('__DATABASE__',json.dumps(places,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')),encoding='utf8')
