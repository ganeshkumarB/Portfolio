# Sunny opens up like a jar and the work comes out
import bmesh
sky('ffffff', 'ffffff', .35); calm('3d6df2', 'f4efe6', 'cfdcfb', '27304a'); stage('dfe6f5'); g = grp((2.1, 0, 0), (0, 0, -.06), 2.0); sunny(g); C.view_layer.update()
body = next(o for o in D.objects if o.name.startswith('SUNNY_BODY') and o.type == 'MESH'); body.modifiers.clear(); mw = body.matrix_world.copy(); cut = Vector((0, 0, 3.05)); lid = body.copy(); lid.data = body.data.copy(); S.collection.objects.link(lid); inv = mw.inverted(); co = inv @ cut; no = (mw.to_3x3().transposed() @ Vector((0, 0, 1))).normalized()
for o, up in ((body, False), (lid, True)): b = bmesh.new(); b.from_mesh(o.data); bmesh.ops.bisect_plane(b, geom=b.verts[:] + b.edges[:] + b.faces[:], plane_co=co, plane_no=no, clear_inner=up, clear_outer=not up); b.to_mesh(o.data); b.free(); m = o.modifiers.new('s', 'SOLIDIFY'); m.thickness = .10 / max(1e-6, mw.to_scale().x); m.offset = -1
none = D.materials.new('none'); none.use_nodes = True; nt = none.node_tree; nt.links.new(nt.nodes.new('ShaderNodeBsdfTransparent').outputs[0], nt.nodes['Material Output'].inputs[0])   # the brows sit where the lid was
for o in D.objects:
    for q in o.material_slots:
        if q.material and 'BROW' in q.material.name.upper(): q.material = none
h = grp((2.1, 0, 3.05)); C.view_layer.update(); lid.parent = None; lid.matrix_world = mw; tops = [o for o in D.objects if o.parent == g and (o.type == 'CURVE' or (o.type == 'MESH' and (o.matrix_world @ Vector(o.bound_box[0])).z > 3.6))]
for o in [lid] + tops: w = o.matrix_world.copy(); o.parent = h; o.matrix_parent_inverse = h.matrix_world.inverted(); o.matrix_world = w
h.location = (3.95, .5, 5.55); h.rotation_euler = (.05, .55, 0); cyl(None, 2.1, 0, 2.62, 1.45, .1, 'e08a1c')
for k, x, y, z, s, rz in (('zobot', 1.15, .1, 3.0, .50, .15), ('console', 2.05, .5, 3.35, .60, -.05), ('dsys', 3.0, .1, 2.95, .48, -.2), ('ui', -.1, -.4, 5.35, .44, .3), ('prompt', .95, .2, 6.45, .46, .15), ('lab', -.75, 0, 3.75, .44, .25)): land(k, grp((x, y, z), (.12, .08 * (2 - x), rz), s))
puppy(grp((5.3, -1.2, 0), (0, 0, -.5), 1.35)); softbox(1.25); cam((0, -19, 4.2), (0, 0, 3.75), 42.5)
SIGN['mascot'] = Vector((5.3, -1.2, 1.9))
