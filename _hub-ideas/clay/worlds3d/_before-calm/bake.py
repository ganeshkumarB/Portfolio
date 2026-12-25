# builds the five worlds for the live page: bakes their light into one picture each, writes worlds3d/models/*.glb
# ONE = 0..5 picks what to bake (5 = clouds, balloon, birds)
# five little floating worlds on a slow ring of clouds; turn the ring and the next one arrives
# AT = which world is in front (0..4, fractions are mid-turn); FILM = "from,to,frames,folder" renders the turn
import os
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
    C.view_layer.objects.active = os_[0]; bpy.ops.object.join(); o = C.object; m = o.modifiers.new('r', 'REMESH'); m.mode = 'VOXEL'; m.voxel_size = vox; m = o.modifiers.new('s', 'SMOOTH'); m.factor = .5; m.iterations = it; m = o.modifiers.new('d', 'DECIMATE'); m.ratio = .16; [setattr(p, 'use_smooth', True) for p in o.data.polygons]; return o
def top(g, r_, c, s, drip=1):   # the soft cap, with clay running over the edge
    os_ = [rock(g, 0, 0, [(.02, .02), (r_ * .9, .02), (r_, -.12), (r_ * 1.01, -.40), (r_ * .92, -.66), (.02, -.7)], c, .05, s)]
    if drip:
        q = random.Random(s)
        for k in range(34): t = 2 * pi * k / 34 + q.uniform(-.05, .05); w = r_ * .95 * (1 + .05 * (math.sin(3 * t + s) * .5 + math.sin(5 * t - s * 2) * .35)); os_.append(ball(g, w * math.cos(t), w * math.sin(t), -.45 - q.uniform(0, .20), q.uniform(.22, .36), c, (1.15, .7, q.uniform(1.1, 2.0)), wob=0))
    return melt(os_, c, g)
