# Part 1 - materials, structure, glazing, balustrades, stair
root = coll('Skyline Penthouse')
random.seed(7)

# ------------------------------------------------------------- materials
m = pmat('Oak Floor', (0.58, 0.43, 0.28), 0.34); nt = m.node_tree
br = nt.nodes.new('ShaderNodeTexBrick'); nt.links.new(coords(nt), br.inputs['Vector'])
br.inputs['Color1'].default_value = (0.63, 0.48, 0.32, 1); br.inputs['Color2'].default_value = (0.52, 0.38, 0.24, 1)
br.inputs['Mortar'].default_value = (0.2, 0.13, 0.08, 1); br.inputs['Scale'].default_value = 1.0
br.inputs['Mortar Size'].default_value = 0.0015; br.inputs['Brick Width'].default_value = 2.4
br.inputs['Row Height'].default_value = 0.19
g = ramp(nt, noise(nt, coords(nt, (1.2, 38, 2)), 1.0, 8, 0.6, 0.6), [(0.25, (0.72, 0.72, 0.72)), (0.75, (1, 1, 1))])
nt.links.new(mixc(nt, br.outputs[0], g), bsdf(m).inputs['Base Color'])
bump(m, br.outputs[1], 0.15, 0.002)
nt.links.new(ramp(nt, noise(nt, coords(nt, (0.8, 0.8, 0.8)), 1.0, 5, 0.6), [(0.3, (0.26, 0.26, 0.26)), (0.7, (0.42, 0.42, 0.42))]), bsdf(m).inputs['Roughness'])
bsdf(m).inputs['Coat Weight'].default_value = 0.12

m = pmat('Walnut Panel', (0.19, 0.105, 0.055), 0.38); nt = m.node_tree
g = ramp(nt, noise(nt, coords(nt, (22, 22, 0.9)), 1.3, 8, 0.6, 1.4),
         [(0.2, (0.09, 0.05, 0.027)), (0.55, (0.19, 0.105, 0.055)), (0.9, (0.29, 0.165, 0.09))])
nt.links.new(g, bsdf(m).inputs['Base Color'])

m = pmat('Walnut Flat', (0.19, 0.105, 0.055), 0.36); nt = m.node_tree
g = ramp(nt, noise(nt, coords(nt, (0.9, 22, 22)), 1.3, 8, 0.6, 1.4),
         [(0.2, (0.09, 0.05, 0.027)), (0.55, (0.19, 0.105, 0.055)), (0.9, (0.29, 0.165, 0.09))])
nt.links.new(g, bsdf(m).inputs['Base Color'])

m = pmat('Calacatta Marble', (0.9, 0.89, 0.87), 0.1, coat=0.3); nt = m.node_tree
n1 = noise(nt, coords(nt, (0.55, 0.55, 0.55), (0.5, 0.3, 0.8)), 1.0, 10, 0.62, 2.6)
ab = nt.nodes.new('ShaderNodeMath'); ab.operation = 'SUBTRACT'; ab.inputs[1].default_value = 0.5
nt.links.new(n1, ab.inputs[0])
ab2 = nt.nodes.new('ShaderNodeMath'); ab2.operation = 'ABSOLUTE'; nt.links.new(ab.outputs[0], ab2.inputs[0])
v = ramp(nt, ab2.outputs[0], [(0.0, (0.33, 0.31, 0.28)), (0.012, (0.62, 0.58, 0.5)), (0.04, (0.9, 0.89, 0.87))])
cl = ramp(nt, noise(nt, coords(nt, (0.25, 0.25, 0.25)), 1.0, 4, 0.5, 0.5), [(0.3, (0.86, 0.85, 0.83)), (0.7, (1, 1, 1))])
nt.links.new(mixc(nt, v, cl), bsdf(m).inputs['Base Color'])

