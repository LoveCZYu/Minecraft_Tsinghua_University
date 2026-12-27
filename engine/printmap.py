from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
from functools import lru_cache
import numpy as np
from geo import *
from math import hypot
base=Image.open('previews/campus.webp').convert('RGB')
canvas=Image.new('RGB',(3344,3136),'#faf8f3');d=ImageDraw.Draw(canvas)
plum='#642657';ink='#292a31';mute='#655e6e';rule='#d7cdc9'
@lru_cache(None)
def font(f,s):return ImageFont.truetype('C:/Windows/Fonts/'+f,s)
def title(x,y,s,n,c=ink,f='msyh.ttc',anchor='lm'):
 d.text((x,y),str(s),font=font(f,n),fill=c,anchor=anchor)
def rect(x,y,w,h,t):d.rectangle([x,y,x+w,y+h],fill=t)
def line(x,y,u,v,c=rule,w=2):d.line((x,y,u,v),fill=c,width=w)
def pin(x,y,k,fg,r=24):
 d.ellipse((x-r,y-r,x+r,y+r),fill=fg,outline='white',width=3)
 title(x,y+1,f'{k:02d}',int(r*.99),'white','consolab.ttf','mm')
x0,z0=110,298
canvas.paste(base,(x0,z0))
title(96,120,'清华园',116,plum,'STKAITI.TTF')
line(490,67,490,183,'#c8b8c2',3)
title(531,96,'Minecraft    /    校园全图',46,ink,'msyhbd.ttc')
title(534,164,'JAVA EDITION   1.21.1        •        清华园校区',30,mute)
title(3240,99,'1 方块 = 1 米',46,plum,'msyhbd.ttc','rm')
title(3240,165,'以二校门为原点    ·    X 向东，Z 向南',31,mute,'msyh.ttc','rm')
line(110,226,3238,226)
for border in multipolys(area)+[Polygon(ways[1551980200].g)]:
 path=[(u+x0+896,v+z0+1472) for u,v in border.simplify(3).exterior.coords]
 for (x,z),(xx,zz) in zip(path,path[1:]):
    n=int(hypot(xx-x,zz-z)/9)+1
    for j in range(0,n,2):
        line(x+(xx-x)*j/n,z+(zz-z)*j/n,x+(xx-x)*(j+.93)/n,z+(zz-z)*(j+.93)/n,'#64345c',3)
for i in range(5):
 x=x0+64+512*i
 if i<4:title(x+256,z0-36,str(i+1),30,plum,'consolab.ttf','mm')
 if 0<i<4:
    for z in range(z0,z0+2560,15):line(x,z,x,z+7,'#efe9e3',2)
for j in range(6):
 z=z0+512*j
 if j<5:title(x0-38,z+256,chr(65+j),30,plum,'consolab.ttf','mm')
 if 0<j<5:
    for x in range(x0+64,x0+2112,15):line(x,z,x+7,z,'#efe9e3',2)
 # Coordinates are printed on the right side of the map.
 title(x0+2196,z,str(z-z0-1472),23,mute,'consola.ttf')
for x in range(-800,1201,200):
 a=x+896+x0;line(a,z0+2560,a,z0+2571,ink,2)
 title(a,z0+2594,str(x),23,mute,'consola.ttf','mm')
n=x0+100;z=z0+99
d.ellipse((n-58,z-59,n+58,z+59),fill='#fffff4')
d.polygon([(n-19,z+36),(n,z-17),(n+19,z+36),(n,z+23)],fill=plum)
title(n,z-32,'N',27,plum,'consolab.ttf','mm')
# Index coordinates identify building positions. The web guide uses safe viewpoints.
groups=[
 ('旧园与园林','#732356',[
 ('二校门',0,0),('日晷',18,-118),('大礼堂',13,-303),('清华学堂',109,-150),('工字厅',-111,-229),('求真书院 · 水磨',-663,-311),('近春园',-381,-124),('澜园餐厅',46,283)]),
 ('学堂与博物馆','#235c7a',[
 ('中央主楼',694,-69),('新清华学堂',444,-51),('艺术博物馆',958,-56),('美术学院',962,188),('图书馆老馆',66,-425),('凯风楼',367,-351),('西馆 · 逸夫馆',-44,-441),('北馆 · 李文正馆',-18,-511)]),
 ('运动与生活','#286956',[
 ('西体育馆',-252,-458),('西大操场',-156,-461),('东大操场',693,-498),('综合体育馆',699,-347),('陈明游泳馆',610,-709),('紫荆操场',474,-975),('北体育馆',746,-706),('W 楼 16 号楼',491,-1275)]),
 ('校门与南部校区','#8e4b22',[
 ('西门',-772,90),('北门',-121,-1046),('东北门',982,-880),('东南门',692,531),('南门',348,722),('西南门',-314,830),('李兆基科技大楼',441,479),('五道口金融学院',960,836)])]
for j,(title0,c,pins) in enumerate(groups):
 y=320+643*j
 line(2432,y+52,3235,y+52)
 title(2435,y+6,title0,41,c,'msyhbd.ttc')
 title(3040,y+8,'X',26,mute,'consolab.ttf','rm');title(3152,y+8,'Z',26,mute,'consolab.ttf','rm')
 title(3235,y+7,'分图',23,mute,'msyh.ttc','rm')
 for k,(name,x,z) in enumerate(pins):
    pos=j*8+k+1;gy=y+98+63*k
    pin(x+x0+896,z+z0+1472,pos,c,26);pin(2465,gy,pos,c,23)
    title(2510,gy,name,32,ink)
    title(3040,gy,str(x),31,ink,'consola.ttf','rm')
    title(3152,gy,str(z),31,ink,'consola.ttf','rm')
    title(3232,gy,chr(65+(1472+z)//512)+str(1+(896+x-64)//512),27,c,'consolab.ttf','rm')
line(110,2935,3238,2935)
title(110,3002,'游戏内打开导览书，第 2 页可领取本区地图。表中坐标为地标位置，传送视角见校园导览。',31,ink)
title(110,3070,'© OpenStreetMap 贡献者    ·    树冠参考 Meta 与 WRI    ·    楼高参考 GlobalBuildingAtlas    ·    校界及模型仅供游戏游览',24,mute)
for i in range(4):rect(2774+i*100,2995,100,14,plum if i%2==0 else '#be9eb6')
for i in (0,2,4):title(2775+i*100,3044,str(i*100)+(' m' if i==4 else ''),26,ink,'consola.ttf','mm')
canvas.save('清华园全图.png',optimize=True)
canvas.thumbnail((1024,960));canvas.save('work/print.jpg',quality=92)
