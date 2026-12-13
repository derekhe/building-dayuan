"""Sichuan Women and Children Centre. Curved glass tower and swept perimeter screens."""
from core import *
X,Y=59.45,-327.35
def edge_curve(a):
 # Four soft wings and a pinched waist at the side entrances.
 x=49.8*copysign(abs(cos(a))**.55,cos(a))
 y=37.8*copysign(abs(sin(a))**.55,sin(a))
 x*=1-.31*exp(-(y/14.7)**2)+.08*(y/38)**2
 y*=1-.169*exp(-(x/24)**2)+.101*(x/50)**2
 return x,y
def crown():
 b=Mesh(CHILD,'妇儿中心 · 15 层弧面塔楼与花瓣形采光顶',desc='Estimated vertical section, round glazing, 15 floors over a three-storey podium. Roof geometry inferred from Scpo 608378.')
 def pt(a,z,d=0):
  t=(z-14.4)/62.7
  r=18.35+4.76*sin(t*pi*.81)-4.52*t**6+.53*cos(4*a+.3)
  r+=d
  return (X+cos(a)*r,Y+sin(a)*r*.954,z)
 def skin(m,z,h,r0,r1,n=96,t=0):
  for j in range(n):
   a=j*2*pi/n;c=(j+1)*2*pi/n
   uv=None
   if t:
    u=(j+t*5)/12;v=(t*5%12)/12;uv=[(u,v),(u+1/12,v),(u+1/12,v+1/12),(u,v+1/12)]
   b.face(m,[pt(a,z,r0),pt(c,z,r0),pt(c,h,r1),pt(a,h,r1)],uv)
 for j in range(15):
  z=14.4+4.18*j;h=z+4.18
  skin('refglass',z,h,0,0,t=j+1)
  skin('china',z,z+.44,.275,.53)
  skin('blades',z+.44,z+.75,.53,.49)
  skin('blades',z+.75,z+.78,.49,-.04)
  skin('alabaster',z-.06,z,.01,.275)
  skin('whitehot' if j in (1,7,13,14) else 'alum',z+.075,z+.154,.368,.397)
  for k in range(96):
   a=k*2*pi/96
   b.beam('china',pt(a,z+.63,.12),pt(a,h,.14),.14 if k%3 else .195,.34)
   if cos(a*4-.64)>.04:
    b.beam('blades',pt(a+.023,z+.73,.16),pt(a+.023,h,.13),.081,.27)
  skin('sill',z+3.47,z+3.58,.073,.078)
 # Upper glass screen peels inward around a scalloped roof and radial skylight.
 z=77.1
 ps=[pt(i*2*pi/96,z,.03)[:2] for i in range(96)]
 b.mass('china',Polygon(ps),z-.1,z+.32,'pale')
 def wave(a,k=0):
  r=14.69+1.32*cos(8*a)+k
  return (X+cos(a)*r,Y+sin(a)*r*.954,z+1.6+.28*cos(8*a))
 for j in range(128):
  a=j*pi/64;t=(j+1)*pi/64
  p,c=wave(a),wave(t)
  b.face('skylight',[pt(a,z,0),pt(t,z,0),c,p])
  b.beam('china',pt(a,z,.17),p,.119)
  b.beam('blades',p,c,.68,.29)
  b.beam('ltgold',wave(a,.37),wave(t,.37),.054)
  b.face('china',[p,c,wave(t,-1),wave(a,-1)])
  b.face('fins',[wave(a,-1),wave(t,-1),(*wave(t,-1)[:2],z+.28),(*wave(a,-1)[:2],z+.28)])
 for k,r in enumerate([9.9,9.38,8.96,6.31,3.43]):
  b.pipe('china' if k in [0,1] else 'skylight',(X,Y,z+.24),(X,Y,z+.92+k*.209),r,num=64)
 b.rim('whitehot',disc((X,Y),9.6,16),z+.91,z+1.198,.245)
 for a in np.arange(0,2*pi,pi/16):
  b.beam('alum',(X,Y,z+1.92),(X+9.16*cos(a),Y+9.16*sin(a),z+1.38),.13,.17)
 for dx in [-1,1]:
  for dy in [-1,1]:roof_plant(b,X+dx*8,Y+dy*8,z+.32,1)
