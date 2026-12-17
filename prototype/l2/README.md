# L2 · Distributed Cassette Support

| | |
|---|---|
| Identifier | **L2** (L-series, revision 1, 2026-12-17) |
| Status | Concept |
| Calibers | 9mm Luger |
| Based on | v6 · H1-C (current production): v5 trays and hex posts with the silica band cassettes |
| Model | [Distributed Cassette Support](9mm-luger/distributed-cassette-support/) |
| View in 3D | [viewer → Prototypes → L2](https://luizschaly.github.io/cartridge-inserts/viewer.html#prototype/l2) · [next to v6](https://luizschaly.github.io/cartridge-inserts/viewer.html#prototype/l2/9mm-luger/distributed-cassette-support?cmp=product) |

## Design objective

L-series question: can the silica cassettes be the structural lifting and spacing elements of the stack, replacing the corner posts? All three cassettes carry the tray above. Each has solid end blocks: pins on top drop into blind holes in bosses under the tray above; the end cassettes sit on two short pins on the tray below and the centre one keys into the caliber plate as before. The trays lose their corner sockets and gain the pins and bosses.

## How it is built

All three cassettes are G = 18.33 mm tall (the full gap) with 6 mm solid end blocks. Each block has a Ø 3.1 mm pin on top that drops into a blind hole in a boss under the tray above. The end cassettes sit on two Ø 3.1 mm pins on the tray deck; the centre cassette keys into the caliber plate as in v6. The trays are rebuilt without corner sockets, with the deck pins and the six bosses.

Capacities don't change: 200 rounds (2 × 100) or 150 (100 + 50), in the same box height as v5/v6. Every combination
(100+100, 100+50, 50+50) was checked with stand-in rounds: no overlaps.

## Evaluation

Strengths:

- Stiffest stack: 447 mm² of bearing on six pinned blocks along the full 248 mm length.
- No posts and no corner sockets: every support is also a silica compartment.
- Pins locate every cassette, so nothing slides when the box is carried.

Weaknesses:

- Needs new trays (pins on the deck, bosses under it) for every caliber: v5/v6 trays no longer stack with it.
- The solid end blocks take cavity space: 25.4 g of silica per 200 rounds, 16 % less than v6.
- The bearing is narrower (61 mm across) than the corner posts (75 mm), and 3 mm pins can snap or wear.
- Losing the hex corner sockets changes a visible part of the product's identity.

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
- Needs new trays (pins on the deck, bosses under it) for every caliber: v5/v6 trays no longer stack with it.

## Printing notes

Cassettes: PETG, upright as modeled (pins up). Trays: PLA, top up, no supports (the bosses are inside the cored underside). Lids top side up. Parts marked "unchanged production part" in the model's README are the files in `models/v5/` and
`models/v6/`, referenced, not copied.
