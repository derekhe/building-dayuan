"""Generate local geometry for the Blender handoff. Run from the ZUUU working directory."""
from core import *
import langshi,commerce,park,flower,streets,entry,context,southern
def ground(holes):
 openings=sh.union_all([af.translate(entry.opening(),-631.5,184.8),*holes])
 a,b,c,d=D['bounds']
 g=box(a,b,c,d).difference(openings)
 pts=[]
 for t in sh.constrained_delaunay_triangles(g).geoms:
  pts.extend([(x,y,-.16,(x-a)/(c-a),(y-b)/(d-b)) for x,y in list(sh.orient_polygons(t).exterior.coords)[:3]])
 np.save(TMP/'ground.npy',np.array(pts,'f'))
def main():
 langshi.make();commerce.make()
 holes=park.make()
 flower.make();streets.make();context.make();southern.make()
 ground(holes)
 export();info()
if __name__=='__main__':main()
