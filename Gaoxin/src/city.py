"""Blender 5.2. Run with --background --factory-startup -P Gaoxin/src/city.py -- render"""
import bpy,sys,json,math,random
from math import sin,cos,pi,hypot
from mathutils import Vector
from pathlib import Path
import numpy as np
root=Path(__file__).resolve().parents[1]
D=json.loads((root/'data/blocks.json').read_text('utf8'))
bpy.ops.wm.read_factory_settings(use_empty=True)
S=bpy.context.scene
S.unit_settings.system='METRIC'
def coll(name):
 c=bpy.data.collections.new(name);S.collection.children.link(c);return c
rig=coll('00   相机和定位   /   Cameras')
hero=coll('01   地标   /   Landmarks')
dy=coll('02   大源   /   Dayuan')
tf=coll('03   天府大道 · 软件园')
jc=coll('04   锦城湖 · 会展')
jr=coll('05   金融城 · 交子大道')
bg=coll('06   高新南区周边')
aux=coll('90   预览地面和植被   /   Preview only')
pivot=bpy.data.objects.new('基准   |   大源 104.047 E  30.5515 N',None)
rig.objects.link(pivot)
angle=math.radians(D['angle']);e,n=D['origin']
pivot.location=(e*cos(angle)-n*sin(angle),e*sin(angle)+n*cos(angle),0)
pivot.rotation_euler.z=angle
pivot['CRS']='AEQD WGS84 30.57N 103.95E | ZUUU runway frame | metres'
S['Attribution']='© OpenStreetMap contributors, ODbL 1.0 | Sichuan 2026-12-11 | building heights partially estimated'
def obj(name,data,c,loc=(0,0,0)):
 o=bpy.data.objects.new(name,data);c.objects.link(o);o.parent=pivot;o.location=loc;return o
M={}
def rgb(h):return tuple((int(h[i:i+2],16)/255)**2.2 for i in (0,2,4))+(1,)
for k,color in dict(sand='c7ac8f',ivory='ded7c9',brick='af8e79',glass='638090',silver='869ba4',blue='45677c',pearl='c5c4ba',roof='adafae',dark='737c80',edge='e4e3dd',gold='b49873',canopy='598295',ground='95a483',leaf0='597c40',leaf1='446743',leaf2='6d8a4f',leaf3='819c50').items():
 mat=M[k]=bpy.data.materials.new(k);mat.diffuse_color=rgb(color);mat.use_nodes=True
 nt=mat.node_tree;bs=nt.nodes.get('Principled BSDF')
 bs.inputs['Base Color'].default_value=rgb(color)
 bs.inputs['Roughness'].default_value=.32 if k in ('glass','silver','blue','canopy') else .82
 if k in ('glass','silver','blue','canopy'):bs.inputs['Metallic'].default_value=.25
 p=root/'data'/(k+'.png')
 if p.exists():
  tex=nt.nodes.new('ShaderNodeTexImage');tex.image=bpy.data.images.load(str(p));tex.location=(-400,300)
  nt.links.new(tex.outputs['Color'],bs.inputs['Base Color'])
class Shape:
 def __init__(self):
  self.v=[];self.f=[];self.uv=[];self.keys=[];self.ix=[]
 def face(self,ids,m,uv=None):
  if m not in self.keys:self.keys.append(m)
  self.ix.append(self.keys.index(m));self.f.append(ids)
  self.uv.extend(uv or [(0,0)]*len(ids))
 def layer(self,P,z):
  start=len(self.v)
  self.v.extend((x,y,z(x,y) if callable(z) else z) for x,y in P)
  return list(range(start,len(self.v)))
 def join(self,A,B,m):
  for j,a in enumerate(A):
   k=(j+1)%len(A);b=A[k];c=B[k];d=B[j]
   x,y,z=self.v[a];X,Y,Z=self.v[b];u=hypot(X-x,Y-y)/24
   r=24.8 if m in ('sand','ivory','brick') else 31.2
   self.face([a,b,c,d],m,[(0,z/r),(u,Z/r),(u,self.v[c][2]/r),(0,self.v[d][2]/r)])
 def block(self,P,z,h,m,roof='roof',top=None):
  A=self.layer(P,z);B=self.layer(top or P,h)
  self.face(A[::-1],'dark');self.join(A,B,m);self.face(B,roof)
 def finish(self,name,c,x,y):
  me=bpy.data.meshes.new(name);me.from_pydata(self.v,[],self.f)
  for key in self.keys:me.materials.append(M[key])
  me.polygons.foreach_set('material_index',np.array(self.ix,'i'))
  uv=me.uv_layers.new(name='UV',do_init=False);uv.uv.foreach_set('vector',np.array(self.uv,'f').ravel())
  return obj(name,me,c,(x,y,0))
def oval(w,d,num=40):
 return [(w*cos(2*pi*j/num),d*sin(2*pi*j/num)) for j in range(num)]
