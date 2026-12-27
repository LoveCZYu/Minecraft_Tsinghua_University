"""Footbridges, street scenes and campus furnishings."""
from blocks import *
import land as L
from landmarks import lanterns,keep,plaque,hip,column,urn
import visitor
geo=L.geo
flagstone='polished_andesite';Q='smooth_quartz';An=flagstone;dkr='polished_blackstone';SS='smooth_sandstone'
def room(x,z,r=1,h=4,skiproad=True,skipzone=True):
 if not inside(x,z,r+2):return False
 if L.ht[z+Z0,x+X0]!=0:return False
 zi,xi=rect(x-r,z-r,x+r,z+r)
 if V[Y0+1:Y0+h+1,zi,xi].any() or L.watermask[zi,xi].any():return False
 if skiproad and L.road[zi,xi].any():return False
 if skipzone and L.special[zi,xi].any():return False
 if L.building[zi,xi].any():return False
 return True
def stonegate(x,z,side,name):
 dx,dz=dirs[side]
 def pos(a,v=0):return x+a*dz+v*dx,z+a*dx+v*dz
 def slab2(a,b,v,w,y,t):flat(*pos(a,v),*pos(b,w),y,t)
 for i in [-11,-7,-2,2,7,11]:
    u,v=pos(i)
    if not inside(u,v,3):continue
    tall=5 if abs(i)==7 else 4
    slab2(i-1,i+1,-1,1,1,'polished_andesite_slab')
    post(u,v,1,tall,'stone_bricks' if name=='西门' else SS)
    put(u,tall+1,v,'smooth_quartz_slab')
    post3(u+.5,tall+.78,v+.5,1.39,.22,1.38,Q)
    if abs(i)==7:post3(u+.5,tall+1.48,v+.5,.64,.62,.65,'ochre_froglight')
    if abs(i)==11:lanterns(u,v,5)
 for a in [-1,1]:
    for h in [1,2]:
        slab2(12*a,17*a,0,0,h,'polished_granite' if name!='西门' else 'stone_bricks')
    slab2(12*a,17*a,0,0,3,'smooth_quartz_slab')
    u,v=pos(14*a)
    plaque(u,2,v,side,'清 华 大 学' if a==1 else name,2.4,'#fff3d9')
    u,v=pos(9*a,-3)
    if room(u,v,1,4,False,False):
        walls(u-1,v-1,u+1,v+1,1,1,'polished_andesite')
        walls(u-1,v-1,u+1,v+1,2,3,'light_blue_stained_glass')
        flat(u-2,v-2,u+2,v+2,4,'smooth_stone_slab')
        put(u,3,v,'sea_lantern')
    for j in [-5,5]:slab2(j,j,-3,3,0,'light_gray_concrete')
 if name=='西门':
    for i in [-7,7]:
        u,v=pos(i)
        for j in [-1,1]:post(u+j,v,1,5,'stone_bricks')
        put(u,6,v,'chiseled_stone_bricks')
        post3(u+.5,6.99,v+.5,1.65,.26,1.65,SS)
    for i in [-11,11]:
        u,v=pos(i);post(u,v,1,4,'stone_bricks')
        put(u,5,v,'ochre_froglight')
    for i in range(-6,7):
        if abs(i)>1:
            u,v=pos(i);put(u,0,v,'polished_granite')
 keep(x-5 if dx else x-18,z-18 if dx else z-5,x+5 if dx else x+18,z+18 if dx else z+5)
def eastgate():
 keep(666,526,715,567)
 tile(670,527,713,538,0,'smooth_stone',An,4)
 for x in (671,676,682,686,697,701,707,712):
    h=9 if x in [686,697] else 8 if x in [676,707] else 6
    for y in range(1,h+1):
        flat(x,530,x+1,531,y,'polished_granite' if y<=2 else 'light_gray_terracotta')
        for side in [-1,1]:
            post3(x+1,y+.91,531+side,2.03,.064,.067,An)
    flat(x-1,529,x+2,532,h+1,'smooth_stone_slab')
    post3(x+1,h+1.54,531,2.26,.21,2.26,'polished_andesite')
 for x in [679,705]:
    flat(x-2,528,x+2,534,4,'glass')
    walls(x-1,529,x+1,532,1,3,'gray_stained_glass');put(x,3,531,'sea_lantern')
 for x in [678,689,695,703]:
    for z in range(511,530,3):put(x,1,z,'polished_blackstone_wall')
 # The granite name stone has an inscription on each face.
 tile(680,549,699,562,0,'polished_granite',An,4)
 flat(683,554,696,558,1,'polished_andesite_slab')
 fill(685,1,555,694,3,557,'light_gray_terracotta')
 flat(686,555,693,557,4,'smooth_sandstone_slab')
 plaque(689.5,1.72,557,south,'清 華 大 學',5.25,'#6c1735',0,'seal')
 plaque(689.5,1.94,555,north,'自强不息   厚德载物',2.95,'#5e2237',0,'seal')
 for x in range(683,697):
    for z in (553,559):
        put(x,0,z,grass);put(x,1,z,'red_tulip' if x%2 else 'pink_tulip')
 for x in [676,703]:
    for z in (541,562):lanterns(x,z,5,3)
