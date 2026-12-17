# L3 · Hybrid Support

The v6 cassettes grow 0.2 mm to the full gap, so they carry the tray above along the three bands, and only two diagonal corner posts remain (front left, back right) to locate it. Trays unchanged.

Part of [prototype L3](../../README.md). Caliber: 9mm Luger. Status: concept.

| Spec | Value |
|---|---|
| Capacity | 200 rounds (2 × 100) or 150 (100 + 50), unchanged |
| Supports | 3 full-height cassettes + 2 diagonal posts per interface |
| Silica gel | 30.7 g per 200 rounds |
| Bearing area | 332.7 mm² over 75.2 × 247.4 mm (v6: 83.1 mm², posts only) |
| Material, 200 rounds | 285.8 g (255.9 g PLA + 29.9 g PETG); v6 289.0 g |
| Printed pieces, 200 rounds | 16 (5 part types); v6 18 |
| Checks | all parts watertight; no overlaps in 100+100, 100+50 and 50+50 stacks with rounds |

## Printed parts

| File | Part | Material | Mass | Size (mm) | Where |
|---|---|---|---|---|---|
| `9mm-luger_l3_centre-cassette.stl` | Centre cassette | PETG | 4.4 g | 61.0 × 16.8 × 17.73 | this folder |
| `9mm-luger_centre-cassette-lid.stl` | Centre cassette lid | PETG | 1.8 g | 61.0 × 16.8 × 3.2 | `models/v6/9mm-luger/9mm-luger_centre-cassette-lid.stl` (unchanged production part) |
| `9mm-luger_l3_end-cassette.stl` | End cassette | PETG | 3.3 g | 57.26 × 10.4 × 17.13 | this folder |
| `9mm-luger_end-cassette-lid.stl` | End cassette lid | PETG | 1.1 g | 57.26 × 10.4 × 3.2 | `models/v6/9mm-luger/9mm-luger_end-cassette-lid.stl` (unchanged production part) |

Part STLs sit on z = 0 and keep their x/y position from the assembly. `assembly/` holds pieces of the views that are
not a plain move of a part file (the back silica fill).
Trays and posts are the unchanged production files.

## Views

- **200 rounds (2 × 100)**, **150 rounds (100 + 50)** and **Exploded** (layer 2 lifted 40 mm).

## Renders

![iso](renders/9mm-luger_l3_iso.jpg)

![exploded](renders/9mm-luger_l3_exploded.jpg)

![section](renders/9mm-luger_l3_section.jpg)
