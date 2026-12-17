# L5 · Spine Carriers

Two spines stand in the finger-notch channels, one per side, with a ledge under every tray and a finger loop above the top one. The trays never touch each other: each hangs on its ledges, and lifting the two spines lifts the whole stack out of the box. Trays are v5 with the notch floor opened; cassettes are v6.

Part of [prototype L5](../../README.md). Caliber: 9mm Luger. Status: concept.

| Spec | Value |
|---|---|
| Capacity | 200 rounds (2 × 100) or 150 (100 + 50), unchanged |
| Supports | 2 spine carriers per stack, standing in the finger-notch channels; ledges carry every tray |
| Silica gel | 30.3 g per 200 rounds |
| Bearing area | 62.0 mm² over 70.0 × 18.0 mm (v6: 83.1 mm², posts only) |
| Material, 200 rounds | 309.1 g (249.3 g PLA + 59.8 g PETG); v6 289.0 g |
| Printed pieces, 200 rounds | 16 (7 part types); v6 18 |
| Box inner height | 68.6 mm for 200 rounds (v6: 66.6 mm): the trays stand 2.0 mm up on the spine ledges |
| Checks | all parts watertight; no overlaps in 100+100, 100+50 and 50+50 stacks with rounds |

## Printed parts

| File | Part | Material | Mass | Size (mm) | Where |
|---|---|---|---|---|---|
| `9mm-luger_centre-cassette.stl` | Centre cassette | PETG | 4.4 g | 61.0 × 16.8 × 17.53 | `models/v6/9mm-luger/9mm-luger_centre-cassette.stl` (unchanged production part) |
| `9mm-luger_centre-cassette-lid.stl` | Centre cassette lid | PETG | 1.8 g | 61.0 × 16.8 × 3.2 | `models/v6/9mm-luger/9mm-luger_centre-cassette-lid.stl` (unchanged production part) |
| `9mm-luger_end-cassette.stl` | End cassette | PETG | 3.3 g | 57.26 × 10.4 × 16.93 | `models/v6/9mm-luger/9mm-luger_end-cassette.stl` (unchanged production part) |
| `9mm-luger_end-cassette-lid.stl` | End cassette lid | PETG | 1.1 g | 57.26 × 10.4 × 3.2 | `models/v6/9mm-luger/9mm-luger_end-cassette-lid.stl` (unchanged production part) |
| `9mm-luger_l5_spine.stl` | Spine carrier | PETG | 15.0 g | 11.1 × 28.34 × 65.58 | this folder |
| `9mm-luger_l5_insert.stl` | 100-round tray (L5) | PLA | 124.6 g | 85.0 × 250.0 × 14.96 | this folder |
| `9mm-luger_l5_insert-50.stl` | 50-round tray (L5) | PLA | 117.0 g | 85.0 × 250.0 × 14.96 | this folder |

Part STLs sit on z = 0 and keep their x/y position from the assembly. `assembly/` holds pieces of the views that are
not a plain move of a part file (the back right spine, mirrored, and the silica fill).
There are no posts; the trays are the L5 trays listed above.

## Views

- **200 rounds (2 × 100)**, **150 rounds (100 + 50)** and **Exploded** (layer 2 lifted 40 mm).

## Renders

![iso](renders/9mm-luger_l5_iso.jpg)

![exploded](renders/9mm-luger_l5_exploded.jpg)

![section](renders/9mm-luger_l5_section.jpg)
