"""North-east LED screen, freestanding roof letters and oval light well."""
from core import *
def facade(b,x,y):
 def arc(a,r=16.73):
  return (x+cos(a)*r,y+sin(a)*(r+.21))
 start=-.025;end=1.605
 for j in range(32):
  a=start+(end-start)*j/32;t=start+(end-start)*(j+1)/32
  A=arc(a);T=arc(t)
  b.edge('pale',A,T,8.32,25.34,2.5,-.71)
  for z in (8.38,9.79,23.78,25.11):
   b.edge('rosegold',A,T,z,z+.084,.58,.34)
  b.edge('shadowed',arc(a,17.37),arc(t,17.37),10.01,23.46,.31)
  b.face('saiho',[(*arc(a,17.57),10.28),(*arc(t,17.57),10.28),(*arc(t,17.57),23.21),(*arc(a,17.57),23.21)],
    [(j/32,0),((j+1)/32,0),((j+1)/32,1),(j/32,1)])
  if not j%8:lamp((*arc(a,18.39),9.19),89,1.54,(1,.43,.22))
 for a in np.linspace(-.3,1.92,28)[:-1]:
  t=a+2.22/27
  b.wall('glacier',arc(a,15.91),arc(t,15.91),25.34,35.81)
  b.beam('alum',(*arc(a,15.94),25.29),(*arc(a,15.94),35.9),.125,.16)
  for z in (27.73,30.1,33.01,35.7):b.edge('alum',arc(a,15.96),arc(t,15.96),z,z+.11,.154)
  b.edge('shadowed',arc(a,15.94),arc(t,15.94),35.81,36.08,.56)
  b.edge('lineblue',arc(a,16.19),arc(t,16.19),35.88,35.949,.135)
 for j,ch in enumerate('SAIHO'):
  a=.841+(j-2)*.208
  A=arc(a-.094,16.64);C=arc(a+.094,16.64)
  if ch!='A':sign(b,'neonred',ch,A,C,32.52,2.94,.26,.06)
  else:
   for s in [-1,1]:b.beam('neonred',(*arc(a+.076*s,16.94),31.1),(*arc(a,16.94),33.97),.516,.437)
  b.beam('metal',(*arc(a,15.77),32.52),(*arc(a,16.66),32.52),.124,.18)
def dome(b,x,y,h,rx=16.8,ry=12.5):
 def pt(a,r):return x+cos(a)*rx*r,y+sin(a)*ry*r,h+.65+4.2*(1-r*r)
 b.mass('alum',Polygon(oval((x,y),rx+.21,ry+.21)),h,h+.67,'sill')
 for j in range(48):
  a=j*pi/24;t=(j+1)*pi/24
  for r in [.25,.5,.75,1]:
   b.face('clearblue' if j%6 else 'glacier',[pt(a,r-.25),pt(a,r),pt(t,r),pt(t,r-.25)])
   b.beam('china',pt(a,r),pt(t,r),.111,.118)
   if not j%2:b.beam('alum',pt(a,r-.25),pt(a,r),.118,.141)
 b.pipe('china',(x,y,h+4.64),(x,y,h+5.04),1.97,num=24)