def rect(w,d):return [(-w,-d),(w,-d),(w,d),(-w,d)]
def scale(P,s):return [(x*s,y*s) for x,y in P]
def tower(b,sgn):
 last=None
 for z,fac,tx in [(0,1,'silver'),(9,1.01,'silver'),(55,1.035,'blue'),(117,1,'blue'),(171,.918,'blue'),(199,.84,'blue'),(215,.801,'silver'),(218,.81,'edge')]:
  row=b.layer([(x,y+sgn*2*(z/218)) for x,y in oval(24*fac,20.5*fac)],(lambda x,y:z-8+sgn*y*.43) if z>=215 else z)
  if last:b.join(last,row,tx)
  else:b.face(row[::-1],'dark')
  last=row
 b.face(row,'dark')
def global_center():
 b=Shape()
 def z(x,y):return 91+14*cos(pi*x/154)+10*cos(pi*y/126)+10*(y/218)**2+4*(x/253)**2
 def rectloop(w,d):
  return [(-w+2*w*i/48,-d) for i in range(48)]+[(w,-d+2*d*i/40) for i in range(40)]+[(w-2*w*i/48,d) for i in range(48)]+[(-w,d-2*d*i/40) for i in range(40)]
 last=None
 for w,d,h,m in [(216,181,0,'edge'),(216,181,12,'pearl'),(214,179,15,'edge'),(244,206,lambda x,y:z(x,y)-8,'glass'),(254,215,lambda x,y:z(x,y)-6,'edge'),(254,215,z,'edge')]:
  row=b.layer(rectloop(w,d),h)
  if last:b.join(last,row,m)
  else:b.face(row[::-1],'roof')
  last=row
 grid=[]
 for i in range(49):
  x=254*(i/24-1);grid.append(b.layer([(x,215*(j/20-1)) for j in range(41)],z))
 for i in range(48):
  for j in range(40):
   m='canopy' if (7<=i<41 and 5<=j<35) else 'edge'
   b.face([grid[i][j],grid[i+1][j],grid[i+1][j+1],grid[i][j+1]],m)
 for i in range(7,42,2):
  x=254*(i/24-1)
  a=b.layer([(x-.8,215*(j/20-1)) for j in range(5,36)],lambda x,y:z(x,y)+.6)
  c=b.layer([(x+.8,215*(j/20-1)) for j in range(5,36)],lambda x,y:z(x,y)+.6)
  for j in range(30):b.face([a[j],c[j],c[j+1],a[j+1]],'edge')
 o=b.finish('新世纪环球中心  |  Global Center',hero,*D['global_center']);o.rotation_euler.z=.025;o['Height source']='shape estimate'
global_center()
for i,name,h,src,m,P,x,y in D['build']:
 c=dy if -1640<x<1020 and -1530<y<1310 else tf if 1020<=x<2770 and y<1360 else jc if 1310<=y<3040 else jr if 3040<=y<4970 and -220<x<3040 else bg
 b=Shape();Q=[(u-x,v-y) for u,v in P]
 if i in (475895964,475895965):
  tower(b,1 if i==475895965 else -1);c=hero
 elif i==1350939748:
  last=None
  for z,r in [(0,14),(13,14),(32,18),(52,17),(62,14),(64,13)]:
   row=b.layer(oval(r,r*1.17),z)
   if last:b.join(last,row,'silver' if z<64 else 'edge')
   last=row
  b.face(row,'roof');name='大源公园南侧 · 圆楼示意';c=hero
 elif 305255521<=i<=305255526:
  r=max(abs(v) for u,v in Q);s=1 if i<305255524 else -1
  b.block(Q,0,lambda u,v:h*(.45+.55*max(0,1-((s*v/r+1)/2)**2)**.65),'silver','edge');c=hero
 elif i==305255527:
  b.block(oval(39,61),0,19,'glass','gold',oval(45,65));b.block(oval(45,65),19,22,'edge','gold',oval(44,64));c=hero
 else:
  b.block(Q,0,h,m,'dark' if i%4==0 else 'roof')
  if h>32:
   b.block(scale(Q,1.009),h-.65,h+.4,'edge','roof')
   if h>45:
    b.block(scale(Q,.45),h+.4,h+min(4.5,h*.046),'dark','roof')
 o=b.finish((name or ('住宅' if m in ('sand','ivory','brick') else '楼宇'))+' · '+str(i),c,x,y)
 o['osm_way']=str(i);o['Height source']=src;o['height_m']=h
