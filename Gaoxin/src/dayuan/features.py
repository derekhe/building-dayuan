from core import *
def landscape():
 b=Mesh(PARK,'西园 · 绿篱迷宫、活动场和林荫道',desc='West hedge pattern and sports paving inspired by the view from above Ruyi Bridge. Locations indicative.')
 # Low clipped hedge maze between the two tree-lined axes.
 x,y=-156.6,102
 g=box(x-13.05,y-16.1,x+13.05,y+16.1)
 b.surface('sandpath',g,.352,3)
 for j in range(-4,5):
  q=[]
  for k in range(-3,4):
   q.append((x+k*3.94,y+3.17*j+(1.74 if k%2 else -1.73)))
  if j<0 and not j%2:q=q[:-1]
  elif j%2:q=q[1:]
  T=track(q,1.21)
  b.mass('shrub',T,.36,1.57,'meadow',scale=2.41)
  b.mass('green',buf(T,-.21),1.57,1.72,'moss')
 for d in (-1,1):
  for j in range(-4,5):
   if d*j in (2,-3):continue
   tree((x+d*15.31,y+j*3.88),1.65,.31,1)
 # Two open play courts south of the west axis.
 x,y=-173,-152
 play=af.rotate(Polygon(oval((x,y),30,18,42)),-7)
 b.surface('running',play,.34,7.6)
 g1=af.rotate(Polygon(oval((x-5,y+1),21,13.23,35)),-13)
 b.surface('turquoise',g1,.36)
 for i,(u,v,r) in enumerate([(-15,1,6.13),(0,6,4.77),(15,0,7.49),(1,-7,3.79)]):
  p=(x+u,y+v)
  b.surface(['clearblue','pale','ochreflower','stoneblue'][i],disc(p,r),.372)
  b.rim('china',disc(p,r-.24),.372,.412,.137)
  if not i%2:
   for j in (-1,1):
    for k in (-1,1):b.pipe('bamboo',(*add(p,(j,k),1.2),.385),(*add(p,(j,k),1.2),3.01),.097,num=6)
   b.pipe('saffron' if i else 'vermilion',(*p,2.98),(*p,4.43),2.94,.22,num=6)
   b.cube('bamboo',*p,1.56,2.85,2.85,.21)
   b.beam('china',(*add(p,(1,0),1.23),1.67),(*add(p,(1,0),5.3),.62),1.02,.12)
 # Open northern meadow with parallel autumn tree lines and stepping strips.
 x,y=9,146
 sq=af.rotate(box(x-54,y-19,x+55,y+19),-9)
 b.surface('meadow',sq,.262)
 for v in (-13.13,0,13.13):
  P=(x-53,y+v+8);R=(x+53,y+v-8)
  for j,(a,c) in enumerate(tiles(P,R,4.86,.25)):
   b.surface('pale' if j%3 else 'promenade',strip(a,c,1.57),.321)
   if j in (3,4,5,6,15,16,17,18):
    t=add(a,(.153,.98),2.79)
    tree(t,2.13,.325)
    if (j+int(v))%3:b.blob('ochreflower' if j%2 else 'wheat',*t,4.1,2.33,2.11,2.32,8)
 # Neighbourhood centre on the west side of the canal, next to the south bridge.
 a=box(-61,-204,-35,-116)
 b.surface('paving',buf(a,3),.284)
 b.mass('clad',a,.32,11.88,'roofgrit',repeat=19.31)
 for u,v,l,n in edges(a):
  for j in range(3):
   z=.36+j*3.83
   b.wall('retail',u,v,z,z+3.1,l/14,1,.05)
   b.edge('brick',u,v,z+3.1,z+3.87,.53,.277)
  for p,q in tiles(u,v,7.42):
   b.edge('chestnut',p,lerp(p,q,.14),.3,12.12,.96,.53)
 ring(b,a,11.87,'terracotta',.67,.47)
 roof_plant(b,-48,-137,11.89,4)
 b.mass('shadowed',box(-66,-198,-58,-179),.23,13.01,'sill')
 pergola(b,(-60,-188),(-36,-188),12.11,9.91)
 b.mass('chestnut',box(-72,-116,-34,-104),.27,13.69,'groundcover')
 b.surface('turquoise',box(-34,-197,-23,-130),.315)
 for k in (-180,-152,-143):b.surface('ochreflower',disc((-29,k),4.53),.326)
 return sh.union_all([g,play,sq,buf(a,4),box(-73,-118,-32,-102),box(-33,-197,-21,-130)])
def gable(b,g,h):
 x,y,X,Y=g.bounds
 c=(Y+y)*.5
 b.face('china',[(x-.22,y-.46,h+.52),(X+.23,y-.46,h+.52),(X+.23,c,h+3.01),(x-.22,c,h+3.01)])
 b.face('pale',[(x-.22,c,h+3.01),(X+.23,c,h+3.01),(X+.23,Y+.51,h+.52),(x-.22,Y+.51,h+.52)])
 for u in [x,X]:
  b.face('alabaster',[(u,y,h+.44),(u,c,h+2.99),(u,Y,h+.44)])
 b.edge('sill',(x-.3,c),(X+.29,c),h+2.94,h+3.17,.36)
 for k in np.arange(x,X,.89):
  for v in [y-.46,Y+.51]:b.beam('sill',(k,c,h+3.01),(k,v,h+.52),.053,.08)
