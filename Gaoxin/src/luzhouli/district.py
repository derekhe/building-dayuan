from mesh import *
from retail import *
import entry
def walk(b,m,P,z,w):
 b.surface(m,LineString(P).buffer(w*.5,cap_style=2,join_style=1,quad_segs=4),z)
def markings(b,P,z,step=7):
 for a,c in zip(P,P[1:]):
  for p,r in tiles(a,c,step):
   b.surface('mark',strip(p,lerp(p,r,.48),.14),z)
def planter(b,g,z=.158,floor='grass',border='stone'):
 if g.is_empty:return
 b.mass(border,g,z,z+.38,'green')
 b.surface(floor,buf(g,-.22),z+.4,5)
def court():
 b=Mesh(HOME,'住宅中庭 · 花园与步道')
 g=cell((396,326),(637,326),(638,531),(353,531))
 b.surface('garden',g,.172,14)
 path=rnd(zone(410,356,613,516),12.4)
 b.surface('walk',path.difference(buf(path,-3.4)),.19)
 for P,w in [([(382,335),(466,413),(480,416),(599,329)],2.35), ([(381,511),(461,431),(527,426),(622,489)],2.14), ([(535,600),(535,513)],4.3), ([(475,363),(485,391),(493,428),(512,470),(576,531)],2.85)]:
  walk(b,'paving',[q(*t) for t in P],.205,w)
 # Garden pavilion, path loops, shallow ornamental pools and play court
 b.mass('rock',rnd(zone(450,401,491,442),4),.19,.55,'deck')
 b.mass('stone',rnd(zone(462,411,486,435),2),.55,.67,'water')
 pergola(b,q(449,407),q(487,407),.57,3.05)
 b.mass('cedar',rnd(zone(555,377,593,407),3.5),.19,.32,'brick')
 b.mass('smoke',rnd(zone(561,384,587,401),1.65),.32,.348,'mint')
 # South garden extension and arrival forecourt.
 south=rnd(zone(324,499,644,544),5.4)
 b.surface('grass',south,.174,12)
 for a in (335,413,543):
  u=zone(a,505,a+58,524)
  planter(b,rnd(u,2),.187)
  for j in range(4):tree(q(a+9+14*j,515),2.77,.59)
 for p in ([(296,534),(419,534),(504,523),(532,535),(666,534)],[(406,522),(399,477),(398,440)],[(632,530),(634,490),(654,472)]):
  walk(b,'walk',[q(*x) for x in p],.216,3.35)
 for j in [368,429,465,594]:
  tree(q(j,541),2.36,.18)
 # A small covered entrance, timber seating and an inner ring of lights.
 G=zone(511,545,559,568)
 for x in [515,555]:
  for y in [548,566]:
   b.cube('taupe',*q(x,y),.19,1.1,1.1,5.05)
 b.mass('slate',G,5.07,5.65,'rooftex')
 b.rim('led',G,5.19,5.27,.14)
 for x in (318,505,647):
  b.mass('stone',rnd(zone(x-14,560,x+4,579),2.1),.19,.62,'grass')
  tree(q(x-6,567),2.58,.61)
 for p in [q(584,492),q(405,450),q(530,387),q(531,537)]:
  lamp((*p,3.85),104,1.28)
 for i in range(225):
  a=random.randrange(389,637);c=random.randrange(327,537)
  if 422<a<600 and 372<c<512 and random.random()<.79:continue
  if 440<a<497 and 394<c<452:continue
  if 548<a<599 and 372<c<412:continue
  if 562<a<637 and c<388 or c<365 or a<398:continue
  tree(q(a,c),random.uniform(1.85,4.35),.18,1)
 for j in range(8):
  x=278+j*56
  g=rnd(zone(x,618,x+47,649),4.5)
  if j==5:continue
  planter(b,g)
  for i in range(5):tree(q(x+5+9*i,632+random.uniform(-6,6)),random.uniform(2.1,3.7))
