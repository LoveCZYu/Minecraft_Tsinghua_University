"""Footprint-sensitive facades, floors, circulation and fitted interiors."""
from blocks import *
import catalog as C
import refectory as food
from fine import floors,entries,seat,obj
import land as L
import re
from dataclasses import dataclass
geo=L.geo
# facade, band / trim, roof, glazing, flooring, plinth, repeating bay
styles={
'老红砖':('bricks','smooth_sandstone','deepslate_tiles','light_gray_stained_glass','oak_planks','andesite',4),
'红瓦':('bricks','smooth_sandstone','brick','gray_stained_glass','birch_planks','stone_bricks',4),
'灰砖':('stone_bricks','smooth_sandstone','polished_blackstone_bricks','light_gray_stained_glass','spruce_planks','polished_andesite',4),
'院落':('light_gray_terracotta','dark_oak_wood','deepslate_tiles','brown_stained_glass','spruce_planks','stone_bricks',3),
'紫荆':('white_concrete','light_gray_concrete','deepslate_tiles','light_blue_stained_glass','birch_planks','gray_concrete',4),
'留学生':('white_terracotta','white_concrete','deepslate_tiles','gray_stained_glass','birch_planks','light_gray_concrete',4),
'宿舍':('bricks','white_terracotta','brick','light_gray_stained_glass','oak_planks','stone_bricks',4),
'公寓':('white_terracotta','smooth_sandstone','brick','light_blue_stained_glass','birch_planks','andesite',4),
'家属楼':('light_gray_terracotta','smooth_stone','stone_bricks','gray_stained_glass','birch_planks','polished_andesite',4),
'家属红楼':('bricks','smooth_sandstone','brick','light_gray_stained_glass','oak_planks','andesite',4),
'实验楼':('white_terracotta','smooth_stone','smooth_stone','cyan_stained_glass','polished_diorite','polished_andesite',4),
'教学楼':('smooth_sandstone','polished_granite','stone_bricks','light_blue_stained_glass','birch_planks','andesite',5),
'主楼':('white_terracotta','smooth_sandstone','smooth_stone','light_gray_stained_glass','polished_diorite','polished_granite',4),
'图书馆':('bricks','smooth_sandstone','deepslate_tiles','gray_stained_glass','oak_planks','polished_granite',5),
'红砖现代':('bricks','light_gray_terracotta','stone_bricks','gray_stained_glass','polished_diorite','polished_granite',5),
'玻璃':('light_gray_concrete','smooth_quartz','smooth_stone','light_blue_stained_glass','smooth_stone','gray_concrete',6),
'经管':('white_terracotta','white_concrete','smooth_stone','cyan_stained_glass','polished_diorite','polished_granite',5),
'美院':('polished_granite','smooth_sandstone','smooth_stone','light_blue_stained_glass','smooth_stone','granite',5),
'新馆':('bricks','smooth_quartz','stone_bricks','black_stained_glass','oak_planks','polished_andesite',5),
'底商':('white_concrete','brown_terracotta','stone_bricks','light_blue_stained_glass','smooth_stone','polished_andesite',4),
'厂房':('light_gray_concrete','polished_andesite','stone_bricks','gray_stained_glass','smooth_stone','stone_bricks',6),
'灰楼':('light_gray_concrete','smooth_stone','polished_deepslate','cyan_stained_glass','smooth_stone','gray_concrete',4),
'食堂':('smooth_sandstone','bricks','stone_bricks','light_blue_stained_glass','polished_diorite','polished_granite',5),
'体育':('white_concrete','gray_concrete','smooth_stone','cyan_stained_glass','birch_planks','andesite',6),
'四合院':('stone_bricks','dark_oak_planks','deepslate_tiles','light_gray_stained_glass','spruce_planks','polished_andesite',4),
'平房':('andesite','spruce_planks','stone_bricks','glass','spruce_planks','stone_bricks',4)}
# Heights here are design approximations where a tagged storey count is not available.
custom={'大礼堂','中央主楼','清华学堂','工字厅','临漪榭','零零阁','清华天文台','综合体育馆','陈明游泳馆','北体育馆','气膜体育馆','新清华学堂','清华大学艺术博物馆','鸣鼓亭','西体育馆','古月堂'}
ignore={1341534350,1341534349}
spec={
'科学馆':('老红砖',3,4.2),'同方部':('老红砖',1,8),'生物学馆':('老红砖',3,5),
'清华学堂':('老红砖',2,5),'老馆':('图书馆',3,5),'逸夫馆':('图书馆',5,4),'李文正馆':('图书馆',5,4),
'明斋':('老红砖',3,4),'新斋':('老红砖',3,4),'平斋':('老红砖',2,4),'善斋':('老红砖',2,4),'强斋':('老红砖',2,4),'静斋':('老红砖',3,4),'全斋':('老红砖',3,4),'英士楼':('实验楼',9,3.95),'伟清楼':('灰楼',9,3.95),
'化学馆':('老红砖',3,5),'生命科学馆':('老红砖',3,4),'理科楼':('红砖现代',5,4),
'西主楼':('主楼',4,4.3),'东主楼':('主楼',4,4.3),'东配楼':('主楼',4,4.2),'西配楼':('主楼',4,4.2),
'东阶梯教室':('主楼',1,9),'西阶梯教室':('老红砖',1,8),
'第一教学楼':('红瓦',3,4.4),'第二教学楼':('红瓦',2,5.25),'第三教学楼一、二段':('教学楼',4,4.2),'第三教学楼三段':('教学楼',3,4.2),'第四教学楼':('教学楼',4,4.2),'第五教学楼':('红砖现代',5,4.2),'第六教学楼A区':('红砖现代',5,4.4),'第六教学楼B区':('红砖现代',5,4.4),'第六教学楼C区':('玻璃',4,4.4),
'文西楼':('灰砖',3,4),'文北楼':('红瓦',3,4),'文南楼':('红瓦',3,4),'旧土木馆':('老红砖',2,4.5),'旧水利馆':('老红砖',3,4.5),'旧经管报告厅':('红砖现代',1,7),'新水利馆':('红砖现代',4,4.0),'机械工程馆':('老红砖',2,5),'动振小楼':('老红砖',2,4),
'工物馆':('红砖现代',4,4),'校史馆':('新馆',3,5),'苏世民书院':('灰砖',5,4),'建筑馆':('红砖现代',5,4),'建筑馆新馆':('玻璃',5,4.5),'建筑馆报告厅':('玻璃',1,8),'美术学院大楼':('美院',5,4.5),'蒙民伟音乐厅':('新馆',3,7),'学生文化活动中心':('红砖现代',3,5),
'紫荆园餐厅':('食堂',3,5),'桃李园餐厅':('食堂',3,5),'观畴园餐厅':('食堂',3,5),'听涛园餐厅':('食堂',2,5),'清芬园餐厅':('食堂',3,5),'C楼 - 学生服务中心':('玻璃',4,4.2),
'经济管理学院':('经管',6,4.5),'清华大学经济管理学院':('经管',6,4.5),'法律图书馆':('玻璃',6,4),'人文社科图书馆':('图书馆',5,4.2),'明理楼':('红砖现代',5,4),'公共管理学院':('经管',5,4),'清华大学医院':('实验楼',4,4),'建筑设计中心':('玻璃',6,4),
'李兆基科技大楼':('玻璃',6,4.7),'FIT楼':('玻璃',6,4.3),'刘卿楼':('灰楼',11,4.1),'信息科学技术大楼':('玻璃',6,4.3),'蒙民伟科技大楼':('灰楼',11,4.1),'电子工程馆':('红砖现代',8,4.3),'郑裕彤医学楼':('经管',6,4.5),'医学科学楼':('实验楼',6,4.5),'清华大学物理楼':('红砖现代',4,4.5),'百川楼':('灰楼',5,4.2),'档案馆':('红砖现代',4,4.5),'近春园宾馆':('灰砖',3,4),'近春园西楼':('灰砖',3,4),'丙所':('老红砖',1,5),'甲所餐厅':('老红砖',1,5),'研究生招生办公室':('灰砖',2,4),'本科招生办公室':('灰砖',2,4),
'新土木馆':('实验楼',6,4.2),'技术科学楼':('灰楼',7,4.2),'纳米科技楼':('实验楼',6,4.5),'环境节能楼':('实验楼',6,4.5),'清华附中体育馆':('体育',2,7),'篮球馆':('体育',1,11),
'清华大学出版社':('红砖现代',6,4),'西南联合大学纪念碑':('四合院',1,4),'自强科技楼2号楼':('玻璃',6,4.4),'自强科技楼3号楼':('玻璃',6,4.4),'自强科技楼5号楼':('玻璃',6,4.4)}
void={'体育','食堂','图书馆'}
resstyles={'紫荆','留学生','宿舍','公寓','家属楼','家属红楼'}
historical={'老红砖','灰砖','红瓦','院落','四合院','平房'}
pitches={'老红砖','灰砖','红瓦','院落','四合院','平房','宿舍','家属红楼','紫荆','留学生','图书馆','公寓'}
glassys={'玻璃','经管','美院','新馆','灰楼','食堂','体育'}
def classify(f):
 n=norm(f.name); x,z=f.xy;typ=f['building'];a=f.g.area
 if n in spec:return spec[n]
 if f.id==1190946803:return '实验楼',8,4.1
 if f.id in [162966746,162966747]:return '公寓',13 if f.id==162966746 else 12,3.15
 if f.id in [83689879,83689880,83689881]:return '红砖现代',5,4.35
 if n=='液晶大楼':return '灰楼',6,4
 if n=='学研大厦':return '玻璃',8,4.1
 if n=='同方大厦':return '灰楼',8,4.1
 if '紫荆学生公寓' in n:
    i=int(re.search(r'\d+',n)[0]);return ('紫荆',7,3.2) if i<=13 else ('紫荆',15,3.35) if i<=17 else ('留学生',11,3.25)
 if typ=='grandstand' or f.id in (80716194,84832395):return ('体育',1,9)
 if typ=='roof':return ('厂房',1,5)
 if -240<x<-53 and -260<z<-142:return ('院落',1,4)
 if typ in ('bungalow','house') or (a<280 and (x<100 and 80<z<375 or -143<x<140 and 365<z<740)):return ('四合院' if a>72 else '平房',1,4)
 if '餐厅' in n or '食堂' in f.name:return ('食堂',2 if a>850 else 1,5)
 if '公寓' in n and '蓝旗营' not in n:return ('公寓',6,3.15)
 if typ=='dormitory' or re.fullmatch('[0-9-]+号?楼(东|西|北楼)?',n) and -940<z<-380 and x>-20:return ('宿舍',6 if x>380 or z<-740 else 4,3.3)
 if typ in ('residential','apartments') or '蓝旗营' in n:
    if a<160:return '平房',1,4
    if n.startswith('高') or '蓝旗营' in n:return '公寓',12 if '蓝' not in n else 9,3.2
    if x<0 and 325<z<560 and n=='':return ('四合院',1 if a<350 else 2,4)
    return ('家属红楼' if (z>110 and (z<385 and x<-250 or z>620 and x<200)) else '家属楼',6 if z<0 or x>0 else 5,3.1)
 if a<65 or '亭' in n or '站' in n and a<240:return '底商',1,4
 if typ in ('commercial','retail','service') or '超市' in n or '商业' in n:return ('底商',1 if a<400 else 2,4.3)
 if typ in ('school','kindergarten') or '附中' in n:return ('教学楼' if z<0 else '红瓦',4 if a>610 else 2,4)
 if '大厦' in n or '科技大厦' in n or z>564 and x>350 and a>1350:return ('玻璃' if f.id%2==0 else '灰楼',min(18,9+f.id%7),4.1)
 if '实验室' in n or typ in ('warehouse','industrial') or '厂' in n or '库' in n or ('实验' in n and a<850):return ('厂房',1 if a<1300 else 2,6)
 if '学院' in n or '科研' in n or '科技' in n or '大楼' in n:return ('经管' if z>80 else '玻璃',6,4.5)
 if a<250:return ('平房' if x<30 else '底商',1,4)
 if -500<x<190 and -470<z<115:return ('老红砖',3 if a>610 else 2,4)
 if x<-140 and z>180 and a<480:return ('四合院',1,4)
 if typ=='office' or x>800:return ('实验楼' if a>1200 else '灰楼',5 if a>1050 else 3,4)
 return (['教学楼','实验楼','红砖现代','灰楼'][f.id%4],(2 if a<470 else 4 if a<2000 else 5),4.1)
