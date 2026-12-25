"""Clay home pages. Blender -b --factory-startup -P clay.py -- <city|world|house|train|islands|wheel|tree|shelf|book> <out.png> [width] [samples]
Every case study is a small clay landmark, reused in each set. Also writes <out>.json: where each sign sits, 0..1."""
import os, bpy, sys, math, json, random
from pathlib import Path
from mathutils import Vector, Matrix
from bpy_extras.object_utils import world_to_camera_view
a = sys.argv[sys.argv.index('--') + 1:]; K, OUT, W, SPP = a[0], a[1], int(a[2]), int(a[3]); REPO = Path.home() / 'Documents/GitHub'
bpy.ops.wm.read_factory_settings(use_empty=True); D, C = bpy.data, bpy.context; S = C.scene; R = random.Random(5); pi = math.pi
def rgb(h): return tuple((c / 12.92 if c <= .04045 else ((c + .055) / 1.055) ** 2.4) for c in (int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)))
PLANT = {'7fbd38', '8fca45', '9dd452', '6cb233', '86c43a', 'a5d64a', '5da334', '7dbd3c', '9ccf48', '3b7a33', '3f8f4e', '56a854', '69a836', '78b53a', '4f9a4a'}; STONE = {'8b8da6', '7f829f', '999bb0', 'abacbd'}; GROUND = {'8b8da6', '7f829f', '999bb0', 'abacbd', '7fbd38', '8fca45', '9dd452'}; WHO = os.environ.get('ONE', '0')
SWAP = {'1': {'7fbd38': '86bb52', '8fca45': '97c860', '9dd452': 'a6d36c', '6cb233': '6fae48', '86c43a': '8bc057', 'a5d64a': 'a9d168', '8b8da6': '8d86b4', '7f829f': '7d76a8', '999bb0': '9f98c2', 'abacbd': 'b1abcf'},
        '2': {'8b8da6': 'a8958f', '7f829f': '9a8784', '999bb0': 'b8a69c', 'abacbd': 'c6b6aa'},
        '3': {'7fbd38': '6cc080', '8fca45': '7fcd8c', '9dd452': '92d99a', '6cb233': '4fae86', '86c43a': '73c79c', 'a5d64a': 'a0deb4', '5da334': '3f9c78', '7dbd3c': '5fb88e', '9ccf48': '8ad3a6', '3b7a33': '2c6f5c', '8b8da6': '87a3a6', '7f829f': '789699', '999bb0': '98b2b3', 'abacbd': 'abc2c0'},
        '6': {'7fbd38': '6ea47e', '8fca45': '7cb088', '9dd452': '8abb92', '6cb233': '4f8f6a', '86c43a': '69a57a', 'a5d64a': '8abf8c', '8b8da6': '84799f', '7f829f': '766b93', '999bb0': '9287ac', 'abacbd': 'a297b8'}}.get(WHO, {})
