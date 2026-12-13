"""Two different buildings on one superblock. Coordinates match the local OSM floor plates."""
from core import *
import saiho
def profile(a,c):
 l=dist(a,c)
 def p(u,v=0):return add(lerp(a,c,u),((c[1]-a[1])/l,(a[0]-c[0])/l),v)
 return p
def soffit(b,a,c,z,depth=4.2,bright=True):
 l=dist(a,c)
 p=profile(a,c)
 b.edge('shadowed',a,c,z-.31,z+.12,depth,depth*.5,'greyglass')
 b.edge('rosegold',a,c,z-.34,z+.14,.22,depth)
 if bright:b.edge('glowbar',a,c,z-.24,z-.13,.05,depth+.127)
 for t,r in tiles(a,c,3.15):
  u=dist(t,a)/l
  b.beam('metal',(*t,z+.095),(*p(u,depth),z+.095),.105,.13)
  b.beam('metal',(*p(u,.12),z+1.42),(*p(u,.84*depth),z+.19),.058)
 for t in [.2,.52,.8]:
  b.edge('glass',a,c,z-.41,z-.32,.09,depth*t)
def door(b,a,c,z=.18,h=5.65):
 p=profile(a,c)
 b.wall('lobby',a,c,z,h,max(1,round(dist(a,c)/12)),1,.11)
 for k,(q,r) in enumerate(tiles(a,c,2.24,.055)):
  b.beam('inox',(*add(q,((c[1]-a[1])/dist(a,c),(a[0]-c[0])/dist(a,c)),.2),z),(*q,h),.12)
  if k%2:continue
  b.wall('ocean',q,r,z,z+3.38,1,1,.18)
  b.edge('brass',q,r,z+3.34,z+3.46,.23,.22)
  b.edge('metal',q,r,z,z+.18,.29,.22)
  for t in (.46,.55):
   v=lerp(q,r,t);n=((c[1]-a[1])/dist(a,c),(a[0]-c[0])/dist(a,c))
   b.beam('brass',(*add(v,n,.34),z+.77),(*add(v,n,.34),z+2.14),.049)
def itolight(b,x,y,z):
 b.cube('stoneblue',x,y,z,11.35,11.35,.77)
 b.cube('ivory',x,y,z+.77,10.8,10.8,12.53,'stone')
 for a,c,l,n in edges(box(x-5.4,y-5.4,x+5.4,y+5.4)):
  b.wall('dove',a,c,z+.87,z+13.19,1,1,.027)
  b.edge('alum',a,c,z+.47,z+.66,.16,.07)
  for e,f in tiles(a,c,1.8):
   u=add(lerp(e,f,.5),n,1.17)
   b.beam('frame',(*e,z+13.33),(*u,z+13.67),.089)
   b.cube('shadowed',*u,z+13.62,.35,.36,.24,'alum')
 for t in (-1,1):b.cube('frame',x+t*4,y,z+13.38,.19,10,.12)
def tube_roof(b,x,y,z,w,d,axis=False):
 # Arched glazed rooflights. Each rib follows the curvature, with a low relief perimeter curb.
 def pt(u,v,h):return ((x+u,y+v,z+h) if not axis else (x-v,y+u,z+h))
 def row(v):
  return [pt(w*(i/10-.5),v,.58+w*.17*sin(i*pi/10)) for i in range(11)]
 b.cube('sill',x,y,z,d if axis else w,w if axis else d,.52,'ocean')
 n=round(d/3.16)
 prev=None
 for j in range(n+1):
  r=row(d*(j/n-.5))
  for i in range(10):
   b.beam('alum',r[i],r[i+1],.14,.16)
   if prev:
    b.face('glacier' if (i+j)%6 else 'skylight',[prev[i],prev[i+1],r[i+1],r[i]])
    b.beam('metal',prev[i],r[i],.075)
  if not j or j==n:
   b.face('skylight',r[::-1] if not j else r)
  prev=r
