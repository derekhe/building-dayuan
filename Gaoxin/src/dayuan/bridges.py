"""Swept paths in metres. Northern and southern cycle bridges are separate assets."""
from core import *
def curve(P,step=.69):
 C=np.asarray(spline(P,step))
 d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(C,axis=0),axis=1))]
 v=np.gradient(C,axis=0);v/=np.maximum(.0001,np.linalg.norm(v,axis=1))[:,None]
 N=np.c_[-v[:,1],v[:,0]]
 return C,d,N
def ribbon(b,P,zfun,wfun,material='running',beam=.72,style='ruyi',skip=None,anchors=(),sample=.72):
 C,d,N=curve(P,sample);S=d[-1]
 Z=[zfun(s/S,s,p,S) for s,p in zip(d,C)]
 W=[wfun(s/S,s,p,S)*.5 for s,p in zip(d,C)]
 def pt(j,k,h=0):return (*add(C[j],N[j],k),Z[j]+h)
 for j in range(1,len(C)):
  u=j-1
  left=pt(u,W[u]);right=pt(u,-W[u]);L=pt(j,W[j]);R=pt(j,-W[j])
  a=pt(u,W[u]-.16,-beam);c=pt(u,-W[u]+.16,-beam);A=pt(j,W[j]-.16,-beam);B=pt(j,-W[j]+.16,-beam)
  b.face(material,[right,R,L,left],[(0,d[u]/4),(0,d[j]/4),(1,d[j]/4),(1,d[u]/4)])
  b.face('plaster',[a,A,B,c]);b.face('blades',[left,L,A,a]);b.face('blades',[R,right,c,B])
  for s in (-1,1):
   if skip and skip(d[j]/S,s):continue
   b.beam('china' if style!='deck' else 'bamboo',pt(u,s*(W[u]-.117),.052),pt(j,s*(W[j]-.117),.052),.235,.16)
   b.beam('alum',pt(u,s*(W[u]-.256),1.17),pt(j,s*(W[j]-.256),1.17),.079,.098)
   if style=='ruyi':
    b.beam('glowbar',pt(u,s*(W[u]-.021),-.17),pt(j,s*(W[j]-.021),-.17),.076,.057)
   if j%2==0:b.beam('rail',pt(j,s*(W[j]-.256),.065),pt(j,s*(W[j]-.256),1.164),.069)
   if style=='deck':
    b.beam('bamboo',pt(u,s*(W[u]-.256),.62),pt(j,s*(W[j]-.256),.62),.085,.09)
   else:
    b.face('alum',[pt(u,s*(W[u]-.26),.18),pt(j,s*(W[j]-.26),.18),pt(j,s*(W[j]-.26),.32),pt(u,s*(W[u]-.26),.32)])
 for s in anchors:
  j=int(np.argmin(abs(d-s)))
  if Z[j]<.89:continue
  x,y=C[j]
  radius=min(.69,W[j]*.255)
  b.pipe('plaster',(x,y,-.45),(x,y,Z[j]-beam*.76),radius,radius*.93,num=10)
  b.pipe('stone',(x,y,Z[j]-beam-.77),(x,y,Z[j]-beam+.07),radius*.86,min(radius*1.8,W[j]*.88),num=10)
  if style=='ruyi':lamp(pt(j,W[j]-.14,1.41),118,1.28,(1,.43,.19))
 return C,d,N,Z,W,pt
def fan(b,deck,side,start,end,shape='rail',height=2.4):
 C,d,N,Z,W,pt=deck
 for i in range(len(C)):
  s=d[i]/d[-1];a=(s-start)/(end-start)
  if a<0 or a>1:continue
  f=sin(a*pi)**1.4
  h=1.19+height*f
  v=.12+f*(1.42 if shape=='rail' else 2.92)
  w=W[i]
  A=pt(i,side*(w-.115),.124);B=pt(i,side*(w+v),h)
  if shape=='rail':
   # Rotation makes the lines of pickets read as one travelling wave.
   t=cos(pi*a)*1.33*f
   B=(B[0]+t*N[i,1],B[1]-t*N[i,0],B[2])
  b.beam('blades',A,B,.197,.228)
  b.beam('vermilion',lerp(A,B,.885),B,.201,.234)
  b.beam('pier',lerp(A,B,.954),B,.206,.241)