TURF = {'1': ('acd35e', '76ad48', '639a40', 'c6e07c', '45875a'), '3': ('97d98e', '55b078', '479c6b', 'baeba4', '2a7f64'), '6': ('8cbf92', '5a946f', '4d8563', 'a9d2a4', '37595f')}.get(WHO, ('a9d443', '6fae35', '5d9c30', 'c3e45c', '3c8a3a'))
M = {}; MAP = {}; PRO = K in ('jar', 'counter', 'orbit', 'quest', 'stack', 'gacha', 'doors', 'pick', 'worlds', 'worlds2', 'bake')   # calm, few-colour sets led by Sunny
def clay(h, emit=0):
    h = MAP.get(h, h)
    if (h, emit) in M: return M[h, emit]
    m = D.materials.new(h); m.use_nodes = True; t = m.node_tree; b = t.nodes['Principled BSDF']; i = b.inputs; c = rgb(SWAP.get(h, h))
    i['Roughness'].default_value = .78; i['Subsurface Weight'].default_value = 0; i['Specular IOR Level'].default_value = .25; i['Subsurface Radius'].default_value = (.5, .3, .2); i['Subsurface Scale'].default_value = .12; i['Coat Weight'].default_value = 0; i['Coat Roughness'].default_value = .16
    co = t.nodes.new('ShaderNodeTexCoord'); L = t.links.new
    def tex(kind, sc, **k):
        n = t.nodes.new(kind); n.inputs['Scale'].default_value = sc; L(co.outputs['Object'], n.inputs['Vector']); [setattr(n.inputs[x], 'default_value', y) for x, y in k.items()]; return n.outputs[0]
    big, mid, fine = tex('ShaderNodeTexNoise', 1.7, Detail=2), tex('ShaderNodeTexNoise', 6.5, Detail=3), tex('ShaderNodeTexNoise', 42, Detail=2); nrm = None   # thumb dents, tool marks, grain
    for v, st, d in ((big, .45, .22), (mid, .38, .05), (fine, .20, .012)):
        bp = t.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = st * ((0 if os.environ.get('ONE') == '5' else .10) if K == 'bake' else .45 if PRO else 1); bp.inputs['Distance'].default_value = d; L(v, bp.inputs['Height']); nrm and L(nrm, bp.inputs['Normal']); nrm = bp.outputs[0]
    L(nrm, i['Normal']); mx = t.nodes.new('ShaderNodeMix'); mx.data_type = 'RGBA'; mx.inputs[6].default_value = (*[x * .95 for x in c], 1); mx.inputs[7].default_value = (*[min(1, x * 1.04) for x in c], 1); L(big, mx.inputs[0])
    def ao(inside, dist, lo, hi):   # hand-painted touches: 1 where an edge sticks out, or where a corner folds in
        n = t.nodes.new('ShaderNodeAmbientOcclusion'); n.samples = 3; n.inside = inside; n.inputs['Distance'].default_value = dist; r_ = t.nodes.new('ShaderNodeMapRange'); L(n.outputs['AO'], r_.inputs[0]); r_.inputs[1].default_value, r_.inputs[2].default_value, r_.inputs[3].default_value, r_.inputs[4].default_value = lo, hi, 1, 0; return r_.outputs[0]
    def over(prev, fac, col, k):
        m_ = t.nodes.new('ShaderNodeMix'); m_.data_type = 'RGBA'; q_ = t.nodes.new('ShaderNodeMath'); q_.operation = 'MULTIPLY'; L(fac, q_.inputs[0]); q_.inputs[1].default_value = k; L(q_.outputs[0], m_.inputs[0]); L(prev, m_.inputs[6]); m_.inputs[7].default_value = (*col, 1); return m_.outputs[2]
    deep = [c[0] * .30, c[1] * .24, min(1, c[2] * .42 + .02)]; lite = [min(1, x * 1.35 + .16) for x in c]
    o1 = over(mx.outputs[2], ao(False, .30 if h in GROUND else .09, .20, .80), deep, .58 if h in GROUND else .34); L(over(o1, ao(True, .055 if h in GROUND else .03, .35, .80), lite, .70 if h in GROUND else .5), i['Base Color'])
    if h in GROUND or h in ('a5653a', 'a6663b'):
        src = i['Base Color'].links[0].from_socket; geo = t.nodes.new('ShaderNodeNewGeometry'); sp = t.nodes.new('ShaderNodeSeparateXYZ'); L(geo.outputs['Normal'], sp.inputs[0])
        def rng(o_, a0, a1): r_ = t.nodes.new('ShaderNodeMapRange'); L(o_, r_.inputs[0]); r_.inputs[1].default_value, r_.inputs[2].default_value = a0, a1; return r_.outputs[0]
        if h in STONE: src = over(src, rng(tex('ShaderNodeTexNoise', 1.1, Detail=3), .46, .66), rgb('b9a8a6'), .35); src = over(src, rng(tex('ShaderNodeTexNoise', 3.2, Detail=5, Roughness=.7), .56, .62), rgb('d5cfdc'), .30); src = over(src, rng(sp.outputs[2], .35, .95), rgb('e3dbe6'), .45); src = over(src, rng(sp.outputs[2], -.1, -.8), rgb('4a3f86'), .45); i['Roughness'].default_value = .92; i['Specular IOR Level'].default_value = .12
        elif h in GROUND: src = over(src, rng(tex('ShaderNodeTexNoise', 1.1, Detail=2), .40, .66), rgb(TURF[0]), .55); src = over(src, rng(tex('ShaderNodeTexNoise', 7, Detail=3), .50, .64), rgb(TURF[1]), .22); src = over(src, rng(tex('ShaderNodeTexNoise', 34, Detail=2), .50, .62), rgb(TURF[2]), .13); fold = over(src, rng(sp.outputs[2], .97, .72), rgb(TURF[3]), .55); src = over(fold, rng(sp.outputs[2], .55, -.10), rgb(TURF[4]), .80)
        else:
            mp = t.nodes.new('ShaderNodeMapping'); L(co.outputs['Object'], mp.inputs[0]); mp.inputs['Scale'].default_value = (26, 26, 2.2) if h == 'a5653a' else (2.2, 26, 26); n_ = t.nodes.new('ShaderNodeTexNoise'); n_.inputs['Scale'].default_value = 1; n_.inputs['Detail'].default_value = 3; L(mp.outputs[0], n_.inputs['Vector']); src = over(src, rng(n_.outputs[0], .50, .62), rgb('5e3219'), .60)
        L(src, i['Base Color'])
    if h in ('c3cbe0', '4f7fd6', 'f0b02e'): i['Metallic'].default_value = .12; i['Roughness'].default_value = .42; i['Specular IOR Level'].default_value = .5
    if h in PLANT: i['Roughness'].default_value = .95; i['Coat Weight'].default_value = 0; i['Specular IOR Level'].default_value = .08; i['Subsurface Weight'].default_value = 0
    if h in ('f0e2c8', '8fc3e8'): i['Roughness'].default_value = .75; i['Coat Weight'].default_value = 0; L(over(i['Base Color'].links[0].from_socket, tex('ShaderNodeTexNoise', 3.4, Detail=4), [x * .66 for x in c], .45), i['Base Color'])
    if h in ('ff4a1a', 'ff7a24', 'ffa53a', 'ffdc6a'): emit = .9
    if emit: i['Emission Color'].default_value = (*c, 1); i['Emission Strength'].default_value = emit
    M[h, emit] = m; return m
