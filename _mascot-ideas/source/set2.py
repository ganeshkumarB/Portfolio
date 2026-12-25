# UI Gallery's juggling toys and Sunny's island in the hub's matte look. Reads the hub's recipes, writes nothing there
import sys, os, re
G=__import__('os').path.expanduser('~')+'/Documents/GitHub/Portfolio/.claude/worktrees/competent-blackburn-82ed99/_hub-ideas/clay/game/'; which=sys.argv[sys.argv.index('--')+1].split(','); PX=int(sys.argv[sys.argv.index('--')+2])
os.environ['ONE']='1'; sys.argv=['x','--','bake','out','600','40']
src=open(G+'clay.py').read(); src=src[:src.index("exec((Path(__file__)")]
for a in ("22 if K == 'bake' else 48","1 if K == 'bake' else 6","4 if K == 'bake' else 16"): assert a in src; src=src.replace(a,a.split(' else ')[1])
src=src.replace("(20 if r > .15 else 10) if K == 'bake' else 40","40").replace("(13 if r > .15 else 7) if K == 'bake' else 24","24")
exec(src)
b=open(G+'bake.py').read(); b=b[:b.index('if ONE == 0:   # Portfolio')]; exec(b)
for o in list(D.objects): D.objects.remove(o)
import bmesh
def star(g,r1,r2,y0,y1,c,bev):
    bm=bmesh.new(); vs=[bm.verts.new(((r1 if i%2==0 else r2)*math.sin(i*pi/5),y0,(r1 if i%2==0 else r2)*math.cos(i*pi/5))) for i in range(10)]
    f=bm.faces.new(vs); e=bmesh.ops.extrude_face_region(bm,geom=[f]); [setattr(v.co,'y',y1) for v in e['geom'] if isinstance(v,bmesh.types.BMVert)]
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces); me=D.meshes.new('s'); bm.to_mesh(me); o=D.objects.new('s',me); S.collection.objects.link(o); return fin(o,c,g,bev,0)
def pill(g,y0,y1,w,h,rad,c,bev):   # an upright slab with round ends
    bm=bmesh.new(); vs=[bm.verts.new((sx*(w/2-rad)+rad*math.cos(t),y0,sz*(h/2-rad)+rad*math.sin(t))) for sx,sz,a0 in ((1,1,0),(-1,1,pi/2),(-1,-1,pi),(1,-1,1.5*pi)) for t in [a0+k*pi/2/12 for k in range(13)]]
    bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=1e-4); f=bm.faces.new(bm.verts); e=bmesh.ops.extrude_face_region(bm,geom=[f]); [setattr(v.co,'y',y1) for v in e['geom'] if isinstance(v,bmesh.types.BMVert)]
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces); me=D.meshes.new('p'); bm.to_mesh(me); o=D.objects.new('p',me); S.collection.objects.link(o); return fin(o,c,g,bev,0)
nb=dict(wob=0)
def button(g): pill(g,.36,-.06,2.7,1.24,.52,'WOODH',.12); pill(g,.1,-.30,2.42,.96,.42,'VIOX',.18); pill(g,-.26,-.38,1.05,.24,.12,'PAPER',.05).location.x=-.28; cyl(g,.72,-.36,-.06,.17,.12,'GOLD',.17,.04,(pi/2,0,0),0)
def toggle(g): pill(g,.36,-.06,2.7,1.44,.72,'WOODH',.12); pill(g,.1,-.28,2.42,1.16,.58,'GRN2',.18); ball(g,.58,-.36,0,.45,'PAPER',(1,.55,1),wob=0); tube(g,[(.58+.45*math.cos(t),-.36,.45*math.sin(t)) for t in [i*pi/6 for i in range(12)]],.045,'GOLD',True)
def calendar(g):
    box(g,0,.08,-1.12,2.05,.34,2.2,'WOODV',.09,**nb); box(g,0,-.06,-1.0,1.8,.30,1.95,'PAPER',.06,**nb); box(g,0,-.16,.44,1.94,.34,.58,'RED2',.08,**nb)
    [cyl(g,q*.5,-.12,.86,.085,.46,'STEEL',.085,.04,wob=0) for q in (-1,1)]
    [box(g,-.6+i*.4,-.24,-.03-j*.40,.26,.12,.26,'VIOX' if (i,j)==(2,1) else 'GOLD' if (i,j)==(0,2) else 'STONEB',.04,**nb) for i in range(4) for j in range(3)]
