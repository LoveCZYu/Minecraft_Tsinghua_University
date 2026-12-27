"""Elevator landings, with independent location notes for known and inferred shafts."""
from fine import *
from room_bounds import room_boxes
import catalog as C
from collections import defaultdict
from shapely.geometry import Point
from shapely import contains_xy
categories=['平面图或文字指路','楼内有电梯，井位估计','游戏通行补设，现实未核']
labels0={
 (-38,-465):('yifu','逸夫馆','西馆楼层图，北侧走廊旁',0),
 (-2,-517):('north_e','北馆东梯 2','北馆各层平面图，东北并列梯组',0),
 (-7,-517):('north_w','北馆东梯 1','北馆各层平面图，东北并列梯组',0),
 (-39,-500):('north_s','北馆西南梯','北馆楼层图，西侧楼梯旁',0),
 (-718,-369):('zhizheng','至正楼','至正楼 G347 指引，入口过前台',0),
 (-690,-390):('zhonghe','中和楼','水磨西侧楼组，楼层连接按游戏空间估计',2),
 (-646,-180):('ligong','立功楼','立功楼楼内通行补设',2),
 (722,-686):('arena_w','北体西梯','北体西侧通行，位置估计',2),
 (806,-686):('arena_e','北体东梯','北体东侧通行，位置估计',2),
 (30,292):('lan','澜园','社区商场及餐厅，具体井位未确认',2),
 (370,-1001):('center_n','C 楼北梯','按南北翼及弧形主楼通行补设',2),
 (380,-947):('center_s','C 楼南梯','按南北翼及弧形主楼通行补设',2),
 (348,-971):('center_w','C 楼西梯','按南北翼及弧形主楼通行补设',2)
}
def floorname(x,h):
 if h<0:
    if x==509 and h==-5:return 'F0'
    if x in (354,385,417) and h==-5:return 'LG1'
    if x<-590:return 'LG' if h==-12 else 'G'
    if -50<x<=0 and h==-5:return 'G'
    return 'B2' if h==-14 else 'B1'
 return ''
def title(x,z,hs,h):return floorname(x,h) or 'F'+str(hs.index(h)-hs.index(0)+1)
def landing_links():
 # Remove duplicated shell slabs at the two main-tower cores, leaving external fins, corners and windows intact.
 for x0,x1 in [(642,655),(734,746)]:
    fill(x0,14,-64,x1,35,-42,air)
    for h in [17,21,25,29,33]:
        flat(x0,-64,x1,-42,h,SC)
        for xx in range(x0+2,x1,5):
            for zz in range(-62,-42,6):put(xx,h,zz,SL)
        for zz in [-62,-58,-45]:
            for xx in range(x0+1,x1,4):
                furni(xx,h+1,zz,'computer')
                chair(xx,h+1,zz+1,north,'gray')
    # The approach from the side door must not go through the lectern.
    passage(x0+4,-53,x0+7,-42,0,3,SC)

