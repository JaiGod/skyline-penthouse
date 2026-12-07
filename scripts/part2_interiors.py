# Part 2 - interiors: furniture, kitchen, bedroom, bath, terrace, practical lighting
root = coll('Skyline Penthouse')
ZU = 3.68  # upper floor level
WARM = (1.0, 0.82, 0.64)

# ------------------------------------------------------------- materials
FB = fabric('Boucle Ivory', (0.80, 0.77, 0.70), 0.95, 700, 0.5)
FL = fabric('Linen Greige', (0.52, 0.49, 0.44), 0.9, 1200, 0.2)
FC = fabric('Outdoor Charcoal', (0.10, 0.10, 0.11), 0.9, 900, 0.25)
FW = fabric('Wool Rug', (0.70, 0.67, 0.61), 1.0, 350, 0.6)
FR2 = fabric('Wool Rug Taupe', (0.42, 0.38, 0.33), 1.0, 350, 0.6)
FBED = fabric('Bed Linen', (0.86, 0.85, 0.83), 0.85, 1500, 0.12)
FP1 = fabric('Pillow Ochre', (0.55, 0.36, 0.14), 0.9, 900, 0.3)
FP2 = fabric('Pillow Slate', (0.20, 0.24, 0.27), 0.9, 900, 0.3)
LEA = pmat('Cognac Leather', (0.33, 0.15, 0.07), 0.45)
bump(LEA, noise(LEA.node_tree, coords(LEA.node_tree), 260, 3, 0.6), 0.12, 0.001)
BG = pmat('Black Glass', (0.008, 0.008, 0.01), 0.04, coat=0.5)
SS = pmat('Stainless Steel', (0.62, 0.62, 0.63), 0.24, metal=1.0)
CER = pmat('Matte Ceramic', (0.78, 0.75, 0.70), 0.6)
CERD = pmat('Dark Ceramic', (0.06, 0.06, 0.065), 0.55)
PORC = pmat('White Porcelain', (0.9, 0.9, 0.89), 0.12, coat=0.4)
MIR = pmat('Mirror', (0.92, 0.92, 0.92), 0.01, metal=1.0)
LEAF = pmat('Leaf', (0.06, 0.13, 0.04), 0.45)
LEAF2 = pmat('Olive Leaf', (0.16, 0.21, 0.13), 0.5)
BARK = pmat('Bark', (0.13, 0.09, 0.06), 0.9)
SOIL = pmat('Soil', (0.03, 0.022, 0.016), 1.0)
PAGE = pmat('Book Pages', (0.88, 0.85, 0.78), 0.9)
BRONZE = pmat('Dark Bronze', (0.12, 0.085, 0.05), 0.4, metal=1.0)
OPAL = pmat('Opal Glass Lit', (0.95, 0.93, 0.9), 0.3, emis=WARM, estr=3.2)
SHADE = pmat('Linen Shade Lit', (0.85, 0.8, 0.7), 0.9, emis=WARM, estr=2.2)
COVE = emit('Cove LED 2700K', WARM, 70.0)
DL = emit('Downlight Lens', WARM, 18.0)
WATER = pmat('Pool Water', (0.75, 0.93, 0.95), 0.02, trans=1.0, ior=1.33)
TILE = pmat('Pool Tile', (0.05, 0.19, 0.22), 0.25)
SHEER = pmat('Sheer Linen', (0.9, 0.88, 0.84), 0.85)
bsdf(SHEER).inputs['Alpha'].default_value = 0.6
SHEER.diffuse_color = (0.9, 0.88, 0.84, 0.6)
BOOKS = [pmat(f'Book Cloth {i}', c, 0.8) for i, c in enumerate(
    [(0.72, 0.68, 0.6), (0.1, 0.12, 0.15), (0.38, 0.14, 0.1), (0.2, 0.25, 0.2), (0.55, 0.42, 0.25), (0.82, 0.8, 0.76)])]

m = pmat('Fire', (1, 0.4, 0.1), 0.5); nt = m.node_tree; nt.nodes.clear()
out = nt.nodes.new('ShaderNodeOutputMaterial'); em = nt.nodes.new('ShaderNodeEmission')
fc = ramp(nt, noise(nt, coords(nt, (3, 3, 6)), 2.5, 5, 0.6, 0.8), [(0.35, (0.25, 0.03, 0.0)), (0.6, (1.0, 0.33, 0.05)), (0.8, (1.0, 0.75, 0.35))])
nt.links.new(fc, em.inputs[0]); em.inputs[1].default_value = 5.0; nt.links.new(em.outputs[0], out.inputs[0])
FIRE = m


def art_mat(name, rot, stops):
    m = pmat(name, (0.8, 0.8, 0.8), 0.9); nt = m.node_tree
    o = ramp(nt, noise(nt, coords(nt, (0.5, 0.5, 0.5), rot), 1.0, 2.5, 0.45, 2.2), stops)
    o.node.color_ramp.interpolation = 'EASE'
    nt.links.new(o, bsdf(m).inputs['Base Color'])
    bump(m, noise(nt, coords(nt), 240, 3, 0.6), 0.15, 0.001)
    return m


ART1 = art_mat('Canvas Abstract A', (0.3, 1.1, 0.4), [(0.30, (0.86, 0.83, 0.76)), (0.44, (0.62, 0.45, 0.22)), (0.52, (0.85, 0.82, 0.75)), (0.66, (0.09, 0.1, 0.11)), (0.78, (0.33, 0.4, 0.44))])
ART2 = art_mat('Canvas Abstract B', (1.4, 0.2, 0.9), [(0.32, (0.1, 0.11, 0.12)), (0.47, (0.82, 0.79, 0.72)), (0.60, (0.5, 0.3, 0.2)), (0.74, (0.84, 0.81, 0.75))])

MO, MW, MWF, MM, MT, MP, MC, MB, MS, MG = [MAT(n) for n in (
    'Oak Floor', 'Walnut Panel', 'Walnut Flat', 'Calacatta Marble', 'Travertine', 'Plaster White', 'Concrete',
    'Brushed Brass', 'Satin Black Steel', 'Low-Iron Glass')]


