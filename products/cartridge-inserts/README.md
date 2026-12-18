# Cartridge inserts

**[Open the 3D viewer →](https://luizschaly.github.io/gun-3d-accessories/viewer.html#cartridge-inserts)** (always shows the latest models on `main`)

One of the products in this repository; see the [repository README](../../README.md) for the others and the viewer.

3D-printable storage trays for **9mm Luger, .45 ACP, .38 TPC, .357 Magnum, .22 LR and .308 Winchester**, sized to drop
into a 90 × 255 mm outer box (the box isn't modeled). Every tray is 85 × 250 mm.

## Current design: v10 (centre cassette and rail columns)

v10 keeps **one silica cassette a layer**: the v8 centre cassette and its lid, unchanged, with the caliber on the lid.
The two end cassettes are replaced by **rail columns**: at each end, a hexagonal column over each of the tray's two
end-band pins, the full gap tall and ending in the same Ø3.1 mm pin, tied by a 2 mm rail along the deck so the part
can't tip. The trays, centre cassette and lid are the v8 files (not copied); pins, pocket, layer pitch, stacks and box
heights are v8's. Chosen from five end supports compared in prototype K2 of the foam inserts
([`../foam-cartridge-inserts/prototype/k2/`](../foam-cartridge-inserts/prototype/k2/README.md)).

| Caliber | PETG per layer (centre cassette and lid + 2 rail columns) | v8 cassettes | Saved | Silica per layer (v8) | Columns across flats | Print a layer of supports, 0.4 / 0.6 mm | Supports on the tray above |
|---|---|---|---|---|---|---|---|
| 9mm Luger | 9.5 + 2 × 1.4 g = **12.3 g** | 21.7 g | 43 % | 6.7 g (13.1 g) | 5.6 mm | 1h32 / 0h49 | 483 mm² |
| .45 ACP | 10.0 + 2 × 1.5 g = **13.0 g** | 23.0 g | 43 % | 7.3 g (14.3 g) | 5.6 mm | 1h39 / 0h52 | 479 mm² |
| .38 TPC (Taurus) | 9.5 + 2 × 1.4 g = **12.3 g** | 21.7 g | 43 % | 6.7 g (13.1 g) | 5.6 mm | 1h32 / 0h49 | 479 mm² |
| .357 Magnum | 11.8 + 2 × 1.8 g = **15.4 g** | 29.6 g | 48 % | 9.1 g (20.7 g) | 5.6 mm | 1h56 / 1h01 | 481 mm² |
| .22 Long Rifle | 8.7 + 2 × 1.2 g = **11.1 g** | 22.5 g | 51 % | 5.7 g (13.5 g) | 5.6 mm | 1h23 / 0h44 | 481 mm² |
| .308 Winchester | 19.3 + 2 × 4.0 g = **27.3 g** | 48.1 g | 43 % | 16.7 g (35.3 g) | 6.4 mm | 3h21 / 1h41 | 495 mm² |

Grams are CAD masses (PETG 1.27 g/cm³); times are PrusaSlicer 2.7.2 estimates with the cassette settings (v8: a 9mm
cassette set took 2 h 46 m). The v8 cassettes carry the tray above on 924 mm² (9mm), the centre cassette alone on
444 mm². The columns are 5.6 mm across flats (1.0 mm round the socket over the tray pin); the .308's, 43 mm tall, are
6.4 mm (an assumption, for stiffness). Nothing has been printed: how a tall stack loads the columns is untested, so try
two layers before stacking a set. PrusaSlicer warns about the stability of these tall, slender parts: use a brim.

**Using them:** fill the centre cassette about 85 % with silica beads, close the lid and set it in the pocket; set a
rail column pair on the pins at each end; then the next tray on top. The v8 end cassettes still fit the same pins, if
a layer should hold more silica. v9 and v8 are kept below (**Compare with …** in the viewer).

## v9 (fin-carried)

v9 was v8 with **three hex fins a layer instead of the three silica cassettes**: the same trays (the v8 files, not
copied), the same pins, pocket, layer pitch, stacks and box heights. The fins were chosen from five lighter supports
compared in prototype K1 of the foam inserts ([`../foam-cartridge-inserts/prototype/k1/`](../foam-cartridge-inserts/prototype/k1/README.md)).

- Each fin is an upright PETG plate with hexagonal windows (9 mm across flats, corner up so nothing bridges flat; one
  row, two on the .357, a honeycomb of four on the .308) and a Ø5.2 mm tube at each pin. It is the full gap tall and
  ends in the same two Ø3.1 mm pins as a cassette, which drop into the tray above.
- The **end fins** stand on the two end-band pins of the tray (sockets in the tubes); the same file goes at both ends.
  The **centre fin** stands on a 1.2 mm ring in the tray's 0.8 mm pocket.
- **No silica.** The v8 cassettes still fit the same pins and pocket, so any layer that should hold silica gel takes
  them instead (or keep a sachet in the box).

| Caliber | Fin height | Fin thickness | PETG per layer (2 end + centre) | v8 cassettes | Saved | Print a layer of fins, 0.4 / 0.6 mm | Fins on the tray above |
|---|---|---|---|---|---|---|---|
| 9mm Luger | 18.33 mm | 1.2 mm | 1.8 + 1.8 + 2.3 g = **5.9 g** | 21.7 g | 73 % | 0h52 / 0h26 | 126 mm² |
| .45 ACP | 19.81 mm | 1.2 mm | 2.0 + 2.0 + 2.5 g = **6.5 g** | 23.0 g | 72 % | 0h57 / 0h29 | 126 mm² |
| .38 TPC (Taurus) | 18.33 mm | 1.2 mm | 1.8 + 1.8 + 2.3 g = **5.9 g** | 21.7 g | 73 % | 0h52 / 0h26 | 126 mm² |
| .357 Magnum | 24.21 mm | 1.2 mm | 2.2 + 2.2 + 2.7 g = **7.1 g** | 29.6 g | 76 % | 1h07 / 0h32 | 126 mm² |
| .22 Long Rifle | 15.97 mm | 1.2 mm | 1.5 + 1.5 + 2.0 g = **5.0 g** | 22.5 g | 78 % | 0h46 / 0h23 | 126 mm² |
| .308 Winchester | 43.12 mm | 1.6 mm | 4.0 + 4.0 + 5.0 g = **13.0 g** | 48.1 g | 73 % | 1h54 / 0h55 | 138 mm² |

Grams are CAD masses (PETG 1.27 g/cm³); times are PrusaSlicer 2.7.2 estimates with the cassette settings (v8: a 9mm
cassette set took 2 h 46 m). "Fins on the tray above" is how much of their tops (pins left out) meets the next tray;
the v8 cassettes give 924 mm² on the 9mm. It's a comparison, not a strength figure. The fins are 1.2 mm thick (three
lines of a 0.4 mm nozzle); the .308 fins, 43 mm tall, are 1.6 mm (an assumption, for stiffness). Nothing has been
printed: how a tall stack loads the fins is untested, so try two layers before stacking a set. PrusaSlicer warns
about the stability of these tall, thin parts on the bed: use a 3–5 mm brim.

**Using them:** set an end fin on the pins at each end and the centre fin in the pocket, then the next tray on top so
the fin pins drop into it.

## v8 (L2, cassette-carried, audit fixes)

Each layer is one tray and three silica-gel cassettes. The cassettes sit in the empty bands between the rounds (one
around the caliber name between the finger notches, one at each end) and are the full gap tall, so they **carry the
tray above**. Pins locate everything; there are no posts.

- Two short pins on each end band locate the end cassettes; the centre cassette drops into a 0.8 mm pocket in the tray
  (0.25 mm clearance per side), with the caliber name engraved in the pocket floor.
- Each cassette has a Ø 3.1 mm pin on each end block that drops into a blind hole under the tray above.
- Trays: hexagonal holes (1.0 mm over the rim) in two blocks, faceted finger notches, caliber and count on both end
  faces, fluted sides and a knurled deck.

| Caliber | Rounds per tray | Layout | Tray (PLA) | Silica per layer | Cassettes per layer (PETG) | Box inner height |
|---|---|---|---|---|---|---|
| 9mm Luger | 100 | two blocks of 50, rows 6-5-6-5-6-5-6-5-6 | 126.9 g | 13.1 g | 21.7 g | 35.9 / 69.2 mm for 100 / 200 rounds |
| .45 ACP | 50 | two blocks of 25, rows 4-3-4-3-4-3-4 | 119.9 g | 14.3 g | 23.0 g | 38.6 / 74.6 / 110.6 / 146.6 mm for 50 / 100 / 150 / 200 rounds |
| .38 TPC (Taurus) | 100 | two blocks of 50, rows 6-5-6-5-6-5-6-5-6 | 127.2 g | 13.1 g | 21.7 g | 35.9 / 69.2 mm for 100 / 200 rounds |
| .357 Magnum | 75 | two blocks, 8 + 7 staggered rows of 5 (40 + 35) | 150.9 g | 20.7 g | 29.6 g | 46.6 / 90.6 / 134.6 mm for 75 / 150 / 225 rounds |
| .22 Long Rifle | 150 | two blocks of 75, rows 8-7-8-7-8-7-8-7-8-7 | 152.6 g | 13.5 g | 22.5 g | 31.6 / 60.6 mm for 150 / 300 rounds |
| .308 Winchester | 50 | two blocks of 25, rows 4-3-4-3-4-3-4 | 222.8 g | 35.3 g | 48.1 g | 77.3 / 152.0 / 226.8 / 301.5 mm for 50 / 100 / 150 / 200 rounds |

The box height includes the 2.4 mm pins on top of the stack. .45 ACP and .308 hold 50 per tray (100 doesn't fit with
finger notches on both sides); .357 Magnum holds 75 (40 + 35: the back block has one row fewer, spaced a little wider).

**What changed from v7**

| Change | Calibers | Result |
|---|---|---|
| Centre cassette has a flat bottom and sits in a 0.8 mm tray pocket, instead of standing on a key ring 0.6 mm below its floor | all | prints flat: 961 mm² on the bed instead of 130; 69 mm² over air instead of 930 (9mm) |
| Lids exported plate-down, lip up (the way they print) | all | 705 mm² on the bed instead of 121; no overhang warnings (9mm centre lid) |
| Centre lid label 0.6 mm deep | all | clean filament change at Z = 0.6 for a two-colour label |
| .38 TPC sized from the Taurus/CBC drawing: rim 9.95, overall length 29.69 mm (max values) | .38 TPC | 1.15 mm taller layer pitch (33.29 instead of 32.14 mm); same 100-round layout |
| Hollow pockets under the tray reach 0.8 mm higher (1.6 mm deck instead of 2.4 mm) | .308, .357, .22 LR | −12.8 / −3.9 / −2.5 g of plastic (CAD); the cassette bearing area is unchanged |
| 1.8 mm walls between holes instead of 2.4 mm (columns 0.6 mm closer) | .308 | included in the −12.8 g above |

The .45 ACP keeps its 2.4 mm walls: at 1.8 mm its tray came out 14.7 g *heavier*, because the closer holes leave no
room for the side windows in the hole walls.

**Using them:** set the end cassettes on the pins of each end band and the centre cassette in its pocket, fill them about
85 % with silica beads, close the lids, then set the next tray on top so the cassette pins drop into it. Lift a tray to
reach the lids below it. Trays and cassettes of different versions don't mix.

## Split trays for 180 mm beds

Every v8 tray also comes **cut in two halves**, for printers smaller than the 250 mm tray: each half is
85 × 131 mm and fits a 180 × 180 mm bed. The halves join with **slide-lock hooks** (prototype S1-D of the foam
inserts): put them end to end 13 mm out of line, push them together, then slide them into line until the bump clicks.
Each half has one L-shaped hook in its bottom 7 mm that runs into a tunnel in the other half and ends under a tongue,
so the halves are locked sideways, end to end and up and down; slide them back to separate them.

Where the tray is the same turned round (9mm, .45 ACP, .38 TPC, .22 LR) both halves are **one file printed twice**,
the second copy turned 180°. The .357 Magnum (40 + 35 rounds) and .308 Winchester trays aren't, so they have a front
and a back half. The halves stack, take the cassettes and hold the rounds exactly like the whole tray.

| Caliber | Print | Each half (mm) | Time per tray, 0.4 / 0.6 mm nozzle | PLA per tray | Whole tray |
|---|---|---|---|---|---|
| 9mm Luger | one half, twice | 85 × 130.9 | 15h40 / 8h00 | 129 g | 15h46 / 7h56, 126 g |
| .45 ACP | one half, twice | 85 × 130.9 | 15h54 / 7h48 | 124 g | 15h50 / 7h38, 119 g |
| .38 TPC (Taurus) | one half, twice | 85 × 130.9 | 15h44 / 8h00 | 129 g | 15h47 / 7h58, 126 g |
| .357 Magnum | front half + back half | 85 × 130.9 | 21h08 / 10h31 | 158 g | 20h44 / 10h19, 152 g |
| .22 Long Rifle | one half, twice | 85 × 130.9 | 23h56 / 11h16 | 160 g | 24h03 / 11h17, 156 g |
| .308 Winchester | front half + back half | 85 × 130.9 | 26h59 / 13h49 | 237 g | 26h58 / 13h36, 228 g |

Times and PLA are PrusaSlicer 2.7.2 estimates on the same settings as the whole trays. The halves weigh a little more
than the whole tray because the 18 mm round the joint is solid (no hollow pockets there). Within that band the caliber
name in the centre pocket is engraved twice, small, once on each half.

The fit is untested: sliding faces have 0.15 mm clearance (for a 0.4 mm nozzle). Use elephant-foot compensation,
since the hooks and tunnels start on the first layer. Print one tray and check the slide before printing a set.

## Printing

Print every part as exported, with no supports: trays top up, cassettes open side up, **lids plate-down** (lip up).

| | 0.4 mm nozzle (default) | 0.6 mm nozzle (fast) |
|---|---|---|
| Layer height | 0.2 mm | 0.3 mm |
| Line width | 0.45 mm | 0.65 mm |
| Perimeters | 3 | 2 |
| Top / bottom layers | 5 / 4 | 5 / 4 |
| Infill | 15 % gyroid (infill is under 1.5 % of the filament; density and pattern barely matter) | 15 % gyroid |
| Use for | best detail on the knurled deck and the lettering | about half the time; print one tray first and check the knurl texture and the lettering |

Tray print time and filament (PrusaSlicer 2.7.2 estimates at MK3S-class speeds, PLA, not timed prints):

| Caliber | 0.4 mm nozzle | 0.6 mm nozzle |
|---|---|---|
| 9mm Luger | 15 h 46 m · 125.8 g | 7 h 56 m · 128.3 g |
| .45 ACP | 15 h 50 m · 118.9 g | 7 h 38 m · 121.6 g |
| .38 TPC | 15 h 47 m · 126.1 g | 7 h 58 m · 128.4 g |
| .357 Magnum | 20 h 44 m · 151.8 g | 10 h 19 m · 151.4 g |
| .22 LR | 24 h 03 m · 156.5 g | 11 h 17 m · 155.9 g |
| .308 Win | 26 h 58 m · 228.2 g | 13 h 36 m · 231.3 g |

Cassette set for one layer (centre cassette and lid, 2 end cassettes and lids), PETG, same estimates:

| Caliber | 0.4 mm nozzle | 0.6 mm nozzle |
|---|---|---|
| 9mm Luger, .38 TPC | 2 h 46 m · 21.6 g | 1 h 25 m · 21.8 g |
| .45 ACP | 2 h 57 m · 22.8 g | 1 h 32 m · 23.1 g |
| .357 Magnum | 3 h 40 m · 29.5 g | 1 h 55 m · 29.8 g |
| .22 LR | 2 h 41 m · 22.4 g | 1 h 24 m · 22.5 g |
| .308 Win | 5 h 35 m · 48.5 g | 2 h 49 m · 48.6 g |

The per-part figures are in `config.json` (`print_estimate`). The viewer's **Print planner** adds them up for any
number of rounds.

- **Materials:** trays in PLA or PETG (PETG for any set that rides in a car); cassettes and lids in PETG. Dry the
  silica beads, not the cassettes.
- **Bed size and brim:** a tray covers 85 × 250 mm of the bed. Measured from the sliced G-code (PrusaSlicer 2.7.2):

  | Tray placed | Brim | Printed area | Fits |
  |---|---|---|---|
  | lengthwise | none | 85 × 250 mm | beds at least 250 mm long, e.g. 250 × 210 (turn off the skirt: there is no margin) |
  | lengthwise | 5 mm | 93 × 258 mm | no bed under 260 mm: **don't** use a brim this way |
  | at 45° | none | 227 × 227 mm | square beds from 227 mm |
  | at 45° | 5 mm | 235 × 235 mm | square beds from 235 mm, e.g. 256 × 256 |

  PLA trays print without a brim. For PETG or ASA trays, use the 5 mm brim only with the tray turned 45° on a bed of at
  least 235 × 235 mm; on a smaller or 250 × 210 bed, print lengthwise with no brim or skirt on a clean, degreased bed.
  Cassettes and lids are small and take a brim on any bed: 5 mm on the .308 cassettes, 3 mm on PETG lids and end
  cassettes (the slicer flags low bed adhesion on them). A brim costs 0.2 g (.308 cassette) to 6.4 g (.308 tray).
- **Colour coding:** print the cassette lids in the caliber's colour (`color` in `config.json`: 9mm blue, .45 red,
  .38 TPC green, .357 teal, .22 purple, .308 orange). For a two-colour label, add a filament change at **Z = 0.6 mm**
  on the centre lid (after layer 3 at 0.2 mm, layer 2 at 0.3 mm): the letters, which face the bed, come out in the
  second colour.
