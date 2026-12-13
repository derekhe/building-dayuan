"""Dayuan Central Park. Water and circulation use the same ENU frame as the mapped buildings."""
from core import *
import courts,lake,bridges,features
def buildings():
 out=[]
 ids=[483995255,483995256,483995257,483995258,483995259,483995261,483995262,483995263,483995264,483995265,483995267,1350939748,667611167]
 b=Mesh(FIELD,'湖岸生活街 · 前场与小院')
 south=rnd(Polygon([(1,-228),(1,-155),(124,-155),(179,-142),(205,-152),(223,-175),(242,-225)]),4.7)
 b.surface('groundcover',south,.189,8)
 front=track([(18,-235),(18,-206),(85,-205),(157,-209),(214,-207),(215,-155)],6.2)
 b.surface('paving',front,.243)
 out.append(front)
 for j,i in enumerate(ids):
  n=j<3;cab=i==667611167
  name=('湖畔书屋' if n else '园林小筑' if cab else '天府三街 · 低层街区')
  b=Mesh(FIELD,name+' %02d'%(j+1),[i],'Mapped footprint. Approximate low-rise profile from park aerials.')
  g=footprint(i);x,y=g.centroid.coords[0];w,d,X,Y=g.bounds
  h=4.45 if cab else [6.37,8.57,8.13,7.36,6.93,5.46,7.42,8.04,6.74,7.14,11.84,9.13][j]
  k='chestnut' if j in (5,7,10) else 'alabaster' if j%2 else 'plaster'
  deck=g.buffer(3.31 if n else 2.61,quad_segs=2)
  b.surface('paving' if j%2 else 'promenade',deck,.283+j*.001,4.89)
  b.mass('storefront',g,.12,h,'roofgrit',repeat=16.2)
  b.mass(k,buf(g,.713),h-.6,h+.3,'roofgrit')
  ring(b,g,h+.28,k,.43,.26)
  for a,c,l,v in edges(g):
   if l<1.37:continue
   for U,V in tiles(a,c,3.45):
    b.edge(k,U,lerp(U,V,.139),.34,h-.37,.57,.23)
   b.edge('bamboo',a,c,h-.87,h-.49,.59,.32)
   b.edge('ltgold',a,c,h-.931,h-.864,.08,.48)
   if h>6.5:b.edge(k,a,c,h*.48,h*.48+.28,.82,.37)
   if l>8 and (v[1]>.83 if not n else v[0]<-.76):
    b.edge('bamboo',a,c,3.1,3.37,2.68,1.16)
    for p,q1 in tiles(a,c,4):b.beam('bronze',(*add(p,v,2.2),.28),(*add(p,v,2.2),3.16),.123)
    lamp((*add(lerp(a,c,.46),v,1.72),2.83),129,1.39)
  if not cab:
   if 4<=j<=9:
    features.gable(b,g,h)
   elif n or j%3:
    b.cube('china',x,y,h+.32,4.5,5.4,1.83,'skylight')
    for k1 in range(4):b.cube('alum',x-1.92+k1*1.29,y,h+2.15,.124,5.43,.11)
   else:roof_plant(b,x,y,h+.32,3)
   if j==10:
    for k1 in [-1,1]:roof_plant(b,x,y+k1*11.05,h+.32,4)
    pergola(b,(w+4,d+6),(w+4,Y-6),h+.32,3.92)
   if i==1350939748:
    b.cube('blades',x,y-6.71,h+.31,11.4,14.79,2.01,'pale')
    roof_plant(b,x,y-6.88,h+2.32,3)
   if j%2==0:
    for t in (-1,1):umbrella(b,(x+t*2.82,Y+1.78),.31,1.22)
  out.append(deck)
 return sh.union_all(out)
