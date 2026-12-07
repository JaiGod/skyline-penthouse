"""Build the Skyline Penthouse scene from scratch.

Headless:   python build.py [out.blend] [--parts 1,2,3]
In Blender: open this file in the Text Editor of a NEW empty file and Run Script.
"""
import bpy, os, sys

HERE = os.path.dirname(os.path.abspath(__file__)) if '__file__' in globals() else os.getcwd()
args = [a for a in sys.argv[1:] if not a.startswith('-')]
OUT = args[0] if args and args[0].endswith('.blend') else None
PARTS = ['part1_structure.py', 'part2_interiors.py', 'part3_environment.py']
if '--parts' in sys.argv:
    want = sys.argv[sys.argv.index('--parts') + 1].split(',')
    PARTS = [p for p in PARTS if p[4] in want]

if bpy.app.background:
    bpy.ops.wm.read_factory_settings(use_empty=True)

ns = {'__name__': 'penthouse'}
for fn in ['ph_lib.py'] + PARTS:
    p = os.path.join(HERE, fn)
    if os.path.exists(p):
        with open(p, encoding='utf-8') as fh:
            exec(compile(fh.read(), p, 'exec'), ns)
        print('built', fn, '-> objects:', len(bpy.data.objects))

if OUT:
    bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(OUT), compress=True)
    print('saved', OUT)

# make the file open on a useful view
import math
from mathutils import Euler
for scr in bpy.data.screens:
    for a in scr.areas:
        if a.type == 'VIEW_3D':
            for sp in a.spaces:
                if sp.type == 'VIEW_3D':
                    sp.shading.type = 'MATERIAL'; sp.clip_end = 6000
                    r3 = sp.region_3d
                    if r3:
                        r3.view_perspective = 'PERSP'; r3.view_location = (13, 5, 3); r3.view_distance = 46
                        r3.view_rotation = Euler((math.radians(64), 0, math.radians(-38))).to_quaternion()
if OUT:
    bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(OUT), compress=True)
