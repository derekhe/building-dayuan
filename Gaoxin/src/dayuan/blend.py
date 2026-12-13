"""Load the preserved Luzhouli .blend, replace target objects only, pack new materials and render selected cameras."""
from pathlib import Path
import math, sys, json, random
from math import pi,sin,cos
from mathutils import Vector
import bpy
import numpy as np
BASE=Path(__file__).resolve().parents[2];TMP=BASE/'work/dy';OUT=BASE/'data/Dayuan'
args=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []
quick='quick' in args
data=json.loads((TMP/'layout.json').read_text('utf8'))
full=314049404 in data.get('land',[]) or any(u['group'].startswith('06 ') for u in data['items'])
bpy.ops.wm.open_mainfile(filepath=str(BASE/'Gaoxin-Luzhouli.blend'),load_ui=False)
S=bpy.context.scene
origin=next(o for o in S.objects if o.name.startswith('基准'))
def coll(up,name):
 c=bpy.data.collections.new(name);up.children.link(c);return c
district=coll(S.collection,'08  大源 · 四处精建  |  Dayuan')
groups={k:coll(district,k) for k in sorted({u['group'] for u in data['items']})}
env=coll(district,'11  预览  |  乔木与夜景')
district.color_tag='COLOR_04'
for key,c in groups.items():
 i=int(key[:2])
 c.color_tag='COLOR_04' if i<=9 else 'COLOR_08' if i==10 else 'COLOR_05'
 c['用途']='重点建筑与地景' if i<=9 else '仅供预览' if i==10 else '周边配景'
canopy=coll(env,'乔木 · 共享 8 套网格')
lightset=coll(env,'夜景 · 局部光源')
env.color_tag='COLOR_08'
rig=coll(district,'00  相机  |  第 1 帧日景 · 100 帧蓝调')
def ob(name,block,c,loc):
 o=bpy.data.objects.new(name,block);c.objects.link(o)
 o.parent=origin;o.location=loc;return o
def mesh(name,pos,idx,counts,mats,mi,uv=None):
 me=bpy.data.meshes.new(name)
 me.vertices.add(len(pos));me.vertices.foreach_set('co',np.ascontiguousarray(pos,dtype='f').ravel())
 me.loops.add(idx.size);me.loops.foreach_set('vertex_index',np.ascontiguousarray(idx,dtype='i').ravel())
 me.polygons.add(len(counts));me.polygons.foreach_set('loop_start',np.cumsum(counts,dtype='i')-counts)
 for m in mats:me.materials.append(m)
 me.polygons.foreach_set('material_index',np.ascontiguousarray(mi,dtype='i').ravel())
 me.update(calc_edges=True)
 if uv is not None:
  u=me.uv_layers.new(name='UV',do_init=False)
  u.uv.foreach_set('vector',np.ascontiguousarray(uv,dtype='f').ravel())
 if me.validate(verbose=False):print('Cleaned',name,flush=True)
 return me
oldids=set(map(str,data['replace']))
purge=[];matched=set()
def affected(x,y):
 inside=((x>-864)&(x<-556)&(y>260)&(y<488))|((x>-569)&(x<-326)&(y>-24)&(y<231))
 if full:inside=inside|((x>-421)&(x<-324)&(y>-229)&(y<-23))|((x>-277)&(x<326)&(y>-252)&(y<239))|((x>-139)&(x<129)&(y>-383)&(y<-238))|((x>-279)&(x<452)&(y>230)&(y<455))|((x>180)&(x<455)&(y>-196)&(y<238))|((x>-281)&(x<374)&(y>-277)&(y<-232))
 return inside
