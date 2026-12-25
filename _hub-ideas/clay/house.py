# a doll's house cut open at night: every room is a section
sky('1b2a63', '33509a', .75); WALL = 'fff0d8'
bpy.ops.mesh.primitive_plane_add(size=300, location=(0, 0, -.35)); fin(C.object, '3f5aa8', None, 0, 0); cyl(None, 0, 0, -.45, 10.2, .4, '5fa868', wob=.1)
def room(x0, x1, z0, z1, c, fl=WOOD): box(None, (x0 + x1) / 2, 1.55, z0, x1 - x0, .2, z1 - z0, c, .04); box(None, (x0 + x1) / 2, 0, z0 - .12, x1 - x0 + .1, 3.2, .2, fl, .06); light('POINT', ((x0 + x1) / 2, -.6, z1 - .55), (0, 0, 0), 95 * (x1 - x0) / 4, 'ffd9a0', .35)
room(-6.2, .9, 0, 3.7, 'a9c8ff'); room(1.1, 6.2, 0, 3.7, 'ffc9b8'); room(-6.2, -1.3, 3.95, 6.9, 'ffe08c'); room(-1.1, 3.0, 3.95, 6.9, 'ffc2d2'); room(3.2, 6.2, 3.95, 6.9, 'bfe8d8')
for x in (-6.35, 1.0, 6.35): box(None, x, 0, -.1, .3, 3.3, 3.95 if x == 1 else 7.1, WHITE, .08)
for x in (-1.2, 3.1): box(None, x, 0, 3.9, .26, 3.3, 3.1, WHITE, .08)
box(None, 0, 0, 3.68, 13.0, 3.4, .28, WHITE, .1); box(None, 0, 0, 6.95, 13.6, 3.8, .34, RED, .14); box(None, 0, .2, 7.25, 12.6, 3.3, .3, 'd94f3b', .12)
# portfolio: the seven landmarks on a long shelf, the big one on the desk
box(None, -2.65, .2, .0, 6.4, 1.5, .55, 'd99a62', .14)
for k, x, y, s in (('console', -2.7, .55, .82), ('reports', -5.2, .5, .62), ('zobot', -.55, .5, .72)): land(k, grp((x, y, .55), (0, 0, 0), s))
for k, x, s in (('dsys', -4.35, .36), ('brand', -1.4, .36)): land(k, grp((x, -.35, .55), (0, 0, 0), s * 1.25))
box(None, -4.9, 1.1, 2.65, 1.9, .7, .12, WHITE, .04); box(None, -.55, 1.1, 2.72, 1.9, .7, .12, WHITE, .04); land('outbound', grp((-4.9, 1.05, 2.77), (0, 0, 0), .28)); land('feedback', grp((-.55, 1.05, 2.84), (0, 0, 0), .27))
# mascots: rug, bed, lamp
cyl(None, 3.4, -.25, .08, 1.75, .12, WHITE); cyl(None, 3.4, -.25, .16, 1.4, .08, PINK); sunny(grp((3.0, 0, .22), (0, 0, -.1), 1.3)); puppy(grp((4.5, -.75, .22), (0, 0, -.35), .98)); box(None, 5.4, .75, .1, 1.3, 1.3, .5, TEAL, .2); box(None, 5.4, 1.0, .5, 1.0, .6, .28, WHITE, .13); box(None, 2.3, 1.42, 1.75, .95, .12, 1.0, WHITE, .05); ball(None, 2.3, 1.33, 2.25, .3, YEL, (1, .3, 1)); SIGN['mascot'] = Vector((3.6, -.5, 2.9)); tree(None, 1.7, .9, .1, .9)
# ui gallery: wall of controls and the panel
land('ui', grp((-3.75, -.1, 4.05), (.0, 0, 0), .95)); [(box(None, -5.4 + i * 1.1, 1.36, 5.75, .8, .16, .38, c, .15), ball(None, -5.4 + i * 1.1 + (.2 if i % 2 == 0 else -.2), 1.22, 5.94, .17, WHITE)) for i, c in enumerate((GREEN, 'c9cedb', BLUE, 'c9cedb'))]
# prompt gallery: books and cards
land('prompt', grp((1.55, -.1, 4.05), (0, 0, -.05), .82)); [box(None, -.75 + i * .2, 1.1, 5.55, .17, .5, .62 + .16 * R.random(), R.choice((BLUE, RED, YEL, TEAL, LILAC)), .04) for i in range(9)]; box(None, .1, 1.1, 5.42, 2.1, .7, .12, WHITE, .04); box(None, -.45, .5, 4.05, .8, .8, .5, BLUE, .18)
land('lab', grp((4.65, .1, 4.05), (0, 0, -.1), .82)); [ball(None, x, 1.42, z, .09, YEL, emit=.6) for x, z in ((3.7, 6.3), (4.3, 6.6), (5.3, 6.4), (5.8, 5.8))]
for x, y, s, k in ((-8.0, .6, 1.8, 0), (-9.0, -1.4, 1.2, 1), (8.0, .8, 1.9, 1), (8.9, -1.2, 1.3, 0), (-7.4, -2.6, .7, 0), (7.4, -2.8, .7, 0)): tree(None, x, y, -.08, s, k)
[cyl(None, .9 + .25 * math.sin(i), -2.6 - i * .95, -.06, .42, .1, 'e9d9bd') for i in range(6)]; ball(None, 9.6, 9, 9.4, .9, 'fff0c0', emit=1.1); cloud(-11, 9, 7.8, 1.0, 'c8d4f5'); [ball(None, x, 12, z, .07, 'fff0c0', emit=3) for x, z in ((-7, 11), (-12, 10.4), (-3, 10.2), (3, 11.2), (6, 9.8), (12.5, 7), (-13, 6), (14, 11))]
light('AREA', (-8, -14, 12), (0, 0, 3), 1100, '9db8ff', 8); light('AREA', (7, -14, 5), (0, 0, 3), 500, 'ffd9b0', 8)
cam((0, -25, 5.2), (0, 0, 3.75), 44, sy=.03)
