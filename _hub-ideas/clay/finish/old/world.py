# The Portfolio world in the clean finish: big plain shapes, soft rounded edges, one warm sun, clear soft shadows, room to breathe.
# Blender -b --factory-startup -P world.py -- still <out.png> <width> <samples>     a picture to judge
# Blender -b --factory-startup -P world.py -- bake <outdir> <texture size> <samples>  w0.glb + w0.png for the page
# Part names, pivots and the waterfall's path match what the page expects. Shapes are our own.
import bpy, bmesh, math, random, sys, time
from math import pi, cos, sin
from mathutils import Matrix, Vector
MODE, OUT, W, SPP = sys.argv[sys.argv.index('--') + 1:][:4]; W, SPP = int(W), int(SPP)
bpy.ops.wm.read_factory_settings(use_empty=True); D, C = bpy.data, bpy.context; S = C.scene; Q = random.Random(4)
P = dict(mount='a7a9dc', mountB='9496cf', wall='f3dcc6', wallB='e6c4ae', rim='dcae9c', deep='bd93a6', deepB='a583ab', deepC='8f78ac', lime='a9d65c', limeB='bfe06f', green='74c07a', greenD='4fa777', rock='f4eef0', rockB='e6deea', rockC='d6cce2', path='f3cfb0', wood='b9735a', woodD='8f5348', cream='fff1e0', white='faf5fb', blue='6a9df0', blueD='4a78d8', navy='2f3768', coral='f5836a', coralD='e2664f', yellow='ffc95c', orange='f7a14e', mint='7fdcc0', water='7fcbf5', pink='f7b3b8', glass='ffd98c', trunk='a8705c', violet='9a86ea', grey='c9c6dc')
lin = lambda v: v / 12.92 if v <= .04045 else ((v + .055) / 1.055) ** 2.4
rgb = lambda h: [lin(int(h[i:i + 2], 16) / 255) for i in (0, 2, 4)]
M = {}
def mat(c, emit=0):
    k = (c, emit)
    if k not in M:
        m = M[k] = D.materials.new(f'{c}{emit}'); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']; col = (*rgb(P.get(c, c)), 1)
        b.inputs['Base Color'].default_value = col; b.inputs['Roughness'].default_value = .62; b.inputs['Specular IOR Level'].default_value = .3
        if emit: b.inputs['Emission Color'].default_value = col; b.inputs['Emission Strength'].default_value = emit
    return M[k]
root = D.objects.new('root', None); S.collection.objects.link(root)
def grp(x=0, y=0, z=0, s=1, rz=0, up=None, part=None, rx=0):
    e = D.objects.new(part or 'g', None); S.collection.objects.link(e); e.parent = up or root; e.location = (x, y, z); e.scale = (s,) * 3; e.rotation_euler = (rx, 0, rz)
    if part: e['part'] = part
    return e
def obj(g, verts, faces, c, bev=.05, seg=3, smooth=True, emit=0, loc=(0, 0, 0), rot=(0, 0, 0), ang=.5):
    me = D.meshes.new('m'); me.from_pydata(verts, [], faces); bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(me); bm.free()
    o = D.objects.new('o', me); S.collection.objects.link(o); o.parent = g; o.location = loc; o.rotation_euler = rot; me.materials.append(mat(c, emit))
    if smooth: me.polygons.foreach_set('use_smooth', [True] * len(me.polygons))
    if bev: b = o.modifiers.new('b', 'BEVEL'); b.width = bev; b.segments = seg; b.limit_method = 'ANGLE'; b.angle_limit = ang; b.harden_normals = True
    return o
def rings(rs):   # stacked outlines -> closed solid
    n = len(rs[0]); v = [p for r in rs for p in r]; f = [(i * n + k, i * n + (k + 1) % n, (i + 1) * n + (k + 1) % n, (i + 1) * n + k) for i in range(len(rs) - 1) for k in range(n)]
    return v, f + [tuple(range(n))[::-1], tuple(range(len(v) - n, len(v)))]
def box(g, x, y, z, w, d, h, c, bev=.05, rot=(0, 0, 0), emit=0, top=1): # z = underside
    r = lambda k, z_: [(a * w / 2 * k, b * d / 2 * k, z_) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))]; return obj(g, *rings([r(1, 0), r(top, h)]), c, bev, emit=emit, loc=(x, y, z), rot=rot)
def cyl(g, x, y, z, r, h, c, r2=None, bev=.05, rot=(0, 0, 0), n=40, emit=0):
    r2 = r if r2 is None else r2; q = lambda R, z_: [(R * cos(2 * pi * k / n), R * sin(2 * pi * k / n), z_) for k in range(n)]; return obj(g, *rings([q(r, 0), q(max(r2, .002), h)]), c, bev, emit=emit, loc=(x, y, z), rot=rot)
def ball(g, x, y, z, r, c, s=(1, 1, 1), emit=0, rot=(0, 0, 0)):
    bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=32, v_segments=18, radius=r); me = D.meshes.new('b'); bm.to_mesh(me); bm.free(); me.polygons.foreach_set('use_smooth', [True] * len(me.polygons)); me.materials.append(mat(c, emit)); o = D.objects.new('o', me); S.collection.objects.link(o); o.parent = g; o.location = (x, y, z); o.scale = s; o.rotation_euler = rot; return o
def prof(g, pts, d, c, x=0, y=0, z=0, bev=.05, rot=(0, 0, 0), emit=0, ang=.5): # outline in x/z pushed along y
    return obj(g, *rings([[(a, -d / 2, b) for a, b in pts], [(a, d / 2, b) for a, b in pts]]), c, bev, emit=emit, loc=(x, y, z), rot=rot, ang=ang)