def cooler(b,x,y,z,w=3.35):
 b.cube('fins',x,y,z,w*2+.41,w*2+.41,.45,'shadowed')
 b.pipe('alum',(x,y,z+.45),(x,y,z+3.26),w,w*.78,20)
 b.pipe('sill',(x,y,z+3.24),(x,y,z+3.52),w*.81,num=20)
 b.pipe('shadowed',(x,y,z+3.5),(x,y,z+3.56),w*.68,num=20)
 b.pipe('alum',(x,y,z+3.55),(x,y,z+3.73),.43,num=8)
 for t in range(7):
  a=t*2*pi/7
  b.beam('metal',(x,y,z+3.59),(x+.63*w*cos(a),y+.63*w*sin(a),z+3.59),.27,.046)
def plantroom(b,x,y,z,w,d,h):
 g=box(x-w/2,y-d/2,x+w/2,y+d/2)
 b.mass('stone',g,z,z+h,'roofgrit')
 ring(b,g,z+h,'plaster',.29,.21)
 for a,c,l,n in edges(g):
  P=lerp(a,c,.095);Q=lerp(a,c,.905)
  b.wall('shadowed',P,Q,z+.65,z+h-.6,1,1,.033)
  for j in range(7):
   b.edge('fins',P,Q,z+.7+j*(h-1.4)/7,z+.86+j*(h-1.4)/7,.23,.126)
