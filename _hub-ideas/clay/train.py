# a clay train: Sunny drives, every wagon carries one product
sky('8fd3f0', 'fdf0cf', .95); bpy.ops.mesh.primitive_plane_add(size=300); fin(C.object, GRASS, None, 0, 0)
[ball(None, x, y, -.2, r_, c, (1.7, 1, .95), wob=.3) for x, y, r_, c in ((-15, 21, 6, 'a8d58a'), (-2, 26, 7, '93c97c'), (13, 22, 6.5, 'a8d58a'), (25, 27, 7, '93c97c'))]
def track(y, z): [tube(None, [(-30, y + s * .5, z), (0, y + s * .5, z), (30, y + s * .5, z)], .07, INK) for s in (-1, 1)]; [box(None, x * .8, y, z - .14, .3, 1.6, .12, WOOD, .04) for x in range(-24, 25)]
track(-2.4, .16); box(None, 0, 5.2, 2.3, 60, 2.0, .4, 'e9c9a0', .1); track(5.2, 2.86)
for x in range(-7, 8): cyl(None, x * 3.1, 5.2, 0, .5, 2.4, 'e0b98a', .42)
def wagon(k, x, y, z, s, c):
    g = grp((x, y, z), (0, 0, 0), s); box(g, 0, 0, .34, 2.95, 1.75, .5, c, .14); [cyl(g, i * .95, j * .82, .06, .34, .16, INK, rot=(pi / 2, 0, 0)) for i in (-1, 1) for j in (-1, 1)]; [ball(g, i * .95, -.95, .14, .1, YEL) for i in (-1, 1)]; tube(g, [(1.4, 0, .5), (2.0, 0, .5)], .09, INK); return grp((0, 0, .8), (0, 0, 0), .92, g)
for (k, c), x in zip((('console', RED), ('zobot', YEL), ('dsys', TEAL), ('reports', ORANGE)), (-3.1, .5, 4.1, 7.7)): land(k, wagon(k, x, -2.4, .3, 1.0, c))
for (k, c), x in zip((('brand', BLUE), ('outbound', YEL), ('feedback', LILAC), ('ui', RED), ('prompt', TEAL), ('lab', ORANGE)), (-9.2, -5.5, -1.8, 1.9, 5.6, 9.3)): land(k, wagon(k, x, 5.2, 3.0, 1.0, c))
g = grp((-7.4, -2.4, .3)); box(g, 0, 0, .34, 3.7, 1.8, .5, BLUE, .14); cyl(g, -.85, 0, .7, .78, 2.0, RED, rot=(0, pi / 2, 0)).location.z = 1.5; cyl(g, -1.95, 0, 1.4, .8, .22, YEL, rot=(0, pi / 2, 0)).location.z = 1.5; cyl(g, -1.35, 0, 2.1, .2, .7, INK, .34); [ball(g, -1.35 - i * .5, .2 * i, 3.3 + i * .62, .36 + i * .16, 'ffffff') for i in range(3)]; [cyl(g, i * 1.1, j * .85, .08, .42, .18, INK, rot=(pi / 2, 0, 0)) for i in (-1, 0, 1) for j in (-1, 1)]; ball(g, -2.12, 0, 1.5, .2, 'fff1b8', emit=1)
m = grp((.85, 0, .82), (0, 0, 0), 1, g); sunny(grp((0, 0, 0), (0, 0, -.1), .95, m)); puppy(grp((-.95, -.35, 1.42), (0, 0, -.4), .62, m)); C.view_layer.update(); SIGN['mascot'] = Vector((-6.6, -2.4, 3.6)); SIGN['mascot_foot'] = Vector((-7.2, -3.4, .1))
for x, y, s, k in ((-11, 1, 1.3, 0), (-9, 2.2, 1.0, 1), (-1.4, 1.8, .9, 0), (6, 1.8, .9, 1), (10.5, .8, 1.2, 0), (-10.4, -5, 1.0, 1), (10.4, -4.6, 1.1, 0), (-3.5, 8.4, 1.6, 0), (4, 8.6, 1.7, 1), (9, 8.5, 1.5, 0), (-9, 8.6, 1.6, 1)): tree(None, x, y, 0, s, k)
cloud(-3.5, 24, 13, 1.5); cloud(8, 26, 14.4, 1.7); cloud(19, 24, 11, 1.4)
light('SUN', (-9, -10, 10), (0, 0, 0), 3.5, 'ffe8c8', .06); light('AREA', (10, -14, 9), (0, 0, 2), 500, 'ffd6e2', 8); cam((0, -27, 9.2), (0, 1.5, 3.9), 40, sy=.03)
