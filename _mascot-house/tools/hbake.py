# Mascot house: builds house.py without the mascots, bakes light room by room, writes one glb + one png per room and places.json
import os, json, time
H_=os.path.dirname(os.path.abspath(__file__)); import sys; OUTD=sys.argv[sys.argv.index('--')+3]; RES_=int(sys.argv[sys.argv.index('--')+1]); SPP_=int(sys.argv[sys.argv.index('--')+2]); ONLY=sys.argv[sys.argv.index('--')+4].split(',')
b0=open(H_+'/base.py').read()
i=b0.index("for a in (\"22 if K"); j=b0.index("exec(src); b=open"); b0=b0[:i]+b0[j:]   # keep the light meshes meant for baking
b0=b0.replace("os.path.dirname(os.path.abspath(__file__))","H_",1)
exec(b0)
SEC='shell'; PL=[]; _fin=fin
def fin(o,*a,**k): o['sec']=SEC; return _fin(o,*a,**k)
def mas(n,x,y,z=0,rz=0,s=1.32,g=None): e=grp((x,y,z),(0,0,rz),s,g); PL.append((n,SEC,e))
h=open(H_+'/house.py').read(); h=h[h.index("g=None; W=13.2"):h.index("bg.inputs[1].default_value=1.15")]
def sub(a,b):
    global h; assert h.count(a)==1,(a,h.count(a)); h=h.replace(a,b)
sub("room(-6.4,-1.7,L0,'SAGE'); room(-1.5,6.4,L0,'WALL')","SEC='kitchen'; room(-6.4,-1.7,L0,'SAGE'); SEC='living'; room(-1.5,6.4,L0,'WALL')")
sub("room(-6.4,-2.2,L1,'LAV'); room(-2.0,1.5,L1,'BLUEP'); room(1.7,6.4,L1,'SAND')","SEC='bedroom'; room(-6.4,-2.2,L1,'LAV'); SEC='bathroom'; room(-2.0,1.5,L1,'BLUEP'); SEC='study'; room(1.7,6.4,L1,'SAND'); SEC='shell'")
sub("rise=3.5; bm","SEC='attic'; rise=3.5; bm"); sub("sl=math.atan2","SEC='shell'; sl=math.atan2")
for a,s_ in (('# kitchen','kitchen'),('# living room','living'),('# bedroom','bedroom'),('# bathroom','bathroom'),('# study','study'),('# attic\n','attic'),('# garden','garden')): sub(a if a.endswith('\n') else a+'\n',f"SEC='{s_}'\n")
sub("box(g,3.6,.7,L2+1.5,.8,.8,2.4,'STONEB',.06,**nb)","ch=box(g,3.6,.7,L2+1.5,.8,.8,2.4,'STONEB',.06,**nb); lo=min(v.co.z for v in ch.data.vertices); [setattr(v.co,'z',(ch.matrix_basis.inverted()@Vector((0,0,L2+rise+.12-(3.6+v.co.x)*rise/6.6))).z) for v in ch.data.vertices if v.co.z<lo+.01]")
sub("mas('zipp_move',-.1,-6.3,0,.75)","mas('zipp_move',-.1,-6.3,0,.15)")
# a bigger lawn and a few more things to look at
h+="""
SEC='garden'
fence(g,[(-9.0,-1.4),(-9.15,-2.6),(-9.0,-3.8)]); fence(g,[(9.0,-3.9),(9.15,-5.0)])
SEC='living'
SEC='attic'
[tube(g,[(-4.4+i*1.1,-1.55,L2+1.05+.62*max(0,2.2-abs(-4.4+i*1.1)*.5)-.0) for i in range(2)],.001,'SLATE') for _ in (0,)]
"""
exec(h)
bg.inputs[1].default_value=1.15
sun(2.3,(1,.93,.82),(rx(56),0,rx(-22)),.22); sun(.35,(.75,.8,1),(rx(65),0,rx(60)),.8); cam((-3,-34,9),(0,0,4.2),60)
import numpy as np
for o in D.objects:
    for m in o.modifiers:
        if m.type=='SUBSURF': m.levels=m.render_levels=0
        if m.type=='BEVEL': m.segments=2; m.harden_normals=True