def ito():
 g=footprint(483995188)
 b=Mesh(IY,'高新店 · 浅米石材与红蓝屋顶灯箱',[483995188],'Ito Yokado Gaoxin • four above-grade retail floors, ground and basement distinction. Roof approximated.')
 H=25.54
 b.mass('limestone',g,.04,H,'roofgrit',repeat=8)
 for a,c,l,n in edges(g):
  p=profile(a,c)
  b.wall('retail',a,c,.19,5.44,l/14,1,.04)
  for u,v in tiles(a,c,8.1):
   b.edge('pale',u,lerp(u,v,.127),.17,5.61,.66,.32)
  for j in [5.55,6,11.75,12.13,17.92,18.2,22.39,24.18,25.41]:
   b.edge('taupe' if j in (6,12.13,18.2,22.39) else 'pale',a,c,j,j+.205,.31,.15)
  b.edge('ltgold',a,c,24.01,24.12,.17,.22)
  if n[1]>.7:
   # North facade. Recessed shopfront, long clerestory, Ito quality board and red lettering.
   b.wall('storefront',p(.14),p(.695),18.43,23.96,3,1,.24)
   for j in range(18):
    u=.14+j*.555/18
    b.edge('alum',p(u),p(u+.0021),18.2,24.1,.29,.31)
   for idx in range(4):
    u=.187+idx*.125
    A,B=p(u),p(u+.104)
    b.edge('pale',A,B,6.41,17.92,.64,.38)
    b.wall('travertine',A,B,6.73,17.62,2,2,.73)
    for j in range(5):
     b.edge('stone',A,B,7.04+j*2.25,7.16+j*2.25,.19,.78)
   # NW lightbox side corresponding to the Tianfu 2nd Street corner.
   screen(b,p(.743),p(.968),11.44,20.84,'iyquality',.63)
   sign(b,'neonred','伊藤洋华堂',p(.194),p(.68),15.35,4.12,.39,1.03)
   sign(b,'redsign','Ito Yokado',p(.194),p(.68),10.95,2.29,.23,1.06)
   b.edge('alum',p(.18),p(.698),6.15,6.54,1.53,.86)
   door(b,p(.21),p(.641),.22,5.36)
   soffit(b,p(.163),p(.69),5.69,6.33)
   for f in [.194,.366,.535,.668]:
    v=p(f,5.51);b.pipe('inox',(*v,.18),(*v,5.48),.228,num=9)
   # Wrapped curtain-wall entrance adjacent to the mall link.
   b.edge('shadowed',p(.009),p(.168),5.47,22.57,.83,.65)
   b.wall('graphic',p(.012),p(.165),6.6,15.82,1,1,1.09)
   b.wall('curtain',p(.012),p(.165),15.82,22.42,1,1,1.11)
   for j in range(9):
    u=.012+j*.0191
    b.edge('alum',p(u),p(u+.0013),6.31,22.53,.18,1.21)
   sign(b,'neonred','Ito Yokado',p(.009),p(.17),5.73,1.05,.14,1.32)
  if n[0]<-.9 and l>40:
   b.wall('highglass',p(.06),p(.946),15.76,21.61,3,1,.2)
   b.edge('bronze',p(.05),p(.96),21.59,22.3,2.28,1.1)
   for u in [.06,.315,.57,.827,.942]:b.edge('limestone',p(u),p(u+.021),.19,22.63,.91,.32)
   if l>46:
    screen(b,p(.108),p(.29),6.34,14.85,'butterfly',.58)
    screen(b,p(.648),p(.846),6.34,14.85,'graphic',.57)
    door(b,p(.337),p(.557));soffit(b,p(.305),p(.584),5.54,3.12)
  if n[1]<-.8 and l>35:
   for u in [.11,.35,.59,.83]:
    b.edge('slate',p(u-.075),p(u+.075),.16,4.72,.74,.44)
    for k in range(10):b.edge('fins',p(u-.075),p(u+.075),.4+.4*k,.59+.4*k,.18,.91)
   b.wall('stoneblue',p(.15),p(.847),16.58,21.7,1,1,.27)
   for k in range(10):
    b.edge('fins',p(.15),p(.847),16.75+.48*k,16.94+.48*k,.26,.41)
 ring(b,g,H,'limestone',1.12,.46)
 itolight(b,-555.9,195.4,H)
 roof=Mesh(IY,'高新店 · 屋面机电、风井和采光带')
 # Service paths and screen enclosures are separated from the sign.
 for x in [-540,-517,-490,-473]:
  roof.cube('paving',x,151,H+.018,2,89,.047)
 for y in [121,154,185]:
  roof.cube('paving',-505,y,H+.069,76,1.65,.043)
 tube_roof(roof,-513,164,H+.03,13.4,42)
 tube_roof(roof,-493.6,183,H+.03,8.22,20.7,True)
 plantroom(roof,-520,117,H,39,19,4.92)
 plantroom(roof,-478,123,H,15,35,4.41)
 plantroom(roof,-543,164,H,18.4,22,4.16)
 for x in [-531,-522,-513]:cooler(roof,x,116.8,H+4.92,3.73)
 roof_plant(roof,-543,164,H+4.16,5);roof_plant(roof,-479,122,H+4.41,7,1)
 roof_plant(roof,-532,191,H,5)
 for j in [-.41,.41]:
  roof.line('metal',[(-479+j,143),(-479+j,155+j),(-528+j,155+j),(-528+j,133),(-532,133)],H+.2,H+.67,.44)
  roof.line('alum',[(-541+j,178),(-541+j,184+j),(-526,184+j)],H+.38,H+.68,.31)
 for y in [139,146,156,166]:
  roof.cube('sill',-495,y,H+.08,13.5,4.28,.64,'stoneblue')
  for i in range(11):roof.cube('alum',-501+i*1.2,y,H+.72,.14,4.35,.12)
def arcade(b,P,h=31.15,hero=False):
 # Rounded glass stair and atrium volumes with distinct horizontal sunscreens.
 g=Polygon(P);G=sh.orient_polygons(g)
 b.mass('greyglass',G,.03,h,'roofgrit')
 s=0
 for a,c,l,n in edges(G):
  for j in range(5):
   b.wall('storefront',a,c,j*5.83+.23,min(h-.71,j*5.83+5.67),l/24,1/12,.035,(s/24+j*.29)%1,(j*5%12)/12)
  s+=l
  u,v=lerp(a,c,.15)
  b.beam('metal',(*a,.2),(*a,h+.17),.153)
  if l>2.5:b.beam('sill',(u,v,.32),(u,v,h-.43),.07)
 for j in range(1,6):
  k=5.83*j
  b.rim('fins',G,k-.31,k+.16,.49,.2)
  b.rim('ltgold' if j in (1,4) else 'alum',G,k-.32,k-.21,.055,.49)
 for k in range(9):
  b.rim('sill',G,h-4.09+k*.465,h-3.86+k*.465,.62,.23)
 b.rim('shadowed',G,h-.35,h+.27,.91,.2)
 ring(b,G,h+.23,'stoneblue',.39,.32)
 if hero:
  x,y=G.centroid.coords[0];tube_roof(b,x,y,h+.1,9.92,12.15,True)
