from mesh import *
from retail import F1,F2,escalator,bridge
from fontTools.ttLib import TTFont
from fontTools.pens.basePen import BasePen
from functools import lru_cache
class Outline(BasePen):
 def __init__(self,g):
  super().__init__(g);self.paths=[]
 def _moveTo(self,p):self.paths.append([p])
 def _lineTo(self,p):self.paths[-1].append(p)
 def _qCurveToOne(self,b,c):
  a=self.paths[-1][-1]
  for f in (.25,.5,.75,1):self._lineTo(lerp(lerp(a,b,f),lerp(b,c,f),f))
 def _curveToOne(self,b,c,d):
  a=self.paths[-1][-1]
  for t in (.25,.5,.75,1):self._lineTo(lerp(lerp(lerp(a,b,t),lerp(b,c,t),t),lerp(lerp(b,c,t),lerp(c,d,t),t),t))
 def _closePath(self):pass
@lru_cache(None)
def facefont(zh):
 ff=TTFont('C:/Windows/Fonts/'+('simhei.ttf' if zh else 'arialbd.ttf'))
 return ff,ff.getBestCmap(),ff.getGlyphSet()
@lru_cache(None)
def letters(txt):
 f,cmap,gs=facefont(any(ord(c)>255 for c in txt));res=[];dx=0
 for c in txt:
  name=cmap[ord(c)];pen=Outline(gs);gs[name].draw(pen)
  g=Polygon()
  for P in pen.paths:
   if len(P)>2:g=g.symmetric_difference(Polygon(P).buffer(0))
  res.append(af.translate(g,xoff=dx));dx+=f['hmtx'].metrics[name][0]
 return sh.union_all(res)
def text(b,m,txt,fn,size,depth=.07):
 g=letters(txt);x,y,X,Y=g.bounds
 g=af.translate(g,-(X+x)/2,-(Y+y)/2)
 g=af.scale(g,size/(Y-y),size/(Y-y),origin=(0,0)).simplify(.009)
 for poly in parts(g):
  for tri in sh.constrained_delaunay_triangles(poly).geoms:
   b.face(m,[fn(a,c,depth) for a,c in list(sh.orient_polygons(tri).exterior.coords)[:3]])
  for a,c,l,n in edges(poly):
   b.face('brass',[fn(*a,0),fn(*c,0),fn(*c,depth),fn(*a,depth)])
def portal(b,s):
 # Alternating living wall and glass facets taper toward the gallery.
 def pt(u,z,v=0):
  return gate(s*u,6.02+.159*(z-5.6)+.078*(u-8)+v,z)
 vs=[(8,5.65),(15.3,5.65),(22.9,5.65),(24.1,15.5),(24.9,22.15),(18.1,23.45),(6.25,20.42),(7.43,13.70),(12.15,18.11),(20.97,14.96),(15.6,21.76),(20.75,21.55),(10.41,10.17)]
 facets=[('vertical',[1,9,10,7]),('prism',[0,1,12]),('prism',[0,12,7]),('prism',[7,12,1]),('prism',[1,2,9]),('vertical',[2,3,9]),('prism',[3,11,9]),('prism',[3,4,11]),('vertical',[4,5,11]),('prism',[5,10,11]),('prism',[11,10,9]),('prism',[6,8,10]),('prism',[6,7,8]),('prism',[7,10,8]),('prism',[6,10,5])]
 done=set()
 for m,index in facets:
  poly=[vs[i] for i in index]
  if not sh.LinearRing(poly).is_ccw:poly.reverse()
  if s<0:poly.reverse()
  b.face(m,[pt(*a) for a in poly],[(a/9,c/9) for a,c in poly])
  for i,j in zip(index,index[1:]+index[:1]):
   if (min(i,j),max(i,j)) in done:continue
   done.add((min(i,j),max(i,j)))
   b.beam('alum',pt(*vs[i],.08),pt(*vs[j],.08),.21,.20)
  if m=='prism':
   a,c,d=poly[:3]
   for t in [.36,.70]:
    b.beam('rail',pt(*lerp(a,c,t),.05),pt(*lerp(a,d,t),.05),.077,.08)
 for k in range(7):
  a,c=vs[k],vs[(k+1)%7]
  A=pt(*a);C=pt(*c)
  E=pt(*a,-5.34);F=pt(*c,-5.34)
  b.face('vertical' if 2<=k<=4 else 'darkpane',[A,C,F,E],[(0,0),(dist(a,c)/7,0),(dist(a,c)/7,1),(0,1)])
  b.beam('alum',A,E,.18);b.beam('alum',E,F,.18)
  b.beam('alum',C,E,.13)
 # Bronze highlights and the characteristic characters remain legible from the entrance.
 if s==1:
  for j,ch in enumerate('鹭洲里'):
   text(b,'ice',ch,lambda u,z,d:pt(14.5+u,17.1-j*2.08+z,.18+d),1.63)
  for txt,u in [('CITY',11.51),('WALK',17.62)]:
   text(b,'cove',txt,lambda x,z,d:pt(u+x,15.05+z,.2+d),.84)
  for j,ch in enumerate('建发'):
   text(b,'led',ch,lambda x,z,d:pt(11.65+x,14-j*.82+z,.16+d),.67)
 for k in (1,3,5,6):
  lamp(pt(*vs[k],1.96),460,1.9,(.93,.94,1))
 for v,h in [(13.4,14.2),(18.2,16.1)]:
  lamp(pt(v,h,2.45),260,1.5,(1,.845,.54))
 # Recesses and highlights in the planted facets.
 poly=Polygon([vs[i] for i in (1,9,10,7)]).buffer(-.28)
 for j in range(280):
  x=random.uniform(7,21);y=random.uniform(6.1,21.38)
  if not poly.contains(Point(x,y)):continue
  p=pt(x,y,.012)
  b.blob(random.choice(['juniper','green','fern','moss']),*p,.108,.11,.1,4)
