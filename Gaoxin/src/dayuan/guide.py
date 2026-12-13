"""Render a flat, north-up asset key from the local vector data. This is not a survey map."""
from core import *
from PIL import Image,ImageDraw,ImageFont
import flower
W,H=1960,1530;S=2;R=1.32
dest=BASE/'views/Dayuan'
dest.mkdir(exist_ok=True,parents=True)
im=Image.new('RGB',(W*S,H*S),'#f8f7f2')
d=ImageDraw.Draw(im)
def P(p):return tuple(round(f*S) for f in ((p[0]+976)*R+35,171+(535-p[1])*R))
def lin(points,col,w):d.line([P(p) for p in points],fill=col,width=round(w*S),joint='curve')
def fill(g,m,edge=None,w=1.3):
 for cell0 in parts(g):
  p=list(cell0.exterior.coords)
  d.polygon([P(a) for a in p],fill=m)
  if edge:lin(p,edge,w)
def f(size,b=False):return ImageFont.truetype('C:/Windows/Fonts/msyh'+('bd' if b else '')+'.ttc',round(size*S))
def txt(x,y,t,size,col,b=False,anchor='lm'):
 d.text((x*S,y*S),t,font=f(size,b),fill=col,anchor=anchor)
ink='#132e36';green='#08796d';ochre='#b26124';lake='#77b5c3';sub='#647781'
def tag(x,y,t,clr=ink,size=25,plain=False):
 a,b=P((x,y));font=f(size,True)
 L=d.textlength(t,font=font);h=(size*.5+9)*S
 if not plain:
  d.rounded_rectangle((a-L*.5-13*S,b-h,a+L*.5+13*S,b+h),radius=6*S,fill=clr,outline='#fffdf9',width=2*S)
  d.text((a,b-2*S),t,font=font,anchor='mm',fill='#ffffff')
 else:d.text((a,b),t,font=font,anchor='mm',fill=clr,stroke_width=round(3.5*S),stroke_fill='#f8f7f2')
bounds=box(-976,-428,456,535)
fill(bounds,'#e9edea')
pri=set(range(1350838246,1350838260))|{483995181,483995184,483995188}
prev=set(range(1350838236,1350838244))|{676324984,676324985}
src=json.loads((OUT/'index.json').read_text('utf8'))
support={i for it in src['items'] if it['group'].startswith('12 ') for i in it['osm']}
highlight=set(src['replace'])-support
site=poly(314049404)
fill(poly(1274342739),'#bfdfd2',green,2)
fill(site,'#c6e2c9',green,2.3)
fill(Polygon([(-913,-24),(-871,213),(-601,216),(-595,-23)]),'#f6e3ca',ochre,1.5)
for i,(tags,pts) in RAW.items():
 if tags.get('highway') in ('footway','path','cycleway') and len(pts)>1:
  for seg in sh.get_parts(LineString(pts).intersection(site)):
   if seg.geom_type=='LineString' and seg.length>.2:lin(list(seg.coords),'#f7fbef',3.4)
for j in [958215066,958215067,304014507,304014508,958215072,958215073,958215074]:
 lin(path(j),lake,9.4)
fill(poly(337846639),lake)
for pts,w in [([(-990,246),(-500,251),(-97,251),(491,259)],33),([(-980,-264),(-306,-261),(280,-253),(479,-252)],28),([(-304,539),(-298,234),(-295,-6),(-293,-398)],41),([(-583,-450),(-582,237),(-531,542)],20),([(-918,-399),(-928,-39),(-887,251),(-826,534)],19),([(-912,-44),(-324,-41)],12)]:
 lin(pts,'#c6d0cf',w+2.6);lin(pts,'#ffffff',w)
for i,n,h,s,m,q,x,y in D['build']:
 if -1040<x<555 and -510<y<592:
  if i in (1350939746,1350939747):continue
  G=footprint(i).intersection(bounds)
  if i in prev:fill(G,'#d58c4f','#f9e9d3')
  elif i in highlight:fill(G,'#2c9a87','#f6fffc')
  elif i in support:fill(G,'#859ca6','#f2f3ef',1)
  else:fill(G,'#c4cece','#e9efeb',1)
fill(Polygon([(flower.X+x,flower.Y+y) for x,y in [flower.edge_curve(j*2*pi/112) for j in range(112)]]),'#2c9a87')
fill(footprint(1350939746),'#2c9a87')
fill(disc((59,-327),22),'#086d61','#93dbc9',3)
fill(box(-61,-205,-35,-114),'#439c8b')
for g in [box(-250,134,-237,175),box(-213,193,-164,204),box(-145,137,-130,177)]:fill(g,green)
for i in (667611128,667611134,667611135,667611136,842351257,842351258,842351260,1318079380,1318079381):
 P0=[p for p in path(i) if p[1]>=-426]
 lin(P0,'#f7f9f7',9.8 if i>680000000 else 6.91)
 lin(P0,green,6.33 if i>680000000 else 4.12)
for x,y,t in [(-705,371,'朗诗熙华府'),(-513,156,'伊藤高新店'),(-398,93,'世豪广场'),(15,12,'大源中央公园')]:tag(x,y,t,green,26)
tag(-743,171,'鹭洲里',ochre,24);tag(-730,47,'鹭洲国际',ochre,22)
tag(-560,250,'天 府 二 街',ink,22,True);tag(-553,-257,'天 府 三 街',ink,22,True)
for j,t in enumerate('剑南大道'):tag(-297.8,142-26*j,t,ink,21,True)
for x,y,t in [(-31,304,'如意桥'),(-191,151,'源野'),(26,-391,'四川省妇女儿童中心'),(-382,1,'世豪写字楼'),(314,57,'雍湖湾'),(-147,386,'凤凰城')]:tag(x,y,t,ink,21,True)
# Legend and scale, outside the footprint drawing.
d.rectangle((0,0,W*S,169*S),fill='#f8f7f2')
d.rectangle((0,1445*S,W*S,H*S),fill='#f8f7f2')
d.rectangle((0,165*S,34*S,1447*S),fill='#f8f7f2')
d.rectangle((1926*S,165*S,W*S,1447*S),fill='#f8f7f2')
txt(42,43,'成 都    /    高 新 南 区        +        B L E N D E R    0 3',20,sub,True)
txt(40,109,'大源片区建模范围',52,ink,True)
for x,m,t in [(755,'#2c9a87','本次细化'),(985,'#d58c4f','已细化并保留'),(1280,'#859ca6','周边体量校正'),(1571,'#c4cece','基础楼群')]:
 d.rounded_rectangle((x*S,91*S,(x+33)*S,124*S),radius=6*S,fill=m)
 txt(x+47,108,t,25,ink,True)
txt(1871,53,'N',20,ink,True,'mm')
d.polygon([(1871*S,73*S),(1850*S,132*S),(1871*S,121*S),(1892*S,132*S)],fill=ink)
txt(40,1484,'© OpenStreetMap contributors    ·    ODbL 1.0      /      建筑位置与细化范围示意，局部轮廓已按实景调整。',22,sub)
for j in range(2):d.rectangle(((1582+j*132)*S,1482*S,(1714+j*132)*S,1492*S),outline=ink,width=2*S,fill=ink if not j else '#f8f7f2')
for j,t in enumerate(['0','100','200 m']):txt(1582+j*132,1466,t,17,ink,True,'mm')
im.resize((W,H),Image.Resampling.LANCZOS).save(dest/'Scope.png')
