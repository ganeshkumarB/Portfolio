"""Clay home pages. Blender -b --factory-startup -P clay.py -- <city|world|house|train|islands|wheel|tree|shelf|book> <out.png> [width] [samples]
Every case study is a small clay landmark, reused in each set. Also writes <out>.json: where each sign sits, 0..1."""
import os, bpy, sys, math, json, random
from pathlib import Path
from mathutils import Vector, Matrix
from bpy_extras.object_utils import world_to_camera_view
a = sys.argv[sys.argv.index('--') + 1:]; K, OUT, W, SPP = a[0], a[1], int(a[2]), int(a[3]); REPO = Path.home() / 'Documents/GitHub'
bpy.ops.wm.read_factory_settings(use_empty=True); D, C = bpy.data, bpy.context; S = C.scene; R = random.Random(5); pi = math.pi
def rgb(h): return tuple((c / 12.92 if c <= .04045 else ((c + .055) / 1.055) ** 2.4) for c in (int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)))
M = {}; MAP = {}; PRO = K in ('jar', 'counter', 'orbit', 'quest', 'stack', 'gacha', 'doors', 'pick', 'worlds', 'worlds2', 'bake')   # calm, few-colour sets led by Sunny
def clay(h, emit=0):
    h = MAP.get(h, h)
    if (h, emit) in M: return M[h, emit]
    m = D.materials.new(h); m.use_nodes = True; t = m.node_tree; b = t.nodes['Principled BSDF']; i = b.inputs; c = rgb(h)
    i['Roughness'].default_value = .56; i['Subsurface Weight'].default_value = .22; i['Subsurface Radius'].default_value = (.5, .3, .2); i['Subsurface Scale'].default_value = .12; i['Coat Weight'].default_value = .10; i['Coat Roughness'].default_value = .45
    co = t.nodes.new('ShaderNodeTexCoord'); L = t.links.new
    def tex(kind, sc, **k):
        n = t.nodes.new(kind); n.inputs['Scale'].default_value = sc; L(co.outputs['Object'], n.inputs['Vector']); [setattr(n.inputs[x], 'default_value', y) for x, y in k.items()]; return n.outputs[0]
    big, mid, fine = tex('ShaderNodeTexNoise', 1.7, Detail=2), tex('ShaderNodeTexNoise', 6.5, Detail=3), tex('ShaderNodeTexNoise', 42, Detail=2); nrm = None   # thumb dents, tool marks, grain
    for v, st, d in ((big, .45, .22), (mid, .38, .05), (fine, .20, .012)):
        bp = t.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = st * ((.2 if os.environ.get('ONE') == '5' else .34) if K == 'bake' else .45 if PRO else 1); bp.inputs['Distance'].default_value = d; L(v, bp.inputs['Height']); nrm and L(nrm, bp.inputs['Normal']); nrm = bp.outputs[0]
    L(nrm, i['Normal']); mx = t.nodes.new('ShaderNodeMix'); mx.data_type = 'RGBA'; mx.inputs[6].default_value = (*[x * .84 for x in c], 1); mx.inputs[7].default_value = (*[min(1, x * 1.10 + .008) for x in c], 1); L(mid, mx.inputs[0]); L(mx.outputs[2], i['Base Color'])
    if emit: i['Emission Color'].default_value = (*c, 1); i['Emission Strength'].default_value = emit
    M[h, emit] = m; return m
BLUE, YEL, RED, WHITE, INK, GREEN, PINK, TEAL, ORANGE, LILAC, CREAM, GRASS, ROAD, WOOD, SEA = '3f7df0', 'ffc83a', 'f2604a', 'fbf6ec', '2c3040', '4fae5a', 'f79ab0', '2fa79b', 'f58a3c', 'a78bea', 'f6e3c0', '9fce7d', '7b7f90', 'b9794a', '6fbfe6'
WOB = D.textures.new('w', 'CLOUDS'); WOB.noise_scale = .9
def fin(o, h, g, bev, wob, emit=0):
    o.data.materials.clear(); o.data.materials.append(clay(h, emit))
    if bev: b = o.modifiers.new('b', 'BEVEL'); b.width = bev; b.segments = 5; b.limit_method = 'ANGLE'; b.angle_limit = .5
    if wob: s = o.modifiers.new('s', 'SUBSURF'); s.subdivision_type = 'SIMPLE'; s.levels = s.render_levels = 2; d = o.modifiers.new('d', 'DISPLACE'); d.texture = WOB; d.strength = wob * (.4 if PRO else 1); d.mid_level = .5; d.texture_coords = 'GLOBAL'
    for p in o.data.polygons: p.use_smooth = True
    if g: o.parent = g
    return o
