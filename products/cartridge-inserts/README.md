# Cartridge inserts

**[Open the 3D viewer →](https://luizschaly.github.io/gun-3d-accessories/viewer.html#cartridge-inserts)** (always shows the latest models on `main`)

One of the products in this repository; see the [repository README](../../README.md) for the others and the viewer.

3D-printable storage trays for **9mm Luger, .45 ACP, .38 TPC, .357 Magnum, .22 LR and .308 Winchester**, sized to drop
into a 90 × 255 mm outer box (the box isn't modeled). Every tray is 85 × 250 mm.

## Current design: v10 (centre cassette and rail columns)

Each layer is **one tray**, then the supports that carry the tray above: **one silica cassette** in the band around
the caliber name between the finger notches, and a **rail column pair** at each end. Pins locate everything; there are
no posts.

- Trays: hexagonal holes (1.0 mm over the rim) in two blocks, faceted finger notches, caliber and count on both end
  faces, fluted sides and a knurled deck.
- The centre cassette drops into a 0.8 mm pocket in the tray (0.25 mm clearance per side), with the caliber name
  engraved in the pocket floor; it is the full gap tall, carries the tray above on its solid end blocks and has the
  caliber on its lid.
- A rail column pair stands on the two pins of each end band (sockets in its feet): a hexagonal column over each pin,
  the full gap tall, tied by a 2 mm rail along the deck so the part can't tip. The same file goes at both ends.
- Each support has a Ø3.1 mm pin on top that drops into a blind hole under the tray above.

| Caliber | Rounds per tray | Layout | Tray (PLA) | Box inner height |
|---|---|---|---|---|
| 9mm Luger | 100 | two blocks of 50, rows 6-5-6-5-6-5-6-5-6 | 126.9 g | 35.9 / 69.2 mm for 100 / 200 rounds |
| .45 ACP | 50 | two blocks of 25, rows 4-3-4-3-4-3-4 | 119.9 g | 38.6 / 74.6 / 110.6 / 146.6 mm for 50 / 100 / 150 / 200 rounds |
| .38 TPC (Taurus) | 100 | two blocks of 50, rows 6-5-6-5-6-5-6-5-6 | 127.2 g | 35.9 / 69.2 mm for 100 / 200 rounds |
| .357 Magnum | 75 | two blocks, 8 + 7 staggered rows of 5 (40 + 35) | 150.9 g | 46.6 / 90.6 / 134.6 mm for 75 / 150 / 225 rounds |
| .22 Long Rifle | 150 | two blocks of 75, rows 8-7-8-7-8-7-8-7-8-7 | 152.6 g | 31.6 / 60.6 mm for 150 / 300 rounds |
| .308 Winchester | 50 | two blocks of 25, rows 4-3-4-3-4-3-4 | 222.8 g | 77.3 / 152.0 / 226.8 / 301.5 mm for 50 / 100 / 150 / 200 rounds |

The box height includes the 2.4 mm pins on top of the stack. .45 ACP and .308 hold 50 per tray (100 doesn't fit with
finger notches on both sides); .357 Magnum holds 75 (40 + 35: the back block has one row fewer, spaced a little wider).

| Caliber | Supports per layer, PETG (centre cassette and lid + 2 rail columns) | Silica per layer | Columns across flats | Print a layer of supports, 0.4 / 0.6 mm | Supports on the tray above |
|---|---|---|---|---|---|
| 9mm Luger | 9.5 + 2 × 1.4 g = **12.3 g** | 6.7 g | 5.6 mm | 1h32 / 0h49 | 483 mm² |
| .45 ACP | 10.0 + 2 × 1.5 g = **13.0 g** | 7.3 g | 5.6 mm | 1h39 / 0h52 | 479 mm² |
| .38 TPC (Taurus) | 9.5 + 2 × 1.4 g = **12.3 g** | 6.7 g | 5.6 mm | 1h32 / 0h49 | 479 mm² |
| .357 Magnum | 11.8 + 2 × 1.8 g = **15.4 g** | 9.1 g | 5.6 mm | 1h56 / 1h01 | 481 mm² |
| .22 Long Rifle | 8.7 + 2 × 1.2 g = **11.1 g** | 5.7 g | 5.6 mm | 1h23 / 0h44 | 481 mm² |
| .308 Winchester | 19.3 + 2 × 4.0 g = **27.3 g** | 16.7 g | 6.4 mm | 3h21 / 1h41 | 495 mm² |

Grams are CAD masses (PETG 1.27 g/cm³); times are PrusaSlicer 2.7.2 estimates with the cassette settings. The rail
columns came from five end supports compared in prototype K2 of the foam inserts (in the repository's history); with
them a layer takes about 45 % less PETG than with three cassettes, and holds half the silica. The columns are 5.6 mm
across flats (1.0 mm round the socket over the tray pin); the .308's, 43 mm tall, are 6.4 mm (an assumption, for
stiffness). Nothing has been printed: how a tall stack loads the columns is untested, so try two layers before
stacking a set. PrusaSlicer warns about the stability of these tall, slender parts: use a brim.

**Using them:** fill the centre cassette about 85 % with silica beads, close the lid and set it in the pocket; set a
rail column pair on the pins at each end; then the next tray on top so the pins drop into it. Lift a tray to reach the
lid below it.

## Split trays for 180 mm beds

Every tray also comes **cut in two halves**, for printers smaller than the 250 mm tray: each half is
85 × 131 mm and fits a 180 × 180 mm bed. The halves join with **slide-lock hooks** (prototype S1-D of the foam
inserts): put them end to end 13 mm out of line, push them together, then slide them into line until the bump clicks.
Each half has one L-shaped hook in its bottom 7 mm that runs into a tunnel in the other half and ends under a tongue,
so the halves are locked sideways, end to end and up and down; slide them back to separate them.

Where the tray is the same turned round (9mm, .45 ACP, .38 TPC, .22 LR) both halves are **one file printed twice**,
the second copy turned 180°. The .357 Magnum (40 + 35 rounds) and .308 Winchester trays aren't, so they have a front
and a back half. The halves stack, take the supports and hold the rounds exactly like the whole tray.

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
since the hooks and tunnels start on the first layer. Print the [calibration plate](../../calibration/) (the joint,
the pin sockets and the cassette pocket at three clearances), then one tray, before printing a set.

## Printing

Print every part as exported, with no supports: trays top up, cassettes open side up, **lids plate-down** (lip up),
rail columns standing (pins up).

| | 0.4 mm nozzle (default) | 0.6 mm nozzle (fast) |
|---|---|---|
| Layer height | 0.2 mm | 0.3 mm |
| Line width | 0.45 mm | 0.65 mm |
| Perimeters | 3 | 2 |
| Top / bottom layers | 5 / 4 | 5 / 4 |
| Infill | 15 % gyroid (infill is under 1.5 % of the filament; density and pattern barely matter) | 15 % gyroid |
| Use for | best detail on the knurled deck and the lettering | about half the time; print one tray first and check the knurl texture and the lettering |

**Print files (3MF).** Next to the STL files, one PrusaSlicer project per print, laid out with the parts in their
print pose: `<caliber>_print-tray.3mf` (PLA, along the 250 mm side of the bed), `_print-tray-halves.3mf` (PLA, both
halves of one tray on a 180 × 180 mm bed), `_print-supports.3mf` (PETG: the centre cassette and the two rail column
parts of one layer, with brims on the rail columns, and on the .308 cassette) and `_print-lid.3mf` (PETG, 3 mm brim,
with the filament change for the two-colour label: the bottom 0.6 mm in the first colour). They carry the brims and the
15 % gyroid infill as per-object settings, and no printer or filament profile: PrusaSlicer uses yours, so pick PLA or
PETG before slicing. Made by `tools/print_3mf.py`; the viewer links them under **Print files**.

Tray print time and filament (PrusaSlicer 2.7.2 estimates at MK3S-class speeds, PLA, not timed prints):

| Caliber | 0.4 mm nozzle | 0.6 mm nozzle |
|---|---|---|
| 9mm Luger | 15 h 46 m · 125.8 g | 7 h 56 m · 128.3 g |
| .45 ACP | 15 h 50 m · 118.9 g | 7 h 38 m · 121.6 g |
| .38 TPC | 15 h 47 m · 126.1 g | 7 h 58 m · 128.4 g |
| .357 Magnum | 20 h 44 m · 151.8 g | 10 h 19 m · 151.4 g |
| .22 LR | 24 h 03 m · 156.5 g | 11 h 17 m · 155.9 g |
| .308 Win | 26 h 58 m · 228.2 g | 13 h 36 m · 231.3 g |

The supports for one layer (centre cassette and lid, 2 rail columns), PETG: see the table above.

The per-part figures are in `config.json` (`print_estimate`). The viewer's **Print planner** adds them up for any
number of rounds.

- **Materials:** trays in PLA or PETG (PETG for any set that rides in a car); cassettes, lids and rail columns in PETG. Dry the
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
  Cassettes, lids and rail columns are small and take a brim on any bed: 5 mm on the .308 cassette and the rail
  columns, 3 mm on PETG lids (the slicer flags low bed adhesion on them). A brim costs 0.2 g (.308 cassette) to 6.4 g (.308 tray).
- **Colour coding:** print the cassette lids in the caliber's colour (`color` in `config.json`: 9mm blue, .45 red,
  .38 TPC green, .357 teal, .22 purple, .308 orange). For a two-colour label, add a filament change at **Z = 0.6 mm**
  on the centre lid (after layer 3 at 0.2 mm, layer 2 at 0.3 mm): the letters, which face the bed, come out in the
  second colour.
- Don't iron the trays: it flattens the knurl texture and adds about 2 hours.

## Earlier versions and prototypes

Only v10 is kept here. The earlier versions (v3.2 to v9: round and square holes, posts, the H1 cassettes, the L2
cassette-carried stack) and the prototypes that led to them are in the repository's history, e.g.
[`a538232`](https://github.com/luizschaly/gun-3d-accessories/tree/a538232/products/cartridge-inserts), the last commit
with every version. New design iterations go in [`prototype/`](prototype/), one folder per iteration, and show up in
the viewer under **Prototypes** without any other change; [`prototype/README.md`](prototype/README.md) explains how.

## What's here

Paths are relative to this folder, `products/cartridge-inserts/`.

```
models/v10/<caliber>/<caliber>_insert.stl              tray
models/v10/<caliber>/<caliber>_insert-half.stl         the tray split in two: print this half twice
                                                       (.357, .308: _insert-half-front.stl and _insert-half-back.stl)
models/v10/<caliber>/<caliber>_centre-cassette.stl     centre cassette, 1 per layer (+ _centre-cassette-lid)
models/v10/<caliber>/<caliber>_rail-columns.stl        rail columns, 2 per layer
models/v10/<caliber>/<caliber>_print-*.3mf             print-ready projects: tray, tray halves, supports, lid
prototype/                                             design iterations (empty for now)
generator/                                             the code that builds them (see generator/README.md)
config.json                                            every dimension, capacity, mass and file path
viewer-meshes/                                         small copies of the STL files for the viewer (don't print these)
```

## In the viewer

Besides what every product has (see the [repository README](../../README.md#viewer)):

- The top bar picks the caliber, 1–3 layers and whether the supports are shown.
- **Split in half** shows each tray as its two halves, the second one darker; the info panel and the print planner
  switch to the halves too. The `split` flag turns it on: [`#cartridge-inserts/v10/9mm-luger/insert/1/split`](https://luizschaly.github.io/gun-3d-accessories/viewer.html#cartridge-inserts/v10/9mm-luger/insert/1/split).
- The view is kept in the address: [`#cartridge-inserts/v10/308-win/insert/2`](https://luizschaly.github.io/gun-3d-accessories/viewer.html#cartridge-inserts/v10/308-win/insert/2)
  opens a 2-layer .308 stack. Add `nocas` to the flags to hide the supports. Links from before the product selector
  (without `cartridge-inserts/`) still work; a link to a version that is gone opens v10.
- **Rounds** places rounds in the holes, filled front to back on every layer, from none to a full tray. They are
  stand-ins drawn from the rim diameter and overall length in `config.json`, not cartridge models. In the address the
  count is a flag: [`#cartridge-inserts/v10/9mm-luger/insert/2/r60`](https://luizschaly.github.io/gun-3d-accessories/viewer.html#cartridge-inserts/v10/9mm-luger/insert/2/r60).
- **Print planner** takes a number of rounds and lists the trays and support parts it needs, with filament, print time
  for the 0.4 or 0.6 mm nozzle, silica gel and stack height. Enter a price per kg to see the filament cost (it is kept
  in your browser only). The `plan` flag opens it: [`#cartridge-inserts/v10/308-win/insert/1/plan`](https://luizschaly.github.io/gun-3d-accessories/viewer.html#cartridge-inserts/v10/308-win/insert/1/plan).

## Notes

- **.38 TPC** is sized from the Taurus/CBC drawing (rim 9.76–9.95 mm, overall length 25.40–29.69 mm; the maximum
  values are used).
- Print one tray of a caliber and check the fit before printing a set.