def cliffs(g, r_, cs, s, depth):   # layered rock with hanging spurs
    n = len(cs); z = -.45; rr = r_ * .87
    for k, c in enumerate(cs): h = depth * (.20 + .16 * k); r2 = rr * (.80 - .10 * k); rock(g, 0, 0, [(rr, z), (rr * 1.02, z - h * .25), (r2 * 1.05, z - h * .85), (r2 * .9, z - h), (.05, z - h - (.9 if k == n - 1 else 0))], c, .13, s + k * 2); z -= h * .93; rr = r2 * .94
    q = random.Random(s + 9)
    for k in range(7): t = 2 * pi * k / 7 + .3; d_ = r_ * q.uniform(.50, .64); l_ = q.uniform(1.3, 2.7); w = r_ * q.uniform(.17, .25); rock(g, d_ * math.cos(t), d_ * math.sin(t), [(w, -.6), (w * .92, -.6 - l_ * .4), (w * .5, -.6 - l_ * .8), (.04, -.6 - l_)], cs[k % n], .16, s + k)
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
    [o.select_set(True) for o in os_]; C.view_layer.objects.active = os_[0]; bpy.ops.object.join(); o = C.object; bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
    m = o.modifiers.new('r', 'REMESH'); m.mode = 'VOXEL'; m.voxel_size = .07; m = o.modifiers.new('s', 'SMOOTH'); m.factor = .5; m.iterations = 9; me = D.meshes.new_from_object(o.evaluated_get(C.evaluated_depsgraph_get())); D.objects.remove(o); [setattr(p, 'use_smooth', True) for p in me.polygons]; return me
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
    q = random.Random(seed)
    for k in range(n):
        t = q.uniform(0, 2 * pi); d_ = r_ * math.sqrt(q.random()) * .92; x, y = d_ * math.cos(t), y0 + d_ * math.sin(t)
        if any((x - a_) ** 2 + (y - b_) ** 2 < c_ ** 2 for a_, b_, c_ in keep): continue
        w = q.random(); u = q.uniform(.8, 1.3)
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
if ONE == 0:   # Portfolio: a mountain, one landmark for every case study
    calm('3b6fe0', 'f0654a', 'ffd257', '27304a'); g = w[0]; base(g, 4.6, '9ed27c', 'b98567', '9c6d53', 0); peak(g, -2.6, 2.2, -.1, 2.0, 4.7, '7f9f8a', 'ffffff', 2); peak(g, 2.7, 2.4, -.1, 1.8, 3.9, '73937f', 'ffffff', 5); peak(g, -1.0, 3.1, -.1, 1.5, 3.5, '8cab96', 'ffffff', 7); tier(g, 0, 1.0, 1.35, 3.0, 1.4, 'b4dc93', 'c4937a', 1); tier(g, 0, 1.7, 2.65, 1.6, 1.4, 'c8e8a8', 'd0a48a', 3)
    [put(*([k, g] + list(v))) for k, v in dict(console=(0, 1.6, 2.65, .62), zobot=(-1.95, .1, 1.35, .48), dsys=(0, -.85, 1.35, .48), reports=(1.85, .1, 1.35, .48), outbound=(-3.35, -1.15, .02, .56), brand=(1.25, -2.75, .02, .54), feedback=(3.35, -1.75, .02, .56)).items()]
    [box(g, -.62 - k * .13, -2.15 + k * .17, .0 + k * .19, .62, .26, .2, 'fff3dd', .05, (0, 0, .35)) for k in range(7)]; path(g, [(-.5, -4.0), (-.35, -3.55), (-.4, -3.1), (-.55, -2.6), (.25, -3.3), (.7, -3.65)]); trees(g, ((-4.05, .2, 0, 1.0, 0), (4.05, .4, 0, 1.1, 0), (-2.75, -2.5, 0, .7, 1), (-3.75, -.35, 0, .7, 1), (3.75, -.75, 0, .6, 0), (1.9, -1.75, 0, .5, 1), (-1.25, 1.0, 2.65, .5, 1), (1.25, 1.0, 2.65, .55, 1), (-2.75, .75, 1.35, .6, 1), (.95, -.55, 1.35, .45, 1))); lamp(g, -3.0, -3.05, 0); lamp(g, 1.75, -3.6, 0); lamp(g, -1.0, -1.35, 1.35); sign(g, .35, -3.95, 0, .1); fence(g, [(-4.2, -1.1), (-3.95, -1.85), (-3.45, -2.5), (-2.95, -3.05)])
    deco(g, 4.4, 4, [(0, 1, 3.05), (-3.35, -1.15, .75), (1.25, -2.75, .8), (3.35, -1.75, .7), (-1.75, -2.95, .8), (-.6, -3.35, .5), (2.5, -2.95, .7), (3.6, -.25, .55), (4.2, -.45, .5)], n=130); deco(g, 2.8, 8, [(0, 1.7, 1.75), (-1.95, .1, .9), (0, -.85, .7), (1.85, .1, .85), (2.6, 0, .5)], 1.36, 1.0, 40)
    b = P_('flag', .62, 1.75, 4.45, 1, 0, g); cyl(b, 0, 0, 0, .03, 1.1, 'ffffff', bev=.005, wob=0); tube(b, [(.04, 0, .92), (.28, .05, .96), (.55, -.03, .90)], .02, 'ffc83a'); box(b, .30, 0, .72, .55, .04, .30, 'ffc83a', .015, wob=0)
