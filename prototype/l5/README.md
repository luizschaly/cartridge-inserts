# L5 · Spine Carriers

| | |
|---|---|
| Identifier | **L5** (L-series, revision 1, 2026-12-17) |
| Status | Concept |
| Calibers | 9mm Luger |
| Based on | v6 · H1-C (current production): v5 trays and hex posts with the silica band cassettes |
| Model | [Spine Carriers](9mm-luger/spine-carriers/) |
| View in 3D | [viewer → Prototypes → L5](https://luizschaly.github.io/cartridge-inserts/viewer.html#prototype/l5) · [next to v6](https://luizschaly.github.io/cartridge-inserts/viewer.html#prototype/l5/9mm-luger/spine-carriers?cmp=product) |

## Design objective

A substantially different stacking approach (L4 and L5 were proposed after L1 to L3). Carry every layer from two side spines instead of from the layer below, so the stack lifts out in one piece. Two spines stand in the finger-notch channels, one per side, with a ledge under every tray and a finger loop above the top one. The trays never touch each other: each hangs on its ledges, and lifting the two spines lifts the whole stack out of the box. Trays are v5 with the notch floor opened; cassettes are v6.

## How it is built

Two PETG spines, one in each finger-notch channel (the right one is the left one mirrored). Each is a trapezoid bar in the notch with a 2 mm ledge under every tray (11 × 18 mm, beside the notch, in the band between the blocks) and a finger loop above the top tray. The trays are v5 with the 3 mm notch floor cut away so the bar passes; the v6 cassettes sit on them unchanged.

Capacities don't change: 200 rounds (2 × 100) or 150 (100 + 50), in a box 2 mm taller inside than v5/v6 (the trays stand on the spine ledges). Every combination
(100+100, 100+50, 50+50) was checked with stand-in rounds: no overlaps.

## Evaluation

Strengths:

- Lifting the two spines by their finger loops lifts the whole stack out of the box at once.
- The trays never touch each other, so any tray comes out once a spine is pulled sideways; the v6 cassettes stay removable PETG parts.
- Trays are v5 with only the notch floor opened; no posts and no sockets used.
- The spine prints lying on its outer face with no supports.

Weaknesses:

- Each tray is held only at its middle, on two ledges 18 mm long (62 mm² of contact on the cored underside): the ends can rock if a tray is loaded unevenly; the box walls keep it level in storage.
- Fiddly assembly: with both spines in place a tray can't pass the ledges, so all trays go onto one spine first and the second spine slides in from the side.
- The box needs 2 mm more inside height (68.6 mm for 200 rounds), and each stack height needs its own spine length (.308 at 4 layers: about 300 mm, too tall for many printers).
- The spines fill the finger notches; the loops on top take over their job.

## L-series comparison (9mm Luger, 200 rounds)

| | H1-C (v6) | L1 | L2 | L3 | L4 | L5 |
|---|---|---|---|---|---|---|
| Supports between layers | 4 hex posts | 2 end bridges (no posts) | 3 pinned cassettes (no posts, no sockets) | 3 cassettes + 2 diagonal posts | none: built into each tray | 2 spines per stack |
| What carries the layer above | posts | bridge columns | cassette end blocks | cassettes (+ posts) | the tray's own corner columns | spine ledges (trays never touch) |
| Bearing area under layer 2 | 83.1 mm² | 247.8 mm² | 447.0 mm² | 332.7 mm² | 247.8 mm² | 62.0 mm² |
| Bearing extent (x × y) | 75.2 × 240.0 mm | 77.2 × 247.2 mm | 61.0 × 248.0 mm | 75.2 × 247.4 mm | 77.2 × 247.2 mm | 70.0 × 18.0 mm |
| Silica gel, 200 rounds | 30.3 g | 30.3 g | 25.4 g | 30.7 g | 30.3 g | 30.3 g |
| Plastic, 200 rounds | 289.0 g | 302.5 g | 296.8 g | 285.8 g | 307.0 g | 309.1 g |
| of which PETG (cassettes, bridges) | 29.7 g | 50.0 g | 43.1 g | 29.9 g | 7.9 g | 59.8 g |
| Printed pieces, 200 rounds | 18 | 14 | 14 | 16 | 8 | 16 |
| Part types | 5 | 4 | 6 | 5 | 4 | 7 |
| Trays | v5, unchanged | v5, unchanged | new (pins + bosses, no sockets) | v5, unchanged | new (bays and columns built in) | v5 with the notch floor opened |
| Box inner height, 200 rounds | 66.6 mm | 66.6 mm | 66.6 mm | 66.6 mm | 66.6 mm | 68.6 mm |
| Overlaps (100+100, 100+50, 50+50, with rounds) | none | none | none | none | none | none |

Scores, 1 (poor) to 5 (best):

| Criterion | H1-C (v6) | L1 | L2 | L3 | L4 | L5 |
|---|---|---|---|---|---|---|
| Structural stability | 3 | 4 | 5 | 4 | 5 | 2 |
| Material efficiency | 4 | 3 | 3 | 5 | 3 | 3 |
| Printability | 5 | 2 | 4 | 5 | 4 | 4 |
| Modularity | 4 | 3 | 2 | 5 | 2 | 3 |
| Assembly | 3 | 4 | 4 | 4 | 5 | 2 |
| Packaging | 5 | 5 | 5 | 5 | 5 | 3 |
| Maintenance | 4 | 3 | 3 | 4 | 2 | 4 |
| Design quality | 4 | 3 | 3 | 4 | 4 | 3 |
| **Total (of 40)** | **32** | **27** | **29** | **36** | **30** | **24** |
| **Average** | **4.0** | **3.4** | **3.6** | **4.5** | **3.8** | **3.0** |

## Known limitations

- 9mm Luger only until a direction is chosen; every other caliber with bands works the same way.
- Not printed or tested. Bearing areas, masses and silica figures are calculated from the CAD.
- Silica figures: compartments filled to 85 % with beads at 0.70 g/cm³.
- Each tray is held only at its middle, on two ledges 18 mm long (62 mm² of contact on the cored underside): the ends can rock if a tray is loaded unevenly; the box walls keep it level in storage.

## Printing notes

Spines: PETG, lying on the outer (x = 0) face, no supports. Trays: PLA, as v5. Assembly: stand the left spine up, slide the trays onto its ledges from the right, bottom first, then slide the right spine in from the side. Parts marked "unchanged production part" in the model's README are the files in `models/v5/` and
`models/v6/`, referenced, not copied.
