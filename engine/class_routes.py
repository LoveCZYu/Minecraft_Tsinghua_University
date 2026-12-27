"""Readback paths from each building entrance to the teaching rooms shown in the new directory."""
from walk import *
import catalog as C
from geo import buildings
F={C.num(e):e for e in buildings if e.id in C.byid}
def walkrooms():
 m,v,aux=files();rec={a['id']:a for a in m['info']};rooms=json.loads(Path('work/teaching.json').read_text(encoding='utf8'))
 data={};clusters={};fl,passable,doors,stair=codes(m['palette'])
 for b in sorted(set(t['b']for t in rooms)):
    f=F[b];item=rec[f.id];x,z,side=item['entry'];dx,dz=cardinals[side]
    a,c,X,Z=f.bounds.tolist();group=[t for t in rooms if t['b']==b]
    hmax=max(0,max(t['h']for t in group))+4
    ff=Field(v,m['palette'],(a-8,c-8,X+8,Z+8),-6,hmax,lifts=aux['elevators'])
    source=(x,0,z)
    ff.start(source,2)
    foot=Field(v,m['palette'],(a-8,c-8,X+8,Z+8),-6,hmax)
    foot.start(source,2)
    cabin=Field(v,m['palette'],(a-8,c-8,X+8,Z+8),-6,hmax,lifts=aux['elevators'],stairs_allowed=False)
    cabin.start(source,2)
    problems=[]
    for r in group:
        h=r['h'];u,w=r['inside'];g,k=r['door'];j,l=r['outside']
        chosen=ff.target((u,h,w))
        inside=(ff.index(u,h,w)>=0)
        doorok=bool(ff.index(g,h,k)>=0)
        outside=ff.index(j,h,l)>=0
        if not chosen or not doorok or not outside:
            problems.append([r['cn'],h,int(inside),int(doorok),int(outside),ff.index(u,h,w)])
        r['path']=chosen;r['building']=item['name']
        r['foot']=foot.target((u,h,w));r['cabin']=cabin.target((u,h,w))
        if chosen:
            # The route enters through a model aperture, not a survey of building access.
            r['d']=int(round(chosen['length']))
        data[r['key']]=r
    print(b,f.name,len(group),'rooms',len(problems),'issues',problems[:6])
    clusters[b]=problems
    del ff,foot,cabin
 print('Total',len(data),'reached',sum(bool(t['path'])for t in data.values()),'aperture or approach issues',sum(len(v)for v in clusters.values()))
 Path('work/classpaths.json').write_text(json.dumps(data,ensure_ascii=False),encoding='utf8')
 Path('work/classissues.json').write_text(json.dumps(clusters,ensure_ascii=False),encoding='utf8')
if __name__=='__main__':walkrooms()
