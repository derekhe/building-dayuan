"""Blender 5.2: --background --factory-startup --python-exit-code 1 -P .../blend.py -- [save] [quick] [Aerial Entry Dusk ...]"""
import bpy,sys,json,math,random
from pathlib import Path
from math import sin,cos,pi,sqrt
import numpy as np
from mathutils import Vector
base=Path(__file__).resolve().parents[2]
root=base/'data/Luzhouli';tmp=base/'work/lz'
args=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []
layout=json.loads((tmp/'layout.json').read_text('utf8'))
palette=json.loads((root/'palette.json').read_text('utf8'))
bpy.ops.wm.open_mainfile(filepath=str(base/'Gaoxin-Draft.blend'),load_ui=False)
S=bpy.context.scene
parent=next(o for o in S.objects if o.name.startswith('基准'))
ox,oy=layout['offset']
def collection(name,up):
 c=bpy.data.collections.new(name);up.children.link(c);return c
district=collection('07  建发鹭洲里  |  CITY WALK',S.collection)
groups={k:collection(k,district) for k in sorted(set(u['group'] for u in layout['items']))}
green=collection('07  预览  |  林荫与绿植',district)
rig=collection('00  机位与灯光  |  1 日景 · 100 蓝调',district)
def instance(name,data,group,loc=(0,0,0),p=None):
 ob=bpy.data.objects.new(name,data);group.objects.link(ob)
 ob.parent=p if p is not None else origin;ob.location=loc
 return ob
origin=instance('鹭洲里基准  |  ENU metres',None,rig,(ox,oy,0),parent)
origin['WGS84 lon']=layout['lon'];origin['WGS84 lat']=layout['lat']
origin['coverage']='天府二街 · 富华北路 · 荣华南路  /  Terrain and road surfaces are for preview only'
origin['attribution']='© OpenStreetMap contributors, ODbL 1.0. Site detail approximated from public project references.'
remove=set(map(str,layout['replace']))
old=[o for o in S.objects if o.get('osm_way') in remove]
assert len(old)==len(remove),(len(old),len(remove))
bpy.data.batch_remove(old)
def assignmesh(name,pos,idx,counts,mats,mi,tex=None):
 me=bpy.data.meshes.new(name)
 me.vertices.add(len(pos));me.vertices.foreach_set('co',np.ascontiguousarray(pos,'f').ravel())
 me.loops.add(idx.size);me.loops.foreach_set('vertex_index',np.ascontiguousarray(idx,'i').ravel())
 me.polygons.add(len(counts));me.polygons.foreach_set('loop_start',np.cumsum(counts,dtype='i')-counts)
 for mat in mats:me.materials.append(mat)
 me.polygons.foreach_set('material_index',np.ascontiguousarray(mi,'i').ravel())
 me.update(calc_edges=True)
 if tex is not None:
  uv=me.uv_layers.new(name='UV',do_init=False)
  uv.uv.foreach_set('vector',np.ascontiguousarray(tex,'f').ravel())
 return me
