"""Original classroom fixtures in sixteenths of a metre. No third-party models or artwork."""
# Reserved variants are used only inside these two saves. Each state has an ordinary vanilla fallback.
chairs=dict(swivel='cherry',pearl='bamboo_mosaic',theatre='deepslate_brick',lime='polished_tuff',
            graphite='smooth_red_sandstone',shell='deepslate_tile',sand='cobblestone',rose='mangrove',
            slate='bamboo',teal='jungle',classic='acacia',purple='polished_deepslate')
desks=dict(ice='prismarine',slatewood='tuff',maple='cobbled_deepslate',chalk='tuff_brick',lectern='polished_blackstone',slim='quartz')
def configure(seating,furn):
 seating.update({k:v+'_stairs'for k,v in chairs.items()})
 furn.update({k:v+'_stairs'for k,v in desks.items()})
# Only this optional world points these chair and desk slots to original campus meshes.
# Standard Macaw and Another Furniture furniture elsewhere keeps its standard look.
modseats=dict(zip(chairs,['acacia','birch','warped','jungle','spruce','cherry','oak','mangrove','crimson','stripped_warped','stripped_dark_oak','stripped_crimson']))
moddesks=dict(ice='warped',slatewood='dark_oak',maple='oak',chalk='birch',slim='spruce')
def pack_assets(asset,seating,furn):
 metal='gray_concrete';black='black_concrete';steel='iron_block';wood='dark_oak_planks';light='birch_planks'
 for key,shade in dict(swivel='orange_concrete',pearl='white_concrete',theatre='blue_wool',lime='lime_concrete',
          graphite='gray_wool',shell='light_gray_concrete',sand='birch_planks',rose='red_wool',
          slate='light_gray_wool',teal='cyan_wool',classic='dark_oak_planks',purple='purple_wool').items():
    support=wood if key=='classic' else metal if key in ['slate','sand','shell','teal'] else black
    seat=[(2.62,6.66,3.3,13.38,7.82,13,shade),(3,7,12,13,12.95,13.2,shade),(3.46,12.9,12.23,12.54,14.1,13.33,shade)]
    if key in ['swivel','pearl','graphite','lime','teal']:
        seat+=[(6.98,.9,7.33,9.02,6.67,9.09,metal),(2.3,.65,7.4,13.7,1.46,8.58,metal),(7.4,.65,2.3,8.6,1.46,13.69,metal)]
        for x,z in [(2.7,8),(13.3,8),(8,2.7),(8,13.3)]:seat.append((x-.6,0,z-.59,x+.6,1.13,z+.59,black))
        if key in ['swivel','pearl','teal','lime']:
            seat.extend([(1.36,6.36,4.86,2.31,11.42,9.35,metal),(1.38,11.27,.28,12.48,12.11,6.75,'smooth_quartz')])
    elif key in ['theatre','rose','teal']:
        seat.extend([(1.95,6.46,2.81,14.05,8.37,13.08,shade),(2.3,7.7,11.68,13.7,16.65,13.71,shade)])
        for x in [1.03,13.73]:
            seat.extend([(x,0,5.17,x+1.25,10.16,11.44,support),(x-.31,9.98,3.97,x+1.47,10.94,12.91,'spruce_planks')])
    else:
        for x in (3,12):
            for z in (4,11.6):seat.append((x,0,z,x+.9,6.78,z+1,support))
            if key=='classic':seat.append((x,6.4,12.2,x+.89,15.61,13.36,support))
        if key=='classic':
            seat+=[(3,13.95,12.3,12.95,15.53,13.1,shade),(4,8.13,11.95,12,12.9,13.46,'spruce_planks')]
    asset('chair_'+key,seating[key],seat)
 for key,top in dict(ice='light_blue_terracotta',slatewood=wood,maple='oak_planks',chalk='smooth_quartz',slim=light).items():
    leg=wood if key in ['slatewood','maple'] else metal
    items=[(0,11.54,2.31,16,12.4,13.53,top),(.2,4.93,2.45,15.8,11.55,3.23,top if key!='chalk' else 'light_gray_concrete')]
    for x in (1.32,13.7):
        items.extend([(x,0,6.2,x+1.08,11.61,9.04,leg),(x-.27,.01,2.9,x+1.46,.71,13.2,leg)])
    items.extend([(.47,9.4,3.24,15.53,9.83,10.64,leg),(3,12.405,5.84,9.01,12.58,11.74,'white_wool'),(9.25,12.405,6.16,13.04,12.58,11.74,'white_concrete'),(10.18,12.57,7.62,10.45,12.75,11.02,metal)])
    asset(key,furn[key],items)
 items=[(.3,0,1.2,15.7,14,14.85,'smooth_quartz'),(0,13.7,0,16,14.61,16,metal),(.5,14.56,.91,10.8,15.24,8.26,black),(1,15.25,1.41,10.3,15.33,7.75,'cyan_terracotta'),(1,14.57,9.02,10.3,14.99,13.63,'light_gray_concrete'),(11,14.55,9.2,14,15.31,13.35,'white_concrete'),(12.9,14.52,3.03,13.32,19.39,3.5,metal),(12.45,19.31,3,13.66,20.31,6.7,black),(1,1,14.84,15,12.68,14.98,'birch_planks')]
 asset('lectern',furn['lectern'],items)
