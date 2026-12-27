"""V2 transport, native two-way lift signs and books, with dimensional checks for visited points."""
from pathlib import Path
import json,math,collections,numpy as np,re
from room_names import LG_NAMES
from visitor import book,button,writefile,sjson,routecmd
from walk import codes,cardinals
from collections import OrderedDict
from pocket import maps
dirs={'south':0,'north':180,'east':-90,'west':90}
def new_guide(path,meta,v,old):
 p=meta['palette'];floor,passable,door,steps=codes(p)
 v2=json.loads(Path('work/v2.json').read_text(encoding='utf8'))
 base=path/'datapacks/Qinghua';fn=base/'data/qinghua/function'
 def choose(x,y,z,yaw,pitch,r=5):
    best=1e10;anchor=None;d=math.radians(yaw)
    for u in range(x-r,x+r+1):
        for w in range(z-r,z+r+1):
            j=int(math.ceil(y))-49;col=v[j:j+5,w+1472,u+896]
            if len(col)<4 or not floor[col[0]] or not all(passable[col[1:3]]) or door[col[1]] or door[col[2]]:continue
            if p[col[0]].split('[')[0] in ('iron_block','bookshelf','gold_block','lily_pad','water'):continue
            loss=(x-u)**2+(z-w)**2+9*int(any(col[1:3]))
            if loss>best:continue
            for k in range(1,4):
                a=u-round(math.sin(d)*k);b=w+round(math.cos(d)*k)
                h=int(j+2-.6*math.tan(math.radians(pitch))*k)
                if not passable[v[h,b+1472,a+896]]:loss+=(4-k)*2.75
            if loss<best:anchor=[u,y,w,yaw,pitch];best=loss
    if not anchor:anchor=[x,y,z,yaw,pitch]
    return anchor
 extras={}
 for pp in v2['points']:
    name=pp['name']
    if name.startswith('茂源求真大道 '):
        if not name.endswith('307'):continue
        name='茂源求真大道'
    style=pp['section'];yaw=pp['a'];x=pp['x'];z=pp['z'];y=pp['y'];pitch=pp['pitch']
    if name=='北体育馆':x=738;z=-653
    if name=='厚德斋门厅':z=-293;y=58
    if name=='水磨园区入口':name='求真书院正门'
    if name=='澜园 · 街面':x,z,yaw=81,277,108
    if name=='西馆内院门':x,z,yaw=-11,-447,106
    if name=='乒乓球馆':x,z,yaw=739,-704,-90
    if name=='求真书院正门':x,z,yaw=-589,-402,75
    if name=='至真大道':x,z=-661,-405
    if name=='C 楼院内':x=370
    if name=='北馆正门':x,z=-15,-546
    if name=='楼梯 A':x,z=-661,-383
    if name=='澜园 · 二层':yaw=180
    if name=='西馆二层大厅':yaw=180
    if name=='西馆通往北馆':x,z=-35,-471
    if name.startswith('LG') and '教室' in name:continue
    extras[name]=[name,*choose(x,y,z,yaw,pitch)]
 more=[
 ('水磨园区',[('求真书院正门'),('知言楼前'),('至真大道'),('楼梯 A'),('至美大道'),('茂源求真大道')]),
 ('图书馆西馆',['西馆内院门','总馆内院','西馆通往北馆','西馆露天内庭','西馆二层大厅']),
 ('北馆与老馆',['北馆正门','北馆服务大厅','北馆下沉书店','北馆通往西馆','老馆入口','老馆阅览室']),
 ('照澜院',['澜园 · 街面','澜园 · 二层','澜园 · 三层','社区购物中心','照澜院商业街']),
 ('水磨研讨区',['厚德斋门厅','宁静斋 G318','至正斋 G347','致远斋','求真工作室','明志斋 G278']),
 ('水磨公共空间',['求真讲堂','汇贤斋','嘉乐斋餐厅','和乐斋西餐厅']),
 ('水磨楼群一',['至正楼','中和楼','格物楼','致知楼','至真楼','至诚楼']),
 ('水磨楼群二',['知言楼','知远楼','立德楼','立言楼','立功楼']),
 ('北体育馆',['北体育馆','地下冰场','网球馆二层','乒乓球馆','壁球馆','攀岩墙']),
 ('生活服务',['C 楼院内','注册中心','清西长廊','闻馨园','融园食堂'])]
 selected={a for k,ls in more for a in ls}
 res=[[g,[extras[t] for t in ls if t in extras]] for g,ls in more]
 other=[v for k,v in extras.items() if k not in selected and k!='冰球看台']
 for i in range(0,len(other),6):res.append(['餐饮与生活 '+str(i//6+1),other[i:i+6]])
 def page(t,them):
    a=['',{'text':t+'\\n\\n'.replace('\\n','\n'),'bold':True,'color':'dark_purple'}]
    for pt in them:
        nm=pt[0].replace('餐厅 · 堂食','内景').replace(' · ','·').replace('清华园社区购物中心','购物中心')
        a.append(button('› '+nm[:10]+'\n\n',routecmd(pt)))
    return a
 q=json.loads(Path('work/qzdoors.json').read_text(encoding='utf8'))
 rooms={}
 for name,x,z,h,face in q:
    if name in rooms or not re.fullmatch(r'(LG|G)\d\d\d[C]?',name):continue
    dx,dz=cardinals[face];yaw=dirs[face]+180
    pt=[name,x,h+64,z,yaw if yaw<=180 else yaw-360,0]
    rooms[name]=pt
    writefile(fn/('room/'+name.lower()+'.mcfunction'),routecmd(pt)[1:])
 sample=['LG001','LG014','LG032','G025','G095','G153']
 res.insert(6,['课室与研讨间',[rooms[t] for t in sample]])
 for title,points in old:
    a=[]
    for s in points:
        if s[0] in ('北体育馆','逸夫馆','李文正馆','老图书馆'):continue
        a.append([s[0],*choose(*s[1:])])
    if a:res.append([title,a])
 for k in ['LG001','LG014','LG032','G025','G095','G113','G144','G146','G153','G347','G318','G278','G196','G197']:
    if k not in rooms:print('Check suggested room:',k)
 Path('data/routes.json').write_text(json.dumps(res,ensure_ascii=False),encoding='utf8')
 Path('data/rooms.json').write_text(json.dumps(rooms,ensure_ascii=False),encoding='utf8')
 writefile(base/'pack.mcmeta',sjson({'pack':{'pack_format':48,'description':'清华园 · Tsinghua University'}}))
 writefile(base/'data/minecraft/tags/function/tick.json','{"values":["qinghua:tick"]}')
 for n,t in [('west','西馆内院门'),('north','北馆正门'),('qz','求真书院正门'),('lan','澜园 · 街面'),('lg','茂源求真大道'),('rink','地下冰场'),('houde','厚德斋门厅'),('gym','北体育馆')]:
    writefile(fn/(n+'.mcfunction'),routecmd(extras[t])[1:])
 writefile(fn/'home.mcfunction','tp @s 0.5 64 16.5 180 -11')
 writefile(fn/'welcome.mcfunction','''tag @s add qh_v2
function qinghua:home
function qinghua:guide
title @s times 6 65 15
title @s subtitle {"text":"从二校门出发，右键导览书选择地点","color":"white"}
title @s title {"text":"清 华 园","color":"light_purple"}''')
 pages=[['',{'text':'清华园  ·  导览\n\n','color':'dark_purple','bold':True},button('西馆内院门  ','/function qinghua:west'),button('北馆\n\n','/function qinghua:north'),button('求真书院  ','/function qinghua:qz'),button('厚德斋\n\n','/function qinghua:houde'),button('澜园  ','/function qinghua:lan'),button('北体冰场\n\n','/function qinghua:rink'),button('领取水磨房号簿\n\n','/function qinghua:rooms'),button('二校门','/function qinghua:home')]]
 pages.append(['',{'text':'园内导航\n\n','color':'dark_purple','bold':True},button('领取教室簿\n\n','/function qinghua:classrooms'),button('领取电梯目录\n\n','/function qinghua:lifts'),button('领取附近详图\n\n','/function qinghua:localmap'),button('领取全园图\n\n','/function qinghua:overview'),'双击空格切换飞行。'])
 for num,(title,pts) in enumerate(res):pages.append(page(str(num+1).zfill(2)+'  '+title,pts))
 pages.append(['',{'text':'校园时光\n\n','bold':True,'color':'dark_purple'},button('晨光  ','/time set 800'),button('正午\n\n','/time set 6000'),button('夕照  ','/time set 11500'),button('夜色\n\n','/time set 14500'),button('日夜交替\n\n','/gamerule doDaylightCycle true'),button('固定时间\n\n','/gamerule doDaylightCycle false'),button('返回西馆','/function qinghua:west')])
 pages.append(['',{'text':'资料说明\n\n','color':'dark_purple','bold':True},'© OpenStreetMap\ncontributors · ODbL\nGBA · Meta / WRI\n清华大学图书馆\n求真书院学生指引\n\n楼高、室内与门位\n含推估，仅供游戏。'])
 writefile(fn/'guide.mcfunction',book(pages)+'''\nfunction qinghua:overview
give @s minecraft:compass[minecraft:lodestone_tracker={target:{dimension:"minecraft:overworld",pos:[I;0,63,0]},tracked:0b},minecraft:custom_name='{"text":"指向二校门","italic":false}'] 1''')
 roompages=[['',{'text':'求真书院 · 水磨\n\n','bold':True,'color':'dark_purple'},button('园区正门\n\n','/function qinghua:qz'),button('厚德斋 G 层\n\n','/function qinghua:houde'),button('LG 教学区\n\n','/function qinghua:lg'),'翻页按房号传送。\n只列图上可辨的房号。']]
 for group,vals in [('G 层',[r for r in sorted(rooms) if r.startswith('G')]),('教学区',[r for r in sorted(rooms) if r.startswith('LG')])]:
    stride=6 if group=='教学区' else 8
    for j in range(0,len(vals),stride):
        pg=['',{'text':group+' · 水磨\n\n','bold':True,'color':'dark_purple'}]
        for i,k in enumerate(vals[j:j+stride]):
            text=k+' '+LG_NAMES[k][0]+'\n\n' if k in LG_NAMES else k+('   ' if i%2==0 else '\n\n')
            pg.append(button(text,'/function qinghua:room/'+k.lower()))
        roompages.append(pg)
 writefile(fn/'rooms.mcfunction',book(roompages).replace('title:"清华园导览"','title:"水磨房号簿"'))
 # Each lift has a gold call pad. The chat menu is emitted only on stepping onto it.
 tick=['execute as @a[tag=!qh_v2] at @s run function qinghua:welcome',
 'execute as @a[tag=qh_car] at @s unless block ~ ~-1 ~ minecraft:gold_block run tag @s remove qh_car',
 'execute as @a[tag=!qh_car] at @s if block ~ ~-1 ~ minecraft:gold_block run function qinghua:call']
 writefile(fn/'tick.mcfunction','\n'.join(tick))
 calls=['tag @s add qh_car'];done=set()
 for x,z,hs,face in v2['elevators']:
    if (x,z) in done:continue
    done.add((x,z))
    line=['',{'text':'电梯 · 选择楼层   ','color':'gold'}]
    for h in hs:
        if p[v[h+15,z+1472,x+896]]!='gold_block':continue
        label='LG1' if x in (354,385,417) and h==-5 else 'F0' if x==509 and h==-5 else 'LG' if x<-590 and h==-12 else 'G' if (x<-590 and h==-6) or (x==-2 and h==-5) else 'B2' if h==-14 else 'B1' if h<0 else 'F'+str(hs.index(h)-hs.index(0)+1)
        line.append(button('['+label+']  ',f'/tp @s {x+.5} {h+64} {z+.5} {dirs[face]} 0'))
    cmd=f'execute if entity @s[x={x},y={min(hs)+63},z={z},dx=0,dy={max(hs)-min(hs)+3},dz=0] run tellraw @s '
    calls.append(cmd+sjson(line))
 writefile(fn/'call.mcfunction','\n'.join(calls))
 from lift_register import make as liftbook
 liftbook(path,meta,v)
 from class_visit import integrate
 integrate(fn)
 maps(path,meta,v)
 print('Guide stops',sum(len(v) for k,v in res),'rooms',len(rooms),'lifts',len(done),'pages',len(pages),len(roompages))
