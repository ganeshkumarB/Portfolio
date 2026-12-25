# builds the five worlds for the live page: bakes their light into one picture each, writes worlds3d/models/*.glb
# ONE = 0..5 picks what to bake (5 = clouds, balloon, birds)
# five little floating worlds on a slow ring of clouds; turn the ring and the next one arrives
# AT = which world is in front (0..4, fractions are mid-turn); FILM = "from,to,frames,folder" renders the turn
import os
def _soft(h):   # every colour goes through here: less chroma, lighter, so the worlds read as one calm family
    f = lambda v: 12.92 * v if v <= .0031308 else 1.055 * v ** (1 / 2.4) - .055
    q, w_, e = rgb(h); l = (.4122214708 * q + .5363325363 * w_ + .0514459929 * e) ** (1 / 3); m = (.2119034982 * q + .6806995451 * w_ + .1073969566 * e) ** (1 / 3); s_ = (.0883024619 * q + .2817188376 * w_ + .6299787005 * e) ** (1 / 3)
    L = .2104542553 * l + .7936177850 * m - .0040720468 * s_; A = 1.9779984951 * l - 2.4285922050 * m + .4505937099 * s_; B = .0257739400 * l + .7827717662 * m - .8086757660 * s_
    if L < .985: L = L + (.93 - L) * (.20 if L > .42 else .06) if L < .93 else L
    A *= .92; B *= .92; l = (L + .3963377774 * A + .2158037573 * B) ** 3; m = (L - .1055613458 * A - .0638541728 * B) ** 3; s_ = (L - .0894841775 * A - 1.2914855480 * B) ** 3
    return ''.join('%02x' % round(255 * min(1, max(0, f(max(0, v))))) for v in (4.0767416621 * l - 3.3077115913 * m + .2309699292 * s_, -1.2684380046 * l + 2.6097574011 * m - .3413193965 * s_, -.0041960863 * l - .7034186147 * m + 1.7076147010 * s_))
_clay = clay
LOOK = {'F1':'ff4a1a','F2':'ff7a24','F3':'ffa53a','F4':'ffdc6a','TILEO':'e8743a','WATER':'5bb7ee','WATER2':'8ed3f7','TEALX':'2b8a80','ORGX':'e9913f','VIOX':'6a55d9','VIOL':'a996ee','CORAL':'ff8f6b','TIP':'eac596','PINKX':'f08fa0','PANEL':'2b2358','CANV':'ea7f45','CANV2':'f2a163','CANVIN':'8f3f2a','BONE':'fbf1de','BLADE2':'86c43a','BLADE3':'a5d64a','LEAFA':'5da334','LEAFB':'7dbd3c','LEAFC':'9ccf48','LEAFD':'3b7a33','PINE':'3f8f4e','PINE2':'56a854','PLAST':'f0e2c8','PLASTB':'8fc3e8','TILER':'d2463a','TILEB':'2f68cc','TILEP':'7352c4','NAVY':'1c2550','GOLD':'f0b02e','STEELB':'4f7fd6','CYAN':'7ff0ff','LAMP':'ffd98a','PAPER':'fff6e6','INKK':'2a2438','RED2':'e2523f','YEL2':'f3bb3a','GRN2':'4fb56a','WOODV':'a5653a','WOODH':'a6663b','STEEL':'c3cbe0','BLADE':'6cb233','WARM':'ffcf7a','STONEB':'999bb0','STONEC':'8b8da6','LEAF':'a3b84a','837da0':'7f829f','9a94b2':'999bb0','a59fba':'abacbd','8f89a8':'8b8da6','9ed27c':'7fbd38','b4dc93':'8fca45','c8e8a8':'9dd452','d9a48c':'8f89a8','c78f7c':'6d6790','c4937a':'8a84a6','d0a48a':'9a94b2','7f9f8a':'8581a3','73937f':'7a769a','ffffff':'eeeaf4','7fc05c':'69a836','5fb556':'78b53a','3f9a63':'4f9a4a','748f42':'86a04a','c9c4bb':'a39db8','f3e3c6':'cfc8d6','fff3dd':'ddd6e2'}
def clay(h, emit=0):
    if os.environ.get('ONE') == '5': return _clay({'fff3dd': 'fff4df', 'f0654a': 'd9503c', 'b9794a': 'a5653a', 'd9a066': '8a5230', '8a5a3c': '6a4326'}.get(h, h), emit)
    if h == 'GLOW': return _clay('3ff2a4', emit)
    return _clay(LOOK[h] if h in LOOK else _soft(MAP.get(h, h)), emit)
AT = float(os.environ.get('AT', 0)); FILM = os.environ.get('FILM'); N = 5; RING = 16.5
SKY = [('4f9bf5', 'fff0dc'), ('7a6af0', 'ffdcea'), ('ff8a6b', 'ffe9c4'), ('2fae9f', 'f3f7d8'), ('141d55', '8a7be0')]
sky('ffffff', 'ffffff', 1.0)
_t = S.world.node_tree; _bg = _t.nodes['Background']; _b2 = _t.nodes.new('ShaderNodeBackground'); _mx = _t.nodes.new('ShaderNodeMixShader'); _lp = _t.nodes.new('ShaderNodeLightPath')   # the sky you see is clean, the light it gives is softer
_t.links.new(_lp.outputs['Is Camera Ray'], _mx.inputs[0]); _t.links.new(_b2.outputs[0], _mx.inputs[1]); _t.links.new(_bg.outputs[0], _mx.inputs[2]); _t.links.new(_mx.outputs[0], _t.nodes['World Output'].inputs[0]); _b2.inputs[1].default_value = .62
HZ = D.node_groups.new('haze', 'ShaderNodeTree'); HZ.interface.new_socket('S', in_out='INPUT', socket_type='NodeSocketShader'); HZ.interface.new_socket('S', in_out='OUTPUT', socket_type='NodeSocketShader')   # far worlds melt into the sky
_i, _o, _c, _m, _e, _x = [HZ.nodes.new(k) for k in ('NodeGroupInput', 'NodeGroupOutput', 'ShaderNodeCameraData', 'ShaderNodeMapRange', 'ShaderNodeEmission', 'ShaderNodeMixShader')]
_m.inputs[1].default_value, _m.inputs[2].default_value, _m.inputs[3].default_value, _m.inputs[4].default_value = 29, 56, 0, .74
for a_, b_ in ((_c.outputs['View Z Depth'], _m.inputs[0]), (_m.outputs[0], _x.inputs[0]), (_i.outputs[0], _x.inputs[1]), (_e.outputs[0], _x.inputs[2]), (_x.outputs[0], _o.inputs[0])): HZ.links.new(a_, b_); ramp = next(n for n in S.world.node_tree.nodes if n.type == 'VALTORGB').color_ramp.elements
def turn(v):
    ring.rotation_euler.z = -v * 2 * pi / N; i = int(math.floor(v)) % N; f = v - math.floor(v); f = f * f * (3 - 2 * f); j = (i + 1) % N
    for e, q in ((ramp[1], 0), (ramp[0], 1)): p_, n_ = rgb(SKY[i][q]), rgb(SKY[j][q]); e.color = (*[x + (y - x) * f for x, y in zip(p_, n_)], 1)
    lo, hi = ramp[0].color, ramp[1].color; _e.inputs[0].default_value = (*[a_ * .62 + b_ * .38 for a_, b_ in zip(lo[:3], hi[:3])], 1); _b2.inputs[0].default_value = (*[.55 + .45 * a_ for a_ in lo[:3]], 1)
    k_ = max(0, 1 - abs(((v + .5) % N) - 4.5)); SUN.energy = 4.0 - 1.9 * k_; SUN.color = [a_ + (b_ - a_) * k_ for a_, b_ in zip(rgb('ffe3bd'), rgb('cfdcff'))]
ring = grp((0, RING, 0))
def spot(i): t = i * 2 * pi / N; return grp((RING * math.sin(t), -RING * math.cos(t), 0), (0, 0, t), 1, ring)
def rock(g, x, y, prof, c, lump=.1, seed=0, n=56):   # hand-shaped hill or cliff: a lathe with thumbed-in lumps
    q = []
    for a_, b_ in zip(prof, prof[1:]): q += [(a_[0] + (b_[0] - a_[0]) * t / 5, a_[1] + (b_[1] - a_[1]) * t / 5) for t in range(5)]
    q.append(prof[-1]); vs = []
    for r_, z in q:
        for k in range(n): t = 2 * pi * k / n; w = 1 + lump * (math.sin(3 * t + seed + z * .7) * .5 + math.sin(5 * t - seed * 2 + z * 1.3) * .35 + math.sin(9 * t + seed * 3 - z * 2) * .18); vs.append((x + r_ * w * math.cos(t), y + r_ * w * math.sin(t), z))
    m = len(q); fs = [(j * n + k, j * n + (k + 1) % n, (j + 1) * n + (k + 1) % n, (j + 1) * n + k) for j in range(m - 1) for k in range(n)]; fs = [f[::-1] for f in fs] if prof[0][1] > prof[-1][1] else fs
    me = D.meshes.new('rk'); me.from_pydata(vs, [], fs); o = D.objects.new('rk', me); S.collection.objects.link(o); fin(o, c, g, 0, 0); s = o.modifiers.new('s', 'SUBSURF'); s.levels = s.render_levels = 1; return o
def melt(os_, c, g, vox=.09, it=7):   # press separate lumps into one piece of clay
    C.view_layer.update(); bpy.ops.object.select_all(action='DESELECT')
    for o in os_:
        o.select_set(True); C.view_layer.objects.active = o
        for m in list(o.modifiers): bpy.ops.object.modifier_remove(modifier=m.name)
    C.view_layer.objects.active = os_[0]; bpy.ops.object.join(); o = C.object; m = o.modifiers.new('r', 'REMESH'); m.mode = 'VOXEL'; m.voxel_size = vox; m = o.modifiers.new('s', 'SMOOTH'); m.factor = .5; m.iterations = it; m = o.modifiers.new('d', 'DECIMATE'); m.ratio = .5; [setattr(p, 'use_smooth', True) for p in o.data.polygons]; return o