gba=json.loads(Path('data/height_all.json').read_text(encoding='utf8'))
adjusted=set()
def elevation(f):
 style,n,step=classify(f)
 raw=gba.get(str(f.id))
 # Estimates are often low, particularly over small/tall buildings. Limit their influence.
 if raw and not f['building:levels'] and not f['height'] and norm(f.name) not in spec and f.name not in custom and '紫荆学生公寓' not in f.name and f.id not in [162966746,162966747,1190946803,83689879,83689880,83689881]:
    before=n
    if style in ('教学楼','实验楼','灰楼','玻璃','红砖现代','经管','底商') and f.g.area>=150:
        mult=1.15 if raw>=22 else 1.27
        sd=max(1,round(raw*mult/step))
        spread=4 if n>=9 else 2 if n>=3 else 1
        n=max(1,max(n-spread,min(sd,n+spread)))
    elif style in ('宿舍','家属楼','公寓','家属红楼') and raw>=4 and raw<18:
        sd=max(2,round(raw/2.25))
        n=max(n-1,min(sd,n+1))
    if n!=before:adjusted.add(f.id)
 style,n,step=C.describe(f,style,n,step)
 if f['building:levels'].isdigit():n=int(f['building:levels'])
 if f['height'] and f['height'].isdigit():step=max(3,int(f['height'])/n)
 if C.num(f)==354:n,step=4,4.0
 floors[f.id]=[round(i*step) for i in range(n+1)]
 return style,n,floors[f.id]
