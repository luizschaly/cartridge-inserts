# L2 · Distributed Cassette Support

All three cassettes carry the tray above. Each has solid end blocks: pins on top drop into blind holes in bosses under the tray above; the end cassettes sit on two short pins on the tray below and the centre one keys into the caliber plate as before. The trays lose their corner sockets and gain the pins and bosses.

Part of [prototype L2](../../README.md). Caliber: 9mm Luger. Status: concept.

| Spec | Value |
|---|---|
| Capacity | 200 rounds (2 × 100) or 150 (100 + 50), unchanged |
| Supports | 3 pinned cassettes per layer (no posts, no sockets) |
| Silica gel | 25.4 g per 200 rounds |
| Bearing area | 447.0 mm² over 61.0 × 248.0 mm (v6: 83.1 mm², posts only) |
| Material, 200 rounds | 296.8 g (253.7 g PLA + 43.1 g PETG); v6 289.0 g |
| Printed pieces, 200 rounds | 14 (6 part types); v6 18 |
| Checks | all parts watertight; no overlaps in 100+100, 100+50 and 50+50 stacks with rounds |

## Printed parts

| File | Part | Material | Mass | Size (mm) | Where |
|---|---|---|---|---|---|
| `9mm-luger_l2_centre-cassette.stl` | Centre cassette | PETG | 7.8 g | 61.0 × 16.8 × 22.33 | this folder |
| `9mm-luger_l2_centre-cassette-lid.stl` | Centre cassette lid | PETG | 1.5 g | 48.6 × 16.8 × 3.2 | this folder |
| `9mm-luger_l2_end-cassette.stl` | End cassette | PETG | 5.2 g | 57.26 × 10.4 × 21.73 | this folder |
| `9mm-luger_l2_end-cassette-lid.stl` | End cassette lid | PETG | 0.9 g | 44.86 × 10.4 × 3.2 | this folder |
| `9mm-luger_l2_insert.stl` | 100-round tray (L2) | PLA | 126.9 g | 85.0 × 250.0 × 17.16 | this folder |
| `9mm-luger_l2_insert-50.stl` | 50-round tray (L2) | PLA | 119.3 g | 85.0 × 250.0 × 17.16 | this folder |

Part STLs sit on z = 0 and keep their x/y position from the assembly. `assembly/` holds pieces of the views that are
not a plain move of a part file (the back silica fill).
L2 uses no posts, and its trays are the L2 trays listed above, not the production trays.

## Views

- **200 rounds (2 × 100)**, **150 rounds (100 + 50)** and **Exploded** (layer 2 lifted 40 mm).

## Renders

![iso](renders/9mm-luger_l2_iso.jpg)

![exploded](renders/9mm-luger_l2_exploded.jpg)

![section](renders/9mm-luger_l2_section.jpg)