def plazas():
 b=Mesh(SITE,'石材铺装 · 庭院与天府二街广场')
 site=cell((291,154),(313,151),(759,151),(788,156),(803,171),(803,663),(204,663),(218,495))
 hole=entry.opening()
 b.surface('paving',site.difference(hole),.15,8)
 # Darker stone joints trace both wings of the shopping promenade.
 for k in range(311,784,8):
  g=zone(k,151,k+1.2,234)
  if k>636:g=af.rotate(g,-34,origin=q(k,195))
  b.surface('basalt',g.intersection(site).difference(hole),.158)
 for k in range(248,599,8):
  b.surface('basalt',zone(730,k,807,k+1).intersection(site).difference(hole),.159)
 for j in [-1,1]:
  for y in [-8.3,-6.55,-5.95,5.95,6.55,8.3]:
   P=[q(318,244),q(375,283),q(641,283),q(685,327),q(685,487),q(744,548),q(792,548)]
   if j>0:break
   path=LineString(P).offset_curve(y*.61,join_style=2)
   b.surface('taupe',path.buffer(.125),.162)
 for j in [336,381,426,473,564,604,645]:
  g=rnd(zone(j-18,157,j+19,170),2.11)
  planter(b,g)
  for k in [-10,10]:tree(q(j+k,164),random.uniform(2.12,3.74))
  if j in [426,473,564,604]:
   pergola(b,q(j-15,164),q(j+15,164),.74,4.3)
   for h in [-10,-4,4,10]:
    p=q(j+h,162)
    b.pipe('cream',(*p,2.06),(*p,2.79),.26,.39)
    b.blob('moss',*p,2.81,.75,.67,.58)
 for y in [274,320,430,478,575,618]:
  g=rnd(zone(783,y-16,798,y+16),2.8)
  planter(b,g)
  for w in [-8,9]:tree(q(791,y+w),random.uniform(2.7,3.5))
 # Keep sightlines towards the green entrance open.
 for u,v in [(-18,21),(19,21),(-23,30),(22.5,29),(-15,38),(14,38)]:
  p=uv(u,v)
  g=disc(p,2.47)
  planter(b,g,floor='green')
  tree(p,1.84,.5,1)
  for j in range(7):
   b.blob('bright' if j%3 else 'fern',*add(p,(cos(j),sin(j)),1.39),.65,.83,.75,.46)
 for u in [-29,28]:
  for k in [-6,0,6]:
   p=uv(u+k*.81,16-k*.77)
   b.edge('cedar',add(p,(-1.14,0)),add(p,(1.14,0)),.16,.58,.65)
 # Banded paving under the exterior arcades and planting around the entrance.
 for k in range(0,12):
  p=q(342+k*30,182)
  if 478<342+k*30<549:continue
  b.mass('slate',disc(p,.72),.16,.68,'green')
  b.blob('fern',*p,.87,.81,.75,.6,6)
  if k%2==0:lamp((*p,2.42),92,1.06)
 for j in range(7):
  for s in [-1,1]:
   u=17.5*s
   p=uv(u,10.47+j*3.1)
   b.pipe('frame',(*p,.16),(*p,.72),.097,num=6)
   b.pipe('halo',(*p,.72),(*p,.89),.092,num=6)
   if j%2==0:lamp((*p,1.21),38,.59,(1,.66,.37))
 for j in (12,22,32):
  lamp((*uv(0,j),3.76),63,1.84,(1,.72,.46))
 # Western sidewalk
 for j in range(9):
  y=272+j*39;x=254-(y-250)*.17
  tree(q(x,y),2.4)
 for i in range(21):tree(q(282+i*24,646),2.75)
def streetlight(b,p,t):
 x,y=p;A=(x,y,.16);B=(x,y,9.4);C=(*add(p,t,2.56),10.23)
 b.pipe('rail',A,B,.138,.081,num=6)
 b.pipe('metal',B,C,.083,.071,num=6)
 if -401<x<296 and -251<y<197:
  lamp((*add(C[:2],t,.84),9.62),680,1.9,(1,.691,.424))
 b.beam('rail',C,(*add(C[:2],t,1.18),10.23),.55,.19)
 b.beam('halo',(*C[:2],10.13),(*add(C[:2],t,1.18),10.13),.41,.05)
def car(b,p,t):
 n=(t[1],-t[0])
 def v(x,y):return add(add(p,t,x),n,y)
 paint='paint'+str(random.choice([0,1,0,0,1,2,3,4,5]))
 b.edge(paint,v(-2.36,0),v(2.36,0),.27,.84,1.89)
 b.edge('darkpane',v(-1.77,0),v(1.45,0),.83,1.28,1.73)
 b.edge(paint,v(-1.55,0),v(1.05,0),1.28,1.44,1.62)
 for s in (-1,1):
  b.edge('headlight',v(2.36,.49*s),v(2.36,.84*s),.46,.71,.07)
  b.edge('taillight',v(-2.36,.49*s),v(-2.36,.84*s),.46,.71,.07)
  for x in (-1.42,1.43):
   b.pipe('tire',(*v(x,s*.83),.33),(*v(x,s*1),.33),.34,num=8)
   b.pipe('sill',(*v(x,s*1),.33),(*v(x,s*1.023),.33),.20,num=6)
