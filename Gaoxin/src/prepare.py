"""Run from ZUUU after extract.py. Coordinate system matches ZUUU.blend via a root transform."""
from pathlib import Path
import math,random,json,re,collections
from pyproj import Transformer
from PIL import Image,ImageDraw
import shapely as sh
import numpy as np
root=Path(__file__).resolve().parents[1]
F=json.loads((root/'work/osm.json').read_text('utf8'))
tr=Transformer.from_crs(4326,'+proj=aeqd +lat_0=30.57 +lon_0=103.95 +datum=WGS84 +units=m',always_xy=True)
E,N=tr.transform(104.047,30.5515)
def loc(x,y):
 u,v=tr.transform(x,y)
 return round(u-E,2),round(v-N,2)
random.seed(42)
W,H=6400,8320
L,B=-2500,-2200
def pix(p):return [(round(x-L),round(H-y+B)) for x,y in p]
ground=Image.new('RGB',(W,H),'#a1ab8e');pen=ImageDraw.Draw(ground)
zones=[];features=[];roads=[];woods=[];water=[];build=[];trees=[];garden=[]
def num(s):
 m=re.match(r'[0-9.]+',str(s))
 return float(m[0]) if m else 0
def ring(g):return [[round(x,2),round(y,2)] for x,y in sh.orient_polygons(g).exterior.coords[:-1]]
for i,d,p in F:
 if len(p)<2 or p[0][1]>30.66 or p[0][0]<104:continue
 if not set(d).intersection(('highway','building','natural','landuse','waterway','leisure')):continue
 if d.get('location')=='underground' or d.get('layer','').startswith('-'):continue
 q=[loc(*t) for t in p]
 if not sh.box(L,B,L+W,B+H).intersects(sh.LineString(q)):continue
 r=d.get('highway')
 if r:
  w={'motorway':15,'trunk':14,'primary':12,'secondary':10,'tertiary':9,'residential':6,'service':4,'footway':2,'cycleway':3,'path':2,'unclassified':5,'pedestrian':5}.get(r,6 if r.endswith('link') else 0)
  if w:roads.append((w,q))
 if d.get('waterway') in ['river','canal','stream']:water.append(({'river':46,'canal':14,'stream':6}[d['waterway']],q))
 if len(p)<4 or q[0]!=q[-1]:continue
 g=sh.Polygon(q)
 if not g.is_valid:g=g.buffer(0)
 if g.is_empty:continue
 if g.geom_type!='Polygon':g=max(g.geoms,key=lambda a:a.area)
 a=g.area
 if a<15:continue
 t=d.get('landuse');k=d.get('natural');u=d.get('leisure')
 if t in ('residential','commercial','industrial','retail','education'):zones.append((g,t))
 if k in ('wood','scrub','grassland') or t in ('forest','grass','meadow','recreation_ground','village_green') or u in ('park','garden','pitch','golf_course'):woods.append((g,u))
 if k=='water' or d.get('waterway')=='riverbank' or t in ('reservoir','basin'):water.append((0,ring(g)))
 if d.get('building') not in (None,'no','roof','construction','greenhouse','ruins') and a>32:features.append((i,g,d))
for g,t in zones:pen.polygon(pix(ring(g)),{'residential':'#96a787','commercial':'#b1afa4','industrial':'#b8b5aa','retail':'#b1afa4','education':'#b3b59c'}[t])
for g,u in woods:
 pen.polygon(pix(ring(g)),'#759858' if u=='park' else '#78935f')
 if u!='pitch':
  x,y,X,Y=g.bounds
  for _ in range(min(4200,int((X-x)*(Y-y)/(82 if u=='park' else 167)))):
   garden.append((random.uniform(x,X),random.uniform(y,Y)))
for w,q in sorted(water,reverse=True):
 if w:pen.line(pix(q),'#527f88',width=w,joint='curve')
 else:pen.polygon(pix(q),'#4b8486')
for extra in (5,0):
 for w,q in sorted(roads,key=lambda x:x[0]):
  if extra and w<5:continue
  pen.line(pix(q),'#c0bdb0' if extra else ('#657078' if w>7 else '#888c89' if w>3 else '#c5b89e'),width=w+extra,joint='curve')
  if not extra and w>=9:
   pen.line(pix(q),'#96968b',width=1)
   line=sh.LineString(q)
   for a in range(6,int(line.length),15):
    p=line.interpolate(a);p1=line.interpolate(a+1);ang=math.atan2(p1.y-p.y,p1.x-p.x)
    for s in [-1,1]:
     trees.append([round(p.x+s*(w*.5+4)*math.sin(ang),1),round(p.y-s*(w*.5+4)*math.cos(ang),1),random.uniform(2.5,4.5)])
