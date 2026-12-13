"""Tiled finish, shopfront illustrations, and original graphic panels built for the new district."""
from core import *
from PIL import Image,ImageDraw,ImageFont
from materials import mat,mt,save,grain,col,label
import materials
materials.OUT=OUT
materials.rng=np.random.default_rng(259)
rng=np.random.default_rng(251)
random.seed(280)
def glazing(k,frame,panel,light,kind):
 mat(k,panel,.206,.57,light,.006)
 im=Image.new('RGB',(1536,1536),col(frame))
 lm=Image.new('RGB',im.size,'#030405')
 d=ImageDraw.Draw(im);e=ImageDraw.Draw(lm)
 for i in range(12):
  for j in range(12):
   x=i*128;y=j*128
   f=random.uniform(.75,1.23);c=col(panel)
   c=tuple(round(v*f) for v in c)
   d.rectangle((x+1,y+1,x+126,y+125),c)
   g=random.random()
   if kind==1:
    d.rectangle((x,y,x+127,y+19),'#26353e')
    d.rectangle((x+8,y+23,x+120,y+110),random.choice(['#43555a','#384b58','#576570','#526572','#365164','#384957']))
    if g<.39:
     for w in range(8,122,7):
      d.rectangle((x+w,y+24,x+w+4,y+109),random.choice(['#899596','#8e8880','#637276']))
    if g>.61:d.rectangle((x+10,y+28,x+random.randint(20,61),y+107),random.choice(['#a99680','#b4af9e','#a5a39b']))
    d.rectangle((x+7,y+22,x+119,y+31),'#26333d')
   if g>.62 or g<.084:
    tint=random.choice(['#ffd29b','#c9adb0','#b68861','#e7c490','#97613d','#ffe2ae','#9caec4'])
    e.rectangle((x+5,y+(24 if kind else 7),x+122,y+104),tint)
    e.rectangle((x+8,y+95,x+random.randint(20,90),y+105),'#442b29')
   for u in (d,e):
    if kind:
     u.rectangle((x+61,y+22,x+65,y+110),'#1f3036')
     u.rectangle((x+7,y+83,x+119,y+86),'#20292e')
     u.rectangle((x,y+109,x+127,y+127),'#242e36')
    else:
     u.rectangle((x,y+104,x+127,y+119),'#344753')
     u.rectangle((x,y+118,x+127,y+121),'#192631')
   if not kind:
    d.rectangle((x,y+106,x+128,y+115),'#475861')
    d.line((x+3,y,x+3,y+126),'#859eab',2)
 save(k,im,lm)
def cladding():
 for k,base,amp1,slab in [('limestone','dbc9a9',4,(128,64)),('travertine','d5cfbe',3,(128,32)),('pale','e7e1d2',2,(128,64)),('terracotta','b6795d',5,(64,32)),('promenade','b9b5ab',6,(64,32)),('roofgrit','929492',10,(128,128)),('granite','797977',9,(128,64)),('sandpath','c1ac86',10,None),('meadow','70873f',16,None),('groundcover','51703d',15,None),('bamboo','89724a',10,(16,128)),('running','b74c34',9,None)]:grain(k,base,amp1,slab)
 for k,v in dict(stoneblue='465865',shadowed='26373e',china='dfdacc',blades='f8f7ef',alabaster='e6ddca',fins='848787',palm='a68b69',gardenwall='ab9a7a',rosegold='b98e60',redsign='c5212e',turquoise='247f7b',deepteal='154a48',moon='f0f1df',gravel='8a877b',silverleaf='779957',reed='938447',clay='be6540',vermilion='ee4016',iris='7372ac',wheat='af9555',ochreflower='dda459',shrub='435937',chine='753b27',petal='e8a1ac',saffron='e68944',heather='9d6882').items():
  mat(k,v,.58 if k not in ('fins','rosegold') else .33,.47 if k in ('blades','rosegold','fins') else .04)
 for k,v,rough,met in [('ocean','416279',.16,.57),('skylight','7496a5',.19,.43),('brownmirror','685a54',.25,.4),('waterglass','507564',.183,.225),('canal','355b54',.27,.23),('clearblue','8aafb2',.235,.35),('glacier','8ea7bc',.194,.43),('greyglass','40505a',.23,.48)]:
  mat(k,v,rough,met)
 for k,v,e,day in [('neonred','fb302c',3.25,.1),('whitehot','fff3db',3.7,.12),('jade','42d3a2',3,.12),('ltgold','fce3a8',2.8,.05),('pier','f9ac54',1.85,.08),('glowbar','ffcc77',4,.12),('lineblue','8ccceb',1.7,.14),('storegold','f3b855',1.36,.07)]:
  mat(k,v,.29,.22,e,day)
