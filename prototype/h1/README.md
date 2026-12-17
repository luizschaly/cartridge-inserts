# H1 · Stackable Humidity-Controlled Storage System

| | |
|---|---|
| Identifier | **H1** (revision 1, 2026-12-17) |
| Status | In review: choose a concept for H2 |
| Calibers | 9mm Luger |
| Based on | v5 · 9mm Luger insert (P2 Forge, 100 rounds) and its hex stack posts |
| Report | [report.html](report.html): research, the five concepts, comparison and recommendation |
| View in 3D | [viewer → Prototypes → H1](https://luizschaly.github.io/cartridge-inserts/viewer.html#prototype/h1) |

## Design objective

Keep stored rounds dry with silica gel and passive air circulation, without changing the inserts' footprint, caliber
marking, finger notches, hex corner posts or the 90 × 255 mm box size. Five concepts compare where the desiccant sits,
how air reaches it and how you service it. Every concept is shown with two layers (200 rounds).

## Models

| Code | Model | Box | Silica gel | Added height | Printed parts | Status |
|---|---|---|---|---|---|---|
| H1-A | [Base Tray](9mm-luger/a-base-tray/) | your existing box | 68.6 g | +10 mm | 2 parts, 106 g | concept |
| H1-B | [Drawer Box](9mm-luger/b-drawer-box/) | new, 90 × 255 × 91 mm | 141.8 g or 1–2 × 40 g canisters | +21.4 mm | 5 parts, 465 g | concept |
| H1-C | [Band Cassettes](9mm-luger/c-band-cassettes/) | your existing box | 36.3 g (18.2 g per layer) | none | 4 types, 12 pieces, 29 g | concept |
| H1-D | [End Chimneys](9mm-luger/d-end-chimneys/) | your existing box | 19.0 g | none | 3 types + slotted inserts | concept |
| H1-E | [Twist-Capsule Box](9mm-luger/e-twist-capsule-box/) | new, 90 × 255 × 88 mm | 43.5 g in 3 capsules | +18.4 mm | 5 types, about 420 g | **recommended** |

The concepts were called H1 to H5 in the first draft of the report; they are now H1-A to H1-E so that H2, H3 … stay
free for the next iterations.

## Changes from previous iterations

First prototype iteration: everything here is new. Inserts and posts are the unchanged v5 production parts
(referenced from `models/v5/9mm-luger/`, not copied), except H1-D, which uses a version of the insert with a slot in
each end band.

## Known limitations

- 9mm Luger only. The other calibers wait until a concept is chosen.
- Not printed or tested yet. Seal fit (cord groove, O-rings), the bayonet turn and the silica figures are calculated, not measured.
- Silica figures assume the compartment is filled to 85 % with beads at 0.70 g/cm³.
- H1-A, H1-C and H1-D rely on how well your existing box seals.

## Printing notes

PETG for every box, lid, tray, cassette, chimney and capsule (0.4 mm nozzle, 0.2 mm layers, 4 perimeters on box walls);
PLA for the slotted H1-D insert, like the production inserts. Part STLs sit on z = 0 in their assembled orientation:
print boxes, trays, drawers, cassettes and capsules as they are, and turn lids and covers top-down. Regenerate the
silica beads, not the parts: PLA softens near 60 °C and PETG near 70–80 °C.
