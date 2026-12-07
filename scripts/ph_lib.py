"""Shared helpers for the Skyline Penthouse build (Blender 5.x)."""
import bpy, bmesh, math, random
from mathutils import Vector, Matrix, Euler


def coll(name, parent=None):
    c = bpy.data.collections.get(name)
    if c is None:
        c = bpy.data.collections.new(name)
        (parent or bpy.context.scene.collection).children.link(c)
    return c


def wipe(name, parent=None):
    c = coll(name, parent)
    for o in list(c.objects):
        bpy.data.objects.remove(o, do_unlink=True)
    return c


def autosmooth(me, ang=35):
    bm = bmesh.new(); bm.from_mesh(me)
    lim = math.radians(ang)
    for f in bm.faces:
        f.smooth = True
    for e in bm.edges:
        if len(e.link_faces) == 2:
            e.smooth = e.calc_face_angle(0.0) < lim
    bm.to_mesh(me); bm.free()


def mesh_obj(name, verts, faces, mat, c):
    me = bpy.data.meshes.new(name); me.from_pydata(verts, [], faces); me.update()
    o = bpy.data.objects.new(name, me); c.objects.link(o)
    if mat:
        me.materials.append(mat)
    return o


def box(name, p0, p1, mat, c, bevel=0.0, seg=2):
    x0, y0, z0 = p0; x1, y1, z1 = p1
    hx, hy, hz = abs(x1 - x0) / 2, abs(y1 - y0) / 2, abs(z1 - z0) / 2
    v = [(-hx, -hy, -hz), (hx, -hy, -hz), (hx, hy, -hz), (-hx, hy, -hz),
         (-hx, -hy, hz), (hx, -hy, hz), (hx, hy, hz), (-hx, hy, hz)]
    f = [(0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)]
    o = mesh_obj(name, v, f, mat, c)
    o.location = ((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2)
    if bevel > 0:
        m = o.modifiers.new('Bevel', 'BEVEL'); m.width = bevel; m.segments = seg
        for p in o.data.polygons:
            p.use_smooth = True
        o.modifiers.new('WN', 'WEIGHTED_NORMAL')
    return o


def soft(name, p0, p1, mat, c, r=0.06, sub=2):
    """Upholstered / cushion-like rounded box."""
    o = box(name, p0, p1, mat, c)
    m = o.modifiers.new('Bevel', 'BEVEL'); m.width = r; m.segments = 3
    s = o.modifiers.new('Sub', 'SUBSURF'); s.levels = sub; s.render_levels = sub
    for p in o.data.polygons:
        p.use_smooth = True
    return o


def cyl(name, base, r, h, mat, c, seg=32, r2=None, axis='Z'):
    bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=True, cap_tris=False, segments=seg,
                          radius1=r, radius2=(r if r2 is None else r2), depth=h)
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); autosmooth(me)
    o = bpy.data.objects.new(name, me); c.objects.link(o)
    if mat:
        me.materials.append(mat)
    x, y, z = base
    if axis == 'Z':
        o.location = (x, y, z + h / 2)
    elif axis == 'X':
        o.rotation_euler = (0, math.pi / 2, 0); o.location = (x + h / 2, y, z)
    else:
        o.rotation_euler = (-math.pi / 2, 0, 0); o.location = (x, y + h / 2, z)
    return o


def sphere(name, loc, r, mat, c, scale=(1, 1, 1), seg=32):
    bm = bmesh.new()
    bmesh.ops.create_uvsphere(bm, u_segments=seg, v_segments=seg // 2, radius=r)
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    for p in me.polygons:
        p.use_smooth = True
    o = bpy.data.objects.new(name, me); c.objects.link(o)
    if mat:
        me.materials.append(mat)
    o.location = loc; o.scale = scale
    return o


def prism(name, pts_xz, y0, y1, mat, c):
    """Extrude a 4-point XZ outline along Y."""
    vs = [(x, y0, z) for x, z in pts_xz] + [(x, y1, z) for x, z in pts_xz]
    fs = [(0, 1, 2, 3), (7, 6, 5, 4), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)]
    return mesh_obj(name, vs, fs, mat, c)


