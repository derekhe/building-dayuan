from mesh import *
# Hor. dimensions are georeferenced to mapped footprints. Floor heights are estimates.
FLOOR=.16
F1=5.65
F2=10.85
F3=15.9
F4=21.1
def rails(b,g,z,planter=False,exclude=None,fence='rail',thin=False):
 for a,c,l,n in edges(g):
  if exclude and exclude(*lerp(a,c,.5)):continue
  b.edge(fence,a,c,z+.97,z+1.045,.08)
  if l<.38:continue
  b.wall('panel' if not thin else 'balcony',a,c,z+.1,z+.62 if not thin else z+.39,1)
  for e,f in tiles(a,c,2.25 if thin else 1.7):b.beam(fence,(*e,z),(*e,z+1.015),.053)
  if planter and l>4:
   b.edge('bronze',a,c,z-.2,z+.3,.39,-.12)
   b.edge('green',a,c,z+.28,z+.48,.46,-.12)
   for e,f in tiles(a,c,.87,.05):
    x,y=add(lerp(e,f,.5),n,.085)
    b.blob(random.choice(['fern','green','juniper','moss']),x,y,z+.48,.56,.51,random.uniform(.22,.53),5)
    if random.random()<.25:b.blob('berry',x,y,z+.72,.22,.23,.18,4)
def awning(b,g,z,over=.85,plant=False):
 pl=buf(g,over)
 b.mass('chestnut',pl,z-.46,z,'paving')
 b.shell('cove',buf(pl,.008),z-.44,z-.365)
 b.shell('bronze',buf(pl,.018),z-.32,z-.25)
 rails(b,pl,z,plant)
 return pl
def vents(b,g,z,n=3):
 if g.is_empty:return
 x,y=g.representative_point().coords[0];w=3.35
 for i in range(n):
  u=x+(i-(n-1)/2)*w
  if not g.contains(box(u-1.55,y-1.5,u+1.55,y+1.5)):continue
  b.cube('sill',u,y,z,3,2.65,1.13,'plaster')
  for dx in [-.69,.69]:
   b.pipe('smoke',(u+dx,y,z+1.12),(u+dx,y,z+1.19),.59,num=10)
   for angle in [0,pi/3,2*pi/3]:
    b.beam('metal',(u+dx-.59*cos(angle),y-.59*sin(angle),z+1.2),(u+dx+.59*cos(angle),y+.59*sin(angle),z+1.2),.055)
def storefront(b,g,z,h,ads=True,fancy=True):
 # Set the window-bay count by facade length so the pattern is not stretched around a corner.
 for a,c,l,n in edges(g):
  b.wall('retail' if ads else 'highglass',a,c,z,h,max(1,round(l/1.78))/8,1,0,random.randrange(8)/8)
  if l<1:continue
  for j,(p,r) in enumerate(tiles(a,c,7.4,.03)):
   b.edge('brass' if j%3 else 'slate',p,lerp(p,r,min(.12,.32/dist(p,r))),z,h,.29,.035)
   if ads and dist(p,r)>4:
    x=random.choice(['smoke','black','cocoa','cedar','slate'])
    b.edge(x,p,r,h-1.44,h-.36,.16,.12)
    b.wall('ad'+str(random.randrange(1,9)),lerp(p,r,.24),lerp(p,r,.76),h-1.37,h-.49,1,1,.211)
    if fancy:
     b.edge('brass',p,r,z+.06,z+.2,.14,.1)
     for u in (.41,.59):
      t=add(lerp(p,r,u),n,.06)
      b.beam('alum',(*t,z),(*t,z+3.12),.062)
     b.edge('cove',p,r,h-1.51,h-1.46,.2,.15)
   elif not ads and dist(p,r)>2:
    b.edge('brass',p,r,h-.34,h-.21,.11,.07)
def ceiling(b,g,z,roofgreen=True):
 b.mass('sandstone',buf(g,.34),z-.55,z,'garden' if roofgreen else 'rooftex')
 b.rim('taupe',buf(g,.26),z,z+.43,.23)
 b.rim('cream',buf(g,.26),z+.43,z+.51,.25)
 b.shell('led',buf(g,.355),z-.54,z-.45)
def pergola(b,a,c,z,width=2.9):
 for p in [a,c]:
  for side in [-1,1]:
   l=dist(a,c);x,y=add(p,((c[1]-a[1])/l,(a[0]-c[0])/l),side*(width*.5-.2))
   b.cube('rail',x,y,z,.135,.135,3.05)
 b.edge('rail',a,c,z+3.02,z+3.14,.18,-width*.5+.2)
 b.edge('rail',a,c,z+3.02,z+3.14,.18,width*.5-.2)
 for p,r in tiles(a,c,.55):
  b.edge('bronze',p,lerp(p,r,.39),z+3.14,z+3.29,width)
