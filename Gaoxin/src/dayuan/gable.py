"""Warm rendered end walls at the SE corner and along Tianfu Second Street."""
from core import *
def endwall(b,a,c,n,z,f,m,j,word=False):
 h=z+f*m;l=dist(a,c)
 def q(t):return lerp(a,c,t)
 def band(mat,s,t,u,v,depth=.14):
  b.edge(mat,q(s),q(t),u,v,depth,.5*depth)
 b.wall('plaster',a,c,z,h)
 band('stoneblue',.003,.998,z,z+f*3.2,.19)
 if j in (3,4):
  for flip in (False,True):
   def r(x):return 1-x if flip else x
   band('stoneblue',r(.004),r(.282),z,h,.27)
   band('shadowed',r(.037),r(.157),z,h-.46,.32)
   b.wall('langpane',q(r(.044)),q(r(.141)),z,h-.37,.08333,m/12,.346,.333333)
   b.wall('langpane',q(r(.208)),q(r(.263)),z,h-.37,.08333,m/12,.314,.5)
   band('china',r(.283),r(.344),z,h+1.02,.46)
  # Main tan wall, with two cream returns set proud of the side windows.
  H=h+4.34
  band('palm',.34,.66,z,H,.72)
  for lo in (.307,.642):band('limestone',lo,lo+.054,z,H+.84,1.04)
  band('china',.307,.696,H,H+.621,1.06)
  band('travertine',.307,.696,H-.71,H+.21,1.06)
  if word:
   sign(b,'shadowed','LANDSEA 朗诗',a,c,H-.215,.397,.054,1.1)
   for idx,ch in enumerate('朗诗熙华府'):
    sign(b,'stoneblue',ch,a,c,H-3.32-idx*2.81,2.18,.237,.75)
    sign(b,'alum',ch,a,c,H-3.26-idx*2.81,2.085,.074,.986)
   lamp((*add(q(.5),n,2.7),H-1.62),190,1.15,(.8,.83,1))
  for k in range(m):
   for s in (.281,.696):
    b.wall('frame',q(s),q(s+.025),z+f*k+.87,z+f*k+2.06,1,1,.523)
  # Sloped crown on the outer wing.
  b.face('travertine',[(*q(.69),h),(*q(1),h),(*q(1),h+2.63),(*q(.69),h+1.24)])
  b.beam('plaster',(*q(.69),h+1.23),(*q(1),h+2.63),.84,.224)
 else:
  band('limestone',.058,.942,z+f*3.2,h+1.95,.39)
  band('shadowed',.009,.19,z,h+1.35,.47)
  b.wall('langpane',q(.053),q(.151),z,h,.083333,m/12,.477)
  band('palm',.479,.515,z,h+1.95,.48)
  band('china',.868,.938,z,h+2.74,.83)
  band('stoneblue',.938,1,z,h+.45,.24)
  band('alabaster',.058,.942,h+1.95,h+2.23,.71)
