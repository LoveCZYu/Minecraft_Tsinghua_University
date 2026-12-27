"""Package the offline guide without needing a local server or internet access."""
from pathlib import Path
import base64,json,os
from PIL import Image
static=Path('previews/scene');static.mkdir(exist_ok=True)
db=Path('work/atlas.json').read_text(encoding='utf8')
obj=json.loads(db)
views=json.loads(Path('work/air.json').read_text(encoding='utf8'))
views=[v for v in views if Path('previews/360',v['v']+'.jpg').exists()]
obj['places'][sum(1 for rec in obj['places'] if 'v' in rec):sum(1 for rec in obj['places'] if 'v' in rec)]=views
db=json.dumps(obj,ensure_ascii=False,separators=(',',':'))
pages=obj['places']
ready=0;count=0
for p in pages:
 if 'v' not in p:continue
 k=p['v'];src=Path('previews/360',k+'.jpg')
 if not src.is_file():continue
 w,h=Image.open(src).size
 data=base64.b64encode(src.read_bytes()).decode('ascii')
 (static/(k+'.js')).write_text('receiveView("'+k+'","data:image/jpeg;base64,'+data+'");',encoding='ascii')
 ready+=1;count+=w*h
html=Path('engine/atlas.html').read_text(encoding='utf8')
js=Path('engine/atlas.js').read_text(encoding='utf8')
html=html.replace('__CAMPUS_DATA__',db.replace('</','<\\/'))+js+'\n</script></body></html>\n'
Path('campus.html').write_text(html,encoding='utf8')
Path('work/atlas_compiled.js').write_text(html.split('<script>')[1].split('</script>')[0],encoding='utf8')
print('Offline panoramas:',ready, 'pixels',count)