BLUE, YEL, RED, WHITE, INK, GREEN, PINK, TEAL, ORANGE, LILAC, CREAM, GRASS, ROAD, WOOD, SEA = '3f7df0', 'ffc83a', 'f2604a', 'fbf6ec', '2c3040', '4fae5a', 'f79ab0', '2fa79b', 'f58a3c', 'a78bea', 'f6e3c0', '9fce7d', '7b7f90', 'b9794a', '6fbfe6'
WOB = D.textures.new('w', 'CLOUDS'); WOB.noise_scale = .9
def fin(o, h, g, bev, wob, emit=0):
    o.data.materials.clear(); o.data.materials.append(clay(h, emit))
    if bev: b = o.modifiers.new('b', 'BEVEL'); b.width = bev * (.62 if bev > .03 else 1); b.segments = 5; b.limit_method = 'ANGLE'; b.angle_limit = .5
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
def win(g, x, z, y, s=.26, c='ffe9a8', e=1.1): box(g, x, y, z, s, .08, s * 1.15, c, .03, emit=e); 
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
    ball(g, -.82, -.56, 2.38, .15, YEL); box(g, .02, -.56, 2.22, 1.25, .12, .32, 'dfe5f2', .12); box(g, .28, -.58, 1.62, 1.3, .13, .38, 'GLOW', .15, emit=1.1); ball(g, -.82, -.56, 1.22, .15, PINK); box(g, -.12, -.56, 1.05, .95, .12, .32, 'dfe5f2', .12); box(g, .1, -.58, .58, 1.7, .11, .24, 'GLOW', .1, emit=1.1); cyl(g, 0, 0, 3.05, .06, .5, INK); ball(g, 0, 0, 3.6, .15, RED)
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
T_ = random.Random(3)
def tiles(g, w, y0, z0, y1, z1, col, rows=4, cols=6):   # a roof slope of separate tiles, from the eave (y0,z0) up to the ridge (y1,z1)
    a_ = math.atan2(z1 - z0, y1 - y0); L_ = math.hypot(y1 - y0, z1 - z0); tw, tl = w / cols, L_ / rows
    for r_ in range(rows):
        for k in range(cols + r_ % 2):
            x = -w / 2 + tw * (k + (.5 if r_ % 2 == 0 else 0)); ww = tw * .95
            if r_ % 2 and k in (0, cols): x += tw / 4 * (1 if k == 0 else -1); ww = tw * .46
            f = (r_ + .5) / rows; box(g, x, y0 + (y1 - y0) * f, z0 + (z1 - z0) * f + .0, ww, tl * 1.18, .085, col, .045, (a_ + .10, 0, T_.uniform(-.05, .05)), 0)