- Don't iron the trays: it flattens the knurl texture and adds about 2 hours.

## Previous versions

Kept for comparison; pick them in the viewer's version menu. All are in `models/<version>/` and `config.json`.

| Version | Design | Rounds per tray | Stacking | Notes |
|---|---|---|---|---|
| v9 | v8 + K1-C fins | as v10 | hex fins, no silica | described above |
| v8 | L2 | as v10 | silica cassettes | described above; v9 and v10 use its trays |
| v7 | L2 | as v8 | cassettes | centre cassette on a key ring; lids exported lip-down; provisional .38 TPC size (28.54 mm long) |
| v6 | H1-C silica cassettes | as v7 | 4 hex posts | v5 trays and posts plus the cassettes (not load-bearing); .357 tray of 75 |
| v5 | P2 Forge | 9mm, .38: 100 · .22: 150 · .45, .308: 50 · .357: 100 | 4 hex posts | the tray design v6 and v7 build on; .357 at 100 needs a tight 0.7 mm clearance and 1.4 mm walls |
| v4 | 100 rounds | 100 on every caliber | 4 posts | standard and grip-ridged trays; .45 and .308 have their notches at the ends |
| v3.2 | first release | 60–100 | 4 round posts | square hole grid, round holes, standard and grip-ridged trays |

