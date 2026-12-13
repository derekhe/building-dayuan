import mesh,entry,residential,retail,district
from mesh import *
def main():
 retail.make();entry.make()
 residential.housing();residential.neighbours()
 district.make()
 # Re-triangulate only the contextual ground around the sunken court.
 g=box(*D['bounds']).difference(af.translate(entry.opening(),OX,OY))
 a,b,c,d=D['bounds']
 tri=[]
 for item in sh.constrained_delaunay_triangles(g).geoms:
  tri.extend([(x,y,-.16,(x-a)/(c-a),(y-b)/(d-b)) for x,y in list(sh.orient_polygons(item).exterior.coords)[:3]])
 np.save(TMP/'ground.npy',np.array(tri,'f'))
 export()
if __name__=='__main__':main()