def top(g, r_, c, s, drip=0):   # the soft cap, with clay running over the edge
    os_ = [rock(g, 0, 0, [(.02, .02), (r_ * .9, .02), (r_, -.12), (r_ * 1.01, -.40), (r_ * .92, -.66), (.02, -.7)], c, .05, s)]
    if drip:
        q = random.Random(s)
        for k in range(34): t = 2 * pi * k / 34 + q.uniform(-.05, .05); w = r_ * .95 * (1 + .05 * (math.sin(3 * t + s) * .5 + math.sin(5 * t - s * 2) * .35)); os_.append(ball(g, w * math.cos(t), w * math.sin(t), -.45 - q.uniform(0, .05), q.uniform(.30, .36), c, (1.5, .7, q.uniform(1.0, 1.15)), wob=0))
    return melt(os_, c, g)
def cliffs(g, r_, cs, s, depth):   # layered rock with hanging spurs
    n = len(cs); z = -.45; rr = r_ * .87
    for k, c in enumerate(cs): h = depth * (.20 + .16 * k); r2 = rr * (.80 - .10 * k); rock(g, 0, 0, [(rr, z), (rr * 1.02, z - h * .25), (r2 * 1.05, z - h * .85), (r2 * .9, z - h), (.05, z - h - (.9 if k == n - 1 else 0))], c, .06, s + k * 2); z -= h * .93; rr = r2 * .94
    q = random.Random(s + 9)
    for k in range(3): t = 2 * pi * k / 3 + .5; d_ = r_ * q.uniform(.50, .64); l_ = q.uniform(1.3, 2.7); w = r_ * q.uniform(.17, .25); rock(g, d_ * math.cos(t), d_ * math.sin(t), [(w, -.6), (w * .92, -.6 - l_ * .4), (w * .5, -.6 - l_ * .8), (.04, -.6 - l_)], cs[k % n], .07, s + k)
def base(g, r_, c, side, deep, s=0, depth=3.6): top(g, r_, c, s); cliffs(g, r_, (side, deep, side), s, depth)
def discs(g, r_, cs, s): [cyl(g, 0, 0, z, w, .72, c, w * 1.02, .2, wob=.05) for z, w, c in ((-1.05, r_ * .90, cs[0]), (-1.72, r_ * .72, cs[1]), (-2.38, r_ * .52, cs[2]), (-3.0, r_ * .30, cs[0]))]; ball(g, 0, 0, -3.35, .55, cs[1])
def books(g, cs):
    for k, (w, d_, r_, c) in enumerate(((6.4, 4.6, .05, cs[0]), (5.6, 4.2, -.10, cs[1]), (4.7, 3.7, .12, cs[2]), (3.6, 3.1, -.06, cs[0]))): z = -1.28 - k * .80; e = grp((0, 0, z), (0, 0, r_), 1, g); box(e, 0, 0, .06, w - .22, d_ - .2, .58, 'fff8e8', .04); [box(e, 0, 0, q, w, d_, .13, c, .05) for q in (0, .58)]; box(e, -w / 2 + .06, 0, 0, .16, d_, .71, c, .06); box(e, w * .22, -d_ / 2 + .05, -.42, .26, .05, .62, 'ffc83a', .02)
def fall(g, pts, w=.30):   # a ribbon of water, foam where it lands
    tube(g, pts, w, '8fd6ff', flat=.999); [tube(g, [(x + o, y - w * .92, z) for x, y, z in pts], .045, 'ffffff') for o in (-.12, .10)]
def tier(g, x, y, z, r_, h, top, side, s): rock(g, x, y, [(r_ * 1.03, z - h), (r_ * .97, z - .25)], side, .06, s); rock(g, x, y, [(.02, z), (r_ * .92, z), (r_ * 1.0, z - .10), (r_ * .97, z - .34)], top, .06, s)
def peak(g, x, y, z, r_, h, c, snow, s): rock(g, x, y, [(r_, z), (r_ * .62, z + h * .4), (r_ * .3, z + h * .75), (.03, z + h)], c, .16, s); rock(g, x, y, [(r_ * .40, z + h * .66), (r_ * .30, z + h * .78), (.03, z + h + .12)], snow, .22, s)
PUF = []
def _melt(sd):
    q = random.Random(sd); bpy.ops.object.select_all(action='DESELECT'); os_ = []
    for a_, b2, b_, r_ in [(0, 0, .25, .80), (.85, -.05, .06, .60), (-.88, .05, .04, .62), (1.55, 0, -.10, .38), (-1.6, 0, -.10, .40), (.40, -.35, -.04, .58), (-.42, -.32, -.04, .56), (.45, .1, .62, .46), (-.35, .1, .58, .42)]: bpy.ops.mesh.primitive_uv_sphere_add(radius=r_ * q.uniform(.88, 1.12), segments=32, ring_count=20, location=(a_ + q.uniform(-.1, .1), b2, b_)); C.object.scale.z = .84; os_.append(C.object)
    for k in range(46):
        b_ = q.choice(os_[:9]); f = q.uniform(0, 2 * pi); u = q.uniform(-.25, .95); r_ = b_.dimensions.x / 2; m_ = math.sqrt(1 - u * u); rr = r_ * q.uniform(.20, .40); bpy.ops.mesh.primitive_uv_sphere_add(radius=rr, segments=20, ring_count=12, location=(b_.location.x + r_ * .88 * m_ * math.cos(f), b_.location.y + r_ * .88 * m_ * math.sin(f), b_.location.z + r_ * .74 * u)); os_.append(C.object)
    [o.select_set(True) for o in os_]; C.view_layer.objects.active = os_[0]; bpy.ops.object.join(); o = C.object; bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
    m = o.modifiers.new('r', 'REMESH'); m.mode = 'VOXEL'; m.voxel_size = .05; m = o.modifiers.new('s', 'SMOOTH'); m.factor = .5; m.iterations = 4; me = D.meshes.new_from_object(o.evaluated_get(C.evaluated_depsgraph_get())); D.objects.remove(o); [setattr(p, 'use_smooth', True) for p in me.polygons]; return me
def puff(g, x, y, z, s, c='ffffff'):
    if not PUF: PUF.extend(_melt(k) for k in (1, 2, 3))
    o = D.objects.new('pf', R.choice(PUF).copy()); S.collection.objects.link(o); o.data.materials.clear(); o.data.materials.append(clay(c)); o.parent = g; o.location = (x, y, z); o.scale = (s * R.choice((-1, 1)), s, s)
def around(g, c, s): R.seed(s); [puff(g, *p, c) for p in ((-4.9, -2.4, -2.5, 1.05), (5.1, -2.0, -2.9, 1.2), (1.4, -2.6, -4.6, 1.15), (-2.6, -1.6, -5.0, .95), (-6.0, 2.5, 1.9, .7), (6.1, 3.0, 3.0, .65))]
def wood(g, pts, c): [(cyl(g, x, y, z - .05, .05 * s, .35 * s, '8a5a3c', bev=.01), ball(g, x, y, z + .55 * s, .36 * s, c, (1, 1, 1.15))) for x, y, z, s in pts]


def P_(name, x, y, z, s=1, rz=0, g=None): e = grp((x, y, z), (0, 0, rz), s, g); e['part'] = name; return e
def put(k, g, x, y, z, s, rz=0): FN[k](P_(k, x, y, z, s, rz, g))
_n = [0]
def trees(g, pts):
    for x, y, z, s, k in pts:
        _n[0] += 1; e = P_(f'tree{_n[0]}', x, y, z, s, _n[0] * 1.3, g); cyl(e, 0, 0, -.05, .08, .55, '8a5a3c', .06, .02)
        if k == 1: [cyl(e, 0, 0, .34 + i * .30, .48 - i * .12, .46, '3f9a63', .04, .05) for i in range(3)]
        else: melt([ball(e, *p, '5fb556', wob=0) for p in ((0, 0, .86, .40), (.26, .05, .70, .28), (-.25, -.08, .74, .28), (.05, -.22, .66, .25), (.02, .1, 1.12, .26))], '5fb556', e, .05, 5)
def deco(g, r_, seed, keep, z=.02, y0=0, n=60, fl=('ffffff', 'ffc83a', 'ff8f9f'), grass='7fc05c', stone='c9c4bb'):   # pebbles, tufts, flowers, mushrooms; stays clear of what matters
    q = random.Random(seed); fl = ('ffffff',)
    for k in range(round(n * .16)):
        t = q.uniform(0, 2 * pi); d_ = r_ * math.sqrt(q.random()) * .92; x, y = d_ * math.cos(t), y0 + d_ * math.sin(t)
        if any((x - a_) ** 2 + (y - b_) ** 2 < c_ ** 2 for a_, b_, c_ in keep): continue
        w = .4 if k % 2 else .8; u = q.uniform(1.0, 1.25)
        if w < .30: ball(g, x, y, z + .02, .10 * u, stone, (1.3, 1, .7), wob=0); q.random() < .5 and ball(g, x + .15, y - .05, z + .01, .06 * u, stone, (1.2, 1, .7), wob=0)
        elif w < .68: [cyl(g, x + a_ * .06, y, z - .03, .035, .22 * u, grass, .004, .004, (0, a_ * .35, 0), 0) for a_ in (-1, 0, 1)]
        elif w < .94: cyl(g, x, y, z - .02, .018, .26 * u, grass, None, .003, wob=0); c = q.choice(fl); [ball(g, x + .075 * math.cos(a_), y - .01, z + .28 * u + .075 * math.sin(a_), .055, c, (1, .6, 1), wob=0) for a_ in (0, 1.26, 2.51, 3.77, 5.03)]; ball(g, x, y - .04, z + .28 * u, .042, 'ffb52e', wob=0)
        else: cyl(g, x, y, z - .02, .05, .16, 'fff3e0', .04, .01, wob=0); ball(g, x, y, z + .16, .12, 'e8553f', (1, 1, .7), wob=0); [ball(g, x + a_, y - .09, z + .19, .02, 'ffffff', wob=0) for a_ in (-.05, .04)]
def path(g, pts, z=.03, c='f3e3c6'): [cyl(g, x, y, z - .05, .20 + .05 * (k % 3), .09, c, bev=.03) for k, (x, y) in enumerate(pts)]
def fence(g, pts, c='fff6e6'):
    for (x, y), (u, v) in zip(pts, pts[1:]): L_ = math.hypot(u - x, v - y); a_ = math.atan2(v - y, u - x); [box(g, (x + u) / 2, (y + v) / 2, h, L_, .05, .07, c, .015, (0, 0, a_), 0) for h in (.16, .32)]
    [box(g, x, y, 0, .10, .08, .5, c, .03, wob=0) for x, y in pts]