def umbrella(b,p,z,rad=1.48):
 x,y=p
 b.pipe('bronze',(x,y,z),(x,y,z+2.45),.047,num=5)
 b.pipe('chestnut',(x,y,z+.74),(x,y,z+.83),rad*.35,num=8)
 clr=random.choice(['sunshade','cream','ochre','red'])
 ring=[(x+rad*cos(i*pi/4),y+rad*sin(i*pi/4),z+2.17) for i in range(8)]
 for i in range(8):b.face(clr,[ring[i-1],ring[i],(x,y,z+2.69)])
 for i in (-1,1):b.cube('chestnut',x+rad*.57*i,y,z,.41,.49,.48)
def bridge(b,a,c,z,w,cover=False):
 b.edge('sandstone',a,c,z-.48,z,w,top='deck')
 for side in (-1,1):
  n=((c[1]-a[1])/dist(a,c),(a[0]-c[0])/dist(a,c))
  A=add(a,n,side*(w/2-.065));B=add(c,n,side*(w/2-.065))
  b.wall('mint',A,B,z+.06,z+.7)
  b.edge('rail',A,B,z+1,z+1.1,.09)
  b.edge('cove',A,B,z-.28,z-.19,.11)
  for e,f in tiles(A,B,2):b.beam('rail',(*e,z),(*e,z+1.02),.066)
 if cover:pergola(b,a,c,z,w)
def escalator(b,a,c,z=.17,h=5.65,w=2.35):
 L=dist(a,c);n=((c[1]-a[1])/L,(a[0]-c[0])/L)
 b.beam('bronze',(*a,z-.18),(*c,h-.18),w+.32,.52)
 b.beam('frame',(*a,z+.07),(*c,h+.07),w,.06)
 count=round((h-z)/.16)
 for i in range(count):
  u=lerp(a,c,i/count);v=lerp(a,c,(i+1)/count);zz=z+(i+1)*(h-z)/count
  b.edge('metal',u,v,zz-.18,zz,w)
  b.edge('brass',u,lerp(u,v,.16),zz,zz+.012,w)
 for s in [-1,1]:
  A=add(a,n,s*w/2);C=add(c,n,s*w/2)
  b.face('mint',[(*A,z),(*C,h),(*C,h+1.02),(*A,z+1.02)])
  b.beam('rail',(*A,z+1.04),(*C,h+1.04),.135,.09)
  b.beam('led',(*A,z+.94),(*C,h+.94),.106,.07)
  b.beam('inox',(*A,z+.16),(*C,h+.16),.23,.35)
def side_pylon(b,p,w,d,z):
 x,y=p
 b.cube('lobby',x,y,.15,w,d,z,'slate')
 for i in range(5):
  b.cube('alum',x,y,i*5+.25,w+.11,d+.11,.15)
 for dx in (-1,1):
  for dy in (-1,1):b.cube('metal',x+w*.5*dx,y+d*.5*dy,.2,.17,.17,z)
 for s in (-1,1):
  a=(x+s*w/2,y-s*d/2);c=(x+s*w/2,y+s*d/2)
  b.wall('poster',a,c,.6,z-1,1,1,.06)
 b.cube('led',x,y,z,w+.12,d+.12,.21)
 b.cube('slate',x,y,z+.21,w+.25,d+.25,.34)
def port(b,g,z,h,advert=False):
 # framed upper retail volumes
 b.mass('rock',g,z,h,'rooftex',repeat=5)
 for a,c,l,n in edges(g):
  if l<3:continue
  left=lerp(a,c,min(1.1/l,.22));right=lerp(c,a,min(1.1/l,.22))
  b.wall('highglass',left,right,z+.12,h-1.22,max(1,round(l/1.65))/8,2,.05)
  b.edge('brass',left,right,z+4.26,z+4.63,.09,.115)
  b.edge('alum',left,right,h-1.25,h-1.13,.13,.105)
  b.edge('cove',a,c,h-.45,h-.365,.08,.04)
  for p,r in tiles(left,right,2.7):b.beam('rail',(*add(p,n,.09),z),(*add(p,n,.09),h-1.2),.08)
  if l>17 and advert:
   A=lerp(a,c,.18);C=lerp(a,c,.18+5.3/l)
   b.edge('black',A,C,z+.65,h-1.7,.29,.17)
   b.wall(random.choice(['poster','poster2','poster3']),A,C,z+.76,h-1.8,1,1,.33)
 ceiling(b,g,h)
