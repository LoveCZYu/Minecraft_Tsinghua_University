"""Study room fit-out. Thin rails, tables, wall boards and pendant lights use display geometry."""
from fine import *
from room_bounds import room_boxes
from qiuzhen import endpoints
def fit():
 frames={nm:(x,z,face) for nm,x,z,h,face in endpoints}
 count=0
 for key,(x0,z0,x1,z1) in room_boxes().items():
    if key not in frames:continue
    dx0,dz0,side=frames[key];dx,dz=dirs[side];u,v=abs(dz),abs(dx)
    lg=key.startswith('LG');h=-12 if lg else -6;Y=h+1
    width=x1-x0-1;depth=z1-z0-1
    a,bx=x0+1,x1;az,bz=z0+1,z1
    xmid=(a+bx)*.5;zmid=(az+bz)*.5
    n=int(''.join(k for k in key if k.isdigit()))
    if min(width,depth)<1:continue
    # The luminous core is real, the slim metal shell is a block display.
    for xx,zz in [(int(xmid),int(zmid))]:
        if not get(xx,h+4,zz):put(xx,h+4,zz,'light[level=15]')
    longX=width>depth
    runs=2 if min(width,depth)>5 else 1
    for i in range(runs):
        d=(i-(runs-1)*.5)*min(3.0,min(width,depth)*.42)
        t=max(1.0,min(8,max(width,depth)-1.25))
        posx=xmid+(d if not longX else 0);posz=zmid+(d if longX else 0)
        post3(posx,Y+3.37,posz,t if longX else .21,.09,.21 if longX else t,'iron_block')
        post3(posx,Y+3.325,posz,t-.12 if longX else .145,.055,.145 if longX else t-.12,SL)
    # The glazing beside the rooms on the supplied G-level photos has a narrow red identification strip.
    if not lg:
        x,z=dx0-dx,dz0-dz
        for q in (-1,1):
            i,j=x+u*q,z+v*q
            if not palette[int(get(i,h+2,j))].endswith('glass'):continue
            post3(i+.5+dx*.51,Y+1.21,j+.5+dz*.51,.97 if u else .024,.058,.97 if v else .024,'red_terracotta')
        # Put the writing surface on a solid wall, facing in. Preserve glass, doors and shared corridors.
        cx=bx if dx<0 else a if dx>0 else xmid
        cz=bz if dz<0 else az if dz>0 else zmid
        wi=width if u else depth
        i,j=math.floor(cx-.4*dx),math.floor(cz-.4*dz)
        wt=palette[int(get(i,h+2,j))]
        w=min(wi-.29,3.45 if wi>=4 else 2.44)
        if w>1.2 and wt not in ['air','green_terracotta'] and not ('door' in wt or 'glass' in wt):
            mt='smooth_quartz' if n%4!=0 else 'green_terracotta'
            for distance,y0,height,extent,material in [(.048,.91,1.25,w,'gray_concrete'),(.09,.953,1.158,w-.086,mt),(.159,.89,.04,w-.14,'iron_block')]:
                post3(cx+dx*distance,Y+y0,cz+dz*distance,extent if u else .06,height,extent if v else .06,material)
            if w>2.25 and n%3!=1:
                s=['a² + b² = c²','sin² x + cos² x = 1','F = ma','f(x) = x²','e⁰ = 1'][n%5]
                label(cx+.14*dx,Y+1.39,cz+.14*dz,s,.74,side,'#295c54' if mt=='smooth_quartz' else '#e6f3ef')
        # Trim the wall on the latch side with light oak, avoiding the opening itself.
        sx,sz=a if dx==0 else cx,az if dz==0 else cz
        if min(width,depth)>2:
            post3(sx+.08*(1 if sx==a else -1),Y+.05,sz+.08*(1 if sz==az else -1),.135,2.94,.135,'stripped_oak_log')
    # Retain each desk and chair's footprint, introduce reading lamps and workstations.
    desks=0
    for i in range(a,bx):
        for j in range(az,bz):
            state=palette[int(get(i,h+1,j))]
            if state.startswith(furn['desk']+'['):
                desks+=1
                if lg:continue
                face=next((face for face in dirs if 'facing='+face in state),south)
                if desks==1:furni(i,h+1,j,'computer' if n%5==2 else 'study',face)
                elif desks==3 or (i+j+n)%4==2:furni(i,h+1,j,'study',face)
    if not desks and min(width,depth)>1:
        # Carrels in the narrowest rooms. These stay out of the collision grid.
        i=bx-.47 if dx<0 else a+.47 if dx>0 else xmid
        j=bz-.47 if dz<0 else az+.47 if dz>0 else zmid
        post3(i,Y+.73,j,1.42 if u else .72,.075,.72 if u else 1.42,'birch_planks')
        for q in (-1,1):post3(i+q*u*.61,Y,j+q*v*.61,.07 if u else .62,.73,.07 if v else .62,'gray_concrete')
        post3(i,Y+.807,j,.46,.036,.33,'white_wool')
    count+=1
 tables['水磨房间照明和家具细节']=count
 # Vertical signs and a strip of pale oak at the three main G-level galleries.
 for x,z,txt in [(-684,-369,'宁静斋'),(-668,-261,'明志斋'),(-668,-322,'致远斋')]:
    f=south if x==-684 else east
    a,c=dirs[f];u,v=abs(c),abs(a)
    xx=x+.5+a*.755-u*1.64;zz=z+.5+c*.755-v*1.64
    post3(xx,-5,zz,.64 if u else .115,3.2,.64 if v else .115,'red_terracotta')
    for j,ch in enumerate(txt):
        label(xx+a*.075,-2.41-j*.47,zz+c*.075,ch,1.1,f,'#fff8e7')
    post3(xx-u*.445,-5,zz-v*.445,.14,3.2,.14,'stripped_birch_log')
