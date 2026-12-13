"""Dayuan district 03. East, north, elevation in metres from the same origin as the city draft."""
import sys
from pathlib import Path
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent/'luzhouli'))
import mesh
mesh.OX=mesh.OY=0
mesh.OUT=mesh.BASE/'data/Dayuan'
mesh.TMP=mesh.BASE/'work/dy'
mesh.TMP.mkdir(exist_ok=True,parents=True)
from mesh import *
from entry import text
from retail import pergola,umbrella,vents,rails,escalator
from district import streetlight,car,markings
from scipy.interpolate import CubicSpline
RAW={int(i):t for i,t in json.loads((OUT/'osm.json').read_text('utf8')).items()}
LANG='01  朗诗熙华府  |  楼栋'
GARDEN='02  朗诗熙华府  |  庭院与架空层'
SH='03  世豪广场  |  商场与写字楼'
IY='04  伊藤洋华堂  |  高新店'
PL='05  商圈  |  外街、广场与连廊'
PARK='06  大源中央公园  |  湖岸与栈桥'
FIELD='07  大源中央公园  |  源野与配套'
LINK='08  公园绿道  |  如意桥与南桥'
CHILD='09  天府三街  |  四川省妇女儿童中心'
ROADS='10  预览  |  路网与街景'
PRE='11  预览  |  树木与光环境'
def path(i):return RAW[i][1]
def poly(i):return sh.orient_polygons(Polygon(path(i)).buffer(0))
def sign(b,mat,word,a,c,z,h,depth=.09,off=.09):
 l=dist(a,c);d=((c[0]-a[0])/l,(c[1]-a[1])/l);n=(d[1],-d[0]);p=add(lerp(a,c,.5),n,off)
 text(b,mat,word,lambda u,v,t:(*add(add(p,d,u),n,t),z+v),h,depth)
def oval(p,w,h,n=48,phase=0):
 return [(p[0]+w*cos(phase+i*2*pi/n),p[1]+h*sin(phase+i*2*pi/n)) for i in range(n)]
def spline(pts,step=1,cyclic=False):
 pp=np.asarray(pts,float)
 d=np.linalg.norm(np.diff(pp,axis=0),axis=1)
 pp=pp[np.r_[True,d>.001]]
 if cyclic and dist(pp[-1],pp[0])>.001:pp=np.vstack((pp,pp[0]))
 s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(pp,axis=0),axis=1))]
 f=CubicSpline(s,pp,bc_type='periodic' if cyclic else 'natural')
 return [tuple(a) for a in f(np.linspace(0,s[-1],max(round(s[-1]/step),3)))]
def track(pts,width,r=1):
 return LineString(pts).buffer(width/2,cap_style=r,quad_segs=3,join_style=1)
def ring(b,g,z,mat='plaster',height=.59,w=.165):
 b.rim(mat,g,z,z+height,w)
 b.rim('ivory',g,z+height,z+height+.08,w+.045)
def wallband(b,g,z,w=.6,d=.13,mat='plaster',off=.04):
 h=buf(g,off)
 b.shell(mat,h,z,z+w)
 b.surface(mat,h.difference(buf(h,-d)),z+w,5)
def site_lamp(b,x,y,z=.12,h=4.4,lit=True):
 b.pipe('rail',(x,y,z),(x,y,z+h),.086,.049,6)
 b.pipe('halo',(x,y,z+h),(x,y,z+h+.43),.135,.154,8)
 b.pipe('frame',(x,y,z+h+.43),(x,y,z+h+.48),.193,num=8)
 if lit:lamp((x,y,z+h+.3),101,1.3,(1,.72,.43))
def screen(b,a,c,z,h,k='poster',depth=.21):
 b.edge('smoke',a,c,z,h,.36,depth)
 b.wall(k,lerp(a,c,.016),lerp(c,a,.016),z+.18,h-.18,1,1,depth+.192)
 b.edge('alum',a,c,h-.05,h+.095,.39,depth)
def planters(b,g,z=.18,count=0):
 b.mass('stone',g,z,z+.38,'garden')
 b.rim('plaster',g,z+.33,z+.46,.22)
 for j in range(count):
  x,y,X,Y=g.bounds
  p=(random.uniform(x,X),random.uniform(y,Y))
  if g.contains(Point(p)):tree(p,random.uniform(1.4,2.55),z+.4,1)
def dot(p,d):return p[0]*d[0]+p[1]*d[1]
def valid(a):return a if a.is_valid else sh.make_valid(a)
def closest_point(g,p):return g.interpolate(g.project(Point(p))).coords[0]
def led(b,a,c,z,w=.1,d=.08):
 b.edge('led',a,c,z,z+w,d)
def curved_wall(b,P,z,h,m,unit=2.2,out=.05,cap=False):
 for j,(a,c) in enumerate(zip(P,P[1:])):
  b.wall(m,a,c,z,h,dist(a,c)/14,max(1,round((h-z)/5)),out,(j%8)*.125)
  for p,q in tiles(a,c,unit):
   b.beam('metal',(*p,z),(*p,h),.135,.16)
 if cap:b.line('alum',P,h,h+.14,.2)
def roof_plant(b,x,y,z,n=4,axis=0):
 w=.9+n*2.28
 def P(u,v):return (x+u,y+v) if not axis else (x-v,y+u)
 def cub(m,u,v,Z,X,Y,H,top=None):
  b.cube(m,*P(u,v),z+Z,*((X,Y) if not axis else (Y,X)),H,top)
 cub('cool',0,0,0,w,3.5,.3,'sill')
 for t in (-1,1):
  cub('frame',0,t*1.69,.3,w,.1,1.45)
  for j in range(4):cub('sill',0,t*1.756,.62+.29*j,w,.08,.09)
 for j in range(n):
  u=(j-(n-1)/2)*2.28
  cub('sill',u,0,.3,2.04,2.86,1.69,'alum')
  a=P(u,0)
  b.pipe('smoke',(*a,z+1.99),(*a,z+2.12),.895,num=14)
  b.pipe('cool',(*a,z+2.12),(*a,z+2.23),.19,num=7)
  for i in range(5):
   t=i*2*pi/5+.38*j
   b.beam('metal',(*a,z+2.15),(*add(a,(cos(t),sin(t)),.81),z+2.15),.16,.03)
def brush(b,P,z,count=1.6,w=.58):
 for a,c in zip(P,P[1:]):
  if dist(a,c)<.1:continue
  for p,q1 in tiles(a,c,count):
   t=lerp(p,q1,.5)
   b.blob(random.choice(['juniper','green','moss','fern']),*t,z+.02,w,w,random.uniform(.34,.65),6)
def walkway(b,P,z,width=2.6,mat='paving'):
 b.surface(mat,track(P,width),z)
def info():
 from collections import Counter
 p=TMP/'layout.json';data=json.loads(p.read_text('utf8'))
 for k in sorted(set(d['group'] for d in data['items'])):
  arr=[d for d in data['items'] if d['group']==k]
  print(k,len(arr),'objects,',sum(d['tri'] for d in arr),'triangles')
 print('Trees',len(tree_data),'Lighting',len(lights))
 assert set(removed).issubset(set(OSM))
 data['replace']=sorted(removed)
 p.write_text(json.dumps(data,ensure_ascii=False,separators=(',',':')),'utf8')
 (OUT/'index.json').write_text(json.dumps({k:v for k,v in data.items() if k not in ('lights','trees')},ensure_ascii=False,indent=1),'utf8')
