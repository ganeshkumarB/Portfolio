# one round clay planet with everything standing on it
sky('f6a0a8', 'ffe3b8', 1.0); RR = 8.0; CEN = Vector((0, 0, -RR))
ball(None, 0, 0, -RR, RR, GRASS, wob=.25).modifiers['s'].render_levels = 3
def on(lx, ly, s=1, turn=0, up=0):   # lx: degrees to the right, ly: degrees towards the viewer
    n = (Matrix.Rotation(math.radians(lx), 3, 'Y') @ Matrix.Rotation(math.radians(ly), 3, 'X')) @ Vector((0, 0, 1)); w = n; n = n.lerp(Vector((n.x, -.12, 1)).normalized(), min(.72, max(0, ly) / 50)).normalized(); f = Vector((0, -1, 0)); f = (f - n * f.dot(n)).normalized(); x = f.cross(n) * -1; x = n.cross(f) if x.length == 0 else (-f).cross(n); m = Matrix((x, -f, n)).transposed().to_4x4(); m.translation = CEN + w * (RR + up - .06 - .10 * s * (ly > 20)); e = grp(); e.matrix_world = m @ Matrix.Rotation(turn, 4, 'Z') @ Matrix.Scale(s, 4); return e
for k, x, y, s in (('reports', -44, 4, .95), ('console', -20, 2, 1.25), ('zobot', 1, 0, 1.15), ('dsys', 20, 2, 1.05), ('lab', 40, 4, 1.0), ('brand', -36, 27, .85), ('outbound', -14, 26, .85), ('feedback', 6, 25, .85), ('ui', 25, 27, .85), ('mascot', -2, 45, .9), ('prompt', 42, 27, .8)): land(k, on(x, y, s))
def pt(x, y): n = (Matrix.Rotation(math.radians(x), 3, 'Y') @ Matrix.Rotation(math.radians(y), 3, 'X')) @ Vector((0, 0, 1)); return CEN + n * (RR + .02)
tube(None, [pt(x, 15 + 2 * math.sin(x * .1)) for x in range(-70, 71, 10)], .30, 'f3dcae'); tube(None, [pt(x, 38 + 2.5 * math.sin(x * .09)) for x in range(-70, 71, 10)], .30, 'f3dcae')
for x, y, s, k in ((-55, 14, 1.1, 0), (-32, -4, 1.1, 1), (-9, -5, 1.1, 0), (11, -6, 1.1, 1), (30, -4, 1.1, 0), (52, 12, 1.1, 1), (-25, 18, .6, 0), (-4, 19, .6, 1), (15, 20, .6, 0), (33, 19, .6, 1), (-48, 33, .8, 0), (-25, 33, .6, 1), (-20, 46, .8, 0), (17, 46, .8, 1), (25, 47, .7, 0), (-34, 46, .8, 1), (35, 42, .8, 0), (16, 33, .5, 0), (-56, 0, 1, 1), (56, 0, 1, 0)): tree(on(x, y), 0, 0, 0, s, k)
house(on(-30, 41, .7), 0, 0, 0, 1, CREAM, BLUE); house(on(26, 39, .65), 0, 0, 0, 1, WHITE, TEAL); car(on(-26, 13.2, .8), 0, 0, 0, RED); car(on(12, 14.5, .8), 0, 0, 0, YEL)
cloud(-10.6, 5, .9, 1.0); cloud(9.6, 4, 4.6, 1.0); cloud(3.2, 9, 5.4, .8)
ball(None, 6.4, 16, 6.0, 1.5, YEL, emit=.25)
light('SUN', (7, -10, 11), (0, 0, 0), 3.4, 'fff0d6', .06); light('AREA', (-13, -9, 6), (0, 0, 0), 700, 'c9b4ff', 8)
cam((0, -22, 5.4), (0, 0, -.2), 36, sy=.035)