def lamp(g, x, y, z, c='ffd98a', p='33405f'): cyl(g, x, y, z, .035, .85, p, bev=.01, wob=0); cyl(g, x, y, z, .10, .07, p, bev=.02, wob=0); ball(g, x, y, z + .95, .13, c, emit=1.2, wob=0); cyl(g, x, y, z + 1.03, .13, .08, p, .03, .01, wob=0)
def sign(g, x, y, z, rz=0): e = grp((x, y, z), (0, 0, rz), 1, g); cyl(e, 0, 0, 0, .04, .75, 'a9744a', bev=.01, wob=0); box(e, .08, -.04, .5, .62, .07, .2, 'd9a066', .04, (0, .06, 0), 0); box(e, -.06, -.04, .26, .5, .07, .17, 'c98d55', .04, (0, -.08, 0), 0)
ONE = int(os.environ.get('ONE', 0)); w = [spot(i) for i in range(5)]
import bmesh as _bm
Q = random.Random(11); ROCKS = ('8f89a8', '9a94b2', '837da0', 'a59fba')
def raw(bm, c, g, bev):
    me = D.meshes.new('st'); _bm.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(me); bm.free(); o = D.objects.new('st', me); S.collection.objects.link(o); fin(o, c, g, bev, 0); return o
def stone(g, x, y, z0, z1, w_, d_, c, rz=0, top_=.86, bot=1.0, j=.13, tj=.10):   # one cut block, z0 bottom, z1 top
    bm = _bm.new(); ca, sa = math.cos(rz), math.sin(rz)
    for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
        for zz, k in ((z0, bot), (z0 + (z1 - z0) * Q.uniform(.60, .82), 1.0), (z1 - (z1 - z0) * Q.uniform(0, tj), top_)):
            u, v = sx * w_ / 2 * k * Q.uniform(1 - j, 1 + j), sy * d_ / 2 * k * Q.uniform(1 - j, 1 + j); bm.verts.new((x + u * ca - v * sa, y + u * sa + v * ca, zz))
    r_ = _bm.ops.convex_hull(bm, input=bm.verts); _bm.ops.delete(bm, geom=[v for v in bm.verts if not v.link_faces], context='VERTS'); _bm.ops.dissolve_limit(bm, angle_limit=.10, verts=bm.verts, edges=bm.edges)
    return raw(bm, c, g, min(w_, d_, z1 - z0) * .16)
def moss(g, x, y, z, r_): n = 9; bm = _bm.new(); [bm.verts.new((x + r_ * k * m_ * math.cos(t), y + r_ * k * m_ * math.sin(t), z + zz)) for i in range(n) for t, m_ in ((2 * pi * i / n, 1 + .22 * math.sin(i * 2.3 + x)),) for zz, k in ((-.07, 1.0), (.05, .92))]; _bm.ops.convex_hull(bm, input=bm.verts); return raw(bm, Q.choice(('9ed27c', 'b4dc93')), g, .03)
def wall(g, cx, cy, r_, zt, zb, keep=1.0, wd=(.38, .72), up=(-.26, .07), dp=.46, bot=1.0):   # a ring of blocks set on edge
    t = Q.uniform(0, .3); end = t + 2 * pi
    while t < end - .06:
        w_ = Q.uniform(*wd); dt = w_ / r_
        if Q.random() < keep:
            a_ = t + dt / 2; rr = r_ + Q.uniform(-.07, .09); x, y = cx + rr * math.cos(a_), cy + rr * math.sin(a_); top_z = zt + Q.uniform(*up); mid = zb + (top_z - zb) * Q.uniform(.38, .62)
            if top_z - zb > .8 and Q.random() < .55: stone(g, x, y, zb, mid, w_ * 1.02, dp * 1.15, Q.choice(ROCKS), a_ + pi / 2, .96, bot); stone(g, x, y, mid - .02, top_z, w_ * .98, dp, Q.choice(ROCKS), a_ + pi / 2)
            else: stone(g, x, y, zb, top_z, w_, dp, Q.choice(ROCKS), a_ + pi / 2, .86, bot)
            if Q.random() < .20: moss(g, x, y, top_z, w_ * .42)
        t += dt * 1.02
def crag(g, x, y, r_, h):   # a tower of tall blocks in place of a smooth peak
    stone(g, x, y, -.3, h, r_ * 1.0, r_ * .95, 'a59fba', Q.uniform(0, 1), .42)
    for k in range(6): t = 2 * pi * k / 6 + .4; hh = h * Q.uniform(.42, .82); q = r_ * .52; stone(g, x + q * math.cos(t), y + q * math.sin(t), -.3, hh, r_ * .72, r_ * .66, ROCKS[k % 4], t, .66, tj=.015); Q.random() < .6 and moss(g, x + q * math.cos(t), y + q * math.sin(t), hh, r_ * .24)
    for k in range(9): t = 2 * pi * k / 9; hh = h * Q.uniform(.14, .36); q = r_ * .92; stone(g, x + q * math.cos(t), y + q * math.sin(t), -.3, hh, r_ * .55, r_ * .5, ROCKS[(k + 1) % 4], t, .80, tj=.02); Q.random() < .5 and moss(g, x + q * math.cos(t), y + q * math.sin(t), hh, r_ * .19)
def leaves(g, x, y, z, r_, n, size, c, sz=.86):   # foliage: a clump of small soft cubes
    bm = _bm.new()
    for k in range(n):
        u = 1 - 2 * (k + .5) / n; f = k * 2.39996 + Q.uniform(-.3, .3); q = math.sqrt(1 - u * u); rr = r_ * Q.uniform(.72, 1.06); m = Matrix.Translation((x + rr * q * math.cos(f), y + rr * q * math.sin(f), z + rr * u * sz)) @ Matrix.Rotation(Q.uniform(0, pi), 4, 'Z') @ Matrix.Rotation(Q.uniform(-.5, .5), 4, 'X'); _bm.ops.create_cube(bm, size=size * Q.uniform(.75, 1.25), matrix=m)
    return raw(bm, c, g, size * .16)
def lip(g, x, y, z, r_, c, sd, fat=.30):   # thick grass with a soft rolled edge and a few low drips
    n = 288; prof = [(.02, .03), (.45, .03), (.80, .03), (.92, .02), (.975, -.02), (1.015, -.10), (1.035, -.22), (1.03, -.36), (1.0, -.48), (.95, -.55), (.88, -.55)]; vs, fs = [], []
    for a_, b_ in prof:
        for k in range(n):
            t = 2 * pi * k / n; w_ = 1 + .030 * math.sin(3 * t + sd) + .018 * math.sin(5 * t - sd * 2) + .010 * math.sin(11 * t + sd); qn = round(5.2 * r_); dr = (abs(math.sin(qn * t / 2 + .5 * math.sin(3 * t + sd))) ** .8 * (.13 + .07 * math.sin(4 * t + sd * 2))) * min(1, max(0, -b_ - .08) / .36); rr = r_ * (1 + (a_ - 1) * (min(1, 1.6 / r_) if a_ > .9 else 1)) * w_; vs.append((x + rr * math.cos(t), y + rr * math.sin(t), z + b_ * fat / .30 * 1.0 - dr))
    for j in range(len(prof) - 1): fs += [(j * n + k, (j + 1) * n + k, (j + 1) * n + (k + 1) % n, j * n + (k + 1) % n) for k in range(n)]
    fs.append(tuple(range(n))); me = D.meshes.new('lip'); me.from_pydata(vs, [], fs); me.validate(); o = D.objects.new('lip', me); S.collection.objects.link(o); bm = _bm.new(); bm.from_mesh(me); _bm.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(me); bm.free(); return fin(o, c, g, 0, 0)
def pebble(g, x, y, z, r_, c='a59fba'): bm = _bm.new(); [bm.verts.new((x + r_ * Q.uniform(.8, 1.15) * math.cos(t) * k, y + r_ * .8 * Q.uniform(.8, 1.15) * math.sin(t) * k, z + zz * r_)) for zz, k in ((-.2, 1), (.35, .95), (.72, .55)) for t in [2 * pi * a_ / 7 for a_ in range(7)]]; _bm.ops.convex_hull(bm, input=bm.verts); return raw(bm, c, g, r_ * .22)
def blades(g, spots_, c, hh=(.08, .175), wd=.024):   # many small bent blades in one mesh
    vs, fs = [], []
    for x, y, z in spots_:
        h_, a_, le = Q.uniform(*hh), Q.uniform(0, 2 * pi), Q.uniform(.15, .75); dx, dy = math.cos(a_) * le, math.sin(a_) * le; b0 = len(vs); w_ = wd * Q.uniform(.8, 1.3)
        for k, (f, q) in enumerate(((-.15, 1), (.55, .72))): [vs.append((x + dx * h_ * max(0, f) ** 2 + w_ * q * math.cos(a_ + t), y + dy * h_ * max(0, f) ** 2 + w_ * q * math.sin(a_ + t), z + h_ * f)) for t in (0, 2.094, 4.189)]
        vs.append((x + dx * h_, y + dy * h_, z + h_)); fs += [(b0 + k, b0 + (k + 1) % 3, b0 + 3 + (k + 1) % 3, b0 + 3 + k) for k in range(3)] + [(b0 + 3 + k, b0 + 3 + (k + 1) % 3, b0 + 6) for k in range(3)]
    me = D.meshes.new('bl'); me.from_pydata(vs, [], fs); o = D.objects.new('bl', me); S.collection.objects.link(o); return fin(o, c, g, 0, 0)
def clump(g, x, y, z, k_):   # one tidy tuft: broad blades fanning out
    for m, c in enumerate(('BLADE', 'BLADE2', 'BLADE3')): blades(g, [(x + .07 * k_ * math.cos(2.1 * m + q * 3.1), y + .07 * k_ * math.sin(2.1 * m + q * 3.1), z) for q in range(2)], c, (.20 * k_, .36 * k_), .046 * k_)
def lawn(g, x, y, z, r_, n, keep=(), inner=0, edge=.45):   # clumps, thicker towards the rim
    out = {0: [], 1: [], 2: []}
    for k in range(n):
        t = Q.uniform(0, 2 * pi); d_ = r_ * (Q.uniform(.93, 1.0) if Q.random() < edge else math.sqrt(Q.uniform((inner / r_) ** 2, .9))); a_, b_ = x + d_ * math.cos(t), y + d_ * math.sin(t)
        if any((a_ - p) ** 2 + (b_ - q) ** 2 < w_ * w_ for p, q, w_ in keep): continue
        for m in range(Q.randint(6, 9)): out[k % 3].append((a_ + Q.uniform(-.09, .09), b_ + Q.uniform(-.09, .09), z))
    for k, c in enumerate(('BLADE', 'BLADE2', 'BLADE3')): blades(g, out[k], c)