m = pmat('Travertine', (0.72, 0.64, 0.52), 0.48); nt = m.node_tree
wv = nt.nodes.new('ShaderNodeTexWave'); wv.bands_direction = 'Z'
wv.inputs['Scale'].default_value = 0.9; wv.inputs['Distortion'].default_value = 9.0; wv.inputs['Detail'].default_value = 6.0
nt.links.new(coords(nt), wv.inputs['Vector'])
c1 = ramp(nt, wv.outputs[0], [(0.0, (0.69, 0.61, 0.49)), (0.5, (0.74, 0.66, 0.54)), (1.0, (0.78, 0.71, 0.60))])
nt.links.new(c1, bsdf(m).inputs['Base Color'])
bump(m, noise(nt, coords(nt, (60, 60, 14)), 1.0, 6, 0.7), 0.25, 0.003)

m = pmat('Plaster White', (0.84, 0.82, 0.78), 0.72); nt = m.node_tree
bump(m, noise(nt, coords(nt), 90, 4, 0.6), 0.06, 0.002)
m = pmat('Concrete', (0.5, 0.49, 0.47), 0.75); nt = m.node_tree
nt.links.new(ramp(nt, noise(nt, coords(nt), 0.8, 8, 0.6), [(0.3, (0.42, 0.41, 0.4)), (0.7, (0.56, 0.55, 0.53))]),
              bsdf(m).inputs['Base Color'])
pmat('Brushed Brass', (0.78, 0.57, 0.28), 0.32, metal=1.0)
pmat('Satin Black Steel', (0.018, 0.018, 0.02), 0.42, metal=1.0)

m = pmat('Low-Iron Glass', (1, 1, 1), 0.0, trans=1.0, ior=1.5); nt = m.node_tree
out = next(n for n in nt.nodes if n.type == 'OUTPUT_MATERIAL')
lp = nt.nodes.new('ShaderNodeLightPath'); tr = nt.nodes.new('ShaderNodeBsdfTransparent')
tr.inputs[0].default_value = (0.95, 0.98, 0.97, 1)
mx = nt.nodes.new('ShaderNodeMixShader')
nt.links.new(lp.outputs['Is Shadow Ray'], mx.inputs[0]); nt.links.new(bsdf(m).outputs[0], mx.inputs[1])
nt.links.new(tr.outputs[0], mx.inputs[2]); nt.links.new(mx.outputs[0], out.inputs['Surface'])
m.diffuse_color = (0.7, 0.85, 0.9, 0.18)
try:
    m.use_raytrace_refraction = True
except Exception:
    pass

MO, MW, MWF, MM, MT, MP, MC, MB, MS, MG = [MAT(n) for n in (
    'Oak Floor', 'Walnut Panel', 'Walnut Flat', 'Calacatta Marble', 'Travertine', 'Plaster White', 'Concrete',
    'Brushed Brass', 'Satin Black Steel', 'Low-Iron Glass')]