def grp(loc=(0, 0, 0), rot=(0, 0, 0), s=1, g=None): e = D.objects.new('g', None); S.collection.objects.link(e); e.location, e.rotation_euler, e.scale = loc, rot, (s,) * 3; e.parent = g; return e
def box(g, x, y, z, w, d, h, c, bev=None, rot=(0, 0, 0), wob=.03, emit=0):   # z is the bottom
    bpy.ops.mesh.primitive_cube_add(size=1, location=(x, y, z + h / 2), rotation=rot); o = C.object; o.scale = (w, d, h); bpy.ops.object.transform_apply(location=False, rotation=False); return fin(o, c, g, min(w, d, h) * .32 if bev is None else bev, wob if min(w, d, h) > .12 else 0, emit)
def cyl(g, x, y, z, r, h, c, r2=None, bev=None, rot=(0, 0, 0), wob=.03, emit=0):
    bpy.ops.mesh.primitive_cone_add(radius1=r, radius2=r if r2 is None else r2, depth=h, vertices=22 if K == 'bake' else 48, location=(x, y, z + h / 2), rotation=rot); return fin(C.object, c, g, min(r, h) * .3 if bev is None else bev, wob if min(r, h) > .12 else 0, emit)
def ball(g, x, y, z, r, c, s=(1, 1, 1), emit=0, wob=.04):   # z is the centre
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r, segments=(20 if r > .15 else 10) if K == 'bake' else 40, ring_count=(13 if r > .15 else 7) if K == 'bake' else 24, location=(x, y, z)); o = C.object; o.scale = s; bpy.ops.object.transform_apply(location=False, rotation=False); return fin(o, c, g, 0, wob * min(1, r * 2), emit)
def tube(g, pts, r, c, closed=False, flat=1, emit=0):   # rolled clay string
    cu = D.curves.new('t', 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = r; cu.bevel_resolution = 1 if K == 'bake' else 6; cu.resolution_u = 4 if K == 'bake' else 16; cu.use_fill_caps = True; s = cu.splines.new('BEZIER'); s.bezier_points.add(len(pts) - 1); s.use_cyclic_u = closed
    for b, p in zip(s.bezier_points, pts): b.co = (p[0], p[1], p[2] / flat); b.handle_left_type = b.handle_right_type = 'AUTO'
    o = D.objects.new('t', cu); S.collection.objects.link(o); o.scale.z = flat; cu.materials.append(clay(c, emit)); o.parent = g; return o
def win(g, x, z, y, s=.26, c='ffe9a8', e=.35): box(g, x, y, z, s, .08, s * 1.15, c, .03, emit=e); 
def tree(g, x, y, z=0, s=1, k=0):
    e = grp((x, y, z), (0, 0, R.random() * 6), s, g); cyl(e, 0, 0, -.05, .09, .5, WOOD)
    if k: [cyl(e, 0, 0, .32 + i * .30, .44 - i * .11, .46, '3f9a63', .05, .04) for i in range(3)]
    else: c = R.choice(('5dbb5a', '78c95c', '46a865')); ball(e, 0, 0, .78, .42, c); ball(e, .24, .06, .62, .26, c); ball(e, -.22, -.08, .66, .27, c)
def cloud(x, y, z, s=1, c='ffffff'): e = grp((x, y, z), (0, 0, 0), s); [ball(e, a_, 0, b_, r, c, (1.15, .8, .85)) for a_, b_, r in ((0, .15, .62), (.7, 0, .46), (-.72, -.02, .48), (1.2, -.12, .28), (-1.2, -.12, .3))]
def house(g, x, y, z=0, s=1, c=CREAM, r=RED, rz=0):
    e = grp((x, y, z), (0, 0, rz), s, g); box(e, 0, 0, 0, .9, .8, .75, c); o = cyl(e, 0, 0, .70, .80, .52, r, .06, .05); o.rotation_euler.z = 0
    box(e, 0, -.40, 0, .22, .08, .40, WOOD, .03); win(e, .27, .33, -.40, .17); win(e, -.27, .33, -.40, .17); box(e, .26, .12, .85, .14, .14, .38, WHITE)
# --- the seven case studies, each one a landmark; front is -Y, about 2 wide ---
def console(g):   # operator console: a tower that is one big chat window
    box(g, 0, 0, 0, 2.5, .95, 3.1, BLUE, .22); box(g, 0, -.46, .45, 2.16, .14, 2.36, WHITE, .1)
    for i, c in enumerate((RED, YEL, GREEN)): ball(g, -.9 + i * .2, -.55, 2.92, .07, c)
    ball(g, -.82, -.56, 2.38, .15, YEL); box(g, .02, -.56, 2.22, 1.25, .12, .32, 'dfe5f2', .12); box(g, .28, -.58, 1.62, 1.3, .13, .38, BLUE, .15); ball(g, -.82, -.56, 1.22, .15, PINK); box(g, -.12, -.56, 1.05, .95, .12, .32, 'dfe5f2', .12); box(g, .1, -.58, .58, 1.7, .11, .24, 'ffe39a', .1); cyl(g, 0, 0, 3.05, .06, .5, INK); ball(g, 0, 0, 3.6, .15, RED)
def zobot(g):   # chatbot builder: a robot head on a wired base
    box(g, 0, 0, 0, 1.9, 1.3, .55, INK, .16); box(g, 0, 0, .62, 1.7, 1.2, 1.35, LILAC, .34); box(g, 0, -.58, .86, 1.28, .12, .78, INK, .2)
    for s in (-1, 1): ball(g, s * .3, -.66, 1.34, .14, '8ff0ff', emit=.8); cyl(g, s * .92, 0, 1.12, .22, .2, YEL, rot=(0, pi / 2, 0)); tube(g, [(s * .75, -.5, .3), (s * 1.15, -.75, .2), (s * 1.4, -.95, .16)], .05, YEL if s > 0 else TEAL); box(g, s * 1.5, -1.0, 0, .46, .4, .32, YEL if s > 0 else TEAL)
    tube(g, [(-.2, -.67, 1.08), (0, -.68, 1.0), (.2, -.67, 1.08)], .035, '8ff0ff', emit=.8); cyl(g, 0, 0, 1.95, .05, .34, INK); ball(g, 0, 0, 2.38, .16, RED)
def dsys(g):   # design system: building blocks that fit together
    box(g, -.55, 0, 0, 1.05, 1.05, 1.0, RED); box(g, .55, 0, 0, 1.0, 1.0, 1.0, BLUE); cyl(g, .55, 0, .98, .48, .85, YEL); cyl(g, -.55, 0, .98, .55, .95, TEAL, .04, .05); ball(g, .55, 0, 2.2, .42, PINK); [cyl(g, -.8 + i * .5, -.54, .4, .11, .1, WHITE, rot=(pi / 2, 0, 0)) for i in range(2)]; [cyl(g, .33 + i * .44, -.52, .4, .11, .1, WHITE, rot=(pi / 2, 0, 0)) for i in range(2)]
def reports(g):   # reports: towers as a bar chart, a pie on the roof
    box(g, 0, 0, 0, 2.5, 1.1, .3, WHITE)
    for i, (h, c) in enumerate(((1.0, YEL), (1.7, ORANGE), (1.3, TEAL), (2.5, BLUE))): box(g, -.9 + i * .6, 0, .25, .5, .7, h, c, .13); [win(g, -.9 + i * .6, .5 + j * .42, -.36, .2) for j in range(int(h / .45))]
    tube(g, [(-.95, -.1, 1.62), (-.3, -.1, 2.3), (.3, -.1, 1.95), (.9, -.1, 3.1)], .05, RED); [ball(g, x, -.1, z, .11, WHITE) for x, z in ((-.95, 1.62), (-.3, 2.3), (.3, 1.95), (.9, 3.1))]
def brand(g):   # brand configuration: a shop with an awning and a paint palette
    box(g, 0, 0, 0, 2.1, 1.3, 1.5, 'ffd9c9', .14); box(g, 0, 0, 1.45, 2.25, 1.42, .22, RED); box(g, -.42, -.64, .3, .95, .1, .75, '9bdcf5', .05); box(g, .6, -.64, 0, .5, .1, 1.0, TEAL, .06)
    [box(g, -.88 + i * .352, -.86, 1.08, .34, .6, .13, WHITE if i % 2 else RED, .06, (.42, 0, 0)) for i in range(6)]
    p = grp((0, -.1, 1.65), (0, 0, 0), 1, g); cyl(p, 0, 0, .1, .62, .16, WOOD, rot=(pi / 2, 0, 0)).location.z = .62; [ball(p, .36 * math.cos(t), -.12, .62 + .36 * math.sin(t), .12, c, (1, .5, 1)) for t, c in ((.4, YEL), (1.5, BLUE), (2.6, RED), (3.7, GREEN))]
def outbound(g):   # outbound messages: a post office, an envelope and a paper plane
    box(g, 0, 0, 0, 1.7, 1.2, 1.2, TEAL, .15); box(g, 0, 0, 1.15, 1.85, 1.32, .2, WHITE); box(g, 0, -.6, 0, .42, .1, .8, INK, .05); win(g, -.55, .5, -.6); win(g, .55, .5, -.6)
    e = grp((0, -.1, 1.36), (-.12, 0, 0), 1, g); box(e, 0, 0, 0, 1.25, .16, .82, WHITE, .07); tube(e, [(-.55, -.11, .72), (0, -.13, .34), (.55, -.11, .72)], .035, RED); ball(e, 0, -.12, .32, .1, RED, (1, .6, 1))
    me = D.meshes.new('pl'); me.from_pydata([(0, -.75, 0), (-.55, .5, .12), (0, .42, .04), (.55, .5, .12), (0, .42, -.24)], [], [(0, 2, 1), (0, 3, 2), (0, 4, 2)]); o = D.objects.new('pl', me); S.collection.objects.link(o); so = o.modifiers.new('q', 'SOLIDIFY'); so.thickness = .07; fin(o, YEL, g, .02, 0); o.location = (1.0, -.5, 2.85); o.rotation_euler = (-.45, .3, 2.2); tube(g, [(.45, -.2, 2.2), (.55, -.6, 2.45), (.8, -.35, 2.6)], .03, WHITE)
def feedback(g):   # rating and feedback: a smiling lighthouse with stars
    cyl(g, 0, 0, 0, .78, 1.9, YEL, .58, .14); cyl(g, 0, 0, .72, .72, .28, WHITE, .68, .06); cyl(g, 0, 0, 1.85, .72, .16, WHITE); cyl(g, 0, 0, 2.0, .42, .42, 'fff1b8', emit=.6); cyl(g, 0, 0, 2.38, .56, .5, RED, .05, .05)
    [ball(g, s * .2, -.64, 1.5, .065, INK) for s in (-1, 1)]; tube(g, [(-.22, -.65, 1.30), (0, -.70, 1.17), (.22, -.65, 1.30)], .035, INK)
    for i, (x, z, s) in enumerate(((-.95, 1.5, .24), (1.0, 1.8, .3), (.86, .95, .2))):
        me = D.meshes.new('st'); n = [(s * (1 if j % 2 == 0 else .48) * math.sin(j * pi / 5), 0, s * (1 if j % 2 == 0 else .48) * math.cos(j * pi / 5)) for j in range(10)]; me.from_pydata([(p[0], -.07, p[2]) for p in n] + [(p[0], .07, p[2]) for p in n], [], [list(range(9, -1, -1)), list(range(10, 20))] + [(j, (j + 1) % 10, (j + 1) % 10 + 10, j + 10) for j in range(10)]); o = D.objects.new('st', me); S.collection.objects.link(o); fin(o, ORANGE, g, .035, 0); o.location = (x, -.35, z)
# --- galleries and lab ---
def ui(g):   # a control panel: dial, switches, slider
    box(g, 0, 0, 0, 2.5, 1.9, .5, INK, .2); cyl(g, -.55, .2, .46, .55, .42, RED); box(g, -.55, -.05, .86, .1, .4, .06, WHITE, .02); [(box(g, .62, .5 - i * .52, .48, .8, .38, .16, c, .08), ball(g, .62 + (.2 if i == 0 else -.2), .5 - i * .52, .68, .17, WHITE)) for i, c in enumerate((GREEN, 'c9cedb'))]; box(g, 0, -.68, .48, 1.9, .12, .08, 'c9cedb', .03); ball(g, .3, -.68, .62, .17, YEL)
def prompt(g):   # stacked cards and a speech bubble
    box(g, 0, 0, 0, 2.0, 1.3, .3, ORANGE, .12); [box(g, -.45 + i * .3, .25 - i * .25, .25, 1.15, .12, 1.45 - i * .16, c, .08, (-.1, 0, .06 * (1 - i))) for i, c in enumerate((PINK, YEL, WHITE))]; [box(g, .13 - (.12 if j == 2 else 0), -.36, .92 - j * .22, .8 - (.25 if j == 2 else 0), .06, .09, ORANGE if j == 0 else 'd8c8b4', .03) for j in range(3)]
    e = grp((.95, .0, 1.55), (0, 0, -.1), 1, g); ball(e, 0, 0, .35, .5, BLUE, (1.1, .5, .8)); cyl(e, -.25, 0, -.22, .02, .35, BLUE, .16, .01); [ball(e, -.24 + j * .24, -.25, .36, .07, WHITE) for j in range(3)]
def lab(g):   # observatory
    cyl(g, 0, 0, 0, 1.0, .95, WHITE); cyl(g, 0, 0, .9, 1.06, .16, INK); ball(g, 0, 0, 1.0, .95, BLUE); box(g, 0, -.62, 1.25, .34, .5, .75, INK, .08, (-.6, 0, 0)); cyl(g, 0, -.98, 1.38, .17, 1.0, YEL, .2, .05, (.85, 0, 0)); box(g, 0, -.98, 0, .4, .12, .62, RED, .06); [win(g, s * .55, .32, -.86, .2) for s in (-1, 1)]
def sunny(g):
    before = set(D.objects); bpy.ops.import_scene.gltf(filepath=str(REPO / 'portfolio-motion/_hero3d/public/sunny.glb'))
    for o in [o for o in D.objects if o not in before]:
        o.animation_data_clear()
        if o.name.startswith('SUNNY_ROOT'): o.parent = g; o.location = (0, 0, 0)
        if o.type == 'MESH' and ('STEM' in o.name or 'TIP' in o.name): o.hide_render = True
    C.view_layer.update(); body = next(o for o in D.objects if o not in before and o.name.startswith('SUNNY_BODY')); T = max((g.matrix_world.inverted() @ body.matrix_world @ Vector(v)).z for v in body.bound_box) - .05; print('SUNNY TOP', T)
    tube(g, [(0, 0, T - .05), (.01, 0, T + .14), (0, 0, T + .28)], .05, '55b04f'); [ball(g, s * .24, 0, T + .38, .25, '7cc943', (1.15, .5, .42)).__setattr__('rotation_euler', (0, -s * .5, 0)) for s in (-1, 1)]
def puppy(g):
    before = set(D.objects); bpy.ops.import_scene.gltf(filepath=str(REPO / 'Portfolio/assets/sunny/3d/puppy/puppy.glb'))
    for o in [o for o in D.objects if o not in before]:
        if o.name.startswith('Icosphere'): o.hide_render = True
        if o.type == 'ARMATURE':
            act = D.actions.get('Sit_Idle')
            if act: o.animation_data_create(); o.animation_data.action = act; o.animation_data.action_slot = act.slots[0]
            o.parent = g
def mascots(g): cyl(g, 0, 0, 0, 1.25, .28, PINK); cyl(g, 0, 0, .24, 1.0, .12, WHITE); sunny(grp((-.25, .1, .34), (0, 0, -.1), .95, g)); puppy(grp((.72, -.35, .34), (0, 0, -.35), .72, g))
def car(g, x, y, z, c, rz=0): e = grp((x, y, z), (0, 0, rz), 1, g); box(e, 0, 0, .08, .72, .36, .22, c, .08); box(e, -.04, 0, .26, .4, .32, .2, 'cfefff', .07); [cyl(e, i * .22, j * .17, .02, .1, .08, INK, rot=(pi / 2, 0, 0)) for i in (-1, 1) for j in (-1, 1)]
SIGN = {}
def light(kind, loc, to, e, c='ffffff', size=1):
    l = D.lights.new('l', kind); l.energy = e; l.color = rgb(c); o = D.objects.new('l', l); S.collection.objects.link(o); o.location = loc; o.rotation_euler = (Vector(to) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
    if kind == 'AREA': l.size = size
    elif kind == 'SUN': l.angle = size
    else: l.shadow_soft_size = size
def cam(loc, to, lens, sx=0, sy=0, f=None, stop=3): c = D.cameras.new('c'); o = D.objects.new('c', c); S.collection.objects.link(o); S.camera = o; o.location = loc; o.rotation_euler = (Vector(to) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); c.lens = lens; c.shift_x, c.shift_y = sx, sy; c.clip_end = 900; c.dof.use_dof = bool(f); c.dof.focus_distance = f or 10; c.dof.aperture_fstop = stop
def sky(top, low, st=1):
    w = D.worlds.new('w'); S.world = w; w.use_nodes = True; t = w.node_tree; g = t.nodes.new('ShaderNodeTexCoord'); x = t.nodes.new('ShaderNodeSeparateXYZ'); r = t.nodes.new('ShaderNodeValToRGB'); mp = t.nodes.new('ShaderNodeMapRange'); t.links.new(g.outputs['Window'], x.inputs[0]); t.links.new(x.outputs[1], r.inputs[0]); r.color_ramp.elements[0].color = (*rgb(low), 1); r.color_ramp.elements[1].color = (*rgb(top), 1); t.links.new(r.outputs[0], t.nodes['Background'].inputs[0]); t.nodes['Background'].inputs[1].default_value = st
def calm(a, b, c, d):   # every product in the same four clays; yellow is kept for Sunny
    for h in (BLUE, LILAC, 'ffd9c9'): MAP[h] = a
    for h in (RED, ORANGE, TEAL, PINK, WOOD): MAP[h] = b
    for h in (YEL, GREEN, 'dfe5f2', 'ffe39a', 'c9cedb', '9bdcf5', 'fff1b8', 'ffe9a8'): MAP[h] = c
    MAP[INK] = d
def stage(c, far=9):   # seamless paper backdrop
    pts = [(-14, 0)] + [(far + 5 * math.sin(t * pi / 24), 5 - 5 * math.cos(t * pi / 24)) for t in range(13)] + [(far + 5, 40)]; me = D.meshes.new('st'); me.from_pydata([(x, y, z) for y, z in pts for x in (-60, 60)], [], [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(len(pts) - 1)]); o = D.objects.new('st', me); S.collection.objects.link(o); m = clay(c).copy(); fin(o, c, None, 0, 0); o.data.materials[0] = m; b = m.node_tree.nodes['Principled BSDF']; [m.node_tree.links.remove(l) for l in list(b.inputs['Base Color'].links) + list(b.inputs['Normal'].links)]; b.inputs['Base Color'].default_value = (*rgb(c), 1); b.inputs['Roughness'].default_value = .85; b.inputs['Coat Weight'].default_value = 0
def softbox(k=1): light('AREA', (-8, -9, 11), (0, 0, 1.5), 1500 * k, 'fff3e2', 6); light('AREA', (10, -8, 5), (0, 0, 1.5), 350 * k, 'e2ebff', 8); light('AREA', (3, 6, 10), (0, 0, 2), 500 * k, 'ffffff', 5)
FN = dict(console=console, zobot=zobot, dsys=dsys, reports=reports, brand=brand, outbound=outbound, feedback=feedback, ui=ui, prompt=prompt, lab=lab, mascot=mascots); TOP = dict(console=3.9, zobot=2.7, dsys=2.8, reports=3.35, brand=3.05, outbound=3.1, feedback=3.05, ui=1.35, prompt=2.5, lab=2.25, mascot=2.0)
def land(k, g): FN[k](g); C.view_layer.update(); SIGN[k] = g.matrix_world @ Vector((0, 0, TOP[k])); SIGN[k + '_foot'] = g.matrix_world @ Vector((0, -.9, 0))
if PRO: S.view_settings.exposure = 0
exec((Path(__file__).parent / f'{K}.py').read_text())
r = S.render; r.engine = 'CYCLES'; c = S.cycles; c.samples = SPP; c.use_denoising = True; c.max_bounces = 6
pr = C.preferences.addons['cycles'].preferences; pr.compute_device_type = 'METAL'; pr.get_devices(); [setattr(d, 'use', d.type != 'CPU') for d in pr.devices]; c.device = 'GPU'
S.view_settings.view_transform = 'Khronos PBR Neutral'; r.resolution_x = W; r.resolution_y = round(W * .625); r.resolution_percentage = 100; r.filepath = OUT; C.view_layer.update()
Path(OUT + '.json').write_text(json.dumps({k: [round(v[0], 4), round(1 - v[1], 4)] for k, p in SIGN.items() for v in [world_to_camera_view(S, S.camera, p)]})); bpy.ops.render.render(write_still=True)
