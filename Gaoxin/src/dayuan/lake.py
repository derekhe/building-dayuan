"""Mapped water, constructed shoreline, lake belvedere and its connection to the two banks."""
from core import *
def canal():
 segments=[([304014507,304014508,958215066,958215067],8.61),([958215074,958215073,958215072],10.52)]
 b=Mesh(PARK,'艾家沟和肖家河 · 驳岸与绿道')
 channels=[]
 for ids,w in segments:
  pts=sum([path(i) for i in ids],[])
  l=LineString(pts).intersection(box(-130,-272,372,350))
  path0=l.simplify(.19)
  g=path0.buffer(w/2,quad_segs=3,cap_style=2)
  channels.append(g)
  b.surface('canal',g,.048,1.97)
  b.shell('slate',g,.042,.217)
  # Revetments stop where a street caps the water.
  gap=sh.union_all([box(-278,238,384,272),box(-401,-269,365,-244)])
  shore=buf(g,.59).difference(g).difference(gap)
  b.surface('stone',shore,.255)
  b.shell('stone',shore,.06,.253)
  for s in (-1,1):
   A=path0.offset_curve(s*(w*.5+.27))
   for u in range(0,int(A.length),4):
    x,y=A.interpolate(u).coords[0]
    if 235<y<275 or y< -241 or random.random()<.28:continue
    b.blob(random.choice(['fern','green','reed','moss']),x,y,.51,1.38,1.38,random.uniform(.48,.91))
 return sh.union_all(channels)
def lake():
 b=Mesh(PARK,'大源湖 · 水面、湿地与石滩',desc='OSM 337846639. Shore detail generated from the mapped perimeter.')
 lake=poly(337846639)
 b.surface('waterglass',lake,.079,8)
 b.shell('shadowed',lake,-.11,.195)
 bank=lake.buffer(1.063,quad_segs=2).difference(lake)
 b.surface('gravel',bank,.246)
 b.surface('groundcover',lake.buffer(3.56,quad_segs=2).difference(bank).difference(lake),.248)
 # Clustered emergent plants and shoreline riprap. Keep the busy west shore open.
 A=LineString(lake.exterior.coords)
 for j in range(int(A.length*1.63)):
  l=j/1.63
  x,y=A.interpolate(l).coords[0]
  r=random.uniform(.275,.945)
  b.blob(random.choice(['rock','granite','gravel','slate','stone']),x+random.uniform(-.51,.23),y,.185,r,r*.81,r*.62,5)
  if cos(l*.128)+sin(l*.078)<.48 and not (y<4 and x<54):continue
  if 107<x<114 and -34<y<52:continue
  for t in (0,1):
   p=(x+random.uniform(-1.2,1.2),y+random.uniform(-1.5,1.5))
   z=random.uniform(.67,1.53)
   b.blob(random.choice(['reed','fern','moss','green','wheat']),*p,z*.42,.57,.55,z*.74,5)
   if not j%2:
    for k in (-1,1):
     b.face('reed' if j%3 else 'wheat',[(*p,.09),(p[0]+.23,p[1]+.11,.05),(p[0]+k*.44,p[1]-.31,z*1.32)])
 for j in range(24):
  p=A.interpolate((j+.3)/24,normalized=True).coords[0]
  if p[0]<0 or p[1]>80:continue
  for k in range(11):
   pos=(p[0]+random.uniform(-5,5),p[1]+random.uniform(-5,5))
   if lake.contains(Point(pos)):
    b.surface('silverleaf' if j%2 else 'green',disc(pos,random.uniform(.18,.46),2),.105+k*.001)
 return lake
def sculpture(b,p):
 x,y=p
 for z,r,h,m in [(.03,3.73,.52,'slate'),(.54,3.24,.47,'stoneblue'),(1.01,2.93,.27,'rosegold'),(1.28,2.57,.72,'frame')]:
  b.pipe(m,(*p,z),(*p,z+h),r,num=32)
 for k,m in enumerate(['vermilion','saffron','lineblue','redsign','jade']):
  a=k*2*pi/5
  def q(t,s=0):
   r=sin(pi*t)*3.39+.54
   ang=a+1.84*t+s*.248
   return (x+r*cos(ang),y+r*sin(ang),1.93+t*7.1+.98*cos(k*2.58)*t+s*.37)
  for j in range(19):
   t=j/19;u=(j+1)/19
   b.face(m,[q(t,-1),q(u,-1),q(u,1),q(t,1)])
   b.pipe(m,q(t,-1),q(u,-1),.076,num=5)
   b.pipe('ltgold' if k%2 else m,q(t,1),q(u,1),.053,num=5)
 for t in range(4):
  a=t*pi/2;lamp((x+3.66*cos(a),y+3.66*sin(a),1.87),88,1.8,(1,.48,.19))
