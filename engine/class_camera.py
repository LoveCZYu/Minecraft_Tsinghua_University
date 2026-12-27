"""Select a clear, legal first-person viewpoint for each classroom, and render directly from its saved blocks."""
from pathlib import Path
import json,numpy as np,subprocess,math
from walk import codes
import shapely as S
from PIL import Image,ImageDraw
from collections import Counter
def read(n):return json.loads(Path('work/'+n+'.json').read_text(encoding='utf8'))
rows=read('teaching');meta=read('model');p=meta['palette'];v=np.load('work/reopened.npy',mmap_mode='r')
fl,air,door,stairs=codes(p);eye=air&~door
path=Path('previews/classrooms');path.mkdir(parents=True,exist_ok=True)
W,H=864,504
def camera(r):
 ring=S.Polygon(r['ring']).buffer(.45);x,z,X,Z=map(int,np.rint(ring.bounds));h=r['h'];u,w=np.meshgrid(np.arange(x,X+1),np.arange(z,Z+1))
 mask=S.intersects_xy(ring,u,w)
 floor,low,head=v[h+15:h+18,1472+w,896+u]
 free=eye[head]&mask
 walk=free&eye[low]&fl[floor]
 seats=free&~air[low]
 i,j=r['inside']
 if not walk.any():return [i,h+64,j,180,0]
 allx,allz=u[free],w[free];cand=np.array([u[walk],w[walk]]).T
 seatspts=np.array([u[seats],w[seats]]).T
 centre=np.array([allx.mean(),allz.mean()])
 if len(seatspts)>0:centre=.4*centre+.6*seatspts.mean(axis=0)
 if len(cand)>96:
    inds=np.linspace(0,len(cand)-1,96).astype(int);cand=cand[inds]
 focus=seatspts if len(seatspts)>4 else np.array([allx,allz]).T
 if len(focus)>80:focus=focus[np.linspace(0,len(focus)-1,80).astype(int)]
 # Value clear sightlines to furniture, including low targets within the nearest two desk rows.
 pos=cand[:,None,:];d=focus[None,:,:]-pos
 t=np.linspace(.01,.97,17)[None,None,:,None]
 xy=np.rint(pos[:,:,None,:]+t*d[:,:,None,:]).astype('i')
 valid=eye[v[h+17,1472+xy[:,:,:,1],896+xy[:,:,:,0]]].all(2)
 away=centre-cand;size=np.linalg.norm(away,axis=1)
 toward=(d*away[:,None,:]).sum(2)/np.maximum(.01,np.linalg.norm(d,axis=2)*size[:,None])
 score=((toward>.55)&valid).mean(axis=1)*20+size*.38-((toward<0)&valid).mean(axis=1)*5
 score-=np.minimum(np.linalg.norm(cand-np.array(r['inside']),axis=1),8)*.13
 if r.get('front'):
    bx,bz,face=r['front']
    vx,vz={'north':(0,-1),'south':(0,1),'west':(-1,0),'east':(1,0)}[face]
    aim=np.float64([bx+vx,bz+vz])
    diff=aim-cand
    samples=np.rint(cand[:,None,:]+np.linspace(.01,.98,23)[None,:,None]*diff[:,None,:]).astype('i')
    sight=eye[v[h+17,1472+samples[:,:,1],896+samples[:,:,0]]].all(1)
    score+=sight*5-np.sum(diff*[vx,vz],axis=1)*.42
    centre=.54*centre+.46*aim
 ix=int(score.argmax());cx,cz=map(int,cand[ix])
 dx,dz=centre-[cx,cz]
 if abs(dx)+abs(dz)<.25:dx,dz=np.array(r['door'])-[cx,cz]
 pitch=round(max(3,min(23,math.degrees(math.atan2(.75,max(.5,math.hypot(dx,dz)))))),1)
 return [cx,h+64,cz,round(math.degrees(math.atan2(-dx,dz)),1),pitch]
def main():
 lines=[];cams={};out=[]
 for r in rows:
    k=r['key'];c=camera(r);cams[k]=c;x,y,z,yaw,pit=c
    fy=y-63+1.61;angle=math.radians(yaw);elev=math.radians(pit)
    look=(x+.5-10*math.sin(angle),fy-10*math.tan(elev),z+.5+10*math.cos(angle))
    lines.append(f'{k} {W} {H} 6 {x+.5} {fy} {z+.5} {look[0]} {look[1]} {look[2]} 69 540 .4 .68 .62 0')
    out.append(k)
 Path('work/classcams.json').write_text(json.dumps(cams),encoding='utf8')
 q=Path('work/class_jobs.txt');q.write_text('\n'.join(lines)+'\n',encoding='ascii')
 print('Interior cameras',len(cams),flush=True)
 with subprocess.Popen(['work/view.exe',str(q)],stdout=subprocess.PIPE,bufsize=2**23)as proc:
    for i,k in enumerate(out):
        raw=proc.stdout.read(W*H*3)
        im=Image.frombytes('RGB',(W,H),raw)
        im=im.point([round(255*(j/255.)**.83)for j in range(256)]*3)
        im.save(path/(k+'.jpg'),quality=90,subsampling=0)
        if i%80==0:print('Rendered',i,k,flush=True)
    if proc.wait():raise RuntimeError('interior rendering failed')
if __name__=='__main__':main()
