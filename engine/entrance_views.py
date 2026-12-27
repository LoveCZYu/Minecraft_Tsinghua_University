"""Choose a sightline and render the actual wall and open approach at every catalogue point."""
from pathlib import Path
import json,math,subprocess,time,sys,collections
import numpy as np
from PIL import Image,ImageDraw
import catalog as C
from walk import codes,cardinals,X0,Y0,Z0
def read(n):return json.loads(Path('work',n+'.json').read_text(encoding='utf8'))
meta=read('model');palette=meta['palette']
vol=np.load('work/reopened.npy',mmap_mode='r')
top=np.load('work/top.npy',mmap_mode='r')[0]
floor,free,door,stair=codes(palette)
see=np.array([free[i] or '_sapling' in k or 'light[' in k for i,k in enumerate(palette)])
head=free & ~door
floor &= np.array([not k.startswith(('bamboo','cactus','campfire','lantern','chain','oak_log','snow[','cobblestone_wall','flower_pot')) for k in palette])
marks=collections.defaultdict(list)
for ent in read('doors'):marks[ent['id']].append(ent)
w,h=704,424
folder=Path('previews/doors');folder.mkdir(exist_ok=True)
path=Path('work/entrycams.json')
def choose(f,e,number):
 x,z=f['x'],f['z'];X,Z,XX,ZZ=f['bounds'];width=min(100,max(XX-X,ZZ-Z))
 if e is None:
    # A roof and its supports are more legible from an oblique view.
    sx=max(7,min(47,int(width*.46+6)));dx,dz=(.78,.63) if ZZ-Z>XX-X else (-.40,.92)
    xx,zz=int(x+sx*dx),int(z+sx*dz);k=max(f['height']+4+int(sx*.39),int(top[zz+Z0,xx+X0])+3,10)
    py=f['height']*.56;kind='俯看';tv=55;clear=True
 else:
    x,z,y=e['x'],e['z'],e['y'];dx,dz=cardinals[e['face']]
    target=np.clip(6.5+width*.13+min(4,f['height']*.14),8,19)
    # Try side steps as well as straight-on views, including a close view in alleys.
    u,d=np.mgrid[-9:10,2:24].reshape(2,-1)
    valid=(np.abs(u)<=d*.83)
    u=u[valid];d=d[valid]
    cx=x+d*dx+u*dz;cz=z+d*dz+u*dx;heights= [y] if y==0 else [y,0]
    if y>0:heights+=list(range(1,y))
    zz0,xx0=cz+Z0,cx+X0;options=[]
    for k in heights:
        r=Y0+k
        ok=floor[vol[r,zz0,xx0]]&head[vol[r+1,zz0,xx0]]&head[vol[r+2,zz0,xx0]]
        ii=np.flatnonzero(ok)
        if not len(ii):continue
        a,b=cx[ii],cz[ii];D=d[ii];U=u[ii]
        score=np.abs(D-target)*.89 + np.abs(U)*.70 + np.maximum(0,7-D)*1.5
        score+=np.where(head[vol[r+3,zz0[ii],xx0[ii]]],0.,6.)
        score+=np.where(top[zz0[ii],xx0[ii]]>k+4,1.6,0.)
        for ht,weight,side in [(2.08,110,0),(1.34,53,0),(3.3,13,0),(2.6,13,-1.7),(2.6,13,1.7),(4.6,4,0),(4.2,3,-3.5),(4.2,3,3.5)]:
            t=np.linspace(0,1,39)[:,None]
            last=np.maximum(.56,1-.78/D)
            t=t*last[None,:]
            xx=(a+.5+(x-a+dz*side)*t+X0).astype('i')
            zz=(b+.5+(z-b+dx*side)*t+Z0).astype('i')
            yy=(k+2.62+(y+ht-k-2.62)*t+Y0).astype('i')
            blocked=~see[vol[yy,zz,xx]]
            score+=weight*blocked.any(axis=0)+blocked.mean(axis=0)*weight
        j=int(score.argmin())
        options.append((float(score[j]),int(a[j]),int(b[j]),k))
    if options:
        cost,xx,zz,k=min(options)
        clear=cost<106;kind='门外' if clear else '近景'
        dist=math.hypot(x-xx,z-zz)
        py=y+2.15+min(3,max(0,(f['height']-3)*.18),dist*.18)
        tv=64 if dist<5 else 56 if dist<10 else 50
    else:
        xx,zz=x+6*dx,z+6*dz;k=max(y+5,int(top[zz+Z0,xx+X0])+2)
        py=y+2.1;kind='俯看';tv=68;clear=False
 dist=math.hypot(x-xx,z-zz)
 ya=math.degrees(math.atan2(xx-x,z-zz));pit=math.degrees(math.atan2(k+2.62-py,dist))
 cam=[int(xx),int(k+64),int(zz),round(ya,1),round(pit,1)]
 sunx=dx*.57+dz*.32;sunz=dz*.57-dx*.32
 tag='b%03d_%02d'%(C.byid[f['id']]['ix'],number)
 job=f'{tag} {w} {h} 6 {xx+.5} {k+2.62} {zz+.5} {x+.5} {py} {z+.5} {tv} 550 {sunx:.3f} .81 {sunz:.3f} 0'
 return dict(tag=tag,c=cam,style=kind,clear=clear,job=job)
def plan():
 out={}
 for f in meta['info']:
    ix=str(C.byid[f['id']]['ix'])
    ex=marks[f['id']]
    out[ix]=[choose(f,e,j+1) for j,e in enumerate(ex or [None])]
 if 'newplan' in sys.argv:
    Path('work/newcams.json').write_text(json.dumps(out,ensure_ascii=False),encoding='utf8')
 else:path.write_text(json.dumps(out,ensure_ascii=False),encoding='utf8')
 print('positions',collections.Counter(r['style'] for rs in out.values() for r in rs))
 return out
def make(out):
 rows=[r for ix,li in sorted(out.items(),key=lambda item:int(item[0])) for r in li]
 rows=[r for r in rows if 'redo' in sys.argv or not (folder/(r['tag']+'.jpg')).is_file()]
 if not rows:return
 jobs=Path('work/doorjobs.txt');jobs.write_text('\n'.join(r['job'] for r in rows)+'\n',encoding='ascii')
 start=time.time()
 with subprocess.Popen(['work/view.exe',str(jobs)],stdout=subprocess.PIPE,bufsize=2**23) as p:
    for j,r in enumerate(rows):
        raw=p.stdout.read(w*h*3)
        im=Image.frombytes('RGB',(w,h),raw)
        im.save(folder/(r['tag']+'.jpg'),quality=89,subsampling=0)
        if j%100==0 or j==len(rows)-1:print(j+1,r['tag'],round(time.time()-start,2),flush=True)
    if p.wait():raise RuntimeError('view.exe')
if __name__=='__main__':
 out=plan() if 'plan' in sys.argv or not path.exists() else read('entrycams')
 if 'refine' in sys.argv:
    new=read('newcams')
    compare={}
    for ix,ls in out.items():
        for j,r in enumerate(ls):
            t=new[ix][j]
            if t['clear'] and r['job']!=t['job']:
                compare.setdefault(ix,[]).append(t);ls[j]=t
    print('updated views',sum(map(len,compare.values())),flush=True)
    sys.argv.append('redo')
    make(compare)
    path.write_text(json.dumps(out,ensure_ascii=False),encoding='utf8')
 elif 'render' in sys.argv:make(out)
