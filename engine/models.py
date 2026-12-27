"""Vanilla block display models and optional slopes embedded into this save only."""
import json,math,zipfile,io
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import numpy as np
from math import sin,cos,pi
out=Path('work/Tsinghua')
dst={}
def entry(path,obj):
 dst[path]=json.dumps(obj,separators=(',',':'),ensure_ascii=False).encode('utf-8')
def model(name,m):
 entry('assets/qinghua/models/block/'+name+'.json',m)
def blockstate(name,v):
 entry('assets/minecraft/blockstates/'+name+'.json',{'variants':v})
def box(x,y,z,u,v,w,t='all',angle=0,axis='x',pivot=None,uv=None):
 faces={face:{'texture':'#'+t} for face in ['up','down','north','south','east','west']}
 for face in faces:
    faces[face]['uv']=uv or [0,0,16,16]
 m={'from':[x,y,z],'to':[u,v,w],'faces':faces}
 if angle:
    m['rotation']={'origin':pivot or [(x+u)/2,(y+v)/2,(z+w)/2],'axis':axis,'angle':angle,'rescale':False}
 return m
def make(tex,elements,ao=True):
 return {'ambientocclusion':ao,'textures':dict(particle=next(iter(tex.values())),**tex),'elements':elements}
def directions(name,prop=''):
 return {'facing='+k+prop:dict(model='qinghua:block/'+name,y=angle) for k,angle in [('north',0),('east',90),('south',180),('west',270)]}
def bicycle(wood,frame):
 # Wheel rims, frame, saddle, pedals, spokes, fork and basket in sixteenths of a metre.
 tex={'rim':'minecraft:block/black_concrete','frame':'minecraft:block/'+frame,'spoke':'minecraft:block/light_gray_concrete','seat':'minecraft:block/gray_concrete','white':'minecraft:block/white_concrete'}
 el=[]
 for cz in (0,16):
    for j in range(8):
        angle=j*pi/4;uy=5.5+4.7*cos(angle);uz=cz+4.7*sin(angle)
        el.append(box(7.43,uy-.51,uz-1.97,8.57,uy+.51,uz+1.97,'rim',(j%4-2)*45 if j%2 else 0) if j%2 else (box(7.4,uy-.53,uz-2,8.6,uy+.53,uz+2,'rim') if j%4==0 else box(7.4,uy-2,uz-.52,8.6,uy+2,uz+.52,'rim')))
    el.append(box(7.89,1,cz-.09,8.11,10,cz+.09,'spoke'))
    el.append(box(7.89,5.38,cz-4.35,8.11,5.62,cz+4.35,'spoke'))
    el.append(box(7.83,1,cz-.1,8.17,10,cz+.1,'spoke',45))
    el.append(box(7.83,1,cz-.1,8.17,10,cz+.1,'spoke',-45))
    el.append(box(7.2,4.91,cz-.58,8.8,6.09,cz+.58,'seat'))
 el += [box(7.44,4.73,8,8.56,5.83,16,'frame'),box(7.5,5.2,9.3,8.5,14,10.4,'frame',22.5),
        box(7.49,4.96,1.12,8.51,13.75,2.06,'frame',22.5),box(7.35,7.68,5,8.65,8.9,13,'frame',0),
        box(7.45,4.4,12.85,8.55,12.2,13.75,'frame',-45),
        box(7.39,4.4,4.65,8.61,13.4,5.73,'frame',45),
        box(6.7,13.1,9.7,9.3,14.12,13.1,'seat'),
        box(7.65,12.6,3,8.35,16,3.8,'spoke'),box(4.3,15.6,3,11.7,16.3,3.8,'seat'),
        box(7.5,12.45,-3,8.5,13,1,'spoke'),box(5.75,11,-3.25,10.25,14,.62,'seat'),
        box(5.95,13.9,-3,10.05,14.1,.5,'frame'),box(5.7,5.1,7.55,10.3,5.7,8.45,'rim'),
        box(7.32,10.68,12.4,8.68,11.55,18.7,'frame')]
 model('bike_'+wood,make(tex,el,False))
 blockstate(wood+'_fence_gate',directions('bike_'+wood))
def auditorium_seats():
 tex=dict(wood='minecraft:block/dark_oak_planks',fabric='minecraft:block/red_wool',trim='minecraft:block/polished_blackstone')
 items=[]
 for cx in [4,12]:
    for dx in [-2,2]:items.append(box(cx+dx-.6,0,6,cx+dx+.6,7,13,'trim'))
    items.append(box(cx-3.55,5.2,5.5,cx+3.55,6.5,14.8,'wood'))
    items.append(box(cx-3.42,6.47,5.3,cx+3.42,7.8,14.5,'fabric'))
    items.append(box(cx-3.46,7,13,cx+3.46,15.75,15,'fabric'))
    items.append(box(cx-3.42,15.35,13.2,cx+3.42,15.96,14.7,'wood'))
 for x in [.52,8,15.48]:
    items.append(box(x-.37,4,6,x+.37,9,8,'wood'))
    items.append(box(x-.49,9,5.4,x+.49,9.67,13.5,'wood'))
 model('chairs',make(tex,items))
 blockstate('oak_fence_gate',directions('chairs'))
 tex['fabric']='minecraft:block/purple_wool'
 model('chairs_violet',make(tex,items))
 blockstate('crimson_fence_gate',directions('chairs_violet'))
def twig(wood,material):
 tex=dict(bark='minecraft:block/'+material)
 # An angled shaft meeting the next block along the same 45° ray.
 els=[box(4.8,-3.95,4.8,11.2,19.95,11.2,'bark',-45),box(4.4,-3.91,5.83,11.6,19.91,10.17,'bark',-45),box(5.68,-3.86,4.36,10.32,19.86,11.64,'bark',-45)]
 model('fork_'+wood,make(tex,els))
 blockstate(wood+'_fence_gate',directions('fork_'+wood))