def join_landings():
 import heapq
 from walk import codes
 fl,passable,doors,stairs=codes(palette)
 keep=set()
 for x,z,hs,face in elevators:
    for y in range(hs[0],hs[-1]+3):keep.add((x,y,z))
 c=0
 for x,z,hs,face in elevators:
    dx,dz=dirs[face]
    for h in hs:
        a=x-25;b=z-25
        sl=V[15+h:18+h,Z0+b:Z0+b+51,X0+a:X0+a+51]
        valid=fl[sl[0]]&passable[sl[1]]&passable[sl[2]]
        num,cc,stats,_=cv2.connectedComponentsWithStats(valid.astype('u1'),connectivity=4)
        ok=lambda i,j:cc[j,i] and stats[cc[j,i],4]>=40
        if ok(25,25):continue
        root=(25+dx*2,25+dz*2);queue=[(0,root)];cost={root:0};pred={};goal=None
        while queue:
            score,key=heapq.heappop(queue)
            if score!=cost[key]:continue
            u,w=key
            if ok(u,w):goal=(u,w);break
            for inc in ((0,1),(1,0),(0,-1),(-1,0)):
                i=u+inc[0];j=w+inc[1]
                if i<1 or i>=50 or j<1 or j>=50 or abs(i-25)+abs(j-25)>18:continue
                if max(abs(i-25),abs(j-25))<2 or (a+i,h,b+j) in keep:continue
                q,r,s=sl[:,j,i]
                if stairish(q,r,s,stairs) or pbad(q):continue
                delta=1 if valid[j,i] else 3.5 if fl[q] and passable[s] else 8 if fl[q] else 23
                if 'glass' in palette[r] or 'glass' in palette[s]:delta+=26
                if not valid[j,i] and (palette[r].startswith('iron_block') or palette[s].startswith('iron_block')):continue
                alt=score+delta
                if alt<cost.get((i,j),999):
                    pred[i,j]=key;cost[i,j]=alt;heapq.heappush(queue,(alt,(i,j)))
        if goal is None:continue
        while goal!=root:
            i,j=goal
            if not valid[j,i]:
                passage(a+i,b+j,a+i,b+j,h,2,SC)
                c+=1
            goal=pred[goal]
 tables['电梯厅补通方格']=c

def stairish(a,b,c,stairs):
 return any(stairs[k] and 'half=' in palette[k] for k in [a,b,c])
def pbad(i):
 return palette[i] in ('gold_block','water','lava','ice','packed_ice')