def table(g):
    box(g,0,.06,-.92,2.4,.30,1.84,'PANEL',.05,**nb); [box(g,q*1.2,0,-1.0,.20,.44,2.0,'WOODV',.05,**nb) for q in (-1,1)]; [box(g,0,0,z,2.55,.42,.20,'WOODH',.05,**nb) for z in (-1.02,.82)]; [ball(g,q*1.2,-.23,z,.06,'GOLD',wob=0) for q in (-1,1) for z in (-.92,.92)]
    for j,c in enumerate(('GRN2','CORAL','VIOL')): box(g,-.38,-.13,.34-j*.52,1.05,.12,.24,'PAPER',.10,**nb); box(g,.66,-.13,.34-j*.52,.56,.12,.24,c,.10,**nb)
def rating(g): star(g,1.32,.70,.02,.30,'WOODV',.10); star(g,1.12,.58,-.28,.10,'GOLD',.10)
def slider(g): [box(g,q*1.35,.05,-.26,.30,.44,.52,'STONEC',.07,**nb) for q in (-1,1)]; box(g,0,.05,-.13,2.6,.26,.26,'WOODH',.06,**nb); box(g,-.55,-.05,-.12,1.35,.26,.24,'CORAL',.08,**nb); ball(g,.22,-.08,0,.42,'VIOX',wob=0); tube(g,[(.22+.42*math.cos(t),-.08,.42*math.sin(t)) for t in [i*pi/6 for i in range(12)]],.04,'GOLD',True)
def isle(g):
    lip(g,0,0,.02,2.3,'9ed27c',4.3,.22); wall(g,0,0,2.12,-.28,-.86,1,(.45,1.0),(-.10,.02),.6,.92)
    for rr,z0,z1,wd in ((.72,-.6,-1.55,(.6,.95)),(.45,-.95,-2.15,(.6,.9)),(.16,-1.4,-2.7,(.5,.8))):
        n=max(3,round(2*pi*2.3*rr/(sum(wd)/2)))
        for k in range(n): t=2*pi*k/n+rr*5; q=2.3*rr; stone(g,q*math.cos(t),q*math.sin(t),z1+Q.uniform(-.35,.35),z0,Q.uniform(*wd),Q.uniform(.6,.85),Q.choice(ROCKS),t+pi/2,1.0,.58)
    [clump(g,*p) for p in ((-1.85,-.7,.04,.9),(1.8,-.85,.04,1.0),(1.35,-1.5,.04,.7),(-1.2,-1.65,.04,.7))]; [bloom(g,*p) for p in ((-1.55,-1.25,.04,'PAPER'),(1.62,-1.2,.04,'CORAL'))]; pebble(g,-2.0,-.25,.03,.2); pebble(g,.6,-1.95,.03,.13)
def char(g,at=(0,-.15,.04),rot=(0,0,0),size=2.45,joy=False):
    n0=set(D.objects)
    bpy.ops.import_scene.gltf(filepath=__import__('os').path.expanduser('~')+'/Documents/GitHub/Portfolio/.claude/worktrees/competent-blackburn-82ed99/_hub-ideas/clay/worlds3d/models/sunny.glb'); new=[o for o in D.objects if o not in n0]
    for o in new: o.animation_data_clear()
    for o in new:
        if o.name.startswith(('LEFT_STEM','RIGHT_STEM','LEFT_TIP','RIGHT_TIP','Icosphere')): o.hide_render=True
        for sd,q in (('LEFT_SIDE',1),('RIGHT_SIDE',-1)):
            if o.name==sd: o.rotation_mode='XYZ'; o.rotation_euler=(0,-q*1.75,0); o.location=(q*.93,-.10,.18)
    if joy:
        for o in new:
            if o.name=='MOUTH_SMILE': o.scale=(0,0,0)
            if o.name=='MOUTH_BIG_SMILE': o.scale=(1,1,1); print('MOUTH')
    C.view_layer.update()
    P=[o.matrix_world@Vector(v) for o in new if o.type=='MESH' and not o.hide_render for v in o.bound_box]; lo=[min(p[i] for p in P) for i in range(3)]; hi=[max(p[i] for p in P) for i in range(3)]; print('SUNNY',lo,hi,[ (m.name) for m in D.materials if m.users][-14:])
    bd=[o.matrix_world@Vector(v) for o in new if o.name.startswith('SUNNY_BODY') for v in o.bound_box]; bt=max(p[2] for p in bd)-lo[2]; bw=max(p[0] for p in bd)-min(p[0] for p in bd); k=size/bw; h=grp(at,rot,k,g); 
    for o in new:
        if o.parent is None: o.parent=h; o.matrix_parent_inverse=Matrix.Translation((-(lo[0]+hi[0])/2,-(lo[1]+hi[1])/2,-lo[2]))
    cyl(h,0,0,bt-.06,.06,.34,'4f9d49',.045,.01,wob=0); [setattr(ball(h,q*.26,0,bt+.34,.27,'6fbf3a',(1.15,.5,.40),wob=0),'rotation_euler',(0,-q*.42,0)) for q in (-1,1)]
    for o in new:
        for s_ in getattr(o,'material_slots',[]):
            n=s_.material and s_.material.node_tree and s_.material.node_tree.nodes.get('Principled BSDF')
            if n and 'eye' not in s_.material.name.lower(): n.inputs['Roughness'].default_value=max(.72,n.inputs['Roughness'].default_value); n.inputs['Coat Weight'].default_value=0; n.inputs['Specular IOR Level'].default_value=.25