def shihao():
 i=483995184;g=rnd(footprint(i),2.82);H=29.06
 b=Mesh(SH,'世豪广场 · 五层商场与双弧玻璃中庭',[i],'Five retail storeys above grade; facade and roof from published views and footprint')
 b.mass('limestone',g,.04,H,'roofgrit',repeat=7.75)
 for a,c,l,n in edges(g):
  p=profile(a,c)
  b.wall('retail',a,c,.19,5.58,l/14,1,.08)
  for j in [5.63,11.46,17.29,23.12]:
   b.edge('pale',a,c,j,j+.32,.75,.27)
   b.edge('fins',a,c,j+.335,j+.44,.52,.22)
   b.edge('ltgold',a,c,j-.09,j+.004,.09,.38)
  b.wall('highglass',a,c,23.57,28.19,max(1,round(l/13)),1,.265)
  b.edge('shadowed',a,c,28.22,H+.04,1.95,.84)
  b.edge('led',a,c,H-.34,H-.21,.11,1.88)
  if l<8:continue
  for u,v in tiles(a,c,7.22):b.edge('pale',u,lerp(u,v,.082),.19,5.87,.76,.27)
  if n[1]>.69 and l>37:
   # Large projecting marquee facing the main junction.
   A=p(.15);C=p(.818)
   b.edge('travertine',A,C,5.91,23.75,3.05,1.58)
   b.edge('brass',A,C,7.86,8.29,.26,3.16)
   b.edge('smoke',A,C,18.02,23.36,.31,3.16)
   b.wall('highglass',A,C,18.13,23.27,3,1,3.37)
   for k in range(6):b.edge('stone',A,C,8.49+1.45*k,8.54+1.45*k,.13,3.11)
   sign(b,'neonred','世豪广场',A,C,14.27,3.92,.35,3.35)
   sign(b,'brass','S  A  I  H  O',A,C,10.55,1.07,.19,3.35)
   for qv in [.198,.39,.58,.765]:
    t=p(qv,4.52);b.pipe('rosegold',(*t,.22),(*t,6.23),.245,num=9)
   door(b,A,C);soffit(b,A,C,5.47,7.04)
   for t in [.25,.52,.71]:lamp((*p(t,5.15),4.79),184,1.84)
  elif n[0]>.7 and l>22:
   b.wall('storefront',p(.055),p(.965),6.21,11.22,l/14,1,.22)
   b.edge('stone',p(.033),p(.981),5.83,6.21,2.74,1.35)
   b.edge('pale',a,c,8.07,20.58,.34,.52)
   for z in (11.97,16.43,20.41):b.edge('fins',a,c,z,z+.116,.09,.74)
   b.wall('highglass',a,c,20.59,28.18,l/13.5,1,.73)
   if l<29:
    screen(b,p(.12),p(.87),10.41,19.36,'graphic',.873)
   else:
    for j,u in enumerate([.12,.291,.462] if l>46 else [.043,.329]):
     P,Q=p(u),p(u+9.05/l)
     screen(b,P,Q,10.74 if l>46 else 7,25.72,(['festival','music','artwall'] if l>46 else ['plaza','butterfly'])[j],1.16)
     b.edge('alum',P,Q,25.74,25.96,1.63,.94)
    if l>46:
     b.edge('redsign',p(.039),p(.875),3.83,7.76,1.12,.78)
     sign(b,'whitehot','S A I H O    世 豪 广 场',p(.039,1.41),p(.875,1.41),5.65,1.65)
   soffit(b,p(.255),p(.728),5.69,4.1)
  elif l>44:
   b.wall('curtain',p(.19),p(.78),17.83,22.97,l/18,1,.143)
   for j in range(3):
    A=p(.09+.29*j);C=p(.19+.29*j);screen(b,A,C,7,16.79,['music','butterfly','plaza'][j],.48)
   soffit(b,p(.18),p(.77),5.39,4.25)
 ring(b,g,H,'pale',.99,.36)
 x,y=-362.8,144.8
 arcade(b,oval((x,y),15.31,15.84,44),33.84,False)
 saiho.facade(b,x,y)
 arcade(b,oval((-435,171.3),14.36,14.56,40),33.43)
 # North-east corner curtain wall entrance, glazed half-drum and fins.
 t=pi*.24;N=(cos(t),sin(t));U=(-sin(t),cos(t))
 def p(u,v):return add(add((x,y),U,u),N,v)
 door(b,p(-8.25,15.87),p(8.25,15.87),.18,5.79)
 soffit(b,p(-9.34,15.75),p(9.34,15.75),5.79,5.85)
 for u in [-8.31,-2.82,2.82,8.31]:b.pipe('metal',(*p(u,20.34),.29),(*p(u,20.34),5.5),.158,num=8)
 b.edge('stoneblue',p(-10,15.6),p(10,15.6),6.12,8.15,.76,.29)
 sign(b,'whitehot','世豪广场',p(-10,16.35),p(10,16.35),7.13,1.41,.097)
 # Link to Ito with a visible atrium roof and a recessed service driveway.
 g1=box(-470,108,-454,181)
 b.mass('curtain',g1,4.78,23.06,'roofgrit',repeat=11)
 for z in [4.65,10.54,16.42,22.33]:b.rim('brass',g1,z,z+.57,.54)
 tube_roof(b,-462,146,23.06,6.7,58)
 roof=Mesh(SH,'世豪广场 · 玻璃穹顶与屋顶花园')
 ring(roof,buf(g,-2.26),H,'sill',.26)
 roof.surface('promenade',buf(g,-2.3).difference(buf(g,-5.11)),H+.038)
 tube_roof(roof,-406,91,H+.01,12.33,53.42)
 saiho.dome(roof,-400.7,132.5,H+.02,15.39,14.64)
 tube_roof(roof,-429,88,H+.01,9.03,46.85)
 for x,y,w,d,h,axis in [(-381,47,29,21,5.5,0),(-438,46,32,18,4.35,0),(-444,129,17,31,4.29,1),(-378,93,15.1,42.7,3.94,1)]:
  plantroom(roof,x,y,H,w,d,h)
  roof_plant(roof,x,y,H+h,5,axis)
 for j in range(4):cooler(roof,-418.8+7.59*j,45,H,3.42)
 for j in range(2):
  roof.line('alum',[(-442+j*.74,111),(-442+j*.74,59.9+j*.74),(-381,59.9+j*.74),(-381,69)],H+.26,H+.71,.45)
 for i in range(5):
  x=-448.5+i*6.09;y=146+(-389-x)*.224
  if not g.contains(disc((x,y),3)) or dist((x,y),(-435,171.3))<16:continue
  b.mass('terracotta',disc((x,y),2.26),H,H+.68,'grass')
  tree((x,y),1.76,H+.68)
  if i%3==0:umbrella(b,(x-1,y-4.18),H+.14,1.83)
  site_lamp(b,x+1.9,y,H+.69,2.55,i%2==0)
 for j in range(5):b.cube('alabaster',-433+j*2.68,137,H,.227,14.05,1.4)
