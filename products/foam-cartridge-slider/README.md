# Foam cartridge slider

The [cartridge slider](../cartridge-slider/) with a foam drawer: a stackable box for 50 rounds, a drawer that clicks
shut in a sleeve, and a drop-in 6.35 mm closed-cell foam pad that holds the rounds upright. Six calibers: 9mm Luger,
.45 ACP, .38 TPC, .357 Magnum, .22 LR and .308 Win. Open it in the
[viewer](https://luizschaly.github.io/gun-3d-accessories/viewer.html#foam-cartridge-slider).

**Current version: v3.**

- The sleeve and the sealing front are the cartridge slider's (prototype C1-D, the locking stack, with C2-A's sealing
  front): a closed end, dimples for the drawer's two 0.6 mm click bumps, two 1 mm ribs on the roof and two grooves
  underneath so stacked boxes line up, a 14 mm mouth that a **sealing front** with a foam strip and a finger pull
  closes (it clicks onto the drawer once; see the [cartridge slider](../cartridge-slider/README.md#sealing-front)), two **rails** along the
  floor that the drawer runs on, a **side joint** (a dovetail rail on the right, a channel on the left) that joins
  boxes side by side (see the [cartridge slider](../cartridge-slider/README.md#side-by-side)), and a bay at the closed end for an optional **silica cassette** (1.2 mm PETG walls, 1.0 mm vent slots, a vented lid with the caliber
  engraved, tabs that click it in place, print pads to snip off; see the
  [cartridge slider](../cartridge-slider/README.md#silica-cassette)). The silica mass is an estimate (0.70 g/cm³ beads
  filled to 85 %); how much 50 rounds in the sealed box need is not measured.
- The **light foam drawer**: under the pad there's only the 1.6 mm floor, with a round opening under each round (the
  cartridge inserts' opening), and a few posts (Ø4.0, at least 22 mm apart) that carry the pad. The rounds stand on the
  floor and the foam alone holds them upright.
- The **foam pad** is the foam cartridge inserts' pad: holes 0.90 × the case base, cut from the 1:1 SVG sheet. Try its
  fit strip first (holes 0.84 to 0.96 × the case base). The .38 TPC case base (9.93 mm) is provisional: no published
  figure was found, so it is the 9mm Luger parent case's.
- 50 rounds in 10 staggered rows of 5, at the cartridge inserts' pitch. Only the 9mm was prototyped (C1); the other
  calibers are the same box resized. The .308 Win box holds 50 like the others, so it is 79.7 mm tall.

| Caliber | Box (with front, ribs and side joint), mm | Posts | Pad | Sleeve | Foam drawer | Sealing front | Cassette + lid (PETG) | Foam strip | Silica | A box with the cassette | 0.6 mm nozzle | Fit test |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 9mm Luger | 86.2 × 142.9 × 38.3 | 10 | 45.5 cm², holes Ø8.94 | 10h14, 97.2 g | 3h26, 35.2 g | 1h04, 12.2 g | 1h09, 7.8 g | 201 mm | 6.5 g | 15h53, 152.4 g | 8h04, 153.2 g | 3h10, 30.4 g |
| .45 ACP | 101.5 × 179.5 × 41.0 | 15 | 78.2 cm², holes Ø10.88 | 14h33, 140.3 g | 4h42, 50.6 g | 1h17, 15.0 g | 1h30, 10.1 g | 237 mm | 8.6 g | 22h02, 216.0 g | 10h59, 216.9 g | 3h26, 34.5 g |
| .38 TPC | 86.2 × 142.9 × 38.3 | 10 | 45.5 cm², holes Ø8.94 | 10h15, 97.2 g | 3h26, 35.2 g | 1h05, 12.3 g | 1h10, 7.8 g | 201 mm | 6.5 g | 15h56, 152.5 g | 8h04, 153.3 g | 3h10, 30.4 g |
| .357 Magnum | 95.2 × 155.7 × 49.0 | 14 | 67.2 cm², holes Ø8.67 | 12h53, 123.5 g | 4h50, 49.9 g | 1h21, 16.2 g | 1h35, 11.5 g | 240 mm | 10.0 g | 20h39, 201.1 g | 10h31, 203.0 g | 3h44, 37.0 g |
| .22 LR | 72.6 × 131.5 × 34.0 | 9 | 44.7 cm², holes Ø5.17 | 8h13, 75.4 g | 2h39, 27.5 g | 0h53, 9.6 g | 0h53, 5.6 g | 165 mm | 4.5 g | 12h38, 118.1 g | 6h25, 118.6 g | 2h48, 27.2 g |
| .308 Win | 97.9 × 174.2 × 79.7 | 15 | 69.4 cm², holes Ø10.76 | 17h04, 170.1 g | 7h54, 82.5 g | 1h54, 24.9 g | 2h31, 20.0 g | 307 mm | 18.3 g | 29h23, 297.5 g | 14h56, 300.6 g | 4h46, 47.5 g |

PrusaSlicer 2.7.2 estimates, MK3S-class speeds: 0.4 mm nozzle, 0.2 mm layers, 3 perimeters, 15 % gyroid; "0.6 mm
nozzle" is the whole box with the front and the cassette at 0.3 mm layers and 2 perimeters. PLA, the cassette and lid PETG; not timed
prints. The pad is cut from 6.35 mm (1/4 in) closed-cell polyethylene (XLPE) or EVA foam, not printed. The
sleeves, sealing fronts, seal test cups, silica cassettes, lids and fit tests are the same files as the cartridge slider's, byte for byte, stored once
in `../cartridge-slider/models/`; config.json gives every path.

**Not printed yet.** The 0.3 mm clearance per side, the 0.6 mm bumps and the 1.6 mm arms, the rails and the sealing
front are assumptions for a 0.4 mm nozzle in PLA: print the fit test and the seal test cup first (or the
[calibration plate](../../calibration/)). Whether the foam alone keeps the rounds upright is untested: cut the fit strip
first.

Files (in `models/v3/<caliber>/` or, when shared, in the cartridge slider's folder):

| File | What |
|---|---|
| `<caliber>_sleeve.stl` | sleeve, stored standing on its closed end, as it prints |
| `<caliber>_drawer-foam.stl` | light foam drawer, flat |
| `<caliber>_sealing-front.stl`, `<caliber>_seal-test-cup.stl` | sealing front (face down) and seal test cup, as the [cartridge slider's](../cartridge-slider/README.md#sealing-front); the 6 × 3 mm foam strip is bought |
| `<caliber>_foam-pad_6.35mm.svg` | foam pad and fit strip, 1:1 cut sheet (`<caliber>_foam-pad.stl` is the pad, for viewing) |
| `<caliber>_silica-cassette.stl`, `<caliber>_silica-cassette-lid.stl` | the silica cassette (standing, on four print pads to snip off) and its lid (plate down: the label is in its bed face) |
| `<caliber>_coupon-sleeve.stl`, `<caliber>_coupon-drawer.stl` | fit test: a short sleeve piece (standing, use a brim) and the drawer's latch end. Print these first |
| `_assembly/` | copies of the latches, ribs and grooves, the front and its foam strip as assembled, and the cassette without its pads, for the viewer |
| `<caliber>_print-box.3mf` (sleeve and foam drawer, PLA), `_print-front.3mf`, `_print-cassette.3mf`, `_print-lid.3mf`, `_print-fit-test.3mf`, `_print-seal-test.3mf` | print-ready PrusaSlicer projects, as the [cartridge slider's](../cartridge-slider/README.md); the last five are its files |
| `checks.json` | the build's checks: no overlap shut or stacked, the seal, hooks and rails, pad, rounds and cassette clear, the posts' positions |

## What's here

```
config.json                 the product for the viewer (written by generator/build.py)
generator/build.py          builds v3 with the cartridge slider's generator (../cartridge-slider/generator/)
models/v3/<caliber>/        the files new in this product: foam drawers, pads, cut sheets, checks.json (the rest
                            is the cartridge slider's)
prototype/                  design iterations (none right now)
viewer-meshes/              small copies of the STL files for the viewer (tools/viewer_meshes.py)
```

Rebuild: `python3 generator/build.py`, from this folder or anywhere; it refreshes the viewer's small copies. The slicer
estimates are the cartridge slider's `SLICED` table ("drawer-light"). v1 (without the silica bay) is in the
repository's history, last in commit
[`a538232`](https://github.com/luizschaly/gun-3d-accessories/tree/a538232/products/foam-cartridge-slider); v2 (not
sealed) in [`0bf1bb3`](https://github.com/luizschaly/gun-3d-accessories/tree/0bf1bb3/products/foam-cartridge-slider).

In the viewer: the caliber buttons pick the caliber, **1 box / Stack of 2 / 3** stacks them (**Side by side** puts them in a row instead), **Drawer open** pulls the
top drawer out, **Exploded** takes the top box apart, **Rounds** fills it, **Print planner** counts boxes, time, PLA, PETG, foam and silica for a number of
rounds, and **▶ Animate** shows the silica cassette and the pad going in, the drawer shutting, the seal, the boxes
stacking and a box joining side by side.

Scope: storage and presentation only. The drawer holds rounds standing in a foam pad; nothing here feeds, loads or
retains ammunition for use.

Viewer address: `#foam-cartridge-slider/v3/<caliber>/insert/<boxes>/<flags>` (flags: `shut`, `exploded`, `row`, `r<rounds>`, `plan`).
