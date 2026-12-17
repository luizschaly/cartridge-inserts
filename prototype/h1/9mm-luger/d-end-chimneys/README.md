# H1-D · End Chimneys

Two vertical silica chimneys through slots in the end bands of every insert, serviced from the top with a loop-handled cap. Uses a slotted version of the insert.

Part of [prototype H1](../../README.md). Caliber: 9mm Luger. Status: concept. Called H4 in the first draft of the humidity report.

| Spec | Value |
|---|---|
| Capacity | 200 rounds (2 × 100-round v5 trays) |
| Silica gel | 19.0 g |
| Added height | none |
| Box | your existing box |
| Printed parts | 3 part types, 137.4 g for one of each |
| Checks | all parts watertight, no overlaps in the assembly |
| Box inner height needed | 66.6 mm |
| Slotted insert | min. wall 1.72 mm, 125.6 g PLA |

## Printed parts

| File | Part | Material | Mass | Size (mm) |
|---|---|---|---|---|
| `9mm-luger_h1d_insert-slotted.stl` | Insert with end slots | PLA | 125.6 g | 85 × 250 × 14.96 |
| `9mm-luger_h1d_chimney.stl` | Chimney | PETG | 8.7 g | 49.4 × 9.8 × 50.05 |
| `9mm-luger_h1d_chimney-cap.stl` | Chimney cap | PETG | 3.1 g | 49.4 × 9.8 × 18.93 |

Part STLs sit on z = 0 and keep their x/y position from the assembly; turn them for printing as noted in the iteration README. `assembly/` holds the pieces of the assembled and service views that are not a plain move of a part file (rotated or service poses, silica fill, the reference box). Inserts and posts are the unchanged v5 production files in `models/v5/9mm-luger/`.

## Renders

![iso](renders/9mm-luger_h1d_iso.jpg)
![service](renders/9mm-luger_h1d_service.jpg)
![section](renders/9mm-luger_h1d_section.jpg)
