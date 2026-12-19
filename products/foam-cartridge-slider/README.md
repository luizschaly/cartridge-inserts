# Foam cartridge slider

The [cartridge slider](../cartridge-slider/) with a foam drawer: a modular, stackable box for 50 rounds (100 of .22 LR), a drawer that clicks
shut in a sleeve, and a drop-in 6.35 mm closed-cell foam pad that holds the rounds upright. Six calibers: 9mm Luger,
.45 ACP, .38 TPC, .357 Magnum, .22 LR and .308 Win. Open it in the
[viewer](https://luizschaly.github.io/gun-3d-accessories/viewer.html#foam-cartridge-slider).

**Current version: v4.** Every box is the .308 Win box's width and depth and its full or half height (the
[module](../cartridge-slider/README.md#module)), so any boxes stack and join side by side.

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
  cartridge inserts' opening), and a few posts (up to Ø4.0, at least 22 mm apart) that carry the pad. The rounds stand on the
  floor and the foam alone holds them upright.
- The **foam pad** is the foam cartridge inserts' pad: holes 0.90 × the case base, cut from the 1:1 SVG sheet. Try its
  fit strip first (holes 0.84 to 0.96 × the case base). The .38 TPC case base (9.93 mm) is provisional: no published
  figure was found, so it is the 9mm Luger parent case's.
- 50 rounds (100 .22 LR) spread evenly over the .308 box's hole block, as in the
  [cartridge slider](../cartridge-slider/README.md#module): full height for the .308 Win and .357 Magnum, half height
  for the others. Only the 9mm was prototyped (C1); the other calibers are the same box with other holes.

| Caliber | Rounds | Module (width × height) | Box (with front, ribs and side joint), mm | Posts | Pad | Sleeve | Foam drawer | Sealing front | Cassette + lid (PETG) | Foam strip | Silica | A box with the cassette | 0.6 mm nozzle | Fit test |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 9mm Luger | 50 | 1 × 1/2 | 97.9 × 174.2 × 40.4 | 15 | 83.5 cm², holes Ø8.94 | 13h43, 131.7 g | 4h24, 49.4 g | 1h14, 14.3 g | 1h24, 9.4 g | 228 mm | 8.0 g | 20h45, 204.8 g | 10h36, 205.0 g | 3h13, 33.0 g |
| .45 ACP | 50 | 1 × 1/2 | 97.9 × 174.2 × 40.4 | 16 | 68.4 cm², holes Ø10.88 | 13h56, 131.7 g | 4h33, 48.0 g | 1h15, 14.4 g | 1h23, 9.4 g | 228 mm | 8.0 g | 21h07, 203.5 g | 10h31, 203.8 g | 3h31, 34.6 g |
| .38 TPC | 50 | 1 × 1/2 | 97.9 × 174.2 × 40.4 | 15 | 83.5 cm², holes Ø8.94 | 13h43, 131.7 g | 4h25, 49.4 g | 1h15, 14.4 g | 1h24, 9.4 g | 228 mm | 8.0 g | 20h47, 204.9 g | 10h37, 205.0 g | 3h14, 33.0 g |
| .357 Magnum | 50 | 1 × 1 | 97.9 × 174.2 × 79.7 | 15 | 85.4 cm², holes Ø8.67 | 17h04, 170.2 g | 6h07, 67.0 g | 1h56, 25.0 g | 2h33, 20.0 g | 307 mm | 18.3 g | 27h40, 282.2 g | 13h58, 285.3 g | 4h00, 41.0 g |
| .22 LR | 100 | 1 × 1/2 | 97.9 × 174.2 × 40.4 | 18 | 93.9 cm², holes Ø5.17 | 13h56, 131.7 g | 4h24, 47.1 g | 1h15, 14.4 g | 1h24, 9.4 g | 228 mm | 8.0 g | 20h59, 202.6 g | 10h31, 202.6 g | 3h27, 33.5 g |
| .308 Win | 50 | 1 × 1 | 97.9 × 174.2 × 79.7 | 15 | 69.4 cm², holes Ø10.76 | 17h04, 170.1 g | 7h54, 82.5 g | 1h55, 25.0 g | 2h31, 20.0 g | 307 mm | 18.3 g | 29h24, 297.6 g | 14h56, 300.6 g | 4h46, 47.5 g |

PrusaSlicer 2.7.2 estimates, MK3S-class speeds: 0.4 mm nozzle, 0.2 mm layers, 3 perimeters, 15 % gyroid; "0.6 mm
nozzle" is the whole box with the front and the cassette at 0.3 mm layers and 2 perimeters. PLA, the cassette and lid PETG; not timed
prints. The pad is cut from 6.35 mm (1/4 in) closed-cell polyethylene (XLPE) or EVA foam, not printed. The
sleeves, sealing fronts, seal test cups, silica cassettes, lids and fit tests are the same files as the cartridge slider's, byte for byte, stored once
in `../cartridge-slider/models/`; config.json gives every path.

**Not printed yet.** The 0.3 mm clearance per side, the 0.6 mm bumps and the 1.6 mm arms, the rails and the sealing
front are assumptions for a 0.4 mm nozzle in PLA: print the fit test and the seal test cup first (or the
[calibration plate](../../calibration/)). Whether the foam alone keeps the rounds upright is untested: cut the fit strip
first.

Files (in `models/v4/<caliber>/` or, when shared, in the cartridge slider's folder):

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
| `accessories/` | the stack base and end covers, the [cartridge slider's](../cartridge-slider/README.md#stack-base-and-end-covers) files |
| `checks.json` | the build's checks: the module, no overlap shut or stacked, the seal, hooks and rails, pad, rounds and cassette clear, the posts' positions |

## What's here

```
config.json                 the product for the viewer (written by generator/build.py)
generator/build.py          builds v4 with the cartridge slider's generator (../cartridge-slider/generator/)
models/v4/<caliber>/        the files new in this product: foam drawers, pads, cut sheets, checks.json (the rest
                            is the cartridge slider's)
prototype/                  design iterations (none right now)
viewer-meshes/              small copies of the STL files for the viewer (tools/viewer_meshes.py)
```

Rebuild: `python3 generator/build.py`, from this folder or anywhere; it refreshes the viewer's small copies. The slicer
estimates are the cartridge slider's `SLICED` table ("drawer-light"). v1 (without the silica bay) is in the
repository's history, last in commit
[`a538232`](https://github.com/luizschaly/gun-3d-accessories/tree/a538232/products/foam-cartridge-slider); v2 (not
sealed) in [`0bf1bb3`](https://github.com/luizschaly/gun-3d-accessories/tree/0bf1bb3/products/foam-cartridge-slider); v3 (each
caliber its own size) in [`74f3072`](https://github.com/luizschaly/gun-3d-accessories/tree/74f3072/products/foam-cartridge-slider).

In the viewer: the caliber buttons pick the caliber, **1 box / Stack of 2 / 3** stacks them (**Side by side** puts them in a row instead), **Drawer open** pulls the
top drawer out, **Exploded** takes the top box apart, **Rounds** fills it, **Print planner** counts boxes, time, PLA, PETG, foam and silica for a number of
rounds, **Playground** builds with the boxes (mixed calibers, stacked, side by side, back to back, with bases and covers, in a
shelf), **⟷ Measure** and **Two-colour labels** as on the cartridge slider, and **▶ Animate** shows the silica cassette and the pad going in, the drawer shutting, the seal, the boxes
stacking and a box joining side by side.

Scope: storage and presentation only. The drawer holds rounds standing in a foam pad; nothing here feeds, loads or
retains ammunition for use.

Viewer address: `#foam-cartridge-slider/v4/<caliber>/insert/<boxes>/<flags>` (flags: `shut`, `exploded`, `row`, `r<rounds>`, `plan`).