def office():
 i=483995181;g=footprint(i);H=96.4
 b=Mesh(SH,'世豪广场 · 蓝玻写字楼',[i],'Red roof wordmark and vertical glazing from the south-east street photograph; height indicative')
 b.mass('ocean',g,.09,H,'roofgrit')
 for a,c,l,n in edges(g):
  p=profile(a,c)
  for j in range(20):
   b.wall('refglass',a,c,6.3+j*4.07,6.3+(j+1)*4.07,l/(12*1.71),1/12,.08,((j*j)%11)/12,((j*5)%12)/12)
  b.wall('lobby',a,c,.21,6.3,l/14,1,.081)
  b.edge('stoneblue',a,c,6.22,6.61,1.04,.43)
  b.wall('skylight',a,c,H-8.68,H,l/15,1,.045)
  for j,(P,Q) in enumerate(tiles(a,c,1.58)):
   t=dist(a,P)/l
   b.edge('stoneblue' if j%4 else 'alum',p(t),p(t+.082/l),.24,H+.45,.19 if j%4 else .42,.21)
   if j%5==0:b.edge('lineblue',p(t),p(t+.066/l),8.25,H-8.81,.042,.45)
  b.edge('alum',a,c,H-.27,H+.29,.53,.2)
  for z in [6.75,30.92,59.23,87.54]:
   b.edge('greyglass',a,c,z,z+.38,.36,.11)
  if n[1]<-.72 or n[0]>.73 or n[1]>.75:
   sign(b,'neonred','世豪广场',p(.487),p(.939),H-4.44,4.04,.447,.61)
  if n[0]>.7:
   soffit(b,p(.15),p(.85),6.11,5.38);door(b,p(.2),p(.8))
 ring(b,g,H,'frame',1.15,.23)
 plantroom(b,-382,-1,H,28,14.6,4.24)
 for x in [-391,-382,-373]:
  cooler(b,x,-1,H+4.24,3.45)
 roof_plant(b,-363,-1,H,6,1)
 b.pipe('inox',(-395,3,H+4.24),(-395,3,H+12.33),.11,num=8)
 b.pipe('taillight',(-395,3,H+12.33),(-395,3,H+12.58),.13,num=6)
 for y in (5.5,8.2):b.cube('roofgrit',-382,y,H,46,.77,.83,'plaster')
 # Glass links crossing the service alley are high enough to leave the ground passage.
 for k in [5.92,17.83]:
  b.mass('curtain',box(-394,15,-371,32),k,k+4.54,'roofgrit',repeat=11)
  b.rim('alum',box(-394,15,-371,32),k-.27,k+.16,.33)
