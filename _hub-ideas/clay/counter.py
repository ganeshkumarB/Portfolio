# Sunny and Puppy ask what you would like to see
sky('ffffff', 'ffffff', .35); calm('f6f1e7', '3d6df2', 'ffffff', '1e2a55'); stage('4a79f3')
sunny(grp((-1.0, 2.0, 0), (0, 0, -.05), 1.95)); puppy(grp((2.3, 1.5, 0), (0, 0, -.35), 1.6))
for k, x, w, h, s in (('console', -5.6, 1.75, 1.0, .82), ('ui', -2.3, 1.2, .55, .66), ('mascot', .5, 1.2, .55, .5), ('prompt', 3.3, 1.2, .55, .66), ('lab', 6.1, 1.2, .55, .66)):
    cyl(None, x, -2.0, 0, w, h, 'f6f1e7', bev=.12); g = grp((x, -2.0, h), (0, 0, -x * .025), s)
    if k == 'mascot': ball(g, 0, 0, 1.0, .95, 'ffc21f'); MAP.pop(GREEN, None); tube(g, [(0, 0, 1.9), (0, 0, 2.2)], .06, GREEN); [ball(g, q * .26, 0, 2.3, .27, '7cc943', (1.15, .5, .42)) for q in (-1, 1)]; SIGN[k] = Vector((x, -2, 2)); SIGN[k + '_foot'] = Vector((x, -3.2, 0))
    else: land(k, g)
    SIGN[k + '_foot'] = Vector((x, -2.0 - w, 0))
MAP[YEL] = 'ffffff'; softbox(1.2); cam((0, -19, 5.6), (0, 0, 2.55), 38.5, sy=.02)
