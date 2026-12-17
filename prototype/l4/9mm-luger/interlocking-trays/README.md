# L4 · Interlocking Trays

Crate-style self-stacking tray: the end silica bays, the hex corner columns and the centre bay are built into the tray, one printed part per layer. The columns' hex pegs drop into the corner sockets of the tray above, like the posts did. Only the three lids are separate (the v6 lids).

Part of [prototype L4](../../README.md). Caliber: 9mm Luger. Status: concept.

| Spec | Value |
|---|---|
| Capacity | 200 rounds (2 × 100) or 150 (100 + 50), unchanged |
| Supports | none: each tray has its end bays, centre bay and hex corner columns built in; pegs key into the sockets above |
| Silica gel | 30.3 g per 200 rounds |
| Bearing area | 247.8 mm² over 77.2 × 247.2 mm (v6: 83.1 mm², posts only) |
| Material, 200 rounds | 307.0 g (299.1 g PLA + 7.9 g PETG); v6 289.0 g |
| Printed pieces, 200 rounds | 8 (4 part types); v6 18 |
| Checks | all parts watertight; no overlaps in 100+100, 100+50 and 50+50 stacks with rounds |

## Printed parts

| File | Part | Material | Mass | Size (mm) | Where |
|---|---|---|---|---|---|
| `9mm-luger_centre-cassette-lid.stl` | Centre cassette lid | PETG | 1.8 g | 61.0 × 16.8 × 3.2 | `models/v6/9mm-luger/9mm-luger_centre-cassette-lid.stl` (unchanged production part) |
| `9mm-luger_end-cassette-lid.stl` | End cassette lid | PETG | 1.1 g | 57.26 × 10.4 × 3.2 | `models/v6/9mm-luger/9mm-luger_end-cassette-lid.stl` (unchanged production part) |
| `9mm-luger_l4_insert.stl` | 100-round tray (L4) | PLA | 149.5 g | 85.0 × 250.0 × 34.49 | this folder |
| `9mm-luger_l4_insert-50.stl` | 50-round tray (L4) | PLA | 141.9 g | 85.0 × 250.0 × 34.49 | this folder |

Part STLs sit on z = 0 and keep their x/y position from the assembly. `assembly/` holds pieces of the views that are
not a plain move of a part file (the back silica fill).
There are no posts; the trays are the L4 trays listed above.

## Views

- **200 rounds (2 × 100)**, **150 rounds (100 + 50)** and **Exploded** (layer 2 lifted 40 mm).

## Renders

![iso](renders/9mm-luger_l4_iso.jpg)

![exploded](renders/9mm-luger_l4_exploded.jpg)

![section](renders/9mm-luger_l4_section.jpg)
