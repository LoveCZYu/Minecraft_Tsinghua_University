"""Optional Fabric world. Only block IDs go into the map, never external binaries, models or textures.
Run from the root of a clean build after the standard world and route pass.
"""
from pathlib import Path
from collections import Counter,defaultdict
from itertools import groupby
import json,os,csv,shutil,zipfile,sys
import numpy as np
import nbtlib
from campus_furniture import modseats,moddesks
folder=Path('work/Furnished');plain=Path('work/Tsinghua')
def load(f):return json.loads(Path(f+'.json').read_text(encoding='utf8'))
def sibling_pack():
 # Most furniture uses stock visuals. These reserved slots give lecture seats their local colours.
 seats={v+'_modern_chair':'chair_'+key for key,v in modseats.items()}
 desks={pr+v+'_modern_desk':key for key,v in moddesks.items() for pr in ('','stripped_')}
 with zipfile.ZipFile(plain/'resources.zip')as source,zipfile.ZipFile(folder/'resources.zip','w',compression=zipfile.ZIP_DEFLATED)as target:
    for item in source.namelist():target.writestr(item,source.read(item))
    for name,model in {**seats,**desks}.items():
        variants={}
        for face,turn in zip(('north','east','south','west'),(0,90,180,270)):
            if name in desks and turn>=180:continue
            offset=180 if name in desks and not name.startswith('stripped_')else 0
            variants['facing='+face]=dict(model='qinghua:block/v2_'+model,y=(turn+offset)%360)
        target.writestr('assets/mcwfurnitures/blockstates/'+name+'.json',json.dumps(dict(variants=variants)))
def catchments():
 from geo import buildings
 import catalog as C
 import shapely as S
 names=load('work/footprints')
 zone=np.zeros((2560,2176),'u2')
 for item in sorted([b for b in buildings if b.id in C.byid],key=lambda f:-f.g.area):
    a,z,X,Z=map(int,item.bounds)
    part=zone[z+1472:Z+1473,a+896:X+897]
    yy,xx=np.indices(part.shape)
    part[S.intersects_xy(item.g,xx+a,yy+z)]=C.num(item)
 return names,zone
def write_registry(names,tally):
 with Path('audit/家具布置.csv').open('w',encoding='utf-8-sig',newline='')as fp:
    w=csv.writer(fp);w.writerow(['项目编号','建筑名或位置','按平面归入的可坐椅','沙发段','桌','床头柜','双层窗帘组','备注'])
    for q in names+[{'ix':0,'n':'未归入平面轮廓的位置'}]:
        numbers=tally[q['ix']]
        w.writerow([q['ix'],q['n'],*[numbers[i]for i in ('chair','sofa','desk','drawer','curtain')],'游戏摆放量，地下及连廊按正上方轮廓归入。不是现实座位清单。'])