C.view_layer.update(); dg=C.evaluated_depsgraph_get(); T0=time.time()
json.dump([[n.split('_')[0],s_,[round(v,3) for v in e.matrix_world.translation],round(e.matrix_world.to_euler().z,3),round(e.matrix_world.to_scale().x,3)] for n,s_,e in PL],open(OUTD+'/places.json','w'))
r=S.render; r.engine='CYCLES'; c=S.cycles; c.max_bounces=5; pr=C.preferences.addons['cycles'].preferences; pr.compute_device_type='METAL'; pr.get_devices(); [setattr(d,'use',d.type!='CPU') for d in pr.devices]; c.device='GPU'
b=r.bake; b.margin=0; b.use_pass_direct=b.use_pass_indirect=b.use_pass_color=b.use_pass_diffuse=b.use_pass_emit=True; b.use_pass_glossy=False; b.use_pass_transmission=False
src_=[o for o in D.objects if o.type in('MESH','CURVE')]
groups={}
for o in src_: groups.setdefault(o.get('sec','shell'),[]).append(o)
print({k:len(v) for k,v in groups.items()})
for sec in ONLY:
    os_=groups[sec]; made=[]
    for o in os_: me=D.meshes.new_from_object(o.evaluated_get(dg),depsgraph=dg); me.transform(o.matrix_world); q=D.objects.new('m',me); S.collection.objects.link(q); made.append(q)
    for o in os_: o.hide_render=True
    bpy.ops.object.select_all(action='DESELECT'); [o.select_set(True) for o in made]; C.view_layer.objects.active=made[0]; bpy.ops.object.join(); J=C.object; J.name=sec
    while J.data.uv_layers: J.data.uv_layers.remove(J.data.uv_layers[0])
    J.data.uv_layers.new(name='UVMap'); bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.smart_project(angle_limit=1.15,island_margin=.0008,area_weight=.2,scale_to_bounds=False); bpy.ops.object.mode_set(mode='OBJECT')
    im=D.images.new('b_'+sec,RES_,RES_,float_buffer=True,alpha=False)
    for m in {s_.material for s_ in J.material_slots}: q=m.node_tree; t_=q.nodes.new('ShaderNodeTexImage'); t_.image=im; [setattr(n_,'select',False) for n_ in q.nodes]; t_.select=True; q.nodes.active=t_
    def shot(dn,sp): c.use_denoising=dn; c.samples=sp; bpy.ops.object.bake(type='COMBINED'); p=np.empty(RES_*RES_*4,dtype=np.float32); im.pixels.foreach_get(p); return p.reshape(RES_,RES_,4)
    p1=shot(True,SPP_); p2=shot(False,SPP_*2); cov=p2[...,:3].sum(-1)>1e-5; ins=cov.copy()
    for _ in range(2): ins=ins&np.roll(ins,1,0)&np.roll(ins,-1,0)&np.roll(ins,1,1)&np.roll(ins,-1,1)
    p1=np.where(ins[...,None],p1,p2)[...,:3]
    for _ in range(5):   # spill colour past the edges so small sizes stay clean
        for ax,d in ((0,1),(0,-1),(1,1),(1,-1)): rp=np.roll(p1,d,ax); rc=np.roll(cov,d,ax); f=(~cov)&rc; p1=np.where(f[...,None],rp,p1); cov=cov|f
    v=np.clip(p1/1.5,0,1); v=np.where(v<=.0031308,v*12.92,1.055*np.power(v,1/2.4)-.055); px=np.ones((RES_,RES_,4),dtype=np.float32); px[...,:3]=v
    o_=D.images.new('o',RES_,RES_,alpha=False); o_.colorspace_settings.name='Non-Color'; o_.pixels.foreach_set(px.ravel()); o_.filepath_raw=f'{OUTD}/{sec}.png'; o_.file_format='PNG'; o_.save()
    me=J.data.copy(); me.materials.clear(); me.materials.append(D.materials.new('clay')); [setattr(p,'material_index',0) for p in me.polygons]; e=D.objects.new('x_'+sec,me); S.collection.objects.link(e); e.hide_render=True; bpy.ops.object.select_all(action='DESELECT'); e.select_set(True); C.view_layer.objects.active=e
    bpy.ops.export_scene.gltf(filepath=f'{OUTD}/{sec}.glb',use_selection=True,export_materials='PLACEHOLDER',export_draco_mesh_compression_enable=True,export_draco_mesh_compression_level=7,export_animations=False,export_normals=True,export_texcoords=True)
    print('DONE',sec,sum(len(p.vertices)-2 for p in me.polygons),round(time.time()-T0),flush=True)
