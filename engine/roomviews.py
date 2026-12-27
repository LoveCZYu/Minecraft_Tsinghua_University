"""Interior views, separate from the room book's door coordinates."""
from room_bounds import room_boxes
from walk import codes,cardinals,X0,Y0,Z0
from pathlib import Path
from PIL import Image, ImageDraw
import json, math, numpy as np, subprocess,collections,sys
def get(t):return json.loads(Path(t+'.json').read_text(encoding='utf8'))
p=get('work/model')['palette'];v=np.load('work/reopened.npy',mmap_mode='r');rooms=get('data/rooms')
floor,walk,door,stair=codes(p);clear=walk&~door
out=Path('previews/rooms');out.mkdir(exist_ok=True)
def setup():
 entries={}
 for code,(x,z,X,Z) in sorted(room_boxes().items()):
    name,ox,y,oz,_,_=rooms[code];base=y-64
    cs=[];middle=np.array([(x+X)/2,(z+Z)/2])
    cells=[]
    for u in range(x+1,X):
        for w in range(z+1,Z):
            a,b,c=v[base+15:base+18,w+1472,u+896]
            if floor[a] and clear[b] and clear[c]:cs.append([u,w])
            if not walk[b] and clear[c]:cells.append([u,w])
    # A tight room is best recorded just inside its door.
    if not cs:
        cs=[[u,w] for u in range(x+1,X) for w in range(z+1,Z) if clear[v[base+17,w+1472,u+896]]]
    if not cs:continue
    chairs=np.array(cells).reshape(-1,2)
    def quality(q):
        width,height=X-x,Z-z
        score=math.dist(q,middle)*2.25
        if code.startswith('LG'):
            score+=.19*(q[1]-z if height>=width else q[0]-x)
        if (q[0],q[1]) in cells:score-=4
        if len(cells)>0:
            delta=chairs-q
            dd=delta@(middle-q)/np.maximum(.1,np.linalg.norm(delta,axis=1)*np.linalg.norm(middle-q))
            score+=np.sum((dd>.57)&(np.linalg.norm(delta,axis=1)>=1.35))*.8
            score-=np.sum((np.linalg.norm(delta,axis=1)<1.1))*.23
        return score+.02*math.dist(q,(ox,oz))
    u,w=max(cs,key=quality)
    obj=middle*.6+np.mean(chairs,axis=0)*.4 if len(cells) else middle
    if np.linalg.norm(obj-[u,w])<.5:obj=np.array([ox,oz])
    yaw=round(math.degrees(math.atan2(u-obj[0],obj[1]-w)),1)
    pit=max(6,min(25,round(math.degrees(math.atan2(.63,math.dist((u,w),obj))),1)))
    entries[code]=[u,y,w,yaw,pit]
 Path('work/roomcams.json').write_text(json.dumps(entries,ensure_ascii=False),encoding='utf8')
 return entries
def render(entries):
 jobs=[];names=[];W,H=864,504
 for code,(u,y,w,yaw,pit) in entries.items():
    if (out/(code+'.jpg')).exists() and 'redo' not in sys.argv:continue
    yy=y-63+1.61;s=math.radians(yaw);t=math.radians(pit)
    line=f'{code} {W} {H} 8 {u+.5} {yy} {w+.5} {u+.5-10*math.sin(s)} {yy-10*math.tan(t)} {w+.5+10*math.cos(s)} 75 680 .45 .68 .58 0'
    jobs.append(line);names.append(code)
 if jobs:
    queue=Path('work/roomqueue.txt');queue.write_text('\n'.join(jobs)+'\n',encoding='ascii')
    with subprocess.Popen(['work/view.exe',str(queue)],stdout=subprocess.PIPE,bufsize=2**23) as proc:
        for i,name in enumerate(names):
            im=Image.frombytes('RGB',(W,H),proc.stdout.read(W*H*3))
            im=im.point([round((x/255)**.82*255) for x in range(256)]*3)
            im.save(out/(name+'.jpg'),quality=91,subsampling=0)
        if proc.wait():raise RuntimeError('renderer')
def general(entries):
 routes=get('data/routes')
 for j,pt in enumerate(routes[6][1]):
    routes[6][1][j]=[pt[0],*entries[pt[0]]]
 for i,j,pose in [(3,3,[42,64,249,0,-10]),(4,4,[-662,58,-284,90,-6]),(5,1,[-728,52,-394,-29,5]),(9,3,[738,59,-694,-137,7]),(9,4,[692,59,-712,180,-5]),(13,3,[-271,64,-208,180,-10]),(24,5,[472,64,-1093,-161,-7])]:
    routes[i][1][j]=[routes[i][1][j][0],*pose]
 if routes[13][1][2][1]<0:routes[13][1][2]=['闻馨园 · 观畴园西南角',-182,64,-620,180,-8]
 Path('data/routes.json').write_text(json.dumps(routes,ensure_ascii=False),encoding='utf8')
def overview():
 im=Image.new('RGB',(1224,12*80),'white');d=ImageDraw.Draw(im)
 for j,k in enumerate(sorted(list(out.glob('*.jpg')))):
    x=j%11*111;y=j//11*80;ph=Image.open(k);ph.thumbnail((110,64));im.paste(ph,(x,y));d.text((x+2,y+64),k.stem,fill='black')
 im.save('work/allrooms.jpg',quality=92)
if __name__=='__main__':
 entries=setup()
 print('rooms',len(entries),'no camera',sorted(set(rooms)-set(entries)),flush=True)
 if 'render' in sys.argv:render(entries);overview()
 if 'guide' in sys.argv:general(entries)
