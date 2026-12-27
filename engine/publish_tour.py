"""Produce a light browser tour or a full-resolution, server-free archive from the exported map."""
import sys, json, base64, io, os, zipfile, shutil
from pathlib import Path
from PIL import Image
from concurrent.futures import ThreadPoolExecutor
WEB=Path('docs/tour')
local=Path('work/offline/Tsinghua-Guide')
images=Path('previews')
pages=('walk.html','routes.html','campus.html','catalog.html','lifts.html','清华园全图.png','资料来源.txt')
def webpicture(path):
 target=WEB/path
 kind=path.parent.name
 if kind=='360':
    target=WEB/images/'scene'/(path.stem+'.js')
 if target.exists() and target.stat().st_mtime>=path.stat().st_mtime:return
 with Image.open(path) as original:
    s={'doors':(480,289),'lettering':(600,338),'rooms':(640,374),'classrooms':(720,420),'seatviews':(960,540),'routes':(688,402),'360':(2048,1024)}[kind]
    original.thumbnail(s,Image.Resampling.LANCZOS)
    if kind=='360':
        buf=io.BytesIO()
        original.save(buf,format='WEBP',quality=83,method=4)
        data=base64.b64encode(buf.getvalue()).decode('ascii')
        target.write_text('receiveView("'+path.stem+'","data:image/webp;base64,'+data+'");',encoding='ascii')
    else:
        original.save(target,quality=78 if kind=='doors' else 82,optimize=True)
def site():
 WEB.mkdir(exist_ok=True,parents=True)
 (WEB/images).mkdir(exist_ok=True)
 for n in pages:shutil.copyfile(n,WEB/n)
 for n in ['campus.webp']:shutil.copyfile(images/n,WEB/images/n)
 for n in ['floors']:shutil.copytree(images/n,WEB/images/n,dirs_exist_ok=True)
 shutil.copytree('audit',WEB/'audit',dirs_exist_ok=True)
 for cat in ['routes','rooms','classrooms','seatviews','lettering','doors','360']:
    (WEB/images/('scene' if cat=='360' else cat)).mkdir(exist_ok=True)
    with ThreadPoolExecutor(4)as pool:list(pool.map(webpicture,(images/cat).glob('*.jpg')))
    print(cat,'ready',flush=True)
 print('Web MB',round(sum(p.stat().st_size for p in WEB.rglob('*') if p.is_file())/1e6,1))
def offline():
 public=Path('docs')
 dst=local/'tour';dst.mkdir(exist_ok=True,parents=True)
 for n in pages:shutil.copyfile(n,dst/n)
 for n in ['CREDITS.md','PLAY.md','LICENSE','ALIGNMENT.md']:shutil.copyfile(n,local/n)
 for n in ('index.html','main.css','main.js','favicon.svg'):
    shutil.copyfile(public/n,local/n)
 for n in ('media','assets'):
    shutil.copytree(public/n,local/n,dirs_exist_ok=True)
 shutil.copytree('audit',dst/'audit',dirs_exist_ok=True)
 (dst/images).mkdir(exist_ok=True)
 shutil.copyfile(images/'campus.webp',dst/images/'campus.webp')
 for n in ['routes','rooms','classrooms','seatviews','lettering','doors','floors','scene']:
    if (images/n).is_dir():shutil.copytree(images/n,dst/images/n,dirs_exist_ok=True)
    elif n=='seatviews'and (WEB/images/n).is_dir():shutil.copytree(WEB/images/n,dst/images/n,dirs_exist_ok=True)
 out=Path('releases')/'Tsinghua-Offline-Guide.zip'
 with zipfile.ZipFile(out,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=4)as zip:
    for f in sorted(local.rglob('*')):
        if f.is_file():
            kind=zipfile.ZIP_STORED if f.suffix.lower() in ('.mp4','.webp','.jpg','.png','.woff2') else zipfile.ZIP_DEFLATED
            zip.write(f,'Tsinghua-Guide/'+f.relative_to(local).as_posix(),compress_type=kind)
 print('Guide MB',round(out.stat().st_size/1e6,2))
if __name__=='__main__':
 if 'web'in sys.argv:site()
 if 'offline'in sys.argv:offline()