for o in list(S.objects):
 ids={o.get('osm_way','')}|set(o.get('OSM ways','').split(', '))
 if ids&oldids:
  matched.update(ids&oldids);purge.append(o)
 elif o.name.startswith('林荫 ') and o.type=='MESH':
  x,y,z=o.location
  if affected(x-631.5,y+184.8):purge.append(o)
 elif o.name.startswith('周边绿带 · 口袋公园'):
  # Retain adjacent site paving. Remove only raised props under the replacement layouts.
  me=o.data;v=np.empty(len(me.vertices)*3,'f');me.vertices.foreach_get('co',v);v=v.reshape(-1,3)
  co=v+np.array(o.location)[None,:];co+=np.array([-631.5,184.8,0])
  idx=np.empty(len(me.loops),'i');me.loops.foreach_get('vertex_index',idx)
  starts=np.empty(len(me.polygons),'i');me.polygons.foreach_get('loop_start',starts)
  size=np.diff(np.r_[starts,len(idx)]).astype('i')
  inzone=affected(co[:,0],co[:,1])&(co[:,2]>.10)
  keep=np.maximum.reduceat(inzone[idx],starts)==0
  mi=np.empty(len(keep),'i');me.polygons.foreach_get('material_index',mi)
  uv=np.empty(len(idx)*2,'f');me.uv_layers[0].uv.foreach_get('vector',uv)
  loopkeep=keep.repeat(size)
  o.data=mesh('保留相邻配景',v,idx[loopkeep],size[keep],list(me.materials),mi[keep],uv.reshape(-1,2)[loopkeep])
 elif o.name.startswith('行道树与公园') and full:
  me=o.data;points=np.empty(len(me.vertices)*3,'f');me.vertices.foreach_get('co',points)
  points=points.reshape(-1,6,3);x=points[:,0,0];y=points[:,0,1]
  keep=~affected(x,y)
  if keep.all():continue
  if not keep.any():purge.append(o);continue
  idx=np.empty(len(me.loops),'i');me.loops.foreach_get('vertex_index',idx)
  mi=np.empty(len(me.polygons),'i');me.polygons.foreach_get('material_index',mi)
  n=int(keep.sum());ix=(idx[:24][None,:]+np.arange(n,dtype='i')[:,None]*6).ravel()
  o.data=mesh('市域树阵 · 保留',points[keep].reshape(-1,3),ix,np.full(n*8,3,'i'),list(me.materials),mi.reshape(-1,8)[keep])
  o.data.polygons.foreach_set('use_smooth',np.ones(n*8,dtype=bool))
