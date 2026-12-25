# five little floating worlds on a slow ring of clouds; turn the ring and the next one arrives
# AT = which world is in front (0..4, fractions are mid-turn); FILM = "from,to,frames,folder" renders the turn
import os
AT = float(os.environ.get('AT', 0)); FILM = os.environ.get('FILM'); N = 5; RING = 21
SKY = [('7fb2f5', 'eaf3ff'), ('8f83ea', 'efeaff'), ('ff9f7a', 'ffeede'), ('4fb8a8', 'e6f8f0'), ('1d2a6b', '7d8fe0')]
sky('ffffff', 'ffffff', 1.05); ramp = next(n for n in S.world.node_tree.nodes if n.type == 'VALTORGB').color_ramp.elements
def turn(v):
    ring.rotation_euler.z = -v * 2 * pi / N; i = int(math.floor(v)) % N; f = v - math.floor(v); f = f * f * (3 - 2 * f); j = (i + 1) % N
    for e, q in ((ramp[1], 0), (ramp[0], 1)): p_, n_ = rgb(SKY[i][q]), rgb(SKY[j][q]); e.color = (*[x + (y - x) * f for x, y in zip(p_, n_)], 1)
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
def base(g, r_, top, side, deep, s=0, depth=4.2):   # a flat-topped floating island
    rock(g, 0, 0, [(.02, .02), (r_ * .9, .02), (r_, -.10), (r_ * 1.01, -.38), (r_ * .93, -.62), (r_ * .3, -.7)], top, .05, s)
    rock(g, 0, 0, [(r_ * .86, -.45), (r_ * .80, -1.0), (r_ * .62, -depth * .5), (r_ * .34, -depth * .8), (.05, -depth)], side, .10, s); rock(g, r_ * .5, -.3, [(r_ * .32, -.6), (r_ * .28, -1.6), (.04, -depth * .72)], deep, .2, s + 2); rock(g, -r_ * .52, -.2, [(r_ * .3, -.6), (r_ * .24, -1.5), (.04, -depth * .62)], deep, .2, s + 4)
def tier(g, x, y, z, r_, h, top, side, s): rock(g, x, y, [(r_ * 1.03, z - h), (r_ * .97, z - .25)], side, .06, s); rock(g, x, y, [(.02, z), (r_ * .92, z), (r_ * 1.0, z - .10), (r_ * .97, z - .34)], top, .06, s)
def peak(g, x, y, z, r_, h, c, snow, s): rock(g, x, y, [(r_, z), (r_ * .62, z + h * .4), (r_ * .3, z + h * .75), (.03, z + h)], c, .16, s); rock(g, x, y, [(r_ * .40, z + h * .66), (r_ * .30, z + h * .78), (.03, z + h + .12)], snow, .22, s)
def puff(g, x, y, z, s, c='ffffff'): e = grp((x, y, z), (0, 0, 0), s, g); [ball(e, a_, b2, b_, r, c, (1.12, .85, .82), wob=.02) for a_, b2, b_, r in ((0, 0, .18, .72), (.78, -.1, .02, .52), (-.82, .05, 0, .55), (1.4, 0, -.12, .32), (-1.45, 0, -.12, .34), (.3, -.35, -.1, .5), (-.4, -.3, -.12, .48))]
def around(g, c, s): R.seed(s); [puff(g, *p, c) for p in ((-4.3, -2.6, -2.3, 1.15), (4.5, -2.2, -2.7, 1.3), (.6, -3.4, -3.9, 1.1), (-6.2, 2.5, 1.7, .8), (6.4, 3.0, 2.9, .75))]
def wood(g, pts, c): [(cyl(g, x, y, z - .05, .05 * s, .35 * s, '8a5a3c', bev=.01), ball(g, x, y, z + .55 * s, .36 * s, c, (1, 1, 1.15))) for x, y, z, s in pts]