# ------------------------------------------------------------- structure
S = wipe('Structure', root)
box('Slab_Main', (-5, -5, -0.45), (30, 18, -0.05), MC, S)
box('Floor_Oak_Main', (0, 0, -0.05), (30, 18, 0), MO, S)
box('Terrace_Paving_S', (-5, -5, -0.05), (30, 0, -0.02), MT, S)
box('Terrace_Paving_W', (-5, 0, -0.05), (0, 18, -0.02), MT, S)
box('Slab_Upper_E', (14, 0, 3.3), (30, 18, 3.65), MP, S)
box('Slab_Upper_N', (0, 12.3, 3.3), (14, 18, 3.65), MP, S)
box('Floor_Oak_Upper', (14, 0.2, 3.65), (29.8, 17.7, 3.68), MO, S)
box('Roof_Slab', (-1.8, -2.2, 6.9), (30.4, 18, 7.3), MP, S)
box('Roof_Fascia_S', (-1.85, -2.25, 6.86), (30.45, -2.2, 7.34), MS, S)
box('Roof_Fascia_W', (-1.85, -2.25, 6.86), (-1.8, 18, 7.34), MS, S)
box('Roof_Fascia_E', (30.4, -2.25, 6.86), (30.45, 18, 7.34), MS, S)
box('Slab_Edge_S', (14, -0.03, 3.27), (30, 0.0, 3.71), MS, S)
box('Slab_Edge_E', (30.0, 0, 3.27), (30.03, 9.3, 3.71), MS, S)
box('Wall_North', (0, 17.7, 0), (30, 18, 6.9), MP, S)
box('Wall_West_Core', (0, 12.3, 0), (0.3, 17.7, 6.9), MP, S)
box('Wall_East_Back', (29.7, 9.3, 0), (30, 17.7, 6.9), MP, S)
box('Wall_Feature_Core', (0, 12.0, 0), (14, 12.3, 6.9), MP, S)
box('Wall_Kitchen_A', (14, 9, 0), (15, 9.3, 3.3), MP, S)
box('Wall_Kitchen_B', (16.1, 9, 0), (30, 9.3, 3.3), MP, S)
box('Wall_Kitchen_Head', (15, 9, 2.4), (16.1, 9.3, 3.3), MP, S)
box('Wall_Stair_Return', (14, 9.3, 0), (14.3, 12.3, 3.3), MP, S)
box('Wall_Upper_A', (14.0, 9, 3.68), (16, 9.3, 6.9), MP, S)
box('Wall_Upper_B', (17.1, 9, 3.68), (30, 9.3, 6.9), MP, S)
box('Wall_Upper_Head', (16, 9, 6.08), (17.1, 9.3, 6.9), MP, S)
for i, (x, y) in enumerate([(0.75, 0.75), (7.3, 0.75), (14, 0.75), (22, 0.75), (29.25, 0.75), (0.75, 6.3), (14, 9.0)]):
    cyl(f'Column_{i}', (x, y, 0), 0.26, 6.9, MP, S, 48)

# feature wall: travertine chimney breast + walnut panelling
F = wipe('Feature Wall', root)
box('Chimney_Travertine', (1.2, 11.72, 0), (6.2, 12.0, 6.9), MT, F, 0.004)
box('Firebox', (2.2, 11.6, 0.42), (5.2, 11.73, 0.98), MS, F)
for i in range(14):
    if 1 <= i <= 6:
        continue
    box(f'Walnut_{i}', (i + 0.005, 11.955, 0.08), (i + 0.995, 12.0, 6.82), MW, F, 0.002)
box('Walnut_1a', (1.005, 11.955, 0.08), (1.195, 12.0, 6.82), MW, F, 0.002)
box('Walnut_6b', (6.205, 11.955, 0.08), (6.995, 12.0, 6.82), MW, F, 0.002)

# ------------------------------------------------------------- glazing
G = wipe('Glazing', root)


def glaze(name, axis, fixed, a0, a1, z0, z1):
    L = a1 - a0; n = max(1, round(L / 1.5)); t = 0.012
    for i in range(n + 1):
        a = a0 + L * i / n
        if axis == 'X':
            box(f'{name}_mullion{i}', (a - 0.03, fixed - 0.08, z0), (a + 0.03, fixed + 0.08, z1), MS, G)
        else:
            box(f'{name}_mullion{i}', (fixed - 0.08, a - 0.03, z0), (fixed + 0.08, a + 0.03, z1), MS, G)
    if axis == 'X':
        box(name + '_glass', (a0, fixed - t, z0), (a1, fixed + t, z1), MG, G)
        box(name + '_sill', (a0, fixed - 0.08, z0), (a1, fixed + 0.08, z0 + 0.06), MS, G)
        box(name + '_head', (a0, fixed - 0.08, z1 - 0.06), (a1, fixed + 0.08, z1), MS, G)
    else:
        box(name + '_glass', (fixed - t, a0, z0), (fixed + t, a1, z1), MG, G)
        box(name + '_sill', (fixed - 0.08, a0, z0), (fixed + 0.08, a1, z0 + 0.06), MS, G)
        box(name + '_head', (fixed - 0.08, a0, z1 - 0.06), (fixed + 0.08, a1, z1), MS, G)