def sunny(g): isle(g); char(g)
def sunny2(g): char(g,(0,0,0),(0,0,0),2.45,True)
FNS=dict(sunny2=(sunny2,3.1,3.6,0),button=(button,2.95,1.6,-.22),toggle=(toggle,2.95,1.75,-.22),calendar=(calendar,2.6,2.9,-.18),table=(table,3.0,2.45,.2),rating=(rating,3.0,3.0,.2),slider=(slider,3.3,1.3,.2),sunny=(sunny,5.3,7.4,0),isle=(isle,5.3,5.0,0),cloud=(lambda g: puff(g,0,0,0,1.0,'ffffff'),5.2,3.2,0))
exec(re.search(r'def sky\(.*?(?=\n\w)',src,re.S)[0]) if 0 else None
wn=S.world or D.worlds.new('w'); S.world=wn; wn.use_nodes=True; nt=wn.node_tree; nt.nodes.clear(); bg=nt.nodes.new('ShaderNodeBackground'); ou=nt.nodes.new('ShaderNodeOutputWorld'); nt.links.new(bg.outputs[0],ou.inputs[0]); bg.inputs[0].default_value=(.80,.80,1,1); bg.inputs[1].default_value=.75
def sun(e,col,rot,ang): l=D.lights.new('l','SUN'); l.energy=e; l.color=col; l.angle=ang; o=D.objects.new('l',l); o.rotation_euler=rot; S.collection.objects.link(o)
sun(3.0,(1,.90,.76),(math.radians(48),0,math.radians(-38)),.25); sun(.7,(.72,.70,1),(math.radians(70),0,math.radians(120)),.6)
r=S.render; r.engine='CYCLES'; c=S.cycles; c.samples=48; c.use_denoising=True; c.max_bounces=4; r.film_transparent=True; r.image_settings.file_format='PNG'; r.image_settings.color_mode='RGBA'; S.view_settings.view_transform='Khronos PBR Neutral'
pr=C.preferences.addons['cycles'].preferences; pr.compute_device_type='METAL'; pr.get_devices(); [setattr(d,'use',d.type!='CPU') for d in pr.devices]; c.device='GPU'

rx=math.radians
def put_(fn,x,y,z,rot,k=1): q=grp((x,y,z),tuple(rx(v) for v in rot),k); fn(q); return q
def pad(x,y,z,fn,rot,k,rr,sd):   # a component lying on its own little rock
    q=grp((x,y,z),(rx(rot[0]),rx(rot[1]),rx(rot[2])),k); t=grp((0,0,.30),(rx(-90),0,0),1,q); fn(t)
    wall(q,0,0,rr*.98,.02,-.50,1,(.45,.85),(-.08,.02),.55,.92); wall(q,0,0,rr*.62,-.30,-1.0,1,(.45,.8),(-.2,.1),.6,.8); lip(q,0,0,.05,rr*1.06,'9ed27c',sd,.16); wall(q,0,0,rr*.25,-.7,-1.6,1,(.4,.6),(-.2,.1),.5,.7)
