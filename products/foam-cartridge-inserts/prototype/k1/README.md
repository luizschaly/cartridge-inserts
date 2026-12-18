# K1: lighter tray supports (9mm)

What stands between two trays, with less plastic. Today three PETG silica cassettes with lids carry the tray above
(one in the caliber band, one in each end band): **21.7 g of PETG and 13.1 g of silica a layer** for the 9mm, 2h46 of
printing. Every K1 concept stands in the same places on the same tray (foam inserts v2, unchanged), is the same
18.33 mm tall and carries the next tray on the same six Ø3.1 pins, so a stack goes together as before. The end
supports sit on the tray's end-band pins, the centre ones in its 0.8 mm pocket.

| | Concept | PETG a layer (CAD) | Print a layer (slicer) | Silica a layer | Parts a layer | Touches the tray above |
|---|---|---|---|---|---|---|
| v2 | three cassettes and lids | 21.7 g | 2h46, 21.7 g | 13.1 g beads | 6 | 924 mm² |
| **A** | light cassettes: 0.8 mm walls, floor and lid; hollow end blocks | 14.5 g (−33 %) | 2h13, 14.1 g | 14.8 g beads | 6 | 840 mm² |
| **B** | sachet frames: open, no floor, no lid; a silica sachet in each | 7.7 g (−65 %) | 1h06, 7.7 g | sachets (room below) | 3 | 240 mm² |
| **C** | hex fins: one 1.2 mm fin per band, hexagonal windows | 5.9 g (−73 %) | 0h52, 5.9 g | none | 3 | 126 mm² |
| **D** | pin props: a hex column on each end-band pin, a centre piece | 4.8 g (−78 %) | 0h53, 4.8 g | none | 5 | 71 mm² |
| **E** | A's centre cassette and C's end fins | 9.5 g (−56 %) | 1h23, 9.3 g | 7.4 g beads | 4 | 480 mm² |

**Chosen: C**, released for all six calibers as foam inserts [v3](../../README.md) and cartridge inserts
[v9](../../../cartridge-inserts/README.md#current-design-v9-fin-carried) (the trays unchanged). The supports didn't have to
hold silica, and without it C carries the tray above with the least plastic that still sits located: three parts a
layer, each on the pins or in the pocket, under a quarter of the plastic. D is lighter still but has five loose parts
a layer, the smallest bearing area, and props that can tip over until the next tray is on. The old cassettes still fit
the same pins, so a layer that should hold silica can take them instead; E remains the choice if every layer should
keep some silica (it halves the plastic and keeps the centre cassette, with the caliber on its lid).

- B's frames take a sachet up to 46.1 × 8.4 mm at each end and 49.8 × 14.8 mm in the centre, 18 mm tall. No particular
  sachet was checked; the tray above closes the frames, so loose beads would spill when it's lifted.
- "Touches the tray above" is how much of each support's top meets the tray above (pins left out). It compares the
  concepts; it is not a strength figure, and the load a stack puts on fins and props is untested.

**Checked by the build** (`checks.json`): two layers with stand-in rounds; no support overlaps a tray, the rounds or
another support; every support is one piece and reaches the tray above.

**Not printed.** The 0.8 mm walls of A and E are two lines of a 0.4 mm nozzle (assumption). PrusaSlicer warns about
print stability on the tall, narrow parts (fins, props, frames, as it already does for the v2 end cassette): use a
brim. Times and grams: PrusaSlicer 2.7.2, 0.4 mm nozzle, 0.2 mm layers, 3 perimeters, 15 % gyroid, PETG density; not
timed prints. 9mm only; the other calibers have the same bands and pins at other sizes.

Files: `9mm-luger/<model>/` holds each concept's parts in their print pose (lids plate-down) and `model.json`;
`_assembly/` the stand-in silica for the views. Built by `generator/build_k1.py`. In the viewer: **One layer**,
**Two layers**, **Parts as printed**, and **▶ Animate** (the supports going on and the next tray coming down).
