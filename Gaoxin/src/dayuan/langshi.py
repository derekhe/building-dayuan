"""Reconstruct the courtyard, point towers and composite slab buildings of Langshi Xihuafu."""
from core import *
from gable import endwall
def long_wall(b,a,c,n,z,floor,nfloor,style,mark,front):
 l=dist(a,c);eave=z+nfloor*floor
 def P(t,out=0):return add(lerp(a,c,t),n,out)
 def strip_at(m,u,v,depth,off,low=z,high=eave):
  b.edge(m,P(u),P(v),low,high,depth,off)
 if l<3.32:
  b.wall('alabaster',a,c,z,eave,1,nfloor/10)
  return
 if l<7.72:
  b.wall('travertine',a,c,z,eave,l/4,nfloor/2)
  if l>4.85:
   b.wall('langpane',P(.38),P(.64),z,eave,.083333,nfloor/12,.044,(mark%6)/12)
   for t in (.34,.661):strip_at('blades',t,t+.032,.3,.144)
  return
 lit='langpane' if style!='office' else 'refglass'
 b.wall(lit,a,c,z,eave,max(2,round(l/2.85))/12,nfloor/12,0,(mark%9)/12)
 w=min(1.12,l*.115)
 # Off-white full-height piers and narrow champagne-coloured reveals.
 for t,s in [(0,1),(1,-1)]:
  strip_at('travertine',t,t+s*w/l,.64,.17,z,eave+1.45 if front else eave+.39)
  strip_at('stoneblue',t+s*w/l,t+s*(w+.2)/l,.52,.15)
 if not front and l<15.8:
  strip_at('china',.18,.54,.34,.14)
  for j in range(3):
   u=.22+.083*j
   strip_at('alabaster' if j==0 else 'fins',u,u+.047,.31,.37)
  for j in range(1,nfloor,3):
   strip_at('plaster',.2,.51,.51,.39,z+j*floor,z+j*floor+.19)
  return
 columns=max(1,round(l/6.7))
 for j in range(1,columns):
  t=j/columns
  strip_at('sill',t-.16/l,t+.16/l,.29,.17)
 for k in range(nfloor):
  lo=z+k*floor;hi=lo+floor
  # The windward balconies alternate in depth, with a projecting continuous white return.
  depth=(1.29 if style=='point' else .84) if front else .39
  if style=='office':depth=.32
  if (k//4+mark)%2==0:depth*=.88
  b.edge('smoke',P(.022),P(.978),lo+.01,lo+.21,depth,.49*depth)
  b.edge('blades' if k%3 or style=='point' else 'alabaster',P(-.008),P(1.008),lo+.065,lo+.38 if front else lo+.29,.235,depth)
  if front and style!='office':
   b.wall('greyglass',P(w/l,depth-.04),P(1-w/l,depth-.04),lo+.375,lo+1.05,l/12)
   b.edge('alum',P(w/l),P(1-w/l),lo+1.05,lo+1.123,.095,depth)
   for j in range(1,columns):
    p=P(j/columns,depth)
    b.beam('frame',(*p,lo+.335),(*p,lo+1.07),.063)
  if style=='point' and front:
   # Moving shutters and fixed narrow louvres beside the window wall.
   u=.085 if (k//6+mark)%2==0 else .748
   if l>11:
    b.wall('fins',P(u),P(u+.158),lo+1.13,hi-.13,1,1,depth-.21)
    for j in range(5):
     b.edge('alabaster',P(u),P(u+.158),lo+1.20+j*.35,lo+1.33+j*.35,.14,depth-.075)
  elif style!='point' and k%3==0 and l>12:
   u=.09+.50*((k//3+mark)%2)
   b.edge('china',P(u),P(u+.32),lo+.34,lo+.71,.27,depth)
 if front:
  # The white vertical blade rises above the mechanical crown.
  v=.106 if mark%2 else .894
  b.edge('ivory',P(v-.28/l),P(v+.28/l),z-.17,eave+2.56,1.76,.77)
  if style=='point':
   t=1-v
   b.edge('sill',P(t-.18/l),P(t+.18/l),z,eave+1.04,1.33,.54)
  elif style=='slab':
   for t in (.27,.73):
    strip_at('limestone',t-.39/l,t+.39/l,1.4,.46,z,eave+1.92)
  b.edge('frame',a,c,eave+.02,eave+.8,1.19,.49)
  b.edge('blades',a,c,eave+.75,eave+1.11,1.46,.58)
  b.edge('ltgold',a,c,eave+.92,eave+1.02,.107,1.35)
def tower(i,g,name,nfloor,style='point',phase=0):
 z=4.45 if style!='office' else 10.32
 floor=3.035 if style!='office' else 3.48
 m=nfloor-(1 if style!='office' else 2)
 top=z+m*floor
 b=Mesh(LANG,'熙华府 · '+name,[i],f'{nfloor} storeys modelled, local floor count inferred from project range. Not a surveyed floor count.')
 G=sh.orient_polygons(g.simplify(.125))
 x,y,X,Y=G.bounds
 # Recessed lobby, clear colonnade and stone fin walls at ground level.
 if style!='office':
  core=buf(G,-2.07)
  if core.is_empty:core=buf(G,-1.25)
  b.mass('lobby',core,.17,z,repeat=13)
  b.mass('granite',buf(G,1.25),.16,.34,'promenade',bottom=False)
  for a,c,l,n in edges(buf(G,-.57)):
   for p,r in tiles(a,c,6.74):
    b.cube('alabaster',*p,.31,.56,.62,z-.3)
    b.cube('stoneblue',*p,.31,.67,.71,.49)
   if l>13:
    b.edge('glowbar',a,c,z-.37,z-.311,.11,.23)
 else:
  P=buf(G,3.6)
  b.mass('retail',P,.17,5.45,repeat=13)
  b.mass('highglass',buf(P,-.5),5.45,z,repeat=14)
  for v in (5.19,9.95):
   b.rim('alum',P,v,v+.3,1.05)
   b.rim('led',P,v+.08,v+.15,.12,.55)
 b.mass('stoneblue',buf(G,.24),z-.31,z,'frame')
 for j,(a,c,l,n) in enumerate(edges(G)):
  front=l>11.2 and (n[1]<.36 or l>18)
  if 1350838247<=i<=1350838251 and j in ((1,3,5) if i==1350838251 else (4,6)):
   endwall(b,a,c,n,z,floor,m,j,i==1350838251 and j==3)
  else:
   long_wall(b,a,c,n,z,floor,m,style,j+phase,front)
   if style!='office' and l>15.9:
    for u in ([.14,.686] if l>24 else [.62]):
     b.edge('limestone',lerp(a,c,u),lerp(a,c,u+2.02/l),z,top+2.12,1.71,.72)
     b.edge('palm',lerp(a,c,u+.07/l),lerp(a,c,u+.39/l),z,top+2.21,.29,1.62)
 b.mass('alabaster',buf(G,.5),top-.23,top+.19,'roofgrit')
 ring(b,buf(G,.29),top+.19,'plaster',.6,.23)
 # Satellite plant follows each elongated segment, never a centred box in the courtyard.
 cx,cy=G.representative_point().coords[0]
 r=G.minimum_rotated_rectangle
 a,c,l,n=max(edges(r),key=lambda t:t[2])
 angle=degrees(atan2(c[1]-a[1],c[0]-a[0]))
 dim=min(17.4,l*.58)
 upper=af.rotate(box(cx-dim/2,cy-3.72,cx+dim/2,cy+3.72),angle,origin=(cx,cy)).intersection(buf(G,-.66))
 if upper.area<21:upper=buf(G,-2.15)
 if not upper.is_empty:
  b.mass('sill',upper,top+.19,top+3.45,'plaster')
  for a,c,ll,n in edges(upper):
   if ll>5.5:
    A=lerp(a,c,.08);B=lerp(a,c,.92)
    b.wall('shadowed',A,B,top+.69,top+2.94,1,1,.047)
    for h in range(7):b.edge('fins',A,B,top+.77+.3*h,top+.90+.3*h,.14,.11)
  ring(b,upper,top+3.45,'china',.23,.18)
  px,py=upper.representative_point().coords[0]
  roof_plant(b,px,py,top+3.45,1)
  b.pipe('alum',(px+1,py+1,top+3.46),(px+1,py+1,top+6.3),.06,num=6)
  b.pipe('taillight',(px+1,py+1,top+6.3),(px+1,py+1,top+6.54),.115,num=6)
 return G
def buildings():
 gs=[]
 # The four long multipart outlines are split along the junctions of the slabs.
 for j,(num,height) in enumerate([(250,32),(249,32),(247,31),(248,30),(251,32),(254,33),(253,32),(252,30),(246,19)]):
  i=1350838000+num
  g=footprint(i)
  gs.append(tower(i,g,'天府二街 '+str(j+1) if j<5 else '富华北路 '+str(j-4) if j<8 else '花园内侧',height,'point',j))
 for i,axis,cut,ns in [(1350838255,0,-787,(31,30)),(1350838256,1,421,(31,29)),(1350838258,0,-673,(27,26)),(1350838259,0,-652,(27,28))]:
  g=footprint(i)
  mask=box(-1010,212,cut,550) if axis==0 else box(-993,220,-541,cut)
  for j,G in enumerate([g.intersection(mask),g.difference(mask)]):
   h=max(parts(G),key=lambda p:p.area)
   gs.append(tower(i,h,'北区 '+str(i)[-3:]+('A' if j==0 else 'B'),ns[j],'slab',j))
 gs.append(tower(1350838257,footprint(1350838257),'荣华北路商业与公寓',25,'office'))
 return gs
def gardens(gs):
 b=Mesh(GARDEN,'林下花园 · 水庭与休憩廊')
 site=buf(poly(1274342739),-.48)
 b.surface('meadow',site,.127,17)
 area=buf(site,-3.15)
 b.surface('walk',site.difference(area),.15,5)
 zone=sh.union_all(gs);blocked=buf(zone,2.2)
 paths=[];ponds=[]
 for index,(x,y,w,d) in enumerate([(-754,339,43,18),(-693,344,44,17),(-757,400,24,26)]):
  path=Polygon(oval((x,y),w,d,52));paths.append(path.difference(buf(path,-3.05)))
  water=af.rotate(rnd(box(x-17,y-4.4,x+13.6,y+5.47),3.2),[9,-12,38][index])
  water=water.difference(blocked)
  ponds.append(water)
  b.mass('granite',buf(water,1.64),.14,.34,'travertine',False)
  b.surface('waterglass',water,.365,5)
  b.rim('limestone',water,.33,.52,.3)
  b.edge('bamboo',(x-4,y-9),(x-2,y+10),.42,.66,2.5)
  for j in [-1,1]:
   p=x+j*7.82,y+1.03
   if water.contains(Point(p)):
    b.pipe('ltgold',(*p,.34),(*p,1.11),.075,.027,num=6)
    lamp((*p,1.56),54,1.13)
 for P in [[(-836,305),(-753,314),(-691,321),(-608,316),(-594,356)], [(-776,277),(-779,326),(-787,372),(-747,436),(-736,486)], [(-654,277),(-672,345),(-704,393),(-718,458)], [(-816,358),(-761,368),(-715,357),(-620,365)], [(-792,466),(-776,425),(-752,377),(-713,337)], [(-761,383),(-675,424),(-618,426)]]:
  paths.append(track(spline(P,2),3.22))
 P=sh.union_all(paths).intersection(site).difference(blocked)
 b.surface('promenade',P,.21,6)
 for x,y in [(-746,355),(-679,332),(-771,409)]:
  pergola(b,(x-7,y),(x+7,y),.22,3.75)
  for t in (-5,0,5):b.cube('bamboo',x+t,y,.22,3.8,.61,.55)
 ground=area.difference(sh.union_all((P.buffer(.55),blocked,*(g.buffer(1.6) for g in ponds))))
 sh.prepare(ground)
 rng=random.Random(834)
 for _ in range(1420):
  p=(rng.uniform(-857,-548),rng.uniform(255,483))
  if not ground.contains(Point(p)):continue
  r=rng.uniform(1.83,4.31)
  tree(p,r,.14)
  if rng.random()<.5:b.blob(random.choice(['bush','juniper','fern']),*p,.42,1.47,1.22,1.05)
 # Garden boundary and gates.
 for a,c,l,n in edges(area):
  if l<15:continue
  if n[1]<-.82 or n[0]<-.82:
   b.edge('granite',a,c,.162,.68,.44)
   b.edge('rail',a,c,2.04,2.12,.128)
   for p,q1 in tiles(a,c,.68):b.beam('rail',(*p,.56),(*p,2.1),.065)
   for p,q1 in tiles(a,c,10.5):b.cube('travertine',*p,.2,.54,.53,2.07,'ltgold')
 for k,(x,y) in enumerate([(-732,479),(-771,266)]):
  b.cube('granite',x,y,.16,38,11,.32,'paving')
  for t in [-1,1]:
   b.cube('limestone',x+t*11,y,.4,5.4,7.84,4.71)
   b.cube('glaze',x+t*11,y,.94,5.61,7.92,2.96)
   b.cube('shadowed',x+t*14,y,.42,1.8,8.43,5.2)
  b.cube('alabaster',x,y,5.06,34,9.52,.94,'roofgrit')
  b.cube('glowbar',x,y,5.43,34.13,9.66,.073)
  for t in [-5,5]:
   b.cube('frame',x+t,y,.4,.38,7.68,4.83)
   lamp((x+t,y,4.43),151,1.52)
  sign(b,'whitehot','朗诗熙华府',(x+8,y+4.82),(x-8,y+4.82),5.51,.8,.12)
  sign(b,'whitehot','朗诗熙华府',(x-8,y-4.82),(x+8,y-4.82),5.51,.8,.12)
 for j in range(14):
  site_lamp(b,-835+j*18.2,263.5,.17,3.38,j%3==0)
def make():
 random.seed(517)
 gs=buildings()
 gardens(gs)
 return gs
