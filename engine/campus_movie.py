"""Tsinghua in eighty seconds. Native camera moves through the exported voxel scene."""
from pathlib import Path
from math import sin,cos,pi,atan2,hypot
import numpy as np
import json,math,subprocess,sys,time,os
import cv2
from PIL import Image,ImageDraw,ImageFont
fps=24
dir=Path('work/movie');dir.mkdir(exist_ok=True)
am=[.48,.72,.71,0];gold=[-.53,.36,.77,1];sw=[-.55,.74,.75,0];north=[.48,.72,-.68,0];eve=[.48,.4,-.68,1]
# asset label, seconds, bilingual location, first/last optical axis, light, fog cutoff, subpixel samples
takes=[
 ('gate',5,'二校门','The Old Gate',[4.1,2.8,25,.5,5.9,.5,34],[.6,3.4,16,.5,5.42,.5,41],am,950,8),
 ('lawn',2.5,'大草坪','The Great Lawn',[17,18,-106,13,10.6,-305,31],[14,12,-172,13,12,-302,32],sw,1240,6),
 ('dome',5,'大礼堂','The Auditorium',[-9,24,-225,13,12,-303,30],[51,36,-234,13,13,-303,34],sw,1200,8),
 ('hall',2.5,'礼堂之内','Inside the Auditorium',[13.4,6.4,-298,13,5,-323,67],[13.4,6.7,-302,13,4.7,-323,63],sw,690,8),
 ('school',3.75,'清华学堂','Tsinghua Xuetang',[38,6.3,-110,66,8,-143,42],[53,12,-109,73,8,-143,44],sw,930,8),
 ('water',3.75,'水木清华','Shuimu Qinghua',[-114,3.4,-284,-111,4.2,-245,35],[-103,4.1,-281,-110,4,-245,37],[-.31,.67,-.77,0],780,8),
 ('libraries',3.75,'图书馆','The Libraries',[96,71,-339,-21,5,-447,49],[34,60,-339,-32,7,-466,47],am,1120,6),
 ('west',2.5,'逸夫馆','The West Library',[-10.5,2.62,-446.5,-24.5,6,-450.5,52],[-17,2.62,-450.6,-24.5,4.6,-450.8,60],am,740,8),
 ('north',2.5,'李文正馆','Mochtar Riady Library',[-20.5,2.65,-523,-25,6,-503,71],[-20.5,2.75,-518,-25,5,-500,68],north,710,8),
 ('reading',2.5,'老馆阅览室','The Old Library',[40.5,2.62,-443,40.5,3.8,-461,59],[40.5,2.62,-449,40.5,3.4,-465,56],am,680,8),
 ('academy',3.75,'求真书院','Qiuzhen College',[-586.9,2.8,-399.7,-599,3.15,-397.4,51],[-590.5,2.5,-402.3,-600,3,-398.8,55],am,840,8),
 ('shuimo',3.75,'水磨园区','Shuimo Campus',[-561,74,-154,-670,0,-290,52],[-599,57,-220,-672,0,-333,48],am,1080,6),
 ('seminar',2.5,'厚德斋','Houde Hall',[-659.5,-3.38,-294.4,-648.5,-2.65,-292.7,49],[-653.5,-3.38,-292.6,-648,-2.9,-292.5,64],am,660,8),
 ('lecture',2.5,'求真讲堂','Qiuzhen Lecture Hall',[-683.5,-3.32,-182.5,-683,-3.6,-161,58],[-683.5,-3.32,-179,-683,-3.6,-161,58],north,650,8),
 ('dining',2.5,'澜园','Lanyuan Dining Hall',[44.5,7.62,285,43,6.8,268,60],[44.5,7.62,280,46.6,7.2,268,58],am,630,8),
 ('apartments',2.5,'紫荆公寓','Zijing Student Residences',[527,90,-1118,482,17,-1254,38],[471,78,-1145,435,16,-1265,38],sw,1450,6),
 ('track',2.5,'东大操场','East Sports Grounds',[775,119,-216,690,10,-457,44],[744,109,-318,690,9,-554,47],am,1580,6),
 ('skating',3.75,'北体育馆','The Ice Rink',[742,-10.7,-704,767,-12.9,-713,53],[762,-11.96,-710,784,-12.5,-711,51],am,640,8),
 ('pool',2.5,'陈明游泳馆','Chen Ming Aquatics Center',[569,2.9,-699,600,1,-710,63],[575,3.9,-701,600,1,-711,60],sw,655,8),
 ('east',3.75,'东区','East Campus',[318,135,52,431,12,-136,46],[399,120,13,456,20,-134,52],sw,1550,6),
 ('main',3.75,'主楼','Main Building',[702,6,126,694,17,-49,28],[690,15,74,694,17,-49,30],sw,1170,8),
 ('wide',3.75,'清华园','Tsinghua University',[165,209,-801,185,8,-148,47],[95,191,-639,141,2,69,48],eve,2300,6),
 ('sunset',3.75,'荷塘晚照','Dusk at the Lotus Pond',[-418,3,-55,-432,3.9,-77,47],[-403.5,4.2,-51,-430,4.8,-78,41],[.61,.33,.77,1],770,8),
 ('end',5,'自强不息　厚德载物','Self-discipline and social commitment',[62,38,-196,13,13,-302,28],[17,25,-203,13,12,-303,30],gold,1250,8)]