def add():
 landing_links()
 # The six double-arrow symbols in the LG vector plan, projected by the same transform as the rooms.
 # The western Riemann stop is two metres east of the drawing to clear G125.
 targets=[
 (-637,-363,'gauss_w','高斯区西梯','高斯区，LG002 与 LG009 之间',south),
 (-612,-372,'gauss_e','高斯区东梯','高斯区，伽利略区东侧',east),
 (-640,-316,'riemann_n','黎曼区北梯','黎曼区，LG014 东侧',west),
 (-638,-268,'riemann_w','黎曼区西梯','黎曼区，LG017 与 LG022 之间',north),
 (-621,-268,'riemann_e','黎曼区东梯','黎曼区，LG022 与 LG028 之间',east),
 (-649,-212,'euler','欧拉区西梯','欧拉区，LG033 西侧',west)]
 for x,z,k,t,s,f in targets:
    hs=[-12,-6,0]
    if get(x,5,z) and not get(x,7,z) and get(x,10,z):hs+=[5]
    labels0[(x,z)]=(k,t,'水磨 LG 图，'+s+'。上层停靠点估计',0)
    lift(x,z,hs,f,t)
 # Adjacent pair and a separate south-west lift identified by the crossed rectangle.
 for x,z,f in [(-7,-517,south),(-39,-500,east)]:
    lift(x,z,[-5,0,5,10,15,20],f,'北馆')
 # Keep lifts in named modern lecture and office buildings accessible from common floor space.
 designed=[
 (C.index(235),114,-296,north,'b235','新水利馆',[0,4,8,12],'校方教室全景一层电梯间、三四层电梯图例，北翼中部',0),
 (C.index(352),281,-156,south,'b352','第四教学楼',[0,4,8,13,17],'四教一层至四层示意图东侧电梯标记。五层为游戏补接',0),
 (C.index(362),509,-207,south,'b362','六教 A 区',[-5,0,4,9,13,18],'六教分层图上的 A、B 区连接端，井位向内收至可用楼板',0),
 (C.index(361),493,-219,west,'b361','六教 B 区东梯',[0,4,9,13,18],'六教一至四层示意图 B 区东侧电梯符号。上部停靠层估计',0),
 (C.index(361),448,-222,east,'b361w','六教 B 区西梯',[0,4,9,13,18],'六教二至四层示意图 B 区西北转角的电梯符号',0),
 (C.index(570),386,218,north,'b570','法律图书馆',[-5,0,4,8,12,16,20],'楼层图支持地下一层。井道避开 B111，设在中部留空处。井位和停层属游戏补设',2),
 (C.index(462),385,141,south,'jianhua','建华楼中央梯',[-5,0,4,9,14,18,22],'建华楼一层至四层实景分别标出中央电梯间。用一处代表梯组，停层推估',0),
 (C.index(462),354,141,east,'jianhua_w','建华楼西梯',[-5,0,4,9,14,18,22],'建华楼楼层导览，西电梯厅。用一处代表梯组，停层推估',0),
 (C.index(462),417,141,west,'jianhua_e','建华楼东梯',[-5,0,4,9,14,18,22],'建华楼楼层导览，东电梯厅。用一处代表梯组，停层推估',0),
 (C.index(580),642,365,north,'b580','明理楼',[0,4,8,12,16],'明理楼各层教学导览图的电梯标记，具体坐标和停层推估',0),
 (226671429,370,-331,west,'kaifeng','凯风楼东南梯',[0,4,8,13,17],'中文系公开指路，东南门一侧到四层',0),
 (451335313,907,-70,east,'art','艺术博物馆西厅',[0,6,12,17],'艺术博物馆公开电梯维保公告，楼内位置估计',1),
 (451335313,978,-71,west,'art_e','艺术博物馆东厅',[0,6,12,17],'艺术博物馆场馆图与电梯公告，楼内位置估计',1),
 (10327870,389,486,east,'lee','李兆基科技大楼',[0,5,9,14,19,24],'仪器共享平台指路，A 区西门方向，六层',0),
 (15536989,586,512,east,'fit','FIT 楼',[0,4,9,13,17,22],'OSM 注明楼内有电梯，位置估计',1),
 (79699845,648,-50,east,'main_w','主楼西侧',[0,5,9,13,17,21,25,29,33],'按主楼西侧高层部分设置，井位推定',2),
 (79699845,740,-50,west,'main_e','主楼东侧',[0,5,9,13,17,21,25,29,33],'按主楼东侧高层部分设置，井位推定',2)]
 excluded={t[0] for t in designed}
 existing=[(x,z) for x,z,h,f in elevators]
 nearStair=[(x,z) for x,z,_f,_h,_k,_w in flights]
 for rec in info:
    fid=rec['id'];f=F[fid];k=C.num(f);sty=rec['category'];name=rec['name']
    hs=floors.get(fid,[])[:-1]
    if fid in excluded or len(hs)<3 or not rec['entry'] or not name:continue
    if k in C.bridge or k in C.shelter or k in [230,231,233,194,357,253,254,255,339,228,232,193,225,326,315] or '图书馆' in sty:continue
    if not any(s in sty for s in ['留学生','经管','教学楼','实验楼','玻璃','红砖现代','主楼','公寓','灰楼','新馆','底商','美院','家属']) and len(hs)<9:continue
    if len(hs)<4 and sty not in ('留学生','经管','教学楼','玻璃'):continue
    if len(hs)<8 and sty in ('公寓','家属楼','家属红楼','底商','灰楼'):continue
    if any(f.g.distance(Point(x,z))<1 for x,z in existing):continue
    if 0 not in hs or any(y-x<3 for x,y in zip(hs,hs[1:])):continue
    x,z,face=rec['entry'];dx,dz=dirs[face]
    x=int(x-dx*8+abs(dz)*7);z=int(z-dz*8+abs(dx)*7)
    designed.append((fid,x,z,face,'b%03d'%k,re.sub(r'（.*?）','',name)[:12],hs,'楼高及模型内通行需求。未确认实际井位或停层',2))
 planned={}
 for fid,xa,za,face,k,t,hs,why,src in designed:
    f=F[fid]
    if src<2 or fid in excluded:
        x,z=xa,za;ff=face
    else:
        # Use the inside of the footprint, checking all levels, stairs, existing entrances and the hall.
        room=f.g.buffer(-2.34)
        x0,z0,x1,z1=map(int,f.bounds)
        if room.is_empty:continue
        u,w=np.meshgrid(np.arange(x0+2,x1-1),np.arange(z0+2,z1-1))
        good=contains_xy(room,u,w)
        for sx,sz in nearStair:
            if x0-4<sx<x1+4 and z0-4<sz<z1+4:good&=((sx-u)**2+(sz-w)**2>30)
        u,w=u[good],w[good]
        if not len(u):continue
        chosen=None
        for d in [face,east,north,west,south]:
            dx,dz=dirs[d]
            ok=contains_xy(room,u+dx*2,w+dz*2)
            if not ok.any():continue
            j=u[ok];l=w[ok]
            cost=np.hypot(j-xa,l-za)*.43+float(d!=face)
            for h in hs:
                y=h+15
                cost+=(V[y,l+Z0,j+X0]==0)*60
                for s in [2,3,4]:
                    r=l+Z0+s*dz;c=j+X0+s*dx
                    cost+=(V[y,r,c]==0)*8
                    cost+=(V[y+1,r,c]!=0)*.95+(V[y+2,r,c]!=0)*1.18
            a=np.argmin(cost)
            if chosen is None or cost[a]<chosen[0]:chosen=(cost[a],int(j[a]),int(l[a]),d)
        if not chosen or chosen[0]>53:continue
        _,x,z,ff=chosen
    lift(x,z,list(hs),ff,'电梯')
    planned[(x,z)]=fid
    labels0[(x,z)]=(k,t,why,src)
 unique={}
 for x,z,hs,d in elevators:
    unique[x,z]=[int(x),int(z),list(hs),d]
 elevators[:]=list(unique.values())
 data=[]
 for x,z,hs,face in elevators:
    if (x,z) in planned:fid=planned[x,z]
    else:
        nearest=min(info,key=lambda r:(F[r['id']].g.distance(Point(x,z)),(x-r['x'])**2+(z-r['z'])**2))
        fid=nearest['id']
    rec=next(i for i in info if i['id']==fid)
    ix=C.byid[fid]['ix']
    code,name,why,kind=labels0.get((x,z),('s%03d'%ix,rec['name'].replace('学生公寓','')[:13] or '楼内电梯','按楼体与动线补设，实际位置无图可核',2))
    if code in [o['key'] for o in data]:code+='_'+str(len(data))
    dx,dz=dirs[face];ux,uz=abs(dz),abs(dx)
    # Restore a continuous column after street work. Solid filler is removed only when a car is moving.
    for y in range(min(hs),max(hs)+3):put(x,y,z,'iron_block')
    for h in hs:
        put(x,h,z,'gold_block')
        post(x,z,h+1,h+2,air)
        if h+3 not in hs:put(x,h+3,z,SL)
        for j in (1,2,3):
            u,w=x+j*dx,z+j*dz
            post(u,w,h+1,h+2,air)
            if get(u,h,w)==0:put(u,h,w,SC)
        # Door jambs are outside the 1 m clear space. No block or artwork crosses the door.
        for u in [-1,1]:
            post3(x+.5+1.49*dx+u*.565*ux,h+1,z+.5+1.49*dz+u*.565*uz,.125,2.12,.125,'polished_blackstone')
        post3(x+.5+1.51*dx,h+3.05,z+.5+1.51*dz,1.24 if ux else .115,.115,1.24 if uz else .115,'iron_block')
        t=title(x,z,hs,h)
        label(x+.5+1.594*dx+.77*ux,h+2.38,z+.5+1.594*dz+.77*uz,t,.87,face,'#fff3be',-14472671)
        post3(x+.5+1.54*dx+.77*ux,h+1.96,z+.5+1.54*dz+.77*uz,.13,.17,.13,FG)
    data.append(dict(key=code,name=name,ix=ix,x=x,z=z,side=face,heights=hs,floors=[title(x,z,hs,h) for h in hs],origin=categories[kind],note=why))
 join_landings()
 Path('work/lifts.json').write_text(json.dumps(data,ensure_ascii=False,indent=1),encoding='utf8')
 tables['升降井']=len(data);tables['电梯停层']=sum(len(a['heights']) for a in data)