# ------------------------------------------------------------- builders
def sofa(name, x0, y0, x1, y1, back, c, fab, z=0.0, arms=()):
    """Deep modular sofa section. back: 'S','N','E','W' side that carries the back cushions."""
    o = []
    box(name + '_plinth', (x0 + 0.06, y0 + 0.06, z), (x1 - 0.06, y1 - 0.06, z + 0.07), MS, c)
    soft(name + '_base', (x0, y0, z + 0.07), (x1, y1, z + 0.27), fab, c, 0.05)
    bt = 0.26
    sx0, sy0, sx1, sy1 = x0, y0, x1, y1
    if back == 'S': sy0 = y0 + bt
    if back == 'N': sy1 = y1 - bt
    if back == 'W': sx0 = x0 + bt
    if back == 'E': sx1 = x1 - bt
    along_x = back in ('S', 'N')
    L = (sx1 - sx0) if along_x else (sy1 - sy0)
    n = max(1, round(L / 0.95))
    for i in range(n):
        if along_x:
            a0 = sx0 + L * i / n; a1 = sx0 + L * (i + 1) / n
            soft(f'{name}_seat{i}', (a0 + 0.008, sy0 + 0.008, z + 0.27), (a1 - 0.008, sy1, z + 0.47), fab, c, 0.07)
            by0, by1 = (y0, y0 + bt) if back == 'S' else (y1 - bt, y1)
            soft(f'{name}_back{i}', (a0 + 0.01, by0, z + 0.3), (a1 - 0.01, by1, z + 0.84), fab, c, 0.09)
        else:
            a0 = sy0 + L * i / n; a1 = sy0 + L * (i + 1) / n
            soft(f'{name}_seat{i}', (sx0 + 0.008, a0 + 0.008, z + 0.27), (sx1, a1 - 0.008, z + 0.47), fab, c, 0.07)
            bx0, bx1 = (x0, x0 + bt) if back == 'W' else (x1 - bt, x1)
            soft(f'{name}_back{i}', (bx0, a0 + 0.01, z + 0.3), (bx1, a1 - 0.01, z + 0.84), fab, c, 0.09)
    for side in arms:
        if side == 'W': soft(name + '_armW', (x0 - 0.2, y0, z + 0.07), (x0, y1, z + 0.62), fab, c, 0.07)
        if side == 'E': soft(name + '_armE', (x1, y0, z + 0.07), (x1 + 0.2, y1, z + 0.62), fab, c, 0.07)
        if side == 'S': soft(name + '_armS', (x0, y0 - 0.2, z + 0.07), (x1, y0, z + 0.62), fab, c, 0.07)
        if side == 'N': soft(name + '_armN', (x0, y1, z + 0.07), (x1, y1 + 0.2, z + 0.62), fab, c, 0.07)


def pillow(name, loc, c, fab, size=0.48, rot=(0.0, 0.0, 0.0)):
    o = soft(name, (-size / 2, -0.07, -size / 2), (size / 2, 0.07, size / 2), fab, c, 0.065)
    o.location = loc; o.rotation_euler = rot
    return o


def books(name, x, y, z, n, c, rot=0.0, seed=0):
    rnd = random.Random(seed); zz = z
    for i in range(n):
        w = rnd.uniform(0.2, 0.26); d = rnd.uniform(0.27, 0.33); h = rnd.uniform(0.022, 0.04)
        a = box(f'{name}_cover{i}', (-w / 2, -d / 2, zz), (w / 2, d / 2, zz + h), rnd.choice(BOOKS), c, 0.002)
        b = box(f'{name}_pages{i}', (-w / 2 + 0.008, -d / 2 - 0.001, zz + 0.003), (w / 2 + 0.001, d / 2 + 0.001, zz + h - 0.003), PAGE, c)
        group(f'{name}_book{i}', [a, b], (x, y, 0), rot + rnd.uniform(-0.25, 0.25), c)
        zz += h


def vase(name, loc, c, mat, h=0.34, r=0.09):
    x, y, z = loc
    sphere(name + '_body', (x, y, z + h * 0.42), r, mat, c, (1, 1, h * 0.42 / r))
    cyl(name + '_neck', (x, y, z + h * 0.7), r * 0.42, h * 0.3, mat, c, 24, r * 0.5)


def table_lamp(name, loc, c, power=14):
    x, y, z = loc
    cyl(name + '_base', (x, y, z), 0.075, 0.02, MB, c)
    cyl(name + '_stem', (x, y, z + 0.02), 0.011, 0.3, MB, c, 16)
    cyl(name + '_shade', (x, y, z + 0.3), 0.17, 0.22, SHADE, c, 40, 0.13)
    light(name + '_bulb', 'POINT', (x, y, z + 0.36), power, c, WARM, 0.05)


def chair(name, loc, rotz, c, fab):
    o = [soft(name + '_seat', (-0.25, -0.24, 0.40), (0.25, 0.25, 0.49), fab, c, 0.035),
         soft(name + '_back', (-0.25, -0.30, 0.44), (0.25, -0.21, 0.88), fab, c, 0.035)]
    for i, (lx, ly) in enumerate([(-0.21, -0.25), (0.21, -0.25), (-0.21, 0.2), (0.21, 0.2)]):
        o.append(cyl(f'{name}_leg{i}', (lx, ly, 0), 0.012, 0.42, MWF, c, 12, 0.019))
    return group(name, o, loc, rotz, c)


def stool(name, loc, c):
    x, y, z = loc
    cyl(name + '_foot', (x, y, z), 0.2, 0.012, MS, c, 40)
    cyl(name + '_post', (x, y, z), 0.02, 0.62, MS, c, 16)
    cyl(name + '_ring', (x, y, z + 0.24), 0.16, 0.012, MB, c, 40)
    o = cyl(name + '_seat', (x, y, z + 0.62), 0.19, 0.07, LEA, c, 40)
    m = o.modifiers.new('Bevel', 'BEVEL'); m.width = 0.02; m.segments = 3; m.limit_method = 'ANGLE'


def planter(name, loc, c, r=0.3, h=0.55, mat=None):
    x, y, z = loc
    cyl(name + '_pot', (x, y, z), r * 0.8, h, mat or CERD, c, 40, r)
    cyl(name + '_soil', (x, y, z + h - 0.04), r * 0.93, 0.02, SOIL, c, 32)