def slope(name,texture,steep=True):
 # One-metre slopes use a 45 degree top. Shallow roof pairs use 22.5 degree panels.
 tex={'top':texture}
 for half in (['bottom'] if steep else ['bottom','top']):
    slopeangle=45 if steep else 22.5
    h=8 if steep else (4 if half=='bottom' else 12)
    t=math.tan(math.radians(slopeangle))
    if steep:
        el=[box(0,6.88,-3.34,16,8.04,19.34,'top',45,pivot=[8,8,8])]
    else:
        el=[box(0,h-1.6,-.78,16,h+.61,16.78,'top',22.5,pivot=[8,h,8])]
    for i in range(8):
        high=round(h+(6-2*i)*t+.05,3)
        if high>0:el.append(box(0,0,2*i,16,high,2*i+2,'top',uv=[0,2*i,16,2*i+2]))
    if not steep:
        el.append(box(0,0,0,16,h+4,1.27,'top',uv=[0,0,16,2]))
    model(name+'_'+half,make(tex,el))
 if steep:
    blockstate(name,directions(name+'_bottom'))
 else:
    variants=directions(name+'_bottom',',half=bottom');variants.update(directions(name+'_top',',half=top'))
    blockstate(name,variants)
def texture(name,a):
 buf=io.BytesIO();Image.fromarray(a).save(buf,format='PNG')
 dst['assets/qinghua/textures/block/'+name+'.png']=buf.getvalue()
def tiletex(name,color,n):
 rng=np.random.default_rng(n)
 y,x=np.indices((64,64))
 course=y%16
 pattern=.83+.17*np.cos((x+.5)*2*np.pi/8)+np.where(course<=1,-.17,0)+np.where(course==14,.12,0)+rng.normal(0,.025,(64,64))
 texture(name,(np.float32(color)[None,None,:]*pattern[:,:,None]).clip(0,255).astype('u1'))
def lettering():
 # Only the characters used on the historic plaques, rasterized locally at display size.
 meta=json.loads(Path("work/model.json").read_text(encoding="utf8"))
 for kind,filename,style in [('seal','MaShanZheng-Regular.ttf','calligraphy'),('ink','ZCOOLXiaoWei-Regular.ttf','inscription')]:
    glyphs=sorted({c for label in meta['labels'] if label[-1]==kind for c in label[3] if c not in ' '})
    if not glyphs:continue
    font=ImageFont.truetype('data/fonts/'+filename,56)
    fallback=ImageFont.truetype('data/fonts/LXGWWenKai-Regular.ttf',57)
    cols=min(24,len(glyphs));rows=math.ceil(len(glyphs)/cols)
    im=Image.new('RGBA',(64*cols,64*rows));canvas=ImageDraw.Draw(im)
    for i,c in enumerate(glyphs):
        canvas.text(((i%cols)*64+32,i//cols*64+30),c,font=fallback if c in '園學勝華·' else font,anchor='mm',fill='white',stroke_width=0)
    buf=io.BytesIO();im.save(buf,format='PNG')
    dst['assets/qinghua/textures/font/'+style+'.png']=buf.getvalue()
    chars=[''.join(glyphs[j:j+cols]).ljust(cols,chr(0)) for j in range(0,len(glyphs),cols)]
    entry('assets/qinghua/font/'+style+'.json',{'providers':[{'type':'bitmap','file':'qinghua:font/'+style+'.png','height':9,'ascent':8,'chars':chars},{'type':'space','advances':{' ':3}},{'type':'reference','id':'minecraft:default'}]})
 for license in Path('data/fonts').glob('*OFL.txt'):dst['licenses/'+license.name]=license.read_bytes()

def create():
 out.mkdir(parents=True,exist_ok=True)
 entry('pack.mcmeta',dict(pack=dict(pack_format=34,description='清华园 · 斜枝、青瓦、草坡和校园单车')))
 lettering();auditorium_seats()
 import objects2
 objects2.register(globals())
 y,x=np.indices((32,32))
 texture('copper_film',(np.array([127,143,128])[None,None,:]*np.clip(.99+.04*np.cos(x*.19)+np.random.default_rng(1406).normal(0,.023,(32,32)),.8,1.1)[:,:,None]).astype('u1'))
 model('patina',{'parent':'minecraft:block/cube_all','textures':{'all':'qinghua:block/copper_film'}})
 blockstate('waxed_weathered_copper',{'':{'model':'qinghua:block/patina'}})
 for variant,t in [('bamboo','yellow_concrete'),('cherry','orange_concrete'),('acacia','light_blue_concrete'),('dark_oak','blue_concrete')]:bicycle(variant,t)
 for k,t in [('spruce','oak_log'),('mangrove','spruce_log'),('jungle','dark_oak_log'),('birch','birch_log')]:twig(k,t)
 slope('mossy_cobblestone_stairs','minecraft:block/moss_block')
 slope('mossy_stone_brick_stairs','minecraft:block/stone_bricks')
 for block,name,col in [('polished_blackstone_brick_stairs','claytiles',[93,99,111]),('red_nether_brick_stairs','bricktiles',[173,78,59]),('blackstone_stairs','bluetiles',[105,131,158]),('polished_deepslate_stairs','greentiles',[72,166,142]),('mud_brick_stairs','greyclay',[151,144,134])]:
    tiletex(name,col,44);slope(block,'qinghua:block/'+name,False)
 with zipfile.ZipFile(out/'resources.zip','w',compression=zipfile.ZIP_DEFLATED) as file:
    for k,v in dst.items():file.writestr(k,v)
 print('World models:',len(dst),'resources')
if __name__=='__main__':create()
