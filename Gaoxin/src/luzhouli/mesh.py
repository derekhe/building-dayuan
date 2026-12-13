"""EN metres relative to the NE entry of Luzhouli. Binary mesh hand-off has no executable data."""
from pathlib import Path
from math import *
import numpy as np
from shapely.geometry import Polygon, Point, LineString, box, MultiPolygon
import shapely as sh
from shapely import affinity as af
import random, json
from collections import defaultdict
BASE=Path(__file__).resolve().parents[2]
OUT=BASE/'data/Luzhouli'
TMP=BASE/'work/lz'
OUT.mkdir(exist_ok=True,parents=True)
TMP.mkdir(exist_ok=True,parents=True)
D=json.loads((BASE/'data/blocks.json').read_text('utf8'))
OSM={b[0]:b for b in D['build']}
OX,OY=-631.5,184.8
def local(x,y):return (x-OX,y-OY)
def footprint(i):return Polygon([local(x,y) for x,y in OSM[i][5]])
# The two perpendicular streets fix the origin, metres and orientation of the block.
def q(a,b):return (.532*(a-725),.532*(234-b))
def cell(*points):return Polygon([q(*p) for p in points])
def zone(l,t,r,b):return box(*q(l,b),*q(r,t))
def uv(u,v):return ((v-u)*.707106781187,(v+u)*.707106781187)
def gate(x,y,z):return (*uv(x,y),z)
def uvbox(a,b,c,d):return Polygon([uv(a,b),uv(c,b),uv(c,d),uv(a,d)])
def rnd(g,r=.7):return g.buffer(-r,join_style=2).buffer(r,quad_segs=3)
def buf(g,r):return g.buffer(r,quad_segs=2,join_style=2,mitre_limit=2)
def disc(p,r,k=6):return Point(p).buffer(r,quad_segs=k)
def parts(g):
 if g.is_empty:return
 if g.geom_type=='Polygon':
  if g.area>.00001:yield sh.orient_polygons(g)
 elif hasattr(g,'geoms'):
  for p in g.geoms:yield from parts(p)
def edges(g):
 for p in parts(g):
  for ring in (p.exterior,*p.interiors):
   v=list(ring.coords)
   for a,b in zip(v,v[1:]):
    l=dist(a,b)
    if l>.0001:yield a,b,l,((b[1]-a[1])/l,(a[0]-b[0])/l)
def add(a,b,f=1):return tuple(x+f*y for x,y in zip(a,b))
def lerp(a,b,f):return tuple(x+(y-x)*f for x,y in zip(a,b))
def strip(a,b,w,off=0):
 l=dist(a,b);n=((b[1]-a[1])/l,(a[0]-b[0])/l)
 return Polygon([add(a,n,off-w/2),add(a,n,off+w/2),add(b,n,off+w/2),add(b,n,off-w/2)])
def tiles(a,b,length,space=0):
 n=max(1,round(dist(a,b)/length));s=min(space/dist(a,b)*.5,.4/n)
 for j in range(n):yield lerp(a,b,j/n+s),lerp(a,b,(j+1)/n-s)