def roof_detail(b,u,z,axis,j):
 if u.is_empty:return
 rg=buf(u,-1.0)
 b.surface('rooftex',u.difference(rg),z+.02,5)
 b.rim('stone',rg,z+.015,z+.115,.24)
 if rg.is_empty:return
 # White service spine, planted beds, glazed skylight and an inset roof access.
 x,y,X,Y=rg.bounds
 long=0 if X-x>Y-y else 1
 cx,cy=rg.representative_point().coords[0]
 if long==0:
  p=(x+(X-x)*.26,cy)
  spine=box(x-.4,cy-1.01,X+.4,cy+.41)
  eq=box(X-12,cy-3.05,X-1.5,cy+2.4)
  sw=box(cx-3,cy-2.34,cx+3,cy+2.6)
 else:
  p=(cx,y+(Y-y)*.28)
  spine=box(cx-.67,y-.4,cx+1.08,Y+.4)
  eq=box(cx-3,Y-11,cx+2.8,Y-1.24)
  sw=box(cx-2.8,cy-2.54,cx+2.8,cy+2.81)
 b.surface('walk',spine.intersection(rg),z+.046,3)
 eq=eq.intersection(buf(rg,-.2))
 if eq.area>12:
  b.mass('sill',eq,z+.02,z+.29,'rooftex')
  b.rim('alum',eq,z+.29,z+1.11,.12)
  vents(b,eq,z+.29,3 if long==0 else 1)
 if rg.contains(disc(p,2.7)):
  b.cube('stone',*p,z,4.35,4.07,1.9,'cream')
  b.cube('frame',*p,z+1.89,4.47,4.22,.19,'rooftex')
  b.cube('slate',*p,z+2.08,1.35,1.97,.36)
 if not sw.intersects(eq) and rg.contains(sw):
  b.mass('alum',sw,z+.04,z+.36,'sky')
  for t in (-2,-1,0,1,2):b.cube('alum',cx+t,cy,z+.37,.097,4.94,.13)
 for a,c,l,n in edges(rg):
  if l<10 or l<max(X-x,Y-y)*.43:continue
  for p1,p2 in tiles(a,c,5.8,.26):
   a1=add(p1,n,-.99);a2=add(p2,n,-.99)
   if not rg.contains(strip(a1,a2,.7)) or eq.intersects(strip(a1,a2,.7)):continue
   b.edge('taupe',a1,a2,z+.05,z+.39,.76,top='green')
   for pt,_ in tiles(a1,a2,1.18):
    b.blob(random.choice(['moss','fern','green']),*pt,z+.5,.58,.6,.46)
