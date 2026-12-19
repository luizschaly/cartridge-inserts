# Foam cartridge slider

The [cartridge slider](../cartridge-slider/) with a foam drawer: a stackable box for 50 rounds, a drawer that clicks
shut in a sleeve, and a drop-in 6.35 mm closed-cell foam pad that holds the rounds upright. Six calibers: 9mm Luger,
.45 ACP, .38 TPC, .357 Magnum, .22 LR and .308 Win. Open it in the
[viewer](https://luizschaly.github.io/gun-3d-accessories/viewer.html#foam-cartridge-slider).

**Current version: v2.**

- The sleeve is the cartridge slider's (prototype C1-D, the locking stack): a closed end, dimples for the drawer's two
  0.6 mm click bumps, two 1 mm ribs on the roof and two grooves underneath so stacked boxes line up, and a bay at the
  closed end for an optional **silica cassette** (1.2 mm PETG walls, 1.0 mm vent slots, a vented lid; see the
  [cartridge slider](../cartridge-slider/README.md#silica-cassette)). The silica mass is an estimate (0.70 g/cm³ beads
  filled to 85 %); how much 50 rounds in a closed box need is not measured.
- The **light foam drawer**: under the pad there's only the 1.6 mm floor, with a round opening under each round (the
  cartridge inserts' opening), and a few posts (Ø4.0, at least 22 mm apart) that carry the pad. The rounds stand on the
  floor and the foam alone holds them upright.
- The **foam pad** is the foam cartridge inserts' pad: holes 0.90 × the case base, cut from the 1:1 SVG sheet. Try its
  fit strip first (holes 0.84 to 0.96 × the case base). The .38 TPC case base (9.93 mm) is provisional: no published
  figure was found, so it is the 9mm Luger parent case's.
- 50 rounds in 10 staggered rows of 5, at the cartridge inserts' pitch. Only the 9mm was prototyped (C1); the other
  calibers are the same box resized. The .308 Win box holds 50 like the others, so it is 79.7 mm tall.

| Caliber | Box (with ribs), mm | Posts | Pad | Sleeve | Foam drawer | Cassette + lid (PETG) | Silica | A box with the cassette | Fit test |
|---|---|---|---|---|---|---|---|---|---|
| 9mm Luger | 80.2 × 130.5 × 38.3 | 10 | 45.5 cm², holes Ø8.94 | 8h01, 81.1 g | 3h30, 36.1 g | 1h10, 7.9 g | 6.6 g | 12h41, 125.1 g | 2h59, 29.5 g |
| .45 ACP | 95.5 × 167.1 × 41.0 | 15 | 78.2 cm², holes Ø10.88 | 11h49, 121.5 g | 4h49, 51.7 g | 1h26, 10.2 g | 8.7 g | 18h04, 183.4 g | 3h15, 33.5 g |
| .38 TPC | 80.2 × 130.5 × 38.3 | 10 | 45.5 cm², holes Ø8.94 | 8h01, 81.1 g | 3h31, 36.1 g | 1h09, 7.9 g | 6.6 g | 12h41, 125.1 g | 2h59, 29.5 g |
| .357 Magnum | 89.2 × 143.3 × 49.0 | 14 | 67.2 cm², holes Ø8.67 | 10h23, 105.4 g | 4h56, 51.0 g | 1h35, 11.5 g | 10.1 g | 16h54, 167.9 g | 3h33, 35.9 g |
| .22 LR | 66.6 × 119.1 × 34.0 | 9 | 44.7 cm², holes Ø5.17 | 6h14, 61.3 g | 2h43, 28.4 g | 0h52, 5.7 g | 4.6 g | 9h49, 95.4 g | 2h39, 26.3 g |
| .308 Win | 91.9 × 161.8 × 79.7 | 15 | 69.4 cm², holes Ø10.76 | 14h09, 149.0 g | 8h04, 83.8 g | 2h27, 20.1 g | 18.5 g | 24h40, 252.9 g | 4h35, 46.3 g |

PrusaSlicer 2.7.2 estimates: 0.4 mm nozzle, 0.2 mm layers, 3 perimeters, 15 % gyroid; PLA, the cassette and lid PETG;
not timed prints. The pad is cut from 6.35 mm (1/4 in) closed-cell polyethylene (XLPE) or EVA foam, not printed. The
sleeves, silica cassettes, lids and fit tests are the same files as the cartridge slider's, byte for byte, stored once
in `../cartridge-slider/models/`; config.json gives every path.

**Not printed yet.** The 0.3 mm clearance per side, the 0.6 mm bumps and the 1.6 mm arms are assumptions for a 0.4 mm
nozzle in PLA: print the fit test first. Whether the foam alone keeps the rounds upright is untested: cut the fit strip
first.

Files (in `models/v2/<caliber>/` or, when shared, in the cartridge slider's folder):

| File | What |
|---|---|
| `<caliber>_sleeve.stl` | sleeve, stored standing on its closed end, as it prints |
| `<caliber>_drawer-foam.stl` | light foam drawer, flat |
| `<caliber>_foam-pad_6.35mm.svg` | foam pad and fit strip, 1:1 cut sheet (`<caliber>_foam-pad.stl` is the pad, for viewing) |
| `<caliber>_silica-cassette.stl`, `<caliber>_silica-cassette-lid.stl` | the silica cassette (standing, with a brim) and its lid (plate down) |
| `<caliber>_coupon-sleeve.stl`, `<caliber>_coupon-drawer.stl` | fit test: a short sleeve piece (standing, use a brim) and the drawer's latch end. Print these first |
| `_assembly/` | copies of the latches, ribs and grooves, for the viewer's animations |
| `checks.json` | the build's checks: no overlap shut or stacked, pad, rounds and cassette clear, the posts' positions |

## What's here

```
config.json                 the product for the viewer (written by generator/build.py)
generator/build.py          builds v2 with the cartridge slider's generator (../cartridge-slider/generator/)
models/v2/<caliber>/        the files new in this product: foam drawers, pads, cut sheets, checks.json (the rest
                            is the cartridge slider's)
prototype/                  design iterations (none right now)
viewer-meshes/              small copies of the STL files for the viewer (tools/viewer_meshes.py)
```

Rebuild: `python3 generator/build.py`, from this folder or anywhere; it refreshes the viewer's small copies. The slicer
estimates are the cartridge slider's `SLICED` table ("drawer-light"). v1 (without the silica bay) is in the
repository's history, last in commit
[`a538232`](https://github.com/luizschaly/gun-3d-accessories/tree/a538232/products/foam-cartridge-slider).

In the viewer: the caliber buttons pick the caliber, **1 box / Stack of 2 / 3** stacks them, **Drawer open** pulls the
top drawer out, **Rounds** fills it, **Print planner** counts boxes, time, PLA, PETG, foam and silica for a number of
rounds, and **▶ Animate** shows the silica cassette and the pad going in, the drawer shutting and the boxes stacking.

Scope: storage and presentation only. The drawer holds rounds standing in a foam pad; nothing here feeds, loads or
retains ammunition for use.

Viewer address: `#foam-cartridge-slider/v2/<caliber>/insert/<boxes>/<flags>` (flags: `shut`, `r<rounds>`, `plan`).
