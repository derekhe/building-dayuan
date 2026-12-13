"""Original tiling materials and signage. No photographs used as textures."""
from mesh import OUT, random, np, json, pi, cos, sin
from PIL import Image,ImageDraw,ImageFont,ImageFilter
mt={}
def mat(k,color,rough=.65,metal=0,light=0,day=0):
 mt[k]=dict(color=color,rough=rough,metal=metal,light=light,day=day)
def save(k,im,em=None):
 im.convert('RGB').save(OUT/(k+'.png'),compress_level=3)
 mt[k]['tex']=k+'.png'
 if em is not None:
  em.convert('RGB').save(OUT/(k+'-lit.png'),compress_level=3)
  mt[k]['emit']=k+'-lit.png'
def col(s):return tuple(bytes.fromhex(s))
def font(sz,bold=True,latin=False):
 return ImageFont.truetype('C:/Windows/Fonts/'+(('arialbd.ttf' if bold else 'arial.ttf') if latin else ('msyhbd.ttc' if bold else 'msyh.ttc')),int(sz))
def label(draw,text,xy,size,color='ffffff',bold=True,latin=False):
 draw.text(xy,text,fill=col(color),font=font(size,bold,latin),anchor='mm')
def begin():
 for k,v in {'sandstone':'ddc6a9','ivory':'eee5d3','plaster':'cfc7bb','cream':'f2ead7','taupe':'a79888','cocoa':'6d5143','frame':'525354','smoke':'353c43','mullion':'232d35','sill':'878e94','slate':'59616a','roof':'979894','joint':'716459','black':'1a2229','stone':'b7afa3','white':'f4eee4','paver':'d1ccc0','basalt':'645e58','brick':'a56548','cedar':'85503c','chestnut':'ad7143','lawn':'768451','green':'3c633e','bright':'708748','moss':'4c763d','bush':'325932','fern':'567732','juniper':'294d39','berry':'a93244','ochre':'b88e47','trunk':'4b3b2f','red':'ca3c38','sunshade':'b54842','street':'525458','mark':'efe9d3','yellow':'d8a141','steelblue':'465567','tarmac':'51545b','cool':'939ca1','curb':'b6b6ac','tile':'65676b','paint0':'ededeb','paint1':'2d3e4b','paint2':'959a9d','paint3':'80352e','paint4':'3c716e','paint5':'b6aea7','tire':'1c2226','pool':'437a77','chalk':'dcd9d6'}.items():mat(k,v)
 for k,v in {'brass':'bf9661','copper':'b47748','alum':'c8cac4','metal':'8c969c','rail':'42494e','inox':'bbc4c8','bronze':'865232','spandrel':'49585d'}.items():mat(k,v,.32,.54)
 for k,v in {'glass':'354c5a','water':'509599','glaze':'526978','office':'547380','shadow':'23333c','balcony':'465458','panel':'789698','mirror':'839fae','darkpane':'212f39','mint':'568b84','sky':'94b6c5'}.items():mat(k,v,.215,.46)
 for k,v,w,day in [('led','ffdb93',5.2,.18),('cove','ffae56',4.1,.12),('halo','ffe3a6',9,.32),('ice','ccf3ff',3.4,.25),('amber','ffae49',2,.12),('signred','ea433d',1.9,.2),('signal','7bf2d1',4,.3),('taillight','f43627',3,.1),('headlight','fff4db',5,.12),('lantern','ffd484',4.2,.10),('aqua','92dbcf',1.7,.1),('indigo','4434b4',1.1,.06)]:mat(k,v,.36,.15,w,day)
 for k,v in [('leaf0','4d773d'),('leaf1','719040'),('leaf2','365f38'),('leaf3','87a94d'),('leaf4','89935a'),('leaf5','647440'),('leaf6','568449'),('leaf7','46735a')]:mat(k,v,.86)
