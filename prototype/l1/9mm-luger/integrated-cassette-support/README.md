# L1 · Integrated Cassette Support

Each end cassette becomes a bridge between the two corner sockets: hex feet seat in the sockets of the tray below, the corner columns carry the tray above on its socket bosses and locate it with the posts' hex pegs. No separate posts; the trays are the unchanged v5 trays; the centre cassette is the v6 one.

Part of [prototype L1](../../README.md). Caliber: 9mm Luger. Status: concept.

| Spec | Value |
|---|---|
| Capacity | 200 rounds (2 × 100) or 150 (100 + 50), unchanged |
| Supports | 2 end bridges per layer (no posts) |
| Silica gel | 30.3 g per 200 rounds |
| Bearing area | 247.8 mm² over 77.2 × 247.2 mm (v6: 83.1 mm², posts only) |
| Material, 200 rounds | 302.5 g (252.6 g PLA + 50.0 g PETG); v6 289.0 g |
| Printed pieces, 200 rounds | 14 (4 part types); v6 18 |
| Checks | all parts watertight; no overlaps in 100+100, 100+50 and 50+50 stacks with rounds |

## Printed parts

| File | Part | Material | Mass | Size (mm) | Where |
|---|---|---|---|---|---|
| `9mm-luger_centre-cassette.stl` | Centre cassette | PETG | 4.4 g | 61.0 × 16.8 × 17.53 | `models/v6/9mm-luger/9mm-luger_centre-cassette.stl` (unchanged production part) |
| `9mm-luger_centre-cassette-lid.stl` | Centre cassette lid | PETG | 1.8 g | 61.0 × 16.8 × 3.2 | `models/v6/9mm-luger/9mm-luger_centre-cassette-lid.stl` (unchanged production part) |
| `9mm-luger_l1_end-bridge.stl` | End bridge | PETG | 8.3 g | 78.0 × 12.8 × 21.53 | this folder |
| `9mm-luger_end-cassette-lid.stl` | End bridge lid | PETG | 1.1 g | 57.26 × 10.4 × 3.2 | `models/v6/9mm-luger/9mm-luger_end-cassette-lid.stl` (unchanged production part) |

Part STLs sit on z = 0 and keep their x/y position from the assembly. `assembly/` holds pieces of the views that are
not a plain move of a part file (the back bridge, turned 180°, and the silica fill).
Trays are the unchanged production files; there are no posts.

## Views

- **200 rounds (2 × 100)**, **150 rounds (100 + 50)** and **Exploded** (layer 2 lifted 40 mm).

## Renders

![iso](renders/9mm-luger_l1_iso.jpg)

![exploded](renders/9mm-luger_l1_exploded.jpg)

![section](renders/9mm-luger_l1_section.jpg)