glaze('S_Living', 'X', 0.1, 0.1, 14, 0, 6.9)
box('S_Living_transom', (0.1, 0.02, 3.4), (14, 0.18, 3.5), MS, G)
glaze('W_Living', 'Y', 0.1, 0.1, 12, 0, 6.9)
box('W_Living_transom', (0.02, 0.1, 3.4), (0.18, 12, 3.5), MS, G)
glaze('S_East_L1', 'X', 0.1, 14, 29.9, 0, 3.3)
glaze('S_East_L2', 'X', 0.1, 14, 29.9, 3.68, 6.9)
glaze('E_L1', 'Y', 29.9, 0.1, 9.3, 0, 3.3)
glaze('E_L2', 'Y', 29.9, 0.1, 9.3, 3.68, 6.9)
box('Corner_Post_SW', (0.02, 0.02, 0), (0.18, 0.18, 6.9), MS, G)
box('Corner_Post_SE', (29.82, 0.02, 0), (29.98, 0.18, 6.9), MS, G)

# ------------------------------------------------------------- balustrades
B = wipe('Balustrades', root)


def rail(name, axis, fixed, a0, a1, z0):
    if axis == 'X':
        box(name + '_glass', (a0, fixed - 0.01, z0), (a1, fixed + 0.01, z0 + 1.1), MG, B)
        box(name + '_shoe', (a0, fixed - 0.03, z0), (a1, fixed + 0.03, z0 + 0.1), MS, B)
        box(name + '_cap', (a0, fixed - 0.02, z0 + 1.1), (a1, fixed + 0.02, z0 + 1.125), MS, B)
    else:
        box(name + '_glass', (fixed - 0.01, a0, z0), (fixed + 0.01, a1, z0 + 1.1), MG, B)
        box(name + '_shoe', (fixed - 0.03, a0, z0), (fixed + 0.03, a1, z0 + 0.1), MS, B)
        box(name + '_cap', (fixed - 0.02, a0, z0 + 1.1), (fixed + 0.02, a1, z0 + 1.125), MS, B)


rail('Terrace_S', 'X', -4.9, -4.9, 30, -0.02)
rail('Terrace_W', 'Y', -4.9, -4.9, 18, -0.02)
rail('Terrace_E', 'Y', 29.95, -4.9, 0, -0.02)
rail('Terrace_N', 'X', 17.95, -4.9, 0, -0.02)
rail('Loft_Edge', 'Y', 14.03, 1.1, 10.55, 3.68)

# ------------------------------------------------------------- stair
ST = wipe('Stair', root)
r = 3.68 / 20.0
for i in range(19):
    x0 = 7.88 + i * 0.28; z = (i + 1) * r
    box(f'Tread_{i:02d}', (x0, 10.6, z - 0.06), (x0 + 0.30, 11.8, z), MO, ST, 0.004)
box('Stair_Landing', (13.2, 10.6, 3.3), (14, 11.8, 3.68), MO, ST)


def _top(x):
    return 0.124 + (r / 0.28) * (x - 8.16)


def _nz(x):
    return r + (r / 0.28) * (x - 7.88)


prism('Stair_Stringer', [(7.97, 0.0), (13.2, _top(13.2)), (13.2, _top(13.2) - 0.28), (8.396, 0.0)], 11.1, 11.3, MS, ST)
prism('Stair_Glass_Guard', [(7.88, _nz(7.88) - 0.12), (13.2, _nz(13.2) - 0.12), (13.2, _nz(13.2) + 1.0), (7.88, _nz(7.88) + 1.0)],
      10.6, 10.616, MG, ST)
prism('Stair_Handrail', [(7.86, _nz(7.86) + 1.0), (13.22, _nz(13.22) + 1.0), (13.22, _nz(13.22) + 1.035), (7.86, _nz(7.86) + 1.035)],
      10.585, 10.63, MB, ST)
