"""Portal catalogue and pedestrian approach statistics from the actual generated terrain."""
from walk import *
import catalog as C
from collections import defaultdict
from geo import buildings,Point
fbyid={f.id:f for f in buildings}
relaxed=C.bridge|C.shelter|{95,253,255,306,382,410,613}
raising={232,254,339,357,367,315,326,193,228,233,376,682,570,244,194}
dircn={'east':'东','south':'南','north':'北','west':'西'}
def extract(m,v,v2):
 p=m['palette'];fl,air,door,st=codes(p)
 original={i['id']:i for i in m['info']}
 # Flat commuter footprint. Doors count as walkable if they can be opened, closed walls never do.
 ft=fl[v[Y0]]&air[v[Y0+1]]&air[v[Y0+2]]
 n,cc,stats,centroids=cv2.connectedComponentsWithStats(ft.astype('u1'),connectivity=4)
 main=int(cc[Z0+10,X0])
 msize=stats[:,cv2.CC_STAT_AREA]
 # Component sizes excluding closed ground doors distinguish entry vestibules from isolated doors.
 bars=ft&~door[v[Y0+1]]
 _,zones,ls,_=cv2.connectedComponentsWithStats(bars.astype('u1'),connectivity=4)
 sizes=ls[:,cv2.CC_STAT_AREA]
 results=defaultdict(list)
 for eid,x,y,z,face,width,source in v2['doors']:
    row=original[eid];ix=C.byid[eid]['ix'];f=fbyid[eid]
    dx,dz=cardinals[face]
    options=[]
    for t in list(range(-(width//2),width+1))+[-1,-2,2]:
        u=x+abs(dz)*t;w=z+abs(dx)*t
        cross=[];bad=[]
        for k in range(-3,5):
            zx=w+dz*k+Z0;xx=u+dx*k+X0;col=v[y+Y0:y+Y0+3,zx,xx]
            standing=bool(air[col[1]] and air[col[2]] and fl[col[0]])
            cross.append(standing)
            if not standing:bad.append((k,','.join(p[t].split('[')[0] for t in col[1:] if not air[t]) or '无平地'))
        block=int(v[Y0+y+1,w+Z0,u+X0])
        isdoor=bool(door[block])
        mapped=bool(cross[3])
        a=cc[w+Z0,u+X0] if y==0 and mapped else 0
        leaves=zones[w-dz+Z0,u-dx+X0]
        outward=zones[w+dz+Z0,u+dx+X0]
        indoor=int(sizes[leaves] if leaves else 0)
        outdoor=int(sizes[outward] if outward else 0)
        level=4 if a==main else 3 if a and msize[a]>1800 else 2 if a and msize[a]>150 else 1 if a else 0
        accessible=all(cross[2:5]) and (y!=0 or indoor>=3)
        if width<=2 and isdoor==False and t not in (0,1):continue
        score=100*int(accessible)+int(isdoor)*21+int(mapped)*24+level*9+sum(cross)-abs(t)*6
        options.append((score,dict(id=eid,ix=ix,x=u,z=w,y=y,face=face,width=width,door=isdoor,reach=level,straight=all(cross[1:6]),ok=accessible,inside=indoor,outside=outdoor,bad=bad,origin=[x,z],detail=source)))
    result=max(options,key=lambda o:o[0])[1]
    results[eid].append(result)
 return results
def save():
 m,v,ex=files();q=extract(m,v,ex)
 rlist=list(sum(q.values(),[]))
 Path('work/doors.json').write_text(json.dumps(rlist,ensure_ascii=False),encoding='utf8')
 print('Entrances',len(rlist),'through',sum(r['ok'] for r in rlist),'gate',sum(r['door'] for r in rlist),'by reach',collections.Counter(r['reach'] for r in rlist))
 print('No usable ground entry',len([k for k,r in q.items() if not any(d['ok'] for d in r)]),[(C.byid[k]['ix'],r[0]['bad'][:2]) for k,r in q.items() if not any(d['ok'] for d in r)][:20])
 print('Sealed ground components',len([k for k,r in q.items() if not any(d['reach']>=3 for d in r)]),[C.byid[k]['ix'] for k,r in q.items() if not any(d['reach']>=3 for d in r)][:35])
 print('problem examples',[(r['ix'],r['x'],r['z'],r['bad'][:3]) for r in rlist if not r['ok']][:12])
if __name__=='__main__':save()
