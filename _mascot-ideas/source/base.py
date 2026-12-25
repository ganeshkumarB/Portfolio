# shared kit for the Mascot Gallery pictures. Reads the hub's recipes (wood, stone, grass), writes nothing there. Mascots are the real Mascotverse 2.0 files, only posed.
import sys, os, re
H=os.path.dirname(os.path.abspath(__file__)); G=H+'/../../_mascot-house/tools/game/'
ARG=sys.argv[sys.argv.index('--')+1:]; PXX=int(ARG[0]); SMP=int(ARG[1]); OUTP=ARG[2]
os.environ['ONE']='2'; sys.argv=['x','--','bake','out','600','40']
src=open(G+'clay.py').read(); src=src[:src.index("exec((Path(__file__)")]
for a in ("22 if K == 'bake' else 48","1 if K == 'bake' else 6","4 if K == 'bake' else 16"): assert a in src; src=src.replace(a,a.split(' else ')[1])
src=src.replace("(20 if r > .15 else 10) if K == 'bake' else 40","40").replace("(13 if r > .15 else 7) if K == 'bake' else 24","24")
exec(src); b=open(G+'bake.py').read(); b=b[:b.index('if ONE == 0:   # Portfolio')]; exec(b)
for o in list(D.objects): D.objects.remove(o)
rx=math.radians; nb=dict(wob=0)
LOOK.update(WALL='efe9e2',WALL2='e4dcd6',FLOOR='d9b48c',FLOOR2='cfa77e',RUG='cfd3e6',RUG2='b9bfdc',SOFA='8e97c4',SOFA2='a3abd2',WHT='f8f5f0',SLATE='4b5170',SCR='262b4a',BLUEP='bcd0ea',POT='c98d6d',ROSE='e6b9b0',SAGE='b9cdb4',SAND='ead9b8',LAV='cbc4e4')
def mas(name,x,y,z=0,rz=0,s=1,g=None):
    n0=set(D.objects); bpy.ops.import_scene.gltf(filepath=f'{H}/posed/{name}.glb'); e=grp((x,y,z),(0,0,rz),s,g)
    for o in [o for o in D.objects if o not in n0 and o is not e]:
        if o.type!='MESH':
            continue
        bm=_bm.new(); bm.from_mesh(o.data); _bm.ops.remove_doubles(bm,verts=bm.verts,dist=1e-5); bm.to_mesh(o.data); bm.free(); [setattr(p,'use_smooth',True) for p in o.data.polygons]
        w=o.matrix_world.copy(); o.parent=e; o.matrix_parent_inverse=Matrix(); o.matrix_basis=w
    return e
wn=S.world or D.worlds.new('w'); S.world=wn; wn.use_nodes=True; nt=wn.node_tree; nt.nodes.clear(); bg=nt.nodes.new('ShaderNodeBackground'); ou=nt.nodes.new('ShaderNodeOutputWorld'); nt.links.new(bg.outputs[0],ou.inputs[0]); bg.inputs[0].default_value=(.90,.92,1,1); bg.inputs[1].default_value=.85
def sun(e,col,rot,ang): l=D.lights.new('l','SUN'); l.energy=e; l.color=col; l.angle=ang; o=D.objects.new('l',l); o.rotation_euler=rot; S.collection.objects.link(o)
def lampl(x,y,z,e,col=(1,.8,.55),r_=.3): l=D.lights.new('p','POINT'); l.energy=e; l.color=col; l.shadow_soft_size=r_; o=D.objects.new('p',l); o.location=(x,y,z); S.collection.objects.link(o)
def catcher(z=0): bpy.ops.mesh.primitive_plane_add(size=120,location=(0,0,z)); C.object.is_shadow_catcher=True
def shoot(eye,at,lens,w,h,ortho=None):
    cam(eye,at,lens); 
    if ortho: S.camera.data.type='ORTHO'; S.camera.data.ortho_scale=ortho
    r=S.render; r.engine='CYCLES'; c=S.cycles; c.samples=SMP; c.use_denoising=True; c.max_bounces=5; r.film_transparent=True; r.image_settings.file_format='PNG'; r.image_settings.color_mode='RGBA'; S.view_settings.view_transform='Khronos PBR Neutral'
    pr=C.preferences.addons['cycles'].preferences; pr.compute_device_type='METAL'; pr.get_devices(); [setattr(d,'use',d.type!='CPU') for d in pr.devices]; c.device='GPU'
    r.resolution_x=PXX; r.resolution_y=round(PXX*h/w); r.resolution_percentage=100; r.filepath=OUTP; bpy.ops.render.render(write_still=True); print('OK')