def substitute():
 from fine import seating,furn,opp,dirs
 source=np.load('work/volume.npy',mmap_mode='r')
 v=np.lib.format.open_memmap('work/furniture_volume.npy',mode='w+',dtype=source.dtype,shape=source.shape)
 meta=load('work/model');p=meta['palette'].copy()
 ids={s:i for i,s in enumerate(p)};N=len(p)
 names,zone=catchments()
 kinds={};tally=defaultdict(Counter);sample=defaultdict(list)
 def putstate(n,kind):
    if n not in ids:ids[n]=len(p);p.append(n)
    kinds[ids[n]]=kind
    return ids[n]
 def state(block,face,props=''):
    return block+'[facing='+face+props+']'
 sub=np.arange(N,dtype='u2')
 for k,alias in seating.items():
    for face in dirs:
        i=ids.get(state(alias,face))
        if i is None:continue
        if k in modseats:block=state('mcwfurnitures:'+modseats[k]+'_modern_chair',face)
        elif k in ('oak','red','white','lounge'):
            wood=dict(oak='oak',red='crimson',white='birch',lounge='dark_oak')[k]
            block=state('another_furniture:'+wood+'_chair',face,',tucked=false,variant=1')
        else:
            block=state('mcwfurnitures:'+('dark_oak_modern_chair'if k=='blue'else 'birch_chair'),face)
        sub[i]=putstate(block,'chair')
 for key,alias in furn.items():
    for face in dirs:
        i=ids.get(state(alias,face))
        if i is None:continue
        # Macaw desks encode the two axes only. Opposite lecture rows use the other wood slot.
        axis='north'if face in ('north','south')else 'east'
        prefix='stripped_' if face!=axis else ''
        if key in moddesks:sub[i]=putstate(state('mcwfurnitures:'+prefix+moddesks[key]+'_modern_desk',axis,',connection=single'),'desk')
        if key=='desk':sub[i]=putstate(state('mcwfurnitures:oak_desk',axis,',connection=single'),'desk')
        if key=='nightstand':sub[i]=putstate(state('mcwfurnitures:birch_drawer',face,',connection=single'),'drawer')
        if key=='sofa':sub[i]=putstate(state('another_furniture:orange_sofa',face,',type=single'),'sofa')
 roles=sorted(set(kinds.values()));kindnames=np.array(['']*len(p),dtype='U12')
 for i,k in kinds.items():kindnames[i]=k
 print('Applying optional furniture states',len(kinds),'of',len(p),flush=True)
 for j,src in enumerate(source):
    if j>85:v[j]=src;continue
    v[j]=sub[src]
    zw,xw=np.nonzero(v[j]>=N)
    if not len(xw):continue
    idx=zone[zw,xw];bids=v[j,zw,xw];what=kindnames[bids]
    for role in roles:
        part=idx[what==role]
        if len(part)==0:continue
        counts=np.bincount(part)
        for number in np.flatnonzero(counts):tally[int(number)][role]+=int(counts[number])
    for b in (230,231,233,542,244,352,361,362,354,355,462,235,335,336,358,570,17,65,340,339,581,345,580):
        sel=np.flatnonzero((what=='chair')&(idx==b))
        for i in sel[::max(1,len(sel)//100)]:
            x,z=int(xw[i])-896,int(zw[i])-1472
            sample[str(b)].append([x,j+48,z,p[bids[i]]])
    if j<16:
        for i in np.flatnonzero((what=='chair')&(xw<317)&(zw>=1050)&(zw<=1335)):
            sample['shuimo'].append([int(xw[i])-896,j+48,int(zw[i])-1472,p[bids[i]]])
 # Curtains occupy only empty cells high on side walls, never a doorway or a planned path.
 omit=set();panels=[]
 rooms=load('work/classpaths')
 reserved=set()
 for r in rooms.values():
    for candidate in ('path','foot','cabin'):
        path=r.get(candidate)
        if not path:continue
        for (x,h,z),(a,t,c) in zip(path['nodes'],path['nodes'][1:]):
            dist=max(1,abs(a-x),abs(c-z),abs(h-t))
            for i in range(dist+1):
                reserved.add((x+(a-x)*i//dist,h+(t-h)*i//dist,z+(c-z)*i//dist))
 for r in rooms.values():
    for x,y,z,f,shade,display in r['curtains']:
        ii=y+15;zz=z+1472;xx=x+896
        if (x,y-2,z) in reserved or any(v[ii:ii+2,zz,xx]):continue
        if '_chair[' in p[v[ii-1,zz,xx]]:continue
        if any((x,z)==tuple(r[s])for s in ('door','inside','outside')):continue
        for inc,vert in enumerate(('down','up')):
            v[ii+inc,zz,xx]=putstate(state('another_furniture:'+shade+'_curtain',f,',vertical='+vert+',horizontal=single,open=false'),'curtain')
        panels.append([x,y+63,z,f,shade,r['key']])
        omit.update([display,display+1]);tally[int(zone[zz,xx])]['curtain']+=1
 for x,y,z in load('work/atrium'):
    if p[v[15+y,1472+z,896+x]]!='purple_wool':continue
    v[15+y,1472+z,896+x]=putstate('another_furniture:purple_stool','chair')
    tally[268]['chair']+=1
 v.flush()
 data=dict(counts=sum(tally.values(),Counter()),sample=sample,curtains=panels,omitted=sorted(omit))
 Path('work/placedFurniture.json').write_text(json.dumps(data,ensure_ascii=False),encoding='utf8')
 Path('work/furniture_palette.json').write_text(json.dumps(p),encoding='utf8')
 write_registry(names,tally)
 print('Mod placement',data['counts'],'outlines with chairs',sum(1 for i,t in tally.items() if i and t['chair']),flush=True)
def export():
 import nbtworld as n
 os.environ['QH_FURNISHED']='1'
 n.read();n.prepare()
 omit=set(load('work/placedFurniture')['omitted'])
 n.meta['details']=[line for i,line in enumerate(n.meta['details'])if i not in omit]
 n.writeblocks(folder)
 n.writeentities(folder)
 sibling_pack()
 level=nbtlib.load(folder/'level.dat')
 level['Data']['LevelName']=nbtlib.String('清华园 · 家具漫游')
 level.save()
 print('Written',folder,flush=True)
def main():
 for path in (plain,folder):
    if any((path/p).exists() for p in ('session.lock','playerdata','level.dat_old')):raise SystemExit('A save has been played. Use a clean output directory.')
 if 'export'not in sys.argv:substitute()
 if 'plan'not in sys.argv:
    shutil.copytree(plain,folder,dirs_exist_ok=True)
    export()
if __name__=='__main__':main()
