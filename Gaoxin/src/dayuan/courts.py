"""Open-air areas of REGULAR. Underground areas outside the openings are intentionally omitted."""
from core import *
def atrium(b,center,L,W,angle,j):
 x,y=center;phi=radians(angle)
 def p(u,v):return x+cos(phi)*u-sin(phi)*v,y+sin(phi)*u+cos(phi)*v
 def B(x,y,X,Y):return Polygon([p(x,y),p(X,y),p(X,Y),p(x,Y)])
 a,c=L/2,W/2
 h=.298;z=-4.29;g=B(-a,-c,a,c)
 b.surface('travertine',g,z,3.67)
 # Continuous cap, retaining walls and recessed facades.
 for s in (-1,1):
  A=p(-a*s,c*s);C=p(a*s,c*s)
  b.wall('retail',A,C,z,h-.18,L/14,1)
  for k in [z+.08,-1.34,-.28]:
   b.edge('palm',A,C,k,k+.22,.21,.09)
  for P,Q in tiles(A,C,3.47):
   b.edge('frame',P,lerp(P,Q,.051),z,-.2,.32)
   b.edge('ltgold',P,Q,-.91,-.84,.084,.39)
  b.edge('stone',A,C,-.52,h+.1,.89)
  b.edge('ivory',A,C,h+.067,h+.18,.94)
  b.edge('balcony',A,C,h+.18,h+.97,.055)
  b.edge('bronze',A,C,h+.965,h+1.032,.12)
  for P,Q in tiles(A,C,2.53):b.beam('bronze',(*P,h),(*P,h+1),.065)
  a1=p(s*a,-s*c);c1=p(s*a,s*c)
  b.edge('gardenwall',a1,c1,z,h,.39)
  if s==1:
   b.wall('storefront',a1,c1,z,-.03,W/13,1,-.204)
   b.edge('ivory',a1,c1,h,h+.692,.6)
   b.edge('cedar',a1,c1,-.66,h+.62,.76)
   b.edge('halo',a1,c1,-.691,-.634,.76)
   sign(b,'whitehot','REGULAR.',c1,a1,.02,.782,.063,.432)
 for i in range(29):
  X=-a+i*.357;H=h+(z-h)*(i+1)/29
  b.mass('stone',B(X,-c,X+.36,c),z-.15,H,'pale')
  if i%5==0:b.edge('ltgold',p(X+.332,-c),p(X+.332,c),H-.039,H+.01,.06)
 for t in [-c+.39,0,c-.39]:
  b.beam('bronze',(*p(-a,t),1.29),(*p(-a+29*.357,t),z+.95),.078)
  for i in range(0,30,4):
   P=p(-a+i*.357,t);H=h+(z-h)*i/29
   b.beam('bronze',(*P,H-.19),(*P,H+.98),.097)
 for i in range(0,int(L-14),5):
  u=-a+12.36+i
  if i in (0,10,25,30) or W<11:
   k=p(u,c-3.66)
   b.mass('cocoa',disc(k,1.37),z,z+.37,'groundcover')
   tree(k,1.93,z+.37,1)
  else:umbrella(b,p(u,c-3.27),z,1.45)
  if i%10==0:lamp((*p(u,-c+1.1),-1.37),186,1.32,(1,.69,.33))
 if j!=1:
  # Timber observation platform cantilevered over the planted end.
  D=B(a-7.45,-c-1.45,a+.18,-c+2.04)
  b.mass('frame',D,h-.22,h+.15,'deck')
  rails(b,D,h+.15,thin=True)
 return g
def make():
 b=Mesh(FIELD,'REGULAR 源野 · 下沉庭院与天窗',desc='Three exterior court studies at the NW side. Openings and stair geometry indicative, no interior layout.')
 holes=[atrium(b,*a,j) for j,a in enumerate([((-243.23,154.39),41,13,90),((-188.3,198.3),49.2,11.06,0),((-137.4,157.2),40,14.55,90)])]
 h=sh.union_all(holes)
 field=poly(314049404).intersection(rnd(box(-266,107,-117,224),16))
 b.surface('meadow',field.difference(h),.249,10)
 pl=[]
 for a in holes:pl.append(a.buffer(2.5,quad_segs=4))
 for p in [[(-268,164),(-237,124),(-187,136),(-158,174),(-122,171),(-100,160)],
           [(-268,122),(-214,119),(-197,155),(-163,186),(-164,205),(-154,230)],
           [(-239,222),(-220,192),(-216,161),(-187,136),(-154,119),(-130,123)],
           [(-265,199),(-228,186),(-176,184),(-155,153),(-153,107)],
           [(-231,177),(-200,166),(-183,154),(-152,152)]]:
  pl.append(track(spline(p,2.5),3.28))
 for i,(x,y,r) in enumerate([(-212,148,5.27),(-173.4,169.5,3.66),(-189,130,3.26),(-225,192,3.26),(-121.62,135.6,3.56)]):
  b.pipe('pale',(x,y,.25),(x,y,.65),r,num=28)
  b.pipe('skylight',(x,y,.65),(x,y,.73),r-.48,num=28)
  b.rim('halo',disc((x,y),r-.15,7),.67,.76,.13)
  for a in np.arange(0,pi,.393):
   p=(cos(a),sin(a))
   b.beam('alum',(*add((x,y),p,r-.38),.735),(*add((x,y),p,.38-r),.735),.153,.114)
  pl.append(disc((x,y),r+1.7))
 paving=sh.union_all(pl).intersection(field).difference(h)
 b.surface('pale',paving,.303,4.96)
 # Three open frames and a row of wooden slats at the edge of the roof.
 for i,(x,y) in enumerate([(-230,111),(-168,185),(-221,174)]):
  for t in (-1,1):b.cube('white',x+t*3.98,y,.3,.32,1.2,4.75)
  b.cube('white',x,y,4.97,8.28,1.2,.68)
  b.cube('ltgold',x,y,4.91,7.67,.14,.08)
  sign(b,'shadowed','REGULAR.',(x-3.99,y-.61),(x+3.99,y-.61),5.32,.505)
 for p in [(-219,161),(-182,181),(-231,155),(-142,188),(-227,128),(-158,142),(-196,118),(-203,181),(-207,195),(-129,188),(-235,198)]:
  if not h.intersects(disc(p,1.38)):site_lamp(b,*p,.36,2.42)
 plots=field.difference(sh.union_all([paving,h]).buffer(1))
 for g in parts(plots):
  if g.area<31:continue
  g=g.simplify(.22)
  if g.area<135:b.mass('limestone',g,.258,.57,'groundcover')
  for j in range(round(g.area/32)):
   a,c,A,C=g.bounds;p=(random.uniform(a,A),random.uniform(c,C))
   if g.contains(Point(p)):tree(p,random.uniform(1.83,3.01),.37,1)
 return holes,field
