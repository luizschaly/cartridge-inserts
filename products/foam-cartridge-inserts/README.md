# Foam cartridge inserts

**[Open in the 3D viewer →](https://luizschaly.github.io/gun-3d-accessories/viewer.html#foam-cartridge-inserts)**

The [cartridge inserts](../cartridge-inserts/) with a foam deck and tighter holes: the same 85 × 250 mm trays for a
90 × 255 mm box, the same hole positions, finger notches, silica cassettes and stacking, but each round sits snug in a
closed-cell foam pad instead of loose in a 1 mm-oversize hexagon.

## Current design: v4 (light deck, centre cassette and rail columns)

v4 keeps **one silica cassette a layer**: the v2 centre cassette and its lid, unchanged. The two end cassettes are
replaced by **rail columns** (prototype [K2-B](prototype/k2/README.md)): at each end, a hexagonal column over each
end-band pin, ending in the same Ø3.1 mm pin, tied by a 2 mm rail along the deck. The trays, pads, cut sheets, split
halves and centre cassette are the v2 files (not copied); stacks and box heights are v2's. The rail columns are the
cartridge inserts' v10 parts, checked here against the foam trays.

| Caliber | PETG per layer: v4 / v2 | Silica per layer: v4 / v2 | Print a layer of supports, 0.4 / 0.6 mm |
|---|---|---|---|
| 9mm Luger | 12.3 g / 21.7 g | 6.7 g / 13.1 g | 1h32 / 0h49 |
| .45 ACP | 13.0 g / 23.0 g | 7.3 g / 14.3 g | 1h39 / 0h52 |
| .38 TPC (Taurus) | 12.3 g / 21.7 g | 6.7 g / 13.1 g | 1h32 / 0h49 |
| .357 Magnum | 15.4 g / 29.6 g | 9.1 g / 20.7 g | 1h56 / 1h01 |
| .22 Long Rifle | 11.1 g / 22.5 g | 5.7 g / 13.5 g | 1h23 / 0h44 |
| .308 Winchester | 27.3 g / 48.1 g | 16.7 g / 35.3 g | 3h21 / 1h41 |

CAD grams and PrusaSlicer 2.7.2 estimates, not timed prints; v2's cassettes took 2h46 a layer (9mm, 0.4 mm). The v2
end cassettes still fit the same pins, if a layer should hold more silica. Nothing has been printed; how a tall stack
loads the columns is untested. Details: the cartridge inserts'
[README](../cartridge-inserts/README.md#current-design-v10-centre-cassette-and-rail-columns). v3 and v2 are kept below
(**Compare with …** in the viewer).

## v3 (light deck with fins)

v3 was v2 with **three hex fins a layer instead of the three silica cassettes**: the same trays, pads and cut sheets
(the v2 files, not copied), split halves, pins, stacks and box heights. The fins are the cartridge inserts' v9 fins,
chosen from five lighter supports in [prototype K1](prototype/k1/README.md) and checked here against the foam trays.
Each is an upright PETG plate with hexagonal windows and a tube with a Ø3.1 mm pin at each end: the end fins stand on
the tray's end-band pins, the centre fin in its 0.8 mm pocket, and the next tray sits on their pins.

| Caliber | PETG per layer: fins / v2 cassettes | Print a layer of fins, 0.4 / 0.6 mm (cassettes: 0.4 mm) |
|---|---|---|
| 9mm Luger, .38 TPC | 5.9 g / 21.7 g | 0h52 / 0h26 (2h46) |
| .45 ACP | 6.5 g / 23.0 g | 0h57 / 0h29 (2h57) |
| .357 Magnum | 7.1 g / 29.6 g | 1h07 / 0h32 (3h40) |
| .22 Long Rifle | 5.0 g / 22.5 g | 0h46 / 0h23 (2h41) |
| .308 Winchester | 13.0 g / 48.1 g | 1h54 / 0h55 (5h35) |

CAD grams (PETG 1.27 g/cm³) and PrusaSlicer 2.7.2 estimates, not timed prints. The fins hold **no silica**: the v2
cassettes still fit the same pins and pocket, so a layer that should hold silica gel takes them instead. Nothing has
been printed; how a tall stack loads the fins is untested, and PrusaSlicer warns about the stability of these tall,
thin parts on the bed (use a 3–5 mm brim). Details, thicknesses and the checks: the cartridge inserts'
[README](../cartridge-inserts/README.md#v9-fin-carried).

## v2 (light deck)

v2 is v1 with the plastic under the foam pads taken away. Under each pad there's only the **1.6 mm floor**, with its
round openings under the rounds, and a few **posts** (Ø3.7–4.0 mm, at least 22 mm apart, in the gaps between three
rounds) that carry the pad at the same height as in v1. The rounds stand on the floor; **the foam alone holds them
upright**. Everything else is v1's: the same pads and cut sheets, envelope, capacities, cassettes, stacking and split
halves. The 1 mm band round each pad, where v8's hollow cores reach, is solid up to the pad so nothing is left
roofed over a hollow. About a third less plastic and print time per tray:

| Caliber | Posts per tray | Post height | Tray, 0.4 / 0.6 mm nozzle | PLA | v1 tray (0.4 mm) | Split halves per tray |
|---|---|---|---|---|---|---|
| 9mm Luger | 24, Ø3.7 | 6.9 mm | 8h16 / 3h57 | 68 g | 11h56, 96 g | 8h06 / 3h56, 70 g |
| .45 ACP | 14, Ø4.0 | 8.1 mm | 8h26 / 4h00 | 72 g | 12h21, 93 g | 8h12 / 3h56, 74 g |
| .38 TPC (Taurus) | 24, Ø3.7 | 6.9 mm | 8h19 / 3h57 | 68 g | 11h59, 96 g | 8h12 / 3h56, 70 g |
| .357 Magnum | 20, Ø4.0 | 11.7 mm | 10h14 / 4h49 | 81 g | 16h38, 123 g | 10h18 / 4h52, 85 g |
| .22 Long Rifle | 26, Ø4.0 | 5.0 mm | 8h02 / 3h52 | 67 g | 15h36, 105 g | 7h56 / 3h52, 68 g |
| .308 Winchester | 14, Ø4.0 | 23.6 mm | 14h53 / 7h02 | 114 g | 23h43, 201 g | 14h34 / 6h49, 119 g |

PrusaSlicer 2.7.2 estimates, same settings as v1 (not timed prints). What isn't known yet, because nothing has been
printed:

- **Whether the foam alone keeps the rounds upright.** In v1 the hex holes under the pad do that too. The pad holds
  each round 6.35 mm deep at the top of the tray; tall rounds (.308: 71 mm) lean the most. Try one block of rounds
  before printing a set.
- **The posts' size and spacing** are assumptions: the posts are as thick as the gaps between rounds allow (with
  0.5 mm to each rim) and at least 22 mm apart. The .308 posts are 23.6 mm tall for Ø4 mm and the .357 posts 11.7 mm;
  slender, so print them a little slower if they wobble.
- **The floor**, 1.6 mm with an opening under every round, now spans each hole block with nothing above it but the
  rounds. A rough plate estimate (PLA, 100 rounds of 9mm) gives a few tenths of a millimetre of sag between the side
  walls: an estimate, not a measurement.

v1 stays in `models/v1/` for comparison (**Compare with v1** in the viewer).

## v1 (v8 tray + foam deck; v2 uses the same pads)

Each layer is one printed tray, two foam pads and the three v8 silica cassettes.

- The tray is the cartridge inserts' **v8** tray with a 6.45 mm recess over each block of holes (1.2 mm printed wall
  round it). Under the recess it keeps v8's hex holes, floor openings, stacking pins, centre pocket and cassette bands,
  so the cassettes carry the next tray exactly as in v8. The cassettes and lids are v8's files, copied unchanged.
- Two **6.35 mm (1/4 in) pads of closed-cell polyethylene (XLPE) or EVA foam** drop into the recesses, 0.25 mm smaller
  per side. Their holes are **0.90 × the case diameter just above the rim**, so the foam closes round the case. The
  pads lift out: a worn pad is recut, not reprinted.
- Every caliber has one **SVG cut sheet** (both pads and a fit strip, 1:1, red lines cut) and the pads as STL files
  (for the viewer, or to print the pads in a foaming TPU instead).

| Caliber | Rounds | Pad holes (case base) | Fit strip | Foam per tray | Thinnest foam | Tray (PLA) | Print 0.4 / 0.6 mm |
|---|---|---|---|---|---|---|---|
| 9mm Luger | 100 | Ø8.94 (9.93) | 8.34–9.53 | 102.5 cm² | 2.1 mm | 100.7 g | 11h56 / 5h54 |
| .45 ACP | 50 | Ø10.88 (12.09) | 10.16–11.61 | 118.8 cm² | 2.0 mm | 97.5 g | 12h21 / 5h54 |
| .38 TPC (Taurus) | 100 | Ø8.94 (9.93*) | 8.34–9.53 | 102.5 cm² | 2.1 mm | 100.9 g | 11h59 / 5h54 |
| .357 Magnum | 75 | Ø8.67 (9.63) | 8.09–9.24 | 117.0 cm² | 2.8 mm | 127.1 g | 16h38 / 8h13 |
| .22 Long Rifle | 150 | Ø5.17 (5.74) | 4.82–5.51 | 128.0 cm² | 1.8 mm | 107.1 g | 15h36 / 7h15 |
| .308 Winchester | 50 | Ø10.76 (11.96) | 10.05–11.48 | 114.0 cm² | 2.0 mm | 201.9 g | 23h43 / 12h00 |

Trays are lighter and quicker to print than v8 (9mm: 100.7 g and 11h56 against 126.9 g and 15h46), because the recess
replaces most of the knurled deck. Times are PrusaSlicer 2.7.2 estimates (MK3S-class speeds, PLA, 0.2 mm layers with the
0.4 nozzle, 0.3 mm with the 0.6), not timed prints. Cassettes and box heights are the same as v8: see the
[cartridge inserts README](../cartridge-inserts/README.md).

### Hole sizes are starting points

The pad holes come from one rule, **0.90 × the case base diameter**, chosen in the F1 prototypes (8.96 mm for 9mm). It has
not been tested. Before cutting full pads, cut the **fit strip** from the same sheet with the same settings (it's on the cut
sheet: five holes from 0.84 to 0.96 × the case), push a round into each by hand and pick the smallest hole that takes
it without tearing and lets it lift out easily. Then set `GRIP` in `generator/build.py` and rebuild, or scale the hole
size in your cutting software.

- **Rimmed cases (.357 Magnum, .22 LR):** the pad holds the case body, which is narrower than the rim (.357: 9.63 vs
  11.18 mm; .22 LR: 5.74 vs 7.06 mm), so the rim has to squeeze through the pad on the way in. Check that on the fit
  strip in particular.
- **Kerf:** a laser or knife widens every hole by its kerf (0.2–0.6 mm reported for EVA), which the fit strip includes.
- **Case diameters** are from published cartridge tables ([.357 Magnum](https://en.wikipedia.org/wiki/.357_Magnum),
  [.22 LR](https://en.wikipedia.org/wiki/.22_Long_Rifle), [.308 Winchester](https://en.wikipedia.org/wiki/.308_Winchester),
  [table of handgun and rifle cartridges](https://en.wikipedia.org/wiki/Table_of_handgun_and_rifle_cartridges)), not
  SAAMI drawings. \* .38 TPC has no published figure: it uses its 9mm Luger parent case (9.93 mm), like its rim.
- Tapered cases (9mm, .308) are a little narrower where the pad sits than at the base; the fit strip covers that.

### Foam

Closed-cell polyethylene (XLPE) or EVA sheet, 6.35 mm (1/4 in). Closed-cell foam doesn't soak up moisture; open-cell
polyurethane does. Cut it by laser, CNC drag knife, or a craft knife round a 1:1 paper print of the SVG. For a laser,
check the sheet's safety data sheet, and never laser foam that contains PVC. The five foam concepts v1 was chosen
from (prototype F1, with its research and sources) were removed once v1 was released; they are in the repository's
history, commit `68d716f`.

## Split trays for 180 mm beds

Every tray, v1 and v2, also comes **cut in two halves**, for printers smaller than the 250 mm tray: each half is
85 × 131 mm and fits a 180 × 180 mm bed. The halves join with **slide-lock hooks** (prototype S1-D of the foam
inserts): put them end to end 13 mm out of line, push them together, then slide them into line until the bump clicks.
Each half has one L-shaped hook in its bottom 7 mm that runs into a tunnel in the other half and ends under a tongue,
so the halves are locked sideways, end to end and up and down; slide them back to separate them.

Where the tray is the same turned round (9mm, .45 ACP, .38 TPC, .22 LR) both halves are **one file printed twice**,
the second copy turned 180°. The .357 Magnum (40 + 35 rounds) and .308 Winchester trays aren't, so they have a front
and a back half. The halves stack, take the cassettes, the foam pads and hold the rounds exactly like the whole tray.

For v1 (v2's halves are in the v2 table above):

| Caliber | Print | Each half (mm) | Time per tray, 0.4 / 0.6 mm nozzle | PLA per tray | Whole tray |
|---|---|---|---|---|---|
| 9mm Luger | one half, twice | 85 × 130.9 | 11h56 / 6h00 | 98 g | 11h56 / 5h54, 96 g |
| .45 ACP | one half, twice | 85 × 130.9 | 12h28 / 6h02 | 97 g | 12h21 / 5h54, 93 g |
| .38 TPC (Taurus) | one half, twice | 85 × 130.9 | 12h02 / 5h58 | 99 g | 11h59 / 5h54, 96 g |
| .357 Magnum | front half + back half | 85 × 130.9 | 16h59 / 8h25 | 128 g | 16h38 / 8h13, 123 g |
| .22 Long Rifle | one half, twice | 85 × 130.9 | 15h36 / 7h18 | 108 g | 15h36 / 7h15, 105 g |
| .308 Winchester | front half + back half | 85 × 130.9 | 23h51 / 12h09 | 209 g | 23h43 / 12h00, 201 g |

Times and PLA are PrusaSlicer 2.7.2 estimates on the same settings as the whole trays. The halves weigh a little more
than the whole tray because the 18 mm round the joint is solid (no hollow pockets there). Within that band the caliber
name in the centre pocket is engraved twice, small, once on each half.

The fit is untested: sliding faces have 0.15 mm clearance (for a 0.4 mm nozzle). Use elephant-foot compensation,
since the hooks and tunnels start on the first layer. Print one tray and check the slide before printing a set.

The hooks were chosen from five joints compared in [prototype S1](prototype/s1/README.md) (jigsaw knobs, latch arms,
detent fingers, slide-lock hooks, arrow pegs).

## What's here

```
config.json        v4, v3, v2 and v1 for every caliber: sizes, pads, files, slicer estimates (drives the viewer)
models/v4/<cal>/   v4: <cal>_rail-columns.stl (2 per layer), checks.json; the trays and centre cassette are v2's
models/v3/<cal>/   v3: <cal>_end-fin.stl (2 per layer), <cal>_centre-fin.stl, checks.json; the trays are v2's
models/v2/<cal>/   v2, the same files as v1's below (the pads, cut sheet, fit strip and cassettes are the same)
models/v1/<cal>/   <cal>_insert.stl (tray), <cal>_insert-half.stl (split tray: print twice; .357 and .308 have
                   -half-front and -half-back), <cal>_foam-pad-front/back.stl, <cal>_foam-pads_6.35mm.svg (cut sheet),
                   <cal>_fit-strip.stl, the four v8 cassette and lid STL files
prototype/         design iterations: S1, the five split-tray joints (D was chosen); K1, five lighter tray supports (C was chosen); K2, five end supports with the centre cassette kept (B was chosen)
generator/         build.py (v2 and v1), fins.py (v3), rails.py (v4), build_s1.py (S1), build_k1.py (K1), build_k2.py (K2) and common.py, built on the cartridge inserts' generator
viewer-meshes/     small copies of the STL files for the viewer (tools/viewer_meshes.py)
```

## In the viewer

Pick a caliber; the pads show dark grey in the trays. **Stack of 2/3** shows the layers on their supports (centre cassette and rail columns in v4, fins in v3, cassettes before), the rounds
slider fills the holes, and the **print planner** counts trays, supports and foam pads for a number of rounds (sheet
area included). **Split in half** shows the trays as their two halves, in the planner too. Prototypes shows S1, K1 and K2. Addresses look like
[`#foam-cartridge-inserts/v2/357-mag/insert/2`](https://luizschaly.github.io/gun-3d-accessories/viewer.html#foam-cartridge-inserts/v2/357-mag/insert/2).

## Building

```
pip install -r ../cartridge-inserts/generator/requirements.txt
python3 generator/build.py            # v2, every caliber (or: python3 generator/build.py v1 22-lr)
python3 generator/fins.py             # v3: the v2 trays with the hex fins (run after build.py)
python3 generator/rails.py            # v4: the v2 trays and centre cassette with rail columns (run after build.py)
python3 generator/build_s1.py         # the S1 prototypes (split trays, 9mm)
python3 generator/build_k1.py         # the K1 prototypes (lighter tray supports, 9mm)
python3 generator/build_k2.py         # the K2 prototypes (end supports, centre cassette kept, 9mm)
```

`build.py` also builds the split halves with the cartridge inserts' `generator/split.py` and keeps their slicer
estimates. It reads the v8 entries of [`../cartridge-inserts/config.json`](../cartridge-inserts/config.json), builds each
tray from that product's generator (for v2, then takes away everything under the pads but the floor and the posts, and
checks the posts clear the rounds), checks that two stacked layers and the pads overlap nowhere, writes `models/<version>/`
and `config.json`, and refreshes `viewer-meshes/`. It keeps the slicer estimates already in `config.json`; re-slice the
trays after changing them.
