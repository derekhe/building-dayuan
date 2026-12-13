"""Read-only .blend audit. Run with Blender -b and the saved model."""
from pathlib import Path
import json,bpy,math
B=Path(__file__).resolve().parents[2]
S=bpy.context.scene
idx=json.loads((B/'data/Dayuan/index.json').read_text('utf-8'))
dy=next(c for c in S.collection.children if c.name.startswith('08  大源'))
d={o.name:o for o in dy.all_objects if o.type=='MESH' and o.get('triangles')}
original={o.get('osm_way') for o in S.objects if o.get('osm_way')}
assert not original.intersection(map(str,idx['replace']))
assert len(d)==len(idx['items'])
missing=[];tri=0
for it in idx['items']:
 name=it['name']
 obj=next((o for n,o in d.items() if name.startswith(n)),None)
 if not obj:
  missing.append(name);continue
 assert obj.parent and obj.parent.name.startswith('基准')
 assert len(obj.data.uv_layers)>0 and len(obj.data.materials)>0 and len(obj.data.polygons)>0
 tri+=len(obj.data.loops)-len(obj.data.polygons)*2
assert not missing,missing
assert tri==sum(it['tri'] for it in idx['items']),tri
im=[i for i in bpy.data.images if i.source=='FILE' and i.users and i.name not in ('Render Result','Viewer Node')]
loose=[i.name for i in im if not i.packed_file]
assert not loose,loose
cams=[o for o in dy.all_objects if o.type=='CAMERA']
assert S.camera in cams and len(cams)==22
night=bpy.data.materials['DY | neonred'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength']
power=[]
for f in (1,100):
 S.frame_set(f)
 power.append(night.default_value)
assert power[1]>power[0]
report={'source':Path(bpy.data.filepath).name,'version':bpy.app.version_string,'camera':S.camera.name,'cameras':len(cams),'packed_images':len(im),'external_images':loose,'meshes':len(d),'triangles':tri,'replaced_footprints':len(idx['replace']),'tree_instances':len([o for o in dy.all_objects if o.name.startswith('大源 · 乔木')]),'day_dusk_sign_emission':power}
print(json.dumps(report,ensure_ascii=False))
(B/'data/Dayuan/verified.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),'utf-8')