def ruyi():
 P=path(842351257)
 b=Mesh(LINK,'如意桥 · 主跨与旋转格栅',desc='OSM 842351257 and design project dimensions; three above-ground cycle paths')
 def height(t,s,p,l):return .34+max(0,min(1,s/69,(l-s)/68))*6.83+max(0,1-abs(p[1]-254)/33)*.36
 def width(t,s,p,l):return 4.35+2.17*exp(-((p[1]-252)/37)**2)+3.87*exp(-((p[1]-227)/13)**2)+1.78*exp(-((p[1]-265)/12)**2)
 def skip(t,s):return ((.39<t<.433 and s<0) or (.545<t<.65 and s>0))
 A=ribbon(b,P,height,width,skip=skip,anchors=[10,21,32,43,54,65,75,94.7,112,125,134,144,154,164,174,184,194],sample=.59)
 fan(b,A,1,.31,.505,'rail',3.01)
 fan(b,A,-1,.447,.642,'rail',3.28)
 fan(b,A,1,.66,.916,'rail',.78)
 fan(b,A,-1,.076,.33,'rail',.81)
 # Ramps rise into widened landing bays; the south spiral is larger.
 for i,side in [(842351258,-1),(842351260,-1)]:
  cp=path(i);p=cp[0]
  ix=int(np.argmin(np.linalg.norm(A[0]-p,axis=1)))
  start=A[3][ix]
  B=ribbon(b,cp,lambda t,s,p,l:.326+(.978*start-.326)*(1-t),lambda t,s,p,l:3.19+1.38*(1-t)**5,
           beam=.55,skip=lambda t,s:t<.102,anchors=[9,20,31,42,53,64] if i==842351258 else [11,19,30,40,49],sample=.52)
  fan(b,B,side,.103,.909,'curl',3.13 if i==842351258 else 2.32)
  end=cp[-1];b.surface('running',disc(end,1.744),.323)
  b.surface('promenade',disc(end,2.37),.317)
 # Steel support at the median, and two tapered white inserts in the deck.
 for ix in [int(.381*len(A[0])),int(.56*len(A[0]))]:
  x,y=A[0][ix];z=A[3][ix]
  b.mass('alabaster',af.rotate(Polygon(oval((x,y),.56,1.83,20)),-21),z+.019,z+.124)
 for i in (842351261,842351262):
  b.surface('promenade',track(path(i),3.6),.313,3)
 return [track(path(i),8.4) for i in (842351257,842351258,842351260)]
def south():
 b=Mesh(LINK,'天府三街 · 红蓝绿道与回旋坡道',desc='OSM 1318079380-82. Secondary bridge profile and marking from aerial observation.')
 P=[(-52,-414)]+[p for p in path(1318079380) if p[1]>-402]
 def ht(t,s,p,l):return .33+6.37*min(1,s/104,(l-s)/92)
 R=ribbon(b,P,ht,lambda *args:5.16,'clay',beam=.61,style='plain',skip=lambda t,k:.427<t<.498 and k==-1,anchors=[16,32,47,63,80,96,113,131,153,170.4,186,204,220,236,254])
 C,d,N,Z,W,p=R
 for j in range(1,len(C)):
  for s in [-1,1]:
   b.face('vermilion',[p(j-1,s*.95,.019),p(j,s*.95,.019),p(j,s*2.29,.019),p(j-1,s*2.29,.019)])
   b.beam('lineblue',p(j-1,s*.92,.039),p(j,s*.92,.039),.07,.035)
   b.beam('cove',p(j-1,s*2.61,.08),p(j,s*2.61,.08),.07,.052)
  b.face('stoneblue',[p(j-1,-.89,.019),p(j,-.89,.019),p(j,.89,.019),p(j-1,.89,.019)])
  if j%22==0:lamp(p(j,1.99,1.22),59,1.5)
 Q=path(1318079381)
 d0=Z[int(np.argmin(np.linalg.norm(C-Q[0],axis=1)))]
 ribbon(b,Q,lambda t,s,p,l:.317+(d0-.317)*(1-t),lambda *args:3.2,'vermilion',beam=.5,style='plain',anchors=[9,17,28,37,47,57],skip=lambda t,k:t<.081)
 b.surface('running',track(path(1318079382),3.27),.315)
 return [track(P,7.64),track(Q,5.71)]
def footbridges():
 b=Mesh(PARK,'湖上弧桥 · 湿地步桥与木栈道')
 routes=[]
 for i,(t,p) in RAW.items():
  if not t.get('bridge') or t.get('highway')!='footway' or i in (667611134,667611135,667611136):continue
  if not (-270<p[0][0]<329 and -239<p[0][1]<228):continue
  main=i==667611128
  rise=.17 if not main else 1.95
  r=ribbon(b,p,lambda t,s,q,l:.326+rise*sin(pi*t),lambda *args:3.4 if main else 2.7,'deck',beam=.34,style='deck',anchors=list(range(6,90,9)) if main else [5,15,24],sample=1.24)
  routes.append(track(p,5.5))
  if main:
   A,D,N,Z,W,pt=r
   for j in range(1,len(A)):
    for s in (-1,1):b.beam('pier',pt(j-1,s*1.7,-.08),pt(j,s*1.7,-.08),.076)
    if j%10==0:lamp(pt(j,.89,1.09),44,.71)
 return routes
def make():
 return ruyi()+south()+footbridges()
