# Foam cartridge inserts

**[Open in the 3D viewer →](https://luizschaly.github.io/gun-3d-accessories/viewer.html#foam-cartridge-inserts)**

The [cartridge inserts](../cartridge-inserts/) with a foam deck and tighter holes: the same 85 × 250 mm trays for a
90 × 255 mm box, the same hole positions, finger notches, silica cassettes and stacking, but each round sits snug in a
closed-cell foam pad instead of loose in a 1 mm-oversize hexagon.

## Current design: v4 (light deck, centre cassette and rail columns)

Each layer is one printed tray, two foam pads, and the supports that carry the tray above: the cartridge inserts'
centre silica cassette and a rail column pair at each end.

- The tray is the cartridge inserts' tray with a 6.45 mm recess over each block of holes (1.2 mm printed wall round
  it). Under each recess there's only the **1.6 mm floor**, with its round openings under the rounds, and a few
  **posts** (Ø3.7–4.0 mm, at least 22 mm apart, in the gaps between three rounds) that carry the pad. The rounds stand
  on the floor; **the foam alone holds them upright**. The 1 mm band round each pad, where the tray's hollow cores
  reach, is solid up to the pad so nothing is left roofed over a hollow. It keeps the cartridge inserts' stacking pins,
  centre pocket and end bands, so the supports carry the next tray exactly as there.
- Two **6.35 mm (1/4 in) pads of closed-cell polyethylene (XLPE) or EVA foam** drop into the recesses, 0.25 mm smaller
  per side. Their holes are **0.90 × the case diameter just above the rim**, so the foam closes round the case. The
  pads lift out: a worn pad is recut, not reprinted.
- Every caliber has one **SVG cut sheet** (both pads and a fit strip, 1:1, red lines cut) and the pads as STL files
  (for the viewer, or to print the pads in a foaming TPU instead).
- The supports are the cartridge inserts' files, used as they are: the centre cassette and lid in the pocket between
  the finger notches, and a rail column pair (a hexagonal column over each end-band pin, tied by a 2 mm rail along the
  deck) at each end. Details: the cartridge inserts'
  [README](../cartridge-inserts/README.md#current-design-v10-centre-cassette-and-rail-columns).

| Caliber | Rounds | Pad holes (case base) | Fit strip | Foam per tray | Thinnest foam | Posts per tray | Post height | Tray, 0.4 / 0.6 mm nozzle | PLA |
|---|---|---|---|---|---|---|---|---|---|
| 9mm Luger | 100 | Ø8.94 (9.93) | 8.34–9.53 | 102.5 cm² | 2.1 mm | 24, Ø3.7 | 6.9 mm | 8h16 / 3h57 | 68 g |
| .45 ACP | 50 | Ø10.88 (12.09) | 10.16–11.61 | 118.8 cm² | 2.0 mm | 14, Ø4.0 | 8.1 mm | 8h26 / 4h00 | 72 g |
| .38 TPC (Taurus) | 100 | Ø8.94 (9.93*) | 8.34–9.53 | 102.5 cm² | 2.1 mm | 24, Ø3.7 | 6.9 mm | 8h19 / 3h57 | 68 g |
| .357 Magnum | 75 | Ø8.67 (9.63) | 8.09–9.24 | 117.0 cm² | 2.8 mm | 20, Ø4.0 | 11.7 mm | 10h14 / 4h49 | 81 g |
| .22 Long Rifle | 150 | Ø5.17 (5.74) | 4.82–5.51 | 128.0 cm² | 1.8 mm | 26, Ø4.0 | 5.0 mm | 8h02 / 3h52 | 67 g |
| .308 Winchester | 50 | Ø10.76 (11.96) | 10.05–11.48 | 114.0 cm² | 2.0 mm | 14, Ø4.0 | 23.6 mm | 14h53 / 7h02 | 114 g |

| Caliber | Supports per layer, PETG | Silica per layer | Print a layer of supports, 0.4 / 0.6 mm |
|---|---|---|---|
| 9mm Luger | 12.3 g | 6.7 g | 1h32 / 0h49 |
| .45 ACP | 13.0 g | 7.3 g | 1h39 / 0h52 |
| .38 TPC (Taurus) | 12.3 g | 6.7 g | 1h32 / 0h49 |
| .357 Magnum | 15.4 g | 9.1 g | 1h56 / 1h01 |
| .22 Long Rifle | 11.1 g | 5.7 g | 1h23 / 0h44 |
| .308 Winchester | 27.3 g | 16.7 g | 3h21 / 1h41 |

CAD grams and PrusaSlicer 2.7.2 estimates (MK3S-class speeds, PLA trays, 0.2 mm layers with the 0.4 nozzle, 0.3 mm with
the 0.6), not timed prints. A tray takes about a third less plastic and print time than one with the hex holes kept
under the pads (9mm: 68 g and 8h16 against 96 g and 11h56). Box heights are the cartridge inserts'. What isn't known
yet, because nothing has been printed:

- **Whether the foam alone keeps the rounds upright.** The pad holds each round 6.35 mm deep at the top of the tray;
  tall rounds (.308: 71 mm) lean the most. Try one block of rounds before printing a set.
- **The posts' size and spacing** are assumptions: the posts are as thick as the gaps between rounds allow (with
  0.5 mm to each rim) and at least 22 mm apart. The .308 posts are 23.6 mm tall for Ø4 mm and the .357 posts 11.7 mm;
  slender, so print them a little slower if they wobble.
- **The floor**, 1.6 mm with an opening under every round, spans each hole block with nothing above it but the
  rounds. A rough plate estimate (PLA, 100 rounds of 9mm) gives a few tenths of a millimetre of sag between the side
  walls: an estimate, not a measurement.
