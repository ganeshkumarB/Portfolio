# character select: five Sunnys, one for each part of the site
sky('ffffff', 'ffffff', .35); calm('f7f1e6', '4a7dff', 'cfdcff', '10162f'); stage('26356f')
def hat(k, g):
    if k == 'console': tube(g, [(-.98, 0, 1.25), (-.75, 0, 2.0), (0, 0, 2.28), (.75, 0, 2.0), (.98, 0, 1.25)], .07, 'f7f1e6'); [cyl(g, q * 1.0, 0, 1.0, .26, .22, '4a7dff', rot=(0, pi / 2, 0)) for q in (-1, 1)]; tube(g, [(.95, -.2, 1.0), (.75, -.85, .72), (.42, -1.02, .68)], .035, 'f7f1e6'); ball(g, .4, -1.02, .68, .08, '4a7dff')
    if k == 'ui': cyl(g, 0, 0, 1.95, .72, .42, '4a7dff'); box(g, .12, -.2, 2.36, .1, .5, .06, 'f7f1e6', .02, (0, 0, -.4))
    if k == 'mascot': puppy(grp((0, 0, 1.98), (0, 0, -.2), .62, g))
    if k == 'prompt': e = grp((.35, 0, 2.2), (0, 0, 0), 1, g); ball(e, 0, 0, .45, .55, 'f7f1e6', (1.15, .5, .8)); cyl(e, -.25, 0, -.2, .02, .35, 'f7f1e6', .16, .01); [ball(e, -.26 + j * .26, -.27, .46, .08, '4a7dff') for j in range(3)]
    if k == 'lab': cyl(g, 0, 0, 1.78, .84, .14, 'f7f1e6'); ball(g, 0, 0, 1.88, .74, '4a7dff'); cyl(g, 0, -.5, 2.2, .15, .95, 'f7f1e6', .19, .04, (.85, 0, 0))
for k, x, y, s in (('console', 0, -1.2, 1.35), ('ui', -3.8, .5, .98), ('mascot', 3.8, .5, .98), ('prompt', -7.1, 1.6, .92), ('lab', 7.1, 1.6, .92)):
    cyl(None, x, y, 0, 1.35 * s, .32, 'ffc21f' if k == 'console' else '3a4d94', bev=.12); g = grp((x, y, .32), (0, 0, -x * .035), s); before = set(D.objects); sunny(g)
    if k != 'prompt':
        for o in D.objects:
            if o not in before and o.parent == g and o.type in ('CURVE', 'MESH') and o.data.materials and o.data.materials[0].name in ('55b04f', '7cc943'): o.hide_render = True
    else:
        for o in D.objects:
            if o not in before and o.parent == g and o.data and getattr(o.data, 'materials', None) and o.data.materials and o.data.materials[0].name in ('55b04f', '7cc943'): o.hide_render = True
    hat(k, g); SIGN[k] = Vector((x, y, 3)); SIGN[k + '_foot'] = Vector((x, y - 1.35 * s, 0))
softbox(1.35); light('SPOT', (0, -7, 12), (0, -1, 1), 2500, 'fff0d0', .5); cam((0, -21, 5.2), (0, 0, 1.95), 42, sy=.04)
