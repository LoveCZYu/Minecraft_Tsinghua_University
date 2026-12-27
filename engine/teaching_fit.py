"""Reading-room and lecture furniture choices, interpreted from the corresponding public VR views.
The furniture count and coordinates are illustrative at 1 block/metre, never a room survey.
"""
from fine import *
import numpy as np
def style(r):
 ix,no=r['b'],r['cn']
 seat,desk,curtain,board,wall,ground,accent='sand','chalk','blue','green',W0,SD,None
 tablet=False
 if ix==268:
    seat,desk,curtain,board='shell','chalk',None,'double'
    if no in ('5305','5307','5403','5404','5405','5406','5407'):seat,board='purple','green'
    if no in ('5310','5312','5313','5314','5316','5513'):accent='purple_terracotta'
 elif ix==465:
    seat,desk,curtain,board='theatre','maple',None,'double'
    if no=='215':seat,desk='graphite','slatewood'
    if no=='418':seat,desk,board='graphite','chalk','screen'
 elif ix in (333,346,371,468):
    seat,desk,curtain,board,wall={333:('shell','chalk',None,'screen',W0),346:('slate','chalk','gray','double',WO),371:('rose','chalk',None,'screen',WB),468:('slate','chalk',None,'screen',WB)}[ix]
 elif ix==235:
    seat='theatre' if no in ('300','301','303','304','321','325','331','370','401','403','404','405') else 'sand'
    if no in ('309','311'):curtain='light_blue'
    if no=='407':seat,desk,curtain,board,wall,ground='rose','slatewood','red','screen','mangrove_planks','dark_oak_planks'
 elif ix==335:
    seat,desk,curtain='sand','maple',None
    if no=='403':seat,desk='classic','slatewood'
 elif ix==336:
    seat,desk='slate','ice' if no!='103' else 'chalk'
 elif ix==339:
    seat,desk,curtain,ground='classic','slatewood','white','dark_oak_planks'
    if no in ('101','201','212'):seat,board='graphite','screen'
    if no in ('207','208'):board='double'
 elif ix==340:
    seat,curtain='sand' if no in ('301','303','304')else 'graphite','light_blue' if no in ('303','304')else 'blue'
 elif ix==345:
    seat,curtain,board='shell',None,'double'
    if no.endswith('05'):seat='sand'
 elif ix==352:
    seat,curtain,wall,board='graphite' if no[1] in '13' else 'shell','gray',WB,'double'
    if no.endswith('S'):
        seat='lime' if no.startswith('44') or no in ('4502S','4504S') else 'swivel'
        curtain,board,tablet=None,'white',not no.startswith('45')
 elif ix in (354,355):
    seat,curtain,board,ground='graphite',None,'screen','gray_terracotta'
    if no=='1101':seat,tablet='lime',True
    elif no in ['1102','1103']:wall,seat,board=WB,'shell','white'
    elif no in ['2101','2102','2301','2302','3200','3300']:seat,board,ground='lime'if no.startswith(('21','33'))else 'slate','double',SC
    elif no.startswith('34'):
        seat,ground='graphite','smooth_quartz'
        if no=='3409':seat='lime'
    elif no.startswith('3'):
        accent={'1':'blue_concrete','2':'magenta_terracotta','3':'lime_terracotta'}[no[1]]
        tablet=no not in ('3104','3203','3205','3207','3303','3304','3305','3309')
        if no=='3104':seat,board='theatre','green'
    else:tablet=no not in ('1200','1206','1208','1300','1302','1304')
 elif ix==358:
    seat,desk,board='theatre','slatewood','double'
 elif ix==361:
    seat,desk='sand','chalk'
 elif ix==362:
    if no.startswith('6A0'):
        seat,desk,board,tablet='swivel','chalk','screen',True
        if no in ('6A002','6A004'):seat,desk,tablet='graphite','maple',False
        if no in ('6A003','6A005'):seat='teal'
        if no in ('6A010','6A011','6A013'):seat,desk,board,tablet='graphite','chalk','green',False
        if no in ('6A012','6A014'):seat,desk,board,tablet='graphite','maple','green',False
        if no in ('6A016','6A017','6A018'):seat,desk,board,tablet='sand','slim','double',False
    elif no[2:] in ('207','307','407'):seat,desk='teal','maple'
    elif int(no[-2:])>=14:seat,desk,board='sand','slim','double'
    else:seat,desk='sand','chalk'
 elif ix==462:
    seat,desk,curtain,board,ground='shell','slatewood',None,'green','gray_terracotta'
    if no in ('LG1-02','LG1-22','A210','A310'):seat,desk,board='graphite','chalk','white'
    if no in ('A210','A310'):tablet=True
    if no in ('A207','A208','A307','A308','A406','A407','A408','A419','LG1-13'):seat,desk='graphite','chalk'
    if no in ('A108','LG1-01','LG1-21'):desk='maple'
 elif ix==570:
    seat,desk,curtain,board='graphite','slim',None,'screen'
    if no in ('B105','B110'):seat,desk,board,wall='sand','maple','white',WO
    if no in ('B107','B108'):seat,tablet='teal',True
    if no=='B122':seat,desk,board,wall='shell','chalk','white',WO
 elif ix==580:seat,desk,curtain='slate','ice' if no=='112' else 'chalk','brown'
 elif ix==581:
    seat,desk,curtain='graphite','maple','white'
    if no!='3217':seat,desk,curtain='shell','ice','blue'
 return dict(chair=seat,desk=desk,curtain=curtain,board=board,wall=wall,ground=ground,tablet=tablet,accent=accent)