def foliage(g, x, y, z, r_, n, cs, sz=.95):   # pointed leaves laid over a round crown, so the old shape stays
    for ci, c in enumerate(cs):
        vs, fs = [], []
        for k in range(ci, n, len(cs)):
            u = 1 - 2 * (k + .5) / n; f = k * 2.39996; q = math.sqrt(max(0, 1 - u * u)); N_ = Vector((q * math.cos(f), q * math.sin(f), u)); dn = (Vector((0, 0, -1)) + N_ * .55 + Vector((Q.uniform(-.35, .35), Q.uniform(-.35, .35), 0))); dn = (dn - N_ * dn.dot(N_) * .75).normalized(); sd = N_.cross(dn).normalized(); P0 = Vector((x, y, z)) + Vector((N_.x * r_, N_.y * r_, N_.z * r_ * sz)); l_ = r_ * Q.uniform(.40, .54); w_ = l_ * .34; b0 = len(vs)
            for p in (P0 - dn * l_ * .3, P0 + sd * w_ + dn * l_ * .15, P0 + dn * l_ * .8 + N_ * l_ * .10, P0 - sd * w_ + dn * l_ * .15, P0 + N_ * l_ * .16 + dn * l_ * .15, P0 - N_ * l_ * .10): vs.append(tuple(p))
            fs += [(b0 + a_, b0 + (a_ + 1) % 4, b0 + 4) for a_ in range(4)] + [(b0 + (a_ + 1) % 4, b0 + a_, b0 + 5) for a_ in range(4)]
        me = D.meshes.new('lf'); me.from_pydata(vs, [], fs); o = D.objects.new('lf', me); S.collection.objects.link(o); bm = _bm.new(); bm.from_mesh(me); _bm.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(me); bm.free(); fin(o, c, g, 0, 0); [setattr(p, 'use_smooth', False) for p in me.polygons]
def trees(g, pts):
    for x, y, z, s, k in pts:
        _n[0] += 1; e = P_(f'tree{_n[0]}', x, y, z, s, _n[0] * 1.3, g); cyl(e, 0, 0, -.05, .10, .60, 'WOODV', .055, .02)
        if k == 1:
            for i in range(4):   # pine: skirts with a ragged hem
                n = 14; r1, z0 = .50 - i * .10, .30 + i * .23; bm = _bm.new(); lo = [bm.verts.new((r1 * (1.0 if a_ % 2 else .80) * math.cos(2 * pi * a_ / n + i), r1 * (1.0 if a_ % 2 else .80) * math.sin(2 * pi * a_ / n + i), z0 - (.07 if a_ % 2 else 0))) for a_ in range(n)]; tp = bm.verts.new((0, 0, z0 + .46)); un = bm.verts.new((0, 0, z0 + .05)); [bm.faces.new((lo[a_], lo[(a_ + 1) % n], tp)) for a_ in range(n)]; [bm.faces.new((lo[(a_ + 1) % n], lo[a_], un)) for a_ in range(n)]; raw(bm, 'PINE' if i % 2 else 'PINE2', e, .012)
        else:
            for a_, b_, h_, r_ in ((0, 0, .90, .40), (.27, .05, .72, .27), (-.26, -.08, .76, .27), (.05, -.22, .68, .25)): ball(e, a_, b_, h_, r_ * .93, 'LEAFD', wob=0); foliage(e, a_, b_, h_, r_, 60 if r_ > .3 else 34, ('LEAFA', 'LEAFB', 'LEAFC'))
def fringe(g, x, y, z, r_, sd, n, rows):   # blades that hang over the rolled edge
    for ci, c in enumerate(('BLADE', 'BLADE2', 'BLADE3', 'BLADE')):
        vs, fs = [], []
        for k in range(ci, n, 4):
            t = 2 * pi * (k + Q.uniform(-.6, .6)) / n; dz, kr = rows[Q.randrange(len(rows))]; w_ = 1 + .030 * math.sin(3 * t + sd) + .018 * math.sin(5 * t - sd * 2) + .010 * math.sin(11 * t + sd); rr = r_ * w_ + kr; o_ = Vector((math.cos(t), math.sin(t), 0)); q_ = Vector((-math.sin(t), math.cos(t), 0)); P0 = Vector((x, y, z + dz + Q.uniform(-.04, .04))) + o_ * rr; h_ = Q.uniform(.11, .21); ln = Q.uniform(-.05, .05); wd = Q.uniform(.020, .034); b0 = len(vs)
            for p in (P0 - q_ * wd, P0 + q_ * wd, P0 + o_ * .035 + Vector((0, 0, .02)), P0 + o_ * .030 - Vector((0, 0, h_ * .5)) - q_ * wd * .8, P0 + o_ * .030 - Vector((0, 0, h_ * .5)) + q_ * wd * .8, P0 + o_ * .070 - Vector((0, 0, h_ * .5)), P0 + o_ * .035 - Vector((0, 0, h_)) + q_ * ln): vs.append(tuple(p))
            fs += [(b0, b0 + 1, b0 + 4, b0 + 3), (b0 + 1, b0 + 2, b0 + 5, b0 + 4), (b0 + 2, b0, b0 + 3, b0 + 5), (b0 + 3, b0 + 4, b0 + 6), (b0 + 4, b0 + 5, b0 + 6), (b0 + 5, b0 + 3, b0 + 6), (b0, b0 + 2, b0 + 1)]
        me = D.meshes.new('fr'); me.from_pydata(vs, [], fs); bm = _bm.new(); bm.from_mesh(me); _bm.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(me); bm.free(); o = D.objects.new('fr', me); S.collection.objects.link(o); fin(o, c, g, 0, 0)
def flag(g, x, y, z, r_, k=0): n = 9; bm = _bm.new(); [bm.verts.new((x + r_ * m_ * f * math.cos(t), y + r_ * .72 * m_ * f * math.sin(t), z + zz)) for i in range(n) for t, m_ in ((2 * pi * i / n, 1 + .10 * math.sin(i * 2.1 + x * 3)),) for zz, f in ((-.05, 1.0), (.035, .94))]; _bm.ops.convex_hull(bm, input=bm.verts); return raw(bm, 'STONEB' if k % 2 else 'STONEC', g, .03)
def walk(g, pts, z=.03): [flag(g, x, y, z, .27 + .05 * (k % 3), k) for k, (x, y) in enumerate(pts)]
def bloom(g, x, y, z, c='PAPER', k_=1): cyl(g, x, y, z - .02, .016, .22 * k_, 'BLADE', None, .003, wob=0); [ball(g, x + .07 * math.cos(a_), y - .01, z + .24 * k_ + .07 * math.sin(a_), .055, c, (1, .6, 1), wob=0) for a_ in (0, 1.26, 2.51, 3.77, 5.03)]; ball(g, x, y - .045, z + .24 * k_, .042, 'YEL2', wob=0)
def frame(g, w, h, t=.13, d=.24, y=0): [box(g, a_ * (w / 2), y, 0, t, d, h, 'WOODV', .04, wob=0) for a_ in (-1, 1)]; [box(g, 0, y, z, w + t, d + .03, t, 'WOODH', .04, wob=0) for z in (0, h - t)]; [ball(g, a_ * w / 2, y - d / 2 - .02, z, .035, 'GOLD', wob=0) for a_ in (-1, 1) for z in (t / 2, h - t / 2)]
def base(g, r_, c, side, deep, s=0, depth=3.6):   # grass on top, cut stone hanging under it
    lip(g, 0, 0, .02, r_ * .985, c, s + 1.3, .24); wall(g, 0, 0, r_ * .93, -.34, -1.05, 1, (.5, 1.25), (-.10, .0), .62, .95); wall(g, 0, 0, r_ * .87, -.75, -1.6, 1, (.6, 1.4), (-.1, .1), .8, .85)
    for rr, z0, z1, wd in ((.76, -.9, -2.35, (.75, 1.15)), (.60, -1.3, -3.15, (.75, 1.1)), (.38, -1.8, -4.1, (.7, 1.0)), (.15, -2.4, -5.0, (.6, .9))):
        n = max(3, round(2 * pi * r_ * rr / (sum(wd) / 2)))
        for k in range(n): t = 2 * pi * k / n + rr * 5; q = r_ * rr; stone(g, q * math.cos(t), q * math.sin(t), z1 + Q.uniform(-.65, .60), z0, Q.uniform(*wd), Q.uniform(.8, 1.05), Q.choice(ROCKS), t + pi / 2, 1.0, .58)