def tree(name, loc, c, height=3.2, crown=0.9, leaf=None, seed=3, n=2600):
    rnd = random.Random(seed); x, y, z = loc
    planter(name, loc, c, 0.36, 0.6)
    z0 = z + 0.56
    tube(name + '_trunk', [(x, y, z0), (x + 0.05, y - 0.03, z0 + height * 0.3), (x - 0.03, y + 0.04, z0 + height * 0.55)], 0.035, BARK, c)
    cs = []
    for i in range(6):
        a = i * 1.047 + rnd.uniform(-0.3, 0.3); rr = crown * rnd.uniform(0.35, 0.7)
        tip = (x + rr * math.cos(a), y + rr * math.sin(a), z0 + height * rnd.uniform(0.68, 0.98))
        tube(f'{name}_branch{i}', [(x - 0.03, y + 0.04, z0 + height * 0.55),
                                   ((x + tip[0]) / 2, (y + tip[1]) / 2, z0 + height * 0.66), tip], 0.014, BARK, c)
        cs.append(tip)
    leaves(name + '_leaves', cs, (crown * 0.55, crown * 0.55, crown * 0.42), n, leaf or LEAF2, c, 0.085, seed)


def raft(name, x0, y0, x1, y1, z, c, spots=(), watts=30, angle=70):
    """Dropped plaster ceiling raft with concealed warm cove on top + recessed downlights."""
    box(name, (x0, y0, z), (x1, y1, z + 0.07), MP, c)
    t = z + 0.07
    box(name + '_coveS', (x0 + 0.06, y0 + 0.05, t), (x1 - 0.06, y0 + 0.075, t + 0.012), COVE, c)
    box(name + '_coveN', (x0 + 0.06, y1 - 0.075, t), (x1 - 0.06, y1 - 0.05, t + 0.012), COVE, c)
    box(name + '_coveW', (x0 + 0.05, y0 + 0.06, t), (x0 + 0.075, y1 - 0.06, t + 0.012), COVE, c)
    box(name + '_coveE', (x1 - 0.075, y0 + 0.06, t), (x1 - 0.05, y1 - 0.06, t + 0.012), COVE, c)
    for i, (sx, sy) in enumerate(spots):
        cyl(f'{name}_dl{i}_trim', (sx, sy, z - 0.004), 0.05, 0.006, MS, c, 24)
        cyl(f'{name}_dl{i}_lens', (sx, sy, z - 0.006), 0.034, 0.003, DL, c, 24)
        light(f'{name}_dl{i}', 'SPOT', (sx, sy, z - 0.02), watts, c, WARM, 0.035, spot=angle)


def curtain(name, x0, x1, y, z0, z1, c, axis='X'):
    nx, nz = 70, 14; vs = []; fs = []
    for j in range(nz + 1):
        zz = z0 + (z1 - z0) * j / nz
        for i in range(nx + 1):
            u = i / nx; a = x0 + (x1 - x0) * u
            off = 0.05 * math.sin(u * 2 * math.pi * 9) + 0.012 * math.sin(u * 2 * math.pi * 23 + j * 0.2)
            vs.append((a, y + off, zz) if axis == 'X' else (y + off, a, zz))
    for j in range(nz):
        for i in range(nx):
            b = j * (nx + 1) + i
            fs.append((b, b + 1, b + nx + 2, b + nx + 1))
    o = mesh_obj(name, vs, fs, SHEER, c)
    for p in o.data.polygons:
        p.use_smooth = True
    vg = o.vertex_groups.new(name='sway')
    for j in range(nz + 1):
        w = 1.0 - j / nz
        vg.add([j * (nx + 1) + i for i in range(nx + 1)], w * w, 'REPLACE')
    wv = o.modifiers.new('Sway', 'WAVE')
    wv.use_normal = True; wv.use_normal_z = False
    wv.use_x = (axis == 'X'); wv.use_y = (axis != 'X')
    wv.height = 0.03; wv.width = 2.4; wv.narrowness = 0.8; wv.speed = 0.012; wv.vertex_group = 'sway'
    return o


# ------------------------------------------------------------- living room
LV = wipe('Living Room', root)
soft('Rug_Living', (1.0, 4.4, 0.0), (9.0, 10.5, 0.018), FW, LV, 0.008, 1)
sofa('Sofa_Main', 2.3, 4.9, 6.7, 6.05, 'S', LV, FB, arms=('W',))
sofa('Sofa_Return', 6.7, 4.9, 7.85, 8.6, 'E', LV, FB, arms=('N',))
pillow('Pillow_1', (2.75, 5.28, 0.72), LV, FP1, 0.5, (0.3, 0.0, 0.25))
pillow('Pillow_2', (3.3, 5.3, 0.70), LV, FL, 0.46, (0.28, 0.0, -0.1))
pillow('Pillow_3', (6.1, 5.3, 0.70), LV, FP2, 0.5, (0.3, 0.0, 0.15))
pillow('Pillow_4', (7.45, 7.9, 0.70), LV, FL, 0.48, (0.3, 0.0, 1.45))
pillow('Pillow_5', (7.47, 7.35, 0.72), LV, FP1, 0.44, (0.3, 0.0, 1.7))
soft('Throw_Blanket', (4.9, 5.25, 0.47), (5.75, 6.08, 0.5), FL, LV, 0.012)
# stone coffee tables
box('CoffeeTable_Travertine', (3.3, 7.3, 0.0), (5.1, 8.4, 0.33), MT, LV, 0.012, 3)
cyl('CoffeeTable_Drum', (5.75, 8.05, 0), 0.38, 0.42, MM, LV, 64)
books('Books_Coffee', 3.75, 7.85, 0.33, 3, LV, 0.1, 1)
cyl('Tray_Brass', (4.6, 7.8, 0.33), 0.2, 0.015, MB, LV, 48)
vase('Vase_Coffee', (4.6, 7.8, 0.345), LV, CER, 0.22, 0.07)
sphere('Bowl_Drum', (5.75, 8.05, 0.47), 0.15, CERD, LV, (1, 1, 0.38))
# lounge chairs facing the sofa
for i, (cx, cy, rz) in enumerate([(1.75, 7.1, -1.45), (1.75, 8.8, -1.7)]):
    o = [soft(f'Lounge{i}_seat', (-0.38, -0.36, 0.2), (0.38, 0.4, 0.42), LEA, LV, 0.07),
         soft(f'Lounge{i}_back', (-0.4, -0.46, 0.22), (0.4, -0.3, 0.8), LEA, LV, 0.08),
         soft(f'Lounge{i}_armL', (-0.5, -0.44, 0.2), (-0.36, 0.36, 0.56), LEA, LV, 0.06),
         soft(f'Lounge{i}_armR', (0.36, -0.44, 0.2), (0.5, 0.36, 0.56), LEA, LV, 0.06),
         cyl(f'Lounge{i}_swivel', (0, 0, 0), 0.3, 0.015, MB, LV, 48),
         cyl(f'Lounge{i}_post', (0, 0, 0), 0.03, 0.22, MB, LV, 16)]
    group(f'Lounge_Chair_{i}', o, (cx, cy, 0), rz, LV)