def squares(b):
 # West lawn piazza, shaded resting platforms and the south outdoor court.
 pads=[]
 for j,(x,y,r) in enumerate([(-163,2,20),(-190,88,7.33),(-202,-133,16.1),(-58,102,8),(-142,-189,9.34),(-108,80,9.17),(-222,-58,9.96)]):
  g=af.scale(disc((x,y),r,13),1,.82)
  b.surface('travertine',g,.262,6.22)
  core=buf(g,-1.29)
  b.surface('paving',core,.264)
  for k in [1.2,2.6,4.01]:b.surface('stone',buf(g,-k).difference(buf(g,-k-.169)),.269)
  for k in range(0,8,2):
   t=k*pi/4+.38
   p=(x+(r-.83)*cos(t),y+.82*(r-.83)*sin(t))
   b.mass('stone',disc(p,1.31),.27,.59,'garden')
   tree(p,2.66,.59)
   if not k:site_lamp(b,p[0]-1.92,p[1]-.96,.28,3.61)
  if j in (2,4,6):
   pergola(b,(x-.63*r,y),(x+.56*r,y),.27,3.7)
   for k in [-1,1]:
    b.cube('chestnut',x,y+1.38*k,.27,r*.72,.636,.44)
  pads.append(g)
 return sh.union_all(pads)
def routes(b,site,missing):
 tracks=[];lamps=[]
 layers={'walk':[],'paving':[],'running':[],'sandpath':[]}
 for i,(t,p) in RAW.items():
  tag=t.get('highway')
  if tag not in ('footway','cycleway','steps','path','service','residential','pedestrian') or t.get('bridge') or t.get('tunnel') or i in (667611165,667611164,842351261,842351262):continue
  S=LineString(p).intersection(site)
  if S.length<1:continue
  mat='running' if tag=='cycleway' else 'walk' if tag in ['service','residential'] else 'sandpath' if i in (667611137,667611150,667611151) else 'paving'
  w=4.23 if tag=='cycleway' or i in (667611133,529159563) else 6.1 if mat=='walk' else 3.18 if S.length>140 else 2.5
  layers[mat].append(S.buffer(.5*w,quad_segs=3))
  if S.length>61:
   for d in np.arange(13,S.length-2,27.7):
    a,c=S.interpolate(d).coords[0],S.interpolate(d+1).coords[0]
    pt=add(a,(c[1]-a[1],a[0]-c[0]),w*.5+.51)
    if not missing.intersects(Point(pt)):lamps.append(pt)
 for p in [[(-264,-189),(-216,-174),(-155,-184),(-102,-194),(-71,-220)], [(-265,-106),(-221,-139),(-209,-194),(-222,-232)],[(-100,-201),(-127,-148),(-179,-115),(-214,-66),(-208,-32)],[(-266,-33),(-200,-25),(-149,-16),(-118,14),(-90,20)],[(-268,122),(-217,80),(-137,54),(-66,57)], [(-175,226),(-177,157),(-100,113),(-65,100)],[(76,-146),(82,-215),(89,-244)],[(272,-229),(282,-209),(296,-190),(330,-181)],[(118,188),(98,161),(81,130),(98,101)], [(-105,138),(-108,91),(-102,34),(-100,-15),(-98,-51),(-98,-112),(-96,-148)]]:
  layers['paving'].append(track(spline(p,2.86),3.01))
 for j,(m,L) in enumerate(layers.items()):
  V=sh.union_all(L).intersection(site).difference(missing).simplify(.027)
  b.surface(m,V,.29+.006*j,4.26)
  tracks.append(V)
 T=sh.union_all(tracks)
 b.surface('gravel',T.buffer(.27,quad_segs=2).difference(T).difference(missing),.281)
 for j,p in enumerate(lamps):
  if T.contains(Point(p)):continue
  site_lamp(b,*p,.257,3.51,j%3==0)
 return T