def beam(g, p, q, r=.075, c='WOODH'):   # a straight beam between two points
    p, q = Vector(p), Vector(q); m = (p + q) / 2; L_ = (q - p).length; o = box(g, 0, 0, 0, r * 2, r * 2, L_, c, r * .5, wob=0); o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = (q - p).to_track_quat('Z', 'Y'); o.location = m; return o
def roof(g, w, d, z, h, col, rows=4, cols=6, over=.16):   # ridge runs left to right, so the tiles face you
    y = d / 2 + over; tiles(g, w + .14, -y, z, 0, z + h, col, rows, cols); tiles(g, w + .14, y, z, 0, z + h, col, 2, 3)
    me = D.meshes.new('gb'); hw = w / 2 - .02; v = [(sx * hw, yy, zz) for sx in (-1, 1) for yy, zz in ((-d / 2, z), (d / 2, z), (0, z + h * .92))]; me.from_pydata(v, [], [(0, 2, 1), (3, 4, 5), (0, 1, 4, 3), (0, 3, 5, 2), (1, 2, 5, 4)]); o = D.objects.new('gb', me); S.collection.objects.link(o); fin(o, 'PLAST', g, 0, 0); [setattr(p, 'use_smooth', False) for p in me.polygons]
    for sx in (-1, 1): beam(g, (sx * (w / 2 + .11), -y - .05, z - .03), (sx * (w / 2 + .11), .0, z + h + .07), .075); beam(g, (sx * (w / 2 + .11), y, z - .03), (sx * (w / 2 + .11), .0, z + h + .07), .075)
    beam(g, (-w / 2 - .26, 0, z + h + .09), (w / 2 + .26, 0, z + h + .09), .095)
def posts(g, w, d, h, z=.16):
    [box(g, a_ * w / 2, b_ * d / 2, z, .18, .18, h, 'WOODV', .05, wob=0) for a_ in (-1, 1) for b_ in (-1, 1)]; box(g, 0, -d / 2 - .02, z + h - .10, w + .2, .16, .14, 'WOODH', .05, wob=0)
def plinth(g, w, d, h=.2, n=6):   # a course of cut stones
    box(g, 0, 0, -.04, w - .1, d - .1, h, 'STONEB', .04, wob=0); [box(g, -w / 2 + w / n * (k + .5), -d / 2 + .02, -.05, w / n * .93, .24, h + T_.uniform(0, .07), 'STONEB' if k % 2 else 'STONEC', .06, wob=0) for k in range(n)]; [box(g, a_ * (w / 2 - .02), -d / 2 + d / 3 * (k + .5), -.05, .22, d / 3 * .92, h + T_.uniform(0, .06), 'STONEC' if k % 2 else 'STONEB', .06, wob=0) for a_ in (-1, 1) for k in range(3)]
def door(g, x, y, z, w, h, c='TILEB'):   # planks, iron bands, a frame and a lintel
    [box(g, x - w / 2 + w / 3 * (k + .5), y, z, w / 3 * .95, .08, h, c, .02, wob=0) for k in range(3)]; [box(g, x, y - .05, z + h * f, w, .04, .06, 'STEEL', .015, wob=0) for f in (.2, .72)]; [box(g, x + a_ * (w / 2 + .05), y - .02, z, .11, .16, h + .03, 'WOODV', .03, wob=0) for a_ in (-1, 1)]; box(g, x, y - .04, z + h, w + .34, .20, .14, 'WOODH', .05, wob=0); ball(g, x + w * .32, y - .08, z + h * .48, .035, 'GOLD', wob=0); box(g, x, y - .16, z - .12, w + .34, .30, .12, 'STONEC', .04, wob=0)
