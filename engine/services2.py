"""Room-scale public amenities by mapped tenant, including shops that share an outline."""
from fine import *
from shapely.geometry import Point
import catalog as C
def roomname(x,y,z,face,t,w=5):
 slabboard(x,y+3,z,face,t,w,'#f7edde',DK,1.6)
 markers.append((t,x,z,y,face))
def center():
 f=F[C.index(123)]
 # C shaped student centre, arcade on the convex side and inner courtyard shop doors.
 m,p,x0,z0=floorframe(f);d=cv2.distanceTransform(m,cv2.DIST_C,3);edge=(m-inner(m))>0
 l=[0,4,8,13,17]
 p[Y0-4,m>0]=b(SC);p[Y0-3:Y0,edge]=b(AN)
 p[Y0-3:Y0,m>0]=air;p[Y0-3:Y0,edge]=b(AN)
 p[Y0+1:Y0+4,d>=2]=0
 p[Y0+1:Y0+4,edge]=b(SG)
 iz,ix=np.nonzero(edge)
 pi0=(iz+ix)%5==0
 p[Y0+1:Y0+4,iz[pi0],ix[pi0]]=b(BC)
 for y in [-4,0]:
    for xx in range(344,397,5):
        for zz in range(-1008,-937,5):
            if d[zz-z0,xx-x0]>=2:put(xx,y+3,zz,SL)
    for xx,zz,tag in [(368,-1001,'中国邮政'),(361,-999,'学生理发'),(382,-1003,'咔咔印像馆'),(390,-1001,'图文快印'),(355,-954,'中国银行'),(370,-946,'注册中心'),(385,-945,'学生超市')]:
        if y<0:continue
        for j in [-2,-1,0,1,2]:
            if d[zz-z0,xx-x0+j]<2:continue
            furni(xx+j,y+1,zz,'service',south if zz<-980 else north)
            if j%2==0:chair(xx+j,y+1,zz-1 if zz<-980 else zz+1,south if zz<-980 else north,'gray')
        roomname(xx,y,zz,south if zz<-980 else north,tag)
 for xx in [378,383,387,391]:
    for zz in range(-950,-941):
        if d[zz-z0,xx-x0]>=2:post(xx,zz,1,2,'bookshelf')
 for t,x,z in [('眼镜店',348,-974),('快印',350,-960),('库迪咖啡',359,-996),('维修服务',368,-1002),('书店',379,-1003),('学生超市',381,-945)]:
    for dx in range(-2,3):
        if d[z-z0,x+dx-x0]>=2:furni(x+dx,-3,z,'service',east)
    roomname(x,-4,z,east,t)
 for side,z in [(south,-991),(north,-953)]:
    gate(372,z,side,0,3,3,3,'dark_oak',True,step=SD,name='学生服务中心',id=f.id,src='学生中心内弧店面，门位推定',outside=True)
 gate(356,-971,east,0,2,3,2,'dark_oak',True,name='C 楼',id=f.id,src='中心曲面一侧，推定',outside=True)
 for xx,zz,s in [(377,-937,south),(369,-1010,north)]:
    gate(xx,zz,s,0,2,3,2,'dark_oak',True,step=SC)
    slabboard(xx,4,zz,s,'学生服务中心',5)
 for x,z in [(370,-1001),(380,-947),(348,-971)]:lift(x,z,[-4,0,4,8,13],east,'C 楼')
 for y,h in [(-4,0),(0,4),(4,8),(8,13)]:travel(361,-1002,east,y,h,2)
 passage(370,-1001,378,-999,0,3,SD);passage(371,-1002,372,-990,0,2,SD)
 passage(371,-955,372,-939,0,2,SD);passage(348,-972,358,-970,0,3,SD)
 for xx in range(364,392,5):bench(xx,-979,south,3)
 for z in [-988,-964]:
    for xx in range(366,391,6):
        if not L.building[z+Z0,xx+X0]:plants(xx,z)
 L.regionrect(L.special,360,-991,401,-958)
 route('C 楼院内',369,-969,west,0,-7,'生活服务')
 route('注册中心',371,-951,south,0,0,'生活服务')
 meta(f.id,'C 楼 · 学生服务',20,4,(356,-971,east),'C 楼 · 学生服务中心','校园生活指南与 OSM 商户点')
