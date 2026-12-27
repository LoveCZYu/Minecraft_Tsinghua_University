"""Calculate walkable surfaces from the actual blocks to plot access and routes, not line-of-sight distances."""
import sys,collections,json,math
from pathlib import Path
import numpy as np,cv2
from scipy import sparse as sp
from scipy.sparse import csgraph
from scipy import ndimage as nd
Y0=15;X0=896;Z0=1472
cardinals={'east':(1,0),'north':(0,-1),'west':(-1,0),'south':(0,1)}
passNames={'short_grass','tall_grass','air','light','cornflower','dandelion','oxeye_daisy','fern','lily_of_the_valley','seagrass','red_tulip','poppy','allium','azure_bluet','white_tulip','pink_tulip','light_weighted_pressure_plate','heavy_weighted_pressure_plate','lilac','vine','ladder','sugar_cane'}
def codes(palette):
 floor=np.zeros(len(palette),bool);passable=floor.copy();door=floor.copy();stair=np.zeros(len(palette),np.int32)
 for i,s in enumerate(palette):
    a=s.split('[')[0]
    door[i]=a.endswith('_door')
    opened=('open=true' in s) and a.endswith(('_trapdoor','_fence_gate'))
    passable[i]=a in passNames or door[i] or opened or a.endswith('_carpet')
    if a.endswith('_stairs') and 'half=bottom' in s:
        for k,d in enumerate(cardinals):
            if ('facing='+d) in s:stair[i]=k+1
    floor[i]=not passable[i] and not (a=='water' or a.endswith(('_wall','_pane','_fence','_leaves','_door','_bars','_gate')) or a in ('lantern','chain','iron_bars','cobweb') or a.endswith('_stairs') and stair[i]==0 or a.startswith('potted_'))
    if a.startswith(('mcwfurnitures:','another_furniture:')):
        # No routes over the tops of desks. Curtains at the wall count as occupied conservatively.
        floor[i]=False
 return floor,passable,door,stair
class Field:
 def __init__(self,v,palette,box,ymin=-14,ymax=23,lifts=(),stairs_allowed=True):
    self.box=box
    self.pal=palette
    self.x,self.y,self.z=box[0],ymin,box[1]
    x,z,X,Z=box
    v=v[ymin+Y0:ymax+Y0+3,z+Z0:Z+1+Z0,x+X0:X+1+X0]
    floor,passable,doors,stair=codes(palette)
    air=passable[v];base=v[:-2];walk=air[1:-1]&air[2:]&floor[base]
    self.walk=walk
    idx=np.full(walk.shape,-1,'i4');self.idx=idx
    y,z,x=np.nonzero(walk)
    self.loc=np.array([x+self.x,y+self.y,z+self.z]).T.astype('i')
    idx[walk]=np.arange(len(y),dtype='i4')
    links=[];cost=[]
    def line(a,b,c=1):
        hit=(a>=0)&(b>=0)
        if hit.any():
            links.append(np.array([a[hit],b[hit]]));cost.append(np.full(hit.sum(),c,'f'))
    line(idx[:,:,1:],idx[:,:,:-1]);line(idx[:,1:,:],idx[:,:-1,:])
    st=stair[base] if stairs_allowed else np.zeros_like(base)
    for i,(side,(dx,dz)) in enumerate(cardinals.items()):
        yy,zz,xx=np.nonzero((st==i+1)&walk)
        valid=(yy>=1)&(zz-dz>=0)&(zz-dz<idx.shape[1])&(xx-dx>=0)&(xx-dx<idx.shape[2])
        zz,yy,xx=zz[valid],yy[valid],xx[valid]
        line(idx[yy,zz,xx],idx[yy-1,zz-dz,xx-dx],1.41)
    for x,z,hs,side in lifts:
        if not (self.x<=x<=X and self.z<=z<=Z):continue
        picked=[]
        for h in hs:
            if h<ymin or h>ymax:continue
            picked.append(idx[h-ymin,z-self.z,x-self.x])
        vals=np.array(picked,'i')
        if len(vals)>1:line(vals[:-1],vals[1:],6)
    edges=np.hstack(links)
    graph=sp.coo_matrix((np.hstack(cost),(edges[0],edges[1])),shape=(len(y),len(y))).tocsr()
    self.graph=graph+graph.T
    self.n,self.cc=csgraph.connected_components(self.graph,directed=False)
 def index(self,x,y,z):
    if not(self.x<=x<=self.box[2] and self.z<=z<=self.box[3] and self.y<=y<self.y+len(self.idx)):return -1
    return int(self.idx[int(y)-self.y,z-self.z,x-self.x])
 def find(self,x,y,z,near=0,ok=False):
    choices=[]
    for i in range(-near,near+1):
        for j in range(-near,near+1):
            id=self.index(x+i,y,z+j)
            if id>=0 and (not ok or np.isfinite(self.dist[id])):choices.append((i*i+j*j,id))
    return int(min(choices)[1]) if choices else -1
 def start(self,p,near=1):
    k=self.find(*p,near)
    if k<0:raise ValueError(str(p)+' standing point not open')
    self.dist,self.prev=csgraph.dijkstra(self.graph,indices=k,return_predecessors=True)
    self.source=self.loc[k]
    return self
 def target(self,p,near=0):
    k=self.find(*p,near,True)
    if k<0:return None
    path=[self.loc[k]];length=self.dist[k]
    while (k:=self.prev[k])>=0:path.append(self.loc[k])
    path=np.array(path[::-1])
    k=np.flatnonzero(np.any(np.diff(path,2,axis=0)!=0,axis=1))+1
    return dict(start=self.source.tolist(),end=path[-1].tolist(),steps=len(path)-1,length=round(float(length),1),nodes=path[[0]+k.tolist()+[-1]].tolist())