cyl('SideTable_Lounge', (1.55, 7.95, 0), 0.2, 0.5, MT, LV, 48)
books('Books_Side', 1.55, 7.95, 0.5, 2, LV, 0.6, 5)
# console behind sofa
box('Console_Top', (2.6, 4.42, 0.72), (6.3, 4.82, 0.76), MWF, LV, 0.003)
for i, x in enumerate((2.68, 6.2)):
    box(f'Console_Leg{i}', (x, 4.46, 0), (x + 0.03, 4.78, 0.72), MB, LV)
table_lamp('Lamp_Console', (3.0, 4.62, 0.76), LV)
books('Books_Console', 5.6, 4.62, 0.76, 4, LV, 1.57, 9)
vase('Vase_Console', (4.4, 4.62, 0.76), LV, CERD, 0.42, 0.1)
sphere('Sculpture_Console', (5.0, 4.62, 0.86), 0.1, BRONZE, LV)
# arc floor lamp
tube('FloorLamp_Stem', [(8.55, 8.1, 0.02), (8.55, 8.1, 1.2), (8.4, 8.05, 1.85), (7.9, 7.9, 2.05), (7.45, 7.75, 1.9)], 0.011, MB, LV)
cyl('FloorLamp_Base', (8.55, 8.1, 0), 0.19, 0.02, MM, LV, 48)
cyl('FloorLamp_Shade', (7.45, 7.75, 1.72), 0.22, 0.2, SHADE, LV, 40, 0.14)
light('FloorLamp_Bulb', 'POINT', (7.45, 7.75, 1.74), 22, LV, WARM, 0.06)
# fireplace flame + hearth
box('Fire_Flame', (2.4, 11.62, 0.44), (5.0, 11.64, 0.6), FIRE, LV)
box('Fire_Bed', (2.25, 11.56, 0.42), (5.15, 11.7, 0.45), CERD, LV)
box('Hearth_Ledge', (1.2, 11.3, 0.0), (6.2, 11.72, 0.36), MT, LV, 0.006)
light('Fire_Glow', 'AREA', (3.7, 11.5, 0.7), 25, LV, (1.0, 0.45, 0.15), 2.6, (math.radians(90), 0, 0), size_y=0.3)
# sculpture + plinth by the stair
box('Plinth', (6.55, 10.85, 0), (7.05, 11.35, 1.0), MM, LV, 0.004)
o = sphere('Sculpture_Torso', (6.8, 11.1, 1.34), 0.2, BRONZE, LV, (0.8, 0.55, 1.6))
o.rotation_euler = (0.1, 0.2, 0.5)
sphere('Sculpture_Head', (6.84, 11.08, 1.72), 0.11, BRONZE, LV, (1, 0.8, 1.1))
# trees
tree('Olive_Tree_SW', (1.5, 1.7, 0), LV, 3.4, 1.1, LEAF2, 3, 3200)
tree('Fig_Tree_SE', (12.6, 1.9, 0), LV, 2.6, 0.9, LEAF, 8, 2200)
tree('Olive_Tree_Stair', (12.9, 9.6, 0), LV, 2.0, 0.7, LEAF2, 13, 1500)
# pendant cluster in the double-height void
PC = [(4.5, 8.0, 4.3), (4.05, 7.6, 3.75), (4.95, 7.65, 3.5), (4.2, 8.45, 3.3), (4.9, 8.4, 4.0), (5.3, 8.0, 4.55), (3.7, 8.05, 4.6), (4.5, 7.3, 4.9), (4.55, 8.75, 4.75)]
cyl('Pendant_Canopy', (4.5, 8.0, 6.585), 0.42, 0.015, MB, LV, 64)
for i, (px, py, pz) in enumerate(PC):
    cyl(f'Pendant_Rod{i}', (px, py, pz + 0.13), 0.004, 6.6 - pz - 0.13, MB, LV, 8)
    cyl(f'Pendant_Cap{i}', (px, py, pz + 0.1), 0.035, 0.05, MB, LV, 16)
    sphere(f'Pendant_Globe{i}', (px, py, pz), 0.13, OPAL, LV)
# sheer curtains stacked at the ends of the glazing
curtain('Sheer_Living_W', 0.4, 2.0, 0.32, 0.02, 6.85, LV)
curtain('Sheer_Living_E', 11.6, 13.6, 0.32, 0.02, 6.85, LV)
curtain('Sheer_Living_WN', 9.4, 11.6, 0.32, 0.02, 6.85, LV, axis='Y')
raft('Ceiling_Living', 0.7, 0.7, 13.4, 11.4, 6.58, LV, [(x, y) for x in (2.6, 7.0, 11.4) for y in (2.6, 6.0, 9.6)], 480, 60)

# ------------------------------------------------------------- dining
DN = wipe('Dining', root)
box('Dining_Top', (16.35, 2.55, 0.70), (17.65, 5.95, 0.75), MWF, DN, 0.006, 3)
box('Dining_Base_S', (16.6, 3.0, 0), (17.4, 3.5, 0.70), MT, DN, 0.01)
box('Dining_Base_N', (16.6, 5.0, 0), (17.4, 5.5, 0.70), MT, DN, 0.01)
for i, y in enumerate((2.95, 3.82, 4.68, 5.55)):
    chair(f'DiningChair_W{i}', (15.92, y, 0), -math.pi / 2, DN, FL)
    chair(f'DiningChair_E{i}', (18.08, y, 0), math.pi / 2, DN, FL)
soft('Rug_Dining', (15.0, 1.9, 0.0), (19.0, 6.6, 0.014), FR2, DN, 0.006, 1)
# linear pendant
box('DiningPendant_Bar', (16.985, 3.0, 2.05), (17.015, 5.5, 2.08), MB, DN, 0.004)
for i, y in enumerate((3.4, 5.1)):
    cyl(f'DiningPendant_Rod{i}', (17.0, y, 2.08), 0.004, 1.0, MB, DN, 8)