_tier = tier
def tier(g, x, y, z, r_, h, c, side, s): lip(g, x, y, z - .02, r_ * 1.03, c, s, .16); wall(g, x, y, r_ * .95, z - .22, z - h - .05, 1, (.45, .85), (-.05, .05))
def peak(g, x, y, z, r_, h, c, snow, s): crag(g, x, y, r_, h * .98)
if ONE == 0:   # Portfolio: a mountain, one landmark for every case study
    calm('3b6fe0', 'f0654a', 'ffd257', '27304a'); g = w[0]; base(g, 4.6, '9ed27c', 'd9a48c', 'c78f7c', 0); peak(g, -2.6, 2.2, -.1, 2.0, 4.7, '7f9f8a', 'ffffff', 2); peak(g, 2.7, 2.4, -.1, 1.8, 3.9, '73937f', 'ffffff', 5); tier(g, 0, 1.0, 1.35, 3.0, 1.4, 'b4dc93', 'c4937a', 1); tier(g, 0, 1.7, 2.65, 1.6, 1.4, 'c8e8a8', 'd0a48a', 3)
    [put(*([k, g] + list(v))) for k, v in dict(console=(0, 1.6, 2.65, .62), zobot=(-1.95, .1, 1.35, .48), dsys=(0, -.85, 1.35, .48), reports=(1.85, .1, 1.35, .48), outbound=(-3.35, -1.15, .02, .56), brand=(1.25, -2.75, .02, .54), feedback=(3.35, -1.75, .02, .56)).items()]
    [(stone(g, -.62 - k * .13, -2.15 + k * .17, -.1, .20 + k * .19, .74, .30, Q.choice(ROCKS), .35, .95), k % 2 and moss(g, -.62 - k * .13 + .2, -2.17 + k * .17, .20 + k * .19, .13)) for k in range(7)]; path(g, [(-.5, -4.0), (-.35, -3.55), (-.4, -3.1), (-.55, -2.6), (.25, -3.3), (.7, -3.65)]); trees(g, ((-4.0, .3, 0, 1.0, 0), (4.0, .5, 0, 1.1, 0), (-1.3, 1.0, 2.65, .5, 1), (1.3, 1.0, 2.65, .55, 1))); lamp(g, -3.0, -3.05, 0)
    deco(g, 4.4, 4, [(0, 1, 3.05), (-3.35, -1.15, .75), (1.25, -2.75, .8), (3.35, -1.75, .7), (-1.75, -2.95, .8), (-.6, -3.35, .5), (2.5, -2.95, .7), (3.6, -.25, .55), (4.2, -.45, .5)], n=130);
    [clump(g, *p) for p in ((-4.0, -.55, .04, 1.1), (-2.75, -2.75, .04, .85), (-2.0, -3.7, .04, 1.0), (.62, -3.95, .04, 1.05), (2.15, -3.25, .04, 1.0), (4.05, .1, .04, 1.05), (3.9, -1.0, .04, .8), (-2.75, -.1, 1.37, .85), (-1.15, -1.45, 1.37, .8), (1.0, -1.6, 1.37, .85), (2.75, -.15, 1.37, .8), (-1.25, .75, 2.67, .75), (1.2, .7, 2.67, .8))]; [pebble(g, *p) for p in ((-3.95, -.75, .03, .24), (-2.1, -3.65, .03, .15), (1.05, -4.0, .03, .20), (1.32, -3.9, .03, .11), (4.0, -.15, .03, .22), (1.1, -1.55, 1.36, .15), (-2.4, -.75, 1.36, .13))]
    b = P_('flag', .62, 1.75, 4.45, 1, 0, g); cyl(b, 0, 0, 0, .03, 1.1, 'ffffff', bev=.005, wob=0); box(b, .30, 0, .72, .55, .04, .30, 'ffc83a', .015, wob=0)
if ONE == 1:   # UI Gallery: a workshop desk with controls you can press
    g = w[1]; base(g, 4.1, '9ed27c', '', '', 3); tier(g, 0, .9, 1.0, 2.75, 1.1, 'b4dc93', '', 2)
    e = grp((0, .6, 1.10), (.34, 0, 0), 1.35, g); box(e, 0, 0, -.06, 2.95, 2.12, .36, 'WOODH', .08, wob=0); [box(e, a_ * 1.42, 0, -.08, .20, 2.2, .52, 'WOODV', .05, wob=0) for a_ in (-1, 1)]; [box(e, 0, b_ * 1.02, -.08, 3.0, .20, .50, 'WOODH', .05, wob=0) for b_ in (-1, 1)]; box(e, 0, 0, .26, 2.62, 1.84, .14, 'PANEL', .04, wob=0); [ball(e, a_ * 1.42, b_ * 1.02, .44, .07, 'GOLD', (1, 1, .6), wob=0) for a_ in (-1, 1) for b_ in (-1, 1)]
    cyl(e, -.70, .18, .38, .66, .07, 'STEEL', .66, .02, wob=0); [ball(e, -.70 + .80 * math.cos(t), .18 + .80 * math.sin(t), .42, .035, 'LAMP', wob=0, emit=1.1) for t in [pi * (1.25 - 1.5 * q / 8) for q in range(9)]]; d_ = P_('dial', -.70, .18, .42, 1, 0, e); cyl(d_, 0, 0, 0, .52, .34, 'CORAL', .46, .06, wob=0); [box(d_, .50 * math.cos(t), .50 * math.sin(t), .02, .07, .07, .24, 'TILEO', .02, (0, 0, t), 0) for t in [2 * pi * q / 14 for q in range(14)]]; box(d_, 0, .24, .32, .10, .34, .06, 'PAPER', .02, wob=0)
    for i, c in enumerate(('VIOL', 'CORAL')): box(e, .70, .50 - i * .50, .37, .98, .46, .06, 'STEEL', .03, wob=0); box(e, .70, .50 - i * .50, .40, .86, .34, .06, 'INKK', .03, wob=0); k_ = P_(f'tog{i + 1}', .70, .50 - i * .50, .50, 1, 0, e); ball(k_, (-.22, .22)[i], 0, .05, .17, c, wob=0)
    box(e, 0, -.66, .37, 2.3, .22, .05, 'STEEL', .02, wob=0); box(e, 0, -.66, .40, 2.1, .10, .05, 'INKK', .02, wob=0); k_ = P_('fader', .35, -.66, .44, 1, 0, e); box(k_, 0, 0, 0, .26, .36, .20, 'PAPER', .05, wob=0); box(k_, 0, 0, .19, .05, .36, .03, 'CORAL', .01, wob=0)
    for n_, x, y, wd, c, on in (('swL', -2.65, -1.35, 1.35, 'CORAL', 1), ('swR', 2.65, -1.45, 1.35, 'VIOX', -1)): e = grp((x, y, 0), (-.12, 0, -x * .06), 1, g); box(e, 0, .06, -.04, wd + .20, .60, .22, 'STONEB', .07, wob=0); box(e, 0, .04, .10, wd + .16, .42, .92, 'WOODV', .56, wob=0); box(e, 0, -.05, .18, wd, .42, .76, c, .50, wob=0); k_ = P_(n_, 0, -.2, .54, 1, 0, e); ball(k_, on * .30, 0, 0, .29, 'PAPER', (1, .6, 1), wob=0); tube(k_, [(on * .30 + .27 * math.cos(t), -.06, .27 * math.sin(t)) for t in [i * pi / 5 for i in range(10)]], .035, 'GOLD', True)
    [box(g, a_ * 1.52, -3.15, -.04, .26, .36, .42, 'STONEC', .06, wob=0) for a_ in (-1, 1)]; box(g, 0, -3.15, .06, 2.9, .20, .18, 'WOODH', .05, wob=0); box(g, -.62, -3.20, .07, 1.6, .20, .17, 'CORAL', .05, wob=0, emit=.25); k_ = P_('slide', .25, -3.25, .22, 1, 0, g); ball(k_, 0, 0, 0, .27, 'GOLD', wob=0)
    for i, (x, y, h, c) in enumerate(((-2.9, 1.2, 2.0, 'VIOX'), (2.9, 1.3, 2.6, 'CORAL'))): e = P_(f'pop{i + 1}', x, y, 0, 1, 0, g); box(e, 0, 0, -.05, .42, .42, .26, 'STONEB', .06, wob=0); box(e, 0, 0, .1, .16, .16, h - .1, 'WOODV', .04, wob=0); cyl(e, 0, -.02, h + .24 - .07, .43, .14, 'GOLD', .43, .03, (pi / 2, 0, 0), 0); cyl(e, 0, -.09, h + .24 - .07, .37, .14, c, .37, .03, (pi / 2, 0, 0), 0); (beam(e, (-.16, -.19, h + .24), (-.04, -.19, h + .12), .04, 'PAPER'), beam(e, (-.04, -.19, h + .12), (.18, -.19, h + .38), .04, 'PAPER')) if i == 0 else (beam(e, (0, -.19, h + .06), (0, -.19, h + .42), .042, 'PAPER'), beam(e, (-.18, -.19, h + .24), (.18, -.19, h + .24), .042, 'PAPER'))
    [clump(g, *p) for p in ((-3.75, -.35, .04, 1), (-3.3, -2.0, .04, .9), (-1.95, -3.15, .04, .9), (2.0, -3.3, .04, .95), (3.75, -.4, .04, 1.05), (3.4, -2.05, .04, .8), (-2.45, .1, 1.02, .8), (2.5, .15, 1.02, .8))]; [pebble(g, *p) for p in ((-3.55, -.75, .03, .22), (3.6, -.85, .03, .2), (2.35, -3.1, .03, .14), (-2.3, -2.95, .03, .16))]; [bloom(g, *p) for p in ((-3.0, -2.45, .04, 'PAPER'), (3.05, -2.6, .04, 'PAPER'), (-3.5, .5, .04, 'CORAL'), (3.6, .45, .04, 'CORAL'))]
