# Cartridge slider

A stackable box for 50 rounds: a drawer with our hexagonal holes slides into a sleeve. Inspired by sliding ammo boxes
(a drawer in a sleeve, with the caliber on the front), drawn in our own visual identity: the cartridge inserts'
hexagonal holes, chamfered edges, 0.8 mm flutes, faceted finger notches, DejaVu Sans Mono lettering and the caliber
colours.

**Current version: v1, 9mm Luger** (prototype C1-D, the locking stack). Open it in the
[viewer](https://luizschaly.github.io/gun-3d-accessories/viewer.html#cartridge-slider).

- A sleeve with a closed end and a drawer that clicks shut: two 0.6 mm bumps on arms in the drawer's sides drop into
  dimples in the sleeve walls.
- Two 1 mm ribs on the roof and two grooves underneath: stacked boxes line up and can't slide off. One box every
  37.3 mm; 80.2 × 122.0 × 38.3 mm with the ribs.
- Two drawers, the same sleeve: the **standard drawer**, or the **foam drawer**, with a 6.45 mm recess over the holes for
  a drop-in 6.35 mm closed-cell foam pad (the foam cartridge inserts' pad: holes 0.90 × the case base, cut from the SVG
  sheet; try its fit strip first).

| File (`models/v1/9mm-luger/`) | What | Print (slicer estimate) |
|---|---|---|
| `9mm-luger_sleeve.stl` | sleeve, stored standing on its closed end, as it prints | 7h44, 75.9 g |
| `9mm-luger_drawer.stl` | standard drawer, flat | 6h57, 66.8 g |
| `9mm-luger_drawer-foam.stl` | foam drawer, flat | 5h18, 52.2 g |
| `9mm-luger_foam-pad_6.35mm.svg` | foam pad and fit strip, 1:1 cut sheet (`9mm-luger_foam-pad.stl` is the pad, for viewing) | cut, not printed |
| `9mm-luger_coupon-sleeve.stl`, `9mm-luger_coupon-drawer.stl` | fit test: a short sleeve piece (standing, use a brim) and the drawer's latch end. Print these first | 1h31 + 1h28, 29.5 g |
| `_assembly/` | copies of the latches, ribs and grooves, for the viewer's animations | – |

A box: about 14h41 and 142.7 g of PLA with the standard drawer, 13h02 and 128.1 g with the foam drawer (PrusaSlicer
2.7.2: 0.4 mm nozzle, 0.2 mm layers, 3 perimeters, 15 % gyroid; not timed prints). The parts are the same files as
prototype C1-D's (and C1-E's drawer for the foam drawer), byte for byte, so C1's estimates hold.

**Not printed yet.** The 0.3 mm clearance per side, the 0.6 mm bumps and the 1.6 mm arms are assumptions for a 0.4 mm
nozzle in PLA: print the fit test first and change them if the drawer is too tight, too loose or doesn't click.

## What's here

```
config.json                 the product for the viewer: v1 (written by generator/build.py), the drawer names, the unit
generator/build.py          builds v1 from C1-D: models/v1/ and the versions entry of config.json
generator/build_c1.py       builds prototype C1 (needs manifold3d, trimesh, numpy, matplotlib; reuses the cartridge
                            inserts' generator and the foam inserts' helpers)
models/v1/9mm-luger/        the files to print (table above) and checks.json
prototype/c1/               the five concepts (D chosen), their fit tests, checks.json, renders
viewer-meshes/              small copies of the STL files for the viewer (tools/viewer_meshes.py)
```

Rebuild: `python3 generator/build.py` (v1) and `python3 generator/build_c1.py` (C1), from this folder or anywhere.
Both refresh the viewer's small copies. Their slicer estimates (`SLICED`) are filled in by hand after a change.

In the viewer: **Standard drawer / Foam drawer** picks the drawer, **1 box / Stack of 2 / 3** stacks them, **Drawer
open** pulls the top drawer out, **Rounds** fills it, **Print planner** counts boxes, time, PLA and foam for a number of
rounds, and **▶ Animate** shows opening, shutting and stacking (with the foam drawer: the pad going in first).

Scope: storage and presentation only. The drawer holds rounds standing in their holes; nothing here feeds, loads or
retains ammunition for use.

Viewer addresses: `#cartridge-slider/v1/9mm-luger/insert|insert_foam/<boxes>/<flags>` (flags: `shut`, `r<rounds>`,
`plan`); prototypes: `#cartridge-slider/prototype/c1/9mm-luger/<model>?view=shut|open|stack|coupon`.