for i in range(6):
    y = 3.1 + i * 0.46
    cyl(f'DiningPendant_Stem{i}', (17.0, y, 1.93), 0.006, 0.12, MB, DN, 8)
    sphere(f'DiningPendant_Globe{i}', (17.0, y, 1.86), 0.075, OPAL, DN)
light('DiningPendant_Fill', 'AREA', (17.0, 4.25, 1.78), 35, DN, WARM, 2.2, size_y=0.1)
# table setting
vase('Dining_Vase', (17.0, 4.25, 0.75), DN, CER, 0.36, 0.11)
tube('Dining_Branch1', [(17.0, 4.25, 1.0), (17.05, 4.3, 1.4), (17.2, 4.4, 1.75)], 0.006, BARK, DN)
tube('Dining_Branch2', [(17.0, 4.25, 1.0), (16.93, 4.2, 1.45), (16.75, 4.05, 1.7)], 0.006, BARK, DN)
leaves('Dining_Branch_Leaves', [(17.2, 4.4, 1.72), (16.76, 4.06, 1.68), (17.0, 4.28, 1.5)], (0.22, 0.22, 0.2), 260, LEAF2, DN, 0.07, 4)
sphere('Dining_Bowl', (17.0, 3.2, 0.79), 0.17, CERD, DN, (1, 1, 0.3))
# credenza + art
box('Credenza', (16.9, 8.48, 0.16), (19.5, 8.98, 0.78), MWF, DN, 0.004)
for i in range(4):
    box(f'Credenza_Door{i}', (16.92 + i * 0.645, 8.465, 0.18), (17.555 + i * 0.645, 8.48, 0.76), MW, DN, 0.002)
for i, x in enumerate((17.0, 19.37)):
    box(f'Credenza_Leg{i}', (x, 8.52, 0), (x + 0.03, 8.94, 0.16), MB, DN)
box('Art_Dining_Frame', (17.0, 8.955, 1.02), (19.4, 8.99, 2.62), MS, DN)
box('Art_Dining_Canvas', (17.03, 8.945, 1.05), (19.37, 8.96, 2.59), ART1, DN)
light('Art_Dining_Wash', 'SPOT', (18.2, 7.9, 3.05), 45, DN, WARM, 0.04, (math.radians(32), 0, 0), spot=60)
table_lamp('Lamp_Credenza', (19.2, 8.72, 0.78), DN, 10)
books('Books_Credenza', 17.3, 8.72, 0.78, 3, DN, 0.0, 12)
vase('Vase_Credenza', (17.9, 8.72, 0.78), DN, CERD, 0.3, 0.085)
# door to the back-of-house
box('Door_BOH', (15.02, 9.1, 0.0), (16.08, 9.15, 2.4), MW, DN, 0.002)
box('Door_BOH_Pull', (15.92, 9.07, 0.95), (15.94, 9.1, 1.25), MB, DN)

# ------------------------------------------------------------- kitchen
KT = wipe('Kitchen', root)
# tall units left (fridge / freezer / oven tower) and right (pantry)
box('Kitchen_Bulkhead', (20.3, 8.35, 2.5), (29.7, 9.0, 3.3), MP, KT)
box('Kitchen_Carcass', (20.3, 8.38, 0.0), (29.7, 9.0, 2.5), MS, KT)
for i in range(5):
    x0 = 20.3 + i * 0.6
    if i == 3:
        box('Oven_Fill_Low', (x0 + 0.003, 8.35, 0.1), (x0 + 0.597, 8.38, 0.72), MW, KT, 0.002)
        box('Oven_Lower', (x0 + 0.003, 8.345, 0.74), (x0 + 0.597, 8.38, 1.33), BG, KT, 0.003)
        box('Oven_Upper', (x0 + 0.003, 8.345, 1.35), (x0 + 0.597, 8.38, 1.94), BG, KT, 0.003)
        box('Oven_Handle_Low', (x0 + 0.06, 8.315, 1.26), (x0 + 0.54, 8.33, 1.275), SS, KT)
        box('Oven_Handle_Up', (x0 + 0.06, 8.315, 1.87), (x0 + 0.54, 8.33, 1.885), SS, KT)
        box('Oven_Fill_High', (x0 + 0.003, 8.35, 1.96), (x0 + 0.597, 8.38, 2.497), MW, KT, 0.002)
    else:
        box(f'Tall_Door_L{i}', (x0 + 0.003, 8.35, 0.1), (x0 + 0.597, 8.38, 2.497), MW, KT, 0.002)
        px = x0 + (0.55 if i % 2 == 0 else 0.03)
        box(f'Tall_Pull_L{i}', (px, 8.325, 1.0), (px + 0.014, 8.35, 1.6), MB, KT)
for i in range(3):
    x0 = 27.9 + i * 0.6
    box(f'Tall_Door_R{i}', (x0 + 0.003, 8.35, 0.1), (x0 + 0.597, 8.38, 2.497), MW, KT, 0.002)
    px = x0 + (0.55 if i % 2 == 0 else 0.03)
    box(f'Tall_Pull_R{i}', (px, 8.325, 1.0), (px + 0.014, 8.35, 1.6), MB, KT)
box('Kitchen_ToeKick', (20.3, 8.42, 0.0), (29.7, 8.44, 0.1), MS, KT)
# working run 23.3 .. 27.9
for i in range(7):
    x0 = 23.3 + i * (4.6 / 7)
    box(f'Base_Door{i}', (x0 + 0.003, 8.33, 0.1), (x0 + 4.6 / 7 - 0.003, 8.36, 0.875), MW, KT, 0.002)
    box(f'Upper_Door{i}', (x0 + 0.003, 8.6, 1.62), (x0 + 4.6 / 7 - 0.003, 8.63, 2.497), MW, KT, 0.002)
box('Base_Carcass', (23.3, 8.36, 0.1), (27.9, 9.0, 0.88), MS, KT)
box('Upper_Carcass', (23.3, 8.63, 1.62), (27.9, 9.0, 2.5), MS, KT)
box('Counter_Back', (23.3, 8.3, 0.88), (27.9, 9.0, 0.92), MM, KT, 0.003)
box('Backsplash', (23.3, 8.965, 0.92), (27.9, 9.0, 1.62), MM, KT)
box('Cooktop', (25.1, 8.42, 0.92), (26.0, 8.9, 0.926), BG, KT, 0.002)
box('Undercabinet_Light', (23.4, 8.75, 1.608), (27.8, 8.78, 1.618), COVE, KT)
light('Undercabinet_Fill', 'AREA', (25.6, 8.72, 1.6), 30, KT, WARM, 4.2, size_y=0.05)
# counter styling
for i, (x, h, rz) in enumerate(((23.75, 0.44, 0.0), (23.85, 0.34, 0.0))):
    o = box(f'Cutting_Board{i}', (x, 8.9 - i * 0.03, 0.92), (x + 0.3, 8.925 - i * 0.03, 0.92 + h), MWF, KT, 0.004)
    o.rotation_euler = (-0.12, 0, 0)