def camera(k,t):
 code,_,_,_,a,b,*_=takes[k]
 t=t*.44+.56*t*t*(3-2*t)
 v=np.array(a)*(1-t)+np.array(b)*t
 if code in ['dome','end']:
    phi=atan2(a[0]-13,a[2]+303)*(1-t)+atan2(b[0]-13,b[2]+303)*t
    radius=hypot(a[0]-13,a[2]+303)*(1-t)+hypot(b[0]-13,b[2]+303)*t
    v[0]=13+radius*sin(phi);v[2]=-303+radius*cos(phi)
 return v
def jobs(ks,preview=False):
 for k in ks:
    code,sec,_,_,a,b,sun,fog,spp=takes[k]
    n=4 if preview else round(sec*fps)
    for j in range(n):
        vec=camera(k,j/(n-1))
        yield ' '.join(str(v) for v in [f'{code}{j:03d}',*([512,288,2] if preview else [1920,1080,spp]),*vec,fog,*sun])
def board(ks):
 path=dir/'layout.txt';path.write_text('\n'.join(jobs(ks,True))+'\n',encoding='ascii')
 with subprocess.Popen(['work/view.exe',str(path)],stdout=subprocess.PIPE,bufsize=2**22) as p:
    for k in ks:
        board=Image.new('RGB',(1280,196),'#faf9f9')
        for j in range(4):
            im=Image.frombytes('RGB',(512,288),p.stdout.read(512*288*3));board.paste(im.resize((319,179),Image.Resampling.LANCZOS),(320*j,0))
        ImageDraw.Draw(board).text((5,179),str(k)+'  '+takes[k][0],fill='#181638')
        board.save(dir/(takes[k][0]+'-row.jpg'),quality=91)
    p.wait()
 for k in range(0,len(takes),6):
    board=Image.new('RGB',(1280,196*min(6,len(takes)-k)),'white')
    for j in range(k,min(k+6,len(takes))):
        path=dir/(takes[j][0]+'-row.jpg')
        if path.exists():board.paste(Image.open(path),(0,(j-k)*196))
    board.save(dir/f'layout{k}.jpg',quality=92)
if __name__=='__main__':
 print('Seconds',sum(t[1] for t in takes),flush=True)
 if 'board' in sys.argv:board([i for i,t in enumerate(takes) if len(sys.argv)<3 or t[0] in sys.argv])


def render_clean():
 cv2.setNumThreads(1);W,H=1920,1080
 ks=[k for k,t in enumerate(takes) if not (dir/(t[0]+'.mp4')).is_file()]
 if not ks:return
 path=dir/'frameplan.txt';path.write_text('\n'.join(jobs(ks))+'\n',encoding='ascii')
 total=round(sum(takes[k][1] for k in ks)*fps);start=time.time();done=0
 with subprocess.Popen(['work/view.exe',str(path)],stdout=subprocess.PIPE,bufsize=2**24) as p:
    try:
        for k in ks:
            code,sec,name,_,a,b,sun,fog,spp=takes[k]
            n=round(sec*fps);temp=dir/(code+'.tmp.mp4');fn=dir/(code+'.mp4')
            mux=subprocess.Popen(['ffmpeg','-nostdin','-v','error','-y','-f','rawvideo','-pixel_format','rgb24','-video_size','1920x1080','-framerate',str(fps),'-i','pipe:0','-an','-c:v','libx264','-crf','13','-preset','veryfast','-pix_fmt','yuv420p','-threads','3','-g','48','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-vf','scale=out_color_matrix=bt709',str(temp)],stdin=subprocess.PIPE)
            indoor=code in ('hall','reading','lecture','dining','pool','north','seminar','skating')
            lut=[]
            for mult in ([1.045,1.018,.997] if indoor else [1.006,1.,1.002]):
                rgb=np.arange(256.)/255.
                c=rgb**(.81 if indoor else .986)
                c=c+(mult-1)*c*(1.-c)*2.8
                c=1.025*c-.013
                lut.append(np.uint8(np.rint(np.clip(c,0.,1.)*255)))
            lut=np.array(lut).T.copy().reshape(1,256,3)
            values=[]
            for j in range(n):
                data=p.stdout.read(W*H*3)
                if len(data)!=W*H*3:raise RuntimeError('Missing renderer output for '+code)
                rgb=np.frombuffer(data,dtype='u1').reshape(H,W,3)
                a=cv2.LUT(rgb,lut)
                tiny=a[::13,::13,:];values.append([j,round(float(tiny.mean()),2),round(float(tiny.std()),2)])
                if j in (0,n//3,n//2,n-1):
                    im=Image.fromarray(a)
                    im.save(dir/f'{code}-{j}.jpg',quality=95,subsampling=0)
                    if j==n//2:im.save(dir/f'{code}.webp',quality=93,method=5)
                mux.stdin.write(a.tobytes())
                done+=1
                if j%24==0 or j==n-1:
                    elapsed=time.time()-start
                    print(time.strftime('%H:%M:%S'),k,code,j+1,'/',n,'total',done,'of',total,'s/frame',round(elapsed/done,3),'remaining min',round((total-done)*elapsed/done/60,1),flush=True)
            mux.stdin.close()
            if mux.wait()!=0:raise RuntimeError('Encoder failed')
            temp.rename(fn);(dir/(code+'.json')).write_text(json.dumps(values),encoding='ascii')
    finally:
        if p.poll() is None and done<total:p.terminate()
    if p.wait()!=0:raise RuntimeError('Renderer failed')
if __name__=='__main__' and 'render' in sys.argv:render_clean()