def wings():
 north1=cell((345,196),(398,196),(415,209),(498,209),(512,218),(512,263),(496,269),(385,269),(345,230))
 north2=cell((544,218),(556,209),(639,209),(655,195),(703,195),(715,205),(715,220),(672,263),(641,269),(559,269),(544,263))
 east1=cell((739,246),(762,246),(774,258),(774,304),(760,319),(760,354),(770,363),(770,385),(697,385),(697,320),(704,281))
 east2=cell((697,403),(760,403),(760,464),(775,479),(775,514),(759,528),(739,528),(697,485))
 for j,(g0,oid,title) in enumerate([(north1,676324984,'天府二街 · 西段'),(north2,676324984,'天府二街 · 东段'),(east1,676324985,'荣华南路 · 北段'),(east2,676324985,'荣华南路 · 南段')]):
  b=Mesh(MALL,title,[oid],'4 storeys • open retail gallery • heights estimated')
  if j in [1,2]:
   sign=1 if j==1 else -1
   cut=Polygon([uv(sign*a,v) for a,v in [(0,3.04),(23.7,3.04),(33,13),(33,34),(0,34)]])
   g0=g0.difference(cut)
  g=rnd(g0,1.58)
  storefront(b,g,.125,F1)
  b.surface('roof',g,.125,reverse=True)
  # The second-floor apron wraps into the central corner plaza.
  deck=awning(b,g,F1,2.23,True)
  mid=buf(g,-1.62)
  storefront(b,mid,F1,F2)
  topdeck=awning(b,mid,F2,2.07,True)
  for a,c,l,n in edges(g):
   if l>13:
    for p,r in tiles(a,c,1.28,.05):
     b.edge('brass',p,lerp(p,r,.125),F1-.65,F1+.24,.103,2.31)
  axis=0 if j<2 else 1
  x,y,X,Y=mid.bounds
  bays=[(x+1.1,x+19),(x+25.4,X-1.25)] if j==0 else [(x+1.1,x+18.5),(x+24,X-.7)] if j==1 else [(y+.9,y+20),(y+25.5,Y-1.0)] if j==2 else [(y+1,y+20.4),(y+26,Y-1.2)]
  caps=[]
  for k,(a,c) in enumerate(bays):
   boundary=box(a,y-.2,c,Y+.2) if axis==0 else box(x-.2,a,X+.2,c)
   u=buf(mid,-1.42).intersection(boundary)
   if k==1 and j==0:u=u.intersection(box(x,y+1.45,X,Y-2.2))
   if k==0 and j==2:u=u.intersection(box(x+1.32,y,X-1.58,Y))
   u=rnd(u,.75)
   port(b,u,F2,F4-(1-k)*2.12,True)
   caps.append(u)
   roof_detail(b,u,F4-(1-k)*2.12,axis,j*2+k)
  a=(bays[0][1]+bays[1][0])/2
  for k in range(3):
   pt=(a,y+8+k*4) if axis==0 else (x+7+k*4.25,a)
   if mid.contains(disc(pt,1.65)):
    b.mass('cedar',disc(pt,1.52),F2,F2+.68,'garden')
    tree(pt,1.4,F2+.68)
  # Intimate dining and art on the outward edge.
  for a,c,l,n in edges(mid):
   if l>14 and (n[1]>.85 if axis==0 else n[0]>.85):
    for p,r in tiles(a,c,4.75):
     seat=add(lerp(p,r,.5),n,.75)
     umbrella(b,seat,F2,1.14)
  for k in range(4):
   p=(x+7+k*4.4,y-.45) if axis==0 else (x+.55,y+9+k*4.1)
   if topdeck.contains(disc(p,.7)) and all(not c.contains(Point(p)) for c in caps):umbrella(b,p,F2,1.03)
  for a,c,l,n in edges(mid):
   if l>12 and (n[1]>.68 if axis==0 else n[0]>.68):
    A=add(lerp(a,c,.19),n,.82);C=add(lerp(a,c,.81),n,.82)
    pergola(b,A,C,F2,2.3)
  # small fixtures help read the stepped slabs at dusk
  for a,c,l,n in edges(g):
   if l>20:
    for p,r in tiles(a,c,14):
     v=add(lerp(p,r,.5),n,1.14)
     lamp((*v,4.69),85,1.35)
 b=Mesh(MALL,'外街 · 玻璃电梯与空廊')
 for u in [5.65,10.85]:
  bridge(b,q(505,243),q(550,243),u,5.7)
  bridge(b,q(727,376),q(727,413),u,5.7)
 for i,j in [(410,190),(619,189),(783,346)]:
  a=q(i,j);side_pylon(b,a,4.35,4.4,21.5)
  c=add(a,(0,-12) if i<700 else (-15,0))
  for z in (F1,F2):bridge(b,a,c,z,3.5)
 for s in [-1,1]:
  escalator(b,q(528+4*s,177),q(528+4*s,209),.17,F1,2.25)
 for i,j in [(362,181),(451,193),(577,194),(680,180)]:
  a=q(i,j)
  for k in range(3):umbrella(b,add(a,(k*3.6,0)),.16,1.44)
