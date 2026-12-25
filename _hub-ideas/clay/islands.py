# floating islands joined by little bridges
sky('8f7fe0', 'ffc9c2', .95)
def isle(k, x, y, z, s, c=GRASS):
    g = grp((x, y, z), (0, 0, 0), s); cyl(g, 0, 0, -.42, 1.95, .5, c, 2.05, .2, wob=.12); cyl(g, 0, 0, -2.3, .25, 2.0, 'c08a62', 1.75, .15, wob=.4); ball(g, -.9, -.4, -1.1, .55, 'ad7850', wob=.2); ball(g, .8, .3, -1.3, .6, 'cb9670', wob=.2); land(k, grp((0, .1, .06), (0, 0, 0), 1, g)); tree(g, -1.5, .75, .05, .75, 0); tree(g, 1.55, .6, .05, .65, 1); return Vector((x, y, z))
P = {k: isle(k, *v) for k, v in dict(console=(-.4, 2, 1.9, 1.35), zobot=(-5.6, 1, .5, 1.0), dsys=(4.7, 1.2, 2.0, 1.0), reports=(-9.4, 4, 3.0, .95), brand=(-8.6, -1.6, -3.3, .85), outbound=(-3.9, -2.0, -3.9, .85), feedback=(9.4, 3.5, 3.7, .95), ui=(8.7, .4, -.7, .95), prompt=(8.2, -2, -4.1, .82), lab=(4.2, -1.4, -2.5, .85), mascot=(.4, -3, -2.6, 1.05)).items()}
def bridge(a_, b_):
    A, B = P[a_], P[b_]; d = (B - A); d.z = 0; d.normalize(); A, B = A + d * 1.9, B - d * 1.9; n = 11; side = Vector((-d.y, d.x, 0)) * .34; q = [A.lerp(B, i / n) + Vector((0, 0, -.9 * math.sin(pi * i / n) * .5)) for i in range(n + 1)]
    [box(None, p.x, p.y, p.z, .2, .72, .08, WOOD, .03, (0, 0, math.atan2(d.y, d.x)), 0) for p in q]; [tube(None, [p + side * s + Vector((0, 0, .32)) for p in q[::3] + [q[-1]]], .035, WHITE) for s in (-1, 1)]
[bridge(*b) for b in (('reports', 'zobot'), ('zobot', 'console'), ('console', 'dsys'), ('dsys', 'feedback'), ('brand', 'outbound'), ('outbound', 'mascot'), ('mascot', 'lab'), ('lab', 'ui'))]
for x, y, z, s in ((-12, 9, -1.5, 1.4), (-5, 12, 6.8, 1.3), (11, 12, 7.2, 1.5), (12.5, 7, -3.4, 1.2), (-1, 10, -7, 1.7), (1.8, 14, 8.4, 1.0)): cloud(x, y, z, s, 'fff4f4')
light('SUN', (-8, -11, 9), (0, 0, 0), 3.4, 'ffe4cc', .06); light('AREA', (12, -14, -4), (0, 0, 0), 900, 'c4b0ff', 9); cam((0, -30, 4.6), (0, 0, .25), 42, sy=.03)