cyl('Utensil_Crock', (24.55, 8.75, 0.92), 0.07, 0.17, CER, KT, 32)
for i in range(4):
    cyl(f'Utensil_{i}', (24.52 + i * 0.02, 8.75 + (i % 2) * 0.02, 1.0), 0.006, 0.26, MWF, KT, 8)
for i, x in enumerate((26.6, 26.72, 26.86)):
    cyl(f'Jar_{i}', (x, 8.8, 0.92), 0.05, 0.16 + i * 0.03, MG, KT, 24)
    cyl(f'Jar_Lid_{i}', (x, 8.8, 1.08 + i * 0.03), 0.052, 0.015, MWF, KT, 24)
cyl('Bottle_Oil', (27.3, 8.82, 0.92), 0.035, 0.24, BG, KT, 20)
cyl('Bottle_Oil_Neck', (27.3, 8.82, 1.16), 0.012, 0.07, BG, KT, 12)
# island: Calacatta waterfall
top = box('Island_Top', (22.0, 4.6, 0.86), (26.6, 5.9, 0.92), MM, KT, 0.003)
cut = box('Island_Sink_Cutter', (23.55, 5.22, 0.8), (24.35, 5.72, 0.95), None, KT)
bm_ = top.modifiers.new('Sink', 'BOOLEAN'); bm_.object = cut; bm_.operation = 'DIFFERENCE'
top.modifiers.move(len(top.modifiers) - 1, 0)
cut.hide_render = True; cut.display_type = 'WIRE'; cut.hide_viewport = True
box('Island_Waterfall_W', (22.0, 4.6, 0.0), (22.06, 5.9, 0.86), MM, KT, 0.003)
box('Island_Waterfall_E', (26.54, 4.6, 0.0), (26.6, 5.9, 0.86), MM, KT, 0.003)
box('Island_Body', (22.06, 5.0, 0.1), (26.54, 5.86, 0.86), MW, KT)
box('Island_Kick', (22.06, 5.05, 0.0), (26.54, 5.8, 0.1), MS, KT)
for i in range(7):
    x0 = 22.06 + i * 0.64
    box(f'Island_Door{i}', (x0 + 0.003, 5.86, 0.105), (x0 + 0.637, 5.885, 0.855), MW, KT, 0.002)
box('Sink_Floor', (23.55, 5.22, 0.62), (24.35, 5.72, 0.63), SS, KT)
box('Sink_Wall_S', (23.55, 5.21, 0.62), (24.35, 5.22, 0.87), SS, KT)
box('Sink_Wall_N', (23.55, 5.72, 0.62), (24.35, 5.73, 0.87), SS, KT)
box('Sink_Wall_W', (23.54, 5.21, 0.62), (23.55, 5.73, 0.87), SS, KT)
box('Sink_Wall_E', (24.35, 5.21, 0.62), (24.36, 5.73, 0.87), SS, KT)
tube('Faucet', [(23.95, 5.8, 0.92), (23.95, 5.8, 1.28), (23.95, 5.72, 1.38), (23.95, 5.58, 1.36), (23.95, 5.52, 1.24)], 0.013, MB, KT)
box('Faucet_Lever', (24.03, 5.79, 0.92), (24.045, 5.81, 1.02), MB, KT)
for i, x in enumerate((22.85, 23.85, 24.85, 25.85)):
    stool(f'Stool_{i}', (x, 4.28, 0), KT)
# island styling
sphere('Fruit_Bowl', (25.5, 5.25, 0.955), 0.2, MT, KT, (1, 1, 0.28))
LEMON = pmat('Lemon', (0.85, 0.66, 0.08), 0.5)
for i, (dx, dy) in enumerate(((0, 0), (0.08, 0.04), (-0.07, 0.05), (0.01, -0.08), (-0.05, -0.05))):
    sphere(f'Lemon_{i}', (25.5 + dx, 5.25 + dy, 1.02 + (0.03 if i == 0 else 0)), 0.036, LEMON, KT, (1.2, 1, 1), 16)
books('Cookbooks', 22.6, 5.3, 0.92, 2, KT, 0.3, 21)
# island pendants
for i, x in enumerate((23.1, 24.3, 25.5)):
    cyl(f'IslandPendant_Cord{i}', (x, 5.25, 1.93), 0.003, 1.15, MS, KT, 8)
    cyl(f'IslandPendant_Shade{i}', (x, 5.25, 1.72), 0.15, 0.22, MB, KT, 48, 0.035)
    cyl(f'IslandPendant_Lens{i}', (x, 5.25, 1.722), 0.13, 0.004, DL, KT, 32)
    light(f'IslandPendant_Light{i}', 'SPOT', (x, 5.25, 1.71), 28, KT, WARM, 0.08, spot=110)
raft('Ceiling_Main', 14.55, 0.6, 29.4, 8.3, 3.08, KT,
     [(15.3, 2.0), (15.3, 4.5), (15.3, 7.0), (18.9, 2.0), (18.9, 7.0), (21.3, 2.2), (21.3, 7.4), (24.3, 2.2), (24.3, 7.4), (27.3, 2.2), (27.3, 7.4), (28.9, 4.8)], 65, 80)
curtain('Sheer_Dining', 14.5, 16.2, 0.32, 0.02, 3.25, KT)

# ------------------------------------------------------------- bedroom (upper level)
BD = wipe('Bedroom', root)
for i in range(6):
    box(f'Bed_Walnut_{i}', (17.2 + i + 0.005, 8.955, ZU + 0.06), (18.2 + i - 0.005, 9.0, 6.6), MW, BD, 0.002)