def juggle():
    g=grp((0,0,0),(0,0,0),1.12); isle(g); char(g,joy=True)
    put_(button,-4.2,-1.6,1.7,(14,-14,30),.78); put_(toggle,-3.35,.8,3.45,(-12,-10,24),.76); put_(calendar,-5.1,2.0,5.0,(12,-12,22),.84)
    put_(rating,3.1,.8,3.6,(-10,12,-26),.72); put_(table,5.2,2.0,5.0,(12,10,-24),.82); put_(slider,4.2,-1.6,1.7,(16,14,-28),.76)
    cam((0,-18,4.6),(0,0,3.3),48)
def level():
    pad(-5.0,-1.2,.1,button,(22,0,14),1.0,1.45,1.2); pad(-2.35,.6,1.25,toggle,(22,0,8),1.0,1.5,2.7); pad(1.75,-1.3,.15,table,(22,0,-6),1.05,1.45,3.4); pad(4.75,.5,1.55,slider,(22,0,-12),1.0,1.5,5.1)
    char(None,(-.30,-.4,1.75),(rx(0),rx(9),rx(12)),2.05,True); put_(rating,4.95,1.0,3.75,(0,8,-16),.72); put_(calendar,-5.35,1.8,3.7,(6,-8,18),.78)
    cam((0,-17.5,7.4),(0,0,3.25),44.5)
def star2(g): star(g,1.32,.70,.02,.30,'WOODV',.10); star(g,1.12,.58,-.28,.10,'YEL2',.10)
def white(kind):
    LOOK.update(WOODV='f4f4f8',WOODH='f4f4f8',PANEL='2b2358',GRN2='5b45d6',VIOX='5b45d6',RED2='2b2358',GOLD='c3b7f7',CORAL='5b45d6',VIOL='a996ee',STONEC='dcdbe6',STONEB='dedce9',STEEL='9d99b8',PAPER='ffffff')
    bg.inputs[0].default_value=(.94,.95,1,1); bg.inputs[1].default_value=1.0
    for o in D.objects:
        if o.type=='LIGHT': o.data.color=(1,.985,.96) if o.data.energy>2 else (.9,.9,1); o.data.energy=2.3 if o.data.energy>2 else .4; o.data.angle=.35
    g=grp((0,0,0),(0,0,rx(-22 if kind=='a' else -30)))
    def slab(x,y,w,d,z,h,c,rad,bev): q=grp((x,y,z+h/2),(rx(-90),0,0),1,g); pill(q,h/2,-h/2,w,d,rad,c,bev)
    if kind=='a': slab(0,0,12.6,7.9,-.62,.5,'fbfbfd',.95,.12)
    zs=(0,0,0,0,0,0) if kind=='a' else (.30,.0,.45,.0,.35,.10)
    for i,(fn,x,y,k) in enumerate(((button,-3.95,1.85,1.16),(calendar,0,1.85,1.12),(star2,3.8,1.75,1.0),(toggle,-3.95,-1.85,1.16),(table,0,-1.85,1.12),(slider,3.95,-1.85,1.02))):
        z=zs[i]
        if kind=='a': slab(x,y,3.7,3.45,-.14,.12,'eeedf4',.5,.04)
        else: slab(x,y,3.66,3.42,z-.42,.42,'fbfbfd',.5,.10)
        q=grp((x,y,z+(.40 if fn is not slider else .50)),(rx(-90),0,0),k,g); fn(q)
    char(g,(5.45,3.35,-.10) if kind=='a' else (5.25,3.0,.47),(rx(-20),0,rx(20)),1.35,True)
    cam((0,-30,29),(0,0,.2),50); C_=S.camera.data; C_.type='ORTHO'; C_.ortho_scale=16.4 if kind=='a' else 17.0
def whitea(): white('a')
def whiteb(): white('b')

def pal():
    LOOK.update(WOODV='f4f4f8',WOODH='f4f4f8',PANEL='2b2358',GRN2='5b45d6',VIOX='5b45d6',RED2='2b2358',GOLD='c3b7f7',CORAL='5b45d6',VIOL='a996ee',STONEC='dcdbe6',STONEB='dedce9',STEEL='9d99b8',PAPER='ffffff')
    bg.inputs[0].default_value=(.94,.95,1,1); bg.inputs[1].default_value=.95
    for o in D.objects:
        if o.type=='LIGHT': o.data.color=(1,.985,.96) if o.data.energy>2 else (.9,.9,1); o.data.energy=2.3 if o.data.energy>2 else .4; o.data.angle=.3