def plant(g,x,y,z=0,s=1,pot='POT'):
    e=grp((x,y,z),(0,0,x),s,g); cyl(e,0,0,0,.22,.36,pot,.29,.03,**nb); ball(e,0,0,.72,.30,'LEAFD',**nb); foliage(e,0,0,.72,.34,46,('LEAFA','LEAFB','LEAFC')); return e
def bookrow(g,x,y,z,w,rz=0,seed=1):
    q=random.Random(seed); e=grp((x,y,z),(0,0,rz),1,g); u=-w/2
    while u<w/2-.12:
        t=q.uniform(.08,.15); h=q.uniform(.34,.52); box(e,u+t/2,0,0,t*.92,.30,h,q.choice(('SLATE','ROSE','SAGE','SAND','LAV','BLUEP','WHT')),.015,**nb); u+=t
def shelf(g,x,y,w,h,n,rz=0,seed=3,z=0):
    e=grp((x,y,z),(0,0,rz),1,g); [box(e,a*w/2,0,0,.10,.42,h,'WOODV',.03,**nb) for a in (-1,1)]; box(e,0,.19,0,w,.05,h,'WOODV',.01,**nb)
    for i in range(n+1): box(e,0,0,i*(h-.10)/n,w,.42,.09,'WOODH',.02,**nb); i<n and bookrow(e,0,-.03,i*(h-.10)/n+.09,w-.18,0,seed+i)
def table(g,x,y,w,d,h,rz=0,z=0,top='WOODH'):
    e=grp((x,y,z),(0,0,rz),1,g); box(e,0,0,h-.12,w,d,.13,top,.04,**nb); [box(e,a*(w/2-.14),b_*(d/2-.14),0,.13,.13,h-.1,'WOODV',.03,**nb) for a in (-1,1) for b_ in (-1,1)]; return e
def monitor(g,x,y,z,w=.9,h=.58,rz=0):
    e=grp((x,y,z),(0,0,rz),1,g); cyl(e,0,0,0,.18,.04,'SLATE',.18,.01,**nb); box(e,0,.03,.02,.07,.05,.22,'SLATE',.01,**nb); box(e,0,0,.18,w,.08,h,'SLATE',.04,**nb); box(e,0,-.045,.23,w-.1,.02,h-.1,'SCR',.01,**nb)
    [box(e,-w/2+.12+l/2,-.062,.23+h-.22-k*.11,l,.012,.045,c_,.005,emit=.7,**nb) for k,(l,c_) in enumerate(((.5,'CYAN'),(.34,'PINKX'),(.42,'GOLD'),(.24,'CYAN')))]; return e
def windowp(g,x,y,z,w,h,rz=0):   # a bright framed window on a wall
    e=grp((x,y,z),(0,0,rz),1,g); box(e,0,0,0,w,.06,h,'BLUEP',.01,emit=.75,**nb); [box(e,a*w/2,-.05,-.06,.12,.16,h+.12,'WHT',.03,**nb) for a in (-1,0,1)]; [box(e,0,-.05,b_,w+.14,.16,.12,'WHT',.03,**nb) for b_ in (-.06,h/2-.03,h-.04)]
def lampf(g,x,y,z=0,h=1.9,e=25): cyl(g,x,y,z,.22,.05,'SLATE',.22,.01,**nb); cyl(g,x,y,z,.028,h,'SLATE',.028,.005,**nb); cyl(g,x,y,z+h-.12,.30,.34,'WARM',.19,.02,emit=.9,**nb); lampl(x,y-.25,z+h-.2,e)
def easel(g,x,y,z,rz,fn=None):
    e=grp((x,y,z),(0,0,rz),1,g); [beam(e,(a*.50,-.05,0),(a*.10,.05,1.75),.045,'WOODV') for a in (-1,1)]; beam(e,(0,.55,0),(0,.05,1.7),.04,'WOODV'); box(e,0,-.10,.52,1.15,.07,.06,'WOODH',.02,**nb); box(e,0,-.05,.58,1.05,.05,.92,'WHT',.015,(rx(-5),0,0),0); return e
