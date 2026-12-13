from mesh import *
from retail import vents,storefront,ceiling
from entry import text
def alcoves(b,a,c,n,z,h,floors,accent,detail):
 l=dist(a,c)
 if l<4.8:return
 # Piers, inset windows and projecting glazed balconies repeat in structural bays.
 for j,(A,C) in enumerate(tiles(a,c,10.85 if detail else 15,.22)):
  w=dist(A,C)
  def p(t,r=0):return add(lerp(A,C,t),n,r)
  b.edge(accent,p(.0),p(.158),z,h+.38,.82,.19)
  b.edge('ivory',p(.158),p(.183),z,h+.66,.89,.17)
  if j%3==1 or w<5.8:
   b.wall('flank',p(.19),p(.95),z,h,.25,floors/10,.045,.25*(j%4))
   b.edge('frame',p(.72),p(.78),z,h+.18,.45,.14)
   continue
  b.wall('tower',p(.18),p(.982),z,h,.375,floors/10,.04,.125*(j%5))
  b.edge('plaster',p(.81),p(.99),z,h+.58,1.18,.49)
  if detail:
   b.edge('frame',p(.86),p(.94),z,h+1.45,.38,1.14)
   b.edge('slate',p(.196),p(.215),z,h+.58,.3,.14)
   b.edge('ivory',p(.185),p(.22),z,h+.58,.25,.97)
  # Floor slabs and parapets have actual depth, even in oblique flight views.
  for k in range(floors):
   base=z+(h-z)*k/floors
   r=1.41 if detail else .96
   b.edge('plaster' if k%3!=2 else 'ivory',p(.17),p(.83),base,base+.19,r+.04,r/2)
   b.wall('balcony' if k%4 else 'glaze',p(.17,r),p(.83,r),base+.2,base+1.04)
   if detail:
    b.wall('glass',p(.17,.15),p(.17,r),base+.2,base+1.04)
    b.wall('glass',p(.83,r),p(.83,.15),base+.2,base+1.04)
    b.edge('alum',p(.17,r),p(.83,r),base+1.04,base+1.104,.067)
    if k%2==0:b.edge('sill',p(.86),p(.996),base+.1,base+.81,.59,1.16)
