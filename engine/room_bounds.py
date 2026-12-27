"""Integer room bounds in the game's X/Z grid. Coordinates are approximate."""
east,west,north,south='east','west','north','south'
def houde_bounds():
 def xy(u,v):return int(round(-652+(u-337)*.192)),int(round(-397+(v-215)*.202))
 def bounds(u,v,w,t):return (*xy(u,v),*xy(w,t))
 spaces=[]
 def series(first,last,u,v,w,t,side,stepX=False):
    total=last-first+1
    for k in range(total):
        if stepX:box0=(u+k*(w-u)/total,v,u+(k+1)*(w-u)/total,t)
        else:box0=(u,v+k*(t-v)/total,w,v+(k+1)*(t-v)/total)
        spaces.append((first+k,bounds(*box0),side))
 series(1,9,338,310,365,507,east)
 series(21,25,466,267,508,382,west)
 series(26,28,504,351,580,382,south,True)
 series(41,44,552,420,582,488,west)
 series(81,86,338,536,364,664,east)
 series(52,57,551,532,580,615,west)
 series(58,60,462,540,533,570,south,True)
 series(71,74,545,618,580,683,west)
 series(75,78,445,619,545,641,south,True)
 series(91,91,400,708,414,747,east)
 series(94,98,546,702,579,790,west)
 series(101,106,545,792,577,886,west)
 series(113,114,445,790,482,837,east)
 series(115,115,452,860,481,883,east)
 series(121,125,372,833,402,954,east)
 series(144,144,539,991,576,1005,south,True)
 series(141,143,444,1018,498,1049,north,True)
 series(145,146,499,1021,529,1054,east)

 series(153,153,502,1081,535,1129,east)
 series(154,156,446,1086,496,1117,south,True)
 series(157,158,444,1158,479,1179,north,True)
 series(159,163,367,1152,444,1178,north,True)
 series(164,164,371,1103,392,1146,east)
 # Numbering runs back along the reverse side of several corridors.
 spaces[:]=[(next((a+b-no for a,b in [(58,60),(75,78),(121,125),(154,156),(157,158),(159,163)] if a<=no<=b),no),r,f) for no,r,f in spaces]
 return spaces

def room_boxes():
 import json
 from pathlib import Path
 r={'G%03d'%n:box for n,box,side in houde_bounds() if min(box[2]-box[0],box[3]-box[1])>=2}
 r.update({'LG'+v['no']:v['bounds'] for v in json.loads(Path('data/lg.json').read_text(encoding='utf8'))})
 r.update(G331C=(-716,-378,-707,-370),G347=(-715,-398,-705,-391),G318=(-694,-383,-686,-375),G278=(-695,-270,-686,-263),G196=(-695,-197,-687,-190),G197=(-686,-197,-678,-190))
 return r
