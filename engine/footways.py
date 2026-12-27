"""Campus walks from the player's starting position. Paths are over game blocks only."""
from pathlib import Path
from walk import codes,cardinals,Y0,Z0,X0
from class_layers import read
from geo import buildings
from collections import defaultdict,Counter
import numpy as np,shapely as sh,math,subprocess,json,csv,sys
MN,MX=-6,8
root=Path('work')
def prepare(p,v):
 floor,air,door,stairs=codes(p)
 names=[t.split('[')[0]for t in p]
 slab=np.array([n.endswith('_slab') and 'type=top'not in t and 'type=double'not in t for n,t in zip(names,p)])
 # Use the already mapped shells to discourage cutting through a building en route to another.
 area=np.zeros(v.shape[1:],bool)
 for f in buildings:
    a,z,c,w=map(int,f.bounds)
    sl=area[Z0+z:Z0+w+1,X0+a:X0+c+1]
    ys,xs=np.indices(sl.shape)
    sl|=sh.intersects_xy(f.g,xs+a,ys+z)
 flags=np.array([4 if n in {'stone_bricks','smooth_stone','smooth_quartz','polished_andesite','polished_granite','andesite','diorite','polished_diorite','bricks','gray_concrete','light_gray_concrete','stone','dirt_path','gravel','mud_bricks','smooth_sandstone'}or n.endswith(('_slab','_stairs'))else 14 if n in ('grass_block','moss_block','podzol','dirt','coarse_dirt','rooted_dirt','clay','sand')else 7 for n in names],'u1')
 blocked=np.array([n in ('cactus','campfire','soul_campfire','powder_snow','magma_block','cobweb','lava','scaffolding','bamboo','bell','sculk_vein','snow') or n.endswith(('_trapdoor','_button','_pressure_plate','_wall_sign','_fence_gate','_candle','_bed'))for n in names])
 shape=(MX-MN+1,*area.shape)
 state=np.empty(shape,'u1')
 for j,h in enumerate(range(MN,MX+1)):
    g,b,c,d=v[Y0+h:Y0+h+4]
    ok=air[b]&air[c]&floor[g]&~blocked[g]
    price=flags[g]+np.where(area,10,0).astype('u1')
    price[door[b]]=30
    st=stairs[g].astype('u1')
    # Shape codes. 1 is a lower half slab. 2–5 are directed stairs. 6 has a low ceiling.
    typ=np.where(slab[g],1,np.where(st,st+1,np.where(air[d],0,6))).astype('u1')
    state[j]=np.where(ok,(typ<<5)|price,0)
 path=root/'ground_walk.bin'
 with path.open('wb') as out:
    out.write(np.asarray([*area.shape,len(state),896,1472+16,-MN],dtype='<i4').tobytes())
    for layer in state:out.write(layer.tobytes())
 return state
def line(table,paths,x,z,h):
 levels=table.shape[0];path=[];x+=X0;z+=Z0;h-=MN
 if not(0<=z<table.shape[1]and 0<=x<table.shape[2]and 0<=h<levels):return []
 code=int(paths[h,z,x])
 if not code:return []
 direction=list(cardinals.values())
 while 0<code<255:
    path.append((x-X0,h+64+MN-(.5 if table[h,z,x]>>5==1 else 0),z-Z0))
    k=code-1;dx,dz=direction[k//3];x+=dx;z+=dz;h+=k%3-1
    code=int(paths[h,z,x])
    if len(path)>10000:raise RuntimeError('Invalid path to campus origin')
 if code!=255:return []
 path.append((0,64,16))
 return path[::-1]
def compact(pts):
 result=[];prior=None;length=0
 for a,c in zip(pts,pts[1:]):
    delta=tuple(b-d for d,b in zip(a,c));length+=math.sqrt(1+delta[1]**2)
    if delta!=prior:result.append(a)
    prior=delta
 if pts:result.append(pts[-1])
 return result,round(length,1)
def main():
 furnished='furniture'in sys.argv
 p=read('work/furniture_palette')if furnished else read('work/model')['palette']
 v=np.load('work/furniture_reopened.npy'if furnished else 'work/reopened.npy',mmap_mode='r')
 state=prepare(p,v)
 subprocess.run([str((root/'footways.exe').resolve()),'work/ground_walk.bin','work/walk_parents.bin'],check=True)
 paths=np.memmap(root/'walk_parents.bin',dtype='u1',mode='r',shape=state.shape)
 doors=read('work/doors');names={q['ix']:q['n']for q in read('work/footprints')}
 routes=defaultdict(list);rows=[];missing=[];total=0
 for d in doors:
    x,h,z=d['x'],d['y'],d['z'];dx,dz=cardinals[d['face']]
    out=line(state,paths,x+dx,z+dz,h)
    inside=line(state,paths,x,z,h)
    if not out or not inside:
        missing.append((d['ix'],x,z,h));routes[d['ix']].append(None);continue
    if (x,h+64,z) not in out:out.append((x,h+64,z))
    else:out=inside
    nodes,length=compact(out)
    total+=len(nodes)
    idx=d['ix']
    routes[idx].append(dict(m=length,points=nodes))
    rows.append([idx,names[idx],len(routes[idx]),x,h+64,z,length,len(out)-1,min(t[1]for t in out),max(t[1]for t in out)])
 which='furniture'if furnished else 'standard'
 Path('work/footways_'+which+'.json').write_text(json.dumps(routes,separators=(',',':')),encoding='utf8')
 report='audit/二校门至各入口'+('家具版'if furnished else '普通版')+'.csv'
 with Path(report).open('w',encoding='utf-8-sig',newline='')as fp:
    w=csv.writer(fp);w.writerow(['项目编号','名称','门序号','门口 X','脚下 Y','门口 Z','推荐走法约长（游戏米）','水平格数','最低脚下 Y','最高脚下 Y']);w.writerows(rows)
 print('Walks from gate',len(rows),'of',len(doors),'missing',len(missing),missing[:24],'points',total)
if __name__=='__main__':main()
