# L3 · Hybrid Support Architecture

| | |
|---|---|
| Identifier | **L3** (L-series, revision 1, 2026-12-17) |
| Status | Concept · **recommended direction** |
| Calibers | 9mm Luger |
| Based on | v6 · H1-C (current production): v5 trays and hex posts with the silica band cassettes |
| Model | [Hybrid Support](9mm-luger/hybrid-support/) |
| View in 3D | [viewer → Prototypes → L3](https://luizschaly.github.io/cartridge-inserts/viewer.html#prototype/l3) · [next to v6](https://luizschaly.github.io/cartridge-inserts/viewer.html#prototype/l3/9mm-luger/hybrid-support?cmp=product) |

## Design objective

L-series question: can the silica cassettes be the structural lifting and spacing elements of the stack, replacing the corner posts? The v6 cassettes grow 0.2 mm to the full gap, so they carry the tray above along the three bands, and only two diagonal corner posts remain (front left, back right) to locate it. Trays unchanged.

## How it is built

The v6 cassettes, 0.2 mm taller so they reach the tray above (18.33 mm), and two v5 hex posts per interface in the front-left and back-right sockets. The other two sockets stay empty. Trays, posts and lids are unchanged production parts.

Capacities don't change: 200 rounds (2 × 100) or 150 (100 + 50), in the same box height as v5/v6. Every combination
(100+100, 100+50, 50+50) was checked with stand-in rounds: no overlaps.

## Evaluation

Strengths:

- The cassettes grow 0.2 mm to the full gap and carry the tray above along the three bands (333 mm² over the full length); two diagonal hex posts keep it from sliding or turning.
- Lightest system (285.8 g per 200 rounds, 3 g under v6) with unchanged trays and posts; the lids are the v6 lids.
- Prints like v6, no supports. Half the posts to place.
- Falls back to v6 behaviour if a cassette is left out: the posts still locate the tray.

Weaknesses:

- Two load paths of equal height (cassettes and posts): real prints will put the load on whichever is a few tenths taller. Either one is strong enough alone, but this needs a print test.
- Stability depends on all three cassettes being in place; with cassettes missing the tray rests on only two posts.
- Still two loose posts per interface.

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

## Printing notes

As v6: cassettes PETG open side up, lids top side up, posts standing, no supports. Parts marked "unchanged production part" in the model's README are the files in `models/v5/` and
`models/v6/`, referenced, not copied.
