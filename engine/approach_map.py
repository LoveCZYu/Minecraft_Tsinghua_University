"""Connect the numbered doorway photographs to the walk graph and building-level directory."""
from pathlib import Path
import json
def load(k):return json.loads(Path('work/'+k+'.json').read_text(encoding='utf8'))
a=load('footways_standard')
b=load('footways_furniture') if Path('work/footways_furniture.json').exists()else a
records=load('ledger')
entries={};paired=0
for t in records:
 ix=t['i'];k=str(ix)
 if not t['entries']:continue
 if k not in a or k not in b:continue
 routes=[]
 for i,pt in enumerate(t['entries']):
    def route(item):
        if not item:return None
        out=item['points']
        if out[-1]!=pt[:3]:raise RuntimeError('Door index and route differ at '+k)
        return [value for point in out for value in point]
    plain=route(a[k][i]);other=route(b[k][i])
    if plain and other:paired+=1
    routes.append(dict(dir=pt[3],kind=pt[4],est=pt[7],remarks=pt[6],pos=pt[:3],cam=t['vs'][i][1],image=t['vs'][i][0],path=plain,alt=None if other==plain else other))
 levels='t'+str(ix) if t.get('study') else 'lib' if ix in (230,231,233) else 'qz' if t['zone']=='水磨园区' else 'gym' if ix==194 else 'lan' if ix==542 else None
 entries[ix]=dict(id=ix,name=t['t'],zone=t['zone'],found=t['k'],x=t['x'],z=t['z'],main=t['main'],ways=routes,study=levels)
print('Walk directory',len(entries),'outlines with doors,',paired,'paired routes')
html=Path('engine/approach.html').read_text(encoding='utf-8-sig')
html=html.replace('__DIRECTORY__',json.dumps(entries,ensure_ascii=False,separators=(',',':')).replace('</','<\\/'))
Path('walk.html').write_text(html,encoding='utf8')
Path('work/approach.js').write_text(html.split('<script>')[1].split('</script>')[0],encoding='utf8')