def window(g, x, y, z, w, h):   # lit from inside
    box(g, x, y, z, w, .07, h, 'LAMP', .02, wob=0, emit=1.15); [box(g, x + a_ * w / 2, y - .03, z - .03, .07, .12, h + .06, 'WOODV', .02, wob=0) for a_ in (-1, 1)]; box(g, x, y - .05, z - .10, w + .22, .18, .09, 'WOODH', .03, wob=0); box(g, x, y - .04, z + h, w + .18, .15, .09, 'WOODH', .03, wob=0); box(g, x, y - .03, z, .035, .08, h, 'WOODV', .01, wob=0); box(g, x, y - .03, z + h * .48, w, .08, .035, 'WOODH', .01, wob=0)
_plane = outbound
def outbound(g):   # post office
    plinth(g, 1.95, 1.4); box(g, 0, 0, .12, 1.65, 1.15, 1.12, 'PLAST', .05, wob=0); posts(g, 1.7, 1.2, 1.12); door(g, 0, -.60, .20, .44, .76); window(g, -.56, -.60, .56, .34, .38); window(g, .56, -.60, .56, .34, .38); roof(g, 1.75, 1.2, 1.24, .78, 'TILER')
    e = grp((0, -.42, 1.62), (-.16, .05, 0), 1, g); box(e, 0, 0, 0, 1.12, .12, .74, 'PAPER', .05, wob=0); [beam(e, (a_ * .52, -.08, .68), (0, -.10, .32), .024, 'TILER') for a_ in (-1, 1)]; [beam(e, (a_ * .52, -.08, .06), (a_ * .14, -.09, .36), .016, 'WOODH') for a_ in (-1, 1)]; ball(e, 0, -.10, .32, .11, 'RED2', (1, .6, 1), wob=0)
    me = D.meshes.new('pl'); me.from_pydata([(0, -.75, 0), (-.55, .5, .12), (0, .42, .04), (.55, .5, .12), (0, .42, -.24)], [], [(0, 2, 1), (0, 3, 2), (0, 4, 2)]); o = D.objects.new('pl', me); S.collection.objects.link(o); so = o.modifiers.new('q', 'SOLIDIFY'); so.thickness = .07; fin(o, 'PAPER', g, .02, 0); o.location = (1.05, -.5, 2.85); o.rotation_euler = (-.45, .3, 2.2)
def brand(g):   # paint shop
    plinth(g, 2.4, 1.5, .2, 7); box(g, 0, 0, .12, 2.05, 1.25, 1.36, 'PLASTB', .05, wob=0); posts(g, 2.1, 1.3, 1.36); door(g, .62, -.65, .20, .46, .92, 'TILER'); box(g, -.42, -.62, .42, .98, .07, .62, 'LAMP', .02, wob=0, emit=.8); [box(g, -.42 + a_ * .52, -.68, .36, .09, .14, .74, 'WOODV', .03, wob=0) for a_ in (-1, 1)]; box(g, -.42, -.76, .30, 1.24, .30, .11, 'WOODH', .04, wob=0)
    for x, c_ in ((-.76, 'RED2'), (-.42, 'TILEB'), (-.08, 'GRN2')): cyl(g, x, -.78, .41, .115, .22, 'STEEL', .125, .02, wob=0); cyl(g, x, -.78, .61, .105, .05, c_, .105, .015, wob=0)
    [box(g, -.93 + i_ * .31, -.92, 1.14, .30, .62, .09, 'PAPER' if i_ % 2 else 'TILER', .04, (.46, 0, 0), 0) for i_ in range(7)]; roof(g, 2.1, 1.3, 1.50, .74, 'TILEP', 4, 7)
    p = grp((0, -.66, 1.72), (-.10, .08, 0), 1, g); cyl(p, 0, 0, 0, .56, .13, 'WOODH', .56, .04, (pi / 2, 0, 0), 0).location.z = .56; [ball(p, .34 * math.cos(t), -.10, .56 + .34 * math.sin(t), .115, c_, (1, .5, 1), wob=0) for t, c_ in ((.5, 'YEL2'), (1.5, 'TILEB'), (2.5, 'RED2'), (3.6, 'GRN2'), (5.5, 'PAPER'))]; beam(p, (-.5, -.20, -.02), (.42, -.22, .92), .035, 'WOODV'); beam(p, (.40, -.22, .90), (.55, -.22, 1.05), .06, 'STEEL'); ball(p, .62, -.22, 1.13, .10, 'RED2', (.8, .7, 1.3), wob=0)
