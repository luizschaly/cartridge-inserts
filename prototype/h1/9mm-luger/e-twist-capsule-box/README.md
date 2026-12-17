# H1-E · Twist-Capsule Box

A new printed box with three round silica capsules in a sealed floor plenum. Each capsule twists out from underneath (bayonet + O-ring) without opening the lid. Sealed plug lid with an indicator-card window.

Part of [prototype H1](../../README.md). Caliber: 9mm Luger. Status: recommended. Called H5 in the first draft of the humidity report.

| Spec | Value |
|---|---|
| Capacity | 200 rounds (2 × 100-round v5 trays) |
| Silica gel | 43.5 g |
| Added height | +18.4 mm |
| Box | new printed box, 90 × 255 × 88 mm |
| Printed parts | 5 part types, 384.2 g for one of each |
| Checks | all parts watertight, no overlaps in the assembly |

## Printed parts

| File | Part | Material | Mass | Size (mm) |
|---|---|---|---|---|
| `9mm-luger_h1e_box.stl` | Box | PETG | 274.1 g | 90 × 255 × 85.03 |
| `9mm-luger_h1e_capsule.stl` | Capsule | PETG | 16.1 g | 66 × 66 × 14.9 |
| `9mm-luger_h1e_capsule-cover.stl` | Capsule cover | PETG | 2.9 g | 56.2 × 56.2 × 1.18 |
| `9mm-luger_h1e_lid.stl` | Plug lid | PETG | 85.4 g | 90 × 255 × 12 |
| `9mm-luger_h1e_card-retainer.stl` | Card retainer | PETG | 5.7 g | 58 × 83 × 1.2 |

Part STLs sit on z = 0 and keep their x/y position from the assembly; turn them for printing as noted in the iteration README. `assembly/` holds the pieces of the assembled and service views that are not a plain move of a part file (rotated or service poses, silica fill, the reference box). Inserts and posts are the unchanged v5 production files in `models/v5/9mm-luger/`.

## Renders

![iso](renders/9mm-luger_h1e_iso.jpg)
![service](renders/9mm-luger_h1e_service.jpg)
![section](renders/9mm-luger_h1e_section.jpg)