def feature_dir(f):
 x,z=f.xy;name=norm(f.name)
 if name in ('科学馆','第二教学楼','第一教学楼','西主楼','西配楼','苏世民书院','紫荆园餐厅','同方部','人文社科图书馆'):return east if name!='同方部' else west
 if name in ('东主楼','东配楼','文西楼','美术学院大楼','C楼 - 学生服务中心'):return west if not name.startswith('C') else east
 if name in ('本科招生办公室','研究生招生办公室'):return east if x<0 else west
 if name in ('老馆','逸夫馆','李文正馆','工物馆','生物学馆','机械工程馆'):return south
 if -206<x<-68 and -260<z<-149:return south
 return south if f.bounds[2]-f.bounds[0]>=f.bounds[3]-f.bounds[1] else (east if x<0 else west)
def roof(m,x0,z0,h,style,t,f):
 piece=V[:,z0+Z0:z0+Z0+m.shape[0],x0+X0:x0+X0+m.shape[1]]
 edge=m-inner(m); rim=outer(m)-m
 # Avoid inflating small courtyards by an entire metre at either eave.
 if f.g.area<650:rim[:]=0
 kind=C.roofkind(f,style)
 if kind=='flat':t='smooth_stone'
 if kind=='gray':t='stone_bricks'
 if kind=='red':t='brick'
 if kind in ('gray','red') or (kind=='auto' and style in pitches and f.name not in ('逸夫馆','李文正馆','人文社科图书馆（凯风楼）','法律图书馆')):
    pitch=2.15 if style not in ('紫荆','留学生','家属红楼','宿舍','公寓') else 3.4
    cap=6 if style in ('图书馆','老红砖') else 4 if style not in resstyles else 3
    if style in ('院落','四合院','平房'):cap=3
    rt={'brick':'bricks'}.get(t,t)
    stairs={'deepslate_tiles':'deepslate_tile','polished_blackstone_bricks':'polished_blackstone_brick','stone_bricks':'stone_brick'}.get(t,t)
    footprint=m.copy() if f.g.area<650 else outer(m)
    distance=cv2.distanceTransform(footprint,cv2.DIST_L2,5)
    oy,ox=np.nonzero(footprint);d=distance[oy,ox]
    # Terraced hipped roofs with half-block eaves, raised ridges and contrasting fascia.
    heights=(np.clip((d-.7)*2/pitch,0,2*cap)).astype('i')
    if style=='平房':heights=(heights*.75).astype('i')
    y=h+1+heights//2
    piece[Y0+h,oy,ox]=b('dark_oak_planks' if style in ('院落','四合院','平房') else styles[style][1])
    piece[Y0+y-1,oy,ox]=b(rt)
    piece[Y0+y,oy,ox]=np.where(heights%2,b(rt),b(slab(stairs)))
    # The save's custom models cover the sloping side of each roof while vanilla
    # is still able to show a conventional stair silhouette.
    shade='blackstone' if style in ('紫荆','留学生') and kind!='red' else 'red_nether_brick' if t=='brick' else 'mud_brick' if style in ('老红砖','图书馆') else 'polished_blackstone_brick'
    for ux,uz,face in [(0,-1,north),(0,1,south),(-1,0,west),(1,0,east)]:
        zi=(oy+uz).clip(0,m.shape[0]-1);xi=(ox+ux).clip(0,m.shape[1]-1)
        select=(distance[zi,xi]>d+.3)&(d<cap*pitch+.2)
        py=y[select];pz=oy[select];px=ox[select]
        piece[Y0+py,pz,px]=np.where(heights[select]%2,b(stair(shade,face,True)),b(stair(shade,face)))
    ridges=(distance==cv2.dilate(distance,np.ones((3,3),'u1')))&(distance>3)&(distance<cap*pitch+1)
    ry,rx=np.nonzero(ridges)
    rh=1+np.minimum(((distance[ry,rx]-.7)/pitch).astype('i'),cap)
    piece[Y0+h+rh,ry,rx]=b('polished_deepslate' if style in ('院落','紫荆','留学生') else rt)
    if style in ('院落','四合院'):
        # Ridge ends, lower timber cornice
        piece[Y0+h-1,rim>0]=b('dark_oak_slab[type=top]')
        end=(cv2.filter2D(footprint,-1,np.ones((3,3),'u1'))<=4)&(footprint>0)
        piece[Y0+h+1,end]=b('polished_deepslate')
        piece[Y0+h+2,end]=b('deepslate_tile_slab')
    if style in ('紫荆','留学生'):
        x1,z1,x2,z2=f.bounds
        gable=(edge>0)&((np.abs(np.indices(m.shape)[1]-3)<1)|(np.indices(m.shape)[1]>=m.shape[1]-4))
        piece[Y0+h+1:Y0+h+3,gable]=b('white_concrete')
        piece[Y0+h+3,gable]=b('deepslate_tile_slab')
    return int(y.max())
 # A raised service core, perimeter coping, ventilators and skylights.
 piece[Y0+h,m>0]=b(t)
 piece[Y0+h,edge>0]=b(styles[style][1])
 piece[Y0+h+1,edge>0]=b('smooth_stone_slab')
 if style in glassys or style in ('实验楼','红砖现代','主楼'):
    piece[Y0+h,rim>0]=b('smooth_stone_slab[type=top]')
 top=h+1
 if f.g.area>420:
    d=cv2.distanceTransform(m,cv2.DIST_C,3)
    j,i=np.unravel_index(np.argmax(d),d.shape);x=x0+i;z=z0+j
    if d[j,i]>=5:
        fill(x-3,h+1,z-2,x+3,h+3,z+2,'light_gray_concrete')
        flat(x-3,z-2,x+3,z+2,h+4,'smooth_stone_slab')
        flat(x-2,z+2,x+2,z+2,h+2,'gray_stained_glass')
        for k in (-2,2):put(x+k,h+4,z,'daylight_detector')
        top=h+4
    for j in range(9,m.shape[0]-4,17):
        for i in range(9,m.shape[1]-4,21):
            if d[j,i]<4 or piece[Y0+h+1,j,i]:continue
            x=x0+i;z=z0+j
            if style in ('玻璃','经管','新馆','美院') and (i+j)%2==0:
                flat(x-2,z-2,x+2,z+2,h+1,'light_blue_stained_glass')
                flat(x-2,z-1,x+2,z+1,h+2,'light_blue_stained_glass')
            elif (i+j)%3:
                flat(x-1,z-1,x+1,z,h+1,'iron_block')
                flat(x-1,z-1,x+1,z,h+2,'iron_trapdoor')
            else:
                flat(x-2,z,x+2,z+1,h+1,'daylight_detector')
            top=max(top,h+2)
 return top

