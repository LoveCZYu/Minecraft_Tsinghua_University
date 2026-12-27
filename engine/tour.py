from shots import make
from pathlib import Path
import json,subprocess,math,time,sys
from PIL import Image
d=Path('previews');d.mkdir(exist_ok=True)
(d/'routes').mkdir(exist_ok=True)
(d/'360').mkdir(exist_ok=True)
r=json.loads(Path('data/routes.json').read_text(encoding='utf8'))
def render(lines,fn):
 if not lines:return
 Path('work/shots.txt').write_text('\n'.join(lines)+'\n',encoding='ascii')
 with subprocess.Popen(['work/view.exe'],stdout=subprocess.PIPE,universal_newlines=True) as job:
    for row in job.stdout:
        name=row.split()[0]
        src=Path('work/'+name+'.ppm')
        # Renderer flushes each file when closing its current output stream.
        for i in range(12):
            try:
                im=Image.open(src);im.load()
                break
            except OSError:time.sleep(.12)
        fn(name,im)
        print(row.strip(),flush=True)
    if job.wait()!=0:raise RuntimeError('render stopped')
def coords(i,j,spot):
 name,x,y,z,yaw,pitch=spot
 side=1 if i in (6,8,3) or (0<yaw<180) else -1
 sun=(.52*side,.74,.67 if abs(yaw)>65 else -.68)
 y1=y-63+1.61
 return name,x+.5,y1,z+.5,math.radians(yaw),math.radians(pitch),*sun
def ordinary():
 lines=[]
 for i,(district,choices) in enumerate(r):
    for j,spot in enumerate(choices):
        name,x,y,z,ay,ap,s,t,u=coords(i,j,spot)
        f=56 if i<=18 else 67
        if spot[0] in ['西馆内院门','西馆二层大厅','LG001','G025','G153','G095','厚德斋门厅']:f=72
        if spot[0]=='北馆服务大厅':f=78
        if spot[0]=='西馆内院门':f=55
        lines.append(f'v{i:02d}{j} 864 504 6 {x} {y} {z} {x-20*math.sin(ay)} {y-20*math.tan(ap)} {z+20*math.cos(ay)} {f} 690 {s} {t} {u} 0')
 def done(k,im):im.save(d/'routes'/(k+'.jpg'),quality=91,subsampling=0)
 render(lines,done)
def pano():
 lines=[]
 for i,(district,choices) in enumerate(r):
    for j,spot in enumerate(choices):
        tag=f'v{i:02d}{j}'
        if (d/'360'/(tag+'.jpg')).is_file() and 'redo' not in sys.argv:continue
        name,x,y,z,ay,ap,s,t,u=coords(i,j,spot)
        h=2048 if i<5 or j<2 else 1536
        params=f'{tag} {h*2} {h} 12 {x} {y} {z} {x} {y} {z-1} -360 745 {s} {t} {u} 0'
        lines.append(params)
 def done(k,im):
    im.save(d/'360'/(k+'.jpg'),quality=91,optimize=True)
 for i in range(0,len(lines),14):render(lines[i:i+14],done)
if __name__=='__main__':
 make()
 if 'thumb' in sys.argv:ordinary()
 if 'pano' in sys.argv:pano()