if ONE == 1:   # UI Gallery: a desk of switches you can press
    calm('6a55d9', 'ff8f6b', 'ffffff', '33286b'); g = w[1]; top(g, 4.0, 'd3c8ff', 3, 0); discs(g, 4.0, ('ff8f6b', '6a55d9', 'ffc83a'), 3); tier(g, 0, .9, 1.0, 2.7, 1.1, 'e8e2ff', 'b0a2ea', 2)
    e = grp((0, .6, 1.02), (.34, 0, 0), 1.35, g); box(e, 0, 0, 0, 2.7, 1.9, .42, '33286b', .18); d_ = P_('dial', -.70, .18, .42, 1, 0, e); cyl(d_, 0, 0, 0, .52, .36, 'ff8f6b', .48, .08); box(d_, 0, .24, .34, .09, .34, .06, 'ffffff', .02, wob=0); [cyl(e, -.70 + .66 * math.sin(a_), .18 + .66 * math.cos(a_), .40, .035, .05, 'cfc6ff', bev=.01, wob=0) for a_ in [(-2.2 + i * .55) for i in range(9)]]
    for i, c in enumerate(('5cc48d', 'ffc83a')): box(e, .70, .50 - i * .50, .40, .86, .36, .10, '221a4d', .05); k_ = P_(f'tog{i + 1}', .70, .50 - i * .50, .50, 1, 0, e); ball(k_, (-.22, .22)[i], 0, .05, .17, c, wob=0)
    box(e, 0, -.66, .40, 2.1, .12, .06, 'cfc6ff', .03); k_ = P_('fader', .35, -.66, .46, 1, 0, e); box(k_, 0, 0, 0, .24, .34, .20, 'ffffff', .07)
    for n_, x, y, wd, c, on in (('swL', -2.65, -1.35, 1.35, '5cc48d', 1), ('swR', 2.65, -1.45, 1.35, '6a55d9', -1)): e = grp((x, y, 0), (-.12, 0, -x * .06), 1, g); box(e, 0, 0, .10, wd, .46, .76, c, .32); k_ = P_(n_, 0, -.2, .48, 1, 0, e); ball(k_, on * .30, 0, 0, .29, 'ffffff', (1, .6, 1), wob=0)
    box(g, 0, -3.15, .03, 2.9, .3, .22, 'ffffff', .1); box(g, -.62, -3.17, .02, 1.65, .33, .24, 'ff8f6b', .1); k_ = P_('slide', .25, -3.25, .22, 1, 0, g); ball(k_, 0, 0, 0, .29, 'ffc83a', wob=0)
    for i, (x, y, h, c) in enumerate(((-3.2, .5, 1.4, 'ff8f6b'), (3.2, .5, 1.8, 'ffc83a'), (-2.4, 1.9, 2.4, '6a55d9'), (2.4, 2.0, 2.7, '5cc48d'), (0, 2.6, 3.4, 'ff9fb6'))): e = P_(f'pop{i + 1}', x, y, 0, 1, 0, g); cyl(e, 0, 0, 0, .09, h, 'ffffff', bev=.02); ball(e, 0, 0, h + .24, .36, c); tube(e, [(.2 * math.sin(a_) * (1 - i * .0), -.33, h + .24 + .2 * math.cos(a_)) for a_ in (.3, 1.1, 1.9, 2.7, 3.6)], .035, 'ffffff')
    for i, (x, y, c) in enumerate(((-3.35, -.35, 'ffc83a'), (3.4, -.45, 'ff8f6b'))): cyl(g, x, y, 0, .34, .10, 'ffffff', bev=.03); e = P_(f'btn{i + 1}', x, y, .10, 1, 0, g); cyl(e, 0, 0, -.02, .25, .20, c, .23, .06)
    deco(g, 3.8, 5, [(0, .9, 2.8), (-2.65, -1.35, .8), (2.65, -1.45, .8), (0, -3.1, 1.7), (-1.1, -2.2, .9), (1.4, -2.2, .9), (0, -2.4, .7), (-3.35, -.35, .5), (3.4, -.45, .5)], n=60, grass='a78bea', fl=('ffffff', 'ffc83a'), stone='b9aef0')
