# Part 3 - tower, city, river, evening sky, cameras, 10 s animation, Cycles settings
root = coll('Skyline Penthouse')
sc = bpy.context.scene
GZ = -220.0  # street level
FPS = 30
HAZE = (0.50, 0.36, 0.33)

# ------------------------------------------------------------- city facade material
m = pmat('City Facade', (0.03, 0.035, 0.045), 0.12); nt = m.node_tree
out = next(n for n in nt.nodes if n.type == 'OUTPUT_MATERIAL'); pb = bsdf(m)
tc = nt.nodes.new('ShaderNodeTexCoord'); geo = nt.nodes.new('ShaderNodeNewGeometry')
sp = nt.nodes.new('ShaderNodeSeparateXYZ'); nt.links.new(tc.outputs['Object'], sp.inputs[0])
sn = nt.nodes.new('ShaderNodeSeparateXYZ'); nt.links.new(geo.outputs['Normal'], sn.inputs[0])


def M(op, a, b=None, clamp=False):
    n = nt.nodes.new('ShaderNodeMath'); n.operation = op; n.use_clamp = clamp
    for i, v in enumerate((a, b)):
        if v is None:
            continue
        if isinstance(v, (int, float)):
            n.inputs[i].default_value = v
        else:
            nt.links.new(v, n.inputs[i])
    return n.outputs[0]


ax = M('ABSOLUTE', sn.outputs[0]); ay = M('ABSOLUTE', sn.outputs[1]); az = M('ABSOLUTE', sn.outputs[2])
hcoord = M('ADD', M('MULTIPLY', sp.outputs[0], ay), M('MULTIPLY', sp.outputs[1], ax))
cv = nt.nodes.new('ShaderNodeCombineXYZ'); nt.links.new(hcoord, cv.inputs[0]); nt.links.new(sp.outputs[2], cv.inputs[1])
br = nt.nodes.new('ShaderNodeTexBrick'); br.offset = 0.0
nt.links.new(cv.outputs[0], br.inputs['Vector'])
br.inputs['Color1'].default_value = (0, 0, 0, 1); br.inputs['Color2'].default_value = (1, 1, 1, 1)
br.inputs['Mortar'].default_value = (0, 0, 0, 1); br.inputs['Scale'].default_value = 1.0
br.inputs['Mortar Size'].default_value = 0.16; br.inputs['Mortar Smooth'].default_value = 0.0
br.inputs['Bias'].default_value = 0.0; br.inputs['Brick Width'].default_value = 1.3; br.inputs['Row Height'].default_value = 3.5
tint = nt.nodes.new('ShaderNodeAttribute'); tint.attribute_name = 'tint'
rnd_w = nt.nodes.new('ShaderNodeSeparateColor'); nt.links.new(br.outputs[0], rnd_w.inputs[0])
thr = M('ADD', M('MULTIPLY', tint.outputs['Fac'], 0.2), 0.76)             # roughly 5%..25% of windows lit per building
lit = M('GREATER_THAN', rnd_w.outputs[0], thr)
wall = M('LESS_THAN', az, 0.5)
is_win = M('SUBTRACT', 1.0, br.outputs[1], True)
is_win = M('MULTIPLY', is_win, M('GREATER_THAN', M('FLOORED_MODULO', sp.outputs[2], 3.5), 1.05))   # spandrel band below each window
lit = M('MULTIPLY', M('MULTIPLY', lit, wall), is_win)
wcol = ramp(nt, noise(nt, cv.outputs[0], 0.21, 0, 0.5), [(0.35, (1.0, 0.62, 0.30)), (0.55, (1.0, 0.80, 0.55)), (0.7, (0.80, 0.90, 1.0))])
gcol = ramp(nt, tint.outputs['Fac'], [(0.0, (0.02, 0.03, 0.045)), (0.5, (0.05, 0.05, 0.055)), (1.0, (0.10, 0.085, 0.07))])
frame = ramp(nt, tint.outputs['Fac'], [(0.0, (0.07, 0.07, 0.075)), (1.0, (0.28, 0.25, 0.22))])
base = mixc(nt, frame, gcol, is_win, 'MIX')
# aerial perspective
cam = nt.nodes.new('ShaderNodeCameraData')
hz = M('MULTIPLY', M('DIVIDE', cam.outputs['View Distance'], 5200.0, True), 0.9)
hzc = nt.nodes.new('ShaderNodeRGB'); hzc.outputs[0].default_value = (*HAZE, 1)
nt.links.new(mixc(nt, base, hzc.outputs[0], hz, 'MIX'), pb.inputs['Base Color'])
nt.links.new(M('ADD', M('MULTIPLY', is_win, -0.5), 0.6), pb.inputs['Roughness'])
nt.links.new(wcol, pb.inputs['Emission Color'])
wbright = M('ADD', M('MULTIPLY', noise(nt, cv.outputs[0], 0.37, 0, 0.5), 1.6), 0.25)
nt.links.new(M('MULTIPLY', M('MULTIPLY', lit, wbright), M('SUBTRACT', 1.0, M('MULTIPLY', hz, 0.6))), pb.inputs['Emission Strength'])
CITY = m