print('Buildings ready',flush=True)
x,y,X,Y=D['bounds']
b=Shape();b.face(b.layer([(x,y),(X,y),(X,Y),(x,Y)],-.16),'ground',[(0,0),(1,0),(1,1),(0,1)])
b.finish('道路 · 公园 · 水系 | OSM',aux,0,0)
b=Shape();b.block(rect(30000,30000),-2,-1,'leaf2','leaf2');b.finish('远景底面',aux,0,0)
random.seed(62)
for batch in range(0,len(D['trees']),6000):
 trees=D['trees'][batch:batch+6000];cnt=len(trees)
 v=np.array([(0,0,2.7),(1,0,1.7),(0,1,1.6),(-1,0,1.7),(0,-1,1.6),(0,0,.02)],'f')
 tri=np.array([[0,1,2],[0,2,3],[0,3,4],[0,4,1],[5,2,1],[5,3,2],[5,4,3],[5,1,4]],'i')
 p=np.array(trees,'f');t=v[None]*p[:,None,2:3];t[:,:,:2]+=p[:,None,:2]
 me=bpy.data.meshes.new('Canopy')
 me.vertices.add(cnt*6);me.vertices.foreach_set('co',t.ravel())
 me.loops.add(cnt*24);me.loops.foreach_set('vertex_index',(tri[None]+np.arange(cnt,dtype='i')[:,None,None]*6).ravel())
 for j in range(4):me.materials.append(M['leaf'+str(j)])
 me.polygons.add(cnt*8);me.polygons.foreach_set('loop_start',np.arange(cnt*8,dtype='i')*3)
 me.polygons.foreach_set('material_index',np.random.default_rng(batch).integers(0,4,cnt,dtype='i').repeat(8));me.polygons.foreach_set('use_smooth',np.ones(cnt*8,dtype=bool))
 me.update(calc_edges=True);obj('行道树与公园 · %02d'%(batch//6000),me,aux)
S.render.engine='CYCLES';S.cycles.samples=10;S.cycles.max_bounces=3;S.cycles.use_denoising=True
S.world=bpy.data.worlds.new('成都 · 日光');S.world.use_nodes=True
sky=S.world.node_tree.nodes.get('Background');sky.inputs[0].default_value=(.59,.76,1,1);sky.inputs[1].default_value=.69
sun=bpy.data.lights.new('下午','SUN');sun.energy=3.7;sun.angle=.1;sun.color=(1,.875,.72)
obj('太阳',sun,rig).rotation_euler=Vector((.75,.46,-.88)).to_track_quat('-Z','Y').to_euler()
S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast'
S.render.resolution_x=1600;S.render.resolution_y=900;S.render.resolution_percentage=100
S.use_nodes=True
# Atmospheric perspective from the camera depth.
S.view_layers[0].use_pass_mist=True;S.world.mist_settings.start=100;S.world.mist_settings.depth=6200;S.world.mist_settings.falloff='LINEAR'
nt=bpy.data.node_groups.new('航空透视','CompositorNodeTree');S.compositing_node_group=nt
nt.interface.new_socket(name='Image',in_out='OUTPUT',socket_type='NodeSocketColor')
def node(t,x):
 n=nt.nodes.new(t);n.location=(x,0);return n
rl=node('CompositorNodeRLayers',-540);mul=node('ShaderNodeMath',-290);mul.operation='MULTIPLY';mul.inputs[1].default_value=.64
mix=node('ShaderNodeMix',-50);mix.data_type='RGBA';mix.inputs[7].default_value=(.57,.72,.88,1)
out=node('NodeGroupOutput',250)
for a,b in [(rl.outputs['Mist'],mul.inputs[0]),(mul.outputs[0],mix.inputs[0]),(rl.outputs['Image'],mix.inputs[6]),(mix.outputs[2],out.inputs[0])]:nt.links.new(a,b)
def camera(k,loc,look,lens):
 data=bpy.data.cameras.new(k);o=obj(k,data,rig,loc)
 o.rotation_euler=(Vector(look)-Vector(loc)).to_track_quat('-Z','Y').to_euler();data.clip_end=60000;data.lens=lens;return o
cams={
 'Dayuan':camera('01  大源中央公园 · 向东',(-415,-140,280),(130,18,36),30),
 'South':camera('02  大源至金融城 · 向北',(-330,-1440,1350),(720,1220,0),34),
 'Finance':camera('03  金融城 · 双子塔',(2190,3540,345),(1430,3730,77),36),
 'Global':camera('04  环球中心 · 锦城湖',(595,1780,355),(1270,2210,48),38)}
S.camera=cams['Dayuan']
bpy.context.view_layer.update()
for a in bpy.context.screen.areas:
 if a.type=='VIEW_3D':
  sp=a.spaces.active;sp.clip_end=55000;sp.clip_start=.2;sp.overlay.show_overlays=False
  sp.region_3d.view_rotation=S.camera.matrix_world.to_quaternion();sp.region_3d.view_location=pivot.matrix_world@Vector((130,18,36));sp.region_3d.view_distance=880
  sp.shading.color_type='MATERIAL';sp.shading.show_cavity=True;sp.shading.cavity_type='WORLD';sp.shading.show_shadows=True
bpy.ops.file.pack_all();bpy.context.preferences.filepaths.save_version=0
bpy.ops.wm.save_as_mainfile(filepath=str(root/'Gaoxin-Draft.blend'),compress=True)
if 'render' in sys.argv:
 pr=bpy.context.preferences.addons['cycles'].preferences;pr.compute_device_type='OPTIX';pr.refresh_devices()
 for d in pr.devices:d.use=d.type=='OPTIX'
 S.cycles.device='GPU'
 for k,cam in cams.items():
  S.camera=cam;S.render.filepath=str(root/'views'/(k+'.jpg'));S.render.image_settings.file_format='JPEG';S.render.image_settings.quality=95
  bpy.ops.render.render(write_still=True)