if ONE == 2:   # Mascot Gallery: Sunny and Puppy's home
    g = w[2]; base(g, 4.2, '9ed27c', '', '', 5); rock(g, .9, 1.4, [(3.05, -.12), (2.85, .28), (2.45, .82), (1.95, 1.26), (1.5, 1.42), (.02, 1.46)], 'b4dc93', .05, 4, 150); [pebble(g, .9 + r_ * math.cos(t), 1.4 + r_ * math.sin(t), .02, q) for t, r_, q in ((3.5, 3.0, .30), (3.75, 3.08, .20), (4.15, 2.98, .24), (5.35, 3.02, .30), (5.55, 3.1, .18), (6.0, 2.98, .26))]
    e = P_('home', 1.35, .95, 1.36, .98, -.12, g); plinth(e, 2.0, 1.5, .2, 6); box(e, 0, 0, .12, 1.70, 1.25, 1.12, 'PLAST', .05, wob=0); posts(e, 1.75, 1.3, 1.12); door(e, 0, -.65, .20, .46, .80, 'YEL2'); [window(e, a_ * .58, -.65, .58, .34, .38) for a_ in (-1, 1)]; roof(e, 1.8, 1.3, 1.24, .86, 'TILEO', 4, 6)
    for q in (-1, 1): box(e, q * .58, -.80, .36, .46, .20, .14, 'WOODH', .03, wob=0); [ball(e, q * .58 + a_, -.82, .55, .065, c_, wob=0) for a_, c_ in ((-.13, 'YEL2'), (0, 'PINKX'), (.13, 'PAPER'))]
    box(e, .58, .10, 1.62, .32, .32, .78, 'STONEB', .05, wob=0); box(e, .58, .10, 2.36, .42, .42, .12, 'STONEC', .04, wob=0); cyl(e, -.42, 0, 2.16, .035, .30, 'BLADE', None, .005, wob=0); [ball(e, -.42 + q * .20, 0, 2.52, .19, 'BLADE2', (1.2, .42, .52), wob=0) for q in (-1, 1)]   # Sunny's sprout grows on the ridge
    cyl(e, 0, -.80, 1.22, .20, .07, 'GOLD', .20, .02, (pi / 2, 0, 0), 0); [ball(e, q * .07, -.85, 1.28, .022, 'INKK', wob=0) for q in (-1, 1)]; tube(e, [(-.07, -.85, 1.21), (0, -.86, 1.175), (.07, -.85, 1.21)], .014, 'INKK')
    e = P_('kennel', 3.25, -.75, .02, .92, -.35, g); [box(e, 0, -.42, .02 + k * .155, .98, .07, .145, 'WOODH', .02, wob=0) for k in range(4)]; box(e, 0, 0, 0, .94, .80, .62, 'WOODV', .04, wob=0); [box(e, a_ * .48, -.42, 0, .11, .13, .66, 'WOODV', .03, wob=0) for a_ in (-1, 1)]; ball(e, 0, -.42, .26, .26, 'INKK', (1, .25, 1.15), wob=0); roof(e, .92, .82, .62, .44, 'TILEB', 3, 4, .10); e2 = grp((0, -.60, .64), (0, 0, 0), 1, e); beam(e2, (-.13, 0, 0), (.13, 0, 0), .035, 'BONE'); [ball(e2, a_ * .16, 0, b_ * .035, .05, 'BONE', wob=0) for a_ in (-1, 1) for b_ in (-1, 1)]
    e = P_('bowl', 1.75, -2.95, .02, 1, 0, g); cyl(e, 0, 0, 0, .29, .17, 'TILEB', .33, .03, wob=0); cyl(e, 0, 0, .13, .345, .05, 'STEEL', .345, .015, wob=0); [ball(e, .1 * math.cos(a_), .1 * math.sin(a_), .17, .08, 'WOODV', wob=0) for a_ in (0, 2, 4)]
    e = P_('toy', .25, -3.25, .24, 1, 0, g); ball(e, 0, 0, 0, .25, 'RED2', wob=0); tube(e, [(.245 * math.cos(a_), .245 * math.sin(a_) * .3, .245 * math.sin(a_)) for a_ in [i * pi / 4 for i in range(8)]], .034, 'PAPER', True)
    cyl(g, -2.7, -1.7, -.02, .90, .07, 'WATER', .90, .01, wob=0); cyl(g, -2.62, -1.62, .03, .52, .03, 'WATER2', .52, .005, wob=0); [pebble(g, -2.7 + .96 * math.cos(a_), -1.7 + .96 * math.sin(a_), .0, .19 + .05 * (k % 3)) for k, a_ in enumerate([i * 2 * pi / 15 for i in range(15)])]
    trees(g, ((-2.9, .9, 0, 1.7, 0), (3.6, .5, 0, 1.0, 0), (-1.35, 2.5, .5, 1.4, 1))); walk(g, [(.9, -3.6), (.95, -3.1), (1.0, -2.6), (1.05, -2.1), (1.1, -1.72)]); [box(g, 1.13, -1.42 + k * .24, .02 + k * .20, .80, .30, .22, 'STONEB' if k % 2 else 'STONEC', .05, (0, 0, .04 * (k % 3 - 1)), 0) for k in range(7)]; lamp(g, -2.2, -3.0, 0)
    for (x, y), (u, v) in zip(((-3.95, -.55), (-3.95, .25), (-3.65, 1.0)), ((-3.95, .25), (-3.65, 1.0), (-3.1, 1.75))): [beam(g, (x, y, h), (u, v, h), .04, 'WOODH') for h in (.24, .46)]
    [box(g, x, y, -.05, .14, .14, .74, 'WOODV', .04, wob=0) for x, y in ((-3.95, -.55), (-3.95, .25), (-3.65, 1.0), (-3.1, 1.75))]
    [clump(g, *p) for p in ((-3.5, -2.35, .04, 1), (-1.75, -1.15, .04, .9), (-1.5, -3.55, .04, .95), (2.45, -2.95, .04, 1), (3.75, -1.4, .04, .9), (-.35, -.35, .04, .85), (-1.9, .5, .04, .9))]; [bloom(g, *p) for p in ((-.55, -3.75, .04), (2.7, -2.5, .04), (-3.4, -.35, .04), (-1.2, -.55, .04, 'PINKX'), (3.4, -1.95, .04, 'PINKX'), (-1.95, -3.35, .04, 'PINKX'))]
if ONE == 3:   # Prompt Gallery: an island on books, boards growing out of it
    g = w[3]; lip(g, 0, 0, .02, 4.0, '9ed27c', 7, .24); wall(g, 0, 0, 3.74, -.34, -1.12, 1, (.5, 1.2), (-.10, 0), .62, .95); cyl(g, 0, 0, -1.15, 3.5, .8, 'STONEC', 3.6, .05, wob=0); tier(g, 0, .9, .9, 2.8, 1.0, 'b4dc93', '', 6)
    for k, (wd, d_, r_, c) in enumerate(((6.4, 4.6, .05, 'TEALX'), (5.6, 4.2, -.10, 'ORGX'), (4.7, 3.7, .12, 'RED2'), (3.6, 3.1, -.06, 'TEALX'))):
        z = -1.36 - k * .82; e = grp((0, 0, z), (0, 0, r_), 1, g); [box(e, .05, 0, .06 + q * .115, wd - .26 - .03 * (q % 2), d_ - .22 - .03 * (q % 2), .118, 'BONE', .02, wob=0) for q in range(4)]; [box(e, 0, 0, q, wd, d_, .12, c, .05, wob=0) for q in (-.03, .54)]; box(e, -wd / 2 + .05, 0, -.03, .20, d_, .69, c, .08, wob=0); [box(e, a_ * (wd / 2 - .17), -d_ / 2 + .14, q, .38, .34, .15, 'GOLD', .04, wob=0) for a_ in (-1, 1) for q in (-.045, .525)]; box(e, wd * .22, -d_ / 2 + .02, -.50, .28, .05, .66, 'YEL2', .02, wob=0)
    for i, (x, y, h, c, r_) in enumerate(((-1.75, 1.3, 2.9, 'ORGX', .22), (1.75, 1.4, 3.4, 'TEALX', -.2), (0, .7, 2.6, 'BONE', 0))):
        e0 = P_(f'card{i + 1}', x, y, .85, 1, r_, g); e = grp((0, 0, 0), (-.06, 0, 0), 1, e0); box(e, 0, 0, .05, 1.50, .13, h - .1, c, .03, wob=0); frame(e, 1.50, h, .13, .26); ln = 'PAPER' if i < 2 else 'TEALX'
        for j in range(3 if i == 2 else 2): box(e, -.04 - (.18 if j == (2 if i == 2 else 1) else 0), -.10, h - .48 - j * .30, 1.05 - (.36 if j == (2 if i == 2 else 1) else 0), .07, .12, 'CORAL' if i == 2 and j == 0 else ln, .03, wob=0)
        if i == 2: box(e, 0, -.09, .24, 1.12, .08, .86, 'WATER2', .02, wob=0, emit=.25); ball(e, .30, -.13, .86, .11, 'YEL2', (1, .5, 1), wob=0, emit=.5); [stone(e, a_, -.14, .25, b_, .52, .05, c_, 0, .12) for a_, b_, c_ in ((-.24, .82, 'BLADE'), (.16, .62, 'BLADE2'))]
        else: [(cyl(e, (-.38, 0, .38)[j], -.10, .62 + j * .30 - .04, .20, .08, 'GOLD', .20, .02, (pi / 2, 0, 0), 0), cyl(e, (-.38, 0, .38)[j], -.14, .62 + j * .30 - .04, .155, .08, c_, .155, .02, (pi / 2, 0, 0), 0)) for j, c_ in enumerate(('PAPER', 'YEL2', 'CORAL'))]
    for i, (x, y, z, s, c, k_) in enumerate(((-3.1, .2, 3.5, .85, 'PAPER', 'TEALX'), (3.15, .3, 4.3, .95, 'YEL2', 'PAPER'))): e = P_(f'bub{i + 1}', x, y, z, s, 0, g); box(e, 0, 0, -.12, 1.50, .50, .98, c, .42, wob=0); stone(e, -.36, 0, -.48, .10, .34, .26, c, 0, 1.0, .12, .02); [ball(e, -.34 + j * .34, -.26, .36, .10, k_, (1, .6, 1), wob=0) for j in range(3)]
    e = P_('pencil', 3.05, -1.3, .0, 1, -.25, g); bpy.ops.mesh.primitive_cone_add(radius1=.22, radius2=.22, depth=1.7, vertices=6, location=(0, 0, 1.2)); o = fin(C.object, 'YEL2', e, .03, 0); cyl(e, 0, 0, 2.05, .225, .18, 'STEEL', bev=.02, wob=0); cyl(e, 0, 0, 2.23, .21, .28, 'PINKX', bev=.08, wob=0); cyl(e, 0, 0, -.02, .03, .38, 'TIP', .215, .01, wob=0); cyl(e, 0, 0, -.04, .01, .16, 'INKK', .08, .005, wob=0); [pebble(g, 3.05 + .30 * math.cos(t), -1.3 + .30 * math.sin(t), .0, .15) for t in (0, 1.25, 2.5, 3.75, 5.0)]
    walk(g, [(-.2, -3.72), (.05, -3.3), (.3, -2.85), (.25, -2.35)]); trees(g, ((-3.35, .3, 0, 1.0, 0), (2.9, 1.7, .3, 1.0, 1))); lamp(g, 2.5, -2.55, 0, p='1f4b47')
    [clump(g, *p) for p in ((-3.65, -.55, .04, 1), (-2.95, -2.05, .04, .95), (-1.05, -3.55, .04, .9), (1.35, -3.45, .04, .95), (3.65, -.5, .04, .95), (-2.35, -.2, .92, .8), (2.3, -.35, .92, .8))]; [pebble(g, *p) for p in ((-3.35, -.95, .03, .2), (-2.65, -2.35, .03, .15), (3.4, -.35, .03, .18))]; [bloom(g, *p) for p in ((-2.35, -2.75, .04), (.95, -3.6, .04, 'CORAL'), (-3.5, -1.45, .04, 'CORAL'), (3.45, -1.9, .04))]
