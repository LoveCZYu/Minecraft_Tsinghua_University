"""Static shuttle buses and parked vehicles, built from in-game materials."""
from blocks import *
import land as L
from places import room
def vehicle(x,z,along,large,col):
 def place(u,h,v,l,d,w,t):
    xx,zz=(u,v) if along else (-v,u)
    ww,dd=(l,w) if along else (w,l)
    post3(x+.5+xx,h,z+.5+zz,ww,d,dd,t)
 length=7.5 if large else 4.36
 width=2.31 if large else 1.83
 base=1.29 if large else 1.23
 height=3.92 if large else 2.46
 half=length*.5; hw=width*.5
 # Body shell and windows. A short rectangular chassis gives the vehicle a solid core.
 place(0,base,0,length-.17,.8 if large else .56,width,col)
 place(0,1.36,0,length,.22,width*.94,'gray_concrete')
 if large:
    place(0,2.04,0,length-.2,1.52,width-.08,'black_concrete')
    place(0,2.17,0,length-.12,1.22,width-.025,'cyan_stained_glass')
    place(0,3.56,0,length-.18,.29,width,'white_concrete')
    place(0,3.83,0,length-.39,.15,width-.21,'white_concrete')
    place(-.32,3.97,0,2.45,.21,1.62,'light_gray_concrete')
    place(0,2.0,0,length-.09,.19,width+.025,'white_concrete')
    for a in [-3.58,-2.52,-1.47,-.25,.98,2.15,3.52]:
        place(a,2.06,0,.091,1.64,width+.003,'purple_concrete')
    for s in (-1,1):
        for a in [2.18,3.25]:
            place(a,1.4,s*(hw+.01),.1,1.96,.08,'black_concrete')
        signX=x+.5 if along else x+.5-s*(hw+.07)
        signZ=z+.5+s*(hw+.07) if along else z+.5
        label(signX,1.67,signZ,'清华大学',1.22,(south if s>0 else north) if along else (west if s>0 else east),'#fffaf1')
        place(3.3,2.57,s*(hw+.15),.21,.42,.28,'black_concrete')
    place(3.68,3.27,0,.14,.4,width*.84,'black_concrete')
    label(x+.5+(half+.04 if along else 0),3.32,z+.5+(0 if along else half+.04),'校园巴士',1.16,east if along else south,'#ffe794')
    for u in range(-2,3):
        xx,zz=(x+u,z) if along else (x,z+u)
        put(xx,2,zz,'gray_concrete');put(xx,1,zz,col)
 else:
    place(-.12,1.76,0,length*.64,.61,width*.92,'gray_stained_glass')
    place(-.16,2.35,0,length*.58,.15,width*.90,col)
    for u in [-1.42,0,1.12]:place(u,1.76,0,.10,.61,width*.94,col)
    put(x,1,z,col)
 for s in [-1,1]:
    place(half-.053,1.55,s*hw*.65,.16,.21,.39,'white_concrete')
    place(-half+.052,1.52,s*hw*.63,.135,.22,.27,'red_concrete')
    for k in (-1,1):
        r=.42 if large else .34
        u=k*length*.31
        place(u,1.01,s*hw,r*1.09,r*2,.16,'black_concrete')
        place(u,1+r*.38,s*hw,r*1.91,r*1.24,.18,'black_concrete')
        place(u,1+r*.5,s*(hw+.1),r*.9,r,.08,'smooth_stone')
 tables['紫色校车' if large else '停放车辆']+=1
def populate():
 for x,z,horizontal in [(-651,109,True),(182,12,True),(541,-311,False),(541,-925,False),(286,-715,False),(-484,-425,False),(770,18,True)]:
    if not L.road[z+Z0,x+X0]:continue
    zi,xi=rect(x-4 if horizontal else x-1,z-1 if horizontal else z-4,x+4 if horizontal else x+1,z+1 if horizontal else z+4)
    if L.building[zi,xi].any() or V[Y0+1:Y0+5,zi,xi].any():continue
    vehicle(x,z,horizontal,True,'purple_concrete')
    L.special[zi,xi]=1
 for f in L.geo.polygons:
    if f['amenity']!='parking' or f.g.area<220 or not L.geo.area.contains(f.g.centroid):continue
    u,v,w,l=map(int,f.bounds)
    if w-u>120 or l-v>120:continue
    count=0
    for z in range(v+4,l-2,12):
        for x in range(u+2,w-2,3):
            if not f.g.contains(L.geo.Point(x,z)):continue
            if not room(x,z,1,3,True) or L.road[rect(x-1,z-2,x+1,z+2)].any():continue
            if L.building[rect(x-1,z-2,x+1,z+2)].any() or L.special[rect(x-1,z-2,x+1,z+2)].any():continue
            flat(x-1,z-2,x-1,z+2,0,'light_gray_concrete')
            if (x+z)%5==0 and count<3:
                vehicle(x,z,False,False,['white_concrete','gray_concrete','light_gray_concrete','blue_terracotta'][(x//3+z)%4]);count+=1
