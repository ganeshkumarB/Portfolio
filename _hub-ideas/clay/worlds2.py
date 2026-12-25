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
def rock(g, x, y, prof, c, lump=.1, seed=0, n=96):   # hand-shaped hill or cliff: a lathe with thumbed-in lumps
    q = []
    for a_, b_ in zip(prof, prof[1:]): q += [(a_[0] + (b_[0] - a_[0]) * t / 5, a_[1] + (b_[1] - a_[1]) * t / 5) for t in range(5)]
    q.append(prof[-1]); vs = []
    for r_, z in q:
        for k in range(n): t = 2 * pi * k / n; w = 1 + lump * (math.sin(3 * t + seed + z * .7) * .5 + math.sin(5 * t - seed * 2 + z * 1.3) * .35 + math.sin(9 * t + seed * 3 - z * 2) * .18); vs.append((x + r_ * w * math.cos(t), y + r_ * w * math.sin(t), z))
    m = len(q); fs = [(j * n + k, j * n + (k + 1) % n, (j + 1) * n + (k + 1) % n, (j + 1) * n + k) for j in range(m - 1) for k in range(n)]; fs = [f[::-1] for f in fs] if prof[0][1] > prof[-1][1] else fs
    me = D.meshes.new('rk'); me.from_pydata(vs, [], fs); o = D.objects.new('rk', me); S.collection.objects.link(o); fin(o, c, g, 0, 0); s = o.modifiers.new('s', 'SUBSURF'); s.levels = s.render_levels = 1; return o
def top(g, r_, c, s, drip=1):   # the soft cap, with clay pressed over the edge
    rock(g, 0, 0, [(.02, .02), (r_ * .9, .02), (r_, -.12), (r_ * 1.01, -.40), (r_ * .92, -.66), (r_ * .3, -.7)], c, .05, s)
    if drip:
        q = random.Random(s)
        for k in range(26): t = 2 * pi * k / 26 + q.uniform(-.06, .06); w = r_ * .93 * (1 + .05 * (math.sin(3 * t + s) * .5 + math.sin(5 * t - s * 2) * .35)); ball(g, w * math.cos(t), w * math.sin(t), -.52 - q.uniform(0, .22), q.uniform(.30, .46), c, (1.1, .8, 1.15), wob=0)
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