def site():
 b=Mesh(PL,'商业广场 · 入口铺地、灯阵与街树')
 G=Polygon([(-565,230),(-555,229),(-331,231),(-327,209),(-326,-24),(-558,-30),(-565,-6)])
 bounds=[footprint(i) for i in (483995181,483995182,483995188,483995184,1350838215)]
 b.surface('promenade',G,.15,6.75)
 public=G.difference(sh.union_all([g.buffer(1.47) for g in bounds]))
 for x in range(-563,-324,6):
  P=box(x,6,x+.31,238).intersection(public)
  b.surface('stone',P,.163)
 # Paving fan on the main plaza.
 for k in range(6):
  g=Point(-362.8,144.8).buffer(22.7+4*k,quad_segs=28)
  b.surface('granite',g.difference(buf(g,-.53)).intersection(public),.174)
 for j in range(16):
  a=j*pi/34;v=-362+26.35*cos(a),145+26.35*sin(a)
  b.pipe('alum',(*v,.145),(*v,.792),.079,.072,num=6)
  b.pipe('whitehot',(*v,.786),(*v,.906),.075,num=6)
 for j in range(15):
  x=-556+j*14.7
  if x<-510 or -453<x<-397 or x>-352:
   p=(x,218.9 if j<9 else 215.5)
   planters(b,rnd(box(p[0]-5.88,p[1]-2.25,p[0]+5.88,p[1]+2.25),1.8),.164)
   for s in (-1,1):tree((p[0]+s*3.01,p[1]),2.49,.62)
  site_lamp(b,x,225.1,.16,4.64,j%2==0)
 for j in range(14):
  p=(-332,6+15.03*j)
  if 129<p[1]<190:continue
  planters(b,disc(p,2.51),.16)
  tree(p,3.2,.55);site_lamp(b,p[0]+1.1,p[1]+6.17,.16,5.44,j%2==0)
 # Ito entrance canopy islands and a plaza fountain.
 for j in range(4):
  x=-532.5+12.04*j
  for k in [0,1,2]:b.cube('bamboo',x,218.05+k*.86,.167,4.87,.68,.49)
  lamp((x,209,4.38),187,1.34)
 for x,y,w in [(-423.51,198.25,15),(-515.43,72.3,18.3)]:
  g=af.scale(disc((x,y),w,18),1,.47)
  b.mass('stoneblue',g,.17,.39,'waterglass')
  ring(b,g,.39,'alum',.074,.086)
  for k in range(-4,5):
   v=(x+k*2.01,y)
   b.pipe('aqua',(*v,.39),(*v,1.14+cos(k*.67)*.53),.075,.025,num=5)
   if k%3==0:lamp((*v,1.45),65,.9,(.37,.79,1))
 for j in range(5):
  x=-450+22*j;y=216
  b.cube('stoneblue',x,y,.15,2.17,1.2,3.43,'brass')
  b.wall('plaza',(x+1.07,y+.64),(x-1.07,y+.64),.46,3.48)
 for j in range(5):tree((-560.4,120+j*9.3),2.17)
 # Entrance pylons against the roadside pedestrian approaches.
 for x,y,key in [(-545,215,'dove'),(-351.6,203.1,'plaza')]:
  b.cube('shadowed',x,y,.18,3.73,1.39,7.34,'alum')
  b.wall(key,(x+1.81,y+.71),(x-1.81,y+.71),2.05,7.39)
  b.wall(key,(x-1.81,y-.71),(x+1.81,y-.71),2.05,7.39)
  b.cube('glowbar',x,y,7.39,3.76,1.46,.145)
