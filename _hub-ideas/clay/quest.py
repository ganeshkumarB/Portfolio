# a small game: walk Sunny along the path, one star for every case study
sky('ffffff', 'ffffff', .35); calm('3b8f7f', 'f5efe2', 'dcefe8', '20453f'); stage('cfe6de')
Q = [(-7.6, -3.2), (-4.4, -3.7), (-1.0, -3.0), (2.3, -3.5), (5.6, -2.6), (7.0, .4), (4.2, 2.1), (.6, 1.7), (-2.9, 2.5)]; tube(None, [(x, y, .02) for x, y in Q], .42, 'f8f4ea', flat=.10)
def star(x, y, z, s, c):
    n = [(s * (1 if j % 2 == 0 else .5) * math.sin(j * pi / 5), s * (1 if j % 2 == 0 else .5) * math.cos(j * pi / 5)) for j in range(10)]; me = D.meshes.new('q'); me.from_pydata([(a_, -.09, b_) for a_, b_ in n] + [(a_, .09, b_) for a_, b_ in n], [], [list(range(9, -1, -1)), list(range(10, 20))] + [(j, (j + 1) % 10, (j + 1) % 10 + 10, j + 10) for j in range(10)]); o = D.objects.new('q', me); S.collection.objects.link(o); fin(o, c, None, .05, 0); o.location = (x, y, z)
for i, (k, (x, y)) in enumerate(zip(('console', 'zobot', 'dsys', 'reports', 'brand', 'outbound', 'feedback'), Q[2:])): cyl(None, x, y, 0, 1.25, .28, 'f8f4ea', bev=.1); land(k, grp((x, y + .15, .28), (0, 0, 0), .62)); star(x, y + .1, .28 + TOP[k] * .62 + .5, .30, 'ffc21f' if i < 2 else 'f8f4ea'); SIGN[k + '_foot'] = Vector((x, y - 1.3, 0))
sunny(grp((-6.2, -3.6, .06), (0, 0, .15), 1.25)); puppy(grp((-3.4, -4.4, .02), (0, 0, .2), 1.0)); softbox(1.25); cam((0, -20, 10.5), (0, -.2, .8), 39, sy=.05)