def files():
 meta=json.load(open('work/model.json',encoding='utf8'));v2=json.load(open('work/v2.json',encoding='utf8'))
 source='work/reopened.npy' if 'exported' in sys.argv else 'work/volume.npy'
 return meta,np.load(source,mmap_mode='r'),v2
bboxes={'水磨':(-748,-419,-580,-148),'图书馆':(-90,-552,132,-346),'澜园':(-46,195,86,312),'北体育馆':(665,-750,827,-645)}
spots={
 '图书馆':((-20,0,-451),[('西馆门里',-31,0,-451),('西馆通道',-35,0,-475),('北馆连接厅',-35,0,-490),('北馆正门',-15,0,-535),('北馆服务台',-33,0,-512),('老馆跨接',6,0,-472),('老馆阅览室',44,0,-445),('北馆书店',-54,-5,-513),('西馆内庭',-56,0,-420),('西馆二楼',-54,5,-444),('北馆四楼',-29,15,-519)]),
 '水磨':((-590,0,-404),[('至真大道',-660,0,-400),('A口',-661,0,-381),('至美大道',-660,-6,-362),('厚德斋门厅',-654,-6,-293),('通往LG',-663,-12,-258),('茂源求真大道',-661,-12,-363),('求真讲堂',-684,-6,-180),('G347',-712,-6,-394),('G318',-690,-6,-380),('G278',-689,-6,-266)]),
 '澜园':((76,0,272),[('澜园入口',64,0,273),('一层市场',44,0,269),('二层餐厅',44,5,282),('三层餐厅',44,10,282)]),
 '北体育馆':((733,0,-657),[('北体大厅',728,0,-680),('冰球场',761,-14,-692),('网球场',741,6,-690),('乒乓球区',738,-5,-707),('壁球馆',694,-5,-711)])}
def analyze():
 m,v,v2=files()
 entrances=json.load(open('work/qzdoors.json',encoding='utf8'))
 allresults={}
 for k,bounds in bboxes.items():
    a,p=spots[k]
    for mode in ['walk','lift','cabin'] if k!='图书馆' else ['walk','lift','cabin','inside']:
        field=Field(v,m['palette'],bounds,-14,23,lifts=v2['elevators'] if mode in ('lift','cabin') else [],stairs_allowed=mode!='cabin')
        field.start(a,3)
        dests=list(p)
        if k=='水磨':
            for title,x,z,h,face in entrances:
                dx,dz=cardinals[face]
                dests.append((title,x-2*dx,h,z-2*dz))
        res={}
        for name,x,y,z in dests:
            value=field.target((x,y,z),1 if name[:1] in ('G','L') else 2)
            if value or name not in res:res[name]=value
        allresults[k+mode]=res
        print(k,mode,len(res),'connected',sum(bool(a) for a in res.values()),'unreached',[n for n,t in res.items() if not t][:28])
        if mode=='inside':
            for s in ['西馆通道','北馆连接厅','北馆正门','北馆服务台','老馆跨接']:
                print(s, None if not res[s] else (res[s]['length'],res[s]['nodes'][:10]))
        del field
 Path('work/reach.json').write_text(json.dumps(allresults,ensure_ascii=False),encoding='utf8')
if __name__=='__main__':analyze()