# ------------------------------------------------------------- ground / streets with moving traffic
m = pmat('City Ground', (0.02, 0.02, 0.022), 0.8); nt = m.node_tree; pb = bsdf(m)
tc = nt.nodes.new('ShaderNodeTexCoord'); sp = nt.nodes.new('ShaderNodeSeparateXYZ'); nt.links.new(tc.outputs['Object'], sp.inputs[0])
my = M('FLOORED_MODULO', M('ADD', sp.outputs[1], 50.0), 80.0)
mx_ = M('FLOORED_MODULO', M('ADD', sp.outputs[0], 47.5), 80.0)
sx = M('LESS_THAN', my, 20.0); sy = M('LESS_THAN', mx_, 20.0)
street = M('MAXIMUM', sx, sy)


def cars(along, lane, lo, hi, sign, tag):
    mp = nt.nodes.new('ShaderNodeMapping'); mp.name = 'traffic_' + tag
    cb = nt.nodes.new('ShaderNodeCombineXYZ'); nt.links.new(along, cb.inputs[0]); nt.links.new(lane, cb.inputs[1])
    nt.links.new(cb.outputs[0], mp.inputs['Vector'])
    mp.inputs['Scale'].default_value = (1 / 11.0, 1 / 3.3, 1)
    d = nt.driver_add(f'nodes["{mp.name}"].inputs[1].default_value', 0)
    d.driver.type = 'SCRIPTED'; d.driver.expression = f'frame*{sign * 13.0 / FPS / 11.0:.5f}'
    vo = nt.nodes.new('ShaderNodeTexVoronoi'); vo.voronoi_dimensions = '2D'
    nt.links.new(mp.outputs[0], vo.inputs['Vector']); vo.inputs['Scale'].default_value = 1.0
    dot = M('LESS_THAN', vo.outputs['Distance'], 0.17)
    inl = M('MULTIPLY', M('GREATER_THAN', lane, lo), M('LESS_THAN', lane, hi))
    return M('MULTIPLY', dot, inl)


hx = M('MULTIPLY', cars(sp.outputs[0], my, 11.0, 18.0, 1, 'xa'), sx)
tx = M('MULTIPLY', cars(sp.outputs[0], my, 2.0, 9.0, -1, 'xb'), sx)
hy = M('MULTIPLY', cars(sp.outputs[1], mx_, 2.0, 9.0, 1, 'ya'), sy)
ty = M('MULTIPLY', cars(sp.outputs[1], mx_, 11.0, 18.0, -1, 'yb'), sy)
heads = M('MAXIMUM', hx, hy); tails = M('MAXIMUM', tx, ty)
ecol = nt.nodes.new('ShaderNodeMix'); ecol.data_type = 'RGBA'
ecol.inputs[6].default_value = (1.0, 0.55, 0.25, 1); ecol.inputs[7].default_value = (1.0, 0.93, 0.8, 1)
nt.links.new(heads, ecol.inputs[0])
ecol2 = nt.nodes.new('ShaderNodeMix'); ecol2.data_type = 'RGBA'; ecol2.inputs[7].default_value = (1.0, 0.04, 0.02, 1)
nt.links.new(ecol.outputs[2], ecol2.inputs[6]); nt.links.new(tails, ecol2.inputs[0])
nt.links.new(ecol2.outputs[2], pb.inputs['Emission Color'])
est = M('ADD', M('ADD', M('MULTIPLY', heads, 40.0), M('MULTIPLY', tails, 14.0)), M('MULTIPLY', street, 0.35))
gcam = nt.nodes.new('ShaderNodeCameraData')
gfade = M('SUBTRACT', 1.0, M('DIVIDE', gcam.outputs['View Distance'], 3400.0, True))
nt.links.new(M('MULTIPLY', est, M('MULTIPLY', gfade, gfade)), pb.inputs['Emission Strength'])
ghz = nt.nodes.new('ShaderNodeRGB'); ghz.outputs[0].default_value = (*HAZE, 1)
gbase = nt.nodes.new('ShaderNodeRGB'); gbase.outputs[0].default_value = (0.02, 0.02, 0.022, 1)
nt.links.new(mixc(nt, gbase.outputs[0], ghz.outputs[0], M('DIVIDE', gcam.outputs['View Distance'], 5200.0, True), 'MIX'), pb.inputs['Base Color'])
GROUND = m

