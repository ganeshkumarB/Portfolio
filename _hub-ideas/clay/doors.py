# five doors, Sunny holds the big one open
sky('ffffff', 'ffffff', .35); calm('f7f2e8', 'd98a3d', 'fbe3c0', '3a2c22'); stage('f1e4cf', 30); box(None, 0, 2.4, 0, 40, .5, 16, 'efe0c8', .05, wob=.03)
for k, x, w, h, c, s in (('console', -4.6, 3.7, 4.3, 'e59a45', .95), ('ui', 1.1, 2.1, 2.5, '3f7f74', .62), ('mascot', 3.75, 2.1, 2.5, 'd9654a', .5), ('prompt', 6.4, 2.1, 2.5, '3e5fb8', .62), ('lab', 9.05, 2.1, 2.5, '7a5aa8', .66)):
    r_ = w / 2; box(None, x, 2.14, 0, w + .36, .16, h - r_ + .02, 'fbf6ec', .03); cyl(None, x, 2.12, 0, r_ + .18, .16, 'fbf6ec', bev=.03, rot=(pi / 2, 0, 0), wob=0).location.z = h - r_; box(None, x, 2.035, 0, w, .12, h - r_ + .05, c, .01); cyl(None, x, 2.05, 0, r_, .12, c, bev=.01, rot=(pi / 2, 0, 0), wob=0).location.z = h - r_
    e = grp((x - r_ - .08, 1.95, 0), (0, 0, -1.92 if k == 'console' else -1.92)); box(e, r_, 0, 0, w * .97, .14, h - r_, 'fbf6ec', .03); cyl(e, r_, 0, 0, r_ * .97, .15, 'fbf6ec', bev=.03, rot=(pi / 2, 0, 0), wob=0).location.z = h - r_; ball(e, w * .85, .14, h * .38, .1, 'ffc21f'); box(None, x, .7, 0, w * .9, 2.2, .1, c, .04)
    g = grp((x, 1.1, .1), (0, 0, -x * .02), s)
    if k == 'mascot': ball(g, 0, 0, 1.3, 1.3, 'ffc21f'); tube(g, [(0, 0, 2.5), (0, 0, 2.95)], .09, '55b04f'); [ball(g, q * .36, 0, 3.1, .38, '7cc943', (1.15, .5, .42)) for q in (-1, 1)]; SIGN[k] = Vector((x, 1, 2))
    else: land(k, g)
    SIGN[k + '_foot'] = Vector((x, -.55, 0))
sunny(grp((-1.75, -.9, 0), (0, 0, .12), 1.2)); puppy(grp((-.35, -1.6, 0), (0, 0, .15), .85)); softbox(1.15); cam((1.75, -20, 4.2), (1.75, 0, 2.9), 38, sy=.035)