if ONE == 2:   # Mascot Gallery: Sunny and Puppy's home
    calm('ff8a5c', 'f0654a', 'ffe2a8', '4a2a24'); g = w[2]; base(g, 4.2, '9ed468', 'c98f63', 'ab7450', 5); rock(g, .9, 1.4, [(3.0, -.1), (2.6, .7), (1.6, 1.4), (.02, 1.62)], '8cc75f', .08, 4)
    e = P_('home', 1.45, .85, 1.38, 1.75, -.12, g); house(e, 0, 0, 0, 1, 'fff3de', 'f0654a', 0); box(e, 0, -.52, 0, .34, .2, .06, 'c98d55', .02, wob=0); [box(e, q * .27, -.45, .27, .24, .08, .07, 'b9794a', .02, wob=0) or [ball(e, q * .27 + a_, -.48, .37, .045, c_, wob=0) for a_, c_ in ((-.07, 'ffc83a'), (0, 'ff8f9f'), (.07, 'ffffff'))] for q in (-1, 1)]
    e = P_('kennel', 3.25, -.75, .02, 1, -.35, g); box(e, 0, 0, 0, .95, .85, .62, 'e9a86a', .06); ball(e, 0, -.40, .28, .27, '4a2a24', (1, .25, 1.1), wob=0); o = cyl(e, 0, 0, .56, .78, .44, '4a79d9', .06, .05); o.rotation_euler.z = pi / 4; tube(e, [(-.12, -.47, .74), (.12, -.47, .74)], .05, 'ffffff')
    e = P_('bowl', 1.75, -2.95, .02, 1, 0, g); cyl(e, 0, 0, 0, .27, .16, '4a79d9', .32, .04); [ball(e, .1 * math.cos(a_), .1 * math.sin(a_), .16, .08, 'b9794a', wob=0) for a_ in (0, 2, 4)]
    e = P_('toy', .25, -3.25, .24, 1, 0, g); ball(e, 0, 0, 0, .25, 'ff5f57', wob=.02); tube(e, [(.255 * math.cos(a_), .255 * math.sin(a_) * .3, .255 * math.sin(a_)) for a_ in [i * pi / 4 for i in range(8)]], .028, 'ffffff', True)
    cyl(g, -2.7, -1.9 + .2, -.02, .85, .06, '8fd6ff', bev=.02); tube(g, [(-2.7 + .88 * math.cos(a_), -1.7 + .88 * math.sin(a_), .04) for a_ in [i * pi / 5 for i in range(10)]], .10, 'cfc8bd', True); trees(g, ((-3.3, .6, 0, 1.4, 0), (-2.2, 1.9, .2, 1.7, 0), (3.7, .2, 0, 1.0, 0), (-3.75, -.7, 0, .7, 0), (3.2, 1.6, .5, 1.1, 1), (-.9, 2.6, .7, 1.3, 1))); fence(g, [(-3.75, -1.5), (-3.45, -2.2), (-2.9, -2.8), (-2.2, -3.3)]); fence(g, [(2.75, -2.75), (3.3, -2.15), (3.75, -1.5)]); path(g, [(.9, -3.6), (.95, -3.1), (1.0, -2.6), (1.1, -2.1), (1.2, -1.65)]); path(g, [(1.25, -1.2)], .25); path(g, [(1.3, -.75)], .62); sign(g, 2.45, -2.85, 0, -.1); lamp(g, -2.2, -3.0, 0)
    deco(g, 4.0, 11, [(.9, 1.4, 3.0), (-2.7, -1.7, 1.15), (3.25, -.75, .8), (-.95, -1.75, 1.05), (-.95, -2.8, .95), (.9, -2.4, .75), (.9, -3.0, .5), (1.75, -2.95, .45), (2.15, -1.65, .75), (.25, -3.25, .45)], n=140)