def panels():
 # Ito's corner lightbox, drawn as geometric colour fields and a white dove silhouette.
 mat('dove','d3333a',.42,.16,1.53,.12)
 im=Image.new('RGB',(1024,1280),'#f9f8f0');d=ImageDraw.Draw(im)
 d.rectangle((50,42,974,966),'#c92432')
 d.polygon([(50,42),(974,42),(325,620),(50,393)],'#1765a0')
 def bez(a,b,c,d1):
  return [lerp(lerp(lerp(a,b,t),lerp(b,c,t),t),lerp(lerp(b,c,t),lerp(c,d1,t),t),t) for t in np.arange(0,1.001,.025)]
 p=bez((52,356),(157,125),(265,206),(356,414))+bez((356,414),(493,173),(765,151),(961,67))+bez((961,67),(876,337),(715,476),(491,528))+bez((491,528),(566,614),(742,631),(869,635))+bez((869,635),(718,783),(234,870),(170,534))+bez((170,534),(172,376),(158,328),(52,356))
 d.polygon(p,'#fffdf4')
 label(d,'伊藤洋华堂',(513,1111),174,'a11428')
 save('dove',im)
 mat('iyquality','ede5d2',.46,.09,1.24,.03)
 ad=Image.new('RGB',(1200,650),'#f4f2ee');ad.paste(im.crop((50,42,974,966)).resize((296,296)),(452,75))
 d=ImageDraw.Draw(ad);label(d,'伊藤品质',(600,465),104,'293644');label(d,'I T O   Q U A L I T Y',(600,565),33,'4c3f3e',True,True);save('iyquality',ad)
 for j,(name,cn,tag,bg,mid,accent) in enumerate([('butterfly','春日花信','S P R I N G','dbd4c2','ac3f46','153934'),('plaza','世豪广场','S A I H O   P L A Z A','134744','efc680','e4d3bf'),('music','城市之声','M U S I C','302941','9baae6','eb7a53'),('artwall','天府四季','C H E N G D U','1d3a55','d0965a','f1e6cb'),('festival','成都','C H E N G D U','ae3e28','efad63','ffeacb')]):
  mat(name,bg,.42,.12,1.56,.11)
  im=Image.new('RGB',(640,992),col(bg));d=ImageDraw.Draw(im,'RGBA')
  for t in np.linspace(0,2*pi,42,endpoint=False):
   a=205+56*cos(5*t+j);p=320+cos(t)*a,358+sin(t)*a
   r=56+25*cos(t*6+1)
   d.ellipse((p[0]-r,p[1]-r,p[0]+r,p[1]+r),fill=(*col(mid),85),outline=(*col(accent),155),width=3)
  for pr in (144,146,164):d.ellipse((320-pr,358-pr,320+pr,358+pr),outline=(*col(accent),200),width=2)
  label(d,cn,(320,749),104,accent);label(d,tag,(320,880),34,accent,True,True)
  save(name,im)
 mat('saiho','6d1421',.273,.17,2.65,.31)
 im=Image.new('RGB',(1536,746),'#451324')
 d=ImageDraw.Draw(im,'RGBA')
 for a in np.linspace(0,2*pi,104,endpoint=False):
  r=380+158*cos(5*a)
  x=753+r*1.55*cos(a);y=371+r*sin(a)
  d.line((766+379*cos(a),361+197*sin(a),x,y),fill=(251,171,113,141),width=4)
  d.ellipse((x-13,y-13,x+13,y+13),fill=(242,177,96,92))
 for r in (99,121,177,181):
  d.arc((753-r*2,375-r,753+r*2,375+r),195,345,fill=(251,201,153,166),width=5)
 label(d,'世 豪 广 场',(768,339),151,'ffeece')
 label(d,'S A I H O    •    C H E N G D U',(768,509),37,'f1d495',True,True)
 save('saiho',im)
 mat('graphic','ded8c3',.46,.12,.95,.036)
 im=Image.new('RGB',(1536,640),'#e4e2d6');d=ImageDraw.Draw(im)
 for j in range(22):
  x=70*j;y=190+120*cos(j*1.2)
  d.ellipse((x-55,y-55,x+55,y+55),random.choice(['#be3e45','#ce8b39','#4a7a88','#8ba48c']))
  d.line((x,y+55,x,578),fill='#645243',width=3)
 d.polygon([(543,282),(574,88),(704,192),(820,192),(957,86),(995,291)],'#f9f7ee')
 d.ellipse((545,176,996,546),'#f9f7ee',outline='#514033',width=5)
 for x in (683,858):d.arc((x-39,285,x+37,348),195,344,fill='#303338',width=10)
 d.arc((728,344,806,398),10,170,fill='#883821',width=8)
 d.rounded_rectangle((573,488,958,551),32,fill='#be3038')
 d.ellipse((731,500,802,570),'#e9b438')
 save('graphic',im)
def build():
 cladding();panels()
 glazing('langpane','272f34','45545e',1.46,1)
 glazing('refglass','273b48','3c6073',.48,0)
 glazing('storefront','29393e','5b777d',.64,0)
 (OUT/'materials.json').write_text(json.dumps(mt,indent=1),'utf8')
if __name__=='__main__':build()