# 1 Portfolio: a mountain with a landmark for every case study, the console on top
calm('3b6fe0', 'f0654a', 'ffd257', '27304a'); g = spot(0); base(g, 4.6, 'a9d68a', 'b98f72', 'a67c61', 0); peak(g, -2.5, 2.3, 0, 2.0, 4.6, '7c9a86', 'ffffff', 2); peak(g, 2.6, 2.5, 0, 1.8, 3.9, '6f8f7c', 'ffffff', 5); tier(g, 0, 1.0, 1.35, 3.0, 1.4, 'bfe09f', 'c79c7e', 1); tier(g, 0, 1.7, 2.65, 1.6, 1.4, 'd2eab2', 'd3aa8b', 3)
for k, x, y, z, s in (('console', 0, 1.6, 2.65, .62), ('zobot', -1.95, .1, 1.35, .46), ('dsys', 0, -.75, 1.35, .46), ('reports', 1.95, .1, 1.35, .46), ('outbound', -3.35, -1.2, .02, .52), ('brand', 1.55, -2.7, .02, .50), ('feedback', 3.4, -1.3, .02, .54)): land(k, grp((x, y, z), (0, 0, x * .05), s, g))
sunny(grp((-1.35, -2.9, .02), (0, 0, -.05), .72, g)); puppy(grp((-.1, -3.2, .02), (0, 0, -.1), .62, g)); wood(g, ((-4.0, .3, 0, .9), (4.0, .5, 0, 1.0), (-2.5, -2.2, 0, .6), (2.75, -2.4, 0, .6), (-1.2, .9, 2.65, .45), (1.2, 1.0, 2.65, .5)), '5fb162'); around(g, 'ffffff', 1)
# 2 UI Gallery: a mesa of switches, dials and sliders
calm('6a55d9', 'ff8f6b', 'ffffff', '33286b'); g = spot(1); base(g, 4.0, 'd9d0ff', '9d8de0', '8877d1', 3); tier(g, 0, .9, 1.0, 2.7, 1.1, 'e8e2ff', 'b0a2ea', 2); land('ui', grp((0, .5, 1.0), (.30, 0, 0), 1.35, g))
for x, y, z, w, c, on in ((-2.6, -1.4, 0, 1.3, '5cc48d', 1), (2.6, -1.5, 0, 1.3, '6a55d9', -1)): e = grp((x, y, z), (-.12, 0, -x * .06), 1, g); box(e, 0, 0, .12, w, .42, .72, c, .3); ball(e, on * .28, -.2, .48, .27, 'ffffff', (1, .6, 1))
box(g, 0, -2.6, .1, 2.5, .3, .22, 'ffffff', .1); box(g, -.55, -2.62, .09, 1.4, .33, .24, 'ff8f6b', .1); ball(g, .2, -2.7, .24, .28, 'ffc83a'); [cyl(g, x, y, 0, .10, h, 'ffffff') and ball(g, x, y, h + .2, .3, c) for x, y, h, c in ((-3.2, .6, 1.4, 'ff8f6b'), (3.2, .6, 1.8, 'ffc83a'), (-2.4, 1.9, 2.3, '6a55d9'), (2.3, 2.0, 2.6, '5cc48d'))]; sunny(grp((-1.35, -1.75, .02), (0, 0, .1), .62, g)); puppy(grp((1.35, -1.85, .02), (0, 0, -.2), .6, g)); around(g, 'ffffff', 2)
# 3 Mascot Gallery: Sunny's hill and home
calm('ff8a5c', 'f0654a', 'ffe2a8', '4a2a24'); g = spot(2); base(g, 4.0, 'a8d977', 'c98f63', 'b67c52', 5); rock(g, .9, 1.4, [(3.0, -.1), (2.6, .7), (1.6, 1.5), (.02, 1.85)], '95cd68', .08, 4); house(g, 1.6, .9, 1.45, 1.5, 'fff3de', 'f0654a', -.1); sunny(grp((-1.3, -1.3, .02), (0, 0, .05), 1.35, g)); puppy(grp((1.15, -2.0, .02), (0, 0, -.25), 1.1, g)); wood(g, ((-3.2, .5, 0, 1.3), (-2.4, 1.7, .4, 1.6), (3.3, -.4, 0, 1.0)), '5fb162')
for x, y in ((-3.2, -1.0), (2.7, -1.9), (3.0, -1.2), (-.1, -2.9), (-2.6, -2.3)): cyl(g, x, y, 0, .03, .35, '5fb162', bev=.005); [ball(g, x + .11 * math.cos(t), y - .02, .42 + .11 * math.sin(t), .08, 'ffffff') for t in (0, 1.26, 2.5, 3.77, 5.03)]; ball(g, x, y - .08, .42, .07, 'ffc83a')
around(g, 'fff8f2', 3)
# 4 Prompt Gallery: a cliff of cards, ideas floating off it as speech bubbles
calm('2f8f86', 'ffb35c', 'fff3d6', '1f4b47'); g = spot(3); base(g, 4.0, 'c8efdc', '6fb8a8', '5da596', 7); tier(g, 0, .9, .9, 2.8, 1.0, 'dcf7ea', '84c7b8', 6)
[box(g, x, y, z, 1.5, .16, h, c, .1, (-.08, 0, r_)) for x, y, z, h, c, r_ in ((-1.6, 1.4, .85, 3.0, 'ffb35c', .22), (1.6, 1.5, .85, 3.5, '2f8f86', -.2), (0, .9, .85, 2.5, 'ffffff', 0))]; [box(g, -.05 - (.2 if j == 3 else 0), .72 - j * .0 + (.0), 2.85 - j * .38, 1.0 - (.4 if j == 3 else 0), .1, .13, 'ffb35c' if j == 0 else 'cfe3dc', .05) for j in range(4)]
for x, y, z, s, c in ((-3.0, .3, 3.1, .85, 'ffffff'), (3.0, .4, 3.9, .95, 'ffc83a'), (.7, .6, 4.6, .6, 'ffffff')): e = grp((x, y, z), (0, 0, 0), s, g); ball(e, 0, 0, .35, .62, c, (1.2, .5, .85)); cyl(e, -.3, 0, -.32, .02, .45, c, .2, .01); [ball(e, -.3 + j * .3, -.31, .36, .08, '2f8f86') for j in range(3)]
sunny(grp((-1.7, -1.9, .02), (0, 0, .15), .95, g)); puppy(grp((1.6, -2.2, .02), (0, 0, -.2), .85, g)); around(g, 'ffffff', 4)
# 5 Lab: a small moon with an observatory, at night
calm('5b78f0', 'ff9f6b', 'dfe6ff', '1a2350'); g = spot(4); base(g, 4.0, 'c3cdf5', '7f8fd0', '6c7cc0', 9)
for x, y, r_ in ((-2.5, -1.4, .75), (2.6, -.6, .6), (.6, -2.8, .5), (-2.6, 1.0, .5)): tube(g, [(x + r_ * math.cos(t), y + r_ * math.sin(t) * .9, .03) for t in (0, .8, 1.6, 2.4, 3.2, 4.0, 4.8, 5.6)], .13, 'd6defc', True); cyl(g, x, y, -.02, r_ * .95, .06, '9fadE4'.lower(), bev=.01)
tier(g, .2, 1.0, .7, 2.2, .8, 'd6defc', '93a2dd', 8); land('lab', grp((.2, .8, .7), (0, 0, .1), 1.45, g)); e = grp((3.1, .9, 4.4), (0, .35, 0), 1, g); ball(e, 0, 0, 0, .62, 'ffc83a'); tube(e, [(1.05 * math.cos(t), 1.05 * math.sin(t) * .6, 0) for t in [pi * i / 6 for i in range(12)]], .06, 'ffffff', True)
[ball(g, x, y, z, .09, 'fff1b8', emit=2) for x, y, z in ((-3.6, 1, 3.4), (-1.9, 1.5, 4.9), (1.2, 2, 5.4), (-4.6, 2, 5.3), (4.6, 1.5, 2.7))]; sunny(grp((-1.0, -1.7, .02), (0, 0, .1), .9, g)); puppy(grp((1.7, -1.9, .02), (0, 0, -.2), .85, g)); around(g, 'c9d3ff', 5)
light('SUN', (-7, -10, 11), (0, 0, 0), 2.6, 'fff0dc', .12); light('AREA', (9, -13, 3), (0, 0, 0), 900, 'dbe6ff', 9); cam((0, -25, 5.6), (0, 0, .55), 41); turn(AT)
if FILM:
    a_, b_, n_, F = FILM.split(','); n_ = int(n_); rr = S.render; rr.engine = 'CYCLES'; S.cycles.samples = SPP; S.cycles.use_denoising = True; S.cycles.max_bounces = 4; rr.use_persistent_data = True; p_ = C.preferences.addons['cycles'].preferences; p_.compute_device_type = 'METAL'; p_.get_devices(); [setattr(d, 'use', d.type != 'CPU') for d in p_.devices]; S.cycles.device = 'GPU'; S.view_settings.view_transform = 'Khronos PBR Neutral'; rr.resolution_x = W; rr.resolution_y = round(W * .625); rr.image_settings.file_format = 'JPEG'; rr.image_settings.quality = 92
    for i in range(n_): t = i / (n_ - 1); turn(float(a_) + (float(b_) - float(a_)) * t); rr.filepath = f'{F}/{i:03d}.jpg'; bpy.ops.render.render(write_still=True)
    sys.exit()