def opening():
 # North-east axis, in local metres. Negative elevation reaches the basement.
 return uvbox(-10.8,13.1,10.8,26.15)
def watercourt():
 b=Mesh(FAC,'下沉庭院 · 水景步道')
 g=opening()
 b.surface('paving',g,-4.81)
 b.shell('rock',g,-4.81,.16,4)
 for s in [-1,1]:
  b.mass('metal',uvbox(s*10.67,13.1,s*11.01,26.2),.13,.23)
  b.edge('rail',uv(10.82*s,13.1),uv(10.82*s,26.16),1.18,1.25,.08)
  b.wall('mint',uv(10.82*s,13.1),uv(10.82*s,26.16),.21,1.14)
  b.mass('black',uvbox(1.6*s,24,10.7*s,26.15),-.68,.17,'water')
  b.mass('black',uvbox(1.7*s,26.15,10.7*s,34),.12,.35,'water')
  b.rim('basalt',uvbox(1.7*s,26.15,10.7*s,34),.24,.48,.18)
  b.wall('lower',uv(min(2.01*s,6.65*s),13.23),uv(max(2.01*s,6.65*s),13.23),-2.06,-.54)
  b.wall('lower',uv(s*10.61,19.48+s*5.0),uv(s*10.61,19.48-s*5.0),-3.64,-1.01)
  escalator(b,uv(s*8,22),uv(s*8,13.2),-4.75,.17,2.05)
  for u in [3,5.05,7.1,9.15]:
   for y in (27.9,30.2,32.5):
    x,Y=uv(s*u,y);h=random.uniform(.88,1.55)
    b.pipe('aqua',(x,Y,.35),(x,Y,h),.065,.058,6)
    for k in range(6):
     angle=k*pi/3+random.uniform(-.21,.21)
     P=(x,Y,h-.08);Q=(x+.104*cos(angle),Y+.103*sin(angle),h+random.uniform(.04,.29))
     b.pipe('ice',P,Q,.031,.015,4)
     for t in [1.5,2.1,3.15,4.9]:
      r=.07*t
      p=(x+r*cos(angle),Y+r*sin(angle))
      b.blob('ice',*p,max(.42,h+.11-.041*t*t),.037,.037,.065,4)
    b.pipe('mint',(x,Y,.351),(x,Y,.375),.39,.35,11)
  lamp(gate(s*5.35,29.93,1.55),106,1.47,(.19,.56,1.0))
  for j in range(4):
   x,y=uv(s*(2.5+j*2.4),35.5)
   b.cube('basalt',x,y,.14,.96,.96,.66)
   b.blob('fern',x,y,.86,.63,.59,.52)
   for k in range(12):
    a=k*2.4;r=.62*cos(k*.074)
    b.pipe('green' if k%2 else 'bright',(x,y,.74),(x+r*cos(a),y+r*sin(a),.98+random.random()*.53),.11,.018,4)
 # Pedestrian bridge over the opening, flanked by strips of light and glass.
 b.mass('taupe',uvbox(-1.62,12.89,1.62,26.54),-.24,.172,'walk')
 for u in [-1.59,1.59]:
  b.wall('mirror',uv(u,13.09),uv(u,26.14),.20,1.11)
  b.edge('rail',uv(u,13.1),uv(u,26.13),1.12,1.19,.1)
  b.edge('led',uv(u,13.1),uv(u,33.8),.172,.215,.08)
 for v in [14,16,18,20,22,24]:
  for u in [-1.59,1.59]:b.beam('alum',gate(u,v,.16),gate(u,v,1.17),.046)