def inner():
 b=Mesh(MALL,'内街 · 商业裙楼与连廊')
 podium=cell((304,248),(324,249),(375,297),(643,297),(673,327),(673,495),(733,556),(773,556),(783,569),(783,598),(613,598),(613,545),(637,545),(646,501),(646,337),(623,323),(390,323),(353,487),(254,474))
 # Several inner blocks abut the residential slabs.
 supports=[buf(footprint(i),1.95) for i in (1350838238,1350838240,1350838241)]
 podium=sh.union_all([podium,*supports,zone(380,308,660,366),zone(635,326,659,504),cell((356,344),(398,344),(369,498),(340,498))])
 podium=rnd(podium,1.15)
 storefront(b,podium,.13,F1,True,False)
 awning(b,podium,F1,1.9,True)
 podium2=buf(podium,-1.12)
 storefront(b,podium2,F1,F2,True,False)
 b.mass('taupe',buf(podium2,1.65),F2-.48,F2,'garden')
 # Linear planted terraces lie between the taller buildings and the shopping street.
 for y in [313,340]:
  b.surface('paving',zone(385,y-3,631,y+4),F2+.024,6)
 for j in range(10):
  x=391+22*j
  if j in (1,6,8):continue
  b.mass('cedar',rnd(zone(x,318,x+19,328),1.5),F2,F2+.44,'grass')
  for t in (6,14):tree(q(x+t,323),random.uniform(1.5,2.2),F2+.43)
 for y in range(291,474,24):
  x=319-(y-291)*.195
  b.mass('deck',rnd(zone(x-6,y,x+19,y+12),1.03),F2,F2+.25,'garden')
  tree(q(x+6,y+4),2.22,F2+.28)
  vents(b,zone(x+22,y,x+40,y+14),F2,2)
 for j in range(6):
  p=q(663,362+j*21)
  b.mass('stone',disc(p,1.35),F2,F2+.5,'grass')
  tree(p,1.57,F2+.5)
 rails(b,buf(podium2,1.64),F2,False,thin=True)
 for a,c in [((408,305),(408,257)),((568,302),(568,259)),((660,344),(708,344)),((662,453),(709,453)),((705,560),(744,519)),((339,274),(370,239))]:
  bridge(b,q(*a),q(*c),F1,4.35)
 for a,c in [((419,301),(419,265)),((668,468),(702,468)),((659,321),(702,269))]:
  bridge(b,q(*a),q(*c),F2,4.25)
 kiosk=cell((612,295),(645,295),(674,324),(674,364),(645,364),(611,330))
 k=Mesh(MALL,'转角中庭 · 玻璃展窗',[1350838239])
 port(k,rnd(kiosk,1.1),F2,19.83)
 k.wall('curtain',q(675,325),q(644,294),F2,19.36,1,1)
 roof_detail(k,kiosk,19.83,0,17)
 for x in (434,470,603):pergola(b,q(x,302),q(x+18,302),F2)
 for x in (434,480,565,616):umbrella(b,q(x,291),FLOOR)
 for y in (355,389,421,470):umbrella(b,q(674,y),FLOOR)
 # Timber spiral play court with stainless tubes.
 x,y=q(528,281)
 b.pipe('deck',(x,y,.14),(x,y,.45),5.1,num=36)
 for j in range(36):
  a=j*pi/18;xx=x+2.58*cos(a);yy=y+2.58*sin(a)
  b.pipe('chestnut',(xx,yy,.24),(xx,yy,10.8),.074,num=5)
 for z in [2.7,5.5,8.2,10.8]:b.pipe('cedar',(x,y,z-.24),(x,y,z),2.76,num=28)
 for i in range(3):
  last=None
  for j in range(54):
   t=j/53;a=t*5.6+i*2*pi/3;v=(x+3.63*cos(a),y+3.63*sin(a),10.55-t*9.27)
   if last:b.pipe('inox',last,v,.39,num=8,caps=False)
   last=v
 bridge(b,q(528,260),q(528,307),F2,2.9)
 # Entry from the south.
 escalator(b,q(776,542),q(749,542))
 bridge(b,q(751,512),q(751,564),F1,5)
def west():
 b=Mesh(MALL,'富华北路 · 坡顶商墅',[1350838242])
 for j in range(5):
  y=263+45*j;x=300-(y-246)*.191
  u=q(x,y);t=(.982,-.189);n=(.189,.982)
  def p(x,y):return add(add(u,t,x),n,y)
  g=Polygon([p(-10,-10),p(12,-10),p(12,10),p(-10,10)])
  b.mass('rock',g,.14,10.8,'rooftex',repeat=4)
  for h in [.16,5.45]:
   for a,c,l,normal in edges(g):
    b.wall('retail',lerp(a,c,.09),lerp(a,c,.91),h+.15,h+4.47,1,1,.075)
    b.edge('cedar',a,c,h+4.52,h+4.91,.64,.11)
  b.edge('bronze',p(-13,-6),p(-13,6),4.05,4.36,7)
  P=[p(-11,-11),p(13,-11),p(13,11),p(-11,11)]
  A=(*p(-3,0),14.75);C=(*p(7,0),14.75)
  for k in range(4):
   ridge=[C,A] if k==0 else [C] if k==1 else [A,C] if k==2 else [A]
   b.face('tile',[(*P[k],11),(*P[(k+1)%4],11),*ridge])
   b.beam('slate',(*P[k],11),ridge[-1],.19)
   b.beam('smoke',(*P[k],10.96),(*P[(k+1)%4],10.96),.26,.42)
 b=Mesh(MALL,'西南角 · 低层商铺',[1350838243],'OSM shop=mall • replaces the automatic 99 m estimate')
 g=rnd(footprint(1350838243),.79)
 storefront(b,g,.12,F1);awning(b,g,F1,1.15,True)
 storefront(b,g,F1,F2,False);ceiling(b,g,F2)
 vents(b,g,F2,4)
 for j in range(4):tree(q(236+17*j,603),2.35)
def make():
 wings();inner();west()
