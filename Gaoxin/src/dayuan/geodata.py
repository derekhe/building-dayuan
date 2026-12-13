import json
from pathlib import Path
from pyproj import Transformer
import shapely as sh
from PIL import Image, ImageDraw, ImageFont
p=Path("Gaoxin");D=json.loads((p/'data/blocks.json').read_text('utf8'));F=json.loads((p/'work/osm.json').read_text('utf8'))
tr=Transformer.from_crs(4326,'+proj=aeqd +lat_0=30.57 +lon_0=103.95 +datum=WGS84 +units=m',always_xy=True)
E,N=D['origin']
def pt(a,b):x,y=tr.transform(a,b);return (round(x-E,2),round(y-N,2))
def px(q):return [(round(1.12*(x+634)),round(1.12*(462-y))) for x,y in q]
im=Image.new('RGB',(1215,1011),'#fcfaf2');d=ImageDraw.Draw(im)
font=ImageFont.truetype('C:/Windows/Fonts/msyh.ttc',11)
area=sh.box(-630,-440,463,464)
data={};r={i:(n,h,x,y) for i,n,h,s,m,g,x,y in D['build']};labels=[]
for i,t,q in F:
 if len(q)<2 or not 104.028<q[0][0]<104.07 or not 30.54<q[0][1]<30.565:continue
 g=[pt(*v) for v in q];G=sh.LineString(g)
 if not G.intersects(area):continue
 x,y=G.centroid.coords[0];h=t.get('highway','')
 if h or 'building' in t or t.get('natural')=='water' or 'waterway' in t or t.get('leisure') in ('park','garden','pitch') or 'bridge' in t or 'landuse' in t:
  data[i]=[t,g]
  if t.get('natural')=='water':d.polygon(px(g),fill='#94c2d6')
  if t.get('leisure')in ('park','garden'):d.line(px(g),fill='#6f9137',width=2)
  if h:
   w={'primary':14,'secondary':10,'tertiary':7,'trunk':13,'motorway':12,'residential':6}.get(h,2)
   d.line(px(g),fill='#ec5139' if 'bridge' in t else '#888888' if w>3 else '#c2a076',width=w)
  if i in r:
   d.polygon(px(g),fill='#dad7cc',outline='#484342')
   labels.append([px([r[i][2:]])[0],str(i)[-4:]])
  if min(G.bounds[0],x)<260 and x>-330 and -430<y<418 and (('bridge' in t) or (t.get('natural')=='water') or (h in ['primary','trunk','secondary','tertiary']) or i in [314049404,483995257,1350939748,1350939747,1350939746,1117140535,337846639] or 'waterway' in t):
   print(i,t.get('name',''),t.get('bridge',''),h,t.get('natural',''),len(q),[round(a) for a in G.bounds])
for a,b in labels:d.text(a,b,font=font,fill='#111119',anchor='mm')
for x in range(-600,450,100):
 for y in range(-400,451,100):
  a,b=px([(x,y)])[0];d.text((a,b),str(x)+','+str(y),fill='blue',anchor='mm')
im.save(p/'work/dy/maps.png')
(p/'data/Dayuan/osm.json').write_text(json.dumps(data,ensure_ascii=False,separators=(',',':')),'utf8')