m = pmat('River Water', (0.012, 0.018, 0.025), 0.06); nt = m.node_tree
bump(m, noise(nt, coords(nt, (0.05, 0.02, 0.05)), 1.0, 5, 0.6), 0.25, 0.4)
RIVER = m
BEACON = emit('Aviation Beacon', (1.0, 0.05, 0.03), 60.0)

# ------------------------------------------------------------- geometry
CT = wipe('City', root)
tw = box('Tower_Shaft', (-5, -5, GZ), (30, 18, -0.45), CITY, CT)
tw.data.attributes.new('tint', 'FLOAT', 'FACE').data.foreach_set('value', [0.25] * 6)
box('Tower_Crown_Band', (-5.05, -5.05, -0.75), (30.05, 18.05, -0.45), MAT('Satin Black Steel'), CT)

rnd = random.Random(42)
V = []; Fc = []; T = []


def add_box(x0, y0, x1, y1, z0, z1, t):
    b = len(V)
    V.extend([(x0, y0, z0), (x1, y0, z0), (x1, y1, z0), (x0, y1, z0), (x0, y0, z1), (x1, y0, z1), (x1, y1, z1), (x0, y1, z1)])
    Fc.extend([(b + 4, b + 5, b + 6, b + 7), (b, b + 1, b + 5, b + 4), (b + 1, b + 2, b + 6, b + 5), (b + 2, b + 3, b + 7, b + 6), (b + 3, b, b + 4, b + 7)])
    T.extend([t] * 5)


beacons = []
NB = 46
for i in range(-NB, NB + 1):
    for j in range(-NB, NB + 1):
        bx0 = -27.5 + i * 80; by0 = -30 + j * 80          # block interior is 60 x 60
        if i == 0 and j == 0:
            continue
        if bx0 < -370 and bx0 + 60 > -570:                # river corridor
            continue
        cx, cy = bx0 + 30, by0 + 30
        dist = math.hypot(cx - 12, cy - 6)
        if dist > NB * 80:
            continue
        if dist < 900:
            lo, hi, p_super = 55, 250, 0.07
        elif dist < 1700:
            lo, hi, p_super = 28, 140, 0.015
        else:
            lo, hi, p_super = 10, 60, 0.0
        lots = [(bx0, by0, bx0 + 60, by0 + 60)] if rnd.random() < 0.55 else \
            [(bx0, by0, bx0 + 28, by0 + 60), (bx0 + 32, by0, bx0 + 60, by0 + 60)]
        for (lx0, ly0, lx1, ly1) in lots:
            if rnd.random() < 0.06:
                continue
            w = (lx1 - lx0) * rnd.uniform(0.62, 0.96); d = (ly1 - ly0) * rnd.uniform(0.55, 0.96)
            ox = lx0 + rnd.uniform(0, (lx1 - lx0) - w); oy = ly0 + rnd.uniform(0, (ly1 - ly0) - d)
            h = rnd.uniform(lo, hi) ** 1.0
            if rnd.random() < p_super:
                h = rnd.uniform(290, 420)
            if dist < 260:
                h = min(h, 150)                          # keep the immediate neighbours below the penthouse
            t = rnd.random()
            add_box(ox, oy, ox + w, oy + d, GZ, GZ + h, t)
            top = GZ + h
            if h > 90 and rnd.random() < 0.7:            # setback tiers / mechanical crown
                s = rnd.uniform(0.12, 0.24)
                h2 = h * rnd.uniform(0.08, 0.28)
                add_box(ox + w * s, oy + d * s, ox + w * (1 - s), oy + d * (1 - s), top, top + h2, t)
                top += h2
                if h > 240:
                    add_box(ox + w * 0.4, oy + d * 0.4, ox + w * 0.6, oy + d * 0.6, top, top + h * 0.12, t)
                    top += h * 0.12
            elif rnd.random() < 0.6:
                add_box(ox + w * 0.3, oy + d * 0.3, ox + w * 0.6, oy + d * 0.7, top, top + 4.5, t)
            if h > 200:
                beacons.append((ox + w / 2, oy + d / 2, top + 0.8))