# ----------------------------------------------------------------- materials
def pmat(name, color=(0.8, 0.8, 0.8), rough=0.5, metal=0.0, trans=0.0, ior=1.45,
         coat=0.0, emis=None, estr=0.0, sheen=0.0):
    m = bpy.data.materials.get(name)
    if m:
        bpy.data.materials.remove(m)
    m = bpy.data.materials.new(name)
    try:
        m.use_nodes = True
    except Exception:
        pass
    nt = m.node_tree
    b = next((n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED'), None)
    if b is None:
        out = nt.nodes.new('ShaderNodeOutputMaterial'); b = nt.nodes.new('ShaderNodeBsdfPrincipled')
        nt.links.new(b.outputs[0], out.inputs[0])

    def S(k, v):
        if k in b.inputs:
            b.inputs[k].default_value = v
    S('Base Color', (*color, 1)); S('Roughness', rough); S('Metallic', metal)
    S('Transmission Weight', trans); S('IOR', ior); S('Coat Weight', coat); S('Sheen Weight', sheen)
    if emis:
        S('Emission Color', (*emis, 1)); S('Emission Strength', estr)
    m.diffuse_color = (*color, 1); m.roughness = rough; m.metallic = metal
    return m


def bsdf(m):
    return next(n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED')


def MAT(n):
    return bpy.data.materials[n]


def coords(nt, scale=(1, 1, 1), rot=(0, 0, 0), kind='Object'):
    tc = nt.nodes.new('ShaderNodeTexCoord'); mp = nt.nodes.new('ShaderNodeMapping')
    mp.inputs['Scale'].default_value = scale; mp.inputs['Rotation'].default_value = rot
    nt.links.new(tc.outputs[kind], mp.inputs['Vector'])
    return mp.outputs['Vector']


def noise(nt, vec, scale=5.0, detail=6.0, rough=0.55, dist=0.0):
    n = nt.nodes.new('ShaderNodeTexNoise')
    for k, v in (('Scale', scale), ('Detail', detail), ('Roughness', rough), ('Distortion', dist)):
        if k in n.inputs:
            n.inputs[k].default_value = v
    nt.links.new(vec, n.inputs['Vector'])
    return n.outputs[0]


def ramp(nt, fac, stops):
    r = nt.nodes.new('ShaderNodeValToRGB'); el = r.color_ramp.elements
    el[0].position = stops[0][0]; el[0].color = (*stops[0][1], 1)
    el[1].position = stops[-1][0]; el[1].color = (*stops[-1][1], 1)
    for p, cv in stops[1:-1]:
        e = el.new(p); e.color = (*cv, 1)
    nt.links.new(fac, r.inputs[0])
    return r.outputs[0]


def mixc(nt, a, b, fac=1.0, mode='MULTIPLY'):
    mx = nt.nodes.new('ShaderNodeMix'); mx.data_type = 'RGBA'; mx.blend_type = mode
    if isinstance(fac, (int, float)):
        mx.inputs[0].default_value = fac
    else:
        nt.links.new(fac, mx.inputs[0])
    nt.links.new(a, mx.inputs[6]); nt.links.new(b, mx.inputs[7])
    return mx.outputs[2]


def bump(m, height, strength=0.3, dist=0.01):
    nt = m.node_tree; bn = nt.nodes.new('ShaderNodeBump')
    bn.inputs['Strength'].default_value = strength; bn.inputs['Distance'].default_value = dist
    nt.links.new(height, bn.inputs['Height']); nt.links.new(bn.outputs[0], bsdf(m).inputs['Normal'])


def fabric(name, color, rough=0.9, weave=900.0, strength=0.25):
    m = pmat(name, color, rough, sheen=0.25); nt = m.node_tree
    n = noise(nt, coords(nt), weave, 2, 0.5)
    bump(m, n, strength, 0.002)
    v = ramp(nt, noise(nt, coords(nt), 6, 4, 0.5), [(0.3, tuple(c * 0.9 for c in color)), (0.7, color)])
    nt.links.new(v, bsdf(m).inputs['Base Color'])
    return m


def emit(name, color, strength):
    m = bpy.data.materials.get(name)
    if m:
        bpy.data.materials.remove(m)
    m = bpy.data.materials.new(name)
    try:
        m.use_nodes = True
    except Exception:
        pass
    nt = m.node_tree; nt.nodes.clear()
    out = nt.nodes.new('ShaderNodeOutputMaterial'); e = nt.nodes.new('ShaderNodeEmission')
    e.inputs[0].default_value = (*color, 1); e.inputs[1].default_value = strength
    nt.links.new(e.outputs[0], out.inputs[0])
    m.diffuse_color = (*color, 1)
    return m


def light(name, kind, loc, energy, c, color=(1.0, 0.78, 0.55), size=0.1, rot=(0, 0, 0), spot=None, size_y=None):
    ld = bpy.data.lights.new(name, kind); ld.energy = energy; ld.color = color
    if kind == 'AREA':
        ld.size = size
        if size_y:
            ld.shape = 'RECTANGLE'; ld.size_y = size_y
    elif kind in ('POINT', 'SPOT'):
        ld.shadow_soft_size = size
    if kind == 'SPOT' and spot:
        ld.spot_size = math.radians(spot); ld.spot_blend = 0.6
    o = bpy.data.objects.new(name, ld); c.objects.link(o)
    o.location = loc; o.rotation_euler = rot
    return o


def tube(name, pts, r, mat, c, res=12, bezier=True):
    cu = bpy.data.curves.new(name, 'CURVE'); cu.dimensions = '3D'
    cu.bevel_depth = r; cu.bevel_resolution = 4; cu.use_fill_caps = True; cu.resolution_u = res
    if bezier:
        sp = cu.splines.new('BEZIER'); sp.bezier_points.add(len(pts) - 1)
        for bp, p in zip(sp.bezier_points, pts):
            bp.co = p; bp.handle_left_type = 'AUTO'; bp.handle_right_type = 'AUTO'
    else:
        sp = cu.splines.new('POLY'); sp.points.add(len(pts) - 1)
        for q, p in zip(sp.points, pts):
            q.co = (*p, 1)
    o = bpy.data.objects.new(name, cu); c.objects.link(o)
    if mat:
        cu.materials.append(mat)
    return o


def group(name, objs, loc, rotz, c):
    e = bpy.data.objects.new(name, None); c.objects.link(e); e.empty_display_size = 0.15
    for o in objs:
        o.parent = e
    e.location = loc; e.rotation_euler = (0, 0, rotz)
    return e


def leaves(name, centers, radii, n, mat, c, size=0.09, seed=1):
    rnd = random.Random(seed); vs = []; fs = []
    rx, ry, rz = radii
    for i in range(n):
        cx, cy, cz = rnd.choice(centers)
        u = rnd.uniform(-1, 1); th = rnd.uniform(0, 2 * math.pi); rr = rnd.uniform(0.45, 1.0)
        s = math.sqrt(1 - u * u)
        p = Vector((cx + rx * rr * s * math.cos(th), cy + ry * rr * s * math.sin(th), cz + rz * rr * u))
        d = Vector((rnd.uniform(-1, 1), rnd.uniform(-1, 1), rnd.uniform(-0.6, 0.5))).normalized()
        side = d.cross(Vector((0, 0, 1)))
        if side.length < 1e-3:
            side = Vector((1, 0, 0))
        side = (side.normalized() + Vector((0, 0, rnd.uniform(-0.5, 0.5)))).normalized()
        L = size * rnd.uniform(0.7, 1.3); W = L * 0.4
        b = len(vs)
        vs += [p, p + d * L * 0.5 + side * W * 0.5, p + d * L, p + d * L * 0.5 - side * W * 0.5]
        fs.append((b, b + 1, b + 2, b + 3))
    o = mesh_obj(name, [tuple(v) for v in vs], fs, mat, c)
    for pl in o.data.polygons:
        pl.use_smooth = True
    return o