def podium():
 b=Mesh(CHILD,'妇儿中心 · 蝶翼裙楼与四座屋顶花园',[1350939747],'Tianfu 3rd St south. Three-storey podium. Footprint perimeter and height estimated from aerial photos.')
 angles=[k*pi/96 for k in range(192)]
 def P(a,u=1,h=.2):
  x,y=edge_curve(a)
  return (X+x*u,Y+y*u,h)
 g=Polygon([P(a,.947)[:2] for a in angles])
 b.mass('skylight',g,-.23,14.39,'travertine')
 for j in range(3):
  z=.28+j*4.69
  for i,a in enumerate(angles):
   A=angles[i-1]
   b.face('refglass',[P(A,.948,z),P(a,.948,z),P(a,.948,z+4.68),P(A,.948,z+4.68)],
       [((i-1)/12,j/12),(i/12,j/12),(i/12,(j+1)/12),((i-1)/12,(j+1)/12)])
   b.beam('metal',P(a,.949,z),P(a,.949,z+4.68),.18)
  b.rim('alum',g,z+4.34,z+4.69,.39,.2)
 # Independent horizontal ribbons fold across the middle of each elevation.
 def ribbon(a,k,back=0):
  x,y=edge_curve(a)
  r=exp(-(x/19)**2);s=exp(-(y/14)**2)
  u=k/10
  height=1.1+u*15.54+(r+s)*(2.39-6.24*u)
  scale=.953+.066*sin(u*1.82)-.036*r*cos(u*pi)+back
  return P(a,scale,height)
 for k in range(11):
  for i,a in enumerate(angles):
   A=angles[i-1]
   p=ribbon(A,k);c=ribbon(a,k)
   b.beam('blades' if k%2==0 else 'china',p,c,.71,.36 if k<10 else .54)
   b.face('alabaster',[ribbon(A,k,-.06),p,c,ribbon(a,k,-.06)])
   if k in (3,9):b.beam('ltgold',ribbon(A,k,.009),ribbon(a,k,.009),.068,.09)
   if not i%4 and k<10:b.beam('alum',ribbon(a,k,-.006),ribbon(a,k+1,-.006),.14)
 # Inset corner courts and planting under the curved fins.
 for i in (-1,1):
  for j in (-1,1):
   cx,cy=X+i*32.6,Y+j*22.45
   c=af.rotate(Polygon(oval((cx,cy),11.72,8.36)),i*j*42)
   b.mass('alabaster',c,14.38,14.58,'promenade')
   ring(b,c,14.56,'blades',.76,.44)
   q=af.rotate(Polygon(oval((cx,cy),9.89,6.8)),i*j*42)
   b.mass('stone',q,14.57,14.93,'meadow' if i*j>0 else 'clearblue')
   court=q.difference(track(spline([(cx-9,cy-j*4),(cx,cy+1.2),(cx+8,cy+4)]),1.57))
   b.surface('groundcover' if i*j>0 else 'pale',court,14.96)
   for v in (1,-1):
    tree((cx+v*4.11,cy+v*1.6*i*j),1.62,14.92,1)
   for k in range(0,48,4):
    x,y=tuple(q.exterior.coords)[k]
    b.blob('green',x,y,15.12,.92,.94,.73)
 for side in (-1,1):
  y=Y+side*31.36
  can=Polygon([(X-20,y-side*4.5),(X+20,y-side*4.5),(X+17.9,y+side*5),(X-17.9,y+side*5)])
  b.mass('alum',can,5.66,5.99,'skylight')
  for x in range(-18,19,3):
   b.edge('china',(X+x,y-4),(X+x,y+4.93),6,6.11,.125)
   if x%6==0:b.pipe('china',(X+x,y+side*3,.11),(X+x,y+side*3,5.7),.27,num=9)
  lamp((X,y+side*3,5.3),1030,3.11)
  b.edge('ltgold',(X-17.81,y+side*5),(X+17.81,y+side*5),5.71,5.81,.12)
  b.edge('shadowed',(X-16,y+side*1.6),(X+16,y+side*1.6),3,4.91,.22)
  sign(b,'whitehot','四川省妇女儿童中心',(X+side*16,y+side*1.6),(X-side*16,y+side*1.6),3.9,1.12,.09,.19)
def make():
 crown();podium()
 b=Mesh(CHILD,'西侧配楼 · 斜向种植屋面与落客环道',[1350939746])
 g=rnd(footprint(1350939746),3.8)
 b.mass('storefront',g,.09,9.8,'roofgrit',repeat=19)
 for j in (4.2,9.4,9.94):b.rim('china',g,j,j+.5,.77)
 b.surface('pale',buf(g,-.89),9.92)
 for j in range(12):
  x=-29+j*2.71;v=buf(g,-2.65).intersection(strip((x,-372),(x-9,-290),1.5))
  b.mass('china',v,9.95,10.25,'meadow' if j%3 else 'skylight')
 site=rnd(box(-41,-382,127,-268),7.8)
 b.surface('promenade',site,.119,6)
 loop=rnd(box(-38,-378,121,-274),12.3)
 b.surface('asphalt',loop.difference(buf(loop,-5.85)),.157,9)
 for d in [-5.4,-.46]:b.rim('mark',buf(loop,d),.161,.172,.105)
 for s in (-1,1):
  for p in (-1,1):
   px=X+p*28;py=Y+s*45.3
   g=Polygon(oval((px,py),10.81,1.95))
   b.mass('curb',g,.126,.45,'groundcover')
   for j in range(3):tree((px+(j-1)*5.03,py),1.88,.45,1)
  for x in range(-25,113,21):site_lamp(b,x,Y+s*48.59,.2,4.91,False)
 for x in (-39,124):
  for y in range(-364,-281,8):tree((x,y),2.68,.121)
 # Vertical garden along the pedestrian greenway.
 green=box(-113,-427,-42,-271)
 b.surface('groundcover',green,.14)
 walk=spline([(-53,-419),(-79,-373),(-61,-304),(-69,-279)])
 b.surface('turquoise',track(walk,14.16),.19)
 b.surface('sandpath',track(walk,3.43),.22)
 for j in range(23):
  y=-413+j*6.11
  for x in (-106,-99,-46):
   if y<-310 or x<-91:tree((x+random.uniform(-2,2),y),random.uniform(2.5,4.33),.16)
