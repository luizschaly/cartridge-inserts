# H1-B · Drawer Box

A new printed 90 × 255 mm box with a full-length desiccant drawer in its 17 mm plinth, a slotted deck under the stack, and a sealed plug lid with a window over a humidity indicator card.

Part of [prototype H1](../../README.md). Caliber: 9mm Luger. Status: concept. Called H2 in the first draft of the humidity report.

| Spec | Value |
|---|---|
| Capacity | 200 rounds (2 × 100-round v5 trays) |
| Silica gel | 141.8 g |
| Added height | +21.4 mm |
| Box | new printed box, 90 × 255 × 91 mm |
| Printed parts | 5 part types, 465.0 g for one of each |
| Checks | all parts watertight, no overlaps in the assembly |

## Printed parts

| File | Part | Material | Mass | Size (mm) |
|---|---|---|---|---|
| `9mm-luger_h1b_box.stl` | Box | PETG | 302.3 g | 90 × 255 × 88.03 |
| `9mm-luger_h1b_drawer.stl` | Drawer | PETG | 51.3 g | 77.1 × 249.2 × 15.7 |
| `9mm-luger_h1b_drawer-cover.stl` | Drawer cover | PETG | 20.3 g | 75.4 × 240.5 × 1.19 |
| `9mm-luger_h1b_lid.stl` | Plug lid | PETG | 85.4 g | 90 × 255 × 12 |
| `9mm-luger_h1b_card-retainer.stl` | Card retainer | PETG | 5.7 g | 58 × 83 × 1.2 |

Part STLs sit on z = 0 and keep their x/y position from the assembly; turn them for printing as noted in the iteration README. `assembly/` holds the pieces of the assembled and service views that are not a plain move of a part file (rotated or service poses, silica fill, the reference box). Inserts and posts are the unchanged v5 production files in `models/v5/9mm-luger/`.

## Renders

![iso](renders/9mm-luger_h1b_iso.jpg)
![service](renders/9mm-luger_h1b_service.jpg)
![section](renders/9mm-luger_h1b_section.jpg)