if ONE == 4:   # Lab: a small moon at night
    calm('5b78f0', 'ff9f6b', 'dfe6ff', '1a2350'); g = w[4]; top(g, 4.0, 'c3cdf5', 9, 0); [setattr(v_.co, 'z', min(0, v_.co.z)) for v_ in ball(g, 0, 0, -.35, 3.95, 'aab6ea', (1, 1, .92), wob=.10).data.vertices]
    for a_, b_, r_ in ((-.55, -.45, .62), (.35, -.62, .48), (.75, -.28, .36), (-.1, -.95, .40), (-1.0, -.75, .4), (.95, -.8, .34)): v = Vector((3.9 * math.sin(a_) * math.cos(b_), -3.9 * math.cos(a_) * math.cos(b_), 3.6 * math.sin(b_) - .35)); e = grp(v, v.to_track_quat('Z', 'Y').to_euler(), 1, g); tube(e, [(r_ * math.cos(t), r_ * math.sin(t), 0) for t in [i * pi / 5 for i in range(10)]], .11, 'b9c4f2', True); cyl(e, 0, 0, -.10, r_, .10, '8e9bd6', bev=.02, wob=0)
    for x, y, r_ in ((-2.6, -1.3, .75), (.45, -3.0, .5), (-2.6, .9, .5), (3.2, .3, .42)): tube(g, [(x + r_ * math.cos(t), y + r_ * math.sin(t) * .9, .03) for t in (0, .8, 1.6, 2.4, 3.2, 4.0, 4.8, 5.6)], .13, 'd6defc', True); cyl(g, x, y, -.02, r_ * .95, .06, '9faae4', bev=.01)
    tier(g, -.1, 1.0, .7, 2.2, .8, 'd6defc', '93a2dd', 8); put('lab', g, -.1, .8, .7, 1.45, .1)
    e = P_('planet', 3.3, 1.0, 4.3, 1, 0, g); ball(e, 0, 0, 0, .62, 'ffc83a'); f_ = grp((0, 0, 0), (0, .35, 0), 1, e); tube(f_, [(1.05 * math.cos(t), 1.05 * math.sin(t), 0) for t in [pi * i / 6 for i in range(12)]], .06, 'ffffff', True)
    e = P_('rocket', 2.65, -1.15, .02, .95, 0, g); cyl(e, 0, 0, .32, .34, 1.0, 'ffffff', .36, .08); cyl(e, 0, 0, 1.28, .37, .62, 'ff7f5c', .03, .05); ball(e, 0, -.33, .92, .17, '5b78f0', (1, .5, 1), wob=0); tube(e, [(.17 * math.cos(t), -.38, .92 + .17 * math.sin(t)) for t in [i * pi / 4 for i in range(8)]], .035, 'dfe6ff', True); [box(e, .40 * math.cos(t), .40 * math.sin(t), .05, .34, .10, .55, 'ff7f5c', .04, (0, 0, t), 0) for t in (-pi / 2, pi / 6, 5 * pi / 6)]; cyl(e, 0, 0, .18, .20, .18, '1a2350', .26, .03, wob=0)
    e = P_('flask', -3.05, -.35, .02, 1, 0, g); cyl(e, 0, 0, 0, .38, .55, '8ff0d0', .12, .06, wob=0); cyl(e, 0, 0, .5, .11, .3, 'eafff7', bev=.02, wob=0); [ball(e, *p, '8ff0d0', wob=0, emit=.5) for p in ((.05, 0, 1.0, .08), (-.08, 0, 1.22, .055))]; tube(g, [(1.0, .2, .1), (1.7, -.4, .06), (2.2, -.8, .08), (2.5, -1.0, .1)], .045, '1a2350'); lamp(g, 2.15, -2.35, 0, '9fe8ff', '4a58a0'); lamp(g, -2.3, -2.85, 0, '9fe8ff', '4a58a0')
    q = random.Random(3); [ball(g, x, y, .03, q.uniform(.06, .16), 'b4bfee', (1.2, 1, .7), wob=0) for x, y in [(q.uniform(-3.6, 3.6), q.uniform(-3.4, .5)) for _ in range(46)] if x * x + y * y < 13 and not (-2.1 < x < 2 and -2.8 < y < -1.1)]
if ONE == 5:   # the sky: clouds, a balloon, birds, a paper plane; laid out apart, each its own part
    g = w[0]; R.seed(4)
    for k in range(3): e = P_(f'cloud{k + 1}', -9 + k * 5, 0, 0, 1, 0, g); o = D.objects.new('pf', _melt(k + 1)); S.collection.objects.link(o); o.data.materials.clear(); o.data.materials.append(clay('ffffff')); o.parent = e; m = o.modifiers.new('d', 'DECIMATE'); m.ratio = .5
    bl = P_('balloon', 5, 0, 0, 1, 0, g); [ball(bl, .0 + .28 * math.cos(t), .28 * math.sin(t), 1.2, .86, c, (.9, .9, 1.22), wob=0) for t, c in [(k * pi / 4, 'fff3dd' if k % 2 else 'f0654a') for k in range(8)]]; cyl(bl, 0, 0, .10, .22, .22, 'f0654a', .42, .03, wob=0); box(bl, 0, 0, -.75, .56, .56, .42, 'b9794a', .08); box(bl, 0, 0, -.40, .64, .64, .09, 'd9a066', .03, wob=0); [tube(bl, [(a_ * .26, b_ * .26, -.35), (a_ * .24, b_ * .24, .15)], .02, '8a5a3c') for a_ in (-1, 1) for b_ in (-1, 1)]
    e = P_('bird', 9, 0, 0, 1, 0, g); ball(e, 0, 0, 0, .22, 'ffffff', (1.5, .85, .9), wob=0); ball(e, .30, 0, .14, .15, 'ffffff', wob=0); cyl(e, .42, 0, .08, .05, .16, 'ff9f3c', .005, .005, (0, pi / 2, 0), 0); [ball(e, .37, q * .12, .19, .022, '27304a', wob=0) for q in (-1, 1)]; box(e, -.38, 0, .0, .24, .18, .05, 'ffffff', .02, (0, .25, 0), 0)
    for n_, q in (('wingL', 1), ('wingR', -1)): e = P_(n_, 11 + q, 0, 0, 1, 0, g); ball(e, -.03, q * .24, 0, .26, 'dfe9f7', (.62, 1.15, .14), wob=0)
    e = P_('plane', 14, 0, 0, 1, 0, g); me = D.meshes.new('pl'); me.from_pydata([(0, -.75, 0), (-.55, .5, .12), (0, .42, .04), (.55, .5, .12), (0, .42, -.24)], [], [(0, 2, 1), (0, 3, 2), (0, 4, 2)]); o = D.objects.new('pl', me); S.collection.objects.link(o); so = o.modifiers.new('q', 'SOLIDIFY'); so.thickness = .05; fin(o, 'ffffff', e, .015, 0)
if ONE == 6:   # the hidden one: a camp at dusk where everybody meets
    g = w[0]; base(g, 4.6, '9ed27c', '', '', 12); peak(g, -2.5, 2.9, -.1, 1.7, 3.2, '', '', 4); peak(g, 2.6, 2.9, -.1, 1.9, 3.8, '', '', 7)
    e = P_('tent', 0, 2.2, .02, 1.35, 0, g); me = D.meshes.new('tn'); me.from_pydata([(-1.1, -.8, 0), (1.1, -.8, 0), (0, -.8, 1.7), (-1.1, .9, 0), (1.1, .9, 0), (0, .9, 1.7)], [], [(0, 3, 5, 2), (1, 2, 5, 4), (3, 4, 5)]); o = D.objects.new('tn', me); S.collection.objects.link(o); so = o.modifiers.new('q', 'SOLIDIFY'); so.thickness = .06; fin(o, 'CANV', e, 0, 0); [setattr(p, 'use_smooth', False) for p in me.polygons]
    for q in (-1, 1): me = D.meshes.new('fl'); me.from_pydata([(q * 1.1, -.82, 0), (q * .42, -.90, 0), (q * .06, -.84, 1.52), (0, -.82, 1.7)], [], [(0, 1, 2, 3) if q < 0 else (3, 2, 1, 0)]); o = D.objects.new('fl', me); S.collection.objects.link(o); so = o.modifiers.new('q', 'SOLIDIFY'); so.thickness = .05; fin(o, 'CANV2', e, 0, 0); beam(e, (q * 1.16, -.86, -.03), (-q * .10, -.86, 1.86), .045, 'WOODV'); beam(e, (q * 1.45, -.5, .0), (q * .55, -.2, .86), .012, 'BONE'); box(e, q * 1.45, -.5, -.03, .07, .07, .18, 'WOODV', .02, wob=0)
    beam(e, (0, -1.0, 1.74), (0, 1.0, 1.74), .05, 'WOODH'); ball(e, 0, -.35, .85, .10, 'LAMP', wob=0, emit=1.4); box(e, 0, .1, .02, 1.3, 1.2, .10, 'TILEB', .04, wob=0); box(e, .55, -.92, .42, .24, .03, .24, 'YEL2', .01, (0, .5, 0), 0)
    e = P_('fire', 0, -.75, .05, 1.1, 0, g); [stone(e, x, y, .02, z, r_, r_, c, t, .04, .62, .16) for x, y, z, r_, c, t in ((0, .06, 1.05, .36, 'F1', .3), (.20, .0, .70, .26, 'F1', .9), (-.21, .02, .80, .27, 'F1', 1.4), (.10, -.12, .82, .26, 'F2', .2), (-.11, -.10, .66, .26, 'F2', .8), (.27, -.10, .42, .18, 'F2', .5), (-.27, -.10, .46, .18, 'F2', .1), (.02, -.21, .54, .22, 'F3', .6), (-.13, -.24, .34, .16, 'F4', .9), (.13, -.25, .38, .16, 'F4', .2))]
    [pebble(g, .74 * math.cos(a_), -.75 + .64 * math.sin(a_), .0, .20 + .03 * (k % 2)) for k, a_ in enumerate([i * 2 * pi / 11 for i in range(11)])]; [beam(g, (.46 * math.cos(a_), -.75 + .46 * math.sin(a_), .08), (-.12 * math.cos(a_), -.75 - .12 * math.sin(a_), .24), .07, 'WOODH') for a_ in (0.3, 1.6, 2.9, 4.2, 5.4)]
    pts = [(-3.9, .9), (-2.0, 1.5), (0, 1.1), (2.0, 1.5), (3.9, .9)]; [(box(g, x, y, -.05, .13, .13, 2.68, 'WOODV', .03, wob=0), box(g, x, y, -.05, .30, .30, .18, 'STONEB', .05, wob=0), ball(g, x, y, 2.68, .09, 'GOLD', wob=0)) for x, y in pts if x]
    for (a1, b1), (a2, b2) in ((pts[0], pts[1]), (pts[1], pts[3]), (pts[3], pts[4])):
        L_ = [(a1 + (a2 - a1) * t, b1 + (b2 - b1) * t, 2.55 - 1.5 * t * (1 - t)) for t in [i / 8 for i in range(9)]]; tube(g, L_, .022, 'INKK'); [(ball(g, x, y, z - .13, .09, c, emit=1.5, wob=0), cyl(g, x, y, z - .07, .045, .07, 'INKK', .04, .01, wob=0)) for (x, y, z), c in zip(L_[1:-1], ('ffd98a', 'ff9f7a', '9fe8d0', 'ffd98a', 'ff9fb6', '9fd0ff', 'ffd98a'))]
    trees(g, ((-3.8, 2.0, 0, 1.3, 1), (3.9, 1.9, 0, 1.4, 1))); walk(g, [(-.1, -4.05), (0, -3.58), (-.05, -3.1), (.05, -2.6)])
    [clump(g, *p) for p in ((-4.0, -.25, .04, 1), (-2.6, -3.3, .04, .95), (-.75, -4.0, .04, .9), (.8, -3.95, .04, .95), (2.35, -3.45, .04, .95), (4.05, -.2, .04, 1), (-1.55, .7, .04, .85), (1.6, .75, .04, .85))]; [pebble(g, *p) for p in ((-3.85, -.65, .03, .24), (3.9, -.65, .03, .22), (1.15, -3.85, .03, .15))]