def xilang():
 f=F[C.index(165)]
 m,p,x0,z0=floorframe(f);d=cv2.distanceTransform(m,cv2.DIST_C,3)
 p[Y0+1:Y0+4,d>=2]=0
 for j,tag in enumerate(['摄影','中国电信','文具','眼镜','肯德基']):
    z=-711+j*9
    x=int(np.nonzero(m[z-z0])[0][-1])+x0
    gate(x,z,east,0,2,2,1,'dark_oak',True,step=SD,id=f.id,src='购物长廊商铺门，依街面布置',outside=True)
    board(x,3,z,east,tag,5,'red_concrete' if j==4 else 'dark_prismarine','#ffffff',1.75)
    for zi in range(z-2,z+3):
        if d[zi-z0,x-6-x0]>1:furni(x-6,1,zi,'service' if j!=4 else 'counter',east)
    if j<4:
        for u in range(-43,x-3):post(u,z+4,1,3,S)
    if j==4:
        for u in range(-44,-37,2):
            furni(u,1,z,'meal');chair(u,1,z+1,north,'red')
    markers.append((tag+' · 清西长廊',x,z,0,east))
 passage(-41,-710,-40,-671,0,2,SD)
 route('清西长廊',-21,-691,west,0,-6,'生活服务')
def branch():
 for row in info:
    n=C.byid[row['id']]['ix']
    if n==185:
        row['name']='原闻馨园（十一食堂旧址）'
        row['method']='旧址，现用途待核'
        row['source']='OSM 标注停用，餐厅按饮食服务中心资料迁至观畴园西南角'
        for sign0 in labels:
            if sign0[3]=='闻馨园餐厅':sign0[3]='原十一食堂'
        for t in points:
            if t['x']>0 and '闻馨园' in t['name']:t['name']='原十一食堂'
    if n==159:
        x,z=-182,-632
        gate(x,z,south,0,3,3,3,'dark_oak',True,cap=DK,step=SC,id=row['id'],src='观畴园西南角餐厅标注',outside=True)
        board(x,4,z+1,south,'闻馨园  ·  清真餐厅',9,'dark_prismarine','#ffe69b',2.0)
        for u in range(-186,-173):
            fill(u,1,-646,u,3,-644,air)
            furni(u,1,-645,'counter')
        for zz in range(-641,-633,3):
            for u in [-185,-184,-179,-178,-175]:
                furni(u,1,zz,'meal');chair(u,1,zz+1,north,'lounge')
        passage(-183,-644,-181,-633,0,3,SC)
        for u in range(-139,-126,3):
            for zz in range(-682,-666,4):post(u,zz,-4,-3,'bookshelf')
        board(-135,-2,-665,south,'天猫校园',7,DK)
        route('闻馨园',-182,-621,north,0,-9,'食堂')
        markers.append(('闻馨园 · 清真餐厅',x,z,0,south))
    if n==179:
        gate(353,-480,south,0,2,2,2,'dark_oak',True,step=SC,id=row['id'],src='校方咖啡店信息及道路端点',outside=True)
        board(353,3,-480,south,'瑞幸咖啡',5,'blue_concrete','#ffffff')
        for i in range(345,351):furni(i,1,-487,'service',south)
    if n==452:
        for i,title in enumerate(['清华园街道','社区服务','老龄大学']):
            u=211+10*i;gate(u,155,south,0,2,2,3,'birch',True,step=SC,id=row['id'],src='社区服务点，开间推定',outside=True)
            board(u,3,155,south,title,5,DK)
    if n==70:
        board(424,3,-1092,south,'紫荆 8 号楼',7,DK)
def misc():
 # Low-rise architecture near Zhaolanyuan. Courtyard plants stay clear of entries.
 for ix in [428,429,432,433,434,436,438]:
    f=F[C.index(ix)];r=next(i for i in info if i['id']==f.id)
    x,z,side=r['entry']
    for u,v in [(-3,0),(3,0)] if side in (south,north) else [(0,-3),(0,3)]:
        a=x+u+dirs[side][0]*2;c=z+v+dirs[side][1]*2
        if not L.building[c+Z0,a+X0]:plants(a,c)
 # Counter sequences at two mapped post and banking offices.
 for ix in [430,461,489,531,622,623,752,764,766,772,781,789]:
    f=F[C.index(ix)];r=next(o for o in info if o['id']==f.id)
    x,z,side=r['entry'];dx,dz=dirs[side]
    for j in range(-4,5):
        u=x-dx*5+dz*j;v=z-dz*5+dx*j
        if f.g.buffer(-1.7).contains(Point(u,v)):
            if j!=0:furni(u,1,v,'service' if j%3==0 else 'counter',side)
    if ix in [461,489,764,766,772]:slabboard(x+2*dx,3,z+2*dz,side,r['name'],4,scale=1.22)
def build():
 center();xilang();branch();misc()
