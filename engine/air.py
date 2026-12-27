"""Panoramic views from above. Optional desktop-only supplements to the in-game routes."""
import math
from tour import *
air=[
('航拍 · 水磨与场馆',[
 ('求真书院全园',-562,72,-164,133,25,840),
 ('水磨北入口',-556,36,-408,78,18,730),
 ('逸夫馆东立面',7,18,-438,108,18,734),
 ('图书馆三馆',74,86,-340,140,35,950),
 ('照澜院商业区',126,66,309,121,30,850),
 ('北体育馆外景',771,55,-568,167,21,930)]),
 ('航拍 · 清华西区',[
 ('清华园全貌',190,239,665,180,32,2550),
 ('大礼堂穹顶',48,35,-219,158,15,1040),
 ('学堂红瓦',33,24,-103,-129,14,840),
 ('近春园荷塘',-369,71,-2,167,32,1030),
 ('图书馆群',156,84,-311,120,21,1300),
 ('清华附中',-46,105,-815,129,21,1380)]),
('航拍 · 清华东区',[
 ('主楼全景',655,79,156,-168,15,1280),
 ('艺博与美院',750,137,37,-80,27,1330),
 ('教学楼群',354,132,21,-155,31,1360),
 ('东操与体育馆',785,103,-241,159,21,1440),
 ('东区实验楼',808,105,-499,-72,24,1490),
 ('东南门中轴',686,110,568,-179,18,1840)]),
('航拍 · 生活与校园',[
 ('紫荆 W 楼群',491,94,-1132,156,24,1540),
 ('紫荆园与球场',637,114,-845,146,22,1490),
 ('食堂与南区宿舍',148,101,-455,-142,18,1460),
 ('清华附小与家属区',-45,91,703,146,28,1210),
 ('清华科技园',827,135,900,118,21,1250),
 ('五道口金融学院',862,67,797,-72,24,920)])]
def jobs():
 out=[]
 for l,(title,spots) in enumerate(air):
    for j,(t,x,y,z,yaw,pitch,fog) in enumerate(spots):
        key=f'a{l:02d}{j}'
        out.append(dict(t=t,x=x,z=z,c=[x,y+63,z,yaw,pitch],v=key,a=title,h=None,inside=True,air=True,fog=fog))
 return out
def aerials():
 views=jobs()
 Path('work/air.json').write_text(json.dumps(views,ensure_ascii=False),encoding='utf8')
 lines=[]
 wide='pano' in sys.argv
 for p in views:
    t=p['v'];x,y,z,a,c=p['c'];y-=63
    fog=p['fog'];angle=math.radians(a)
    side=-.6 if a>=0 else .52
    if t=='a01':side=-.53
    w,h,s=(4096,2048,15) if wide else (864,504,7)
    fovy=-360 if wide else (31 if t=='a01' else 53)
    elev=.76 if t!='v111' else .65
    lines.append(f'{t} {w} {h} {s} {x+.5} {y+1.62} {z+.5} {x+.5-100*math.sin(angle)} {y+1.62-100*math.tan(math.radians(c))} {z+.5+100*math.cos(angle)} {fovy} {fog} {side} {elev} .78 0')
 def done(k,im):im.save(d/('360' if wide else 'routes')/(k+'.jpg'),quality=93,subsampling=0)
 render(lines,done)
if __name__=='__main__':aerials()
