"""Visitor routes and native 1.21.1 map data."""
import json,math
from pathlib import Path
import numpy as np
import nbtlib as n
from PIL import Image,ImageFont,ImageDraw
# Each entry is a viewing point, with a deliberate bearing toward the landmark.
routes=[
('清华旧园',[
('二校门',0,16,180,-12),('日晷',18,-111,180,3),('大礼堂',13,-247,180,-14),('清华学堂',42,-117,-138,-10),('科学馆',-3,-207,90,-10),('同方部',56,-183,-90,-8)]),
('水木清华',[
('工字厅',-110,-140,180,-9),('水木清华',-110,-284,0,-7),('古月堂',-201,-145,180,-8),('闻亭',-37,-298,180,-12),('自清亭',-81,-264,-130,-8),('情人坡',168,-483,147,-6)]),
('近春园',[
('白石拱桥',-444,-192,-66,-5),('荒岛',-386,-151,-40,-1),('临漪榭',-404,-51,143,-4),('零零阁',-417,-34,0,-10),('西湖游泳池',-405,65,180,6),('西校门',-748,91,90,-5)]),
('东区中轴',[
('中央主楼',694,64,180,-10),('主楼台阶',694,-23,180,-11),('东南门',692,579,180,-6),('新清华学堂',381,-51,-90,-17),('艺术博物馆',908,-9,180,-14),('美术学院',879,133,0,-12)]),
('图书与科学',[
('老图书馆',95,-334,180,-11),('逸夫馆',-33,-376,180,-19),('李文正馆',29,-505,90,-11),('凯风楼',354,-303,180,-13),('清华天文台',-414,-379,131,-21),('理科楼',-393,-507,0,-14)]),
('教学科研',[
('一教',0,-55,90,-14),('六教',480,-125,180,-18),('李兆基科技大楼',441,540,180,-18),('FIT 楼',595,540,180,-16),('法律图书馆',376,251,180,-15),('建筑馆',776,247,180,-18)]),
('运动与看台',[
('西体育馆',-194,-459,90,-10),('西大操场',-132,-397,160,-2),('东大操场',668,-424,-160,-2),('综合体育馆',692,-262,-175,-16),('游泳馆',597,-652,180,-14),('北体育馆',726,-655,180,-13)]),
('紫荆生活区',[
('紫荆操场',489,-917,162,-3),('紫荆公寓',462,-1074,158,-22),('W 楼',485,-1227,180,-12),('学生服务中心',411,-974,90,-12),('紫荆雕塑园',695,-922,180,2),('苏世民书院',537,-715,90,-11)]),
('南北校门',[
('南门',348,703,0,-8),('西南门',-297,830,90,-5),('西北门',-478,-552,140,-7),('北门',-121,-1031,180,-6),('东北门',962,-882,-86,-6),('东三门',1046,-249,-90,-6)])]
def clear_for_tour(special):
 for _,spots in routes:
    for name,x,z,yaw,pitch in spots:
        for i in range(12):
            k=2+i//5;xx=round(x-math.sin(math.radians(yaw))*i)+896;zz=round(z+math.cos(math.radians(yaw))*i)+1472
            special[zz-k:zz+k+1,xx-k:xx+k+1]=1
def actualpoints(meta,vol):
 p=meta['palette'];seen=[]
 for district,spots in routes:
    choices=[]
    for title,x,z,yaw,pitch in spots:
        best=None
        for dx in range(-6,7):
            for dz in range(-6,7):
                col=vol[:,z+dz+1472,x+dx+896]
                if col[15]==0 and col[16]==0:continue
                for i in range(15,21):
                    if col[i] and not any(col[i+1:i+5]) and 'water' not in p[col[i]] and 'leaves' not in p[col[i]] and not any(s in p[col[i]] for s in ('wall','fence','grass[','pillar','iron_bars','tulip','lantern','log','carpet','chain','door','potted','lily_pad','flower','petal','fern','bush','short_grass','slab','stairs')):
                        cost=float(dx*dx+dz*dz+1.8*(i-15))
                        if best is None or cost<best[0]:best=(cost,x+dx,64+i-15,z+dz)
                        break
        if best:_,xx,h,zz=best
        else:xx=x;zz=z;h=49+max(np.nonzero(vol[:,z+1472,x+896])[0])
        choices.append([title,xx,int(h),zz,yaw,pitch])
    seen.append([district,choices])
 # Interior floor coordinates are picked by hand, so a high ceiling won't be treated as a rooftop.
 indoor=[['礼堂观众席',13,68,-299,180,2],['主楼门厅',694,67,-48,180,-11],['凯风楼中庭',354,64,-335,180,-38],['一教教室',-29,64,-58,180,1],['紫荆宿舍',429,64,-1106,180,7],['游泳馆内',571,64,-700,-110,6]]
 seen.append(['室内参观',indoor])
 extra=[['体育馆看台',699,77,-318,180,18],['艺术馆柱廊',901,64,-36,-94,-8],['主楼屋顶',694,103.5,-40,0,22],['向北远眺',694,103.5,-63,180,21],['新学堂剧场',434,69,-51,-90,-10],['紫荆八号楼',474,64,-1102,90,1]]
 seen.append(['更多视角',extra])
 return seen
def sjson(t):return json.dumps(t,ensure_ascii=False,separators=(',',':'))
def book(pages):
 data=[]
 for page in pages:
    j=sjson(page)
    if len(j)>1024:raise ValueError('Guide page is too long')
    data.append("'"+j.replace('\\','\\\\').replace("'","\\'")+"'")
 return 'give @s minecraft:written_book[minecraft:written_book_content={title:"清华园导览",author:"清华园 · 1∶1",generation:0,pages:['+','.join(data)+']}] 1'
def writefile(path,data):
 path.parent.mkdir(exist_ok=True,parents=True)
 path.write_text(data+'\n',encoding='utf8')
def routecmd(info):
 title,x,h,z,yaw,pitch=info
 return f'/tp @s {x+.5:g} {h} {z+.5:g} {yaw} {pitch}'
def button(s,cmd):
 return {'text':s,'color':'dark_aqua','clickEvent':{'action':'run_command','value':cmd}}
def create_guide(path,meta,vol):
 from visit2 import new_guide
 new_guide(path,meta,vol,actualpoints(meta,vol))