def streets():
 b=Mesh(SITE,'天府二街 · 荣华南路 · 富华北路')
 v=Mesh(EXTRA,'车辆 · 路灯')
 # Roads are presentation geometry and are never baked into the buildings.
 tian=[(-493,60),(445,67.32)]
 rong=[(51,-419),(50.6,65),(80,303)]
 fu=[(-264,-445),(-300,-244),(-296,-133),(-254,62),(-200,301)]
 south=[(-299,-227),(322,-226)]
 east=[(327,-436),(333,307)]
 align=[(tian,31.5),(rong,15.1),(fu,17.2),(south,11.1),(east,39)]
 R=sh.union_all([LineString(p).buffer(w/2,cap_style=2) for p,w in align]).buffer(8,quad_segs=3).buffer(-8,quad_segs=3)
 b.surface('walk',buf(R,5.9),-.06)
 b.surface('asphalt',R,-.02,13)
 b.rim('curb',R,-.04,.094,.29)
 cut=[(-254,62),(50.6,64.25),(333,66.5),(-299,-227),(51,-227),(328,-227)]
 for P,w in align:
  nlanes=4 if w>30 else 2 if w>12 else 1
  void=sh.union_all([disc(p,21 if abs(p[1]-64)<6 else 13) for p in cut])
  curve=LineString(P).difference(void)
  for section in sh.get_parts(curve):
   if section.length<1:continue
   for side in (-1,1):
    for delta,m,W in [(.16,'yellow',.116),(w/2-.52,'mark',.13)]:
     seg=section.offset_curve(side*delta)
     b.surface(m,seg.buffer(W/2),.012)
    if w>28:
     m=section.buffer(1.07,quad_segs=3)
     if side==1:
      b.mass('curb',m,.03,.34,'grass')
      for t in range(4,int(section.length)-1,8):
       x,y=section.interpolate(t).coords[0]
       b.blob('green',x,y,.49,1.42,1.14,.84,5)
    for j in range(1,nlanes):
     path=section.offset_curve(j*w*side/(2*nlanes))
     for seg in sh.get_parts(path):
      if seg.length>6:markings(b,list(seg.coords),.015)
    for j in range(nlanes):
     off=(j+.5)*w*side/(2*nlanes)
     if w>28 and j==0:off+=side*.58
     for l in range(8,int(section.length)-7,random.randrange(19,41)):
      if random.random()<.46:continue
      pos=section.interpolate(l).coords[0]
      dir1=section.interpolate(l+1).coords[0];d=(dir1[0]-pos[0],dir1[1]-pos[1]);n=(-d[1],d[0])
      car(v,add(pos,n,off),(-d[0]*side,-d[1]*side))
    for j,t in enumerate(range(5,int(section.length),10)):
     pos=section.interpolate(t).coords[0]
     b1=section.interpolate(t+.2).coords[0];ang=atan2(b1[1]-pos[1],b1[0]-pos[0])
     n=(-sin(ang)*side,cos(ang)*side)
     dest=add(pos,n,w/2+2.04)
     if j%4==1:streetlight(v,dest,(-n[0],-n[1]))
     elif not (7<dest[0]<53 and 0<dest[1]<62):tree(dest,random.uniform(2.6,4.1),.1)
 for x,y in cut:
  wide=abs(x-332)<12
  for s in [-1,1]:
   for j in range(-14 if y>0 else -5,15 if y>0 else 6):
    b.cube('mark',x+s*(23 if wide else 13),y+j,.022,4.55,.49,.011)
   for j in range(-18 if wide else -7,19 if wide else 8):
    b.cube('mark',x+j,y+s*(20 if y>0 else 10),.022,.49,4.5,.011)
   b.cube('mark',x+s*(27 if wide else 17),y-s*(7.55 if y>0 else 2.5),.033,.45,14 if y>0 else 5,.01)
def landscape():
 b=Mesh(SITE,'周边绿带 · 口袋公园与街坊铺地')
 # Walkable plazas and landscaped setbacks on all four sides.
 pads=[cell((485,78),(286,77),(370,-290),(858,-300),(815,72)),box(62,-214,304,44),
       box(-281,-408,39,-236),box(64,-402,305,-236)]
 for g in pads:b.surface('walk',g,.048,10)
 garden=Polygon([(-488,-400),(-324,-401),(-316,-214),(-315,-127),(-280,38),(-421,36),(-396,-90),(-416,-206),(-488,-310)])
 b.surface('garden',garden,.03,20)
 walk(b,'paving',[(-326,-366),(-365,-228),(-334,-126),(-371,-39),(-322,23)],.05,4)
 trees=sh.STRtree([footprint(i) for i in OSM if -520<OSM[i][6]-OX<470 and -470<OSM[i][7]-OY<400])
 for g in [garden,*pads]:
  x,y,X,Y=g.bounds
  for _ in range(int((X-x)*(Y-y)/122)):
   p=(random.uniform(x,X),random.uniform(y,Y))
   if not g.contains(Point(p)) or len(trees.query(Point(p),predicate='dwithin',distance=3.3)):continue
   if p[0]>59 and -200<p[1]<43 and random.random()<.52:continue
   tree(p,random.uniform(2.5,5.51),.09,1)
   if random.random()<.33:
    planter(b,disc(p,2.65,3),.05)
 for j in range(4):
  p=(74+j*41,33);pergola(b,p,add(p,(13,0)),.09,3.3)
def make():
 plazas();court();streets();landscape()
