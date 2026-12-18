# K2: end supports with the centre cassette kept (9mm)

K1 replaced all three silica cassettes. K2 keeps **at least one cassette a layer**: the v2 centre cassette and its lid
stay as they are (the same files: 9.5 g of PETG, 6.7 g of silica beads, the caliber on the lid) and only the two end
(corner) cassettes and their lids are replaced. Every end support stands on the tray's two end-band pins (foam inserts
v2 tray, unchanged except in E), is 18.33 mm tall and carries the next tray on the same pins.

| | End supports | PETG a layer (CAD) | Print a layer (slicer) | Silica a layer | Parts a layer | Touches the tray above |
|---|---|---|---|---|---|---|
| v2 | two end cassettes and lids (+ centre cassette) | 21.7 g | 2h46 | 13.1 g beads | 6 | 924 mm² |
| **A** | end fins: K1-C's 1.2 mm hex fin | 13.1 g (−40 %) | 1h38 | 6.7 g | 4 | 526 mm² |
| **B** | rail columns: two hex columns on the pins, tied by a 2 mm rail | 12.3 g (−43 %) | 1h32 | 6.7 g | 4 | 483 mm² |
| **C** | pin props: K1-D's loose prop on each of the 4 pins | 12.3 g (−43 %) | 1h42 | 6.7 g | 6 | 491 mm² |
| **D** | sachet frames: K1-B's open frame, a sachet in each | 14.3 g (−34 %) | 1h48 | 6.7 g + 2 sachets | 4 | 597 mm² |
| **E** | tray legs: four hex legs printed on the tray | 9.5 g (−56 %) | 1h06 + 25 min more per tray | 6.7 g | 2 | 483 mm² |

The centre cassette alone touches the tray above on 444 mm². E's tray takes 2.5 g more PLA (8h41 and 70.3 g instead of
8h16 and 67.7 g) and prints 35.7 mm tall; the legs grow straight up from the deck, with no supports.

**Chosen: B**, released for all six calibers as foam inserts [v4](../../README.md) and cartridge inserts
[v10](../../../cartridge-inserts/README.md#current-design-v10-centre-cassette-and-rail-columns). The same plastic as C's four props but one part per end that sits on both pins and can't tip, and
the shortest print of the separate parts. A carries the tray above on a little more for 0.8 g more. D if the ends should
keep adding silica (a sachet up to 46.1 × 8.4 mm, 18 mm tall, at each end; no particular sachet was checked). E has the
fewest parts but puts breakable legs on every tray: a broken leg means a new tray.

Nothing has been printed. The bearing area is a comparison, not a strength figure; how a stack loads the end supports
is untested. PrusaSlicer warns about print stability on all the tall, narrow end parts: use a brim.

Each model folder holds its end-support STL in its print pose (E: the tray with legs) and `model.json`; the centre
cassette, tray and pads come from `models/v2/`. `_shared/` holds the stand-in rounds, `checks.json` the figures above.
Built by `generator/build_k2.py`. In the viewer: **One layer**, **Two layers**, **Parts as printed**, and a **Stacking**
animation.