def boundary():
 boundary=L.outer(L.area)-L.area
 allowed=(L.outer((L.road>0).astype('u1'),2)==0)&(L.outer(L.building,2)==0)&(L.watermask==0)&(L.special==0)&(L.ht==0)
 for x,z in [(-770,91),(-121,-1046),(-490,-567),(982,-880),(-314,830),(348,722),(1064,-249),(1068,-57),(692,531)]:
    L.regionrect(boundary,x-20,z-20,x+20,z+20,0)
 for j,i in zip(*np.nonzero((boundary>0)&allowed)):
    z=j-Z0;x=i-X0
    if get(x,1,z):continue
    horizontal=bool(boundary[j,i+1] or boundary[j,i-1])
    if (x if horizontal else z)%6==0:
        post(x,z,1,2,'stone_bricks');put(x,3,z,'smooth_stone_slab')
    else:
        post(x,z,1,2,rail('x' if horizontal else 'z'))
    tables['围栏米数']+=1
 for x,z,side,name in [(-772,90,west,'西门'),(-121,-1046,north,'北门'),(-490,-567,north,'西北门'),(982,-880,east,'东北门'),(-314,830,west,'西南门'),(348,722,south,'南门'),(1064,-249,east,'东三门')]:
    stonegate(x,z,side,name)
 eastgate()
 tables['外围校门']=8
def cycle(x,z,side,t):
 # Custom pack models render as bicycles. The fallback gate blocks remain passable.
 put(x,1,z,t+'_fence_gate[facing='+side+',open=true,in_wall=false,powered=false]')
 tables['自行车']+=1