soft('Rug_Bedroom', (16.6, 5.0, ZU), (21.4, 8.9, ZU + 0.018), FW, BD, 0.008, 1)
box('Bed_Plinth', (18.05, 6.9, ZU), (19.95, 8.8, ZU + 0.12), MS, BD)
box('Bed_Platform', (17.8, 6.62, ZU + 0.12), (20.2, 8.95, ZU + 0.3), MWF, BD, 0.006)
soft('Bed_Mattress', (17.95, 6.75, ZU + 0.3), (20.05, 8.9, ZU + 0.58), FBED, BD, 0.06)
soft('Bed_Duvet', (17.9, 6.7, ZU + 0.5), (20.1, 8.15, ZU + 0.66), FBED, BD, 0.07)
soft('Bed_Throw', (17.88, 6.68, ZU + 0.6), (20.12, 7.25, ZU + 0.69), FL, BD, 0.05)
for i, (x, y, f) in enumerate(((18.5, 8.55, FBED), (19.5, 8.55, FBED), (18.5, 8.25, FL), (19.5, 8.25, FL))):
    o = soft(f'Bed_Pillow{i}', (x - 0.4, y - 0.11, ZU + 0.6), (x + 0.4, y + 0.11, ZU + 1.02), f, BD, 0.1)
    o.rotation_euler = (-0.28, 0, 0)
for i in range(4):
    soft(f'Headboard_{i}', (16.9 + i * 1.05, 8.86, ZU + 0.3), (17.94 + i * 1.05, 8.955, ZU + 1.5), FL, BD, 0.035)
for i, x in enumerate((17.0, 20.4)):
    box(f'Nightstand_{i}', (x, 8.45, ZU + 0.34), (x + 0.6, 8.955, ZU + 0.56), MWF, BD, 0.004)
    table_lamp(f'Lamp_Bedside_{i}', (x + 0.3, 8.7, ZU + 0.56), BD, 9)
books('Books_Bedside', 17.15, 8.62, ZU + 0.56, 2, BD, 0.2, 31)
soft('Bench_Seat', (18.1, 6.1, ZU + 0.34), (19.9, 6.5, ZU + 0.44), LEA, BD, 0.03)
for i, x in enumerate((18.2, 19.77)):
    box(f'Bench_Leg{i}', (x, 6.14, ZU), (x + 0.03, 6.46, ZU + 0.34), MS, BD)
o = [soft('BedLounge_seat', (-0.38, -0.36, 0.2), (0.38, 0.4, 0.42), FB, BD, 0.07),
     soft('BedLounge_back', (-0.4, -0.46, 0.22), (0.4, -0.3, 0.8), FB, BD, 0.08),
     soft('BedLounge_armL', (-0.5, -0.44, 0.2), (-0.36, 0.36, 0.56), FB, BD, 0.06),
     soft('BedLounge_armR', (0.36, -0.44, 0.2), (0.5, 0.36, 0.56), FB, BD, 0.06),
     cyl('BedLounge_swivel', (0, 0, 0), 0.3, 0.015, MB, BD, 48), cyl('BedLounge_post', (0, 0, 0), 0.03, 0.22, MB, BD, 16)]
group('Bedroom_Lounge_Chair', o, (21.8, 2.3, ZU), 2.5, BD)
cyl('Bedroom_SideTable', (20.9, 1.9, ZU), 0.2, 0.48, MM, BD, 48)
tree('Bedroom_Fig', (15.2, 1.6, ZU), BD, 1.9, 0.7, LEAF, 17, 1400)
box('Art_Bed_Frame', (21.85, 8.92, ZU + 1.0), (23.05, 8.955, ZU + 2.5), MS, BD)
box('Art_Bed_Canvas', (21.88, 8.91, ZU + 1.03), (23.02, 8.925, ZU + 2.47), ART2, BD)
box('Door_Bedroom', (16.02, 9.1, ZU), (17.08, 9.15, ZU + 2.4), MW, BD, 0.002)
curtain('Sheer_Bedroom', 14.4, 16.4, 0.32, ZU + 0.02, 6.85, BD)
curtain('Sheer_Bedroom_E', 21.5, 23.7, 0.32, ZU + 0.02, 6.85, BD)
raft('Ceiling_Upper', 14.55, 0.6, 23.5, 8.3, 6.6, BD, [(15.6, 2.5), (19.0, 2.5), (22.4, 2.5), (15.6, 5.6), (22.4, 5.6)], 50, 80)

# ------------------------------------------------------------- bath (upper level, east)
BA = wipe('Bath', root)
box('Bath_Partition', (24.0, 1.5, ZU), (24.15, 9.0, 6.9), MP, BA)
box('Bath_Floor_Marble', (24.15, 0.2, ZU), (29.8, 9.0, ZU + 0.02), MM, BA)
box('Bath_Wall_Marble_N', (24.15, 8.96, ZU), (29.7, 9.0, 6.9), MM, BA)
box('Bath_Wall_Marble_W', (24.15, 1.5, ZU), (24.19, 9.0, 6.9), MM, BA)
# freestanding tub
bm = bmesh.new()
bmesh.ops.create_uvsphere(bm, u_segments=48, v_segments=24, radius=1.0)
bmesh.ops.delete(bm, geom=[v for v in bm.verts if v.co.z > 0.25], context='VERTS')
me = bpy.data.meshes.new('Tub'); bm.to_mesh(me); bm.free()
for p in me.polygons:
    p.use_smooth = True
tub = bpy.data.objects.new('Freestanding_Tub', me); BA.objects.link(tub); me.materials.append(PORC)
tub.scale = (0.9, 0.42, 0.47); tub.location = (27.0, 2.0, ZU + 0.02 + 0.47)
sd = tub.modifiers.new('Shell', 'SOLIDIFY'); sd.thickness = 0.05; sd.offset = 1
sb = tub.modifiers.new('Sub', 'SUBSURF'); sb.levels = 2; sb.render_levels = 2
tube('Tub_Filler', [(28.15, 2.0, ZU + 0.02), (28.15, 2.0, ZU + 0.95), (28.1, 2.0, ZU + 1.05), (27.9, 2.0, ZU + 1.05), (27.84, 2.0, ZU + 0.96)], 0.014, MB, BA)
cyl('Tub_SideTable', (25.75, 1.7, ZU + 0.02), 0.17, 0.45, MT, BA, 40)
soft('Bath_Towels', (25.63, 1.6, ZU + 0.47), (25.87, 1.8, ZU + 0.57), FBED, BA, 0.02)
# vanity
box('Vanity_Body', (26.3, 8.42, ZU + 0.5), (29.3, 8.96, ZU + 0.84), MWF, BA, 0.003)
box('Vanity_Top', (26.28, 8.4, ZU + 0.84), (29.32, 8.96, ZU + 0.88), MM, BA, 0.003)
for i, x in enumerate((27.05, 28.55)):
    sphere(f'Basin_{i}', (x, 8.68, ZU + 0.92), 0.21, PORC, BA, (1, 0.85, 0.36))
    tube(f'Basin_Tap_{i}', [(x, 8.95, ZU + 1.12), (x, 8.82, ZU + 1.12), (x, 8.78, ZU + 1.08)], 0.01, MB, BA)
