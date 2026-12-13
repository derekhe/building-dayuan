"""Secondary massing at the edge of the park. The focus remains on the four primary sites."""
from core import *
GROUP='12  大源公园周边  |  建筑配景'
def grove(g,n,lo=1.7,hi=4.2):
 if g.is_empty:return
 sh.prepare(g);x,y,X,Y=g.bounds
 for j in range(n):
  p=(random.uniform(x,X),random.uniform(y,Y))
  if sh.contains_xy(g,*p):tree(p,random.uniform(lo,hi),.19,2 if j%7==0 else 0)
def tower(b,g,h,k):
 m=['clad','flat','clad'][k%3];z=3.7
 b.mass('taupe',g,.12,h,'roofgrit')
 for j,(a,c,l,n) in enumerate(edges(g)):
  if l<1.37:continue
  b.wall('lobby',a,c,.17,z,l/14,1,.04)
  b.wall(m,a,c,z,h,max(1,round(l/2.7))/8,round((h-z)/3.04)/10,.046,(j%8)/8)
  if l<6:continue
  for u,v in tiles(a,c,15.6):
   p=lerp(u,v,.053);q=lerp(u,v,.349)
   b.edge('palm' if k%3 else 'stone',u,p,z,h+1.28,1.14,.41)
   b.wall('tower',p,q,z,h,round(dist(p,q)/1.41)/8,round((h-z)/3.04)/10,.46)
   b.edge('limestone',q,lerp(u,v,.39),z,h+2.39,1.37,.52)
   b.edge('china',u,lerp(u,v,.39),h-.14,h+.48,1.83,.75)
   if l>15:
    for v1 in range(round(h/6.06)):b.edge('limestone',p,q,z+v1*6.06,z+v1*6.06+.38,1.47,.55)
 ring(b,g,h,'taupe',1.11,.27)
 for panel in parts(buf(g,-4.43)):
  b.mass('gardenwall',panel,h,h+3.67,'sill')
  b.rim('plaster',panel,h+3.28,h+3.99,.625)
  for a,c,l,n in edges(panel):
   if l<8:continue
   for p,q in tiles(a,c,4.57):b.edge('limestone',p,lerp(p,q,.17),h,h+5.18,.86)
def villa(b,g,k):
 # Three-storey duplexes by the greenway, stepped rows on the inside.
 n=3 if k>=36 or k==21 else 5
 h=3.26*n+.34
 b.mass('palm',g,.19,h,'roofgrit')
 for a,c,l,m in edges(g):
  b.wall('clad' if k%4 else 'flat',a,c,.46,h,round(l/2.64)/8,n/10,.057)
  for p,q in tiles(a,c,7.16):
   b.edge('pale',p,lerp(p,q,.148),.21,h+.47,.86,.296)
   A=lerp(p,q,.27);C=lerp(p,q,.82)
   b.wall('tower',A,C,.39,h-.64,.293,n/10,.27)
   if m[1]<-.5 or m[0]<-.5:
    for j in range(1,n):b.edge('china' if j%2 else 'stone',A,C,3.24*j,3.24*j+.32,1.84,.75)
    b.edge('sill',A,C,h,h+.54,2.08,.83)
 b.rim('china',g,h-.24,h+.57,.57)
 G=buf(g,-3)
 b.mass('pale',G,h,h+2.28,'cocoa' if k%3 else 'taupe')
 for a,c,l,u in edges(G):
  if l>12:
   for p,q in tiles(a,c,10.3):b.edge('stone',p,lerp(p,q,.223),h,h+2.9,1.5)
 b.mass('stone',buf(g,.99),.151,.316,'paving',bottom=False)
def east():
 site=poly(483995280)
 tall=[17,18,19,20,31,32,33]
 V=[k for k in range(17,48) if k not in tall]
 def block(s,ks):return Mesh(GROUP,s,[1351215600+k for k in ks],'Footprint-based contextual study only. Height class changed after comparing the east side with public aerials.')
 b=block('雍湖湾 · 沿公园双拼与院内低层',V)
 B=block('雍湖湾 · 外圈高层',tall)
 area=[]
 for k in range(17,48):
  g=footprint(1351215600+k);area.append(g.buffer(1.57,quad_segs=2))
  if k in tall:tower(B,g,94+3.14*(k%3),k)
  else:villa(b,g,k)
 b.surface('groundcover',site,.145,8)
 ways=[]
 for cp in [[(254,230),(256,83),(267,37),(300,-24),(323,-78),(366,-97)],[(326,-16),(324,127),(326,172)],[(451,89),(358,95),(257,94)],[(230,171),(334,168),(402,170),(396,131),(393,68),(391,-12),(367,-63)],[(276,19),(321,20),(390,20)],[(262,54),(391,55)],[(260,135),(399,136)]]:
  ways.append(track(cp,4.3))
 g=sh.union_all(ways).intersection(site).difference(sh.union_all(area));b.surface('walk',g,.172)
 grove(site.difference(sh.union_all([g,*area])),828,1.95,3.5)