def walk():
 b=Mesh(PARK,'湖心半环木台 · 双向栈桥与彩色雕塑',desc='Aligned to OSM 667611134-136. Sculpture and deck are an aerial interpretation.')
 p=(95.52,1.44);C=p
 r=14.72
 ring=disc(p,r+1.88,24).difference(disc(p,r-2.41,24))
 cut=Polygon([p]+[add(p,(cos(j*pi/48),sin(j*pi/48)),26) for j in range(26,65)])
 ring=ring.difference(cut)
 # The narrow dark circular basin is separate from the open C-shaped timber footway.
 b.mass('bronze',disc(p,10.98,21).difference(disc(p,10.29,21)),.01,.66,'bamboo')
 b.rim('pier',disc(p,10.69,21),.645,.677,.051)
 for k in (26,64):
  a=k*pi/48
  A=add(p,(cos(a),sin(a)),r-2.31);B=add(p,(cos(a),sin(a)),r+1.76)
  b.edge('bamboo',A,B,1.87,1.99,.12)
  for u,v in tiles(A,B,1.44):b.pipe('bronze',(*u,.94),(*u,1.92),.052,num=6)
  umbrella(b,add(p,(cos(a-.114 if k==26 else a+.114),sin(a-.114 if k==26 else a+.114)),r),.942,1.42)
 legs=[]
 for A,B in [((111.38,44.94),(102.39,14.71)),((110.15,-28.82),(102.93,-11.66))]:
  legs.append(strip(A,B,3.44))
  # Slight slope from path to belvedere deck.
  n=((B[1]-A[1])/dist(A,B),(A[0]-B[0])/dist(A,B))
  def k(t,s,o=0):return (*add(lerp(A,B,t),n,s),.31+.604*t+o)
  N=round(dist(A,B)/1.31)
  for i in range(N):
   t=i/N;u=(i+1)/N
   b.face('deck',[k(t,-1.72),k(t,1.72),k(u,1.72),k(u,-1.72)],[(0,i*.387),(1,i*.387),(1,(i+1)*.387),(0,(i+1)*.387)])
   if i==N-1:continue
   for s in (-1,1):
    b.beam('chestnut',k(t,s*1.58,-.17),k(u,s*1.58,-.17),.31,.389)
    b.beam('bamboo',k(t,s*1.58,.99),k(u,s*1.58,.99),.13,.12)
    b.beam('bronze',k(t,s*1.58),k(t,s*1.58,1),.085)
    if i%4==0:b.pipe('frame',k(t,s*1.19,-1),k(t,s*1.19),.14,num=7)
 b.shell('bamboo',ring,.52,.94)
 for j in range(96):
  if 26<=j<64:continue
  a=j*pi/48;c=(j+1)*pi/48
  def q(a,r):return add(p,(cos(a),sin(a)),r)
  for z in [.52,.94]:
   P=[(*q(a,r-2.41),z),(*q(a,r+1.88),z),(*q(c,r+1.88),z),(*q(c,r-2.41),z)]
   b.face('deck' if z>.61 else 'chestnut',P if z>.61 else P[::-1],[(0,0),(.98,0),(.98,.24),(0,.24)])
  if j%4==0:
   for R in [r+1.41,r-1.9]:b.pipe('slate',(*q(a,R),-.03),(*q(a,R),.6),.162,num=8)
  for R in [r+1.67,r-2.18]:
   s=q(a,R);v=q(c,R)
   if R>r and (abs(a-1.09)<.177 or abs(a-5.198)<.177):continue
   b.edge('bamboo',s,v,1.879,1.98,.123)
   b.edge('frame',s,v,1.43,1.487,.075)
   b.beam('bronze',(*s,.94),(*s,1.93),.095)
   b.edge('pier',s,v,.694,.802,.178,.31 if R>r else -.33)
  b.edge('chestnut',q(a,r-2.41),q(a,r+1.88),.941,.963,.073)
  if j%12==0:
   lamp((*q(a,r),1.86),63,1.19)
   b.pipe('bronze',(*q(a,r-1.93),.94),(*q(a,r-1.93),2.09),.092,num=6)
   b.pipe('halo',(*q(a,r-1.93),2.09),(*q(a,r-1.93),2.39),.12,num=6)
 sculpture(b,C)
 piers=[disc(p,16.9),*legs]
 for j,(a,c,W) in enumerate([((3,-65),(19,-49),3.21),((23,-93),(27,-73),3.01),((-29,-18),(-14,-18),9.86),((2,54),(13,44),4.92),((115,77),(119,69),5.1)]):
  g=strip(a,c,W)
  piers.append(g);b.mass('chestnut',g,.135,.462,'deck',scale=3.91)
  n=((c[1]-a[1])/dist(a,c),(a[0]-c[0])/dist(a,c))
  for s in [-1,1]:
   A=add(a,n,W*.45*s);B=add(c,n,W*.45*s)
   for u,v in tiles(A,B,1.64):
    b.beam('bamboo',(*u,.51),(*u,1.44),.088)
    b.edge('bamboo',u,v,1.39,1.47,.103)
    b.edge('ltgold',u,v,.97,1.017,.058)
  site_lamp(b,*a,.46,2.74,True)
 # Broad stepped esplanade following the western shore.
 near=poly(337846639)
 face=near.buffer(13,quad_segs=4).difference(near).intersection(box(-36,-24,9,42))
 piers.append(face)
 b.surface('pale',face,.318,5.78)
 for j,w in enumerate([1.27,2.52,3.75]):
  g=near.buffer(w).difference(near.buffer(w-1.21)).intersection(face)
  b.mass('granite',g,.196,.37+j*.118,'travertine')
 for j in range(9):
  y=-21+j*7.31
  t=near.buffer(10.7).intersection(LineString([(-65,y),(40,y)]))
  x=t.bounds[0]
  if x>5:continue
  u=(x,y)
  b.mass('granite',disc(u,1.11),.32,.64,'garden')
  tree(u,random.uniform(2.51,3.46),.63)
  if j%2:site_lamp(b,x+.73,y+2.69,.32,3.22)
 return sh.union_all(piers)