city = mesh_obj('City_Buildings', V, Fc, CITY, CT)
city.data.attributes.new('tint', 'FLOAT', 'FACE').data.foreach_set('value', T)
for i, b in enumerate(beacons[:40]):
    sphere(f'Beacon_{i}', b, 0.8, BEACON, CT, seg=8)
E = 30000
mesh_obj('City_Ground', [(-E, -E, GZ), (E, -E, GZ), (E, E, GZ), (-E, E, GZ)], [(0, 1, 2, 3)], GROUND, CT)
mesh_obj('River', [(-560, -E, GZ + 0.4), (-380, -E, GZ + 0.4), (-380, E, GZ + 0.4), (-560, E, GZ + 0.4)], [(0, 1, 2, 3)], RIVER, CT)
for i, y in enumerate((-430, 370)):
    box(f'Bridge_{i}', (-585, y - 9, GZ + 9), (-355, y + 9, GZ + 11), MAT('Concrete'), CT)
    for k in range(5):
        box(f'Bridge_{i}_pier{k}', (-545 + k * 40, y - 6, GZ), (-541 + k * 40, y + 6, GZ + 9), MAT('Concrete'), CT)

# ------------------------------------------------------------- evening sky
w = sc.world or bpy.data.worlds.new('Evening Sky'); sc.world = w
try:
    w.use_nodes = True
except Exception:
    pass
nt = w.node_tree; nt.nodes.clear()
wo = nt.nodes.new('ShaderNodeOutputWorld'); bg = nt.nodes.new('ShaderNodeBackground')
sky = nt.nodes.new('ShaderNodeTexSky')
for st in ('MULTIPLE_SCATTERING', 'NISHITA', 'SINGLE_SCATTERING'):
    try:
        sky.sky_type = st; break
    except Exception:
        continue
SUN_AZ = math.radians(236.0)   # compass bearing of the sun (south-west)
SUN_EL = math.radians(3.2)
sky.sun_elevation = SUN_EL; sky.sun_rotation = SUN_AZ
for k, v in (('sun_size', math.radians(0.545)), ('sun_intensity', 1.0), ('altitude', 220.0),
             ('air_density', 1.0), ('aerosol_density', 2.2), ('dust_density', 2.2), ('ozone_density', 1.0), ('sun_disc', True)):
    if hasattr(sky, k):
        try:
            setattr(sky, k, v)
        except Exception:
            pass
# high cirrus streaks, lit warm from below
tcw = nt.nodes.new('ShaderNodeTexCoord'); spw = nt.nodes.new('ShaderNodeSeparateXYZ'); nt.links.new(tcw.outputs['Generated'], spw.inputs[0])
dz = M('ADD', M('MAXIMUM', spw.outputs[2], 0.0), 0.12)
cvw = nt.nodes.new('ShaderNodeCombineXYZ')
nt.links.new(M('DIVIDE', spw.outputs[0], dz), cvw.inputs[0]); nt.links.new(M('MULTIPLY', M('DIVIDE', spw.outputs[1], dz), 2.6), cvw.inputs[1])
cl = nt.nodes.new('ShaderNodeTexNoise'); cl.inputs['Scale'].default_value = 0.55; cl.inputs['Detail'].default_value = 7
cl.inputs['Roughness'].default_value = 0.62; cl.inputs['Distortion'].default_value = 0.6
nt.links.new(cvw.outputs[0], cl.inputs['Vector'])
cmask = ramp(nt, cl.outputs[0], [(0.52, (0, 0, 0)), (0.74, (1, 1, 1))])
up = M('MULTIPLY', M('GREATER_THAN', spw.outputs[2], 0.015), M('MULTIPLY', spw.outputs[2], 6.0, True))
cfac = M('MULTIPLY', M('MULTIPLY', cmask, up), 0.55)
ccol = nt.nodes.new('ShaderNodeRGB'); ccol.outputs[0].default_value = (1.0, 0.42, 0.24, 1)
skyc = mixc(nt, sky.outputs[0], ccol.outputs[0], cfac, 'MIX')
nt.links.new(skyc, bg.inputs[0]); bg.inputs[1].default_value = 0.09
nt.links.new(bg.outputs[0], wo.inputs[0])