if ONE == 3:   # Prompt Gallery: an island on books, cards growing out of it
    calm('2f8f86', 'ffb35c', 'fff3d6', '1f4b47'); g = w[3]; top(g, 4.0, 'b9e8d0', 7); books(g, ('2f8f86', 'ffb35c', 'f0654a')); tier(g, 0, .9, .9, 2.8, 1.0, 'd2f3e2', '84c7b8', 6)
    for i, (x, y, h, c, r_, ln) in enumerate(((-1.75, 1.3, 2.9, 'ffb35c', .22, 'fff3d6'), (1.75, 1.4, 3.4, '2f8f86', -.2, 'a6ddd0'), (0, .7, 2.6, 'fffaf0', 0, 'cfe3dc'))):
        e = P_(f'card{i + 1}', x, y, .85, 1, r_, g); box(e, 0, 0, 0, 1.55, .17, h, c, .1, (-.06, 0, 0)); [box(e, -.05 - (.2 if j == 3 else 0), -.14 + (h - .5 - j * .36) * .06 - .04, h - .55 - j * .36, 1.05 - (.4 if j == 3 else 0), .08, .13, ('ff8f6b' if i == 2 else ln) if j == 0 else ln, .04, wob=0) for j in range(3 if i == 2 else 2)]
        if i == 2: box(e, 0, -.10, .22, 1.15, .10, .80, 'ffd98a', .06); ball(e, .30, -.17, .78, .12, 'ff8f6b', (1, .5, 1), wob=0); cyl(e, -.18, -.13, .24, .42, .5, '5fb556', .03, .03, wob=0).scale.y = .15
        else: [ball(e, (-.35, .1, .35)[j], -.13, .5 + j * .28, .16, c_, (1, .4, 1), wob=0) for j, c_ in enumerate(('ffffff', 'ffc83a', 'ff8f6b'))]
    for i, (x, y, z, s, c, k_) in enumerate(((-3.1, .2, 3.5, .85, 'ffffff', '2f8f86'), (3.15, .3, 4.3, .95, 'ffc83a', 'ffffff'), (.35, .8, 4.6, .65, 'ff9f7a', 'ffffff'))): e = P_(f'bub{i + 1}', x, y, z, s, 0, g); melt([ball(e, 0, 0, .35, .62, c, (1.25, .55, .88), wob=0), cyl(e, -.34, 0, -.34, .02, .5, c, .2, .01, wob=0)], c, e, .05, 4); [ball(e, -.3 + j * .3, -.34, .36, .085, k_, wob=0) for j in range(3)]
    e = P_('pencil', 3.05, -1.3, .0, 1, -.25, g); cyl(e, 0, 0, .35, .20, 1.7, 'ffc83a', bev=.03, wob=0); cyl(e, 0, 0, 2.05, .21, .16, 'dfe6ea', bev=.03, wob=0); cyl(e, 0, 0, 2.2, .20, .26, 'ff8f9f', bev=.08, wob=0); cyl(e, 0, 0, -.02, .03, .38, 'fbe3c0', .20, .01, wob=0); cyl(e, 0, 0, -.04, .01, .16, '1f4b47', .07, .005, wob=0)
    e = P_('note', -3.05, -.9, .02, 1, .3, g); box(e, 0, 0, 0, .95, .75, .10, 'ffc83a', .03, wob=0); [box(e, -.05, .15 - j * .17, .10, .6 - .15 * j, .06, .025, 'd99a1f', .01, wob=0) for j in range(3)]; path(g, [(-.2, -3.75), (.1, -3.3), (.3, -2.8), (.25, -2.3)]); trees(g, ((-3.45, .5, 0, .9, 0), (3.5, .4, 0, .95, 0), (3.0, -2.2, 0, .6, 0), (-2.5, 1.9, .3, 1.0, 1), (2.7, 1.9, .3, 1.0, 1))); lamp(g, 2.5, -2.55, 0, p='1f4b47')
    deco(g, 3.8, 21, [(0, .9, 2.9), (3.05, -1.3, .6), (-3.05, -.9, .8), (-1.45, -2.2, .95), (-1.45, -3.1, .9), (-.2, -2.7, .6), (1.55, -3.0, .5), (1.55, -2.2, .8)], n=110, grass='4fae8d')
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
    calm('3f7f74', 'ff8f5c', 'ffd98a', '2b2550'); g = w[0]; base(g, 4.6, '7dbb86', '8a6a86', '6d5272', 12); peak(g, -2.5, 2.9, -.1, 1.7, 3.2, '6f7fae', 'ffffff', 4); peak(g, 2.6, 2.9, -.1, 1.9, 3.8, '6474a6', 'ffffff', 7)
    e = P_('tent', 0, 2.2, .02, 1.35, 0, g); me = D.meshes.new('tn'); me.from_pydata([(-1.1, -.8, 0), (1.1, -.8, 0), (0, -.8, 1.7), (-1.1, .9, 0), (1.1, .9, 0), (0, .9, 1.7), (-.36, -.8, 0), (.36, -.8, 0), (0, -.8, 1.15)], [], [(0, 3, 5, 2), (1, 2, 5, 4), (3, 4, 5), (0, 6, 8, 2), (7, 1, 2, 8)]); o = D.objects.new('tn', me); S.collection.objects.link(o); fin(o, 'ff8f5c', e, 0, 0)
    ball(e, 0, -.8, 1.75, .10, 'ffd98a', wob=0)
    e = P_('fire', 0, -.75, .05, 1.1, 0, g); [ball(e, x, y, z, r_, c, (1, 1, 1.5), emit=k_, wob=0) for x, y, z, r_, c, k_ in ((0, 0, .38, .30, 'ff5a1f', .8), (.15, -.12, .28, .20, 'ff8a2a', .8), (-.15, -.12, .30, .20, 'ff7a24', .8), (0, -.18, .24, .15, 'ffd257', .9), (0, 0, .82, .13, 'ff4a1a', .7))]
    [ball(g, .72 * math.cos(a_), -.75 + .62 * math.sin(a_), .05, .15, 'b9b3c9', (1.2, 1, .8), wob=0) for a_ in [i * pi / 5 for i in range(10)]]; [cyl(g, .3 * math.cos(a_) , -.75 + .3 * math.sin(a_), .03, .08, .62, '8a5a3c', bev=.02, rot=(pi / 2, 0, a_ + pi / 2), wob=0) for a_ in (0, 2.1, 4.2)]
    pts = [(-3.9, .9), (-2.0, 1.5), (0, 1.1), (2.0, 1.5), (3.9, .9)]; [(cyl(g, x, y, 0, .05, 2.6, 'c98d55', bev=.01, wob=0), ball(g, x, y, 2.65, .09, 'ffd98a', wob=0)) for x, y in pts if x]
    for (a1, b1), (a2, b2) in ((pts[0], pts[1]), (pts[1], pts[3]), (pts[3], pts[4])):
        L_ = [(a1 + (a2 - a1) * t, b1 + (b2 - b1) * t, 2.55 - 1.5 * t * (1 - t)) for t in [i / 8 for i in range(9)]]; tube(g, L_, .018, 'fff3dd'); [ball(g, x, y, z - .10, .085, c, emit=1.5, wob=0) for (x, y, z), c in zip(L_[1:-1], ('ffd98a', 'ff9f7a', '9fe8d0', 'ffd98a', 'ff9fb6', '9fd0ff', 'ffd98a'))]
    trees(g, ((-3.9, 1.9, 0, 1.3, 1), (3.95, 1.8, 0, 1.4, 1), (-3.1, 2.7, 0, 1.1, 1), (1.7, 3.6, 0, 1.2, 1))); path(g, [(-.1, -4.1), (0, -3.6), (-.05, -3.1), (.05, -2.6)])
    deco(g, 4.4, 31, [(0, 2.2, 1.9), (0, -.75, 1.2), (-1.55, -2.55, 1.0), (1.35, -2.7, .8), (-3.0, -1.2, .75), (-2.1, .3, .75), (3.0, -1.2, .75), (2.1, .3, .75), (3.2, -2.5, .7)], n=120, grass='4f9a6a')
