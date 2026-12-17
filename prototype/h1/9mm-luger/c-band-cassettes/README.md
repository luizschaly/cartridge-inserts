# H1-C · Band Cassettes

Closed, slotted silica cassettes in the empty bands of every layer: one keyed onto the caliber plate and one at each end. Fits the existing box with no added height.

Part of [prototype H1](../../README.md). Caliber: 9mm Luger. Status: concept. Called H3 in the first draft of the humidity report.

| Spec | Value |
|---|---|
| Capacity | 200 rounds (2 × 100-round v5 trays) |
| Silica gel | 36.3 g (18.2 g per layer) |
| Added height | none |
| Box | your existing box |
| Printed parts | 4 part types, 9.9 g for one of each |
| Checks | all parts watertight, no overlaps in the assembly |
| Box inner height needed | 66.6 mm |

## Printed parts

| File | Part | Material | Mass | Size (mm) |
|---|---|---|---|---|
| `9mm-luger_h1c_cassette-centre.stl` | Centre cassette | PETG | 4.3 g | 61 × 16.8 × 17.53 |
| `9mm-luger_h1c_cassette-centre-lid.stl` | Centre cassette lid | PETG | 1.2 g | 58.2 × 14 × 1.2 |
| `9mm-luger_h1c_cassette-end.stl` | End cassette | PETG | 3.6 g | 59 × 12.1 × 16.93 |
| `9mm-luger_h1c_cassette-end-lid.stl` | End cassette lid | PETG | 0.8 g | 56.2 × 9.3 × 1.2 |

Part STLs sit on z = 0 and keep their x/y position from the assembly; turn them for printing as noted in the iteration README. `assembly/` holds the pieces of the assembled and service views that are not a plain move of a part file (rotated or service poses, silica fill, the reference box). Inserts and posts are the unchanged v5 production files in `models/v5/9mm-luger/`.

## Renders

![iso](renders/9mm-luger_h1c_iso.jpg)
![service](renders/9mm-luger_h1c_service.jpg)
![section](renders/9mm-luger_h1c_section.jpg)
