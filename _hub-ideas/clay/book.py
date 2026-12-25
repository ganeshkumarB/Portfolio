# a pop-up book on a desk: case studies on the left page, everything else on the right
sky('2f6b74', '2f6b74', .7); bpy.ops.mesh.primitive_plane_add(size=300, location=(0, 0, -1.0)); fin(C.object, '2c8288', None, 0, 0)
box(None, 0, 0, -1.0, 21.4, 12.4, .3, RED, .12, wob=.05)
for s in (-1, 1): [box(None, s * 5.15, 0, -.72 + i * .16, 10.1 - i * .08, 11.6 - i * .06, .15, 'fff6e2' if i % 2 else 'f1e2c4', .06, wob=.05) for i in range(4)]
cyl(None, 0, 0, -.2, .16, 11.6, 'e6d3ae', rot=(pi / 2, 0, 0)).location.z = -.2
for c, x, y, rx, ry in (('bfe3a6', -5.2, .2, 4.5, 4.9), ('ffd9a8', 5.2, .2, 4.5, 4.9)): e = cyl(None, x, y, -.1, 1, .12, c, wob=0, bev=.03); e.scale = (rx, ry, 1)
for k, x, y, s in (('reports', -8.0, 2.9, .92), ('console', -4.9, 3.1, 1.12), ('zobot', -1.75, 2.9, .9), ('dsys', -7.9, -.5, .8), ('brand', -5.0, -.8, .8), ('outbound', -2.1, -.6, .8), ('feedback', -5.0, -4.0, .74), ('lab', 2.7, 3.2, 1.0), ('ui', 7.5, 2.6, 1.0), ('prompt', 7.9, -2.2, .95), ('mascot', 4.0, -3.2, 1.25)): land(k, grp((x, y, .02), (0, 0, 0), s))
for x, y, s, k in ((-9.3, -2.8, .7, 1), (-2.4, -3.8, .7, 0), (-7.6, -3.8, .7, 0), (-6.6, 4.8, .8, 0), (-3.0, 4.8, .8, 1), (5.2, 4.2, .9, 1), (9.2, .4, .7, 0), (1.3, .4, .7, 1), (5.7, .5, .6, 0), (9.0, -4.4, .7, 1)): tree(None, x, y, 0, s, k)
g = grp((13.6, -1.5, -.75), (0, 0, .25)); cyl(g, 0, 0, -.2, .26, 7.5, YEL, rot=(pi / 2, 0, 0)).location.z = .1; cyl(g, 0, -4.1, 0, .02, .8, 'f1d3a8', .26, .01, rot=(-pi / 2, 0, 0)).location.z = .1; cyl(g, 0, 3.9, 0, .27, .5, PINK, rot=(pi / 2, 0, 0)).location.z = .1; cyl(None, -14.2, 2.6, -1, 1.5, 2.4, WHITE, 1.6); cyl(None, -14.2, 2.6, 1.3, 1.35, .15, '6b4430'); cyl(None, -14.0, -4.2, -.98, 1.0, .3, ORANGE)
light('SUN', (-9, -5, 10), (0, 0, 0), 3.5, 'ffe6c4', .06); light('AREA', (12, -12, 10), (0, 0, 0), 700, 'bfe6ff', 9); cam((0, -23.5, 17.5), (0, .2, .5), 38, sy=.05)