- **The rail columns' load** in a tall stack.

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
check the sheet's safety data sheet, and never laser foam that contains PVC. The five foam concepts this design was
chosen from (prototype F1, with its research and sources) are in the repository's history, commit `68d716f`.

## Split trays for 180 mm beds

Every tray also comes **cut in two halves**, for printers smaller than the 250 mm tray: each half is
85 × 131 mm and fits a 180 × 180 mm bed. The halves join with **slide-lock hooks** (prototype S1-D of the foam
inserts): put them end to end 13 mm out of line, push them together, then slide them into line until the bump clicks.
Each half has one L-shaped hook in its bottom 7 mm that runs into a tunnel in the other half and ends under a tongue,
so the halves are locked sideways, end to end and up and down; slide them back to separate them.

Where the tray is the same turned round (9mm, .45 ACP, .38 TPC, .22 LR) both halves are **one file printed twice**,
the second copy turned 180°. The .357 Magnum (40 + 35 rounds) and .308 Winchester trays aren't, so they have a front
and a back half. The halves stack, take the supports, the foam pads and hold the rounds exactly like the whole tray.

| Caliber | Print | Each half (mm) | Time per tray, 0.4 / 0.6 mm nozzle | PLA per tray | Whole tray |
|---|---|---|---|---|---|
| 9mm Luger | one half, twice | 85 × 130.9 | 8h06 / 3h56 | 70 g | 8h16 / 3h57, 68 g |
| .45 ACP | one half, twice | 85 × 130.9 | 8h12 / 3h56 | 74 g | 8h26 / 4h00, 72 g |
| .38 TPC (Taurus) | one half, twice | 85 × 130.9 | 8h12 / 3h56 | 70 g | 8h19 / 3h57, 68 g |
| .357 Magnum | front half + back half | 85 × 130.9 | 10h18 / 4h52 | 85 g | 10h14 / 4h49, 81 g |
| .22 Long Rifle | one half, twice | 85 × 130.9 | 7h56 / 3h52 | 68 g | 8h02 / 3h52, 67 g |
| .308 Winchester | front half + back half | 85 × 130.9 | 14h34 / 6h49 | 119 g | 14h53 / 7h02, 114 g |

Times and PLA are PrusaSlicer 2.7.2 estimates on the same settings as the whole trays. The halves weigh a little more
than the whole tray because the 18 mm round the joint is solid (no hollow pockets there). Within that band the caliber
name in the centre pocket is engraved twice, small, once on each half.

The fit is untested: sliding faces have 0.15 mm clearance (for a 0.4 mm nozzle). Use elephant-foot compensation,
since the hooks and tunnels start on the first layer. Print the [calibration plate](../../calibration/) (the joint,
the pin sockets and the cassette pocket at three clearances), then one tray, before printing a set.

The hooks were chosen from five joints compared in prototype S1 (jigsaw knobs, latch arms, detent fingers, slide-lock
hooks, arrow pegs; in the repository's history).

## What's here

```
config.json        v4 for every caliber: sizes, pads, files, slicer estimates (drives the viewer)
models/v4/<cal>/   <cal>_insert.stl (tray), <cal>_insert-half.stl (split tray: print twice; .357 and .308 have
                   -half-front and -half-back), <cal>_foam-pad-front/back.stl, <cal>_foam-pads_6.35mm.svg (cut sheet),
                   <cal>_fit-strip.stl; the centre cassette, lid and rail columns are the cartridge inserts' files
                   (../cartridge-inserts/models/v10/; config.json gives every path); <cal>_print-tray.3mf and
                   _print-tray-halves.3mf, PrusaSlicer projects ready to print (PLA), with the cartridge inserts'
                   _print-supports.3mf and _print-lid.3mf (PETG; see that README's "Printing")
prototype/         design iterations (none right now; the earlier ones are in the repository's history)
generator/         build.py and common.py, built on the cartridge inserts' generator
viewer-meshes/     small copies of the STL files for the viewer (tools/viewer_meshes.py)
```

## In the viewer

Pick a caliber; the pads show dark grey in the trays. **Stack of 2/3** shows the layers on their supports (centre
cassette and rail columns), the rounds slider fills the holes, and the **print planner** counts trays, supports and
foam pads for a number of rounds (sheet area included). **Split in half** shows the trays as their two halves, in the
planner too. Addresses look like
[`#foam-cartridge-inserts/v4/357-mag/insert/2`](https://luizschaly.github.io/gun-3d-accessories/viewer.html#foam-cartridge-inserts/v4/357-mag/insert/2).
Earlier versions (v1, v2 with the end cassettes, v3 with hex fins) are in the repository's history, last in commit
[`a538232`](https://github.com/luizschaly/gun-3d-accessories/tree/a538232/products/foam-cartridge-inserts).

## Building

```
pip install -r ../cartridge-inserts/generator/requirements.txt
python3 generator/build.py            # every caliber (or: python3 generator/build.py 22-lr); run the cartridge inserts' first
```

`build.py` also builds the split halves with the cartridge inserts' `generator/split.py` and keeps their slicer
estimates. It reads the current version of [`../cartridge-inserts/config.json`](../cartridge-inserts/config.json),
builds each tray from that product's generator, takes away everything under the pads but the floor and the posts
(checking the posts clear the rounds), checks that two stacked layers with their supports and the pads overlap nowhere,
writes `models/v4/` and `config.json`, and refreshes `viewer-meshes/`. It keeps the slicer estimates already in
`config.json`; re-slice the trays after changing them.
