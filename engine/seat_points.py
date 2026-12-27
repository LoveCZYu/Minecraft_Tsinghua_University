"""Locate seats next to a reachable aisle by reading the shipped Furniture world.
This works on game geometry only. Room capacities cannot be inferred from the counts here.
"""
import math,json,sys,collections
from pathlib import Path
import numpy as np
from scipy import ndimage as nd
from class_layers import TITLES,ordered,read
from campus_furniture import modseats
from walk import Field,cardinals,codes

def yaw(x,z,u,w):
 return round(math.degrees(math.atan2(x-u,w-z)),2)
def seats(t,foot,p,v,air,chair,walkthrough):
 x,z=np.min(t['ring'],axis=0)-2;X,Z=np.max(t['ring'],axis=0)+2
 h=t['h'];H=h+15
 i,j=t['inside'];bx,bz,sd=t['front']
 dx,dz=cardinals[sd]
 sl=v[H:H+4,1472+z:1473+Z,896+x:897+X]
 # The room is the connected volume inside its walls at eye height. Close every door for this slice.
 desks=np.array(['_desk[' in s for s in p])
 parts,n=nd.label(air[sl[2]]|chair[sl[2]]|walkthrough[sl[2]]|desks[sl[2]])
 inside=parts[j-z,i-x]
 territory=(parts==inside)if inside else np.zeros_like(parts,dtype=bool)
 # Use only matching models inside the shell. Seat and standing cells differ by one metre.
 kinds=[t['fit']['chair']]
 if t['b']==362 and 'swivel'in kinds:kinds.append('pearl')
 chosen={'mcwfurnitures:'+modseats[k]+'_modern_chair'for k in kinds}
 candidates=[];placed=0
 for u,w in t['chairCells']:
    uu=u-x;ww=w-z
    if not(0<=ww<sl.shape[1]and 0<=uu<sl.shape[2]):continue
    y=h+int(chair[sl[2,ww,uu]])
    state=p[v[y+16,w+1472,u+896]]
    if state.split('[')[0]not in chosen:continue
    placed+=1
    if not territory[ww,uu] or not air[v[y+17,w+1472,u+896]]:continue
    forward=state.split('facing=')[-1].split(',')[0].strip(']');fx,fz=cardinals[forward]
    for sx,sz in cardinals.values():
        a,c=u+sx,w+sz
        if (a,c)==tuple(t['door']):continue
        if not air[v[H+1,c+1472,a+896]] or not air[v[H+2,c+1472,a+896]]:continue
        if foot.find(a,h,c,0,True)<0:continue
        if not territory[ww+sz,uu+sx]:continue
        # Prefer farther, centred seats with the board visible above the preceding rows.
        px,pz=bx+.98*dx,bz+.98*dz
        dist=math.hypot(u-bx,w-bz)
        ahead=((bx-u)*fx+(bz-w)*fz)/max(.01,dist)
        xs=np.rint(np.linspace(u,px,19)).astype(int);zs=np.rint(np.linspace(w,pz,19)).astype(int)
        vis=air[v[h+17,zs+1472,xs+896]]
        aisle=int(sx==-fx and sz==-fz)
        score=4.8*ahead+1.07*min(8,dist)+3.2*vis.mean()+1.34*aisle-1.3*(y-h)-.2*max(0,dist-9)
        if y>h:score-=25
        look=yaw(u,w,bx,bz)if dist>=1.9 and ahead>.1 else yaw(u,w,u+fx,w+fz)
        pitch=round(min(9,max(0,math.degrees(math.atan2(.45+(y-h)*.6,max(1,dist))))),1)
        click=round(math.degrees(math.atan2(1.62-(y-h)-.48,1)),1)
        candidates.append((round(score,2),dict(chair=[u,y+64,w],block=state,at=[a,h+64,c,yaw(a,c,u,w),click],look=[look,pitch])))
 candidates.sort(key=lambda q:-q[0])
 return dict(placed=placed,aisle=len({tuple(row['chair'])for _,row in candidates}),choices=[row for _,row in candidates][:7])
def instructions(data):
 # The listed approach is a clear cell beside the selected chair, never a teleport into the seat.
 plain=Path('work/Tsinghua/datapacks/Qinghua/data/qinghua/function')
 furnished=Path('work/Furnished/datapacks/Qinghua/data/qinghua/function')
 actions=plain if not furnished.exists() else furnished
 book=(actions/'classrooms.mcfunction').read_text(encoding='utf8')
 book=book.replace('清华园教室簿','清华园座位簿').replace('清华园 · 教室','清华园 · 座位')
 book=book.replace('qinghua:study/','qinghua:seat/')
 for fn in [furnished]:
    (fn/'seat').mkdir(parents=True,exist_ok=True)
    (fn/'seats.mcfunction').write_text(book,encoding='utf8')
    # Make the second guide page offer both classroom doors and the selected seats.
    guide=(plain/'guide.mcfunction').read_text(encoding='utf8')
    a=guide.index('{"text":"领取教室簿')
    b=guide.index('{"text":"领取电梯目录',a)
    sample=guide[a:b]
    combo=sample.replace('领取教室簿','教室簿').replace(r'\\n\\n','　')+sample.replace('领取教室簿','座位簿').replace('qinghua:classrooms','qinghua:seats')
    (fn/'guide.mcfunction').write_text(guide[:a]+combo+guide[b:],encoding='utf8')
    for key,entry in data.items():
        if not entry['choices']:continue
        x,y,z,heading,pitch=entry['choices'][0]['at']
        (fn/'seat'/(key+'.mcfunction')).write_text(f'tp @s {x+.5} {y} {z+.5} {heading} {pitch}\n',encoding='utf8')
def main():
 v=np.load('work/furniture_reopened.npy',mmap_mode='r');p=read('work/furniture_palette')
 outlines={r['ix']:r['source']for r in read('work/footprints')}
 _,air,door,stairs=codes(p)
 air=air&~door
 chair=np.array(['_chair[' in s for s in p])
 curtain=np.array(['_curtain[' in s for s in p])
 rows=ordered();data={}
 for b in TITLES:
    batch=[r for r in rows if r['b']==b]
    a,z,X,Z=outlines[b]
    foot=Field(v,p,(a-8,z-8,X+8,Z+8),-6,max(0,max(r['h']for r in batch))+4)
    foot.start(tuple(batch[0]['foot']['start']),2)
    for t in batch:data[t['key']]=seats(t,foot,p,v,air,chair,curtain)
    del foot
 print('From entrances',len(data),'rooms, with seats',sum(t['placed']>0 for t in data.values()),'with aisle seats',sum(t['aisle']>0 for t in data.values()))
 print('Review',[(k,t['placed'])for k,t in data.items() if not t['choices']])
 print('Seat positions',sum(t['placed']for t in data.values()),'aisle',sum(t['aisle']for t in data.values()))
 instructions(data)
 Path('work/seat_points.json').write_text(json.dumps(data,separators=(',',':'),default=int),encoding='utf8')
if __name__=='__main__':main()