def grain(k,base,amplitude,slab=None):
 mat(k,base,.8)
 n=512;v=np.ones((n,n,3))*np.array(col(base))
 for f,r in [(512,.65),(128,.4),(32,.41),(9,.5)]:
  noise=rng.normal(127,32,(f,f)).clip(0,255).astype('uint8')
  v+=((np.asarray(Image.fromarray(noise).resize((n,n),Image.Resampling.BILINEAR),float)-127)[:,:,None]*r*amplitude/32)
 im=Image.fromarray(v.clip(0,255).astype('uint8'));d=ImageDraw.Draw(im,'RGBA')
 if slab:
  w,h=slab
  for j in range(0,n,h):
   for i in range(-w,n,w):
    x=i+(w//2 if j//h%2 else 0)
    d.rectangle((x,j,x+w-1,j+h-1),fill=random.choice([(0,0,0,8),(255,255,255,10),(0,0,0,0)]),outline=(28,22,12,48),width=1)
    d.line((x+1,j+1,x+w-2,j+1),fill=(255,255,255,60))
 save(k,im)
def vegetation():
 mat('vertical','365934',.86)
 im=Image.new('RGB',(768,768),'#193826');d=ImageDraw.Draw(im,'RGBA')
 for layer in range(4):
  for _ in range(5200):
   x,y=random.randrange(768),random.randrange(768);s=random.uniform(1,10-layer)
   f=sin(x/75+sin(y/93)*3)+sin(y/77);tone=int(18*f)+random.randrange(-16,28)
   c=(max(8,55+tone),max(14,89+tone),max(5,48+tone//2),180)
   d.ellipse((x-s,y-s*.82,x+s,y+s*.82),fill=c)
 save('vertical',im)
 mat('prism','789eaa',.22,.46,.68,.07)
 h,w=512,512;yy,xx=np.mgrid[0:h,0:w];t=.5+.34*np.sin(xx*.017+yy*.012)+.12*np.cos(yy*.032)
 a=np.array([192,184,157])[None,None,:]*(1-t[:,:,None])+np.array([79,184,207])*t[:,:,None]
 save('prism',Image.fromarray(a.astype('uint8')))
def flatwall():
 # Eight different bays across, ten floors high. UV aligned with projecting balconies.
 for style,base in [('flat','b8b3a9'),('tower','747779'),('flank','ada497'),('clad','b6977b')]:
  mat(style,base,.45,.15,1.2,.016)
  im=Image.new('RGB',(1024,1280),col(base));lit=Image.new('RGB',im.size)
  d=ImageDraw.Draw(im);L=ImageDraw.Draw(lit)
  for j in range(10):
   for i in range(8):
    x,y=i*128,j*128
    d.rectangle((x,y,x+127,y+3),'#646567')
    d.rectangle((x,y+4,x+127,y+6),'#e5e0d8')
    b=12 if style=='tower' else 21 if style=='flat' else 32 if style=='clad' else 37
    top=13 if style=='tower' else 22;bot=109 if style=='tower' else 95
    d.rectangle((x+b-5,y+top-4,x+132-b,y+bot+4),'#2b3136')
    pane=random.choice(['3e5261','4d626e','374852','667783','384754','4e616b','354552','536571'])
    d.rectangle((x+b,y+top,x+127-b,y+bot),col(pane))
    if random.random()<.6:
     w=random.randint(6,28)
     d.rectangle((x+b,y+top,x+b+w,y+bot),random.choice(['#a7a39a','#767875','#827e77','#636b6b']))
    d.rectangle((x+b,y+top,x+127-b,y+top+7),'#303a44')
    if random.random()<.34:
     L.rectangle((x+b,y+top+4,x+127-b,y+bot),random.choice(['#ffd497','#ffdeb4','#a48c6c','#8c9c9e','#edb16c','#96a9be']))
    for c in (d,L):
     for k in (.36,.70):c.line((x+b+(128-2*b)*k,y+top,x+b+(128-2*b)*k,y+bot),'#22282a',4)
     c.line((x+b,y+bot-23,x+128-b,y+bot-23),'#2c3033',3)
    d.rectangle((x+b-5,y+bot+4,x+132-b,y+bot+6),'#d8d4c8')
    if style=='flank':
     for l in range(6):d.rectangle((x+5,y+58+l*5,x+24,y+61+l*5),'#45484b')
  save(style,im,lit)
def shops():
 for n,kind in enumerate(('retail','lobby','highglass','curtain')):
  mat(kind,'455461',.25,.34,1.4 if n<2 else .58,.055)
  im=Image.new('RGB',(1024,512),'#253740');lit=Image.new('RGB',im.size)
  d=ImageDraw.Draw(im);L=ImageDraw.Draw(lit)
  for i in range(8):
   x=i*128
   a=np.zeros((512,128,3))
   c=random.choice([(108,130,147),(117,147,161),(90,117,132),(99,117,132)])
   if n<2:c=random.choice([(72,91,100),(83,94,103),(72,84,88),(94,92,90)])
   a[:]=np.array(c)[None,None,:]*np.linspace(.64,1.05,512)[:,None,None]
   a[0:65]*=.64;a[376:]*=.72
   im.paste(Image.fromarray(a.astype('uint8')),(x,0))
   if n<2:
    base=random.choice(['#bd945a','#967a5c','#85614e','#ccaa7c','#768588','#bc9f75'])
    L.rectangle((x,70,x+127,465),base)
    d.rectangle((x,70,x+127,80),'#bda572')
    for j in range(4):
     k=random.randint(7,105);h=random.randint(220,371)
     d.rectangle((x+k,h,x+k+random.randint(14,42),433),random.choice(['#554942','#594338','#7c6c5c','#454445','#a59066']))
     L.rectangle((x+k,h,x+k+25,435),'#4d3823')
    for y in (274,343,416):
     d.rectangle((x,y,x+127,y+7),'#2a2b2e');L.rectangle((x,y,x+127,y+7),'#3c2d24')
    for j in (24,90):
     d.ellipse((x+j,116,x+j+11,127),'#e9c38b');L.ellipse((x+j,116,x+j+11,127),'#fff6d9')
   elif random.random()<.32:L.rectangle((x+4,8,x+125,436),random.choice(['#d69a65','#e1b575','#a1b5c2']))
   for dd in (d,L):
    dd.rectangle((x,0,x+5,512),'#242e34')
    dd.rectangle((x,0,x+127,8),'#212831')
    dd.rectangle((x,440,x+127,449),'#333737')
    dd.rectangle((x,499,x+127,511),'#24282b')
    if n<2:dd.rectangle((x,144,x+127,152),'#292d30')
  save(kind,im,lit)
def signs():
 for k,cn,en,bg,fg in [
  ('logo','鹭洲里','CITY WALK','173d3a','fff6db'),('ad1','大源','D A Y U A N','275562','faf5df'),
  ('ad2','春日','IN BLOOM','a15143','ffedbf'),('ad3','光影','C I N E M A','253d55','f6ae5c'),
  ('ad4','竹里','TEA HOUSE','456860','fff7da'),('ad5','烘焙','BAKERY','95653e','fff1cd'),('ad6','拾光','STUDIO','3b4142','e5ebdf'),
  ('ad7','咖啡','COFFEE','2e3731','ecd0a6'),('ad8','花间','F L O R A','683a3a','f9d6bf'),
  ('east','世豪广场','SHIHAO PLAZA','3e4749','ffdf9a'),('ito','伊藤洋华堂','Ito Yokado','f5eedb','c92732'),
  ('lower','麦德龙','METRO','142d5b','ffcc37')]:
  mat(k,bg,.38,.15,2.6,.24)
  im=Image.new('RGB',(768,192),col(bg));d=ImageDraw.Draw(im)
  if k=='logo':
   label(d,'C I T Y   W A L K',(384,96),82,fg,True,True)
  else:
   label(d,cn,(384,65),94,fg);label(d,en,(384,151),43,fg,True,True)
  save(k,im)
 for k,bg,fg,txt in [('screen','0d2445','edb684','CITY WALK'),('poster','00474b','e6ae59','鹭洲里'),('poster2','852e21','ffce89','光 影'),('poster3','234763','ffceb6','花 间')]:
  mat(k,bg,.34,.18,1.85,.32)
  w,h=(1280,384) if k=='screen' else (512,768)
  im=Image.new('RGB',(w,h),col(bg));d=ImageDraw.Draw(im,'RGBA')
  if k=='screen':
   for i in range(85):
    a=i/85
    d.line([(x,208+93*sin(x/184+3*a)+175*a-87) for x in range(0,1281,4)],fill=(*col('4bc8c6' if i<44 else 'ff965b'),90),width=3)
   for ix in range(64):
    for iy in range(19):
     x=ix*20+5;y=iy*20+4
     v=sin(ix*.23+iy*.56)+cos(iy*.47-ix*.135)
     clr=(237,152,77,206) if v>.6 else (112,214,227,215) if v>-.3 else (149,87,195,225)
     r=4+v
     d.ellipse((x-r,y-r,x+r,y+r),fill=clr)
  else:
   for i in range(42):
    d.arc((i*3-115,110+i*3,590-i*2,830-i*3),38-i*3,281-i*2,(*col(fg),150),width=3)
   label(d,txt,(256,366),104,'fff1d2')
   label(d,'C H E N G D U',(256,485),26,fg,True,True)
  save(k,im)
def make():
 global rng
 rng=np.random.default_rng(27);random.seed(27)
 begin()
 for key,color,amp,slab in [('paving','b9b4aa',8,(64,32)),('rock','c7ba9f',7,(128,64)),('rooftex','969590',10,(128,128)),('asphalt','494d50',12,None),('grass','738448',18,None),('bark','755238',11,(16,256)),('deck','a88361',9,(32,256)),('garden','708450',14,None),('walk','aaa39a',5,(64,64))]:grain(key,color,amp,slab)
 vegetation();flatwall();shops();signs()
 (OUT/'palette.json').write_text(json.dumps(mt,indent=1),'utf8')
 print(len(mt),'materials')
if __name__=='__main__':make()