ground=next(o for o in S.objects if o.name.startswith('道路 · 公园'))
v=np.load(tmp/'ground.npy')
ground.data=assignmesh('底图 · 下沉广场开孔',v[:,:3],np.arange(len(v),dtype='i'),np.full(len(v)//3,3,'i'),[ground.data.materials[0]],np.zeros(len(v)//3,'i'),v[:,3:])
next(o for o in S.objects if o.name.startswith('远景底面')).location.z=-10
# Keep all original tree proxies outside the upgraded block.
for ob in [o for o in S.objects if o.name.startswith('行道树与公园')]:
 me=ob.data;pts=np.empty(len(me.vertices)*3,'f');me.vertices.foreach_get('co',pts)
 pts=pts.reshape(-1,6,3);x=pts[:,0,0]-ox;y=pts[:,0,1]-oy
 keep=~((x>-482)&(x<351)&(y>-408)&(y<300))
 if keep.all():continue
 mi=np.empty(len(me.polygons),'i');me.polygons.foreach_get('material_index',mi)
 ind=np.empty(len(me.loops),'i');me.loops.foreach_get('vertex_index',ind)
 n=int(keep.sum())
 ix=(ind[:24][None,:]+np.arange(n,dtype='i')[:,None]*6).ravel()
 ob.data=assignmesh('保留树冠',pts[keep].reshape(-1,3),ix,np.full(n*8,3,'i'),list(me.materials),mi.reshape(-1,8)[keep])
 ob.data.polygons.foreach_set('use_smooth',np.ones(n*8,dtype=bool))
def anim(socket,dusk,day=0):
 for k,v in [(1,day),(100,dusk)]:
  socket.default_value=v;socket.keyframe_insert(data_path='default_value',frame=k)
def linear(s):
 return tuple((int(s[i:i+2],16)/255)**2.2 for i in (0,2,4))+(1,)
def material(k):
 d=palette[k];m=bpy.data.materials.new('LZ | '+k)
 m.diffuse_color=linear(d['color']);m.use_nodes=True
 nt=m.node_tree;bs=nt.nodes.get('Principled BSDF')
 bs.inputs['Base Color'].default_value=m.diffuse_color
 bs.inputs['Roughness'].default_value=d['rough'];bs.inputs['Metallic'].default_value=d['metal']
 def tex(file,y):
  t=nt.nodes.new('ShaderNodeTexImage');t.location=(-590,y)
  t.image=bpy.data.images.load(str(root/file),check_existing=True)
  return t.outputs[0]
 if 'tex' in d:
  basecolor=tex(d['tex'],300);nt.links.new(basecolor,bs.inputs['Base Color'])
  if k in ('asphalt','paving','grass','rock','garden','vertical','walk','deck','rooftex'):
   bump=nt.nodes.new('ShaderNodeBump');bump.location=(-240,-105)
   bump.inputs['Strength'].default_value=.29;bump.inputs['Distance'].default_value=.06 if k=='vertical' else .024
   nt.links.new(basecolor,bump.inputs['Height']);nt.links.new(bump.outputs[0],bs.inputs['Normal'])
 if d['light']>0:
  if 'tex' in d:nt.links.new(tex(d['emit'],-110) if 'emit' in d else basecolor,bs.inputs['Emission Color'])
  else:bs.inputs['Emission Color'].default_value=m.diffuse_color
  anim(bs.inputs['Emission Strength'],d['light'],d['day'])
 if k.startswith('leaf'):
  n=nt.nodes.new('ShaderNodeTexNoise');n.location=(-800,45)
  n.inputs['Scale'].default_value=32;n.inputs['Detail'].default_value=3.8
  colors=nt.nodes.new('ShaderNodeValToRGB');colors.location=(-551,230)
  for step,pos,factor in [(0,.27,.36),(1,.72,1.58)]:
   e=colors.color_ramp.elements[step];e.position=pos;e.color=tuple(min(1.,x*factor) for x in m.diffuse_color[:3])+(1.,)
  bump=nt.nodes.new('ShaderNodeBump');bump.location=(-226,-60)
  bump.inputs['Strength'].default_value=.58;bump.inputs['Distance'].default_value=.11
  nt.links.new(n.outputs[0],colors.inputs[0]);nt.links.new(colors.outputs[0],bs.inputs['Base Color'])
  nt.links.new(n.outputs[0],bump.inputs['Height']);nt.links.new(bump.outputs[0],bs.inputs['Normal'])
 return m
M={k:material(k) for k in palette}
for desc in layout['items']:
 with np.load(tmp/desc['file']) as a:
  pos=a['pos'];centre=(pos.min(0)+pos.max(0))/2
  me=assignmesh(desc['name'],pos-centre,a['idx'],a['counts'],[M[k] for k in desc['materials']],a['mat'],a['tex'])
 if me.validate(verbose=False):print('Validated',desc['name'],flush=True)
 ob=instance(desc['name'],me,groups[desc['group']],centre)
 if desc['osm']:ob['OSM ways']=', '.join(map(str,desc['osm']))
 if desc['notes']:ob['Source']=desc['notes']
 ob['triangles']=desc['tri']
print('Loaded architectural meshes',flush=True)
# Procedural clustered broadleaf trees. Native linked duplicates avoid 2,000 unique meshes.
def tree_template(j):
 rng=random.Random(j+632)
 vs=[];faces=[];mat=[]
 def add(points,mi):
  faces.append(tuple(points));mat.append(mi)
 def twig(a,b,r):
  k=len(vs)
  for v,rad in [(a,r),(b,.55*r)]:
   vs.extend([(v[0]+rad*cos(i*pi/3),v[1]+rad*sin(i*pi/3),v[2]) for i in range(6)])
  for i in range(6):
   c=k+i;d=k+(i+1)%6;add((c,d,d+6,c+6),0)
 def crown(x,y,z,s,clr):
  # Gently irregular layered rings, shaded smooth.
  k=len(vs);n=8
  for a,r in [(-.84,.55),(-.26,.97),(.33,.93),(.84,.53)]:
   for i in range(n):
    t=i*2*pi/n+.38*a;f=s*r*rng.uniform(.76,1.23)
    vs.append((x+cos(t)*f,y+sin(t)*f,z+s*(a+rng.uniform(-.19,.19))))
  add(range(k+n-1,k-1,-1),clr);add(range(k+3*n,k+4*n),clr)
  for l in range(3):
   for i in range(n):
    A=k+l*n+i;B=k+l*n+(i+1)%n;add([A,B,B+n,A+n],clr)
 twig((0,0,0),(0,0,1.89),.066)
 color=[3,1,3,2,6,7,1,3][j]
 for i in range(9):
  t=2*pi*i/9+.8;h=rng.uniform(1.14,2.13)
  p=(cos(t)*.61,sin(t)*.61,h)
  twig((0,0,.84),p,.033)
  crown(*p,rng.uniform(.41,.58),color if i%4 else rng.choice([1,2,3,6,7,8]))
  # Clusters of individual leaf planes soften near crowns, reused by every instance.
  for _ in range(70):
   th=rng.uniform(0,2*pi);a=rng.uniform(-1.18,1.19)
   r=rng.uniform(.43,.621);R=r*cos(a);u=p[0]+R*cos(th);v=p[1]+R*sin(th);z=h+r*sin(a)
   w=rng.uniform(.028,.077);k=len(vs)
   vs.extend([(u-w,v+w*.3,z),(u+w*.47,v-w,z+w*.43),(u+w,v+w*.44,z+w*.8),(u-w*.2,v+w,z+w*.68)])
   add([k,k+1,k+2,k+3],rng.choice([1,2,3,color,color,color,8]))
  for k in range(3):
   f=t+rng.uniform(-.64,.64)
   crown(p[0]+.31*cos(f),p[1]+.31*sin(f),p[2]+rng.uniform(-.35,.41),rng.uniform(.2,.33),color)
 for i in range(5):
  f=i*2*pi/5
  crown(cos(f)*.31,sin(f)*.31,rng.uniform(1.92,2.26),rng.uniform(.45,.67),color)
 me=bpy.data.meshes.new('街树 %d'%j);me.from_pydata(vs,[],faces)
 for k in ['trunk']+['leaf'+str(i) for i in range(8)]:me.materials.append(M[k])
 me.polygons.foreach_set('material_index',np.asarray(mat,'i'))
 me.polygons.foreach_set('use_smooth',np.ones(len(mat),dtype=bool))
 return me
trees=[tree_template(j) for j in range(8)]
random.seed(18)
for j,(x,y,z,r,t,k) in enumerate(layout['trees']):
 ob=instance('林荫 %04d'%j,trees[k],green,(x,y,z));ob.rotation_euler.z=random.random()*6.28
 ob.scale=(r,r*random.uniform(.78,1.16),r*random.uniform(.88,1.19))
for j,(p,w,r,c) in enumerate(layout['lights']):
 l=bpy.data.lights.new('街区灯光 %02d'%j,'POINT');l.color=c;l.shadow_soft_size=r
 for f,e in [(1,w*.004),(100,w)]:
  l.energy=e;l.keyframe_insert(data_path='energy',frame=f)
 instance(l.name,l,rig,p)
sun=next(o for o in S.objects if o.type=='LIGHT' and o.data.type=='SUN')
sun.rotation_euler=Vector((-.86,-.47,-1.02)).to_track_quat('-Z','Y').to_euler()
sun.data.color=(1,.856,.703);sun.data.angle=.105
for frame,energy in [(1,4.05),(100,.018)]:
 sun.data.energy=energy;sun.data.keyframe_insert(data_path='energy',frame=frame)
bg=S.world.node_tree.nodes.get('Background')
anim(bg.inputs[0],(.225,.392,.75,1),(.57,.742,1.0,1));anim(bg.inputs[1],.36,.72)
# A sky gradient visible to the camera only, with a bright horizon.
nt=S.world.node_tree
def worldnode(k,x,y):
 n=nt.nodes.new(k);n.location=(x,y);return n
coord=worldnode('ShaderNodeTexCoord',-1310,30);spl=worldnode('ShaderNodeSeparateXYZ',-1090,30)
ramp=worldnode('ShaderNodeValToRGB',-861,30);ramp.color_ramp.elements[0].color=(.93,.94,.99,1);ramp.color_ramp.elements[1].position=.65;ramp.color_ramp.elements[1].color=(.16,.45,.89,1)
sky=worldnode('ShaderNodeBackground',-470,45);path=worldnode('ShaderNodeLightPath',-600,430);mix=worldnode('ShaderNodeMixShader',95,210)
bg.location=(-221,371)
out=nt.nodes.get('World Output');out.location=(352,280)
for a,c in [(coord.outputs['Generated'],spl.inputs[0]),(spl.outputs['Z'],ramp.inputs[0]),(ramp.outputs[0],sky.inputs[0]),(path.outputs['Is Camera Ray'],mix.inputs[0]),(bg.outputs[0],mix.inputs[1]),(sky.outputs[0],mix.inputs[2]),(mix.outputs[0],out.inputs[0])]:nt.links.new(a,c)
anim(sky.inputs[1],.245,1.53)
S.world.mist_settings.start=208;S.world.mist_settings.depth=4350
nt=S.compositing_node_group
mixrgb=next(n for n in nt.nodes if n.type=='MIX')
anim(mixrgb.inputs[7],(.051,.084,.155,1),(.57,.72,.88,1))
S.frame_start=1;S.frame_end=100
S.timeline_markers.new('日景 | Day',frame=1);S.timeline_markers.new('蓝调 | Dusk',frame=100)
cams={}
def camera(k,name,pos,aim,lens,shift=0):
 data=bpy.data.cameras.new(name);ob=instance(name,data,rig,pos)
 ob.rotation_euler=(Vector(aim)-Vector(pos)).to_track_quat('-Z','Y').to_euler()
 data.lens=lens;data.clip_start=.10;data.clip_end=45000;data.shift_y=shift
 cams[k]=(ob,aim)
def front(u,v,z):return ((v-u)/sqrt(2),(v+u)/sqrt(2),z)
camera('Aerial','A  鹭洲里 · 街区鸟瞰',(220,308,275),(-96,-72,31),38)
camera('Entry','B  主入口 · 绿墙与连桥',front(1,68,13.5),front(0,-2,10.33),30)
camera('Dusk','C  蓝调 · 天府二街',(70,147,75),(-60,-9,12),33)
camera('Walk','D  门前 · 水景',front(0,52,4.36),front(0,1,10.13),26.4)
camera('Street','E  天府二街 · 低空',(-238,112,81),(-90,-36,24),32)
camera('Top','F  街区 · 俯视',(-110,-95,735),(-110,-75,12),39.25)
camera('East','G  邻里 · 伊藤与世豪',(306,278,307),(-32,-85,28),31)
camera('Court','H  二层步廊',(-55,-24,16.5),(-136,-25,6.2),28)
camera('West','I  富华北路 · 西侧屋顶',(-423,-245,172),(-133,-107,39),35)
S.render.engine='CYCLES'
S.cycles.samples=24;S.cycles.max_bounces=4;S.cycles.diffuse_bounces=2;S.cycles.glossy_bounces=3;S.cycles.use_denoising=True;S.cycles.sample_clamp_indirect=4.2;S.cycles.use_adaptive_sampling=True
S.render.resolution_x=1920;S.render.resolution_y=1080;S.render.resolution_percentage=100
S.render.image_settings.file_format='JPEG';S.render.image_settings.quality=96
S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast'
S.view_settings.exposure=.17
S.render.filepath='//views/Luzhouli/'
S.frame_set(1);S.camera,aim=cams['Aerial'];bpy.context.view_layer.update()
for a in bpy.context.screen.areas:
 if a.type=='VIEW_3D':
  sp=a.spaces.active;sp.clip_end=55000;sp.clip_start=.15;sp.overlay.show_overlays=False
  sp.region_3d.view_rotation=S.camera.matrix_world.to_quaternion()
  sp.region_3d.view_location=origin.matrix_world@Vector(aim);sp.region_3d.view_distance=635
  sp.shading.color_type='MATERIAL';sp.shading.show_cavity=True;sp.shading.cavity_type='WORLD';sp.shading.show_shadows=True
S['Luzhouli']='1 日景 / 100 蓝调。预览道路、树木、灯具和车辆独立分组。按地标资料估建，未实测。'
if 'save' in args:
 bpy.data.orphans_purge(do_recursive=True)
 bpy.ops.file.pack_all();bpy.context.preferences.filepaths.save_version=0
 bpy.ops.wm.save_as_mainfile(filepath=str(base/'Gaoxin-Luzhouli.blend'),compress=True)
pr=bpy.context.preferences.addons['cycles'].preferences;pr.compute_device_type='OPTIX';pr.refresh_devices()
for d in pr.devices:d.use=d.type=='OPTIX'
if any(d.use for d in pr.devices):S.cycles.device='GPU'
print('Ready',S.cycles.device,flush=True)
S.render.use_persistent_data=True
for k in args:
 if k not in cams:continue
 S.frame_set(100 if k in ('Dusk','Walk') else 1)
 S.camera=cams[k][0]
 small='quick' in args
 S.cycles.samples=(5 if small else 24 if S.frame_current==1 else 36)
 S.render.resolution_x,S.render.resolution_y=(1088,612) if small else (2080,1170)
 S.render.filepath=str((tmp if small else base/'views/Luzhouli')/(('rev-' if small else '')+k+'.jpg'))
 print('Rendering',k,flush=True)
 bpy.ops.render.render(write_still=True)