def tower(i,name,foot=None,top=None,detail=False,code=0,levels=None):
 g=foot if foot is not None else footprint(i)
 h=top if top is not None else OSM[i][2]
 z=10.86 if detail and i in (1350838238,1350838240,1350838241) else .12
 floors=levels or max(3,round((h-z-3)/3.13))
 b=Mesh(HOME if detail else NEAR,name,[i],'OSM height 120 m incl. crown; facade divisions indicative' if detail else 'Context massing; heights indicative')
 # Keep heights as properties and use a low mechanical crown.
 e=h-(6.35 if detail else 3.65)
 accent=['plaster','slate','taupe','sandstone'][code%4]
 b.surface('rooftex',g,e)
 b.surface('frame',g,z,reverse=True)
 for a,c,l,n in edges(g):
  b.wall('flat' if code!=3 else 'clad',a,c,z,e,max(.125,round(l/3.18)/8),floors/10,0,.125*random.randrange(4))
  if l>23 or (detail and l>12 and abs(n[1])>.5):
   alcoves(b,a,c,n,z,e,floors,accent,detail)
  elif l>7:
   A=lerp(a,c,.1);B=lerp(a,c,.43)
   b.edge('slate' if detail else accent,A,B,z,e+1.25,.48,.11)
   b.wall('flank',lerp(a,c,.51),lerp(a,c,.96),z,e,.25,floors/10,.052)
   if detail:
    for t in [.11,.16,.21,.26,.31,.36,.41]:
     b.edge('sill',lerp(a,c,t),lerp(a,c,t+.009),z,e+1.42,.27,.41)
  if detail and l>18:
   b.edge('frame',a,c,z-.1,z+.24,.67,.26)
   b.edge('ivory',a,c,e-.41,e-.24,.41,.34)
   b.edge('alum',a,c,e+.18,e+.34,.36,.27)
 b.rim('stone',g,e,e+.77,.25,-.07)
 if detail:
  b.rim('frame',buf(g,-1.17),e,e+.09,.19)
  b.surface('walk',buf(g,-1.28).difference(buf(g,-2.34)),e+.016,4.2)
 # Rooftop elevator over-runs, parapets and blade walls.
 cx,cy=g.centroid.coords[0];x,y,X,Y=g.bounds;long=X-x>Y-y
 major=max(X-x,Y-y)
 n=max(1,round(major/28))
 for j in range(n):
  t=(j+.5)/n
  seg=LineString([(x+t*(X-x),y-2),(x+t*(X-x),Y+2)]) if long else LineString([(x-2,y+t*(Y-y)),(X+2,y+t*(Y-y))])
  line=g.intersection(seg)
  if line.is_empty:continue
  u,v=line.interpolate(.5,normalized=True).coords[0]
  w,d=(min(11,major/(n*1.6)),6.2) if long else (6.3,min(11,major/(n*1.6)))
  b.cube('sill',u,v,e,w,d,h-e-.48,'roof')
  b.cube('ivory',u,v,h-.48,w+.27,d+.3,.48,'cream')
  if detail:
   b.cube('slate',u-w*.37,v,e,w*.27,d+.42,h-e-.1)
   b.cube('cool',u+w*.16,v,h,.9,1.9,.38)
   b.cube('slate',u+w*.16,v,h+.38,.81,1.74,.06)
   for k in range(4):b.cube('alum',u+w*.16,v-.6+.4*k,h+.44,.91,.067,.09)
   # Rooftop service walk and cooling plant.
   for dx in (-.42,.42):
    b.cube('frame',u+dx*w,v,h-.11,.14,d+.13,.44)
   for dy in (-.46,.46):
    b.cube('frame',u,v+dy*d,h-.11,w,.13,.44)
   for s in (-1,1):
    p=(u,v+s*4.74) if long else (u+s*4.86,v)
    if not g.contains(Point(p)):continue
    b.cube('taupe',*p,e,5 if long else 2.02,2.02 if long else 5,1.12,'cool')
    for jj in [-1,0,1]:
     q1=p[0]+(1.48*jj if long else 0)
     q2=p[1]+(0 if long else 1.48*jj)
     b.pipe('slate',(q1,q2,e+1.12),(q1,q2,e+1.25),.588,num=10)
     b.beam('metal',(q1-.53,q2,e+1.28),(q1+.53,q2,e+1.28),.065)
   for s in [-.505,.505]:
    b.cube('smoke',u+w*s,v,e+(h-e)*.3,.1,d*.7,1.65)
    for jj in range(6):b.cube('metal',u+w*s,v,e+(h-e)*.3+jj*.27,.16,d*.71,.054)
   b.pipe('metal',(u,v,h),(u,v,h+2.1),.061,num=5)
   if j==0:b.pipe('taillight',(u,v,h+2.1),(u,v,h+2.31),.097,num=5)
 if detail:
  # Raised core blades flank the two signed faces seen through the gateway.
  for a,c,l,n in edges(g):
   if l<34:continue
   p=lerp(a,c,.44)
   r=lerp(a,c,.54)
   b.edge('slate',p,r,z,e+4.52,1.3,1.18)
   b.edge('glaze',lerp(p,r,.18),lerp(p,r,.82),z+1,e+4.29,.25,1.85)
   for k in range(5):
    b.edge('frame',lerp(p,r,k*.18),lerp(p,r,k*.18+.019),z,e+4.71,.45,1.99)
  if i==1350838240:
   # End-wall lettering faces east.
   X=g.bounds[2];cy=(g.bounds[1]+g.bounds[3])/2
   b.cube('plaster',X+.58,cy+.38,z,.42,5.13,e-z+.58)
   for j,ch in enumerate('鹭洲国际'):
    text(b,'frame',ch,lambda u,v,d:(X+.8+d,cy+.38+u,93.5-3.68*j+v),2.95)
 return b
def housing():
 # The repeated towers are aligned to their actual five OSM outlines.
 for j,i in enumerate([1350838236,1350838237,1350838238,1350838240,1350838241]):
  g=footprint(i)
  # Correct the thickness of two slab wings on the south edge, retaining the surveyed street line.
  if j<2:g=buf(g,1.18)
  tower(i,'鹭洲国际 · '+['南排西','南排东','东座','北座','西座'][j],g,120,True,0,30 if j>1 else 32)
def shops(i,g,h,name):
 b=Mesh(NEAR,name,[i],'Approximate facade and height')
 b.mass('rock',g,.15,h,'rooftex',repeat=5)
 for a,c,l,n in edges(g):
  if l<4:continue
  b.wall('lobby',a,c,.24,4.39,l/13,1,.12)
  b.edge('cedar',a,c,4.43,4.96,.8,.24)
  b.edge('led',a,c,4.64,4.71,.18,.63)
  if h>7:
   b.wall('curtain',lerp(a,c,.065),lerp(a,c,.935),5.1,h-1.13,l/14,max(1,round((h-6)/3.95)),.067)
   for j in range(1,int((h-5)/4)):
    b.edge('taupe',a,c,4.6+j*4,5.13+j*4,.34,.15)
 b.rim('stone',g,h,h+.58,.36)
 vents(b,g,h,2)
 return b