def feedback(g):   # lighthouse
    for k in range(6):
        z = .02 + k * .30; r_ = .80 - k * .042; n = 11 - k // 2; cyl(g, 0, 0, z, r_ - .05, .31, 'YEL2', r_ - .09, .02, wob=0)
        if k in (0, 5): [box(g, (r_ - .06) * math.cos(a_), (r_ - .06) * math.sin(a_), z - .03, .43 if k == 0 else .36, .24, .30, 'STONEB' if q_ % 2 else 'STONEC', .06, (0, 0, a_ + pi / 2), 0) for q_, a_ in enumerate([2 * pi * q / n for q in range(n)])]
    for a_, z in ((-2.6, .55), (-.6, .75), (-2.2, 1.05), (-.9, .42), (-.35, 1.30), (-2.85, 1.35)): r_ = .72 - z * .10; box(g, r_ * math.cos(a_), r_ * math.sin(a_), z, .30, .12, .17, 'PAPER', .04, (0, 0, a_ + pi / 2), 0)
    cyl(g, 0, 0, 1.84, .80, .12, 'WOODH', .80, .04, wob=0); [box(g, .72 * math.cos(a_), .72 * math.sin(a_), 1.92, .06, .06, .26, 'WOODV', .02, (0, 0, a_), 0) for a_ in [2 * pi * q / 12 for q in range(12)]]; tube(g, [(.72 * math.cos(a_), .72 * math.sin(a_), 2.20) for a_ in [2 * pi * q / 12 for q in range(12)]], .035, 'WOODH', True)
    cyl(g, 0, 0, 1.94, .40, .50, 'LAMP', .40, .03, wob=0, emit=1.3); [box(g, .42 * math.cos(a_), .42 * math.sin(a_), 1.94, .06, .06, .50, 'INKK', .015, (0, 0, a_), 0) for a_ in [2 * pi * q / 8 + .2 for q in range(8)]]
    for k in range(3):
        r_ = .62 - k * .17; n = 13 - k * 3
        for q in range(n): a_ = 2 * pi * (q + k * .5) / n; o = box(g, (r_ - .05) * math.cos(a_), (r_ - .05) * math.sin(a_), 2.44 + k * .19, 2 * pi * r_ / n * .95, .30, .07, 'TILER', .03, (0, 0, a_ - pi / 2), 0); o.rotation_euler = Matrix.Rotation(a_ - pi / 2, 3, 'Z').to_4x4().to_3x3().to_euler() if 0 else (Matrix.Rotation(a_ - pi / 2, 3, 'Z') @ Matrix.Rotation(-.80, 3, 'X')).to_euler()
    cyl(g, 0, 0, 2.42, .55, .56, 'TILER', .05, .02, wob=0); ball(g, 0, 0, 3.05, .09, 'GOLD', wob=0)
    [ball(g, s_ * .2, -.63, 1.42, .075, 'INKK', wob=0) for s_ in (-1, 1)]; tube(g, [(-.22, -.65, 1.22), (0, -.71, 1.09), (.22, -.65, 1.22)], .04, 'INKK')
    for i_, (x, z, s_) in enumerate(((-.98, 1.5, .24), (1.0, 1.8, .3), (.90, .95, .2))):
        n = [(s_ * (1 if q % 2 == 0 else .48) * math.sin(q * pi / 5), s_ * (1 if q % 2 == 0 else .48) * math.cos(q * pi / 5)) for q in range(10)]; vs = [(0, -.13, 0), (0, .13, 0)] + [(a_, 0, b_) for a_, b_ in n]; me = D.meshes.new('st'); me.from_pydata(vs, [], [(0, 2 + (q + 1) % 10, 2 + q) for q in range(10)] + [(1, 2 + q, 2 + (q + 1) % 10) for q in range(10)]); o = D.objects.new('st', me); S.collection.objects.link(o); fin(o, 'GOLD', g, 0, 0); [setattr(p, 'use_smooth', False) for p in me.polygons]; o.location = (x, -.35, z)
