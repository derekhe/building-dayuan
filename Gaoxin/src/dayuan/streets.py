"""Tianfu 2nd and 3rd St. Preview surfaces are grouped separately."""
from core import *
def make():
 b=Mesh(ROADS,'天府二街、天府三街 · 车行与人行道')
 v=Mesh(ROADS,'大源 · 车流与路灯')
 cars=Mesh(ROADS,'大源 · 车辆')
 for north in (True,False):
  if north:
   cp=[(-187,252.16),(-132,250.12),(-82,249.63),(0,250.6),(196,255.45),(398,257.89)]
   width=12.61;num=3;junctions=[339]
   tr=[(-186,15.7),(-125,12.62)]
  else:
   cp=[(-532,-262.4),(-319,-260.7),(-245,-256.48),(-90,-255.61),(327,-253.57),(415,-253.08)]
   width=10.62;num=3;junctions=[-297,318]
  L=LineString(spline(cp,8))
  road=L.buffer(width,cap_style=2,quad_segs=3)
  if north:road=road.union(Polygon([(-187,236.36),(-115,237.5),(-115,262.63),(-187,267.97)]))
  def clear(x):return any(abs(x-i)<(28 if i==-297 else 15) for i in junctions)
  b.surface('walk',road.buffer(5,quad_segs=2),.124,4.56)
  b.surface('asphalt',road,.184,10.7)
  for J in junctions:
   sj=L.interpolate(L.project(Point((J,cp[2][1]))))
   x,y=sj.coords[0]
   w=19.63 if J==-297 else 10.13
   b.surface('asphalt',box(x-w,y-width-5,x+w,y+width+5),.187)
   for side in [-1,1]:
    for k in range(int(2*width-2)):
     b.cube('mark',x+side*(w+3.3),y-width+1.45+k,.201,4.91,.449,.014)
    b.cube('mark',x+side*(w+6.3),y-side*width*.5,.197,.269,width-.7,.016)
  for seg in sh.get_parts(L.difference(sh.union_all([box(x-(28 if x==-297 else 18),-550,x+(28 if x==-297 else 18),480) for x in junctions]))):
   med=seg.buffer(1.13,quad_segs=3)
   b.mass('curb',med,.189,.427,'groundcover')
   for d in np.arange(2,seg.length,4.4):
    x,y=seg.interpolate(d).coords[0]
    b.blob('green',x,y,.591,1.77,1.09,.69,6)
    if d%9<4:b.blob('fern',x+.9,y,.712,1.1,.88,.56,5)
   for side in (-1,1):
    for k in (1,2):markings(b,list(seg.offset_curve((1.19+(width-1.19)*k/num)*side).coords),.201,7.98)
    for d,m,w in [(1.38,'yellow',.16),(width-.39,'mark',.16)]:
     b.surface(m,seg.offset_curve(d*side).buffer(w*.5,quad_segs=2),.204)
    b.mass('curb',seg.offset_curve(width*side).buffer(.123,quad_segs=2),.173,.336)
    for s in np.arange(7,seg.length-5,8.6):
     p=seg.interpolate(s).coords[0];x,y=p
     if -113<x<-42:continue
     if north and side==1 and x< -112:continue
     p=(x,y+side*(width+2.75))
     tree(p,random.uniform(2.34,3.2),.177,0)
     if int(s/8.6)%4==1:
      q=(x+4.15,y+(width+.78)*side);streetlight(v,q,(0,-side))
      lamp((q[0],q[1]-2.77*side,9.88),452,1.75,(1,.768,.528))
  for side in [-1,1]:
   for k in range(num):
    d=(width-1.16)/num*(k+.5)+1.16
    s=random.uniform(2,27)
    while s<L.length-4:
     x,y=L.interpolate(s).coords[0]
     if not clear(x):
      t=lerp(L.interpolate(max(s-2,0)).coords[0],L.interpolate(s+2).coords[0],.5)
      dy=(L.interpolate(s+2).y-L.interpolate(s-2).y)/4
      car(cars,(x,y-side*d),(side*cos(dy),side*sin(dy)))
     s+=random.uniform(15,65) if k<2 else random.uniform(21,74)
 # Supplemental street canopy at the park side of Jiannan Avenue.
 for y in range(-222,222,9):
  tree((-273+random.uniform(-1.1,1.1),y),random.uniform(3.21,4.36),.17)
  if y%27<8:streetlight(v,(-275,y+4),(-1,0))
 cars.verts=[(x,y,z+.194,u,t) for x,y,z,u,t in cars.verts]