def interiors(piece,m,d,levels,style,f,x0,z0):
 # Use medial corridors and lit landings. Classroom and apartment plans are schematic.
 outerwall=(d==1);inside=d>1
 zz,xx=np.indices(m.shape,dtype='i')
 home=style in resstyles
 library=style=='图书馆'
 canteen=style=='食堂'
 old=style in ('院落','四合院','平房')
 lab=style in ('实验楼','经管','玻璃','厂房','灰楼')
 w,h=m.shape[1],m.shape[0]
 longX=w>=h
 if not inside.any():return
 spanx=8 if home else 12
 spanz=8 if home else 12
 if home and longX:spanx=6 if style in ('紫荆','留学生') else 8
 if home and not longX:spanz=6 if style in ('紫荆','留学生') else 8
 if style=='底商':spanx=9
 if old:spanx=9;spanz=9
 inx=(xx-3)%spanx;inz=(zz-3)%spanz
 # Outer-facing rooms, openings into the central corridor at each bay.
 coremax=d.max()
 off=6 if home else 8
 if coremax<off+2:off=max(3,int(coremax)-2)
 g=cv2.GaussianBlur(d,(5,5),0)
 longwall=np.abs(cv2.Sobel(g,cv2.CV_32F,0,1))>np.abs(cv2.Sobel(g,cv2.CV_32F,1,0))
 core=(d>off)
 if home or (not canteen and not library and not old and style not in ('体育','底商','厂房')):
    partitions=((d==off)&np.where(longwall,~np.isin(inx,[2,3]),~np.isin(inz,[2,3]))) | ((d<off)&inside&np.where(longwall,inx==0,inz==0))
    # Additional openings keep corners accessible and straight.
    partitions&=~((d==off-1)&((xx+zz)%4==0))
    if coremax<5:partitions[:]=False
 else:partitions=np.zeros_like(inside)
 if f.g.area<185:partitions[:]=False
 if library or canteen:
    partitions|=(d>4)&(xx%11==0)&(zz%11==0)
 # Furniture is kept out of circulation paths and away from exterior doors.
 openmask=(d>=3)&(d<off)&~partitions
 if library or canteen or style in ('体育','底商','厂房'):openmask=(d>=3)&~partitions
 if old:openmask=(d>=3)&(d<=4)
 aisle=(xx%12<=1)|(zz%12<=1)
 if canteen or library:openmask&=~aisle
 furniture=[]
 def group(mask,material,y=1):
    a=np.nonzero(mask&openmask)
    if len(a[0]):furniture.append((a[0],a[1],b(material),y))
 if home:
    group((d==3)&np.where(longwall,inx==1,inz==1),'bookshelf')
    group((d==3)&np.where(longwall,inx==2,inz==2),obj('desk' if style in ('紫荆','宿舍') else 'computer'))
    group((d==3)&np.where(longwall,inx==1,inz==1),obj('nightstand'))
    group((d==4)&np.where(longwall,inx==2,inz==2),seat('gray',north))
    group((d==3)&np.where(longwall,inx>=spanx-2,inz>=spanz-2),obj('bed',east))
    group((d==4)&np.where(longwall,inx==spanx-1,inz==spanz-1),obj('nightstand'))
    group((d==3)&np.where(longwall,inx==0,inz==0),'bookshelf',2)
 elif library:
    shelves=(xx%4==0)&(zz%10>=3)&(d>=5)
    for dy in [1,2,3]:group(shelves,'bookshelf',dy)
    group((d==3)&(xx%4!=0),obj('study'))
    group((d==4)&(xx%4==2),seat('blue',north))
 elif canteen:
    group((zz%5==0)&(xx%6>=2),'smooth_quartz')
    group((zz%5==1)&(xx%6>=2),stair('warped' if f.id%2 else 'birch',south))
    group((zz%5==4)&(xx%6>=2),stair('birch',north))
    group((d==3)&(xx%3!=0),'polished_andesite')
    group((d==3)&(xx%3==1),'glass',2)
 elif old:
    group((d==3)&(xx%5==1),seat('oak',east))
    group((d==3)&(xx%5==2),obj('study',west))
    group((d==3)&(xx%5==3),seat('oak',west))
 elif style=='体育':
    group((d==3)&(xx%6!=0),stair('birch',north))
 elif lab:
    group((zz%4==1)&(xx%6>1),obj('lab' if style in ('实验楼','厂房') else 'desk'))
    group((zz%4==1)&(xx%6==2),obj('computer'))
    group((zz%4==1)&(xx%6==3),obj('service' if style=='灰楼' else 'desk'))
    group((zz%4==2)&(xx%6==2),seat('gray',north))
    group((xx%7==0)&(zz%4==0)&(d==3),'bookshelf')
 elif style=='底商':
    group((xx%4==1)&(zz%6>2),'bookshelf')
    group((xx%4==1)&(zz%6>2),'oak_slab',2)
 else:
    group((zz%3==1)&(xx%5>=2),obj('desk'))
    group((zz%3==2)&(xx%5>=2),seat('oak',north))
    group((zz%3==1)&(xx%5==3)&(zz%6==1),obj('computer') if style in ('红砖现代','红砖') else obj('desk'))
    group((d==3)&(xx%6==0)&(zz%4==0),'bookshelf')
 # Atrium balustrades, patterned floor and inset ceiling light grid.
 lit=inside&(((xx+1)%6==0)&((zz+1)%6==0))
 if coremax<4:lit=inside&(xx%4==0)&(zz%4==0)
 floorid=b(styles[style][4])
 corridor=(d==off+1)&(xx%3!=0)
 pillar=(d>off+1)&(xx%10==2)&(zz%10==2)
 for k,(h1,h2) in enumerate(zip(levels,levels[1:])):
    lo=h1+Y0;hi=h2+Y0
    piece[lo,inside]=floorid
    piece[lo,corridor]=b('spruce_planks' if floorid in [b('oak_planks'),b('birch_planks')] else 'polished_andesite')
    piece[lo+1:hi,partitions]=b('smooth_sandstone' if home or old else 'white_terracotta')
    piece[lo+1:hi,pillar]=b('quartz_pillar' if not old else 'spruce_log')
    if not home and not library and h2-h1>=4:
        piece[lo+2,partitions&(((xx+zz)%5)<2)]=b('light_gray_stained_glass')
    if h2-h1>=4 and not home and not library and not canteen and not lab:
        piece[lo+2:hi,partitions&((zz-3)%spanz==0)&(inx>3)&(inx<spanx-2)]=b('green_terracotta')
    for zi,xi,material,dy in furniture:
        if dy<h2-h1:piece[lo+dy,zi,xi]=material
    if h2-h1>5:
        ll=lit&~partitions
        piece[hi-1,ll]=b('lantern[hanging=true]')
    else:piece[hi,lit]=b('sea_lantern')
    if k>0:piece[lo,lit]=b('sea_lantern')
    if k==len(levels)-2 and h2-h1<=5:
        piece[hi,lit]=b('sea_lantern')
 if len(levels)>2:
    # Locate real flights inside the widest runs of each connected wing.
    run=max(np.diff(levels))
    avail=cv2.erode((inside>0).astype('u1'),np.ones((6,run+4) if longX else (run+4,6),'u1'))
    need=1+int(f.g.area>2200)+int(f.g.area>4600)
    if not avail.any():avail=(d>4).astype('u1')
    for i in range(need):
        if not avail.any():break
        cost=d-0.004*((xx-w*(i+1)/(need+1))**2+(zz-h*.5)**2)
        j,u=np.unravel_index(np.argmax(np.where(avail,cost,-1e8)),avail.shape)
        j=int(j);u=int(u)
        s=u-run//2 if longX else j-run//2
        v=j if longX else u
        def local(a,c):return (v+c,s+a) if longX else (s+a,v+c)
        if any(not inside[local(a,c)] for a in range(-1,run+1) for c in [-1,0,1,2]):break
        cv2.circle(avail,(u,j),24,0,-1)
        for h1,h2 in zip(levels,levels[1:]):
            for a in range(-1,run+1):
                for c in [-1,0,1,2]:
                    zi,xi=local(a,c)
                    piece[h1+Y0+1:h2+Y0,zi,xi]=0
                    if 0<=a<h2-h1 and c in (0,1):
                        piece[h2+Y0,zi,xi]=0
                        piece[h1+Y0+1+a,zi,xi]=b(stair('smooth_sandstone' if not home else 'oak',east if longX else south))
                    elif c==-1 and a in (-1,run):piece[h1+Y0,zi,xi]=b('sea_lantern')
        tables['室内楼梯组']+=1
        if need==1:break