def malls():
 for i,name,h,key in [(483995188,'伊藤洋华堂 · 高新店',31,'ito'),(483995184,'世豪广场 · 商业中心',34,'east')]:
  g=rnd(footprint(i),3.5)
  b=Mesh(NEAR,name,[i],'Mall height, facade and roof equipment approximated from public references')
  b.mass('rock',g,.1,h,'rooftex',repeat=8)
  for a,c,l,n in edges(g):
   b.wall('retail',a,c,.23,5.48,max(1,round(l/1.75))/8,1,.055)
   b.edge('brass',a,c,5.58,6.12,1.5,.64)
   b.edge('led',a,c,5.7,5.81,.12,1.41)
   for k in [7,11,15,19,23,27]:
    b.edge('taupe',a,c,k,k+.12,.18,.06)
   b.wall('curtain',a,c,h-4.21,h-1.21,l/15,1,.11)
   b.edge('cream',a,c,h-.81,h,.95,.31)
   b.edge('cove',a,c,h-.86,h-.71,.11,.47)
   if l<29:continue
   for j,(p,r) in enumerate(tiles(a,c,35,4)):
    if j==0 and (n[1]>.25 or n[0]<-.55):
     b.edge('smoke',p,r,8.3,h-5.27,1.5,.85)
     b.wall('curtain',p,r,8.55,h-5.51,2,3,1.63)
     b.wall(key,lerp(p,r,.07),lerp(p,r,.93),14.5,20.3,1,1,1.8)
     continue
    P=lerp(p,r,.21);R=lerp(p,r,.79)
    b.edge('slate',P,R,8.8,h-6,.49,.42)
    b.wall('poster'+str((j%2)+2),P,R,9.07,h-6.23,1,1,.7)
  b.rim('stone',g,h,h+.95,.34)
  x,y,X,Y=g.bounds
  for j in range(3):
   for k in range(3):
    cx=x+((j+.5)/3)*(X-x);cy=y+((k+.5)/3)*(Y-y)
    u=box(cx-9,cy-8,cx+9,cy+8)
    if g.contains(u):
     if (j+k)%3==0:
      b.mass('sill',u,h,h+3.35,'plaster');vents(b,u,h+3.35,4)
     else:
      b.mass('sill',u,h,h+.6,'roof')
      for z in range(5):b.cube('sky',cx-6+3*z,cy,h+.6,2.6,14,.44)
  if i==483995188:
   x,y=local(-556,194)
   b.cube('cream',x,y,h,12,12,10.95,'frame')
   for a,c,l,n in edges(box(x-6,y-6,x+6,y+6)):
    b.wall('ito',a,c,h+2,h+9,1,1,.1)
    b.edge('signred',a,c,h+9.91,h+10.53,.21,.12)
  else:
   for p,r in [((-440,170),16),((-371,139),14)]:
    G=disc(local(*p),r,10)
    b.mass('curtain',G,.14,h+4,'roof',repeat=12)
    for z in range(5,36,5):b.rim('alum',G,z,z+.32,.34)
    for z in range(7):b.rim('slate',G,h+z*.55,h+.23+z*.55,.42)
   b.mass('rock',Polygon([local(*v) for v in [(-468,117),(-450,117),(-450,179),(-468,179)]]),.2,24,'roof')
def neighbours():
 malls()
 for i in range(1350838206,1350838217):
  h=[99,94,94,48,91,20,52,45,46,55,91][i-1350838206]
  if h==20:shops(i,footprint(i),h,'云泰行商业中心')
  else:tower(i,'雅颂居周边 · '+str(i),top=h,code=2 if i%2 else 0)
 for i in range(1350838246,1350838260):
  if i not in OSM:continue
  if i<=1350838251:
   shops(i,footprint(i),10.5 if i==1350838246 else 14.8,'朗诗熙华府 · 沿街楼 '+str(i))
  else:tower(i,'朗诗熙华府 · '+str(i),top=[66,76,76,94,89,97,91,94][i-1350838252],code=0)
 for i in [483995172,483995173,483995174,483995176,483995177,483995178,483995179,483995181,483995182]:
  if i not in OSM:continue
  if i in (483995181,483995182):
   b=shops(i,footprint(i),79 if i==483995181 else 68,'世豪广场 · 商务楼')
   h=79 if i==483995181 else 68
   g=footprint(i)
   for a,c,l,n in edges(g):
    for p,q1 in tiles(a,c,7.2):b.beam('alum',(*add(p,n,.23),4.92),(*add(p,n,.23),h+.3),.45,.39)
   b.mass('metal',buf(g,-4),h,h+4.2,'rooftex')
   for j in range(7):b.rim('alum',buf(g,-3.96),h+j*.56,h+j*.56+.14,.34)
   vents(b,buf(g,-4),h+4.2,5)
  else:tower(i,'世豪瑞丽周边 · '+str(i),top=88,code=3)
 for i in range(1350838217,1350838236):
  if i not in OSM:continue
  h=[62,32,34,29,39,37,24,7,13,15,15,17,15,5,5,14,6,22,14][i-1350838217]
  shops(i,footprint(i),h,'南街区 · '+str(i))