def make():
 random.seed(1388)
 ito();shihao();office();site();furniture()
def furniture():
 b=Mesh(PL,'商场外街 · 座椅、花池与遮阳伞')
 for j,(x,y,t) in enumerate([(-375,196,0),(-355,204,0),(-390,218,0),(-452,213,0),(-439,214,0),(-473,214,0),(-337,173,1),(-339,193,1),(-555,205,1),(-550,184,1)]):
  e=(0,1) if t else (1,0);n=(e[1],-e[0])
  A=add((x,y),e,-3.7);B=add((x,y),e,3.7)
  g=track([A,B],3.14)
  b.mass('stone',g,.184,.675,'garden')
  for side in (-1,1):
   b.edge('bamboo',A,B,.526,.724,.63,side*1.63)
   b.edge('ltgold',A,B,.496,.547,.17,side*1.89)
  for k in [-1,1]:
   tree(add((x,y),e,k*2.26),2.77,.67)
   b.blob('fern',*add((x,y),e,k),.71,1.21,1.23,.55)
  if j%2:site_lamp(b,*add((x,y),e,5.5),.16,3.58)
 for j,(x,y) in enumerate([(-475,202),(-469,202),(-457,199),(-451,196),(-421,190),(-416,188),(-388,184),(-382,181),(-489,215),(-496,216),(-516,214),(-522,213)]):
  umbrella(b,(x,y),.19,1.81)
 for j in range(22):
  x=-415+j*3.33
  b.pipe('slate',(x,226,.15),(x,226,.94),.151,.129,num=7)
  b.pipe('halo',(x,226,.82),(x,226,.89),.143,num=7)
 for k in range(3):
  x=-400+k*15.32
  b.cube('shadowed',x,209,.17,6.81,2.97,2.66,'bamboo')
  b.cube('pale',x,209,2.69,7.17,3.39,.38)
  b.wall('retail',(x-3.33,207.43),(x+3.33,207.43),.54,2.69)
  b.wall('storefront',(x+3.33,210.57),(x-3.33,210.57),.63,2.68)
  b.cube('ltgold',x,210.57,2.707,6.81,.154,.113)
