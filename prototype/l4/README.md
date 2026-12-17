# L4 · Interlocking Trays

| | |
|---|---|
| Identifier | **L4** (L-series, revision 1, 2026-12-17) |
| Status | Concept |
| Calibers | 9mm Luger |
| Based on | v6 · H1-C (current production): v5 trays and hex posts with the silica band cassettes |
| Model | [Interlocking Trays](9mm-luger/interlocking-trays/) |
| View in 3D | [viewer → Prototypes → L4](https://luizschaly.github.io/cartridge-inserts/viewer.html#prototype/l4) · [next to v6](https://luizschaly.github.io/cartridge-inserts/viewer.html#prototype/l4/9mm-luger/interlocking-trays?cmp=product) |

## Design objective

A substantially different stacking approach (L4 and L5 were proposed after L1 to L3). Make the tray its own stacking structure, like stacking crates and ammo cans: nothing loose between the layers. Crate-style self-stacking tray: the end silica bays, the hex corner columns and the centre bay are built into the tray, one printed part per layer. The columns' hex pegs drop into the corner sockets of the tray above, like the posts did. Only the three lids are separate (the v6 lids).

## How it is built

The v5 tray with the L1 end bridges (without feet, their sockets filled solid), and the v6 centre cassette body fused on: one printed part per layer, 34.5 mm tall. Hex columns (AF 9) at the four corners carry the tray above on its socket bosses; their AF 3.4 hex pegs drop into its socket floors. The three silica bays take the v6 lids.

Capacities don't change: 200 rounds (2 × 100) or 150 (100 + 50), in the same box height as v5/v6. Every combination
(100+100, 100+50, 50+50) was checked with stand-in rounds: no overlaps.

## Evaluation

Strengths:

- One printed part per layer plus three lids: 8 pieces for 200 rounds (v6: 18). Nothing loose between the layers.
- The stiffest single layer: bays and corner columns are fused to the tray, and the hex pegs key into the sockets above exactly like the posts.
- Same box, same capacities, and it prints upright with no supports (bays open side up, pegs on top).
- Least PETG of all (only the lids, 7.9 g per 200 rounds).

Weaknesses:

- New trays for every caliber (a 100- and a 50-round L4 tray each); v5/v6 trays and cassettes no longer mix with it.
- The silica bays are part of the PLA tray: the beads have to be poured out to dry them (or use drop-in silica sachets); the bay can't go in the oven.
- Each tray is a 34.5 mm tall print instead of 15 mm (about twice the time), and a failed print or a broken column costs the whole tray.
- Heaviest in PLA (299 g per 200 rounds, +18 g against v6 overall).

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
- New trays for every caliber (a 100- and a 50-round L4 tray each); v5/v6 trays and cassettes no longer mix with it.

## Printing notes

Tray: PLA (or PETG), upright as modeled, no supports; 3 perimeters, slow the column tops. Lids: PETG, top side up. Pour the silica beads out to dry them, or fill the bays with standard silica sachets. Parts marked "unchanged production part" in the model's README are the files in `models/v5/` and
`models/v6/`, referenced, not copied.