# Separate assets, control surfaces, and presentation objects for simulator use.
MALL='01  鹭洲里  |  街区与退台'
FAC='02  东北入口  |  绿墙与连桥'
HOME='03  鹭洲国际  |  住宅与内园'
NEAR='04  周边  |  伊藤 · 世豪 · 朗诗'
SITE='05  预览  |  广场 · 街道 · 绿化'
EXTRA='06  预览  |  车辆 · 路灯'
units=[]
tree_data=[]
lights=[]
removed=set()
random.seed(84)
class Mesh:
 def __init__(self,group,name,ids=(),desc=''):
  self.group=group;self.name=name;self.ids=list(ids);self.desc=desc
  removed.update(ids)
  self.verts=[];self.mats=[];self.counts=[];self.slots={}
  units.append(self)
 def face(self,m,p,t=None):
  if len(p)<3:return
  self.mats.append(self.slots.setdefault(m,len(self.slots)))
  self.counts.append(len(p))
  if t is None:t=[(x/5,y/5) for x,y,z in p]
  self.verts.extend((*v,*st) for v,st in zip(p,t))
 def wall(self,m,a,b,z,h,repeat=1,t=1,off=0,start=0,voff=0):
  if off:
   l=dist(a,b);n=((b[1]-a[1])/l,(a[0]-b[0])/l);a=add(a,n,off);b=add(b,n,off)
  self.face(m,[(*a,z),(*b,z),(*b,h),(*a,h)],[(start,voff),(start+repeat,voff),(start+repeat,voff+t),(start,voff+t)])
 def surface(self,m,g,z,scale=6,reverse=False):
  for p in parts(g):
   if p.interiors:
    for tri in sh.constrained_delaunay_triangles(p).geoms:self.surface(m,tri,z,scale,reverse)
    continue
   pts=list(p.exterior.coords)[:-1]
   if reverse:pts.reverse()
   self.face(m,[(x,y,z) for x,y in pts],[(x/scale,y/scale) for x,y in pts])
 def shell(self,m,g,z,h,repeat=None,v=1):
  for a,b,l,n in edges(g):self.wall(m,a,b,z,h,l/repeat if repeat else 1,v)
 def mass(self,m,g,z,h,top=None,bottom=True,scale=6,repeat=None):
  if g.is_empty or h<=z:return
  self.shell(m,g,z,h,repeat)
  self.surface(top or m,g,h,scale)
  if bottom:self.surface(m,g,z,scale,True)
 def cube(self,m,x,y,z,w,d,h,top=None):
  A=x-w/2;B=x+w/2;C=y-d/2;E=y+d/2
  self.prism(m,[(A,C),(B,C),(B,E),(A,E)],z,z+h,top)
 def prism(self,m,P,z,h,top=None):
  self.face(top or m,[(*p,h) for p in P])
  self.face(m,[(*p,z) for p in reversed(P)])
  for a,b in zip(P,P[1:]+P[:1]):self.wall(m,a,b,z,h)
 def edge(self,m,a,b,z,h,w,off=0,top=None):
  l=dist(a,b)
  if l<1e-4:return
  n=((b[1]-a[1])/l,(a[0]-b[0])/l)
  self.prism(m,[add(a,n,off+w/2),add(b,n,off+w/2),add(b,n,off-w/2),add(a,n,off-w/2)],z,h,top)
 def line(self,m,P,z,h,w,closed=False):
  for a,b in zip(P,P[1:]+(P[:1] if closed else [])):self.edge(m,a,b,z,h,w)
 def rim(self,m,g,z,h,w,off=0):
  for a,b,l,n in edges(g):self.edge(m,a,b,z,h,w,off)
 def beam(self,m,a,b,w,d=None):
  # Rectangular tube with its wide axis horizontal.
  x,y,z=(v-u for u,v in zip(a,b));l=hypot(x,y);L=hypot(l,z)
  if L<1.e-5:return
  t=(-y/l,x/l,0) if l>1.e-7 else (1,0,0)
  r=(-x*z/(l*L),-y*z/(l*L),l/L) if l>1.e-7 else (0,1 if z>0 else -1,0)
  def end(p):return [add(add(p,t,w*j/2),r,(d or w)*k/2) for j,k in [(-1,-1),(1,-1),(1,1),(-1,1)]]
  A=end(a);B=end(b)
  self.face(m,A[::-1]);self.face(m,B)
  for i in range(4):self.face(m,[A[i-1],A[i],B[i],B[i-1]])
 def pipe(self,m,a,b,r,R=None,num=8,caps=True):
  x,y,z=(v-u for u,v in zip(a,b));l=hypot(x,y);L=hypot(l,z)
  if L<1.e-5:return
  t=(-y/l,x/l,0) if l>1.e-7 else (1,0,0)
  v=(-x*z/(l*L),-y*z/(l*L),l/L) if l>1.e-7 else (0,1 if z>0 else -1,0)
  def ring(p,r):return [add(add(p,t,r*cos(2*pi*i/num)),v,r*sin(2*pi*i/num)) for i in range(num)]
  A=ring(a,r);B=ring(b,r if R is None else R)
  if caps:self.face(m,A[::-1]);self.face(m,B)
  for i in range(num):self.face(m,[A[i-1],A[i],B[i],B[i-1]])
 def blob(self,m,x,y,z,rx,ry,rz,n=6):
  P=[(x+rx*cos(2*pi*k/n),y+ry*sin(2*pi*k/n),z) for k in range(n)]
  for i in range(n):
   self.face(m,[P[i-1],P[i],(x+.15*rx,y,z+rz)])
   self.face(m,[P[i],P[i-1],(x,y,z-rz)])
 def dump(self,j):
  v=np.array(self.verts,'f')
  assert len(v)==sum(self.counts) and v.shape[1]==5 and np.isfinite(v).all(),self.name
  cc=np.array(self.counts,'i');ix=np.cumsum(cc,dtype='i')-cc
  # Stable vertex weld, preserving per-corner UV on material seams.
  pos,inv=np.unique(v[:,:3].round(4),axis=0,return_inverse=True)
  inv=inv.reshape(-1).astype('i')
  ok=inv!=np.roll(inv,-1)
  ok[ix+cc-1]=inv[ix+cc-1]!=inv[ix]
  keep=np.add.reduceat(ok.astype('i'),ix)==cc
  # Remove matching internal caps where two collinear beams or piers meet.
  seen={}
  for i,(start,n) in enumerate(zip(ix,cc)):
   if not keep[i]:continue
   key=tuple(sorted(inv[start:start+n]))
   if len(set(key))<n:keep[i]=False
   elif key in seen:
    keep[seen[key]]=False
    keep[i]=False
   else:seen[key]=i
  valid=keep.repeat(cc)
  m=np.asarray(self.mats,'i')[keep];cc=cc[keep]
  path='lz_%03d.npz'%j
  np.savez(TMP/path,pos=pos,idx=inv[valid],tex=v[valid,3:],mat=m,counts=cc)
  self.verts.clear();self.mats.clear();self.counts.clear()
  return dict(file=path,name=self.name,group=self.group,osm=self.ids,notes=self.desc,materials=list(self.slots),tri=int((cc-2).sum()),verts=len(pos),bounds=[pos.min(0).tolist(),pos.max(0).tolist()])
def tree(p,rad=3,z=.14,kind=0):
 tree_data.append([*p,z,rad,kind,random.randrange(8)])
def lamp(p,energy,size=1,color=(1,.59,.25)):lights.append([list(p),energy,size,list(color)])
def export():
 from pyproj import Transformer
 tr=Transformer.from_crs('+proj=aeqd +lat_0=30.57 +lon_0=103.95 +datum=WGS84 +units=m',4326,always_xy=True)
 lon,lat=tr.transform(D['origin'][0]+OX,D['origin'][1]+OY)
 info=dict(lon=lon,lat=lat,offset=[OX,OY],replace=sorted(removed),trees=tree_data,lights=lights,items=[])
 for j,u in enumerate(units):
  if u.counts:info['items'].append(u.dump(j))
 (TMP/'layout.json').write_text(json.dumps(info,ensure_ascii=False),'utf8')
 print('Origin',lon,lat,'Replaced',len(removed),'Meshes',len(info['items']),'Trees',len(tree_data),'Lights',len(lights))
 for k in (MALL,FAC,HOME,NEAR,SITE,EXTRA):print(k,sum(u['tri'] for u in info['items'] if u['group']==k))