def console(g):   # operator console: a great screen set in stone and timber
    plinth(g, 3.0, 1.2, .30, 7); box(g, 0, .05, .2, 2.4, .75, 2.95, 'WOODV', .06, wob=0); box(g, 0, -.36, .42, 2.05, .14, 2.45, 'NAVY', .05, wob=0)
    for a_ in (-1, 1):
        for k in range(6): box(g, a_ * 1.20, -.12, .22 + k * .47, .44 + .05 * (k % 2), .86, .45, 'STONEB' if (k + (a_ > 0)) % 2 else 'STONEC', .07, wob=0)
    box(g, 0, -.12, 3.02, 3.0, .95, .28, 'WOODH', .08, wob=0); [ball(g, a_ * 1.2, -.62, 3.16, .08, 'STEEL', wob=0) for a_ in (-1, 0, 1)]; box(g, 0, -.40, .30, 2.1, .30, .16, 'WOODH', .05, wob=0); [ball(g, -.84 + i_ * .2, -.45, 2.70, .065, c_, wob=0) for i_, c_ in enumerate(('RED2', 'YEL2', 'GRN2'))]
    ball(g, -.76, -.46, 2.30, .14, 'YEL2', (1, .5, 1), wob=0); box(g, .06, -.45, 2.14, 1.22, .10, .32, 'PAPER', .06, wob=0, emit=.45); box(g, .26, -.45, 1.62, 1.30, .10, .36, 'GLOW', .06, wob=0, emit=1.1); ball(g, -.76, -.46, 1.26, .14, 'RED2', (1, .5, 1), wob=0); box(g, -.06, -.45, 1.10, .98, .10, .32, 'PAPER', .06, wob=0, emit=.45); box(g, .10, -.45, .60, 1.62, .10, .30, 'GLOW', .06, wob=0, emit=1.1)
    cyl(g, 0, 0, 3.28, .16, .14, 'STEEL', .10, .03, wob=0); cyl(g, 0, 0, 3.40, .045, .28, 'STEEL', .045, .01, wob=0); ball(g, 0, 0, 3.82, .23, 'GLOW', emit=1.4, wob=0); [tube(g, [(.13 * a_, 0, 3.55), (.29 * a_, 0, 3.82), (.13 * a_, 0, 4.09)], .03, 'STEEL') for a_ in (-1, 1)]
def zobot(g):   # chatbot builder: a riveted metal head on a crate
    for a_ in (-1, 1): [box(g, a_ * .88, b_ * .56, 0, .17, .17, .58, 'WOODV', .04, wob=0) for b_ in (-1, 1)]
    [box(g, 0, -.57, .02 + k * .19, 1.72, .08, .17, 'WOODH', .025, wob=0) for k in range(3)]; box(g, 0, 0, .02, 1.72, 1.05, .52, 'WOODH', .03, wob=0); box(g, 0, 0, .56, 2.0, 1.36, .10, 'WOODH', .035, wob=0)
    box(g, 0, 0, .74, 1.66, 1.14, 1.24, 'STEELB', .16, wob=0); [box(g, a_ * .74, -.02, .72, .16, 1.24, 1.28, 'STEEL', .04, wob=0) for a_ in (-1, 1)]; box(g, 0, -.56, .90, 1.22, .14, .84, 'INKK', .10, wob=0); [ball(g, a_ * .74, -.66, z, .05, 'GOLD', wob=0) for a_ in (-1, 1) for z in (.84, 1.36, 1.88)]
    for s_ in (-1, 1):
        cyl(g, s_ * .27, -.66, 1.28, .15, .05, 'CYAN', .15, .02, (pi / 2, 0, 0), 0, 1.2); o = cyl(g, s_ * .95, 0, 1.20, .24, .18, 'GOLD', .24, .03, (0, pi / 2, 0), 0); [box(g, s_ * .95, .27 * math.cos(t), 1.29 + .27 * math.sin(t) - .06, .16, .12, .12, 'GOLD', .025, (t, 0, 0), 0) for t in [2 * pi * q / 8 for q in range(8)]]
    tube(g, [(-.2, -.66, 1.10), (0, -.67, 1.01), (.2, -.66, 1.10)], .04, 'CYAN', emit=1.2); cyl(g, 0, 0, 1.96, .20, .09, 'STEEL', .14, .02, wob=0); cyl(g, 0, 0, 2.02, .045, .32, 'STEEL', .045, .01, wob=0); ball(g, 0, 0, 2.44, .15, 'RED2', wob=0, emit=.5)