def entrance(m,d,x0,z0,levels,style,f,preferred=None,extra=False):
 h=levels[1];name=norm(C.mapped_name(f))
 main=preferred or feature_dir(f)
 opts=[]
 zz,xx=np.nonzero(d==1)
 for side,(dx,dz) in dirs.items():
    # Evaluate continuous stretches of facade with a free apron and road access.
    ok=(m[zz+dz,xx+dx]==0)&(d[zz-dz,xx-dx]>=2)
    z=zz[ok];x=xx[ok]
    if not len(x):continue
    width=np.zeros(len(x),'i')
    for off in range(1,4):
        if off==3:break
        width+=((d[z+off*dx,x+off*dz]==1)&(d[z-off*dx,x-off*dz]==1)).astype('i')*3
    xg=x+x0+X0;zg=z+z0+Z0
    distanceX=(x-m.shape[1]*.5);distanceZ=(z-m.shape[0]*.5)
    outdist=distanceX*dx+distanceZ*dz
    score=width*3-abs(distanceX*dz+distanceZ*dx)*.64+outdist*.45+(22 if main==side else 0)
    good=(L.watermask[zg+2*dz,xg+2*dx]==0)&(L.building[zg+2*dz,xg+2*dx]==0)
    score+=good*35
    for k in (4,7,11):
        score+=(L.road[zg+dz*k,xg+dx*k]>0)*5-(L.building[zg+dz*k,xg+dx*k]>0)*6
    hints=C.entrance_hints(f)
    for tx,tz,way,ident,delta in hints:
        if extra or delta>7:continue
        val=220 if way=='点位' else 94 if delta<2.8 else 48
        score+=np.maximum(0.,val-(abs(x+x0-tx)+abs(z+z0-tz))*9.)
    best=int(np.argmax(score))
    opts.append((float(score[best]),int(x[best]+x0),int(z[best]+z0),side,int(width[best])))
 if not opts:return None
 _,x,z,side,room=max(opts)
 dx,dz=dirs[side];wide=room>=3 and f.g.area>215
 ab=[0,1] if wide else [0]
 wood='dark_oak' if style in historical or style=='图书馆' else 'birch' if style in resstyles else 'spruce'
 for i in ab:
    ux=x+i*dz;uz=z+i*dx
    for j in range(-min(4,max(2,h)),4):
        u=ux+dx*j;v=uz+dz*j
        if j<0 and L.building[v+Z0,u+X0]==0:continue
        if j>0 and L.building[v+Z0,u+X0]:break
        if j>=0 and L.watermask[v+Z0,u+X0]:break
        if j<0 and (get(u,1,v) in (b(stair('oak',east)),b(stair('oak',south)),b(stair('smooth_sandstone',east)),b(stair('smooth_sandstone',south)))):continue
        post(u,v,1,min(h-1,3),air)
        if j>=0 and L.road[v+Z0,u+X0]==0:put(u,0,v,'polished_andesite')
    door(ux,1,uz,side,wood,'left' if i==0 else 'right',opened=False)
    if h>=4:put(ux,3,uz,'light_gray_stained_glass')
 # Landing, sheltered vestibule and wall lighting.
 rx=2 if wide else 1
 if room>=3:
    for off in [-1,len(ab)]:
        u=x+dz*off;v=z+dx*off
        post(u,v,1,3 if h>=4 else 2,styles[style][1])
        if h>=4:put(u,3,v,'sea_lantern')
    for off in range(-rx,rx+len(ab)):
        u=x+dz*off;v=z+dx*off
        for k in range(1,3 if wide else 2):
            if L.building[v+dz*k+Z0,u+dx*k+X0]==0:
                put(u+dx*k,min(h,4),v+dz*k,'smooth_sandstone_slab' if style in historical else 'smooth_stone_slab')
    if wide:
        for off in [-2,3]:
            u=x+dz*off+2*dx;v=z+dx*off+2*dz
            if L.road[v+Z0,u+X0]==0 and not L.watermask[v+Z0,u+X0] and not L.building[v+Z0,u+X0]:
                if h>=4:post(u,v,1,3,'quartz_pillar' if style not in ('四合院','院落') else 'dark_oak_log')
                else:put(u,1,v,'polished_andesite')
    if not extra and name:
        caption=name.replace('紫荆学生公寓','紫荆').replace('清华大学','') or name
        y=min(h,4)
        for off in range(-rx,rx+len(ab)):
            put(x+dx*2+dz*off,y,z+dz*2+dx*off,'dark_oak_planks' if style in historical else 'gray_concrete')
        plaque(x+2*dx+(.5*dz if wide else 0),y,z+2*dz+(.5*dx if wide else 0),side,caption,min(2.0,(2*rx+len(ab)-.25)/(.24*max(len(caption),1))),'#ffe8a8' if style in historical else '#ffffff')
 for k in range(1,20):
    u=x+dx*k;v=z+dz*k
    if L.watermask[v+Z0,u+X0] or L.building[v+Z0,u+X0] or L.special[v+Z0,u+X0] or L.road[v+Z0,u+X0]>0 or L.ht[v+Z0,u+X0]>0:break
    for off in range(-1 if wide else 0,len(ab)+1):
        q=u+dz*off;r=v+dx*off
        if L.building[r+Z0,q+X0] or L.watermask[r+Z0,q+X0] or L.ht[r+Z0,q+X0]>0:continue
        if get(q,0,r) in (grass,b('stone_bricks'),b('coarse_dirt'),b('andesite')):put(q,0,r,'polished_andesite' if off in (-1,len(ab)) else 'smooth_stone')
        L.zone[r+Z0,q+X0]=1
 near=min(C.entrance_hints(f),key=lambda t:abs(x-t[0])+abs(z-t[1]),default=None)
 src='依外墙朝向及周边道路推定'
 if near and abs(near[0]-x)+abs(near[1]-z)<5:src=('地图入口标注' if near[2]=='点位' else '步道端点推定')
 entries.append((f.id,x,0,z,side,len(ab),src))
 return x,z,side

