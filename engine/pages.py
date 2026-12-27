from pathlib import Path
def embed(template,source,target):
 html=Path('engine',template+'.html').read_text(encoding='utf-8-sig')
 data=Path('work',source+'.json').read_text(encoding='utf8')
 html=html.replace('__DATABASE__',data.replace('</','<\\/'))
 Path(target+'.html').write_text(html,encoding='utf8')
 Path('work',template+'.js').write_text(html.split('<script>')[1].split('</script>')[0],encoding='utf8')
if __name__=='__main__':
 embed('routeguide','ways','routes')
 embed('ledger','ledger','catalog')
 import json
 data=json.loads(Path('work/lifts.json').read_text(encoding='utf8'))
 records=json.loads(Path('work/ledger.json').read_text(encoding='utf8'))
 for row in data:
    b=records[row['ix']-1]
    row.update(t=b['t'],zone=b['zone'],pic=b['vs'][b['main']][0])
 Path('work/liftguide.json').write_text(json.dumps(data,ensure_ascii=False,separators=(',',':')),encoding='utf8')
 embed('lifts','liftguide','lifts')
