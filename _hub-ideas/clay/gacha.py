# a capsule machine: turn the handle for a surprise, or open a capsule yourself
sky('ffffff', 'ffffff', .35); calm('f7f1e6', '2c4fd0', 'ffd9d0', '3b1a16'); stage('f0745c')
X = -1.2; box(None, X, 1.6, 0, 3.3, 2.5, 2.5, 'f7f1e6', .35); box(None, X, 1.6, 2.4, 3.6, 2.8, .32, 'd9412b', .14); box(None, X - .75, .32, .35, 1.0, .12, .85, '3b1a16', .1); cyl(None, X + .7, .3, .95, .55, .2, 'd9412b', rot=(pi / 2, 0, 0)).location.z = 1.4; box(None, X + .7, .12, 1.28, .95, .16, .24, 'f7f1e6', .08, (0, .5, 0))
gl = D.materials.new('glass'); gl.use_nodes = True; b = gl.node_tree.nodes['Principled BSDF'].inputs; b['Transmission Weight'].default_value = 1; b['Roughness'].default_value = .03; b['IOR'].default_value = 1.08; b['Coat Weight'].default_value = .6
bpy.ops.mesh.primitive_uv_sphere_add(radius=1.95, segments=64, ring_count=40, location=(X, 1.6, 4.45)); o = C.object; o.data.materials.append(gl); [setattr(p, 'use_smooth', True) for p in o.data.polygons]; cyl(None, X, 1.6, 6.2, .85, .3, 'd9412b')
pts = []
for i in range(900):
    p = Vector((R.uniform(-1.6, 1.6), R.uniform(-1.6, 1.6), R.uniform(-1.6, .55)))
    if p.length < 1.42 and all((p - q).length > .74 for q in pts): pts.append(p)
for i, p in enumerate(pts): ball(None, X + p.x, 1.6 + p.y, 4.45 + p.z, .39, ('ffc21f', 'f7f1e6', '2c4fd0', 'ffd9d0')[i % 4], wob=0)
sunny(grp((2.6, 1.4, 0), (0, 0, -.12), 1.75)); puppy(grp((5.0, .6, 0), (0, 0, -.4), 1.3))
for k, x, s, r_, c in (('console', -5.2, .62, 1.25, '2c4fd0'), ('ui', -2.3, .46, .95, 'ffc21f'), ('mascot', .3, .4, .95, 'f7f1e6'), ('prompt', 2.9, .46, .95, '2c4fd0'), ('lab', 5.5, .5, .95, 'ffc21f')):
    y = -2.2; bpy.ops.mesh.primitive_uv_sphere_add(radius=r_, segments=64, ring_count=32, location=(x, y, r_ * .62)); o = C.object; import bmesh; m = bmesh.new(); m.from_mesh(o.data); bmesh.ops.bisect_plane(m, geom=m.verts[:] + m.edges[:] + m.faces[:], plane_co=(0, 0, 0), plane_no=(0, 0, 1), clear_outer=True); m.to_mesh(o.data); m.free(); fin(o, c, None, 0, 0); q = o.modifiers.new('t', 'SOLIDIFY'); q.thickness = .09; o.scale.z = .62
    cyl(None, x, y, r_ * .5, r_ * .9, .06, 'f7f1e6', bev=.02); g = grp((x, y, r_ * .56), (0, 0, -x * .03), s)
    if k == 'mascot': ball(g, 0, 0, 1.2, 1.2, 'ffc21f'); tube(g, [(0, 0, 2.3), (0, 0, 2.7)], .08, '55b04f'); [ball(g, w * .33, 0, 2.85, .34, '7cc943', (1.15, .5, .42)) for w in (-1, 1)]; SIGN[k] = Vector((x, y, 2))
    else: land(k, g)
    SIGN[k + '_foot'] = Vector((x, y - 1.1, 0))
softbox(1.2); cam((0, -20, 5.6), (0, 0, 2.95), 39, sy=.0)
