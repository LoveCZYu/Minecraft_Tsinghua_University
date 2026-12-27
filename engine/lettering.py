"""Fixed wall inscriptions. A title is never taken from an internal outline number."""
from blocks import *
import catalog as C
import re,unicodedata,csv
from collections import Counter
from pathlib import Path
def norm(t):return re.sub(r'[^a-zA-Z0-9\u3400-\u9fff]','',t).replace('清华大学','').replace('学生公寓','')
def units(t):return sum(.5 if c.isascii() else 1.0 for c in t)
def signage():
 seen=[];existing=list(labels);changes=Counter()
 keep={334:'科 學 館',315:'堂 月 古',326:'園 華 清',339:'堂 學 華 清',231:'李文正馆',233:'館 書 圖',230:'图书馆 · 西馆',193:'陈 明 游 泳 馆'}
 txt0={194:'北体育馆',225:'理科楼',228:'西体育馆',244:'凯风楼',542:'澜园',367:'主楼',185:'原十一食堂',98:'清晏楼',233:'图书馆',254:'综合体育馆',123:'学生服务中心',232:'大礼堂',306:'临漪榭',357:'新清华学堂',224:'天文台',473:'美术学院'}
 titles={i['id']:i for i in info}
 def remove(t):
    if t in labels:labels.remove(t)
 def record(row,t,typ,why):
    ix=C.byid[row['id']]['ix']
    seen.append([ix,row['name'],t[3] if t else '',typ,why,*([round(t[0],3),round(t[1]+63,3),round(t[2],3),t[5]] if t else ['']*4)])
    changes[typ]+=1
 def fixed(x,y,z,d,name,size,fg,stroke):
    u,w=dirs[d]
    # The thin rear layer makes raised characters legible against sunlit cladding.
    label(x-u*.037,y-.016,z-w*.037,name,size,d,stroke,0,'ink')
    label(x,y,z,name,size,d,fg,0,'ink')
    return labels[-1]
 def plate(x,y,z,d,w,h,color,th=.12):
    a,b=dirs[d]
    post3(x,y-h/2,z,w if a==0 else th,h,w if b==0 else th,color)
 for ix,k in sorted(C.byix.items()):
    row=titles[k['id']];name=row['name'];category=row['category'];entry=row['entry']
    if not name:
        record(row,None,'未标名','无可确认名称，保留索引，不写入墙面');continue
    if (ix in C.bridge|C.shelter or name in ['水磨聚智园配楼','加油站雨棚'] or name.startswith('东南门岗亭')):
        record(row,None,'非独立题名','开敞结构、附属翼或通用分类，沿用主体标识');continue
    if not entry:
        record(row,None,'无独立门面','沿用场地或主体标识');continue
    x,z,face=entry;dx,dz=dirs[face];ux,uz=abs(dz),abs(dx);cx=x+.5;cz=z+.5
    title=txt0.get(ix,re.split(r'（|\(| · ',name)[0].strip())
    if not title:title=name
    if ix in (471,472,474):
        t=next((t for t in existing if '科学博物馆' in t[3] and '建设' in t[3]),None)
        record(row,t,'施工围挡','以工程范围示意，非竣工建筑');continue
    if ix in keep:
        choices=[t for t in existing if t[3]==keep[ix]]
        if choices:
            tt=min(choices,key=lambda t:math.hypot(t[0]-cx,t[2]-cz))
            if ix==315:
                tt[2]=-157.82;plate(-201,4.43,-158.05,south,4.32,1.14,'dark_oak_planks',.21)
            if ix in (193,231,230):
                remove(tt)
                if ix==231:
                    for t in existing:
                        if 'NORTH LIBRARY' in t[3]:remove(t)
                    t=fixed(-27.0,2.35,-531.105,north,'李文正馆',5.55,'#33231d','#674834')
                    t[-1]=labels[-2][-1]='seal'
                    label(-27,1.93,-531.12,'MOCHTAR RIADY LIBRARY',1.28,north,'#372921')
                    reason='馆方北门实景，门外左侧浅色石墙与深色横题，字形近似'
                elif ix==193:
                    # The portal block projects from the south-facing pool hall.
                    plate(597.5,7.89,-667.88,south,15.5,2.68,'smooth_sandstone',.23)
                    plate(597.5,6.62,-667.73,south,15.55,.09,'polished_andesite',.075)
                    t=fixed(597.5,7.21,-667.655,south,'陈 明 游 泳 馆',6.9,'#144765','#78918e')
                    reason='场馆名称确定，南侧主门上方，字形与尺寸按模型拟合'
                else:
                    t=fixed(tt[0]+.032,tt[1]-.04,tt[2],east,'逸 夫 馆',3.01,'#fff0be','#796342')
                    reason='内院入口上方雨棚，题字按场地名称拟合'
                record(row,t,'独立题字',reason)
            else:
                record(row,tt,'保留特色题字','保留既有门楣、繁体题匾或馆名')
            continue
    if category.startswith('求真书院'):
        found=[t for t in existing if title in t[3] and abs(t[0]-cx)+abs(t[2]-cz)<17 and 1<t[1]<8 and t[5]==face]
        if found:
            record(row,min(found,key=lambda t:abs(t[0]-cx)+abs(t[2]-cz)),'楼号与楼名','水磨首层楼名及编号，红底白字');continue
    # Retain existing mounts when their title and orientation agree with the facade.
    old=[]
    for t in existing:
        if not 2<t[1]<12 or t[5]!=face:continue
        gap=math.hypot(t[0]-cx,t[2]-cz)
        if gap>10:continue
        val=norm(t[3])
        if not val:continue
        if val in (norm(name),norm(title)) or (len(val)>=3 and (norm(title).startswith(val) or val.startswith(norm(title)))):old.append((gap,t))
    housing=category in ('家属楼','家属红楼','宿舍','紫荆','公寓','留学生','平房','四合院')
    store=category in ('底商','校园餐饮','咖啡厅','沿街商业及服务') or ix in (542,452,308)
    if old:
        old.sort(key=lambda a:a[0]);tt=old[0][1]
        if (housing or store) and ix not in (176,310,623,542):
            if not housing and ix in (159,542,174,69,64):tt[-1]='ink'
            record(row,tt,'入口标牌','按楼号或服务名称设置，位置与字样含推定');continue
        # Keep the scale of small plaques and adapt the typeface to the building use.
        if ix not in (176,310,623,232,367,233,244,194,254,357,228,225,334,338,336,335,353,356,229,222,223,473,682,684,376,542):
            tt[-1]='ink'
            record(row,tt,'贴墙题字','楼名参考地图，采用原有门楣位置，字样推定');continue
        remove(tt)
    if housing and re.search(r'\d+号楼',name):
        match=re.search(r'(\d+号楼)',name)
        title=('紫荆' if '紫荆' in name else '')+match[1]
    if ix in (176,310,623,232,244,254,367,376,542):
        if ix==542:
            matches=[t for t in existing if t[5]=='east' and '澜园' in t[3] and t[0]>60]
            for t in matches:remove(t)
        if ix==376:
            for t in existing:
                if t[5]=='south' and '艺术博物馆' in t[3] and t[0]>875:remove(t)
        # Horizontal faces, from the game model's entrance beam or side pillar.
        xx,zz,h,span,height,size,word,face,mat,ink={
         176:(238.5,-673.87,4.5,4.5,1.1,3.5,'14号楼东',south,'polished_deepslate','#fff2de'),
         310:(-294.1,-236.5,4.5,6.7,1.23,3.67,'荷园教工餐厅',west,'dark_oak_planks','#ffe7b8'),
         623:(-82.5,649.22,4.5,4.25,1.17,3.68,'联盛馆',south,'smooth_sandstone','#522d22'),
         232:(26.5,-291.89,3.24,3.52,1.23,3.33,'大礼堂',south,'smooth_sandstone','#442e25'),
         244:(354.5,-312.89,4.51,8.7,1.03,3.66,'凯 风 楼',south,'dark_oak_planks','#fff2bb'),
         254:(699.5,-308.83,12.47,13.8,1.56,5.2,'综 合 体 育 馆',south,'smooth_quartz','#263849'),
         367:(681.5,-32.84,4.52,2.57,1.22,3.52,'主楼',south,'smooth_sandstone','#442c20'),
         376:(914.5,-25.74,11.42,21.4,2.06,5.65,'清华大学艺术博物馆',south,'pink_terracotta','#302728'),
         542:(69.16,272.5,4.51,6.52,1.04,3.47,'澜园教工餐厅',east,'purple_terracotta','#ffefd4')
        }[ix]
        dx,dz=dirs[face];plate(xx,h,zz,face,span,height,mat,.26)
        t=fixed(xx+.19*dx,h-size*.109,zz+.19*dz,face,word,size,ink,'#705c42')
        record(row,t,'独立题字','按入口石柱、墙面或门楣布置，字形和尺寸推定');continue
    if ix in (306,410,613):record(row,None,'园林构筑物','亭榭或开敞构筑物，沿用园中题名');continue
    cap=max(3,min(10,round(row['height']*.37)))
    xx0,zz0,xx1,zz1=row['bounds'];span=(xx1-xx0) if dz else (zz1-zz0)
    height=1.2 if housing or row['height']<8 else 1.45 if store else 1.68
    length=min(max(2.33,units(title)*height*.65+.8),max(2.15,min(14.5,span-.48)))
    if height>=1.5 and len(title)<=4:length=min(max(length,5.3),max(2.33,span-.4))
    size=min((height-.14)/.237,(length-.32)/(.245*max(units(title),1)))
    if 8>row['height']:size=min(3.2,size)
    # Find a mounting surface above the lintel. Keep the inscription just ahead of the last block.
    target=4 if housing else min(7,max(3,cap)); h=max(3,min(target,row['height']-1))
    if ix in [357,194,254,244,682,684]:h=7
    if ix in [233]:h=6
    if ix==244:x=354;z=-317
    if ix==194:x=732;z=-675
    if ix==254:x=699;z=-285
    if ix in [542]:h=4
    vals=[]
    for hh in range(max(3,h-1),min(max(h+2,5),row['height']+1)):
        for k in range(-4,5):
            rowhits=0
            for shift in range(-int(length/2),int(length/2)+1):
                i=x+dx*k+ux*shift;j=z+dz*k+uz*shift
                if 0<get(i,hh,j) and not any(q in palette[int(get(i,hh,j))]for q in ['leaves','_log','iron_bars','lantern','light[','_door','wall[']):rowhits+=1
            if rowhits:vals.append((k,hh,rowhits))
    if vals:
        k,h0,hits=max(vals,key=lambda v:(v[2]*3+v[0]*.9-abs(v[1]-h)*1.25))
        k=max([k]+[a for a,b,c in vals if b==h0 and c>=max(1,hits*.29)])
        h=h0
    else:k=0
    px=x+.5+dx*(k+.57);pz=z+.5+dz*(k+.57)
    basey=h+.46
    dark=category in ('老红砖','红砖现代','红瓦','灰砖') or store
    if housing:mat,fg,shadow='polished_deepslate','#fff7d3','#896042'
    elif dark:mat,fg,shadow='dark_oak_planks','#ffe9ac','#82643e'
    else:mat,fg,shadow='smooth_sandstone','#382735','#a58f80'
    if ix==194:mat,fg,shadow='smooth_quartz','#2c3e53','#999da7'
    if ix in [244,233,225,228]:mat,fg,shadow='smooth_sandstone','#472d27','#9d8260'
    plate(px,basey,pz,face,length,height,mat,.16)
    t=fixed(px+.156*dx,basey-.109*size,pz+.156*dz,face,title,size,fg,shadow)
    record(row,t,'补设墙面题字','字样取建筑名称或通行简称。位置、载体、颜色与笔迹按模型拟合')
 # Inspect lettering from nine elevations and offsets. These jambs were recessed under eaves or behind piers.
 correction={76:(-7,1.0,-2.0),81:(-6,1.0,-1.0),176:(0,0,1.0),195:(0,.69,1.42),218:(0,0,1.1),222:(0,0,1.0),225:(0,0,1.0),229:(0,0,1.),308:(0,.11,1.16),336:(0,0,1.0),343:(0,.1,.42),356:(0,0,1.0),452:(0,.79,.55),623:(0,0,1.),684:(0,-.36,.51),254:(0,-.02,.28),541:(0,0,.36)}
 for r in seen:
    ix,nm,title,status,why,x,y,z,d=r
    if not title or ix not in correction:continue
    old=[t for t in labels if t[3]==title and t[5]==d and abs(t[0]-x)+abs(t[2]-z)<.13 and abs(t[1]+63-y)<.15]
    if not old:continue
    for t in old:remove(t)
    shift,dy,dist=correction[ix];dx,dz=dirs[d]
    px=x+shift*abs(dz)+dx*dist;pz=z+shift*abs(dx)+dz*dist
    if ix==76:px,pz=658.5,-1183.75
    if ix==81:px,pz=790.5,-1017.72
    size=old[-1][4]
    light=ix in (176,195,218,229,308,336,343,452,541,76,81)
    if ix in (76,81,176,218,310,623,195):size=min(2.75,size*1.14)
    if ix==218:size=1.75
    if ix in (254,343,541,684):size*=.78
    if ix==195:plate(px+.73,y+dy-63+.08,pz,west,6.30,1.31,'polished_deepslate',1.4)
    width=units(title)*.24*size+.53;height=size*.245+.24;th=min(1.4,max(.12,dist+.05))
    plate(px-(th*.5+.07)*dx,y+dy-63+size*.113,pz-(th*.5+.07)*dz,d,width,height,'polished_deepslate' if light else 'smooth_sandstone',th)
    t=fixed(px,y+dy-63,pz,d,title,size,'#fff1ce' if light else '#352931','#76604c')
    r[5:]=[round(px,3),round(y+dy,3),round(pz,3),d]
 for t in list(labels):
    if t[3]=='便利蜂' and abs(t[0]-707.9)<1 and t[1]<4:labels.remove(t)
 Path('work/facades.json').write_text(json.dumps(seen,ensure_ascii=False),encoding='utf8')
 Path('audit').mkdir(exist_ok=True)
 with open('audit/外墙题字.csv','w',encoding='utf-8-sig',newline='') as fp:
    w=csv.writer(fp);w.writerow(['建筑编号','建筑名称','墙面字样','处理','依据','X','Y','Z','朝向']);w.writerows(seen)
 print('Wall captions',dict(changes))
 tables['墙面与门楣题字记录']=sum(bool(r[2]) for r in seen)
