"""Original full-size classroom, laboratory, gym and furniture models for the embedded pack."""
def register(pack):
 from fine import seating,furn
 model=pack['model'];bs=pack['blockstate'];box=pack['box'];make=pack['make'];dirs=pack['directions']
 def asset(n,key,shapes):
    textures={a[-1]:'minecraft:block/'+('quartz_block_bottom' if a[-1]=='smooth_quartz' else a[-1]) for a in shapes}
    model('v2_'+n,make(textures,[box(*a) for a in shapes],False))
    v=dirs('v2_'+n)
    if not n.startswith('chair_'):
        for spec in v.values():spec['y']=(spec['y']+180)%360
    bs(key,v)
 light='birch_planks';oak='oak_planks';walnut='dark_oak_planks';steel='iron_block';black='black_concrete';mute='gray_concrete';white='white_concrete';blue='blue_wool';red='red_wool';lamp='sea_lantern'
 def legs(x1,z1,x2,z2,h,t,w=.82):
    return [(x,0,z,x+w,h,z+w,t) for x in [x1,x2-w] for z in [z1,z2-w]]
 for k,c in [('oak',oak),('blue',blue),('red',red),('gray',mute),('white',white),('lounge','green_wool')]:
    a=legs(2.5,2.7,13.5,13.1,7,walnut if k=='oak' else mute)
    a += [(2,6.32,2.1,14,7.8,13.75,c),(2.42,7.4,12.4,3.3,15.5,13.45,walnut),(12.55,7.4,12.4,13.46,15.5,13.45,walnut),(2.2,10.33,12.35,13.8,15.25,13.5,c)]
    if k in ('lounge','gray','blue'):
        a.extend([(1,6,1,15,8.8,14,c),(1,8,11,15,16,14,c),(1,7,2,2,11,13,mute),(14,7,2,15,11,13,mute)])
    asset('chair_'+k,seating[k],a)
 from campus_furniture import pack_assets
 pack_assets(asset,seating,furn)
 def desk(style,wood):
    base=legs(.95,1.75,15.05,14.25,11.45,walnut if wood==oak else mute,1)
    base+=[(0,11.19,1,16,12.16,15,wood),(.75,10.4,1.55,15.25,11.2,2.45,mute)]
    if style=='desk':
        base.extend([(1.6,12.16,7,8.1,12.27,12.8,white),(8.25,12.16,7.1,14.25,12.28,12.85,'white_wool'),(11,12.28,9,11.24,12.52,13,black)])
    if style=='study':
        base.extend([(1,12.16,2,4,12.54,4.4,mute),(2.17,12.54,2.96,2.69,18.54,3.4,mute),(1.3,18.28,1.9,8.9,18.94,4.97,'green_concrete'),(1.8,17.99,2.4,8.4,18.3,4.6,lamp),(4,12.16,7,11,12.44,12.8,white),(12,12.16,3,15,13,8,'red_terracotta'),(11.94,13,3,15.01,13.35,8,light)])
    if style=='computer':
        base.extend([(6,12.16,2,10,12.51,7,mute),(7.5,12.3,3,8.5,16,4.2,black),(1,14,3.9,15,22,4.62,black),(1.46,14.6,4.62,14.53,21.52,4.71,'cyan_concrete'),(2.3,15.5,4.72,10.25,20.5,4.81,'light_blue_concrete'),(2,12.16,9,12,12.61,12,mute),(13,12.16,8,14.7,12.81,10,black),(1.2,0,3,5,8.7,12,mute)])
    if style=='lab':
        base.extend([(1,0,2,6,11.3,14,white),(10,12.16,4,10.5,20,5,steel),(8,17,4.04,13.2,17.5,5,black),(2,12.16,4.3,6,16.7,9.5,'cyan_terracotta'),(2.8,16.7,5,4,18.7,8,steel),(1,13,1.2,7,13.7,2.8,'blue_concrete')])
    if style=='meal':
        base.extend([(2,12.2,4,13,12.39,12,steel),(3,12.39,5.2,8,13.18,10,'white_wool'),(9,12.4,7,12,13.1,10,'orange_terracotta'),(13,12.19,2,15,15.3,4,'white_terracotta')])
    return base
 for k,t in [('desk',light),('study',oak),('computer',light),('lab',white),('meal','smooth_quartz')]:asset(k,furn[k],desk(k,t))
 asset('counter',furn['counter'],[(.4,0,.4,15.6,13.32,15.3,oak),(0,13.3,0,16,14.5,16,'smooth_quartz'),(.8,1,15.35,15.2,2.7,15.61,mute),(.8,8.4,15.35,15.2,11.2,15.54,walnut)])
 asset('librarian',furn['service'],[(0,0,.4,16,13.8,14.7,walnut),(0,13.73,0,16,14.83,16,light),(.5,3,14.7,15.5,12,15,oak),(6,14.83,2,10,17,5.3,mute),(2,16.73,4,14,22,5.1,black),(3,17.25,5.1,13,21.6,5.2,'light_blue_terracotta')])
 asset('rest',furn['sofa'],[(0,0,1,16,4.6,15,walnut),(0,4,1,16,16,6,'orange_terracotta'),(.1,4,5,15.9,7.2,15.8,'orange_wool'),(.48,7,4.7,15.52,15,7,'orange_wool')])
 asset('sink',furn['basin'],[(4,0,4,12,10,10,'smooth_quartz'),(1,9,1,15,10,14,white),(2,10,3,14,11,13,'light_blue_stained_glass'),(0,10,0,16,12,3,white),(0,10,13,16,12,15,white),(0,10,2,2,12,14,white),(14,10,2,16,12,14,white),(7.2,12,1.3,8.8,16.4,2.2,steel),(7.2,15.9,1.3,8.8,16.7,6.6,steel)])
 a=[(.5,0,1,15.5,30,14,white),(.22,0,.5,15.8,3,15,mute),(1,3,13.9,15,29.18,14.56,'red_terracotta'),(2,5,14.5,11.3,27.8,14.63,black),(2.9,5.65,14.6,10.6,7.48,14.8,'gray_concrete'),(12,18.34,14.6,14,22.7,14.85,'light_blue_concrete'),(1,28.52,14.5,15,29.2,14.75,lamp)]
 for i in range(4):
    for j in range(3):
        a.append((2.7+j*2.8,10+i*4.5,14.64,4.6+j*2.8,13.18+i*4.5,14.95,[blue,red,white,'lime_concrete','yellow_concrete'][(j*3+i)%5]))
    a.append((2.3,9.7+i*4.5,14.63,10.99,10.1+i*4.5,15,steel))
 asset('drink',furn['vendor'],a)
 asset('printer',furn['printer'],[(2,0,1,14,14,13,white),(1,14,0,15,18.8,14,mute),(2,18.8,1,14,20,13,white),(3,20,2,13,21,9,mute),(2,13,13,14,15,14,black),(4,14.9,13.9,12,15.1,17,'white_wool'),(10,16.2,14,14,18.2,14.8,'cyan_concrete')])
 asset('treadmill',furn['gym'],[(1,.22,-5,15,1.91,17,mute),(2,1.77,-4,14,2.1,16,black),(1,0,0,2,15,2,steel),(14,0,0,15,15,2,steel),(.4,14,0,15.4,15,7,mute),(4,15,1,12,18,2.4,'gray_terracotta'),(5,15.6,2.4,11,17.8,2.5,'light_blue_terracotta')])
 asset('quiet',furn['quiet'],[(0,0,0,16,1,16,mute),(0,1,0,16,31,1,'cyan_terracotta'),(0,1,1,1,31,16,mute),(15,1,1,16,31,16,mute),(0,30,1,16,31,16,mute),(1,30,3,15,30.4,11,lamp),(1,15,1,15,16,7,light),(1,6,3,15,8,12,'blue_concrete'),(1,1,15,15,30,15.27,'cyan_stained_glass'),(12,12,15.3,12.83,19,16,white)])
 asset('bed',furn['bed'],[(.5,0,0,15.5,4,16,oak),(.4,4,0,15.6,7.22,16,'light_blue_wool'),(.6,7,0,15.4,7.9,5,white)])
 asset('drawer',furn['nightstand'],[(1,0,1,15,10,15,light),(3,7,15,13,7.9,15.45,mute),(3,3,15,13,3.9,15.45,mute)])
 asset('piano',furn['piano'],[(0,0,0,16,19,8,black),(0,11,8,16,13,14,black),(0,13,8,16,13.5,14,white)]+[(j,13.5,8,j+.7,14,11,black) for j in [1,3,6,8,10,13,15]])