def bikes():
 occupied=mask()
 for f in geo.polygons+geo.nodes:
    if f['amenity']!='bicycle_parking':continue
    x,z=f.xy
    if not inside(x,z,10) or occupied[z+Z0,x+X0]:continue
    if f.g.area:
        w=min(24,int(f.bounds[2]-f.bounds[0])//2)
        l=min(14,int(f.bounds[3]-f.bounds[1])//2)
    else:w,l=rng.randint(3,8),1
    horizontal=w>=l
    num=0
    for i in range(-max(w,l),max(w,l),1):
        for j in range(-min(w,l),min(w,l)+1,4):
            u=x+(i if horizontal else j);v=z+(j if horizontal else i)
            if not inside(u,v,2) or (i%10==0 and j%2==0) or occupied[v+Z0,u+X0]:continue
            if L.road[v+Z0,u+X0]>1 or not room(u,v,0,2,False):continue
            if f.g.area and not f.g.contains(geo.Point(u,v)):continue
            if rng.random()<.36:continue
            color=rng.choice(['cherry','cherry','acacia','bamboo','dark_oak'])
            cycle(u,v,rng.choice([north,south]) if horizontal else rng.choice([east,west]),color)
            put(u,0,v,'andesite');num+=1;occupied[v+Z0,u+X0]=1
    if num:
        tables['停车点']+=1
        for candidate in [(-w,-l-1),(w,l+1),(-w,l+1)]:
            u=x+candidate[0];v=z+candidate[1]
            if not room(u,v,0,4,False):continue
            post(u,v,1,2,'iron_bars');put(u,3,v,'blue_concrete');plaque(u,3,v,south,'P',2.1,'#f6ffff');break
def bus(x,z,name):
 # Curved edge shelter with glass, seats and a route panel.
 clearspace(x-4,z-1,x+4,z+1,4)
 flat(x-5,z-1,x+5,z+1,0,'smooth_stone')
 fill(x-4,1,z-1,x+4,3,z-1,'light_gray_stained_glass')
 for i in (-4,0,4):post(x+i,z-1,1,4,'polished_andesite')
 flat(x-5,z-1,x+5,z+2,4,'smooth_quartz_slab')
 flat(x-4,z+1,x+4,z+1,3,'gray_concrete')
 plaque(x,3,z+1,south,name,2)
 bench(x-1,z,south,5,'spruce')
 post(x+4,z+1,1,3,'dark_prismarine')
 put(x+4,3,z+1,'sea_lantern')
def lamp(x,z,side,grand=False):
 dx,dz=dirs[side]
 if not room(x,z,0,7,True):return False
 if (221<=x<=227 and 157<=z<=164) or (854<=x<=861 and -690<=z<=-682):return False
 if 450<=x<=482 and -1095<=z<=-1073:return False
 if -21<x<-4 and -220<z<-198:return False
 h=7 if grand else 5
 post(x,z,1,1,'polished_blackstone')
 post(x,z,2,h-1,'polished_blackstone_wall')
 if grand:
    for i in [1,2]:
        put(x+i*dx,h-1,z+i*dz,rail('x' if dx else 'z'))
    put(x+2*dx,h-2,z+2*dz,'ochre_froglight')
    put(x+dx,h-2,z+dz,'ochre_froglight')
    put(x,h,z,'polished_blackstone_slab')
 else:
    put(x,h,z,'ochre_froglight');put(x,h+1,z,'polished_blackstone_slab')
 tables['道路灯柱']+=1
 return True
def streets():
 reserved=mask();named=mask()
 for f in sorted(geo.roads,key=lambda t:-L.roadclass(t)):
    if L.roadclass(f)<3 or f.g.length<20 or f['bridge']:continue
    w=L.width(f)
    for s in np.arange(9,f.g.length,27 if w>=8 else 38):
        p=f.g.interpolate(s)
        q=f.g.interpolate(min(s+1,f.g.length))
        normal=(np.array(q.coords[0])-np.array(p.coords[0]))[::-1]*[1,-1]
        if abs(normal[0])+abs(normal[1])<.25:continue
        for side in (-1,1):
            if side==-1 and w<=5:continue
            u,v=np.round(p.coords[0]+normal*side*(w/2+1.7)).astype('i')
            if not inside(u,v,10) or reserved[v+Z0,u+X0]:continue
            dx,dz=normal*side
            facing=(west if dx>0 else east) if abs(dx)>abs(dz) else (north if dz>0 else south)
            if lamp(u,v,facing,w>=7):
                cv2.circle(reserved,(u+X0,v+Z0),12,1,-1)
                if f.name and not named[v+Z0,u+X0]:
                    dxx,dzz=dirs[facing]
                    x=u+3*dzz;z=v+3*dxx
                    if room(x,z,1,5,False):
                        post(x,z,1,3,'polished_blackstone_wall')
                        flat(x-dzz,z-dxx,x+dzz,z+dxx,4,'dark_prismarine')
                        for face in [facing,opp[facing]]:plaque(x,4,z,face,f.name, min(2.3,10/len(f.name)))
                        cv2.circle(named,(x+X0,z+Z0),95,1,-1)
                        tables['路牌']+=1
 for f in geo.nodes:
    x,z=f.xy
    if not inside(x,z,8):continue
    if f['highway']=='bus_stop' and f.name:
        if room(x,z,3,5,False):
            bus(x,z,f.name);tables['候车亭']+=1
    elif f['highway']=='traffic_signals' and room(x,z,0,6,False) and L.road[z+Z0,x+X0]<4:
        post(x,z,1,4,'polished_blackstone_wall')
        post(x,z,4,6,'black_concrete')
        for y,c in [(4,'lime_concrete'),(5,'yellow_terracotta'),(6,'red_concrete')]:
            for s in [-1,1]:post3(x+.5,y+.32,z+.5+.51*s,.34,.34,.09,c)
    elif f['amenity'] in ('vending_machine','parcel_locker','atm') and room(x,z,0,3,True):
        post(x,z,1,2,'yellow_terracotta' if f['amenity']=='parcel_locker' else 'red_concrete')
        plaque(x,2,z,south,{'vending_machine':'饮料','parcel_locker':'快递','atm':'ATM'}[f['amenity']],1.4)
    elif f['amenity']=='fountain' and room(x,z,4,5,False):
        circle(x,z,4,0,'stone_bricks')
        circle(x,z,3,0,water)
        circle(x,z,4,1,'smooth_stone_slab',1)
        post(x,z,0,2,'quartz_pillar')
        circle(x,z,1,3,'smooth_quartz_slab')
        post(x,z,3,4,'light_blue_stained_glass')
        keep(x-4,z-4,x+4,z+4);tables['喷泉']+=1
 # Benches along the lawn and riverside; keep sightlines free.
 for f in geo.roads:
    if L.roadclass(f)>2 or f.g.length<15:continue
    for dist in np.arange(7,f.g.length,33):
        x,z=np.rint(f.g.interpolate(dist).coords[0]).astype('i')
        if not inside(x,z,10):continue
        if not (L.park[z+Z0,x+X0] or L.forest[z+Z0,x+X0] or L.watermask[rect(x-7,z-7,x+7,z+7)].any()):continue
        for face,(dx,dz) in dirs.items():
            u=x-3*dx;v=z-3*dz
            if room(u,v,2,3,False) and not L.road[v+Z0,u+X0]:
                bench(u,v,face,5);tables['园椅']+=1;break
 for x in [-9,41]:
    for z in range(-231,-123,17):
        if room(x,z,2,4,False):
            bench(x,z,west if x>10 else east,5);tables['园椅']+=1
def public_art():
 dedicated=[('王国维纪念碑',-32,-92),('西南联大纪念碑',252,-459),('清华英烈纪念碑',-125,-316),('西南联合大学纪念碑',-109,15),('清华校训',75,-94)]
 for title,x,z in dedicated:
    if not room(x,z,0,4,False,False):continue
    circle(x,z,3,0,'stone_bricks')
    flat(x-2,z-1,x+2,z+1,1,'polished_andesite_slab');flat(x-1,z,x+1,z,1,An)
    fill(x-1,2,z,x+1,4,z,'polished_blackstone')
    flat(x-1,z,x+1,z,5,'polished_blackstone_slab')
    plaque(x,3,z,south,title,min(1.5,10/len(title)),'#ffdf9b')
    keep(x-3,z-3,x+3,z+3)
    tables['纪念碑与雕塑']+=1
 for f in geo.nodes:
    if f['tourism']!='artwork' or not f.name or f.name in ('日晷','清华大学') or f.name in [k[0] for k in dedicated]:continue
    x,z=f.xy
    if not inside(x,z,5) or not geo.area.contains(f.g):continue
    h=int(max(0,L.ht[z+Z0,x+X0]))
    if L.watermask[z+Z0,x+X0] or L.building[z+Z0,x+X0] or get(x,h+1,z):continue
    if L.road[z+Z0,x+X0]>2:continue
    flat(x-1,z-1,x+1,z+1,h,'polished_andesite')
    put(x,h+1,z,'polished_blackstone')
    if '像' in f.name or f['artwork_type']=='bust' or f.name in ('马约翰','赵元任','吴晗','孔子','闻一多','朱自清','梅贻琦'):
        post(x,z,h+1,h+2,'polished_granite')
        post3(x+.5,h+3,z+.5,1.31,.91,.71,'waxed_weathered_copper')
        post3(x+.5,h+3.8,z+.5,.67,.84,.67,'waxed_exposed_copper')
    elif f.name=='清华世纪鼎':
        for i in (-1,1):
            for k in (-1,1):put(x+i,h+1,z+k,'oxidized_copper')
        fill(x-1,h+2,z-1,x+1,h+3,z+1,'waxed_weathered_copper')
        for i in [-1,1]:put(x+i,h+4,z,'prismarine_wall')
    else:
        t=['waxed_weathered_copper','red_concrete','waxed_exposed_copper','iron_block','polished_deepslate'][f.id%5]
        k=f.id%4
        if k==0:
            for i in range(12):
                ang=2*pi*i/12;post3(x+.5+cos(ang),h+3.25+sin(ang),z+.5,.56,.56,.36,t)
            post3(x+.5,h+2,z+.5,.44,.57,.41,t)
        if k==1:
            diag(x,h+2,z,x-1,h+4,z,t);diag(x,h+2,z,x+1,h+3,z,t)
        if k==2:
            post(x,z,h+2,h+3,t);put(x+1,h+3,z,t);put(x,h+4,z,t)
        if k==3:
            for i in range(7):
                post3(x+.5+.58*math.sin(i),h+2+i*.38,z+.5+.38*math.cos(i),1.1,.39,.68,t)
    plaque(x,h+1,z,south,f.name,min(1.2,4.1/max(2,len(f.name))),'#f4e0b9')
    keep(x-1,z-1,x+1,z+1)
    tables['纪念碑与雕塑']+=1

def rails():
 def raised(f,height,track=False):
    pts=np.rint(f.g.coords).astype('i')
    for (x,z),(u,v) in zip(pts,pts[1:]):
        xx,zz=dotline(x,z,u,v)
        for j,(q,p) in enumerate(zip(xx,zz)):
            if not inside(q,p,8):continue
            if not track and L.building[p+Z0,q+X0]:continue
            dx=1 if abs(z-v)>abs(x-u) else 0
            dz=1-dx
            flat(q-2*dx,p-2*dz,q+2*dx,p+2*dz,height,'polished_andesite')
            if track:
                flat(q-dx,p-dz,q+dx,p+dz,height,'gravel' if (q+p)%3 else 'polished_basalt')
                for s in [-1,1]:
                    put(q+s*dx,height+1,p+s*dz,'iron_trapdoor[half=bottom]')
                    put(q+2*s*dx,height+1,p+2*s*dz,'stone_brick_slab')
            else:
                for s in [-1,1]:
                    put(q+2*s*dx,height+1,p+2*s*dz,rail('x' if dz else 'z'))
            if j%19==0 and L.road[p+Z0,q+X0]<3:
                fill(q,height-1,p,q+1,height-1,p+1,'smooth_stone')
                fill(q,1,p,q+1,height-2,p+1,'stone_bricks')
            keep(q-2,p-2,q+2,p+2)
 for f in geo.lines:
    if f.id in (51263780,93850534,122214302):raised(f,7,True)
    if f.id in (847134633,847134637,32954942,32954939,83812275):raised(f,6)
 # Campus footbridge flights.
 for f in geo.roads:
    if f['highway']=='steps' and f['bridge']:
        x,z,x2,z2=f.bounds
        if not inside(x,z,4) or not inside(x2,z2,4):continue
        if max(x2-x,z2-z)<6:continue
        x,z=f.pts[0];x2,z2=f.pts[-1]
        xx,zz=dotline(x,z,x2,z2)
        if get(x2,6,z2)!=air and get(x,6,z)==air:pass
        elif get(x,6,z)!=air:xx=xx[::-1];zz=zz[::-1]
        else:continue
        for j,(u,v) in enumerate(zip(xx,zz)):
            a=round(12*j/(len(xx)-1));h=a//2
            if abs(x-x2)>abs(z-z2):
                flat(u,v-1,u,v+1,h,'stone_bricks')
                if a%2:flat(u,v-1,u,v+1,h+1,'stone_brick_slab')
            else:
                flat(u-1,v,u+1,v,h,'stone_bricks')
                if a%2:flat(u-1,v,u+1,v,h+1,'stone_brick_slab')
 # Green verge beside the elevated line.
 for z in range(-450,970,5):
    x=round(1124-(z+427)*.011)
    if L.road[z+Z0,x+X0]>0:continue
    hedge(x-4,z,x-4,z+3)
def furnished():
 # Western lawn and auditorium axis. Keep the sunny central strip clear.
 for x,z in [(-14,-124),(42,-127),(40,-231),(-13,-231)]:
    if room(x,z,1,4,False):urn(x,z)
 for x in [0,29]:
    for z in (-246,-248):
        for i in range(-5,6):
            if not L.road[z+Z0,x+i+X0]:
                put(x+i,0,z,grass)
                put(x+i,1,z,'red_tulip' if i%3 else 'white_tulip')
 for x in [1,27]:
    for z in [-272,-261]:
        if room(x,z,1,5,False,False):lanterns(x,z,5,3)
 # Garden planting at the southern end of the mall.
 for x,z,r in [(691,263,8),(693,359,7),(693,123,6)]:
    for j in range(48):
        ang=j*pi/24
        xx=x+round((r+1)*cos(ang));zz=z+round((r+1)*sin(ang))
        if get(xx,0,zz)==grass and not get(xx,1,zz):put(xx,1,zz,'red_tulip' if j%4 else 'white_tulip')
 # An OSM bus stop and specialty lamps complement the campus loop.
 for x,z in [(-746,99),(-508,99),(-232,104),(90,15),(302,23),(555,23),(835,24),(446,-881),(881,-878),(-152,-317),(307,-206),(307,-613)]:
    if room(x,z,3,5,False):bus(x,z,'校园巴士');tables['候车亭']+=1
 # Small rest places near the lake and the southwest teaching block.
 for x,z in [(-340,-115),(-437,-145),(-170,-312),(-99,-78),(134,-498),(-179,416),(741,-945)]:
    k=0
    for i in range(5):
        u=x+i*3
        if room(u,z,1,3,False):
            bench(u,z,south,3);tables['园椅']+=1;k+=1
    if k>1:keep(x-1,z-1,x+12,z+1)
def decorate():
 boundary();rails();streets();public_art();bikes();furnished()
 from transit import populate
 populate()
 visitor.clear_for_tour(L.special)
 status(f"Streets: {tables['道路灯柱']} lamps and {tables['自行车']} bicycles")