def tube(g, pts, r, c, emit=0):
    cu = D.curves.new('t', 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = r; cu.bevel_resolution = 4; cu.resolution_u = 8; cu.use_fill_caps = True; s = cu.splines.new('BEZIER'); s.bezier_points.add(len(pts) - 1)
    for b, p in zip(s.bezier_points, pts): b.co = p; b.handle_left_type = b.handle_right_type = 'AUTO'
    cu.materials.append(mat(c, emit)); o = D.objects.new('t', cu); S.collection.objects.link(o); o.parent = g; return o
# ---------- land ----------
def outline(r, n, seed, j=.07, turn=0): q = random.Random(seed); return [(r * (1 + q.uniform(-j, j)) * cos(2 * pi * (k + q.uniform(-.16, .16)) / n + turn), r * (1 + q.uniform(-j, j)) * sin(2 * pi * (k + q.uniform(-.16, .16)) / n + turn)) for k in range(n)]
def slab(g, x, y, z0, z1, ol, c, k=1.0, bev=.09): return obj(g, *rings([[(a * k, b * k, z0) for a, b in ol], [(a, b, z1) for a, b in ol]]), c, bev, loc=(x, y, 0), ang=.35)
def land(g, x, y, z, r, h, n, seed, top, side, j=.05):
    ol = outline(r, n, seed, j); slab(g, x, y, z - .20, z, ol, top, .995, .08); slab(g, x, y, z - h - .1, z - .16, [(a * .965, b * .965) for a, b in ol], side, .97, .07); return ol
g = root
ol = land(g, 0, -.15, 0, 4.85, 1.0, 14, 11, 'green', 'rim', .035)
for z0, z1, r0, r1, t, c, n, sd in ((-2.15, -.9, 3.35, 4.25, .2, 'deep', 11, 3), (-3.35, -2.0, 1.95, 3.0, .5, 'deepB', 9, 5), (-4.55, -3.2, .55, 1.75, .1, 'deepC', 7, 8)): slab(g, 0, -.1, z0, z1, outline(r1, n, sd, .07, t), c, r0 / r1, .10)
for a, r, z0, z1, w in ((-.72, 3.15, -2.75, -.95, 1.25), (-2.55, 3.1, -3.0, -.95, 1.35), (-1.72, 2.55, -3.75, -1.6, 1.15), (-1.15, 3.35, -1.9, -.95, 1.0), (-2.05, 3.45, -1.75, -.95, .9), (-.15, 3.2, -2.1, -.95, 1.2), (-3.05, 3.2, -2.0, -.95, 1.1)):
    q = outline(w, 6, int(a * 9), .12); d = (-.45 * cos(a), -.45 * sin(a)); obj(g, *rings([[(p * .30 + d[0] * 1.5, u * .30 + d[1] * 1.5, z0) for p, u in q], [(p * .74 + d[0] * .6, u * .74 + d[1] * .6, z0 * .55 + z1 * .45) for p, u in q], [(p, u, z1) for p, u in q]]), 'deepB' if z0 < -2.5 else 'deep', .08, loc=(r * cos(a), r * sin(a), 0), ang=.25)
T1 = land(g, 0, 1.0, 1.35, 3.12, 1.4, 11, 21, 'lime', 'wall'); T2 = land(g, 0, 1.75, 2.65, 1.75, 1.35, 9, 33, 'limeB', 'wall')
def peak(x, y, r, h, sd): # one clean mountain: big faces, off-centre top, snow that follows the slope
    a = outline(r, 6, sd, .10); dx = .22 * r; lv = lambda k, z, m=1.0: [(p * k * m + dx * (1 - k), q * k * m, z) for p, q in a]
    obj(g, *rings([lv(1, 0), lv(.66, h * .40), lv(.05, h * .98)]), 'mount', .07, loc=(x, y, -.1), ang=.2)
    top = [lv(.31, h * .72, 1.16), lv(.05, h * 1.01, 1.9)]; top[0] = [(p, q, z + (.16 if k % 2 else -.20) * r) for k, (p, q, z) in enumerate(top[0])]; obj(g, *rings(top), 'white', .06, loc=(x, y, -.1), ang=.2)
peak(-2.95, 2.5, 2.15, 4.5, 5); peak(3.15, 2.6, 1.85, 3.5, 9)
LEDGE = ((-3.30, 1.30, 1.45, .40, .8, .3, 1), (3.62, 1.72, 1.35, .34, .7, -.3, 4))
for x, y, z, w_, h_, a, sd in LEDGE: slab(g, x, y, z - h_, z, outline(w_, 7, sd, .12, a), 'mountB', .35, .06); slab(g, x, y, z - .05, z + .04, outline(w_ * .92, 7, sd, .12, a), 'green', 1, .03)
def ribbon(pts, w, z, c, th=.035): # a soft flat path
    v = [Vector(p) for p in pts]; s = []
    for i in range(len(v) - 1):
        a, b, c_, d = v[max(0, i - 1)], v[i], v[i + 1], v[min(len(v) - 1, i + 2)]
        for t in [q / 8 for q in range(8)]: s.append(.5 * (2 * b + (c_ - a) * t + (2 * a - 5 * b + 4 * c_ - d) * t * t + (3 * b - a - 3 * c_ + d) * t ** 3))
    s.append(v[-1]); L, R = [], []
    for i, p in enumerate(s): t = (s[min(i + 1, len(s) - 1)] - s[max(i - 1, 0)]).normalized(); n = Vector((-t.y, t.x)) * w / 2; L.append(p + n); R.append(p - n)
    vs = [(p.x, p.y, z + th) for q in zip(L, R) for p in q] + [(p.x, p.y, z - .05) for q in zip(L, R) for p in q]; m = len(L) * 2; f = [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(len(L) - 1)] + [(2 * i, 2 * i + 2, m + 2 * i + 2, m + 2 * i) for i in range(len(L) - 1)] + [(2 * i + 1, m + 2 * i + 1, m + 2 * i + 3, 2 * i + 3) for i in range(len(L) - 1)] + [(0, m, m + 1, 1), (m - 2, m - 1, 2 * m - 1, 2 * m - 2)]
    obj(g, vs, f, c, .02, 2)
ribbon([(-.2, -4.75), (-.05, -3.9), (-.35, -3.0), (-.95, -2.35)], .62, 0, 'path'); ribbon([(-.2, -3.55), (.5, -3.75), (1.25, -3.62), (2.2, -3.4)], .46, 0, 'path')
[(cyl(g, -1.0 + a * .50 - k * .055, -2.36 + k * .20 + a * .11, .1, .035, .52 + k * .222, 'wood', bev=.01, n=12), ball(g, -1.0 + a * .50 - k * .055, -2.36 + k * .20 + a * .11, .64 + k * .222, .055, 'yellow')) for a, ks in ((-1, (0, 2, 4)), (1, (0, 2))) for k in ks]
[tube(g, [(-1.0 + a * .50 - k * .055, -2.36 + k * .20 + a * .11, .50 + k * .222) for k in ks], .026, 'wood') for a, ks in ((-1, (0, 2, 4)), (1, (0, 2)))]
for k in range(6): box(g, -1.0 - k * .06, -2.34 + k * .20, -.05, .92, .30, .27 + k * .222, 'rock' if k % 2 else 'white', .04, rot=(0, 0, .22))
cyl(g, 2.28, .42, 1.30, .50, .08, 'water', bev=.03); cyl(g, 2.28, .42, 1.28, .60, .08, 'white', bev=.03)
for x, y, r, sd, z, c in ((-2.4, -3.75, .75, 2, 0, 'lime'), (3.45, -2.55, .50, 6, 0, 'lime'), (-3.9, -.1, .55, 9, 0, 'lime'), (.6, -4.2, .5, 4, 0, 'lime'), (-1.25, -.95, .42, 7, 1.35, 'limeB'), (1.2, -1.2, .5, 3, 1.35, 'limeB')): slab(g, x, y, z - .03, z + .018, outline(r, 12, sd, .13), c, 1, .012)   # lighter patches of grass
for k, (x, y, r) in enumerate(((-.16, -4.45, .19), (-.02, -4.02, .21), (-.12, -3.58, .20), (-.38, -3.14, .20), (-.70, -2.72, .19), (.55, -3.74, .16), (.98, -3.68, .17), (1.42, -3.58, .16), (1.86, -3.48, .16))): slab(g, x, y, 0, .065, outline(r, 7, k, .1), 'white' if k % 2 else 'rock', .96, .02)
def edge(ol, a):   # how far the outline is from its middle in this direction, and which way that side faces
    d = Vector((cos(a), sin(a)))
    for i in range(len(ol)):
        p, q_ = Vector(ol[i]), Vector(ol[(i + 1) % len(ol)]); e = q_ - p; k = d.x * e.y - d.y * e.x
        if abs(k) < 1e-6: continue
        t = (p.x * e.y - p.y * e.x) / k; u = (p.x * d.y - p.y * d.x) / k
        if t > 0 and -1e-6 <= u <= 1 + 1e-6: return t, math.atan2(-e.x, e.y)
    return Vector(ol[0]).length, a
def blocks(cx, cy, ol, z, a0, a1, n, sd, k=.96, cs=('wallB', 'white', 'path')):   # a few cut stones showing in the wall
    q = random.Random(sd)
    for i in range(n): a = a0 + (a1 - a0) * (i + q.uniform(.15, .85)) / n; r, face = edge(ol, a); w_ = q.uniform(.24, .46); box(g, cx + r * k * cos(a), cy + r * k * sin(a), z + q.uniform(-.35, .32), w_, .13, q.uniform(.13, .22), q.choice(cs), .035, (0, 0, face + pi / 2))
blocks(0, 1.0, T1, .72, -2.75, -2.05, 4, 1, .955); blocks(0, 1.0, T1, .72, -1.55, -.35, 6, 2, .955); blocks(0, 1.75, T2, 2.0, -2.6, -.5, 6, 3, .95); blocks(0, -.15, ol, -.55, -2.9, -.25, 13, 4, .955, ('wallB', 'deep', 'path'))
def ivy(cx, cy, ol, z, a, n, sd):   # leaves hanging over an edge
    q = random.Random(sd)
    for i in range(n): t = i / max(1, n - 1); b = a + q.uniform(-.03, .03); r = edge(ol, b)[0] * (1.0 if t < .25 else .985); ball(g, cx + r * cos(b), cy + r * sin(b), z - t * n * .085, .105 - .05 * t, q.choice(('greenD', 'green', 'green')), (1, .8, .9))
for a, n, sd in ((-1.02, 7, 1), (-.92, 5, 2), (-2.22, 6, 3), (-2.42, 4, 4)): ivy(0, 1.0, T1, 1.32, a, n, sd)
for a, n, sd in ((-1.15, 6, 5), (-2.0, 5, 6)): ivy(0, 1.75, T2, 2.62, a, n, sd)
for a, n, sd in ((-2.12, 8, 7), (-2.02, 5, 8), (-1.22, 7, 9), (-.72, 6, 10), (-1.12, 4, 12)): ivy(0, -.15, ol, -.05, a, n, sd)
for x, y, z, s_, sd in ((-3.7, -1.2, -3.2, .34, 1), (3.5, -1.0, -3.0, .30, 2), (-2.5, -1.6, -4.1, .22, 3), (2.4, -1.4, -3.9, .20, 4)): q = outline(s_, 6, sd, .14); obj(g, *rings([[(a * .25, b * .25, -s_ * 1.1) for a, b in q], [(a, b, 0) for a, b in q], [(a * .72, b * .72, s_ * .45) for a, b in q]]), 'deepB', .035, loc=(x, y, z), ang=.25)   # loose rocks drifting under it
for a in range(9): t = 2 * pi * a / 9; ball(g, 2.28 + .56 * cos(t), .42 + .56 * sin(t), 1.38, .09, 'white' if a % 2 else 'rockB', (1.2, 1, .7))
for x, y, z, s_ in ((-2.35, 1.55, 1.35, .55), (-3.55, 1.35, 0, .75), (2.6, 1.7, 1.35, .5), (3.75, 1.55, 0, .6)): pass
def flower(x, y, z, c, s=1.0):
    cyl(g, x, y, z - .02, .012, .17 * s, 'greenD', bev=0, n=8); [ball(g, x + .052 * s * cos(t), y - .01, z + .19 * s + .052 * s * sin(t), .036 * s, c, (1, .55, 1)) for t in [2 * pi * k / 5 + .3 for k in range(5)]]; ball(g, x, y - .03, z + .19 * s, .030 * s, 'yellow' if c != 'yellow' else 'coral')
for x, y, z, c in ((-2.75, -3.62, 0, 'white'), (-2.58, -3.80, 0, 'pink'), (-2.25, -3.95, 0, 'white'), (-1.3, -4.15, 0, 'yellow'), (-1.12, -4.25, 0, 'pink'), (2.05, -3.88, 0, 'pink'), (2.25, -3.78, 0, 'white'), (3.66, -2.62, 0, 'yellow'), (3.84, -2.45, 0, 'white'), (-4.35, -.85, 0, 'pink'), (-2.65, -.45, 1.35, 'white'), (-1.45, -1.15, 1.35, 'pink'), (.85, -1.45, 1.35, 'white'), (.72, -1.52, 1.35, 'yellow'), (.95, .6, 2.65, 'pink'), (-.75, .45, 2.65, 'white')): flower(x, y, z, c)
# ---------- plants: smooth, few ----------
def tree(x, y, z, s, part=None, c='greenD', c2='green', c3='lime', fruit=None):
    e = grp(x, y, z, s, 0, None, part); cyl(e, 0, 0, -.05, .10, .62, 'trunk', .065, .02); tube(e, [(0, 0, .38), (.14, -.04, .52), (.24, -.08, .66)], .032, 'trunk'); tube(e, [(0, 0, .30), (-.13, -.03, .46), (-.22, -.06, .62)], .030, 'trunk'); [box(e, .09 * cos(a), .09 * sin(a), -.03, .12, .06, .07, 'trunk', .02, (0, 0, a)) for a in (-2.6, -1.4, -.3)]
    ball(e, 0, .03, .98, .44, c)
    for a, b, h, r_, k in ((-.36, -.06, .84, .25, c), (.36, -.04, .86, .25, c), (-.20, -.28, .92, .24, c2), (.18, -.30, .84, .24, c2), (-.02, -.20, 1.18, .27, c2), (.30, -.10, 1.12, .22, c2), (-.31, -.04, 1.14, .22, c2), (.08, -.10, 1.38, .19, c3), (-.13, -.30, 1.12, .13, c3), (.30, -.27, 1.00, .12, c3)): ball(e, a, b, h, r_, k)
    if fruit: [ball(e, a, b, h, .055, fruit) for a, b, h in ((-.30, -.32, .80), (.05, -.50, .96), (.36, -.32, .84), (-.10, -.46, 1.20), (.22, -.36, 1.24))]
def pine(x, y, z, s, part=None):
    e = grp(x, y, z, s, .3, None, part); cyl(e, 0, 0, -.05, .08, .35, 'trunk', bev=.02)
    for k in range(4): cyl(e, 0, 0, .20 + k * .27, .47 - k * .095, .46, ('greenD', 'greenD', 'green', 'green')[k], .10 - k * .028, .045, n=9, rot=(0, 0, k * .35)); cyl(e, 0, 0, .185 + k * .27, .49 - k * .095, .05, 'green' if k < 2 else 'lime', .47 - k * .095, .02, n=9, rot=(0, 0, k * .35))
def bush(x, y, z, s, c='greenD', fl=None):
    [ball(g, x + a * s, y + b * s, z + h * s, r_ * s, k, (1, 1, .85)) for a, b, h, r_, k in ((0, 0, .15, .27, c), (.27, -.08, .09, .19, 'green'), (-.24, -.07, .08, .17, 'green'), (.10, -.18, .10, .15, 'lime'), (-.07, -.05, .33, .14, 'green'))]
    if fl: [ball(g, x + a * s, y + b * s, z + h * s, .045 * s, fl) for a, b, h in ((-.10, -.24, .20), (.16, -.31, .17), (.30, -.24, .18), (.02, -.16, .40))]
tree(-4.05, .45, 0, 1.15, 'tree1', fruit='coral'); tree(4.1, .55, 0, 1.05, 'tree2', 'orange', 'yellow', 'yellow', 'coral'); pine(-1.25, 1.35, 2.65, .72, 'tree3'); pine(1.25, 1.35, 2.65, .72, 'tree4')
[pine(x, y, z + .03, .62) for x, y, z, *_ in LEDGE]; bush(-3.0, .05, 1.35, .9, 'green'); bush(3.95, -.75, 0, .8, 'orange'); bush(.35, -4.35, 0, .8, fl='pink'); bush(-3.75, -2.45, 0, .95, fl='white')
e = grp(3.32, -2.98, 0, .74, -.15); cyl(e, 0, 0, -.02, .045, .95, 'woodD', bev=.01, n=14); [prof(e, [(-.30 * d, 0), (.22 * d, 0), (.36 * d, .10), (.22 * d, .20), (-.30 * d, .20)], .06, c, y=-.05, z=z, bev=.02) for z, d, c in ((.66, 1, 'yellow'), (.40, -1, 'mint'))]; ball(e, 0, 0, .96, .06, 'coral')
e = grp(-3.0, -3.05, 0); [box(e, .11 * cos(a), .11 * sin(a), .86, .025, .025, .24, 'woodD', 0) for a in (.6, 2.2, 3.8, 5.4)]; ball(e, 0, 0, 1.21, .045, 'yellow'); cyl(e, 0, 0, .42, .062, .05, 'yellow', bev=.01); cyl(e, 0, 0, -.02, .13, .10, 'woodD', bev=.03); cyl(e, 0, 0, 0, .045, .86, 'woodD', bev=.01); ball(e, 0, 0, .98, .15, 'glass', emit=.7); cyl(e, 0, 0, 1.08, .17, .10, 'woodD', .04, .02)
# ---------- the seven ----------
def put(part, x, y, z, s, rz=0): return grp(x, y, z, s, rz, None, part)
def win(e, x, y, z, w=.34, h=.40, c='white'): box(e, x, y, z, w + .14, .10, h + .14, c, .03); box(e, x, y - .035, z + .07, w, .08, h, 'glass', .015, emit=.55); box(e, x, y - .07, z + .07, .045, .05, h, c, .01); box(e, x, y - .07, z + .05 + h / 2, w, .05, .045, c, .01)
def gable(e, w, d, z, h, c, th=.17): prof(e, [(-w / 2, 0), (0, h), (w / 2, 0), (w / 2 + .02, th * .9), (0, h + th * 1.25), (-w / 2 - .02, th * .9)], d, c, z=z, bev=.055)
e = put('console', 0, 1.7, 2.65, .64)   # operator console: one big calm screen
box(e, 0, .1, -.05, 2.5, 1.0, .30, 'white', .07); box(e, 0, .1, .22, 2.75, .52, 3.35, 'blue', .20); box(e, 0, -.15, .47, 2.35, .12, 2.85, 'navy', .13)
for x, z, w_, c in ((-.30, 2.62, 1.35, 'white'), (.34, 2.02, 1.25, 'mint'), (-.40, 1.42, 1.15, 'white'), (.30, .82, 1.35, 'yellow')): box(e, x, -.23, z, w_, .10, .36, c, .15, emit=.12)
cyl(e, 0, .1, 3.55, .06, .34, 'white', bev=.01); ball(e, 0, .1, 4.0, .19, 'coral')
box(e, 0, -.215, 3.03, 2.15, .04, .20, 'blueD', .02); [ball(e, -.95 + k * .16, -.25, 3.13, .05, c, (1, .5, 1)) for k, c in enumerate(('coral', 'yellow', 'mint'))]; box(e, .62, -.24, 3.09, .60, .03, .07, 'white', .015)
for x, z, w_, c, t_ in ((-.30, 2.62, 1.35, 'coral', 'grey'), (.34, 2.02, 1.25, 'cream', 'greenD'), (-.40, 1.42, 1.15, 'yellow', 'grey'), (.30, .82, 1.35, 'coral', 'orange')): d_ = -1 if x < 0 else 1; ball(e, x + d_ * (w_ / 2 - .17), -.30, z + .18, .095, c, (1, .5, 1)); [box(e, x - d_ * .10 - d_ * q * .06, -.30, z + .21 - q * .13, (w_ - .62) * (1 - q * .28), .03, .05, t_, .012) for q in (0, 1)]
[ball(e, a * 1.28, -.18, z, .045, 'white', (1, .5, 1)) for a in (-1, 1) for z in (.36, 3.44)]; [box(e, a * 1.40, .1, .8 + k * .16, .06, .30, .07, 'blueD', .02) for a in (-1, 1) for k in range(5)]; cyl(e, 0, .1, 3.53, .16, .08, 'blueD', bev=.02); tube(e, [(-.32, .1, 3.72), (0, .1, 3.60), (.32, .1, 3.72)], .02, 'white')
box(e, 0, -.62, .02, 1.75, .46, .16, 'white', .05, (.10, 0, 0)); [box(e, -.64 + k * .214, -.72 + r_ * .17, .165 + r_ * .017, .165, .12, .05, 'coral' if (k, r_) == (6, 0) else 'yellow' if (k, r_) == (0, 1) else 'blue', .02, (.10, 0, 0)) for k in range(7) for r_ in (0, 1)]
e = put('zobot', -1.95, .1, 1.35, .50, .10)   # chatbot
box(e, 0, 0, -.03, 1.9, 1.15, .28, 'wood', .07); box(e, 0, 0, .25, 1.55, 1.05, 1.35, 'coral', .26); box(e, 0, -.50, .52, 1.18, .14, .80, 'navy', .16); [ball(e, a * .27, -.58, .97, .115, 'mint', (1, .5, 1.15), emit=.9) for a in (-1, 1)]; tube(e, [(-.17, -.59, .74), (0, -.60, .67), (.17, -.59, .74)], .035, 'mint', .9); [cyl(e, a * .76, 0, .92, .22, .16, 'yellow', bev=.05, rot=(0, a * pi / 2, 0)) for a in (-1, 1)]; cyl(e, 0, 0, 1.58, .05, .36, 'cream', bev=.01); ball(e, 0, 0, 2.05, .17, 'yellow')
[box(e, -.72 + k * .36, -.585, .0, .02, .02, .22, 'woodD', 0) for k in range(5)]; cyl(e, 0, 0, 1.57, .17, .08, 'coralD', bev=.02); [ball(e, a * .62, -.50, z, .045, 'cream', (1, .5, 1)) for a in (-1, 1) for z in (.42, 1.44)]; [ball(e, a * .45, -.585, .78, .055, 'pink', (1, .4, .8)) for a in (-1, 1)]; [box(e, -.16 + k * .16, -.525, .335, .09, .05, .09, c, .025) for k, c in enumerate(('yellow', 'mint', 'blue'))]
[(cyl(e, a * .90, 0, .92, .13, .06, 'orange', bev=.02, rot=(0, a * pi / 2, 0)), tube(e, [(a * .84, -.05, .72), (a * 1.0, -.08, .45), (a * .86, -.10, .26)], .035, 'grey')) for a in (-1, 1)]
v = grp(.92, -.1, 1.72, 1, 0, e); box(v, 0, 0, 0, .74, .16, .46, 'white', .13); prof(v, [(-.22, .06), (-.02, .06), (-.26, -.13)], .13, 'white', bev=.02); [ball(v, -.19 + k * .19, -.09, .24, .055, 'blue', (1, .5, 1)) for k in range(3)]
e = put('dsys', .10, -.95, 1.35, .48)   # design system: blocks that fit
box(e, -.56, 0, 0, 1.0, .95, .98, 'coral', .10); box(e, .56, 0, 0, 1.0, .95, .98, 'blue', .10); cyl(e, -.56, -.44, .49, .24, .10, 'cream', bev=.03, rot=(pi / 2, 0, 0)); box(e, .56, -.50, .28, .42, .10, .42, 'cream', .05); cyl(e, .56, 0, .98, .44, .84, 'yellow', bev=.09); cyl(e, -.56, 0, .98, .58, 1.02, 'violet', .05, .06); ball(e, .56, 0, 2.12, .34, 'mint')
cyl(e, -.56, 0, 1.02, .60, .07, 'cream', .575, .02); cyl(e, -.56, 0, 1.42, .375, .06, 'cream', .345, .015); [cyl(e, .56, 0, z, .452, .055, 'cream', bev=.015) for z in (1.12, 1.62)]; [ball(e, .56 + .34 * sin(t) * cos(p_), -.34 * cos(t) * cos(p_), 2.12 + .34 * sin(p_), .055, 'cream') for t, p_ in ((-.5, .35), (.4, .1), (0, .8), (.75, .7), (-.75, -.2))]
[ball(e, x + a * .38, -.475, z, .038, 'cream', (1, .5, 1)) for x in (-.56, .56) for a in (-1, 1) for z in (.11, .87)]; cyl(e, -.56, -.51, .49, .12, .07, 'yellow', bev=.02, rot=(pi / 2, 0, 0)); box(e, .56, -.56, .40, .18, .06, .18, 'coral', .03, (0, .78, 0))
v = grp(1.42, -.18, 0, 1, -.2, e); prof(v, [(-.34, 0), (-.34, .42), (0, .72), (.34, .42), (.34, 0), (.15, 0), (.15, .24), (0, .36), (-.15, .24), (-.15, 0)], .42, 'pink', bev=.05); v = grp(-1.40, -.22, 0, 1, .25, e); box(v, 0, 0, 0, .46, .42, .22, 'mint', .06); box(v, .02, 0, .22, .30, .28, .20, 'yellow', .05)
e = put('reports', 1.75, -.35, 1.35, .50, -.08)   # reports: a street of bars
box(e, 0, 0, -.03, 2.5, .95, .24, 'white', .06)
for k, (h, c) in enumerate(((.85, 'yellow'), (1.45, 'coral'), (1.15, 'mint'), (2.15, 'blue'))): x = -.90 + k * .60; box(e, x, 0, .20, .48, .62, h, c, .08); [box(e, x, -.31, .20 + h - .40 - q * .42, .20, .06, .22, 'cream', .03, emit=.25) for q in range(int(h / .5))]
tube(e, [(-.90, -.02, 1.35), (-.30, -.02, 1.95), (.30, -.02, 1.65), (.90, -.02, 2.65)], .045, 'white'); [ball(e, x, -.02, z, .10, 'white') for x, z in ((-.90, 1.35), (-.30, 1.95), (.30, 1.65), (.90, 2.65))]
for k, (h, c) in enumerate(((.85, 'orange'), (1.45, 'coralD'), (1.15, 'green'), (2.15, 'blueD'))): x = -.90 + k * .60; box(e, x, 0, .18 + h, .54, .68, .08, c, .03); [box(e, x, -.325, .165 + h - .40 - q * .42, .25, .05, .035, 'white', .01) for q in range(int(h / .5))]; box(e, x, -.33, .20, .15, .05, .20, c, .02)
[ball(e, x, -.10, z, .055, c, (1, .6, 1)) for x, z, c in ((-.90, 1.35, 'coral'), (-.30, 1.95, 'mint'), (.30, 1.65, 'yellow'), (.90, 2.65, 'coral'))]; [box(e, -1.12 + k * .28, -.485, .03, .02 if k % 2 else .035, .03, .13, 'grey', 0) for k in range(9)]
v = grp(-1.62, -.30, 0, 1, .15, e, rx=-.28); cyl(v, 0, 0, .36, .34, .10, 'white', bev=.03, rot=(pi / 2, 0, 0)); [prof(v, [(0, 0)] + [(.27 * sin(a0 + (a1 - a0) * q / 8), .27 * cos(a0 + (a1 - a0) * q / 8)) for q in range(9)], .07, c, y=-.10, z=.36, bev=.012) for a0, a1, c in ((.04, 2.6, 'blue'), (2.68, 4.5, 'coral'), (4.58, 6.24, 'yellow'))]
e = put('outbound', -3.45, -1.05, 0, .60, .18)   # outbound: a post house
box(e, 0, 0, -.05, 1.9, 1.5, .22, 'white', .05); box(e, 0, 0, .15, 1.55, 1.2, 1.12, 'cream', .06); [box(e, 0, -.605, .38 + k * .2, 1.50, .02, .02, 'path', 0) for k in range(5)]; prof(e, [(-.76, 0), (0, .80), (.76, 0)], 1.12, 'cream', z=1.22, bev=.03); gable(e, 2.05, 1.55, 1.12, .95, 'coral'); box(e, -.32, -.60, .17, .46, .10, .80, 'wood', .06); ball(e, -.18, -.68, .56, .04, 'yellow'); win(e, .36, -.60, .42)
v = grp(0, -.86, 1.30, 1, 0, e, rx=-.12); box(v, 0, 0, 0, .86, .13, .58, 'white', .06); tube(v, [(-.36, -.08, .50), (-.02, -.09, .24), (.02, -.09, .24), (.36, -.08, .50)], .028, 'coral')
ball(v, 0, -.10, .23, .075, 'coral', (1, .5, 1))
for a in (-1, 1):   # roof boards, one row over the other
    for k in range(4): t_ = (k + .55) / 4; box(e, a * (1.03 * (1 - t_)) , 0, 1.255 + .97 * t_, .33, 1.66, .055, 'coral' if k % 2 else 'coralD', .022, (0, a * .745, 0))
box(e, 0, 0, 2.21, .20, 1.70, .11, 'cream', .04); box(e, .48, .25, 1.70, .30, .30, .72, 'white', .04); box(e, .48, .25, 2.40, .38, .38, .10, 'coralD', .03); [ball(e, .50 + k * .09, .25, 2.66 + k * .24, .12 + k * .035, 'white') for k in range(3)]
box(e, -.32, -.80, -.04, .62, .34, .13, 'white', .04); box(e, -.32, -.655, .56, .30, .03, .30, 'woodD', .03); box(e, -.32, -.655, .24, .30, .03, .22, 'woodD', .03); box(e, -.32, -.70, .99, .60, .22, .06, 'coralD', .02)
box(e, .36, -.70, .28, .56, .18, .13, 'wood', .03); [ball(e, .16 + k * .10, -.72, .45, .062, c) for k, c in enumerate(('pink', 'yellow', 'pink', 'white', 'coral'))]; [box(e, .36 + a * .33, -.655, .42, .10, .05, .54, 'blue', .02) for a in (-1, 1)]
v = grp(1.28, -.62, 0, 1, -.1, e); cyl(v, 0, 0, -.05, .05, .52, 'woodD', bev=.01, n=14); box(v, 0, 0, .46, .30, .46, .28, 'blue', .09); box(v, 0, -.24, .60, .20, .03, .03, 'navy', .005); box(v, .17, .05, .62, .03, .05, .26, 'coral', .01); box(v, .17, -.03, .80, .03, .16, .10, 'coral', .01)
e = put('brand', 1.25, -2.6, 0, .58, -.06)   # brand: a paint shop
box(e, 0, 0, -.05, 2.15, 1.45, .20, 'white', .05); box(e, 0, .05, .13, 1.85, 1.15, 1.42, 'cream', .06); box(e, 0, .05, 1.52, 2.1, 1.38, .24, 'violet', .09); box(e, -.38, -.52, .42, .82, .10, .62, 'white', .04); box(e, -.38, -.56, .48, .70, .08, .50, 'glass', .02, emit=.5); box(e, .54, -.52, .13, .46, .10, .88, 'wood', .05); [box(e, .54 + q * .15, -.575, .19, .02, .02, .76, 'woodD', 0) for q in (-1, 0, 1)]; ball(e, .40, -.60, .55, .04, 'yellow')
for k in range(6): box(e, -.80 + k * .32, -.76, 1.14, .325, .62, .09, ('coral', 'white')[k % 2], .035, rot=(.42, 0, 0))
v = grp(0, -.10, 1.72, 1, 0, e, rx=0); cyl(v, 0, 0, .62, .62, .16, 'wood', bev=.05, rot=(pi / 2, 0, 0)); [ball(v, .36 * cos(t), -.17, .62 + .36 * sin(t), .125, c, (1, .5, 1)) for t, c in ((.2, 'coral'), (1.35, 'yellow'), (2.5, 'mint'), (3.7, 'blue'))]; cyl(v, .18, -.17, .30, .10, .04, 'woodD', bev=.01, rot=(pi / 2, 0, 0))
tube(v, [(-.62, -.30, .12), (.10, -.32, .72), (.52, -.30, 1.08)], .035, 'path'); ball(v, .60, -.30, 1.15, .085, 'coral', (1.5, .8, .8), rot=(0, -.72, 0)); cyl(v, .50, -.30, 1.06, .055, .10, 'grey', bev=.01, rot=(0, .87, 0), n=16)
[ball(e, -.90 + k * .30, -.67, 1.655, .05, 'glass', emit=.8) for k in range(7)]; [cyl(e, -.80 + k * .32, -1.03, 1.03, .16, .06, ('coral', 'white')[k % 2], bev=.015, rot=(pi / 2 - .35, 0, 0), n=20) for k in range(6)]; box(e, 0, .05, 1.74, 1.9, 1.2, .05, 'violet', .02)
box(e, -.38, -.66, .33, .94, .24, .08, 'wood', .02); [(cyl(e, -.68 + k * .20, -.68, .41, .072, .14, 'grey', bev=.012, n=20), cyl(e, -.68 + k * .20, -.68, .545, .062, .02, c, bev=.005, n=20)) for k, c in enumerate(('coral', 'yellow', 'mint', 'blue'))]; [box(e, -.38 + a, -.605, .48, .025, .02, .50, 'white', 0) for a in (-.17, .17)]
box(e, .54, -.60, .74, .24, .03, .16, 'glass', .02, emit=.4); box(e, .54, -.80, -.03, .60, .30, .10, 'white', .03); [box(e, x, -.545, .16 + k * .22, .10, .04, .13, 'path', .02) for x, k in ((-.86, 0), (.86, 1), (.10, 0), (.86, 4), (.12, 3))]
v = grp(-1.42, -.50, 0, 1, .25, e); [tube(v, [(a * .22, -.02 + b, 0), (a * .04, b * .3, .86)], .025, 'wood') for a, b in ((-1, 0), (1, 0), (0, .25))]; box(v, 0, -.06, .30, .52, .05, .42, 'cream', .02, (-.12, 0, 0)); ball(v, -.09, -.10, .53, .085, 'yellow', (1, .3, 1)); ball(v, .09, -.115, .44, .11, 'mint', (1.2, .25, .7))
v = grp(1.30, -.55, 0, 1, 0, e); cyl(v, 0, 0, -.02, .14, .24, 'coral', .18, .03, n=24); [ball(v, a, b, h, .12, c) for a, b, h, c in ((0, 0, .34, 'green'), (.10, -.05, .30, 'lime'), (-.09, -.04, .31, 'greenD'))]
e = put('feedback', 3.62, -1.42, 0, .60, -.12)   # feedback: a lighthouse that smiles
cyl(e, 0, 0, -.05, .92, .24, 'white', bev=.06); cyl(e, 0, 0, .15, .74, 1.95, 'cream', .54, .06); cyl(e, 0, 0, 1.40, .625, .40, 'coral', .578, .03); cyl(e, 0, 0, 2.06, .74, .14, 'wood', bev=.05); cyl(e, 0, 0, 2.18, .40, .50, 'glass', bev=.03, emit=.8); cyl(e, 0, 0, 2.64, .62, .58, 'coral', .06, .06); ball(e, 0, 0, 3.27, .10, 'yellow')
[ball(e, a * .20, -.655, 1.02, .07, 'navy', (1, .5, 1.2)) for a in (-1, 1)]; tube(e, [(-.17, -.695, .76), (0, -.72, .67), (.17, -.695, .76)], .032, 'navy')
[ball(e, a * .34, -.62, .82, .055, 'pink', (1, .5, .8)) for a in (-1, 1)]; [(cyl(e, .66 * cos(t), .66 * sin(t), 2.18, .022, .27, 'wood', bev=.005, n=10)) for t in [2 * pi * k / 14 for k in range(14)]]; tube(e, [(.66 * cos(t), .66 * sin(t), 2.44) for t in [2 * pi * k / 16 for k in range(17)]], .026, 'wood'); [box(e, .405 * cos(t), .405 * sin(t), 2.20, .035, .035, .46, 'cream', .005, (0, 0, t)) for t in [2 * pi * k / 8 + .2 for k in range(8)]]; cyl(e, 0, 0, 2.63, .66, .06, 'coralD', .64, .02); [ball(e, .645 * cos(t), .645 * sin(t), 2.63, .035, 'yellow') for t in [2 * pi * k / 12 for k in range(12)]]
cyl(e, 0, 0, .19, .76, .10, 'coral', .745, .02); [box(e, .85 * cos(t), .85 * sin(t), -.05, .16, .30, .20 + .05 * (k % 2), ('white', 'rockB')[k % 2], .035, (0, 0, t)) for k, t in enumerate([2 * pi * k / 15 for k in range(15)])]; [cyl(e, .30 * a, -.565 + abs(a) * .03, 1.60, .085, .06, 'glass', bev=.01, rot=(pi / 2 - .1, 0, a * .4), n=20, emit=.5) for a in (-.9, .9)]; [box(e, .69 * sin(t), -.69 * cos(t), z, .16, .05, .09, 'path', .02, (0, 0, t)) for t, z in ((-.85, .45), (.80, .52), (-.72, 1.15), (.95, 1.05), (-1.1, .8))]
star = [((.27 if k % 2 == 0 else .125) * sin(k * pi / 5), (.27 if k % 2 == 0 else .125) * cos(k * pi / 5)) for k in range(10)]
[prof(e, [(a * s, b * s) for a, b in star], .12, 'yellow', x=x, y=-.35, z=z, bev=.025, emit=.15) for x, z, s in ((-.98, 1.55, .9), (1.0, 1.85, 1.1), (.95, 1.0, .75))]
e = put('flag', 1.02, 1.9, 2.65, 1); cyl(e, 0, 0, 0, .035, 2.35, 'white', bev=.005); box(e, .32, 0, 1.95, .60, .05, .34, 'coral', .03); ball(e, .30, -.03, 2.12, .075, 'white', (1, .4, 1)); ball(e, 0, 0, 2.38, .055, 'yellow'); [cyl(e, 0, 0, z, .05, .03, 'grey', bev=.005) for z in (1.92, 2.31)]; cyl(e, 0, 0, -.02, .10, .08, 'white', bev=.02)
for x, y, z, a in ((-1.7, -3.9, 0, .2), (.75, -4.25, 0, .5), (-4.1, -.6, 0, .1), (3.95, -2.2, 0, .8), (-2.3, -.95, 1.35, .3), (1.0, -1.65, 1.35, .6), (-.95, .55, 2.65, .1), (4.15, -1.9, 0, .4)):   # tufts of three blades
    [obj(g, [(-.035, 0, 0), (.035, 0, 0), (0, .05, 0), (k * .07, 0, .20 - abs(k) * .05)], [(0, 1, 3), (1, 2, 3), (2, 0, 3), (0, 2, 1)], 'greenD' if z == 0 else 'green', 0, loc=(x + k * .07, y, z - .01), rot=(0, 0, a)) for k in (-1, 0, 1)]
for x, y, z, s_ in ((-3.9, -1.95, 0, .30), (-3.62, -2.12, 0, .17), (3.02, -3.42, 0, .15), (-.35, -4.35, 0, .16), (-2.55, .75, 1.35, .22), (1.05, 2.4, 2.65, .2)): slab(g, x, y, z - .05, z + s_ * .8, outline(s_, 6, int(x * 7), .1), 'rock', .9, .04)
for k in range(5): a = -.62 + k * .115; cyl(g, 4.52 * cos(a), -.15 + 4.52 * sin(a), -.02, .045, .42, 'wood', bev=.015, n=12)
tube(g, [(4.52 * cos(a), -.15 + 4.52 * sin(a), .30) for a in [-.62 + k * .115 for k in range(5)]], .032, 'wood')
# ---------- light: one warm sun, one cool sky ----------
def light(kind, loc, to, en, c, size): l = D.lights.new('l', kind); l.energy = en; l.color = rgb(c); o = D.objects.new('l', l); S.collection.objects.link(o); o.location = loc; o.rotation_euler = (Vector(to) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); setattr(l, 'angle' if kind == 'SUN' else 'size', size)
light('SUN', (-9.5, -6.2, 8.6), (0, 0, 0), 4.6, 'ffe2bd', .07)
S.world = D.worlds.new('w'); S.world.use_nodes = True; t = S.world.node_tree; bg = t.nodes['Background']; bg.inputs[0].default_value = (*rgb('bdc4ff'), 1); bg.inputs[1].default_value = .62
light('AREA', (9, -8, 1), (0, 0, 0), 170, 'ffc4d6', 8)
cam = D.objects.new('c', D.cameras.new('c')); S.collection.objects.link(cam); S.camera = cam; cam.location = (0, -25, 5.6); cam.rotation_euler = (Vector((0, 0, .15)) - cam.location).to_track_quat('-Z', 'Y').to_euler(); cam.data.angle = .50
r = S.render; r.engine = 'CYCLES'; c = S.cycles; c.samples = SPP; c.use_denoising = True; c.max_bounces = 6; pr = C.preferences.addons['cycles'].preferences; pr.compute_device_type = 'METAL'; pr.get_devices(); [setattr(d, 'use', d.type != 'CPU') for d in pr.devices]; c.device = 'GPU'
T0 = time.time()
if MODE == 'still':
    import os
    if os.environ.get('NEAR'): x_, z_, a_ = map(float, os.environ['NEAR'].split(',')); cam.location = (x_, -25, z_ + 5.2); cam.rotation_euler = (Vector((x_, 0, z_)) - cam.location).to_track_quat('-Z', 'Y').to_euler(); cam.data.angle = a_
    lp, b2, mx = [t.nodes.new(k) for k in ('ShaderNodeLightPath', 'ShaderNodeBackground', 'ShaderNodeMixShader')]; b2.inputs[0].default_value = (*rgb('bcd3f7'), 1); L = t.links.new; L(lp.outputs['Is Camera Ray'], mx.inputs[0]); L(bg.outputs[0], mx.inputs[1]); L(b2.outputs[0], mx.inputs[2]); L(mx.outputs[0], t.nodes['World Output'].inputs[0])
    S.view_settings.view_transform = 'Khronos PBR Neutral'; r.resolution_x = W; r.resolution_y = round(W * .78); r.filepath = OUT; r.image_settings.file_format = 'PNG'; bpy.ops.render.render(write_still=True); print('STILL', round(time.time() - T0)); sys.exit()
# ---------- bake: light and colour into one picture, one mesh per part ----------
import numpy as np
C.view_layer.update(); dg = C.evaluated_depsgraph_get(); names = ['base']; piv = {'base': Matrix()}; made = []
def part_of(o):
    while o is not None and o != root:
        if o.get('part'): return o
        o = o.parent
for o in [o for o in D.objects if o.type in ('MESH', 'CURVE')]:
    e = part_of(o); n = e['part'] if e else 'base'
    if n not in names: names.append(n); piv[n] = e.matrix_world.copy()
    me = D.meshes.new_from_object(o.evaluated_get(dg), depsgraph=dg); me.transform(o.matrix_world); _f = me.attributes.new('fine', 'INT', 'FACE'); _f.data.foreach_set('value', [int(max(o.dimensions) < 1.6)] * len(me.polygons)); _e = me.attributes.new('lamp', 'INT', 'FACE'); _on = [int(m_.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value > .3) for m_ in me.materials]; _e.data.foreach_set('value', [_on[p_.material_index] for p_ in me.polygons]); a = me.attributes.new('part', 'INT', 'FACE'); a.data.foreach_set('value', [names.index(n)] * len(me.polygons)); made.append(D.objects.new('m', me)); o.hide_render = True
[S.collection.objects.link(o) for o in made]; bpy.ops.object.select_all(action='DESELECT'); [o.select_set(True) for o in made]; C.view_layer.objects.active = made[0]; bpy.ops.object.join(); J = C.object
while J.data.uv_layers: J.data.uv_layers.remove(J.data.uv_layers[0])
J.data.uv_layers.new(name='UVMap'); bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.smart_project(angle_limit=1.2, island_margin=.0012, area_weight=.2, scale_to_bounds=False); bpy.ops.object.mode_set(mode='OBJECT')
# what people look at closely gets more of the picture than the plain rock
_l = J.data.uv_layers[0]; _u = np.empty(len(J.data.loops) * 2, dtype=np.float32); _l.data.foreach_get('uv', _u); _u = _u.reshape(-1, 2); _p = np.empty(len(J.data.polygons), dtype=np.int32); J.data.attributes['fine'].data.foreach_get('value', _p); _t = np.empty(len(J.data.polygons), dtype=np.int32); J.data.polygons.foreach_get('loop_total', _t); _k = np.repeat(_p, _t) > 0; _u[_k] = _u[_k] * 2.0 + 2; _l.data.foreach_set('uv', _u.ravel())
bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.select_all(action='SELECT'); bpy.ops.uv.pack_islands(rotate=True, margin=.0012); bpy.ops.object.mode_set(mode='OBJECT'); print('TRIS', sum(len(p.vertices) - 2 for p in J.data.polygons), round(time.time() - T0))
im = D.images.new('bake', W, W, float_buffer=True, alpha=False)
for m in {s.material for s in J.material_slots}: q = m.node_tree; x = q.nodes.new('ShaderNodeTexImage'); x.image = im; [setattr(k, 'select', False) for k in q.nodes]; x.select = True; q.nodes.active = x
b = r.bake; b.margin = 0; b.view_from = 'ACTIVE_CAMERA'; b.use_pass_transmission = False; bpy.ops.object.select_all(action='DESELECT'); J.select_set(True); C.view_layer.objects.active = J
def run(den, n): c.use_denoising = den; c.samples = n; bpy.ops.object.bake(type='COMBINED'); p = np.empty(W * W * 4, dtype=np.float32); im.pixels.foreach_get(p); print('BAKED', den, round(time.time() - T0)); return p.reshape(W, W, 4)
px = run(False, SPP); v = np.clip(px[..., :3] / 1.5, 0, 1); v = np.where(v <= .0031308, v * 12.92, 1.055 * np.power(v, 1 / 2.4) - .055); px[..., :3] = v; px[..., 3] = 1
o = D.images.new('o', W, W, alpha=False); o.colorspace_settings.name = 'Non-Color'; o.pixels.foreach_set(px.ravel()); o.filepath_raw = f'{OUT}/w0.png'; o.file_format = 'PNG'; o.save()
_l = J.data.uv_layers[0]; _l.data.foreach_get('uv', (_v := np.empty(len(J.data.loops) * 2, dtype=np.float32))); J.data.attributes['lamp'].data.foreach_get('value', _p); _v[0::2] += np.repeat(_p, _t); _l.data.foreach_set('uv', _v); bm0 = bmesh.new(); bm0.from_mesh(J.data); parts = []; blank = D.materials.new('plain')
for k, n in enumerate(names):
    bm = bm0.copy(); ly = bm.faces.layers.int['part']; bmesh.ops.delete(bm, geom=[f for f in bm.faces if f[ly] != k], context='FACES'); me = D.meshes.new(n); bm.to_mesh(me); bm.free(); me.materials.clear(); me.materials.append(blank); [setattr(p, 'material_index', 0) for p in me.polygons]; me.transform(piv[n].inverted() @ J.matrix_world); me.attributes.remove(me.attributes['part']); me.attributes.remove(me.attributes['fine']); me.attributes.remove(me.attributes['lamp']); q = D.objects.new(n, me); S.collection.objects.link(q); q.matrix_world = piv[n]; parts.append(q)
bpy.ops.object.select_all(action='DESELECT'); [p.select_set(True) for p in parts]; C.view_layer.objects.active = parts[0]
for p in parts:   # free the names from the empties so the page finds its parts
    n = names[parts.index(p)]; [setattr(e, 'name', 'x_' + n) for e in list(D.objects) if e.name == n and e != p]; p.name = n
bpy.ops.export_scene.gltf(filepath=f'{OUT}/w0.glb', use_selection=True, export_materials='PLACEHOLDER', export_draco_mesh_compression_enable=True, export_draco_mesh_compression_level=7, export_draco_texcoord_quantization=15, export_animations=False, export_normals=True, export_texcoords=True, export_attributes=False); print('DONE', len(parts), round(time.time() - T0))
