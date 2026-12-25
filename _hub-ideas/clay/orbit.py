# Sunny in the middle, the work turning around: drag to choose
sky('ffffff', 'ffffff', .35); calm('f4efe6', 'e4572e', 'fff8ea', '3a2a24'); stage('f3b9a2')
cyl(None, 0, 0, 0, 6.6, .22, 'f7c9b5', bev=.09); tube(None, [(5.1 * math.cos(t), 5.1 * math.sin(t), .24) for t in [pi * i / 12 for i in range(24)]], .05, 'fff8ea', True); cyl(None, 0, 0, .2, 2.4, .35, 'f4efe6', bev=.12)
sunny(grp((0, 0, .55), (0, 0, 0), 1.75)); puppy(grp((1.75, -1.3, .55), (0, 0, -.35), .95))
for k, t, s in (('console', -90, 1.0), ('ui', -18, .85), ('prompt', 54, .85), ('lab', 126, .9), ('mascot', 198, .6)):
    x, y = 5.1 * math.cos(math.radians(t)), 5.1 * math.sin(math.radians(t)); cyl(None, x, y, .2, 1.35, .25, 'f4efe6', bev=.1); g = grp((x, y, .45), (0, 0, 0), s * (.62 if k == 'console' else 1)); 
    if k != 'mascot': land(k, g)
    else: ball(g, 0, 0, 1.15, 1.15, 'ffc21f'); tube(g, [(0, 0, 2.25), (0, 0, 2.6)], .07, '55b04f'); [ball(g, q * .3, 0, 2.72, .31, '7cc943', (1.15, .5, .42)) for q in (-1, 1)]
    SIGN[k + '_foot'] = Vector((x, y - 1.5, .1))
softbox(1.3); cam((0, -20.5, 8.6), (0, -.3, 1.7), 37, sy=.02)