light('SUN', (-9, -9, 9), (0, 0, 0), 4, 'ffe3bd', .09); SUN = next(l for l in D.lights if l.type == 'SUN'); light('AREA', (10, 6, 7), (0, 0, 0), 1100, 'ffd0e0', 5); cam((0, -25, 5.2), (0, 0, .35), 41); turn(min(ONE, 4) if ONE < 5 else 0)
if ONE == 5: ring.rotation_euler.z = 0; _b2.inputs[0].default_value = (.93, .96, 1, 1); _b2.inputs[1].default_value = .9; SUN.energy = 2.7; SUN.color = rgb('fff4e2')
if ONE == 6: SUN.energy = 2.0; SUN.color = rgb('ffb58c'); _b2.inputs[0].default_value = (.62, .56, .92, 1); _b2.inputs[1].default_value = .62; light('POINT', (0, -.9, 1.0), (0, 0, 0), 260, 'ff9a4a', .3)
import numpy as np, time
C.view_layer.update(); T0 = time.time(); root = w[ONE] if ONE < 5 else w[0]; inv = root.matrix_world.inverted(); names = ['base']; pivots = {'base': Matrix()}; made = []; dg = None
def part_of(o):
    e = o
    while e is not None and e != root:
        if e.get('part'): return e
        e = e.parent