def crate(g, x, y, z, w, col):   # a framed block: painted panel, timber edges, iron corners
    box(g, x, y, z, w * .94, w * .94, w * .96, col, .04, wob=0); t = w * .13; h = w / 2 - t / 2
    [box(g, x + a_ * h, y + b_ * h, z, t, t, w, 'WOODV', .03, wob=0) for a_ in (-1, 1) for b_ in (-1, 1)]; [box(g, x, y + b_ * h, z + q_, w, t, t, 'WOODH', .03, wob=0) for b_ in (-1, 1) for q_ in (0, w - t)]; [ball(g, x + a_ * h, y - h - t * .5, z + q_, t * .26, 'STEEL', wob=0) for a_ in (-1, 1) for q_ in (t / 2, w - t / 2)]
def dsys(g):   # design system: parts that stack and fit
    crate(g, -.57, 0, 0, 1.08, 'TILER'); crate(g, .57, 0, 0, 1.08, 'TILEB'); cyl(g, -.57, -.52, .40, .22, .08, 'PAPER', .22, .02, (pi / 2, 0, 0), 0); box(g, .57, -.50, .34, .40, .08, .40, 'PAPER', .03, wob=0)
    for k, r_ in enumerate((.40, .45, .45, .40)): cyl(g, .57, 0, 1.08 + k * .21, r_, .22, 'YEL2', (.45, .47, .45, .38)[k], .01, wob=0)
    [cyl(g, .57, 0, z, .475, .09, 'STEEL', .475, .02, wob=0) for z in (1.16, 1.70)]; ball(g, .57, 0, 2.24, .36, 'RED2', wob=0)
    for k in range(4):
        r_ = .60 - k * .15; n = 12 - k * 2
        for q in range(n): a_ = 2 * pi * (q + k * .5) / n; o = box(g, -.57 + (r_ - .06) * math.cos(a_), (r_ - .06) * math.sin(a_), 1.12 + k * .24, 2 * pi * r_ / n * .95, .34, .07, 'TILEP', .03, (0, 0, 0), 0); o.rotation_euler = (Matrix.Rotation(a_ - pi / 2, 3, 'Z') @ Matrix.Rotation(-1.0, 3, 'X')).to_euler()
    cyl(g, -.57, 0, 1.06, .56, 1.0, 'TILEP', .04, .02, wob=0); ball(g, -.57, 0, 2.10, .09, 'GOLD', wob=0)
def reports(g):   # reports: four towers as a bar chart
    plinth(g, 2.75, 1.25, .24, 8)
    for i_, (h, c_) in enumerate(((1.0, 'YEL2'), (1.7, 'RED2'), (1.3, 'GRN2'), (2.5, 'TILEB'))):
        x = -.96 + i_ * .64; box(g, x, 0, .18, .50, .70, h, c_, .04, wob=0); [box(g, x + a_ * .25, -.35, .18, .09, .09, h, 'STONEB', .03, wob=0) for a_ in (-1, 1)]; box(g, x, 0, h + .14, .64, .86, .12, 'STONEC', .04, wob=0); [box(g, x + a_ * .23, -.34, h + .24, .15, .15, .13, 'STONEB', .035, wob=0) for a_ in (-1, 1)]
        [(box(g, x, -.35, .46 + q * .42, .20, .06, .24, 'LAMP', .02, wob=0, emit=1.15), box(g, x, -.38, .41 + q * .42, .28, .10, .05, 'STONEC', .015, wob=0)) for q in range(int((h - .1) / .42))]
    P = [(-.96, -.34, 1.62), (-.32, -.34, 2.34), (.32, -.34, 1.94), (.96, -.34, 3.14)]; [beam(g, a_, b_, .035, 'GOLD') for a_, b_ in zip(P, P[1:])]; [ball(g, *p, .10, 'STEEL', wob=0) for p in P]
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
