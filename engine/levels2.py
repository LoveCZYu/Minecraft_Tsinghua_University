"""Inventory of floor areas that connect to entrances; reported per measured outline, with room for manual exceptions."""
import sys
from walk import *
import catalog as C
from geo import buildings
from portals import annexes
byid={f.id:f for f in buildings}
def check(meta,v,aux):
 records={}
 for f in meta['info']:
    k=C.byid[f['id']]['ix']
    if k in annexes or f['id'] not in byid:continue
    if not f['entry'] or f['method'] in ('专项重建','施工区示意','专门建模','地上四层、地下两层与舞台塔','主翼四层，角部五层','校门附属'):continue
    fc=byid[f['id']];gs=aux['levels'].get(str(f['id']),[])[:-1]
    if len(gs)<2:continue
    x1,z1,X,Z=f['bounds'];b=(x1-4,z1-4,X+4,Z+4)
    x,z,side=f['entry']
    field=Field(v,meta['palette'],b,min(gs)-1,max(gs)+2,lifts=aux['elevators'])
    start=field.find(x,0,z,2)
    if start<0:
        records[k]=[0,gs,[],gs];continue
    a=field.loc[field.cc==field.cc[start]]
    m=np.zeros((b[3]-b[1]+1,b[2]-b[0]+1),np.uint8)
    cv2.fillPoly(m,[fc.ring-np.int32(b[:2])]+[np.rint(t.coords).astype('i')-np.int32(b[:2]) for t in fc.g.interiors],1)
    mask=cv2.erode(m,np.ones((3,3),'u1'))
    a=a[mask[a[:,2]-b[1],a[:,0]-b[0]]>0]
    cells=[int((a[:,1]==i).sum()) for i in gs]
    inaccessible=[lev for lev,s in zip(gs,cells) if s<min(9,max(3,int(fc.g.area*.04)))]
    records[k]=[int(len(a)),gs,cells,inaccessible]
 bads=[i for i,s in records.items() if s[-1]]
 print('Multi-level outlines',len(records),'floors',sum(len(i[1]) for i in records.values()),'vertical access to review',len(bads),sum(len(i[-1]) for i in records.values()))
 print('cases',bads[:95])
 print('examples',[(i,C.byix[i]['n'],records[i])for i in bads[:7]])
 Path('work/levels.json').write_text(json.dumps(records,ensure_ascii=False),encoding='utf8')
if __name__=='__main__':check(*files())