def standard(f,style,levels):
 m,x0,z0=localpoly(f,4)
 h=levels[-1]
 piece=V[:,z0+Z0:z0+Z0+m.shape[0],x0+X0:x0+X0+m.shape[1]]
 shell,band,rt,window,floorid,plinth,bay=styles[style]
 d=cv2.distanceTransform(m,cv2.DIST_C,3)
 edge=d==1
 # Fitted facades: walls follow every external and courtyard ring, including diagonals.
 zz,xx=np.nonzero(edge)
 g=cv2.GaussianBlur(m.astype('f'),(5,5),1.3)
 dx=cv2.Sobel(g,cv2.CV_32F,1,0)[zz,xx];dz=cv2.Sobel(g,cv2.CV_32F,0,1)[zz,xx]
 axisX=np.abs(dz)>=np.abs(dx)
 ux=np.where(axisX,0,-np.sign(dx)).astype('i');uz=np.where(axisX,-np.sign(dz),0).astype('i')
 face=np.where(axisX,xx,zz)
 scale=((face-4)%bay)
 corners=(cv2.filter2D(m,-1,np.ones((3,3),'u1'))[zz,xx]<5)
 old=style in historical or style=='图书馆'
 res=style in resstyles
 glass=style in glassys
 ind=(scale>=1)&(scale<=bay-(1 if glass else 2))&~corners
 if style in ('院落','平房','四合院'):ind=(scale!=0)&(~corners)
 if style=='玻璃':ind=(scale!=0)&~corners
 if style=='红砖现代':ind=(scale>=2)&~corners
 pilaster=((scale==0)&((face-4)%(bay*(1 if old else 3))==0))|corners
 free=(m[zz+uz,xx+ux]==0)&(L.building[z0+zz+uz+Z0,x0+xx+ux+X0]==0)
 valid=pilaster&free
 piece[Y0,m>0]=b(floorid);piece[Y0,edge]=b(plinth)
 piece[Y0+1:Y0+h+1,edge]=b(shell)
 if f['building']=='roof':
    piece[Y0+1:Y0+h,m>0]=air
    piece[Y0+1:Y0+h,zz[corners],xx[corners]]=b('iron_block')
    return h,None
 if old or style in ('主楼','美院','红砖现代','新馆','实验楼','经管','玻璃'):
    pi='dark_oak_log' if style in ('院落','四合院','平房') else 'quartz_pillar' if style=='主楼' else shell if old else band
    piece[Y0+1:Y0+h,zz[valid]+uz[valid],xx[valid]+ux[valid]]=b(pi)
    piece[Y0+1,zz[valid]+uz[valid],xx[valid]+ux[valid]]=b(plinth)
 if style in ('紫荆','留学生'):
    accent=(face//bay%6==0)&(scale==0)
    piece[Y0+1:Y0+h,zz[accent],xx[accent]]=b('gray_terracotta')
    piece[Y0+1:Y0+3,zz,xx]=b('polished_andesite')
    piece[Y0+h-1,zz,xx]=b('gray_concrete')
 if style in ('四合院','院落','平房'):
    piece[Y0+1,edge]=b('stone_bricks')
    piece[Y0+h-1,edge]=b('dark_oak_wood')
 elif old or style=='主楼':piece[Y0+1,edge]=b(plinth)
 elif f.g.area>150:piece[Y0+1,edge]=b(plinth)
 if style in ('实验楼','灰楼','玻璃','红砖现代','经管','新馆','美院','食堂','教学楼'):
    # Stairwell windows and recessed continuous strips on the elevations.
    stripes=((face-3)%(bay*8)<3)&(~corners)
    piece[Y0+1:Y0+h,zz[stripes],xx[stripes]]=b('gray_stained_glass')
 for i,(lo,hi) in enumerate(zip(levels,levels[1:])):
    step=hi-lo
    if i>0:
        piece[Y0+lo,edge]=b(band if not old or style=='红瓦' else shell)
    wh=1 if glass or step<=3 else 2
    if style in ('院落','四合院','平房'):wh=2
    if i==0:wh=max(2,wh)
    if step>=6 and not old:wh=3
    piece[Y0+lo+wh:Y0+hi,zz[ind],xx[ind]]=b(window)
    if old and step>=4:
        sill=ind&free
        piece[Y0+lo+1,zz[sill]+uz[sill],xx[sill]+ux[sill]]=b('smooth_sandstone_slab[type=top]' if style not in ('院落','四合院','平房') else 'spruce_slab[type=top]')
        if style not in ('院落','四合院','平房'):
            piece[Y0+hi,zz[sill]+uz[sill],xx[sill]+ux[sill]]=b('smooth_sandstone_slab')
            if step>=5:
                q=ind&(scale==1)
                piece[Y0+hi-1,zz[q],xx[q]]=b('smooth_sandstone')
        else:
            trav=(scale==0)&free
            piece[Y0+1:Y0+h,zz[trav],xx[trav]]=b('dark_oak_log')
    if res and i>0:
        balcony=(scale>=1)&(scale<=2)&((face//bay)%3!=0)&free&axisX&~corners
        if style in ('家属红楼','家属楼','紫荆','公寓','留学生'):
            piece[Y0+lo,zz[balcony]+uz[balcony],xx[balcony]+ux[balcony]]=b('smooth_stone_slab[type=top]')
            piece[Y0+lo+1,zz[balcony]+uz[balcony],xx[balcony]+ux[balcony]]=b(rail('x','iron_bars' if style!='留学生' else 'gray_stained_glass_pane'))
        # Window AC boxes on alternate bays with brackets.
        ac=(scale==3)&(face//bay%3==1)&free&~corners
        piece[Y0+lo+1,zz[ac]+uz[ac],xx[ac]+ux[ac]]=b('smooth_quartz_slab')
    if style in ('玻璃','美院','新馆','经管','主楼','实验楼','红砖现代') and i>0:
        q=free&~pilaster
        piece[Y0+lo,zz[q]+uz[q],xx[q]+ux[q]]=b('smooth_quartz_slab' if glass else 'smooth_sandstone_slab')
 interiors(piece,m,d,levels,style,f,x0,z0)
 top=roof(m,x0,z0,h,style,rt,f)
 # Roof lights remain flush with the ceiling of the upper floor.
 pz,px=np.nonzero(d>=2)
 lit=((pz+1)%6==0)&((px+1)%6==0)
 if style in pitches and C.roofkind(f,style)!='flat':
    piece[Y0+h,pz[lit],px[lit]]=b('sea_lantern')
 else:
    ceiling=piece[Y0+h-1,pz[lit],px[lit]]
    free_ceiling=ceiling==0
    piece[Y0+h-1,pz[lit][free_ceiling],px[lit][free_ceiling]]=b('light[level=14]')
 if f.g.area<80 and (d>1).any():
    zz1,xx1=np.unravel_index(np.argmax(d),d.shape);piece[Y0+h,zz1,xx1]=b('smooth_stone')
 e=entrance(m,d,x0,z0,levels,style,f)
 if e and f.g.area>1200 and max(m.shape)>42:entrance(m,d,x0,z0,levels,style,f,opp[e[2]],True)
 if e and '紫荆学生公寓' in f.name:
    x,z,side=e;dx1,dz1=dirs[side]
    for y in range(6,10):
        for i in range(-1,2):put(x+dz1*i+dx1,y,z+dx1*i+dz1,'gray_concrete')
    plaque(x+dx1,8,z+dz1,side,re.search(r'\d+',f.name)[0],5,'#f4eedb')
 return top,e
def build():
 for j,f in enumerate(geo.buildings):
    if f.id in ignore:continue
    x,z=f.xy;style,n,levels=elevation(f);tagged='building:levels' in f.t or 'height' in f.t
    name=f.name
    desc='地图标有楼层或高度' if tagged else '按建筑类型估算'
    if f.id in adjusted:desc='结合遥感高度调整'
    if f.name in custom or C.num(f) in C.shelter|C.bridge|food.sites or f.id in (20779764,852646108,20779765) or f.g.within(geo.ways[1551980200].g.envelope.buffer(1)) and f.xy[0]<-592 and f.xy[1]<-145:top,e=None,None;desc='专门建模'
    elif f['building']=='grandstand' or f.id in (80716194,84832395):top,e=17,None;desc='看台'
    else:top,e=standard(f,style,levels)
    info.append(dict(id=f.id,name=C.mapped_name(f),x=x,z=z,bounds=f.bounds.tolist(),area=round(f.g.area),in_campus=bool(geo.area.contains(f.g.centroid)),category=style,gba=gba.get(str(f.id)),levels=n if top else None,height=top,method=desc,entry=e,source_levels=f['building:levels'] or f['height']))
    if j%160==0:status(f'Built {j} extents')
 tables['建筑轮廓']=len(info);tables['校界内建筑轮廓']=sum(f['in_campus'] for f in info)
 tables['有地图楼层或楼高记录']=sum(bool(f['source_levels']) for f in info)
 tables['匹配遥感高度']=sum(bool(f['gba']) for f in info)
 tables['参考遥感调整层数']=len(adjusted)
 status('Buildings: '+str(tables))