## Prototypes

New design iterations go in [`prototype/`](prototype/), one folder per iteration, and show up in the viewer under
**Prototypes** without any other change; [`prototype/README.md`](prototype/README.md) explains how. None are in
development right now; the v9 fins and v10 rail columns come from the foam inserts' prototypes K1 and K2. The ones that led here are in the git history: the H1 humidity concepts (H1-C became v6) at
[`032227f`](https://github.com/luizschaly/gun-3d-accessories/tree/032227f/prototype/h1), and the L-series
(L2 became v7) at [`a738fb2`](https://github.com/luizschaly/gun-3d-accessories/tree/a738fb2/prototype).

## What's here

Paths are relative to this folder, `products/cartridge-inserts/`.

```
models/v8/<caliber>/<caliber>_insert.stl              tray
models/v8/<caliber>/<caliber>_insert-half.stl         the tray split in two: print this half twice
                                                      (.357, .308: _insert-half-front.stl and _insert-half-back.stl)
models/v8/<caliber>/<caliber>_centre-cassette.stl     centre cassette, 1 per layer (+ _centre-cassette-lid)
models/v8/<caliber>/<caliber>_end-cassette.stl        end cassette, 2 per layer (+ _end-cassette-lid)
models/v9/<caliber>/<caliber>_end-fin.stl             v9: end fin, 2 per layer (the trays are v8's)
models/v9/<caliber>/<caliber>_centre-fin.stl          v9: centre fin, 1 per layer; checks.json: the fins' checks
models/v10/<caliber>/<caliber>_rail-columns.stl       v10: rail columns, 2 per layer (the trays and centre cassette are v8's)
models/v7/ … models/v3.2/                             previous versions (v6 reuses the v5 trays and posts)
prototype/                                            design iterations (empty for now)
generator/                                            the code that builds v8, the split halves, the v9 fins and the v10 rail columns (see generator/README.md)
config.json                                           every dimension, capacity, mass and file path, by version
viewer-meshes/                                        small copies of the STL files for the viewer (don't print these)
```

## In the viewer

Besides what every product has (see the [repository README](../../README.md#viewer)):

- The top bar picks the version, caliber, 1–3 layers and the supports: centre cassette and rail columns (v10), fins (v9) or cassettes (posts and grip ridges on older versions).
- **Split in half** (v8) shows each tray as its two halves, the second one darker; the info panel and the print planner
  switch to the halves too. The `split` flag turns it on: [`#cartridge-inserts/v8/9mm-luger/insert/1/split`](https://luizschaly.github.io/gun-3d-accessories/viewer.html#cartridge-inserts/v8/9mm-luger/insert/1/split).
- The view is kept in the address: [`#cartridge-inserts/v8/308-win/insert/2`](https://luizschaly.github.io/gun-3d-accessories/viewer.html#cartridge-inserts/v8/308-win/insert/2)
  opens a 2-layer v8 .308 stack, [`#cartridge-inserts/v5/9mm-luger/insert/2/posts/v4`](https://luizschaly.github.io/gun-3d-accessories/viewer.html#cartridge-inserts/v5/9mm-luger/insert/2/posts/v4)
  compares v5 and v4 9mm stacks with posts. Add `nocas` to the flags to hide the fins or cassettes. Links from before the
  product selector (without `cartridge-inserts/`) still work.
- **Rounds** (v8) places rounds in the holes, filled front to back on every layer, from none to a full tray. They are
  stand-ins drawn from the rim diameter and overall length in `config.json`, not cartridge models. In the address the
  count is a flag: [`#cartridge-inserts/v8/9mm-luger/insert/2/r60`](https://luizschaly.github.io/gun-3d-accessories/viewer.html#cartridge-inserts/v8/9mm-luger/insert/2/r60).
- **Print planner** takes a number of rounds and lists the trays and fins or cassette parts it needs, with filament, print time
  for the 0.4 or 0.6 mm nozzle, silica gel and stack height. Enter a price per kg to see the filament cost (it is kept
  in your browser only). The `plan` flag opens it: [`#cartridge-inserts/v8/308-win/insert/1/plan`](https://luizschaly.github.io/gun-3d-accessories/viewer.html#cartridge-inserts/v8/308-win/insert/1/plan).

## Notes

- **.38 TPC** is sized from the Taurus/CBC drawing from v8 on (rim 9.76–9.95 mm, overall length 25.40–29.69 mm; the
  maximum values are used). v7 and older used a provisional 28.54 mm length.
- Print one tray of a caliber and check the fit before printing a set.
