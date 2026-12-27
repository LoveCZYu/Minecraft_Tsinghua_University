"""Perspective views for wall-by-wall inspection. A camera may be several metres above grade."""
from pathlib import Path
import json, math,sys,subprocess,numpy as np
from PIL import Image,ImageDraw
from walk import cardinals,codes,Y0,Z0,X0
def load(n):return json.loads(Path('work/'+n+'.json').read_text(encoding='utf8'))
p=load('model')['palette'];surface,clear,door,_=codes(p);clear&=~door
v=np.load('work/reopened.npy',mmap_mode='r');entries=load('facades')
directory=Path('previews/lettering');directory.mkdir(exist_ok=True)
def plan():
 hidden=[];lines=[];picks=[]
 better=load("cameraFix") if Path("work/cameraFix.json").exists() and "plan" not in sys.argv else {}
 for ix,building,text,typ,why,x,y,z,d in entries:
    if not text or not d:continue
    if len(sys.argv)>1 and 'plan' not in sys.argv and str(ix) not in sys.argv[1:]:continue
    y-=63;dx,dz=cardinals[d] if isinstance(d,str) else (-math.sin(math.radians(d)),math.cos(math.radians(d)));u,w=dz,-dx
    target=np.clip(len(text)*.68+5,6,15)
    if ix in (193,194,244,254,357,367,376):target=17
    if ix in (231,230):target=10
    a,b,c=np.mgrid[-6:7,2:23,0:3].reshape(3,-1)
    h=np.array([2.62,max(3.8,y-.72),y+.22])[c]
    keep=np.abs(a)<b*.74;a=a[keep];b=b[keep];h=h[keep];c=c[keep]
    px=x+dx*b+u*a;pz=z+dz*b+w*a
    score=np.abs(b-target)+np.abs(a*.76)+c*.97
    tt=np.linspace(.04,1.,35)[None,:]
    for off,wt in [(0,140),(-1.1,32),(1.1,32),(-2.4,9),(2.4,9)]:
        xx=(x+dx*.09+u*off+(px-x-u*off)[:,None]*tt+X0).astype('i')
        zz=(z+dz*.09+w*off+(pz-z-w*off)[:,None]*tt+Z0).astype('i')
        yy=(y+.29+(h-y-.29)[:,None]*tt+Y0).astype('i')
        block=~clear[v[yy,zz,xx]]
        score+=wt*(block.any(axis=1)+block.mean(axis=1))
    j=score.argmin();a,b,height=px[j],pz[j],h[j]
    if str(ix) in better:a,height,b=better[str(ix)]
    if score[j]>100:hidden.append(ix)
    fov=np.clip(38+target*.1,36,50)
    if ix in (231,230,193):fov=41
    width=max(2.95,len(text)*.61)
    fov=max(fov,min(76,math.degrees(2*math.atan(width*.40/max(.8,math.hypot(x-a,z-b))))))
    k='f%03d'%ix
    picks.append([ix,k]);lines.append(f'{k} 800 450 6 {a} {height} {b} {x} {y+.25} {z} {fov} 520 {dx*.65+dz*.33} .83 {dz*.65-dx*.33} 0')
 print('Signs',len(lines),'possible obstruction',len(hidden),hidden,flush=True)
 jobs=Path('work/fronts.txt');jobs.write_text('\n'.join(lines)+'\n',encoding='ascii')
 if 'plan' in sys.argv:return
 with subprocess.Popen(['work/view.exe',str(jobs)],stdout=subprocess.PIPE,bufsize=2**23) as proc:
    for n,(ix,key) in enumerate(picks):
        raw=proc.stdout.read(800*450*3)
        im=Image.frombytes('RGB',(800,450),raw)
        im.save(directory/(key+'.jpg'),quality=90,subsampling=0)
        if n%100==0:print(n,key,flush=True)
    if proc.wait():raise RuntimeError('renderer')
if __name__=='__main__':plan()
