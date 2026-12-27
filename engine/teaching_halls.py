"""Special details for classrooms described in Tsinghua's virtual tour and campus news.
All interior coordinates are interpretations for this walkable model.
"""
from fine import *
from curves import panel,xbar
from pathlib import Path
import json
HALLS={333,346,371,468}
def upper():
 # Use the west lobby to reach the gallery without interfering with the hall below.
 flat(-50,-259,-48,-246,4,'dark_oak_planks')
 flight(-50,-250,north,0,4,2,'smooth_quartz',False)
 for z in range(-259,-245):
    put(-48,5,z,'light_gray_stained_glass_pane')
    if z%4==0:put(-49,7,z,'light[level=15]')
 slabboard(-50,3,-255,south,'西阶梯教室',3.7)
def lights(t):
 if t['b']not in HALLS:return
 ix=t['b'];top=t['ceiling']
 if ix==333:
    # Pairs of sloped timber soffits and strip luminaires in the west hall.
    for x in range(-45,-28,3):
        for dr in (-1,1):
            post3(x+.5,top-.87,-252.5+4.1*dr,.21,.18,6.96,'spruce_planks')
            post3(x+.5,top-.94,-252.5+4.1*dr,.16,.07,5.29,SL)
    for z in range(-258,-245):
        for x in range(-45,-28):
            if get(x,7,z)==0:put(x,7,z,'spruce_planks')
 if ix in (468,371):
    # Curved, slim ceiling baffles inspired by the two fan-shaped halls.
    cx,cz=(800.0,157.5)if ix==468 else (790.4,-57)
    amin,amax=(.13,1.39)if ix==468 else (-.68,.68)
    for r in ([6,9.0,12.0,15.0,18.0] if ix==468 else [6,9,12,15]):
        span=(amax-amin)/16
        for k in range(16):
            a=amin+span*(k+.5);u,w=cos(a),sin(a)
            x,z=cx+r*u,cz+r*w
            axes=[(-w,0,u),(0,1,0),(-u,0,-w)]
            panel((x,top-.44,z),(span*r+.074,.31,.18),axes,'smooth_quartz')
            panel((x,top-.599,z),(span*r+.075,.024,.078),axes,SL)
def atrium():
 # Preserve the existing central stair at 955. Balconies and classroom doors are outside this bay.
 a,z,c,d=940,-328,952,-322
 for h in [13,18]:
    fill(a+1,h-1,z+1,c-1,h,d-1,air)
    for x in range(a,c+1):
        for w in range(z,d+1):
            if x not in (a,c) and w not in (z,d):continue
            if get(x,h,w)==air:put(x,h,w,'smooth_quartz')
            put(x,h+1,w,'light_gray_stained_glass')
            if w in (z,d):
                post3(x+.5,h+2,w+.5,1,.074,.115,'dark_oak_planks')
 for x in (a,c):
    for w in (z,d):
        post(x,w,10,21,'smooth_quartz')
        post3(x+.5,10.23,w+.5,1.07,.35,1.07,'purple_concrete')
 for x in range(a+1,c):
    for w in range(z+1,d):
        put(x,9,w,'smooth_stone')
        if x%3==0 and w%2==0:put(x,21,w,'sea_lantern')
 # Hung violet strips are individually articulated along a descending curve.
 for i in range(81):
    u=i/80;phi=3.55*pi*u+.12;x=946.5+3.35*cos(phi);w=-324.5+1.68*sin(phi)
    y=20.60-u*6.60+.40*sin(2*phi)
    xbar(x,y,w,.209,.88,.18,.148*sin(phi),('purple_concrete','purple_wool','magenta_terracotta','purple_terracotta')[i%4])
    if i%9==0:post3(x,y+.32,w,.023,21.95-y-.32,.023,'iron_block')
 seats=[]
 for j,line in enumerate(('11101010101','01001110101','01001010111')):
    for i,code in enumerate(line):
        if code=='0':continue
        x,z=941+i,-326+j
        if get(x,10,z)!=0:continue
        put(x,10,z,'purple_wool');seats.append([x,10,z])
 for x in range(941,952):
    if x%3==0:put(x,12,-323,'light[level=15]')
 Path('work/atrium.json').write_text(json.dumps(seats),encoding='utf8')
def finish(rows):
 for t in rows:lights(t)
 if any(t['b']==333 for t in rows):upper()
 if any(t['b']==268 for t in rows):atrium()