def forest(b,g,openings):
 # Sample a variable-density canopy with a minimum trunk spacing. Keep the lake edge and lawns visible.
 g=valid(g.buffer(-.97,quad_segs=2))
 areas=[];grasses=[]
 for j,(x,y,w,h,t) in enumerate([(-164,-74,58,24,-8),(-144,-164,46,32,-13),(-236,38,21,46,-12),(-167,62,33,20,0),(-47,92,21,58,-3),(10,141,24,52,5),(36,169,20,15,0),(-18,-97,16,27,25),(67,105,30,19,23),(162,-70,32,13,23),(-132,-211,29,17,-8),(-231,-161,16,25,48),(265,-180,16,36,25),(-55,-179,14,34,11),(-143,18,16,12,5)]):
  areas.append(af.rotate(Polygon(oval((x,y),w,h)),t))
 for k in range(57):
  x=random.uniform(-258,283);y=random.uniform(-226,221)
  grasses.append(af.rotate(Polygon(oval((x,y),random.uniform(13,46),random.uniform(6,18),18)),random.uniform(0,173)))
 lawn=sh.union_all(areas).intersection(g)
 b.surface('meadow',lawn,.237,10)
 g2=sh.union_all(grasses).intersection(g).difference(lawn)
 b.surface('groundcover',g2,.236,10)
 sh.prepare(lawn);sh.prepare(g);sh.prepare(openings)
 cells=defaultdict(list);n=0
 def accept(x,y,r):
  i,j=floor(x/8),floor(y/8)
  for u in range(i-1,i+2):
   for v in range(j-1,j+2):
    for X,Y,R in cells.get((u,v),[]):
     if (X-x)**2+(Y-y)**2 < ((R+r)*.724)**2:return False
  cells[i,j].append((x,y,r))
  return True
 for it in range(31500):
  x=random.uniform(-269,333);y=random.uniform(-234,230)
  if not sh.contains_xy(g,x,y) or sh.contains_xy(openings,x,y):continue
  if sh.contains_xy(lawn,x,y):
   if random.random()<.984:continue
   r=random.uniform(1.82,2.78)
  else:r=random.uniform(2.71,5.06) if it<13200 else random.uniform(1.75,3.57)
  density=.68+.24*sin(.067*x+.08*y)+.29*cos(y*.062-.05*x)
  if random.random()>density or not accept(x,y,r):continue
  tree((x,y),r,.23,2 if random.random()<.225 else 0);n+=1
  if n%5==0 and r>3.42:
   for k in range(4):
    t=k*pi/2;d=random.uniform(.86,1.34)
    b.blob(random.choice(['green','fern','moss','juniper','ochre','shrub']),x+1.51*cos(t),y+1.41*sin(t),.6,d,d*.86,random.uniform(.77,1.32))
 print('Park canopy',n)
def make():
 random.seed(1098)
 site=poly(314049404)
 routes3d=bridges.make()
 channels=lake.canal()
 water=lake.lake()
 deck=lake.walk()
 houses=buildings()
 holes,reg=courts.make()
 cut=sh.union_all([water,channels,*holes])
 b=Mesh(PARK,'公园绿地 · 步道与休息平台',desc='Boundary OSM 314049404. Trees, landscape, minor routes and main clearings approximated from public aerial views.')
 grass=site.difference(cut)
 b.surface('grass',grass,.224,9.3)
 pads=squares(b)
 features0=features.landscape()
 paths=routes(b,site,sh.union_all([cut,reg,features0]))
 exclude=sh.union_all([paths,pads,deck,reg,houses,features0,*routes3d,water.buffer(3.6,quad_segs=3)])
 forest(b,grass.difference(exclude),sh.union_all([disc((-80,204),17),disc((-87,270),12)]))
 for p in [(-245,215),(-265,114),(-255,-212),(-94,225),(48,222),(174,220)]:
  x,y=p;g=rnd(box(x-8,y-1,x+8,y+1),.83)
  b.mass('granite',g,.226,1.88,'alabaster')
  sign(b,'whitehot','大 源 中 央 公 园',(x+7,y+1),(x-7,y+1),1.19,1.024)
 return holes
