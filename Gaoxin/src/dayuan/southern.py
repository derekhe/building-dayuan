"""The raised commercial strips on the southern approach to the mall."""
from core import *
from context import GROUP
def curtain(b,g,z,h,phase,mat='refglass'):
 b.mass('greyglass',g,z,h,'roofgrit')
 for a,c,l,n in edges(g):
  b.wall(mat,a,c,z+.1,h-2.72,max(round(l/1.77),1)/12,(h-z-2.81)/46.8,.1,(phase%11)/12,.268)
  b.wall('skylight',a,c,h-2.71,h,max(1,l/9.5),1,.11)
  if l<3.5:continue
  for j,(p,q) in enumerate(tiles(a,c,1.78)):
   b.edge('alum' if not j%4 else 'stoneblue',p,lerp(p,q,.081),z,h+.11,.36 if j%4 else .69,.26)
   if j%7==0:b.edge('lineblue',p,lerp(p,q,.065),z,h-5,.1,.647)
  for Z in np.arange(z+3.59,h-2.84,3.91):b.edge('stoneblue',a,c,Z,Z+.259,.31,.176)
 b.rim('metal',g,h-.19,h+.74,.57)
 b.rim('halo',g,h+.53,h+.615,.206,.32)
 x,y=g.centroid.coords[0]
 b.cube('roof',x,y,h,20,11.72,3.9,'sill')
 for dy in [-1,1]:roof_plant(b,x,y+2.69*dy,h+3.9,6)
def make():
 random.seed(1910)
 i=1350838216;ii=778946003
 b=Mesh(GROUP,'剑南大道 · 商场南侧玻璃塔楼与商业连廊',[i,ii],'Context massing and arcade south of the main mall. Vertical and setback dimensions approximate.')
 g=footprint(i)
 p=rnd(box(-411,-114,-334,-48),7.3)
 site=box(-422,-229,-322,-25)
 b.surface('promenade',site,.1469,8.13)
 core=rnd(box(-405,-111,-339,-51),6.3)
 void=rnd(box(-386,-70,-359,-54),7.1)
 for j in range(3):
  z=.29+5.57*j
  b.mass('lobby',core.difference(buf(void,1.48)),z,z+4.53,'cool',repeat=13)
  terrace=buf(p,-.42*(j%2)).difference(void)
  b.mass('pale',terrace,z+4.48,z+5.57,'roofgrit')
  b.rim('ltgold',terrace,z+4.67,z+4.76,.117)
  b.rim('alum',terrace,z+5.57,z+6.44,.097)
  b.rim('panel',terrace,z+5.71,z+6.31,.068)
 for x in np.arange(-404,-339,5.16):
  for y in (-110,-51):
   b.pipe('inox',(x,y,.13),(x,y,16.62),.41,num=8)
   if y==-51:lamp((x,y+1.46,4.47),96,1)
 curtain(b,g,17.01,105.87,0)
 for y in (-65,-62.24,-59.48):
  b.cube('skylight',-371.67,y,15.58,27.27,2.67,.17)
  b.cube('alum',-371.67,y,15.69,27.27,.17,.27)
 q=footprint(ii)
 b.mass('curtain',q,.16,25.37,'roofgrit',repeat=14)
 for j in range(6):
  z=3.79+4.2*j;b.rim('travertine',q,z,z+.62,.817)
  if j%2:b.rim('ltgold',q,z,z+.091,.27,.437)
 ring(b,q,25.39,'metal',.63,.414)
 for y in [-148,-181,-208]:
  b.cube('plaster',-393,y,25.4,16,15,3.74,'roof')
  roof_plant(b,-393,y,29.14,5)
 # Layered terraces around an open lane off the south-east corner.
 site=rnd(box(-371,-188,-335,-121),5.55)
 for j in range(3):
  z=.21+5.36*j
  G=buf(site,-j*1.15)
  b.mass('retail',buf(G,-2.46),z,z+4.45,'sill',repeat=14.91)
  b.mass('pale',G,z+4.39,z+5.42,'paving')
  b.rim('ltgold',G,z+4.65,z+4.72,.142)
  b.rim('balcony',G,z+5.42,z+6.48,.134)
  for y in [-169,-137]:
   b.cube('limestone',-374.6,y,z+4.37,11.86,6.79,1.04)
   for s in [-1,1]:b.cube('panel',-374.6,y+s*3.26,z+5.39,11.86,.196,.98)
 for x in range(-405,-332,9):
  if -391<x<-362:continue
  tree((x,-41.1),3.24,.16)
 for y in range(-223,-27,9):
  tree((-327.6,y),random.uniform(2.51,3.51),.17)
  if not y%4:site_lamp(b,-331,y,.16,3.6)
 # Line of distinct rooftop ventilation boxes beside the circulation space.
 for j in range(4):
  x=-346-j*6.13
  b.cube('stone',x,-205,25.41,5.4,11.4,1.3,'sill')
  roof_plant(b,x,-205,26.71,3,1)
 for j in range(4):umbrella(b,(-353,-132-j*13.87),16.46,2.06)