def make():
 b=Mesh(FAC,'鹭洲里 · 菱形绿墙与悬空屏',desc='Two three-storey folded green facades • 2017 and 2021 photo references')
 for s in [-1,1]:
  portal(b,s)
  # The stair rises towards the centre.
  escalator(b,uv(19.6*s,8.97),uv(8.32*s,8.97),.19,F1,2.5)
  d=uvbox(7.0*s,-3.9,23.6*s,7.86)
  b.mass('chestnut',d,F1-.51,F1,'deck')
  for a in [8.22,13.8,19.6]:
   P=uv(a*s,3.6)
   b.pipe('rock',(*P,.14),(*P,F1-.49),.38,.55,num=10)
  b.edge('cove',uv(s*7.0,7.93),uv(s*23.5,7.93),F1-.43,F1-.33,.09)
  b.mass('deck',uvbox(7.0*s,7.78,9.32*s,10.24),F1-.41,F1,'paving')
  for j in range(52):
   u=(9.58+j*.27)*s
   b.beam('bronze',gate(u,7.96,F1-.49),gate(u,7.96,F1+.25),.098,.17)
   if j%2==0:b.blob(random.choice(['juniper','green','moss']),*uv(u,7.86),F1+.32,.43,.46,.37,6)
  for j in range(15):
   u=s*(9.42+j)
   b.beam('rail',gate(u,7.9,F1+.25),gate(u,7.9,F1+1.07),.051)
  b.beam('brass',gate(s*9.42,7.9,F1+1.07),gate(s*23.46,7.9,F1+1.07),.076)
  for i in range(4):
   u=s*(10.5+i*3.3)
   b.beam('brass',gate(u,1.4,.16),gate(u,1.4,5.19),.29,.31)
  b.wall('retail',uv(min(s*8,s*21),1.34),uv(max(s*8,s*21),1.34),.15,4.37)
  b.wall('ad'+str(4+s),uv(min(s*10,s*16),1.37),uv(max(s*10,s*16),1.37),3.59,4.8)
  for u in [4.3,6.8]:
   t=uv(u*s,9.6);b.mass('slate',disc(t,.86),.15,.83,'garden')
   b.blob('green',*t,1.42,.91,.91,.85,9)
   for k in range(17):
    a=k*2.4;r=.69*sin(k*.19);b.blob(random.choice(['green','moss','fern']),*add(t,(cos(a),sin(a)),r),1.59+.52*cos(k*.19),.34,.34,.33,6)
  b.mass('darkpane',uvbox(8*s,-6.9,21*s,1.2),F1,19.86,'rooftex')
  b.edge('brass',uv(s*8,-3.5),uv(s*8,2),19.72,19.87,.36)
  lamp(gate(s*12.5,6.55,4.37),180,2)
 b.mass('rail',uvbox(-8.35,-.97,8.35,5.04),10.42,15.84,'rooftex')
 b.wall('screen',uv(-7.86,5.06),uv(7.86,5.06),10.59,15.69)
 b.wall('screen',uv(7.86,-1),uv(-7.86,-1),10.59,15.69)
 b.edge('led',uv(-8.21,5.08),uv(8.21,5.08),10.41,10.51,.1)
 bridge(b,uv(-10.5,-3.25),uv(10.5,-3.25),F1,5.78)
 b.wall('logo',uv(-6.9,-.32),uv(6.9,-.32),4.42,6.4)
 for u in [-4,0,4]:lamp(gate(u,2.1,9.59),150,1.8,(.69,.78,1.))
 # Inset plaza with a timber seating circle behind the gateway.
 b.pipe('stone',gate(0,-25,.15),gate(0,-25,.38),7.18,num=40)
 for r in [6.52,5.9,5.28]:
  b.pipe('deck',gate(0,-25,.38),gate(0,-25,.39+(7-r)*.28),r,num=40)
 b.pipe('water',gate(0,-25,.82),gate(0,-25,.91),4.65,num=36)
 for j in range(17):
  p=uv(3.3*sin(j*2*pi/17),-25+3.3*cos(j*2*pi/17))
  b.pipe('ice',(*p,.91),(*p,1.64+.42*cos(j*1.3)),.067,.028,5)
 # Brass standards and spherical luminaires on the entrance bridge.
 for s in [-1,1]:
  for v,z in [(12.5,4.3),(21.7,3.86)]:
   u=s*1.67
   b.pipe('brass',gate(u,v,.17),gate(u,v,z),.078,num=8)
   for a in [-1,1]:
    b.beam('brass',gate(u,v,z),gate(u+.49*a,v,z+.63),.052)
    b.pipe('halo',gate(u+.49*a,v,z+.52),gate(u+.49*a,v,z+.78),.144,.136,9)
   lamp(gate(u,v,z+.72),34,.4)
 watercourt()