if oldids-matched:raise RuntimeError('Unmatched original ids '+str(oldids-matched))
bpy.data.batch_remove(purge)
if full:
 g=next(o for o in S.objects if o.name.startswith('道路 · 公园'))
 a=np.load(TMP/'ground.npy')
 g.data=mesh('底图 · 鹭洲里及源野下沉庭院',a[:,:3],np.arange(len(a),dtype='i'),np.full(len(a)//3,3,'i'),[g.data.materials[0]],np.zeros(len(a)//3,'i'),a[:,3:])
def anim(sock,day,dusk):
 for f,v in [(1,day),(100,dusk)]:
  sock.default_value=v;sock.keyframe_insert(data_path='default_value',frame=f)
def lin(rgb):
 return tuple((int(rgb[i:i+2],16)/255)**2.2 for i in (0,2,4))+(1.,)
pal=json.loads((OUT/'materials.json').read_text('utf8'));legacy=json.loads((BASE/'data/Luzhouli/palette.json').read_text('utf8'))
def material(k):
 directory=OUT
 if k not in pal:
  m=bpy.data.materials.get('LZ | '+k)
  if m:return m
  d=legacy[k];directory=BASE/'data/Luzhouli'
 else:d=pal[k]
 mat=bpy.data.materials.new('DY | '+k);mat.diffuse_color=lin(d['color']);mat.use_nodes=True
 nt=mat.node_tree;bs=nt.nodes.get('Principled BSDF')
 bs.inputs['Base Color'].default_value=mat.diffuse_color
 bs.inputs['Metallic'].default_value=d['metal'];bs.inputs['Roughness'].default_value=d['rough']
 def tex(name,y=300):
  t=nt.nodes.new('ShaderNodeTexImage');t.location=(-620,y)
  t.image=bpy.data.images.load(str(directory/name),check_existing=True)
  return t.outputs[0]
 if 'tex'in d:
  main=tex(d['tex']);nt.links.new(main,bs.inputs['Base Color'])
 if d['light']:
  emit=bs.inputs['Emission Color']
  if 'tex' in d:nt.links.new(tex(d['emit'],-100) if 'emit' in d else main,emit)
  else:emit.default_value=mat.diffuse_color
  anim(bs.inputs['Emission Strength'],d['day'],d['light'])
 if k in ('waterglass','canal','limestone','meadow','groundcover','promenade','roofgrit','pale','travertine'):
  water=k in ('waterglass','canal')
  if water:
   co=nt.nodes.new('ShaderNodeTexCoord');co.location=(-1100,360)
   sc=nt.nodes.new('ShaderNodeVectorMath');sc.operation='MULTIPLY';sc.location=(-897,380);sc.inputs[1].default_value=(1,2.88,1)
   n=nt.nodes.new('ShaderNodeTexNoise');n.location=(-640,370)
   n.inputs['Scale'].default_value=1.21;n.inputs['Roughness'].default_value=.54;n.inputs['Detail'].default_value=4.1
   nt.links.new(co.outputs['Object'],sc.inputs[0]);nt.links.new(sc.outputs[0],n.inputs[0]);main=n.outputs[0]
   ramp=nt.nodes.new('ShaderNodeValToRGB');ramp.location=(-333,410)
   for j,v in enumerate(('233e31','677e4a') if k=='waterglass' else ('28423c','476a5a')):
    ramp.color_ramp.elements[j].color=lin(v)
   nt.links.new(main,ramp.inputs[0]);nt.links.new(ramp.outputs[0],bs.inputs['Base Color'])
  bump=nt.nodes.new('ShaderNodeBump');bump.location=(-259,-99)
  bump.inputs['Strength'].default_value=.42 if water else .24;bump.inputs['Distance'].default_value=.046 if water else .022
  nt.links.new(main,bump.inputs['Height']);nt.links.new(bump.outputs[0],bs.inputs['Normal'])
 return mat
M={k:material(k) for k in sorted({k for item in data['items'] for k in item['materials']})}
for desc in data['items']:
 with np.load(TMP/desc['file']) as a:
  pos=a['pos'];centre=(pos.min(0)+pos.max(0))/2
  me=mesh(desc['name'],pos-centre,a['idx'],a['counts'],[M[k] for k in desc['materials']],a['mat'],a['tex'])
 obj=ob(desc['name'],me,groups[desc['group']],centre)
 if desc['osm']:obj['OSM ways']=', '.join(map(str,desc['osm']))
 if desc['notes']:obj['Source']=desc['notes']
 obj['triangles']=desc['tri']
 obj['建模范围']=groups[desc['group']]['用途']
print('Replaced',len(matched),'OSM proxies, new meshes',len(data['items']),flush=True)
trees=[bpy.data.meshes['街树 %d'%j] for j in range(8)]
random.seed(525)
for j,(x,y,z,r,t,k) in enumerate(data['trees']):
 o=ob('大源 · 乔木 %04d'%j,trees[k],canopy,(x,y,z))
 o.rotation_euler.z=random.random()*6.28
 o.scale=(r,r*random.uniform(.8,1.1),r*random.uniform(.93,1.24)*(1.36 if t==2 else 1))
for j,(p,w,r,c) in enumerate(data['lights']):
 l=bpy.data.lights.new('大源 · 灯具 %03d'%j,'POINT');l.color=c;l.shadow_soft_size=r
 for f,val in [(1,.001*w),(100,w)]:l.energy=val;l.keyframe_insert(data_path='energy',frame=f)
 ob(l.name,l,lightset,p)
cams={}
def cam(k,name,loc,look,lens,shift=0):
 d=bpy.data.cameras.new(name);d.lens=lens;d.clip_start=.19;d.clip_end=60000;d.shift_y=shift
 o=ob(name,d,rig,loc);o.rotation_euler=(Vector(look)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
 cams[k]=(o,look)
cam('Langshi','01  朗诗 · 天府二街向北',(-532,58,162),(-726,365,41),29.85)
cam('LangGarden','02  朗诗 · 林下内庭',(-800,258,242),(-718,368,19),36.7)
cam('Shihao','03  世豪广场 · 剑南大道',(-175,273,114),(-406,97,37),36.6)
cam('Ito','04  伊藤高新 · 天府二街',(-586,313,62),(-513,167,11),36.7)
cam('Plaza','05  世豪与伊藤 · 蓝调',(-404,367,119),(-454,115,22),27.7)
cam('Park','06  大源中央公园 · 西望', (367,-164,377),(9,-14,2),29.7)
cam('Lake','07  环湖步道 · 观景台',(-125,-114,113),(73,6,5),35.2)
cam('Ruyi','08  如意桥 · 天府二街',(-185,145,142),(-86,243,4),34.1)
cam('South','09  天府三街 · 四瓣屋顶',(36,-532,183),(43,-302,27),36.9)
cam('All','10  片区总览 · 剑南大道',(-141,-944,916),(-279,76,3),31.6)
cam('Lights','11  夜航 · 大源商圈',(-65,379,285),(-447,125,9),31.6)
cam('RuyiDusk','12  如意桥 · 暮色',(-15,342,80),(-86,245,4),30)
cam('Mall','13  世豪 · 转角入口',(-264,246,46),(-383,148,16),35.5)
cam('Regular','14  源野 · 下沉庭院',(-278,65,104),(-188,166,.6),33.5)
cam('ParkTop','15  公园与环路 · 南视角',(20,-565,463),(0,-4,0),31.3)
cam('Overhead','16  总平 · 正北向',(-264,59,1280),(-264,59,0),32.25)
cams['Overhead'][0].data.type='ORTHO';cams['Overhead'][0].data.ortho_scale=1687
cam('LangCorner','17  朗诗 · 天府二街转角',(-496,211,55),(-647,306,52),23.85)
cam('WestBank','18  大源全景 · 从如意桥看世豪',(-18,184,185),(-375,70,26),34.4)
cam('ParkEast','19  大源公园 · 从东向西',(331,-97,282),(-39,-2,2),29.6)
cam('Flight','20  天府二街 · 由东向西',(171,244,280),(-469,188,27),39.3)
cam('LangLights','21  朗诗与商场 · 夜景',(-413,26,211),(-729,330,34),36)
cam('Pier','22  半环栈桥 · 东岸低空',(41,-49,34),(96,4,2),37.4)
S.render.engine='CYCLES';S.cycles.samples=24;S.cycles.use_denoising=True
S.world.mist_settings.start=315;S.world.mist_settings.depth=5690
S.camera,focus=cams['All' if full else 'Langshi'];S.frame_set(1)
sun=next(o for o in S.objects if o.type=='LIGHT' and o.data.type=='SUN')
sun.rotation_euler=Vector((-.67,-.31,-1.09)).to_track_quat('-Z','Y').to_euler()
S['Dayuan']='朗诗、世豪、伊藤、大源中央公园。建筑高度与材质按参考重建，并非测绘数据。1 日景 / 100 蓝调'
S['Attribution']='© OpenStreetMap contributors. ODbL 1.0. Sichuan PBF 2026-12-11. See Dayuan.md for other references.'
S.render.filepath='//views/Dayuan/'
S.render.resolution_x=2240;S.render.resolution_y=1260
S.render.resolution_percentage=100
S.render.image_settings.file_format='JPEG';S.render.image_settings.quality=96
bpy.context.view_layer.update()
for area in bpy.context.screen.areas:
 if area.type=='VIEW_3D':
  sp=area.spaces.active;sp.clip_end=48000;sp.clip_start=.2;sp.overlay.show_overlays=False
  sp.region_3d.view_rotation=S.camera.matrix_world.to_quaternion()
  sp.region_3d.view_distance=1320;sp.region_3d.view_location=origin.matrix_world@Vector(focus)
  sp.shading.light='STUDIO';sp.shading.color_type='MATERIAL';sp.shading.show_cavity=True;sp.shading.cavity_type='WORLD';sp.shading.show_shadows=True
if 'save' in args and full:
 bpy.data.orphans_purge(do_recursive=True)
 bpy.ops.file.pack_all()
 bpy.context.preferences.filepaths.save_version=0
 bpy.ops.wm.save_as_mainfile(filepath=str(BASE/'Gaoxin-Dayuan.blend'),compress=True)
pr=bpy.context.preferences.addons['cycles'].preferences;pr.compute_device_type='OPTIX';pr.refresh_devices()
for d in pr.devices:d.use=d.type=='OPTIX'
if any(d.use for d in pr.devices):S.cycles.device='GPU'
S.render.use_persistent_data=True;S.render.image_settings.file_format='JPEG';S.render.image_settings.quality=96
for k in args:
 if k not in cams:continue
 S.camera=cams[k][0];night=k in ('Lights','Plaza','RuyiDusk','LangLights')
 S.frame_set(100 if night else 1)
 S.world.mist_settings.start=2250 if k=='Overhead' else 805 if k=='All' else 315
 S.render.resolution_x,S.render.resolution_y=(1088,612) if quick else (2240,1260)
 S.cycles.samples=5 if quick else (42 if night else 26)
 S.render.filepath=str((TMP if quick else BASE/'views/Dayuan')/(k+'.jpg'))
 print('Rendering',k,flush=True)
 bpy.ops.render.render(write_still=True)