# 1 Portfolio: a mountain with a landmark for every case study, the console on top
calm('3b6fe0', 'f0654a', 'ffd257', '27304a'); g = spot(0); base(g, 4.6, 'a9d68a', 'b98f72', 'a67c61', 0); peak(g, -2.5, 2.3, 0, 2.0, 4.6, '7c9a86', 'ffffff', 2); peak(g, 2.6, 2.5, 0, 1.8, 3.9, '6f8f7c', 'ffffff', 5); tier(g, 0, 1.0, 1.35, 3.0, 1.4, 'bfe09f', 'c79c7e', 1); tier(g, 0, 1.7, 2.65, 1.6, 1.4, 'd2eab2', 'd3aa8b', 3)
for k, x, y, z, s in (('console', 0, 1.6, 2.65, .62), ('zobot', -1.95, .1, 1.35, .46), ('dsys', 0, -.75, 1.35, .46), ('reports', 1.95, .1, 1.35, .46), ('outbound', -3.35, -1.2, .02, .52), ('brand', 1.10, -2.75, .02, .50), ('feedback', 3.4, -1.3, .02, .54)): land(k, grp((x, y, z), (0, 0, x * .05), s, g))
fall(g, [(2.75, .2, 1.25), (2.85, -.55, 1.15), (2.75, -.95, .15), (2.55, -1.9, .10), (2.45, -3.55, .06), (2.45, -4.05, -.5), (2.45, -4.12, -2.6), (2.45, -4.12, -4.4)], .24); [ball(g, 2.45 + a_, -4.15, -4.5 + b_, .26, 'ffffff') for a_, b_ in ((-.25, 0), (.25, .05), (0, -.18))]
[box(g, -.62 - k * .13, -2.2 + k * .18, .02 + k * .19, .62, .26, .2, 'fff3dd', .05, (0, 0, .35)) for k in range(7)]; [box(g, .95 - k * .10, .10 + k * .12, 1.36 + k * .2, .5, .22, .2, 'fff3dd', .05, (0, 0, .3)) for k in range(6)]
bl = grp((-4.6, .4, 5.0), (0, 0, .2), .8, g); ball(bl, 0, 0, 1.2, 1.05, 'f0654a', (1, 1, 1.1)); [ball(bl, .52 * q, -.10, 1.2, .98, 'fff3dd', (.34, 1, 1.12)) for q in (-1, 1)]; box(bl, 0, 0, -.75, .6, .6, .45, 'b9794a', .1); [tube(bl, [(a_ * .28, b_ * .28, -.35), (a_ * .55, b_ * .55, .45)], .025, '8a5a3c') for a_ in (-1, 1) for b_ in (-1, 1)]
tube(g, [(0.55, 1.6, 4.4), (.55, 1.6, 5.35)], .035, 'ffffff'); sunny(grp((-1.9, -2.95, .02), (0, 0, .05), .86, g)); puppy(grp((-.55, -3.35, .02), (0, 0, -.05), .74, g)); wood(g, ((-4.0, .3, 0, .9), (4.0, .5, 0, 1.0), (-3.0, -2.3, 0, .55), (3.3, -2.3, 0, .55), (-1.2, .9, 2.65, .45), (1.2, 1.0, 2.65, .5)), '5fb162'); around(g, 'ffffff', 1)
# 2 UI Gallery: a mesa of switches, dials and sliders
calm('6a55d9', 'ff8f6b', 'ffffff', '33286b'); g = spot(1); top(g, 4.0, 'd9d0ff', 3, 0); discs(g, 4.0, ('ff8f6b', '6a55d9', 'ffc83a'), 3); tier(g, 0, .9, 1.0, 2.7, 1.1, 'e8e2ff', 'b0a2ea', 2); land('ui', grp((0, .5, 1.0), (.30, 0, 0), 1.35, g))
for x, y, z, w, c, on in ((-2.6, -1.4, 0, 1.3, '5cc48d', 1), (2.6, -1.5, 0, 1.3, '6a55d9', -1)): e = grp((x, y, z), (-.12, 0, -x * .06), 1, g); box(e, 0, 0, .12, w, .42, .72, c, .3); ball(e, on * .28, -.2, .48, .27, 'ffffff', (1, .6, 1))
box(g, 0, -3.15, .05, 2.9, .3, .22, 'ffffff', .1); box(g, -.62, -3.17, .04, 1.65, .33, .24, 'ff8f6b', .1); ball(g, .25, -3.25, .20, .28, 'ffc83a'); [cyl(g, x, y, 0, .10, h, 'ffffff') and ball(g, x, y, h + .2, .3, c) for x, y, h, c in ((-3.2, .6, 1.4, 'ff8f6b'), (3.2, .6, 1.8, 'ffc83a'), (-2.4, 1.9, 2.3, '6a55d9'), (2.3, 2.0, 2.6, '5cc48d'))]; sunny(grp((-1.0, -1.75, .02), (0, 0, .1), .80, g)); puppy(grp((.95, -1.95, .02), (0, 0, -.2), .74, g)); around(g, 'ffffff', 2)
# 3 Mascot Gallery: Sunny's hill and home
calm('ff8a5c', 'f0654a', 'ffe2a8', '4a2a24'); g = spot(2); base(g, 4.0, 'a8d977', 'c98f63', 'b67c52', 5); rock(g, .9, 1.4, [(3.0, -.1), (2.6, .7), (1.6, 1.5), (.02, 1.85)], '95cd68', .08, 4); house(g, 1.6, .9, 1.45, 1.5, 'fff3de', 'f0654a', -.1); sunny(grp((-1.3, -1.3, .02), (0, 0, .05), 1.35, g)); puppy(grp((1.15, -2.0, .02), (0, 0, -.25), 1.1, g)); wood(g, ((-3.2, .5, 0, 1.3), (-2.4, 1.7, .4, 1.6), (3.3, -.4, 0, 1.0)), '5fb162')
for x, y in ((-3.2, -1.0), (2.7, -1.9), (3.0, -1.2), (-.1, -2.9), (-2.6, -2.3)): cyl(g, x, y, 0, .03, .35, '5fb162', bev=.005); [ball(g, x + .11 * math.cos(t), y - .02, .42 + .11 * math.sin(t), .08, 'ffffff') for t in (0, 1.26, 2.5, 3.77, 5.03)]; ball(g, x, y - .08, .42, .07, 'ffc83a')
around(g, 'fff8f2', 3)
# 4 Prompt Gallery: a cliff of cards, ideas floating off it as speech bubbles
calm('2f8f86', 'ffb35c', 'fff3d6', '1f4b47'); g = spot(3); top(g, 4.0, 'c8efdc', 7); books(g, ('2f8f86', 'ffb35c', 'f0654a')); tier(g, 0, .9, .9, 2.8, 1.0, 'dcf7ea', '84c7b8', 6)
[box(g, x, y, z, 1.5, .16, h, c, .1, (-.08, 0, r_)) for x, y, z, h, c, r_ in ((-1.6, 1.4, .85, 3.0, 'ffb35c', .22), (1.6, 1.5, .85, 3.5, '2f8f86', -.2), (0, .9, .85, 2.5, 'ffffff', 0))]; [box(g, -.05 - (.2 if j == 3 else 0), .72 - j * .0 + (.0), 2.85 - j * .38, 1.0 - (.4 if j == 3 else 0), .1, .13, 'ffb35c' if j == 0 else 'cfe3dc', .05) for j in range(4)]
for x, y, z, s, c in ((-3.0, .3, 3.1, .85, 'ffffff'), (3.0, .4, 3.9, .95, 'ffc83a'), (.7, .6, 4.6, .6, 'ffffff')): e = grp((x, y, z), (0, 0, 0), s, g); ball(e, 0, 0, .35, .62, c, (1.2, .5, .85)); cyl(e, -.3, 0, -.32, .02, .45, c, .2, .01); [ball(e, -.3 + j * .3, -.31, .36, .08, '2f8f86') for j in range(3)]
sunny(grp((-1.7, -1.9, .02), (0, 0, .15), .95, g)); puppy(grp((1.6, -2.2, .02), (0, 0, -.2), .85, g)); around(g, 'ffffff', 4)
# 5 Lab: a small moon with an observatory, at night
calm('5b78f0', 'ff9f6b', 'dfe6ff', '1a2350'); g = spot(4); top(g, 4.0, 'c3cdf5', 9, 0); ball(g, 0, 0, -.35, 3.95, 'aab6ea', (1, 1, .92), wob=.10); [cyl(g, 3.9 * math.sin(a_) * math.cos(b_), -3.9 * math.cos(a_) * math.cos(b_), -.35 + 3.6 * math.sin(b_) - .1, r_, .16, '8f9cd8', bev=.05, rot=(pi / 2 + b_, 0, a_)) for a_, b_, r_ in ((-.55, -.45, .62), (.35, -.62, .48), (.75, -.28, .36), (-.1, -.95, .40), (-1.0, -.75, .4))]
for x, y, r_ in ((-2.5, -1.4, .75), (2.6, -.6, .6), (.6, -2.8, .5), (-2.6, 1.0, .5)): tube(g, [(x + r_ * math.cos(t), y + r_ * math.sin(t) * .9, .03) for t in (0, .8, 1.6, 2.4, 3.2, 4.0, 4.8, 5.6)], .13, 'd6defc', True); cyl(g, x, y, -.02, r_ * .95, .06, '9fadE4'.lower(), bev=.01)
tier(g, .2, 1.0, .7, 2.2, .8, 'd6defc', '93a2dd', 8); land('lab', grp((.2, .8, .7), (0, 0, .1), 1.45, g)); e = grp((3.1, .9, 4.4), (0, .35, 0), 1, g); ball(e, 0, 0, 0, .62, 'ffc83a'); tube(e, [(1.05 * math.cos(t), 1.05 * math.sin(t) * .6, 0) for t in [pi * i / 6 for i in range(12)]], .06, 'ffffff', True)
[ball(g, x, y, z, .09, 'fff1b8', emit=2) for x, y, z in ((-3.6, 1, 3.4), (-1.9, 1.5, 4.9), (1.2, 2, 5.4), (-4.6, 2, 5.3), (4.6, 1.5, 2.7))]; sunny(grp((-1.0, -1.7, .02), (0, 0, .1), .9, g)); puppy(grp((1.7, -1.9, .02), (0, 0, -.2), .85, g)); around(g, 'c9d3ff', 5)
light('SUN', (-9, -9, 9), (0, 0, 0), 4, 'ffe3bd', .09); SUN = D.lights[-1] if D.lights[-1].type == 'SUN' else next(l for l in D.lights if l.type == 'SUN'); light('AREA', (10, 6, 7), (0, 0, 0), 1500, 'ffd0e0', 5); cam((0, -25, 5.2), (0, 0, .35), 41)
for m_ in D.materials:
    if m_.use_nodes and m_.node_tree:
        q = m_.node_tree; u = next((n for n in q.nodes if n.type == 'OUTPUT_MATERIAL' and n.inputs[0].links), None)
        if u: k_ = q.nodes.new('ShaderNodeGroup'); k_.node_tree = HZ; src = u.inputs[0].links[0].from_socket; q.links.new(src, k_.inputs[0]); q.links.new(k_.outputs[0], u.inputs[0])
S.view_settings.exposure = .08; turn(AT)
if FILM:
    a_, b_, n_, F = FILM.split(','); n_ = int(n_); rr = S.render; rr.engine = 'CYCLES'; S.cycles.samples = SPP; S.cycles.use_denoising = True; S.cycles.max_bounces = 4; rr.use_persistent_data = True; p_ = C.preferences.addons['cycles'].preferences; p_.compute_device_type = 'METAL'; p_.get_devices(); [setattr(d, 'use', d.type != 'CPU') for d in p_.devices]; S.cycles.device = 'GPU'; S.view_settings.view_transform = 'Khronos PBR Neutral'; rr.resolution_x = W; rr.resolution_y = round(W * .625); rr.image_settings.file_format = 'JPEG'; rr.image_settings.quality = 92
    for i in range(n_): t = i / (n_ - 1); turn(float(a_) + (float(b_) - float(a_)) * t); rr.filepath = f'{F}/{i:03d}.jpg'; bpy.ops.render.render(write_still=True)
    sys.exit()