for x,y in garden:
 u,v=pix([(x,y)])[0]
 if 0<u<W and 0<v<H and ground.getpixel((u,v)) in ((117,152,88),(120,147,95)):trees.append([round(x,1),round(y,1),random.uniform(3.4,7.5)])
index=sh.STRtree([g for g,t in zones])
skip={795476485,795476487,1297695452,1297695453,1297695454,1297695455,1297696993}
forced={1351215605:18,1350939748:64,1350939747:34,1350939746:28,483995267:12,305255527:22,200371822:23,484309769:220,463835587:152,463835588:160,1351215617:85}
for i,g,d in features:
 if i in skip:continue
 x,y=g.centroid.coords[0];a=g.area
 if not(L+25<x<L+W-25 and B+25<y<B+H-25):continue
 z=[zones[j][1] for j in index.query(g.centroid,predicate='within')]
 t=d['building'];n=d.get('name','')
 h=num(d.get('height'));l=num(d.get('building:levels'))
 res=t in ['apartments','residential','dormitory'] or (t=='yes' and ('residential' in z or (not z and x<525 and a<2200)))
 commercial=t in ('office','commercial','hotel','retail') or 'commercial' in z or '中心' in n
 m='sand' if res else 'glass' if commercial or t=='yes' and x>500 else 'pearl'
 rng=random.Random(31*round(x/250)+round(y/250)*109)
 if res:m=rng.choice(['sand','ivory','brick','sand'])
 elif m=='glass':m=rng.choice(['glass','silver','blue','glass'])
 src='OSM height'
 if 305255521<=i<=305255526:h=[42,50,60,60,50,42][i-305255521];src='shape estimate'
 elif i in forced:h=forced[i];src='shape estimate'
 elif not h and l:h=l*(3.05 if res else 3.9)+2;src='OSM levels'
 elif not h:
  src='estimate'
  if a<145:h=5
  elif a<350:h=10 if res else 8
  elif t in ('industrial','warehouse','school','hospital','university','train_station','house','garage','detached','kindergarten','public') or 'industrial'in z:h=15 if a>850 else 10
  elif res and a<3200:h=rng.choice([53,72,84,96,99]) if a>420 else 22
  elif commercial and 750<a<2600:h=rng.choice([51,68,85,106,128])
  elif a>4400:h=18
  elif a>850:h=31 if x>350 else 22
  else:h=16
 if i in (475895964,475895965):m='blue'
 if h<1:continue
 if h<14:m='pearl'
 if 1351215622<=i<=1351215635:h=89 if i<1351215631 else 76;src='shape estimate';m='sand'
 g=g.simplify(.6)
 if len(g.exterior.coords)<4:continue
 build.append([i,n,round(h,2),src,m,ring(g),round(x,2),round(y,2)])
 pen.polygon(pix(ring(g.buffer(4,quad_segs=1))),'#b9b6aa')
for t in trees:
 t[2]=round(t[2],2)
trees=[t for t in trees if L<t[0]<L+W-1 and B+1<t[1]<B+H and ground.getpixel(pix([t[:2]])[0]) not in [(185,182,170),(75,132,134),(82,127,136),(101,112,120)]]
ground.save(root/'data/ground.png')
data=dict(origin=[E,N],angle=21.928012280987602,bounds=[L,B,L+W,B+H],global_center=loc(104.05994,30.57137),build=build,trees=trees)
(root/'data/blocks.json').write_text(json.dumps(data,ensure_ascii=False,separators=(',',':')),'utf8')
print(len(build),collections.Counter(r[3] for r in build),len(trees),data['global_center'],max(t[2] for t in build))
# Tiling facade swatches, 8 bays x 8 storeys
for m,wall,pane,trim in [('sand','#dec6a5','#505b60','#aa8c76'),('ivory','#e2ddcf','#4f626f','#b1b2ae'),('brick','#ba927b','#495861','#94766a'),('pearl','#dad6c9','#5c727e','#a6a6a1'),('glass','#889da4','#355569','#bacbd1'),('blue','#657f91','#30546a','#95aeb9'),('silver','#a9b8bd','#496777','#dde0db')]:
 im=Image.new('RGB',(256,256),wall);draw=ImageDraw.Draw(im)
 for j in range(8):
  for k in range(8):
   x,y=k*32,j*32
   glass=m in ('glass','blue','silver')
   a,b=(1,3) if glass else (5,6)
   shade=random.uniform(.84,1.18)
   col=tuple(int(int(pane[i:i+2],16)*shade) for i in (1,3,5))
   draw.rectangle((x+a,y+b,x+31-a,y+30-b),col)
   draw.line((x+16,y+b,x+16,y+30-b),trim,1)
   draw.line((x,y,x+31,y),trim,2)
   if not glass and k%3==1:draw.rectangle((x,y+22,x+31,y+28),trim)
 im.save(root/('data/'+m+'.png'))
