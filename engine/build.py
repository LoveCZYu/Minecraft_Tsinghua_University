from blocks import *
import land,sports
def preview(name):
 from PIL import Image
 c={'grass_block':'97b877','grass':'a5bf68','stone_bricks':'cabfb1','water':'70aec6','stone':'838485','gray_concrete':'65676a','smooth_stone':'c7c3be','andesite':'9c9c97','polished_andesite':'a9a9a6','dirt':'987555','green_terracotta':'638655','green_wool':'709742','red_terracotta':'b25543','pink_terracotta':'e4958b','white_concrete':'f6f2db','green_concrete':'517e4f','cyan_terracotta':'679499','blue_terracotta':'566e90','orange_terracotta':'db8645'}
 cls=np.uint8([list(bytes.fromhex(c.get(n,'b8aea0'))) for n in palette])
 img=cls[G];img[land.watermask>0]=[79,161,193];img[land.building>0]=[147,104,104];img[land.ht>0]=[102,156,79]
 Image.fromarray(img).resize((1088,1280)).save('work/'+name+'.png')
if __name__=='__main__':
 land.campus()
 sports.facilities()
 if 'ground' in sys.argv:preview('layout');sys.exit()
 from architecture import build
 build()
 from landmarks import build_landmarks
 build_landmarks()
 import interiors
 interiors.build();interiors.finer()
 import curves
 curves.add()
 import library2, fine
 library2.build()
 import qiuzhen
 qiuzhen.build()
 import refectory
 refectory.build()
 import sports2,precincts
 sports2.gym();sports2.additions();precincts.build()
 import services2
 services2.build()
 import portals
 portals.details()
 if 'core' in sys.argv:fine.finish();persist();sys.exit()
 from places import decorate
 decorate()
 interiors.circulation()
 from trees import grow
 grow()
 portals.clean_after();portals.targeted();portals.vertical();portals.ramps()
 import study_detail
 study_detail.fit()
 import teachingrooms
 teachingrooms.shell()
 import lift_sites
 lift_sites.add()
 teachingrooms.add()
 import sitefit
 sitefit.finish()
 import lettering
 lettering.signage()
 fine.finish()
 persist()
