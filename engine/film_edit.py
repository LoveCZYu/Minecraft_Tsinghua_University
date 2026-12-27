"""Edit the campus film from 3-D renders and, optionally, an in-game image sequence and original score."""
import sys,math,subprocess,json,os,time,argparse
from pathlib import Path
from functools import lru_cache
from PIL import Image,ImageFont,ImageDraw
import numpy as np
import cv2
from campus_movie import takes,fps
W,H=1920,1080
out=Path('work/edit');out.mkdir(parents=True,exist_ok=True)
release=Path('releases');release.mkdir(exist_ok=True)
cv2.setNumThreads(2)
@lru_cache(None)
def font(name,sz):
 files={'brush':'data/fonts/MaShanZheng-Regular.ttf','book':'data/fonts/LXGWWenKai-Regular.ttf',
        'latin':'C:/Windows/Fonts/georgia.ttf','sans':'C:/Windows/Fonts/segoeui.ttf','bold':'C:/Windows/Fonts/seguisb.ttf'}
 return ImageFont.truetype(files[name],sz)
def lettering(draw,origin,text,face,size,tracking,fill,align='left',stroke=0):
 typ=font(face,size)
 x,y=origin;length=sum(typ.getlength(c) for c in text)+tracking*(len(text)-1)
 if align=='center':x-=length/2
 if align=='right':x-=length
 for c in text:
    draw.text((round(x),y),c,font=typ,fill=fill,anchor='lm',stroke_width=stroke,stroke_fill=fill)
    x+=typ.getlength(c)+tracking
def caption(k):
 code,dur,name,en,*_=takes[k]
 layers=396 if code=='gate' else 302
 im=Image.new('RGBA',(W,layers))
 value=np.array(im)
 value[:,:,:3]=[15,13,27]
 value[:,:,3]=np.uint8(np.power(np.linspace(0,1,layers),1.42)*188)[:,None]
 im=Image.fromarray(value)
 dr=ImageDraw.Draw(im);gold='#f1cc84';cream='#fffaf1'
 if code=='gate':
    lettering(dr,(85,layers-196),'清华园','brush',146,7,cream,stroke=1)
    dr.rectangle([99,layers-95,158,layers-91],gold)
    lettering(dr,(178,layers-95),'TSINGHUA UNIVERSITY IN MINECRAFT','bold',30,4,cream)
 elif code not in ('lawn','hall','wide'):
    lettering(dr,(92,layers-144),name,'book',73,3,cream,stroke=1)
    dr.rectangle([97,layers-78,147,layers-75],gold)
    lettering(dr,(167,layers-78),en,'latin',31,1.1,'#fff9f1')
 else:return None
 return np.array(im)
def closing():
 im=Image.new('RGBA',(W,H));d=ImageDraw.Draw(im)
 lettering(d,(W/2,398),'自强不息   厚德载物','brush',109,4,'#fff6e5',align='center')
 d.rectangle([919,506,1001,509],'#f5c579')
 lettering(d,(W/2,582),'Tsinghua University in Minecraft','latin',48,1.2,'#fffdf4',align='center')
 lettering(d,(W/2,664),'github.com/LoveCZYu/Minecraft_Tsinghua_University','sans',31,.8,'#f9f6f1',align='center')
 lettering(d,(W/2,925),'独立校园复原作品   /   Unofficial campus recreation','book',25,.4,'#ece7df',align='center')
 lettering(d,(W/2,975),'© OpenStreetMap contributors   ·   openstreetmap.org/copyright   ·   GlobalBuildingAtlas   ·   Meta / WRI','sans',23,.2,'#f0e9ed',align='center')
 return np.array(im)
def decode(code,native,source,n):
 seq=sorted(native.glob(code+'-*.png')) if native else []
 if len(seq)==n:
    for f in seq:
        frame=cv2.imread(str(f))
        if frame.shape[:2]!=(H,W):frame=cv2.resize(frame,(W,H),interpolation=cv2.INTER_AREA)
        yield cv2.cvtColor(frame,cv2.COLOR_BGR2RGB),True
 else:
    src=source/(code+'.mp4')
    with subprocess.Popen(['ffmpeg','-nostdin','-v','error','-threads','2','-i',str(src),'-vf','scale=in_color_matrix=bt709','-pix_fmt','rgb24','-f','rawvideo','pipe:1'],stdout=subprocess.PIPE,bufsize=2**24) as proc:
        for _ in range(n):
            raw=proc.stdout.read(W*H*3)
            if len(raw)!=W*H*3:raise EOFError(code)
            yield np.frombuffer(raw,'u1').reshape(H,W,3).copy(),False
        if proc.wait()!=0:raise RuntimeError('Decode failed')
def smooth(t):return max(0,min(1,t))**2*(3-2*max(0,min(1,t)))
def blend(a,art,amt):
 if not amt or art is None:return
 h=art.shape[0];arr=a[-h:]
 mix=art[:,:,3:4].astype('f')*np.float32(amt/255)
 arr[:]=np.clip(arr+(art[:,:,:3].astype('f')-arr)*mix,0,255).astype('u1')