for o in D.objects:
    for m in o.modifiers:
        if m.type == 'SUBSURF': m.levels = m.render_levels = 0
        if m.type == 'BEVEL': m.segments = 2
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
J.data.uv_layers.new(name='UVMap'); bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.smart_project(angle_limit=1.15, island_margin=.0012, area_weight=.2, scale_to_bounds=False); bpy.ops.object.mode_set(mode='OBJECT'); print('TRIS', sum(len(p.vertices) - 2 for p in J.data.polygons), 'UV', round(time.time() - T0))
RES = W; im = D.images.new('bake', RES, RES, float_buffer=True, alpha=False)
for m in {s_.material for s_ in J.material_slots}: q = m.node_tree; t_ = q.nodes.new('ShaderNodeTexImage'); t_.image = im; [setattr(n_, 'select', False) for n_ in q.nodes]; t_.select = True; q.nodes.active = t_
r = S.render; r.engine = 'CYCLES'; c = S.cycles; c.samples = SPP; c.use_denoising = True; c.max_bounces = 5; pr = C.preferences.addons['cycles'].preferences; pr.compute_device_type = 'METAL'; pr.get_devices(); [setattr(d, 'use', d.type != 'CPU') for d in pr.devices]; c.device = 'GPU'
b = r.bake; b.margin = 0; b.use_pass_direct = b.use_pass_indirect = b.use_pass_color = b.use_pass_diffuse = b.use_pass_emit = True; b.use_pass_glossy = b.use_pass_transmission = False; bpy.ops.object.select_all(action='DESELECT'); J.select_set(True); C.view_layer.objects.active = J; bpy.ops.object.bake(type='COMBINED'); print('BAKED', round(time.time() - T0))
px = np.empty(RES * RES * 4, dtype=np.float32); im.pixels.foreach_get(px); px = px.reshape(RES, RES, 4); print('MAX', np.percentile(px[..., :3], [50, 90, 99, 99.9])); v = np.clip(px[..., :3] / 1.5, 0, 1); v = np.where(v <= .0031308, v * 12.92, 1.055 * np.power(v, 1 / 2.4) - .055); px[..., :3] = v; px[..., 3] = 1
out = D.images.new('o', RES, RES, alpha=False); out.colorspace_settings.name = 'Non-Color'; out.pixels.foreach_set(px.ravel()); out.filepath_raw = f'{OUT}/w{ONE}.png'; out.file_format = 'PNG'; out.save()
import bmesh
bm0 = bmesh.new(); bm0.from_mesh(J.data); parts = []; blank = D.materials.new('clay')
for k, n_ in enumerate(names):
    bm = bm0.copy(); ly = bm.faces.layers.int['part']; bmesh.ops.delete(bm, geom=[f for f in bm.faces if f[ly] != k], context='FACES'); me = D.meshes.new(n_); bm.to_mesh(me); bm.free(); me.materials.clear(); me.materials.append(blank); [setattr(p, 'material_index', 0) for p in me.polygons]; pv = root.matrix_world @ pivots[n_]; me.transform(pv.inverted() @ J.matrix_world); me.attributes.remove(me.attributes['part']); o = D.objects.new(n_, me); S.collection.objects.link(o); o.matrix_world = pivots[n_]; parts.append(o)
    o['h'] = max((v_.co.z for v_ in me.vertices), default=0)
bpy.ops.object.select_all(action='DESELECT'); [o.select_set(True) for o in parts]; C.view_layer.objects.active = parts[0]
bpy.ops.export_scene.gltf(filepath=f'{OUT}/w{ONE}.glb', use_selection=True, export_materials='PLACEHOLDER', export_draco_mesh_compression_enable=True, export_draco_mesh_compression_level=7, export_extras=True, export_animations=False, export_apply=False, export_normals=True, export_texcoords=True, export_attributes=False); print('DONE', ONE, len(parts), round(time.time() - T0)); sys.exit()
