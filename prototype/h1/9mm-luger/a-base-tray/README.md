# H1-A · Base Tray

A 10 mm desiccant tray under the stack, in your existing box. Loose beads in a honeycomb under a snap-in slotted grille; hex pegs key the tray into the bottom insert's corner sockets.

Part of [prototype H1](../../README.md). Caliber: 9mm Luger. Status: concept. Called H1 in the first draft of the humidity report.

| Spec | Value |
|---|---|
| Capacity | 200 rounds (2 × 100-round v5 trays) |
| Silica gel | 68.6 g |
| Added height | +10.0 mm |
| Box | your existing box |
| Printed parts | 2 part types, 105.6 g for one of each |
| Checks | all parts watertight, no overlaps in the assembly |
| Box inner height needed | 76.6 mm |

## Printed parts

| File | Part | Material | Mass | Size (mm) |
|---|---|---|---|---|
| `9mm-luger_h1a_base-tray.stl` | Base tray | PETG | 77.3 g | 85 × 250 × 11.2 |
| `9mm-luger_h1a_grille.stl` | Grille | PETG | 28.3 g | 81.3 × 246.3 × 1.6 |

Part STLs sit on z = 0 and keep their x/y position from the assembly; turn them for printing as noted in the iteration README. `assembly/` holds the pieces of the assembled and service views that are not a plain move of a part file (rotated or service poses, silica fill, the reference box). Inserts and posts are the unchanged v5 production files in `models/v5/9mm-luger/`.

## Renders

![iso](renders/9mm-luger_h1a_iso.jpg)
![service](renders/9mm-luger_h1a_service.jpg)
![section](renders/9mm-luger_h1a_section.jpg)