def grade(code):
 gamma={'hall':.71,'north':.83,'west':.945,'pool':.84,'dining':.89,'water':.95,'skating':.835,'seminar':.85,'lecture':.94,'dome':1.05,'main':1.06}.get(code,1)
 x=np.arange(256.)/255.
 a=np.power(x,gamma)
 a=1.045*(a-.45)+.455
 return np.uint8(np.clip(np.round(255*a),0,255))
def stamp(seconds):
 ms=round(seconds*1000);return f'{ms//3600000:02d}:{ms//60000%60:02d}:{ms//1000%60:02d}.{ms%1000:03d}'
def edit(native,source,song):
 final=release/'Tsinghua-University-Film-1080p.mp4'
 temp=out/'picture.mp4'
 ff=['ffmpeg','-nostdin','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-framerate',str(fps),'-i','pipe:0','-an','-vf','scale=out_color_matrix=bt709','-c:v','libx264','-preset','fast','-crf','16.8','-pix_fmt','yuv420p','-g','48','-threads','6','-color_range','tv','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',str(temp)]
 mux=subprocess.Popen(ff,stdin=subprocess.PIPE,bufsize=2**24)
 count=0;source_table=[];vtt=['WEBVTT',''];english=['WEBVTT','']
 for k,take in enumerate(takes):
    code,seconds,cn,en=take[:4];n=round(seconds*fps)
    art=closing() if code=='end' else caption(k)
    curve=grade(code);start=count/fps;stats=[]
    for i,(a,live) in enumerate(decode(code,native,source,n)):
        if live:a=cv2.LUT(a,curve)
        if i==n//2:
            Image.fromarray(a).save(out/(code+'.webp'),quality=91,method=5)
        if code=='end':
            dim=smooth((i-12)/30)*.69
            a=cv2.addWeighted(a,1-dim,np.full_like(a,(21,11,26)),dim,0)
            blend(a,art,smooth((i-17)/23))
            if n-i<15:a=cv2.convertScaleAbs(a,alpha=smooth((n-i-1)/14))
        else:
            fade=smooth((i-(8 if code=='gate' else 0))/(19 if code=='gate' else 9))
            blend(a,art,fade*smooth((n-1-i)/10))
            if k==0 and i<8:a=cv2.convertScaleAbs(a,alpha=smooth((i+1)/8.))
        if i in [n//2]:Image.fromarray(a).resize((512,288),Image.Resampling.LANCZOS).save(out/(code+'-title.jpg'),quality=94)
        tiny=cv2.resize(a,(96,54),interpolation=cv2.INTER_AREA)
        stats.append([round(float(tiny.mean()),2),round(float(tiny.std()),2)])
        mux.stdin.write(a.tobytes());count+=1
    srcname='Minecraft' if live else 'Voxel renderer'
    print(stamp(start),code,srcname,'frames',n,flush=True)
    source_table.append(dict(start=stamp(start),end=stamp(count/fps),shot=code,name=cn,en=en,source=srcname,frames=n))
    lb=f'{stamp(start)} --> {stamp(count/fps-.08)}'
    vtt.extend([lb,cn+' · '+en,''])
    english.extend([lb,en,''])
    (out/(code+'.json')).write_text(json.dumps(stats))
 mux.stdin.close()
 if mux.wait()!=0:raise RuntimeError('Picture encode failed')
 (out/'shotlist.json').write_text(json.dumps(source_table,ensure_ascii=False,indent=2),encoding='utf8')
 (out/'tour.vtt').write_text('\n'.join(vtt)+'\n',encoding='utf8')
 (out/'en.vtt').write_text('\n'.join(english)+'\n',encoding='utf8')
 cmd=['ffmpeg','-v','error','-nostdin','-y','-i',str(temp)]
 if song:
    cmd+=['-i',str(song),'-map','0:v','-map','1:a','-c:a','aac','-ar','48000','-b:a','224k','-af','volume=1.6dB,afade=t=in:st=0:d=0.08,afade=t=out:st=78.3:d=1.65,alimiter=limit=0.94:level=0:latency=1']
 cmd+=['-c:v','copy','-metadata','title=清华园 · Tsinghua University in Minecraft','-metadata','artist=LoveCZYu','-metadata','comment=Unofficial campus tour. Map data © OpenStreetMap contributors, GlobalBuildingAtlas, Meta / WRI.','-t',str(count/fps),'-movflags','+faststart',str(final)]
 subprocess.run(cmd,check=True)
 print('Finished',count,'frames',final.stat().st_size,'bytes',flush=True)
if __name__=='__main__':
 parser=argparse.ArgumentParser()
 parser.add_argument('--frames',type=Path);parser.add_argument('--renders',type=Path,default=Path('work/movie'))
 parser.add_argument('--score',type=Path)
 args=parser.parse_args();edit(args.frames,args.renders,args.score)
