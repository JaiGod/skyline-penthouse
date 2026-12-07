# Skyline Penthouse

A realistic two-level luxury penthouse modelled in **Blender 5.3 (Cycles)** — built for believable construction and
real-estate-style cinematography rather than a sci-fi concept look.

**Website:** https://jaigod.github.io/skyline-penthouse/

![Hero shot](docs/renders/f270.png)

## What's in the scene

| Area | Details |
| --- | --- |
| Structure | 30 m x 18 m plate, concrete slabs, round columns, double-height living room (6.9 m), loft level, steel-and-oak floating stair |
| Glazing | Floor-to-ceiling low-iron glass on three sides with satin black steel mullions, glass balustrades |
| Living | Boucle sectional, travertine + Calacatta coffee tables, leather swivel chairs, travertine fireplace wall, walnut panelling, pendant cluster |
| Dining | Walnut table on travertine plinths, 8 chairs, linear brass pendant, credenza and canvas |
| Kitchen | Calacatta waterfall island with undermount sink, walnut tall units, integrated ovens, brass fixtures |
| Upper level | Primary bedroom, marble bath with freestanding tub, vanity and walk-in shower |
| Terrace | Wrap-around travertine terrace, plunge pool, loungers, hedges and olive trees |
| Environment | Procedural dusk skyline (about 9,000 buildings), river, moving street traffic, evening sky with cirrus |

Lighting is practical only: concealed warm cove lighting, recessed downlights, pendants, lamps and the low evening sun.
No neon, RGB strips or holograms.

## Animation (10 s, 30 fps, 3840 x 1634, 2.35:1)

| Frames | Camera | Shot |
| --- | --- | --- |
| 1-60 | `Shot1_Establishing` (30 mm) | Exterior establishing shot of the penthouse and skyline |
| 61-150 | `Shot2_Living_Dolly` (22 mm) | Slow dolly into the living room |
| 151-240 | `Shot3_Kitchen_Dining` (28 mm) | Slider move revealing dining and kitchen |
| 241-300 | `Shot4_Hero_Skyline` (18 mm) | Wide hero shot facing the sunset skyline |

Cameras are bound to timeline markers, so rendering the animation (Ctrl+F12) switches shots automatically.
Frames are written to `render/` next to the .blend as a PNG sequence.

## Files

- `Skyline Penthouse.blend` - the scene (Cycles, GPU, 384 samples, OpenImageDenoise, Filmic)
- `scripts/` - the Python that generates everything from an empty file:
  `python scripts/build.py "Skyline Penthouse.blend"` (needs the `bpy` module), or run `build.py` from Blender's Text Editor in a new empty file
- `docs/` - the project website (GitHub Pages)

The stills in `docs/renders` are low-sample draft previews; final-quality frames come from rendering the .blend on a GPU.

Made by Jaineil Rana / JaKing Studios.