# ------------------------------------------------------------- cameras + animation
CM = wipe('Cameras', root)
sc.render.fps = FPS; sc.frame_start = 1; sc.frame_end = 10 * FPS
try:
    bpy.context.preferences.edit.keyframe_new_interpolation_type = 'LINEAR'
except Exception:
    pass
for mk in list(sc.timeline_markers):
    sc.timeline_markers.remove(mk)


def shot(name, f0, f1, p0, p1, t0, t1, lens, fstop):
    cd = bpy.data.cameras.new(name); cd.lens = lens; cd.sensor_width = 36; cd.clip_start = 0.05; cd.clip_end = 40000
    cam = bpy.data.objects.new(name, cd); CM.objects.link(cam)
    tgt = bpy.data.objects.new(name + '_Target', None); CM.objects.link(tgt); tgt.empty_display_size = 0.3
    con = cam.constraints.new('TRACK_TO'); con.target = tgt; con.track_axis = 'TRACK_NEGATIVE_Z'; con.up_axis = 'UP_Y'
    cd.dof.use_dof = True; cd.dof.focus_object = tgt; cd.dof.aperture_fstop = fstop
    for f, p, t in ((f0, p0, t0), (f1, p1, t1)):
        cam.location = p; cam.keyframe_insert('location', frame=f)
        tgt.location = t; tgt.keyframe_insert('location', frame=f)
    mk = sc.timeline_markers.new(name, frame=f0); mk.camera = cam
    return cam


c1 = shot('Shot1_Establishing', 1, 60, (-46, -58, 13.5), (-43, -55.5, 13.9), (14, 6, 2.0), (14, 6, 2.0), 30, 8.0)
c2 = shot('Shot2_Living_Dolly', 61, 150, (10.2, 0.9, 1.5), (9.7, 3.5, 1.5), (4.0, 9.2, 1.5), (4.0, 9.2, 1.55), 22, 4.0)
c3 = shot('Shot3_Kitchen_Dining', 151, 240, (11.9, 2.4, 1.5), (14.3, 3.0, 1.5), (23.5, 5.6, 1.2), (24.5, 5.6, 1.2), 28, 4.0)
c4 = shot('Shot4_Hero_Skyline', 241, 300, (12.2, 10.1, 1.7), (11.4, 9.6, 1.75), (1.5, 1.5, 2.3), (1.5, 1.5, 2.4), 18, 5.6)
sc.camera = c1

# ------------------------------------------------------------- render settings
r = sc.render
r.engine = 'CYCLES'
r.resolution_x = 3840; r.resolution_y = 1634; r.resolution_percentage = 100
r.use_motion_blur = True
try:
    r.motion_blur_shutter = 0.5
except Exception:
    pass
r.filepath = '//render/skyline_penthouse_'
r.image_settings.file_format = 'PNG'
cy = sc.cycles
cy.device = 'GPU'
cy.samples = 384; cy.use_adaptive_sampling = True; cy.adaptive_threshold = 0.02
cy.use_denoising = True
try:
    cy.denoiser = 'OPENIMAGEDENOISE'
except Exception:
    pass
cy.max_bounces = 10; cy.diffuse_bounces = 5; cy.glossy_bounces = 6; cy.transmission_bounces = 12; cy.transparent_max_bounces = 24
cy.caustics_reflective = False; cy.caustics_refractive = False
cy.sample_clamp_indirect = 8.0
cy.preview_samples = 48
try:
    r.use_persistent_data = True
except Exception:
    pass
vs = sc.view_settings
for vt in ('Filmic', 'AgX'):
    try:
        vs.view_transform = vt; break
    except Exception:
        continue
for lk in ('Medium High Contrast', 'Filmic - Medium High Contrast', 'AgX - Medium High Contrast'):
    try:
        vs.look = lk; break
    except Exception:
        continue
vs.exposure = 0.0
sc.unit_settings.system = 'METRIC'
