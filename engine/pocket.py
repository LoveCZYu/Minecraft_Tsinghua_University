"""Map art of the exported world with locked, geographically indexed detail maps."""
from pathlib import Path
import json,numpy as np,cv2
from PIL import Image
import nbtlib as n
def save(root,id,x,z,arr):
 data=n.Compound(dict(scale=n.Byte(2 if id else 4),dimension=n.String('minecraft:overworld'),trackingPosition=n.Byte(1 if id else 0),unlimitedTracking=n.Byte(1 if id else 0),locked=n.Byte(1),xCenter=n.Int(x),zCenter=n.Int(z),colors=n.ByteArray(arr.astype('u1').view('i1').ravel()),banners=n.List[n.Compound]([]),frames=n.List[n.Compound]([])))
 obj=n.File({'DataVersion':n.Int(3955),'data':data},gzipped=True)
 obj.save(str(root/'data'/f'map_{id}.dat'))
def name(n):
 if n=='water' or 'lily_pad' in n:return 12
 if 'leaves' in n:return 7
 if n in ('grass_block','short_grass','fern','moss_block','mossy_cobblestone_stairs'):return 1
 if n=='gray_concrete' or n=='stone':return 21
 if 'red_nether' in n or n in ('red_concrete','red_wool','red_terracotta','bricks','brick_slab'):return 28
 if 'glass' in n or 'copper' in n or 'blue_concrete' in n or 'prismarine' in n:return 23
 if 'blackstone_stairs' in n or 'blackstone_brick' in n or 'deepslate' in n:return 21
 if 'granite' in n:return 37
 if 'wood' in n or 'log' in n or 'planks' in n:return 13
 if n in ('green_wool','green_terracotta','green_concrete'):return 27
 if n in ('smooth_quartz','quartz_block','white_concrete'):return 14
 return 22
def item(id,title):
 return 'give @s minecraft:filled_map[minecraft:map_id='+str(id)+',minecraft:custom_name=\''+json.dumps({'text':title,'italic':False,'color':'aqua'},separators=(',',':'),ensure_ascii=False)+'\'] 1'
def maps(path,meta,volume):
 root=path/'data';root.mkdir(exist_ok=True)
 p=meta['palette'];info=meta['info']
 # Ground and rooftop colours retain roads underneath overhanging vegetation.
 tags=np.uint8([name(s.split('[')[0]) for s in p])
 top=np.zeros(volume.shape[1:],'u2');high=np.zeros_like(top,'f')
 for i in range(14,len(volume)):
    layer=volume[i];nz=layer>0
    top[nz]=layer[nz];high[nz]=i-15
 pix=tags[top];base=tags[volume[15]]
 under=(pix==7)&(base==21)
 pix[under]=21
 # Buildings are highlighted with warm roofs and lighter trim. Roads have priority at close scale.
 pix[np.isin(pix,[22,21,13])&(high>=4)]=2
 c=np.zeros(64,'f');c[1]=.7;c[7]=.86;c[12]=1.85;c[28]=1.75;c[21]=1.65;c[2]=1.27;c[14]=1.3;c[22]=1.12;c[23]=1.16;c[27]=1.12
 def down(a,h,f):
    z,x=a.shape;size=(x//f,z//f)
    vals=cv2.resize(h,size,interpolation=cv2.INTER_AREA)
    layers=np.unique(a)
    rank=np.array([cv2.resize((a==k).astype('f'),size,interpolation=cv2.INTER_AREA)*max(c[k],.88) for k in layers])
    index=layers[np.argmax(rank,axis=0)]
    diff=vals-np.roll(vals,1,0)
    shade=np.where(diff>1.0,2,np.where(diff<-1,0,1)).astype('u1')
    shade[index==1]=1;shade[index==7]=0;shade[index==12]=2;shade[index==14]=2
    return (index*4+shade).astype('u1')
 pix0=np.pad(pix,((0,0),(192,192)),constant_values=1)
 whole=down(pix0,np.pad(high,((0,0),(192,192))),20)
 # Tiny north arrow, the second gate and three high visibility landmarks.
 for x,z,ink in [(0,0,18),(694,-40,74),(13,-300,74),(-382,-132,74),(477,-986,74)]:
    xx=(x+1088)//20;zz=(z+1472)//20
    whole[zz-1:zz+2,xx]=ink;whole[zz,xx-1:xx+2]=ink;whole[zz,xx]=34
 for y0 in range(5):whole[4+y0,6-y0//2:7+y0//2]=119
 whole[7:13,6]=119
 whole[:2,:]=97;whole[-2:,:]=97;whole[:,:2]=97;whole[:,-2:]=97
 save(path,0,192,-192,whole)
 detail=down(pix[:,64:2112],high[:,64:2112],4)
 commands=[];names=['西北角','西北住宅区','紫荆公寓','留学生公寓','附中西侧','紫荆南区','体育与生活区','东区实验楼','校医院与近春园','大礼堂与二校门','教学区与主楼','艺博与美院','西校门','照澜院','东南门与经管','建筑与环境','南侧街区','清华附小','南门与科技园','五道口金融学院']
 for j in range(5):
    for i in range(4):
        id=1+j*4+i
        x0=-832+i*512;z0=-1472+j*512
        tile=detail[j*128:(j+1)*128,i*128:(i+1)*128].copy()
        title=chr(65+j)+str(i+1)+'  '+names[id-1]
        save(path,id,x0+256,z0+256,tile)
        commands.append(f'execute if entity @s[x={x0},y=-64,z={z0},dx=511,dy=383,dz=511] run '+item(id,title))
 target=path/'datapacks/Qinghua/data/qinghua/function'
 (target/'localmap.mcfunction').write_text('\n'.join(commands)+'\n',encoding='utf8')
 (target/'overview.mcfunction').write_text(item(0,'清华园全图 · 上北下南')+'\n',encoding='utf8')
 n.File({'DataVersion':n.Int(3955),'data':n.Compound(dict(map=n.Int(20)))},gzipped=True).save(str(root/'idcounts.dat'))
 # Matching colour sketch for manual inspection.
 cl={1:'7fb238',2:'f7e9a3',4:'ff0000',7:'007c00',8:'ffffff',11:'707070',12:'4040ff',13:'8f7748',14:'fffcf5',18:'e5e533',21:'4c4c4c',22:'999999',23:'4c7f99',24:'7f3fb2',27:'667f33',28:'993333',29:'191919',37:'ba8524'}
 ramp=np.uint8([[int(s*a) for s in bytes.fromhex(cl.get(i,'777777'))] for i in range(64) for a in [.706,.863,1,.53]])
 Image.fromarray(ramp[detail]).save('work/localmap.png')
 Image.fromarray(ramp[whole]).resize((512,512),Image.Resampling.NEAREST).save('work/pocket.png')