light('SUN', (-9, -9, 9), (0, 0, 0), 4, 'ffe3bd', .05); SUN = next(l for l in D.lights if l.type == 'SUN'); light('AREA', (10, 6, 7), (0, 0, 0), 1100, 'ffd0e0', 5); cam((0, -25, 5.2), (0, 0, .35), 41); turn(min(ONE, 4) if ONE < 5 else 0)
if ONE == 5: ring.rotation_euler.z = 0; _b2.inputs[0].default_value = (.93, .96, 1, 1); _b2.inputs[1].default_value = .9; SUN.energy = 2.7; SUN.color = rgb('fff4e2')
if ONE == 6: SUN.energy = 2.0; SUN.color = rgb('ffb58c'); _b2.inputs[0].default_value = (.62, .56, .92, 1); _b2.inputs[1].default_value = .62; light('POINT', (0, -.9, 1.0), (0, 0, 0), 260, 'ff9a4a', .3)
import numpy as np, time
if ONE in (0, 1, 2, 3):
    SUN.energy = 5.0; SUN.color = rgb('ffd9a4'); _b2.inputs[0].default_value = (.36, .38, .98, 1); _b2.inputs[1].default_value = .40; light('AREA', (11, 9, 8), (0, 0, .5), 4600, 'c6d6ff', 5); light('AREA', (-11, 9, 6), (0, 0, .5), 3000, 'ffd9a8', 5); light('AREA', (-5, -13, 12), (0, 0, 0), 900, 'ffffff', 3); light('AREA', (0, -13, -9), (0, 0, -2), 900, 'b9a8ff', 9)
    for l in D.lights:
        if l.type == 'AREA': l.color = rgb('a9b4ff'); l.energy = 900
    if ONE == 0: light('POINT', (0, .45, 4.0), (0, 0, 0), 80, '3ff2a4', .25)
    [light('POINT', p, (0, 0, 0), e_, 'ff9a45', .12) for p, e_ in {0: (((-3.45, -2.05, .55), 26), ((1.05, -3.45, .75), 26), ((3.35, -2.35, 1.35), 22), ((1.85, -.45, 2.0), 16), ((-3.0, -3.2, .75), 14)), 1: (((-1.0, -.9, 2.3), 20), ((-.6, -3.6, .5), 14)), 2: (((.75, -.2, 2.2), 24), ((1.9, -.35, 2.2), 24), ((-2.2, -3.2, .75), 16)), 3: (((0, -.4, 1.6), 18), ((2.5, -2.8, .75), 16))}[ONE]]
C.view_layer.update(); T0 = time.time(); root = w[ONE] if ONE < 5 else w[0]; inv = root.matrix_world.inverted(); names = ['base']; pivots = {'base': Matrix()}; made = []; dg = None
def part_of(o):
    e = o
    while e is not None and e != root:
        if e.get('part'): return e
        e = e.parent
for o in D.objects:
    for m in o.modifiers:
        if m.type == 'SUBSURF': m.levels = m.render_levels = 0
        if m.type == 'BEVEL': m.segments = 3; m.harden_normals = True
C.view_layer.update(); dg = C.evaluated_depsgraph_get()
def under(o):
    while o is not None:
        if o == root: return True
        o = o.parent
for o in [o for o in D.objects if o.type in ('MESH', 'CURVE') and under(o)]:
    e = part_of(o); n_ = e['part'] if e else 'base'
    if n_ not in names: names.append(n_); pivots[n_] = inv @ e.matrix_world
    me = D.meshes.new_from_object(o.evaluated_get(dg), depsgraph=dg); me.transform(o.matrix_world); a_ = me.attributes.new('part', 'INT', 'FACE'); a_.data.foreach_set('value', [names.index(n_)] * len(me.polygons)); made.append(D.objects.new('m', me))
for o in list(D.objects):
    if o.type in ('MESH', 'CURVE') and o not in made: o.hide_render = True
[S.collection.objects.link(o) for o in made]; bpy.ops.object.select_all(action='DESELECT'); [o.select_set(True) for o in made]; C.view_layer.objects.active = made[0]; bpy.ops.object.join(); J = C.object
while J.data.uv_layers: J.data.uv_layers.remove(J.data.uv_layers[0])
J.data.uv_layers.new(name='UVMap'); bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.smart_project(angle_limit=1.15, island_margin=.0008, area_weight=.2, scale_to_bounds=False); bpy.ops.object.mode_set(mode='OBJECT'); print('TRIS', sum(len(p.vertices) - 2 for p in J.data.polygons), 'UV', round(time.time() - T0))
RES = W; im = D.images.new('bake', RES, RES, float_buffer=True, alpha=False)
for m in {s_.material for s_ in J.material_slots}: q = m.node_tree; t_ = q.nodes.new('ShaderNodeTexImage'); t_.image = im; [setattr(n_, 'select', False) for n_ in q.nodes]; t_.select = True; q.nodes.active = t_
r = S.render; r.engine = 'CYCLES'; c = S.cycles; c.samples = SPP; c.use_denoising = True; c.max_bounces = 5; pr = C.preferences.addons['cycles'].preferences; pr.compute_device_type = 'METAL'; pr.get_devices(); [setattr(d, 'use', d.type != 'CPU') for d in pr.devices]; c.device = 'GPU'
b = r.bake; b.margin = 0; b.use_pass_direct = b.use_pass_indirect = b.use_pass_color = b.use_pass_diffuse = b.use_pass_emit = True; b.use_pass_glossy = True; b.use_pass_transmission = False; b.view_from = 'ACTIVE_CAMERA'; bpy.ops.object.select_all(action='DESELECT'); J.select_set(True); C.view_layer.objects.active = J; bpy.ops.object.bake(type='COMBINED'); print('BAKED', round(time.time() - T0))
px = np.empty(RES * RES * 4, dtype=np.float32); im.pixels.foreach_get(px); px = px.reshape(RES, RES, 4)
c.use_denoising = False; c.samples = max(20, SPP * 2); bpy.ops.object.bake(type='COMBINED'); print('BAKED2', round(time.time() - T0)); p2 = np.empty(RES * RES * 4, dtype=np.float32); im.pixels.foreach_get(p2); p2 = p2.reshape(RES, RES, 4); cov = p2[..., :3].sum(-1) > 1e-5; ins = cov.copy()
for _ in range(2): ins = ins & np.roll(ins, 1, 0) & np.roll(ins, -1, 0) & np.roll(ins, 1, 1) & np.roll(ins, -1, 1)
px = np.where(ins[..., None], px, p2); print('MAX', np.percentile(px[..., :3], [50, 90, 99, 99.9])); v = np.clip(px[..., :3] / 1.5, 0, 1); v = np.where(v <= .0031308, v * 12.92, 1.055 * np.power(v, 1 / 2.4) - .055); lm = (v * (.30, .59, .11)).sum(-1, keepdims=True); v = np.where(v.sum(-1, keepdims=True) > .16, (lm + (v - lm) * .90) * .87 + .075, 0); px[..., :3] = v; px[..., 3] = 1
out = D.images.new('o', RES, RES, alpha=False); out.colorspace_settings.name = 'Non-Color'; out.pixels.foreach_set(px.ravel()); out.filepath_raw = f'{OUT}/w{ONE}.png'; out.file_format = 'PNG'; out.save()
import bmesh
bm0 = bmesh.new(); bm0.from_mesh(J.data); parts = []; blank = D.materials.new('clay')
for k, n_ in enumerate(names):
    bm = bm0.copy(); ly = bm.faces.layers.int['part']; bmesh.ops.delete(bm, geom=[f for f in bm.faces if f[ly] != k], context='FACES'); me = D.meshes.new(n_); bm.to_mesh(me); bm.free(); me.materials.clear(); me.materials.append(blank); [setattr(p, 'material_index', 0) for p in me.polygons]; pv = root.matrix_world @ pivots[n_]; me.transform(pv.inverted() @ J.matrix_world); me.attributes.remove(me.attributes['part']); o = D.objects.new(n_, me); S.collection.objects.link(o); o.matrix_world = pivots[n_]; parts.append(o)
    o['h'] = max((v_.co.z for v_ in me.vertices), default=0)
bpy.ops.object.select_all(action='DESELECT'); [o.select_set(True) for o in parts]; C.view_layer.objects.active = parts[0]
bpy.ops.export_scene.gltf(filepath=f'{OUT}/w{ONE}.glb', use_selection=True, export_materials='PLACEHOLDER', export_draco_mesh_compression_enable=True, export_draco_mesh_compression_level=7, export_extras=True, export_animations=False, export_apply=False, export_normals=True, export_texcoords=True, export_attributes=False); print('DONE', ONE, len(parts), round(time.time() - T0)); sys.exit()
