# L1 · Integrated Cassette Support

| | |
|---|---|
| Identifier | **L1** (L-series, revision 1, 2026-12-17) |
| Status | Concept |
| Calibers | 9mm Luger |
| Based on | v6 · H1-C (current production): v5 trays and hex posts with the silica band cassettes |
| Model | [Integrated Cassette Support](9mm-luger/integrated-cassette-support/) |
| View in 3D | [viewer → Prototypes → L1](https://luizschaly.github.io/cartridge-inserts/viewer.html#prototype/l1) · [next to v6](https://luizschaly.github.io/cartridge-inserts/viewer.html#prototype/l1/9mm-luger/integrated-cassette-support?cmp=product) |

## Design objective

L-series question: can the silica cassettes be the structural lifting and spacing elements of the stack, replacing
the corner posts? Each end cassette becomes a bridge between the two corner sockets: hex feet seat in the sockets of the tray below, the corner columns carry the tray above on its socket bosses and locate it with the posts' hex pegs. No separate posts; the trays are the unchanged v5 trays; the centre cassette is the v6 one.

## How it is built

The v6 end cassette widened into a bridge spanning both front (or back) sockets: hex columns (AF 9) at the socket positions, linked to the cassette walls, from the tray deck up to the tray above. Hex feet (AF 7.0) drop into the sockets below; hex pegs (AF 3.4) into the socket floors above. The end cassette lid is the v6 lid; the lid space is cut out of the columns.

Capacities don't change: 200 rounds (2 × 100) or 150 (100 + 50) in the same box height as v5/v6. Every combination
(100+100, 100+50, 50+50) was checked with stand-in rounds: no overlaps.

## Evaluation

Strengths:

- No loose posts: the bridge's hex feet sit in the existing corner sockets and its columns carry the next tray on its socket bosses, located by the same hex peg as the v5 post.
- Four fewer pieces per interface (14 instead of 18 for 200 rounds) and nothing small to lose.
- Trays, centre cassette and lids are the unchanged production parts.

Weaknesses:

- Hardest to print: the 2 mm hex feet hang below the cassette floor, so it needs support from the build plate (or a raft) under a 60 mm floor.
- Most PETG (50 g per 200 rounds, +20 g against v6); +13.5 g overall.
- A cracked column scraps the whole bridge, and the bridge is caliber-specific (socket positions: .308 differs).
- The back bridge is the same part turned 180°; the viewer shows it as its own file only because it can't rotate parts.

## L-series comparison (9mm Luger, 200 rounds)

| | H1-C (v6) | L1 | L2 | L3 |
|---|---|---|---|---|
| Supports between layers | 4 hex posts | 2 end bridges (no posts) | 3 pinned cassettes (no posts, no sockets) | 3 cassettes + 2 diagonal posts |
| What carries the layer above | posts | bridge columns | cassette end blocks | cassettes (+ posts) |
| Bearing area under layer 2 | 83.1 mm² | 247.8 mm² | 447.0 mm² | 332.7 mm² |
| Bearing extent (x × y) | 75.2 × 240.0 mm | 77.2 × 247.2 mm | 61.0 × 248.0 mm | 75.2 × 247.4 mm |
| Silica gel, 200 rounds | 30.3 g | 30.3 g | 25.4 g | 30.7 g |
| Plastic, 200 rounds | 289.0 g | 302.5 g | 296.8 g | 285.8 g |
| of which PETG (cassettes, bridges) | 29.7 g | 50.0 g | 43.1 g | 29.9 g |
| Printed pieces, 200 rounds | 18 | 14 | 14 | 16 |
| Part types | 5 | 4 | 6 | 5 |
| Trays | v5, unchanged | v5, unchanged | new (pins + bosses, no sockets) | v5, unchanged |
| Stack height / box | v5 | v5 | v5 | v5 |
| Overlaps (100+100, 100+50, 50+50, with rounds) | none | none | none | none |

Scores, 1 (poor) to 5 (best):

| Criterion | H1-C (v6) | L1 | L2 | L3 |
|---|---|---|---|---|
| Structural stability | 3 | 4 | 5 | 4 |
| Material efficiency | 4 | 3 | 3 | 5 |
| Printability | 5 | 2 | 4 | 5 |
| Modularity | 4 | 3 | 2 | 5 |
| Assembly | 3 | 4 | 4 | 4 |
| Packaging | 5 | 5 | 5 | 5 |
| Maintenance | 4 | 3 | 3 | 4 |
| Design quality | 4 | 3 | 3 | 4 |
| **Total (of 40)** | **32** | **27** | **29** | **36** |
| **Average** | **4.0** | **3.4** | **3.6** | **4.5** |

## Known limitations

- 9mm Luger only until a direction is chosen; every other caliber with bands works the same way.
- Not printed or tested. Bearing areas, masses and silica figures are calculated from the CAD.
- Silica figures: compartments filled to 85 % with beads at 0.70 g/cm³.
- Hardest to print: the 2 mm hex feet hang below the cassette floor, so it needs support from the build plate (or a raft) under a 60 mm floor.

## Printing notes

End bridge: PETG, upright as modeled, support from the build plate under the cassette floor (the feet stand 2 mm below it) or a raft. Lids top side up. Parts marked "unchanged production part" in the model's README are the files in `models/v5/` and
`models/v6/`, referenced, not copied.
