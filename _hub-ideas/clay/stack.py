# Sunny balances everything on one head
sky('ffffff', 'ffffff', .35); calm('6a55d9', 'f6f1e7', 'ddd6fa', '2b2352'); stage('cbbff3')
X = 3.0; sunny(grp((X, 0, 0), (0, .03, -.08), 1.75)); z = 3.55
for o in D.objects:
    if o.type == 'CURVE' and o.parent and abs(o.matrix_world.translation.x) >= 0 and o.data.materials and o.data.materials[0].name == '55b04f': o.hide_render = True
for o in D.objects:
    if o.type == 'MESH' and o.data.materials and o.data.materials[0] and o.data.materials[0].name == '7cc943': o.hide_render = True
cyl(None, X, 0, z - .1, 1.15, .18, 'f6f1e7', bev=.08); z += .08
for k, s, dx, r, h, plate in (('console', .62, 0, .05, 1.98, 1.0), ('ui', .60, .10, -.12, .62, .9), ('lab', .52, -.08, .1, 1.0, .75), ('prompt', .48, .06, -.08, 1.0, 0)):
    land(k, grp((X + dx, 0, z), (0, r * .35, r), s)); z += h
    if plate: cyl(None, X + dx * .5, 0, z, plate, .13, 'f6f1e7', bev=.06); z += .13
puppy(grp((6.0, -1.2, 0), (0, 0, -.45), 1.35)); softbox(1.3); cam((0, -21, 5.2), (0, 0, 4.15), 40)