def front_wall(r,rear,d,ext,h,top):
 du,dv=dirs[d];ix=r['b'];style0=style(r);surface=style0['board']
 first=1.88 if top-h>=4 else 1.75
 boardheight=min(2.95 if ix in (333,346,371,468)else 1.53,top-h-first-.23)
 extent=ext if surface!='screen' or ix in (333,371,468) else min(ext,3.29)
 xx,zz=rear[0]+.5+du*.53,rear[1]+.5+dv*.53
 def panel(dx,y,dist,width,height,depth,material):
    post3(xx+du*dist+abs(dv)*dx,h+y,zz+dv*dist+abs(du)*dx,width if not du else depth,height,width if not dv else depth,material)
 panel(0,first-.06,0,extent+.09,boardheight+.11,.052,BC if surface=='screen' or ix not in (335,339,462) else 'dark_oak_planks')
 mat=dict(green='green_terracotta',white=Q,screen='black_concrete',double='green_terracotta')[surface]
 panel(0,first,.037,extent,boardheight,.038,mat)
 panel(0,first-.069,.08,extent+.145,.059,.17,'iron_block' if surface!='screen'else BC)
 if surface=='double':
    panel(0,first+boardheight/2,.091,extent,.043,.036,'iron_block')
    if extent>=3.5:panel(0,first,.091,.042,boardheight,.036,'iron_block')
 if surface in ['green','double'] and extent>2.25:
    panel(-.22*extent,first+.012,.149,.19,.039,.038,'white_concrete')
    panel(-.35*extent,first-.007,.124,.23,.067,.073,'stripped_oak_wood')
 if ix in (235,336,345,361,362,358,352,462) and extent>=3.4 and surface!='screen':
    panel(extent*.23,first+boardheight-.053,.141,extent*.5,.10,.144,'iron_block')
    if ix in (235,358) or r['cn'].endswith('05'):
        panel(extent*.23,first+.18,.155,extent*.47,boardheight-.23,.025,'white_concrete')
 if extent>=2.29:
    for sg in (-1,1):panel(sg*(extent/2-.07),min(top-h-.58,first+boardheight+.11),.18,.26,.43,.245,'black_concrete')
 if surface in ('double','green') and top-h>=4 and extent>=1.96:
    x,z=xx+1.91*du,zz+1.91*dv
    post3(x,top-.36,z,.074,.36,.074,'iron_block')
    post3(x,top-.51,z,.46,.18,.44,Q)
    post3(x-du*.225,top-.48,z-dv*.225,.115,.092,.115,DK)
def sidewalls(r,mid,u0,w0,du,dv,x0,z0,U,W,h,top,free):
 conf=style(r);shade=conf['curtain'];accent=conf['accent']
 # Look for a side close to glazing, keep every opening and avoid the main aisle.
 if top-h<4 or (not shade and not accent):return []
 options=[]
 for sign in (-1,1):
    nx,nz=sign*abs(dv),sign*abs(du)
    face=next(i for i,v in dirs.items() if v==(-nx,-nz))
    seen=[]
    for v,u in zip(*np.nonzero(mid)):
        if mid[v+nz,u+nx] or (u,v)in free or abs(U-u)+abs(W-v)<3:continue
        if (u-u0)*du+(v-w0)*dv<1:continue
        x,z=int(x0+u),int(z0+v)
        if any(get(x,hh,z) for hh in (h+2,h+3)):continue
        if any('door' in palette[get(x+nx,hh,z+nz)]for hh in (h+1,h+2)):continue
        glazed=any('glass' in palette[get(x+nx*k,h+2,z+nz*k)] for k in (2,3))
        seen.append((x,z,glazed))
    score=sum(1+4*int(wi) for x,z,wi in seen)
    if seen:options.append((score,face,nx,nz,seen))
 if not options:return []
 _,face,nx,nz,seen=max(options);curtains=[]
 for i,(x,z,glazed) in enumerate(seen):
    if accent:
        for hh in range(h+1,top):
            if palette[get(x+nx,hh,z+nz)] in [W0,'stripped_birch_wood',Q]:put(x+nx,hh,z+nz,accent)
    if not shade:continue
    if glazed:
        for hh in (h+2,h+3):
            if palette[get(x+nx,hh,z+nz)] in [W0,'stripped_birch_wood',Q,'dark_oak_planks',T1]:put(x+nx,hh,z+nz,'light_gray_stained_glass')
    if (i%5) not in (0,1,2):continue
    # Thin fabric in the vanilla export and an operable paired curtain in the furniture edition.
    px,pz=x+.5+.425*nx,z+.5+.425*nz
    start=len(details)
    post3(px,h+3.82,pz,.092 if nx else 1.,.05,.092 if nz else 1.,'spruce_planks')
    post3(px,h+1.93,pz,.078 if nx else .995,1.89,.078 if nz else .995,shade+'_wool')
    curtains.append([x,h+2,z,face,shade,start])
 return curtains