def window(g):   # a chunky browser window with its parts coming off the page
    pill(g,.55,0,7.4,5.0,.55,'VIOX',.16); pill(g,.02,-.16,6.9,4.5,.40,'fbfbfd',.07)
    hd=grp((0,0,1.86),(0,0,0),1,g); pill(hd,-.14,-.26,6.6,.52,.24,'2b2358',.04); [cyl(hd,-2.95+i*.32,-.27,-.03,.095,.07,c_,.095,.02,(pi/2,0,0),0) for i,c_ in enumerate(('YEL2','VIOL','PAPER'))]; pill(hd,-.24,-.32,2.6,.24,.12,'5b45d6',.03)
    q=grp((-1.75,-.42,-.35),(0,0,0),.98,g); calendar(q)
    for (x,z,w_,h_,c_) in ((1.35,1.05,2.9,.34,'2b2358'),(1.05,.58,2.3,.22,'c9c6dc'),(.8,.24,1.8,.22,'c9c6dc')): p=pill(g,-.14,-.26,w_,h_,h_/2-.01,c_,.04); p.location=(x,0,z)
    q=grp((.95,-.46,-.62),(0,0,0),.72,g); button(q); q=grp((1.55,-.42,-1.60),(0,0,0),.98,g); slider(q)
def hero1():
    pal(); g=grp((0,0,.1),(rx(-8),rx(-7),rx(-24)),1.08); window(g)
    put_(toggle,-2.75,-1.6,3.0,(-12,-14,22),.72); put_(star2,3.75,-1.4,2.75,(-8,12,-24),.72); put_(table,4.7,-1.6,-.6,(-6,10,-28),.70)
    tube(None,[(-3.7+.62*math.cos(t),-2.6+.30*math.sin(t),-2.55+.32*math.sin(t)) for t in [i*pi/6 for i in range(12)]],.13,'5b45d6',True); ball(None,3.0,-3.0,-2.45,.30,'2b2358',wob=0); ball(None,-4.55,-1.5,.5,.24,'YEL2',wob=0); box(None,.4,-3.2,-2.95,.34,.34,.34,'VIOL',.05,(.2,.1,.5),0)
    char(None,(-2.95,-2.5,-2.45),(rx(4),0,rx(10)),1.75,True); cam((0,-22,2.2),(0,0,.0),50)
def tog(g): pal(); pill(g,.36,-.06,2.7,1.44,.72,'c3b7f7',.12); pill(g,.1,-.28,2.42,1.16,.58,'5b45d6',.18); ball(g,.58,-.36,0,.46,'PAPER',(1,.55,1),wob=0)
def cop(g): pal(); pill(g,.40,-.06,3.6,1.5,.42,'3d2ba8',.10); pill(g,.0,-.34,3.42,1.32,.36,'6a52ea',.16)
def radio(g): pal(); ball(g,0,0,0,.72,'YEL2',(1,.5,1),wob=0); ball(g,0,-.34,0,.31,'ffffff',(1,.4,1),wob=0)
FNS.update(tog=(tog,2.95,1.75,-.12),cop=(cop,3.9,2.0,-.22),radio=(radio,1.7,1.7,-.12))
if which[0] in ('juggle','level','whitea','whiteb','hero1'):
    keep=[o for o in D.objects if o.type=='LIGHT']; [D.objects.remove(o) for o in list(D.objects) if o not in keep]
    globals()[which[0]](); c.samples=40; r.resolution_x=PX; r.resolution_y=round(PX*.625); r.resolution_percentage=100; r.filepath=os.getcwd()+f'/out/{which[0]}.png'; bpy.ops.render.render(write_still=True); print('OK',which[0]); which=[]
for n in which:
    fn,w_,h_,rz=FNS[n]; keep=[o for o in D.objects if o.type=='LIGHT']; [D.objects.remove(o) for o in list(D.objects) if o not in keep]
    g=grp((0,0,0),(.10 if n!='sunny' else 0,0,rz)); fn(g); cz=.95 if n=='sunny' else 1.35 if n=='sunny2' else 0
    cam((0,-24,cz+(3.6 if n=='sunny' else 1.6)),(0,0,cz),24*36/max(w_,h_)*.98); r.resolution_x=round(PX*w_/max(w_,h_)); r.resolution_y=round(PX*h_/max(w_,h_)); r.resolution_percentage=100; r.filepath=os.getcwd()+f'/out/{n}.png'; bpy.ops.render.render(write_still=True); print('OK',n)