box('Mirror', (26.3, 8.945, ZU + 1.05), (29.3, 8.96, ZU + 2.25), MIR, BA)
box('Mirror_Frame_T', (26.28, 8.94, ZU + 2.25), (29.32, 8.96, ZU + 2.27), MB, BA)
box('Mirror_Frame_B', (26.28, 8.94, ZU + 1.03), (29.32, 8.96, ZU + 1.05), MB, BA)
for i, x in enumerate((26.1, 29.5)):
    cyl(f'Sconce_Arm_{i}', (x, 8.86, ZU + 1.75), 0.006, 0.1, MB, BA, 8, axis='Y')
    sphere(f'Sconce_Globe_{i}', (x, 8.84, ZU + 1.75), 0.07, OPAL, BA)
    light(f'Sconce_Light_{i}', 'POINT', (x, 8.7, ZU + 1.75), 8, BA, WARM, 0.07)
# walk-in shower
box('Shower_Screen', (25.8, 6.6, ZU + 0.02), (25.812, 8.4, ZU + 2.4), MG, BA)
box('Shower_Screen_Shoe', (25.79, 6.6, ZU + 0.02), (25.822, 8.4, ZU + 0.05), MB, BA)
tube('Shower_Arm', [(24.19, 7.8, ZU + 2.35), (24.6, 7.8, ZU + 2.35), (24.95, 7.8, ZU + 2.35)], 0.012, MB, BA)
cyl('Shower_Head', (24.95, 7.8, ZU + 2.31), 0.15, 0.02, MB, BA, 48)
box('Shower_Niche', (24.19, 6.9, ZU + 1.1), (24.2, 7.4, ZU + 1.4), MT, BA)
soft('Bath_Mat', (26.4, 2.7, ZU + 0.02), (27.6, 3.4, ZU + 0.035), FW, BA, 0.006, 1)
raft('Ceiling_Bath', 24.7, 0.6, 29.4, 8.3, 6.6, BA, [(27.0, 2.2), (25.4, 5.0), (28.6, 5.0), (27.8, 7.6), (25.0, 7.7)], 28, 75)

# ------------------------------------------------------------- terrace
TR = wipe('Terrace', root)
sofa('Terrace_Sofa', 16.0, -4.3, 19.6, -3.25, 'S', TR, FC, z=-0.02, arms=('W', 'E'))
sofa('Terrace_Sofa_Side', 20.6, -3.6, 21.65, -1.4, 'E', TR, FC, z=-0.02)
box('Terrace_Table', (16.9, -2.6, -0.02), (18.7, -1.7, 0.28), MT, TR, 0.01)
sphere('Terrace_Bowl', (17.8, -2.15, 0.33), 0.2, CERD, TR, (1, 1, 0.3))
for i, x in enumerate((4.0, 6.2)):
    soft(f'Lounger_{i}_base', (x, -4.2, 0.1), (x + 0.75, -2.2, 0.24), FC, TR, 0.04)
    o = soft(f'Lounger_{i}_back', (x, -4.25, 0.2), (x + 0.75, -3.55, 0.3), FC, TR, 0.04)
    o.rotation_euler = (-0.55, 0, 0); o.location.z += 0.15
    box(f'Lounger_{i}_frame', (x + 0.03, -4.15, -0.02), (x + 0.72, -2.25, 0.1), MWF, TR, 0.004)
for i, (x0, x1) in enumerate(((-4.6, 3.0), (9.0, 15.0), (23.5, 29.6))):
    box(f'Planter_S{i}', (x0, -4.75, -0.02), (x1, -4.3, 0.5), CERD, TR, 0.006)
    leaves(f'Hedge_S{i}', [(x0 + 0.3 + j * 0.45, -4.52, 0.72) for j in range(int((x1 - x0 - 0.5) / 0.45) + 1)], (0.36, 0.27, 0.3), int(650 * (x1 - x0)), LEAF, TR, 0.06, 40 + i)
tree('Terrace_Olive_1', (-3.6, -3.4, -0.02), TR, 2.6, 1.0, LEAF2, 51, 2400)
tree('Terrace_Olive_2', (28.6, -3.2, -0.02), TR, 2.4, 0.9, LEAF2, 52, 2000)
# plunge pool on the west terrace
box('Pool_Wall_S', (-4.3, 2.6, -0.02), (-1.0, 2.9, 0.46), MT, TR, 0.006)
box('Pool_Wall_N', (-4.3, 10.4, -0.02), (-1.0, 10.7, 0.46), MT, TR, 0.006)
box('Pool_Wall_W', (-4.3, 2.9, -0.02), (-4.0, 10.4, 0.46), MT, TR, 0.006)
box('Pool_Wall_E', (-1.3, 2.9, -0.02), (-1.0, 10.4, 0.46), MT, TR, 0.006)
box('Pool_Tile_Floor', (-4.0, 2.9, -0.02), (-1.3, 10.4, 0.0), TILE, TR)
box('Pool_Water', (-4.0, 2.9, 0.0), (-1.3, 10.4, 0.4), WATER, TR)
for i, y in enumerate((4.5, 6.65, 8.8)):
    light(f'Pool_Light_{i}', 'POINT', (-2.65, y, 0.12), 12, TR, (0.85, 0.95, 1.0), 0.05)
box('Terrace_Step', (-0.9, 5.5, -0.02), (-0.4, 7.8, 0.2), MT, TR, 0.006)
# soffit downlights under the roof overhang
for i, x in enumerate((2, 7, 12, 17, 22, 27)):
    cyl(f'Soffit_dl{i}_lens', (x, -1.1, 6.894), 0.035, 0.004, DL, TR, 24)
    light(f'Soffit_dl{i}', 'SPOT', (x, -1.1, 6.88), 120, TR, WARM, 0.035, spot=60)