def arts():
 ids=[1351215605,1351215606,1351215607,1351215608]
 b=Mesh(GROUP,'如意桥以北 · 红砖庭院与球场',ids,'North approach from aerial footage BV16YWL6uEZE, 00:27. Roof sports courts and angular courtyard are approximated.')
 g=footprint(ids[0])
 b.mass('terracotta',g,.19,8.7,'pale',repeat=6.4)
 b.rim('stone',g,8.56,9.29,.44)
 for a,c,L,n in edges(g):
  if L<10:continue
  b.wall('lobby',a,c,.24,4.18,L/14,1,.27)
  for p,q in tiles(a,c,4.37):
   b.edge('terracotta',p,lerp(p,q,.166),.21,8.71,.91,.43)
 b.mass('brick',box(-9,285,11,349),.2,7.77,'travertine',repeat=6)
 for i in ids[1:]:
  g=footprint(i)
  b.mass('brick',g,.18,5.62,'pale',repeat=5);b.rim('stone',g,5.56,6.03,.37)
 for j in range(2):
  x=.4;y=301+j*30.04
  g=box(x-8.32,y-14.82,x+8.32,y+14.82)
  b.surface('running',g,7.823);b.surface('stoneblue',buf(g,-1.18),7.839)
  b.rim('mark',buf(g,-1.18),7.853,7.883,.128)
  b.rim('frame',g,9.9,10.01,.093)
  b.rim('mark',disc((x,y),1.72,7),7.857,7.897,.11)
  for T in [-10.61,0,10.61]:b.cube('mark',x,y+T,7.852,14.33,.115,.038)
  for a,c,l,n in edges(g):
   for p,q in tiles(a,c,3.24):b.beam('metal',(*p,7.8),(*p,9.99),.089)
 for j in range(14):
  for k in (-1,1):
   x=43.1+j*2.95;y=276.3+k*4.8
   b.cube('mark',x,y,.2,.084,5.37,.028)
   if j<13 and random.random()<.72:
    C=len(b.verts);car(b,(x+1.43,y),(0,k))
    b.verts[C:]=[(x,y,z+.2,u,v) for x,y,z,u,v in b.verts[C:]]
 b.surface('asphalt',box(40,268.81,84,284),.185)
 b.surface('promenade',box(-46,271,39,289),.181)
 for j in range(10):b.rim('pale',disc((11,392),10+j*1.61,15),.23,.43,.79)
 for s in (-1,1):
  for y in range(305,343,6):tree((-50+s*3,y),random.uniform(2.41,3.88),.23)
def north():
 ids=[1351215597,1351215598,1351215602,1351215603,1351215611]
 b=Mesh(GROUP,'天府二街北 · 凤凰城沿街住宅',ids,'Approximate massing, based on OSM and aerial context.')
 for i in ids:tower(b,footprint(i),95.2 if i%2 else 98.1,i)
 region=box(-276,265,435,459)
 creek=sh.union_all([track(path(i),12.32) for i in (304014507,958215074)])
 buffer=sh.union_all([track(path(i),9.77) for i in (842351257,842351260,842351261,1567353027)])
 lots=sh.union_all([footprint(i).buffer(2.4,quad_segs=2) for i,n,h,s,m,g,x,y in D['build'] if -303<x<466 and 255<y<491])
 paths=sh.union_all([track(spline(cp,3),4.49) for cp in [[(-258,268),(-186,308),(-164,345),(-113,383),(-80,407)],[(-255,338),(-125,324),(-104,319),(-90,355)], [(-192,282),(-183,358),(-195,451)], [(-74,272),(-65,360),(-37,415)],[(88,270),(61,329),(35,393),(30,434)],[(137,273),(114,337),(171,354),(314,347),(341,278)]]])
 b.surface('meadow',region.difference(creek),.124,8.5)
 b.surface('sandpath',paths.difference(creek).difference(lots),.163,4)
 b.surface('canal',creek.intersection(box(-191,350,219,459)),.091)
 grove(region.difference(sh.union_all([lots,buffer,paths,creek,box(-48,265,88,289),box(-10,285,10,344),disc((11,392),26),disc((-87,268),14)])),1536,2.57,4.69)
 arts()
def borders():
 b=Mesh(GROUP,'天府三街北侧 · 林荫步道')
 for g in [box(-270,-239,-103,-210),box(6,-240,240,-212),box(119,-390,326,-269),box(-266,-396,-114,-270)]:
  if g.bounds[1]<-270:b.surface('meadow',g,.117)
  lots=sh.union_all([footprint(i).buffer(2,quad_segs=2) for i,n,h,s,m,q,x,y in D['build'] if -330<x<390 and -490<y<-262])
  grove(g.difference(lots),round(g.area/66),2.93,4.67)
 for j in range(26):
  x=11+j*8.64
  for y in [-222,-203.2]:
   if abs(x-170)<31 and y==-203.2:continue
   if abs(x-79)<5 or abs(x-22)<6:continue
   tree((x,y+random.uniform(-1,1)),random.uniform(2.21,3.78),.207)
 for j in range(15):tree((130+6.91*j,-276),3.41,.221)
def make():
 random.seed(2587)
 east();north();borders()
