# Cartridge slider

A stackable box for 50 rounds: a drawer with our hexagonal holes slides into a sleeve. Inspired by sliding ammo boxes
(a drawer in a sleeve, with the caliber on the front), drawn in our own visual identity: the cartridge inserts'
hexagonal holes, chamfered edges, 0.8 mm flutes, faceted finger notches, DejaVu Sans Mono lettering and the caliber
colours.

**Current version: v4, six calibers**: v3 (prototype C1-D, the locking stack) with room for an optional silica
cassette at the closed end (below). 9mm Luger, .45 ACP, .38 TPC, .357 Magnum, .22 LR and .308 Win. Open it in the [viewer](https://luizschaly.github.io/gun-3d-accessories/viewer.html#cartridge-slider).
The foam drawer is now its own product, the [foam cartridge slider](../foam-cartridge-slider/).

- A sleeve with a closed end and a drawer that clicks shut: two 0.6 mm bumps on arms in the drawer's sides drop into
  dimples in the sleeve walls.
- Two 1 mm ribs on the roof and two grooves underneath: stacked boxes line up and can't slide off.
- 50 rounds in every caliber, 10 staggered rows of 5, in the cartridge inserts v8 hole (hexagonal, 1.0 mm over the rim),
  at the v8 pitch and block height. Only the 9mm was prototyped (C1); the other calibers are the same box resized, so
  the clearances, bumps and ribs are the same.
- **.308 Win:** 50 rounds like the others (a .308 box usually holds 20), so the box is 79.7 mm tall and heavy (31 h,
  332 g of PLA). Design choice, easy to change (`ROWS` in `generator/build_c1.py`).
- Two things change with the caliber besides the size: the roof label shows the short label (".22 LR") where the full
  name would shrink under 3.5 mm, in a panel narrowed to stay clear of the ribs; and in the low .22 LR sleeve the finger
  notches are 26.2 mm long instead of 30, so they don't cut the floor or the roof.
- v2 and v1 (`models/v2/`, `models/v1/`, 9mm Luger only) stay for comparison: both had a standard and a foam drawer
  (v2's foam drawer is the foam cartridge slider's). The 9mm sleeve, standard drawer and fit test are the same files in
  v1, v2 and v3, byte for byte (and the same as prototype C1-D's), so they are stored once, in `models/v1/`.

## v4: silica cassette

v3 had no humidity control. In v4 the sleeve is 8.5 mm longer at its closed end; behind the shut drawer that leaves a
bay for a silica cassette, the cartridge inserts' cassette design: 1.2 mm PETG walls, 1.0 mm vent slots in both long
walls, a vented lid with a locating lip. It is as wide as the drawer and 8 mm thick.

- **Optional.** Without the cassette the bay is empty and the box works as v3: the drawer stops by its front plate, not
  against the cassette.
- **In and out.** Fill the cassette, press the lid on, take the drawer out and slide the cassette in, lid up; the drawer
  goes in after it and stops 0.5 mm in front of it. To recharge the silica, take the drawer out and tip the cassette out.
  The build checks that it clears the sleeve all the way in (and the shut drawer).
- **Unchanged:** the drawer, the fit test and the ribs (v3's length, so v3 and v4 boxes stack together, fronts in line).
  Those files are v3's, stored once.
- **Assumptions:** the 8 mm thickness and 0.5 mm clearances; the silica mass assumes 0.70 g/cm³ beads filled to 85 %
  (as for the inserts). How much silica 50 rounds in a closed box need is not measured.

| Caliber | Box (with ribs), mm | Sleeve | Cassette (PETG) | Lid (PETG) | Silica | A box with the cassette |
|---|---|---|---|---|---|---|
| 9mm Luger | 80.2 × 130.5 × 38.3 | 8h01, 81.1 g | 1h02, 6.7 g | 0h08, 1.2 g | 6.6 g | 16h08, 155.8 g |
| .45 ACP | 95.5 × 167.1 × 41.0 | 11h49, 121.5 g | 1h17, 8.7 g | 0h09, 1.5 g | 8.7 g | 23h29, 242.3 g |
| .38 TPC | 80.2 × 130.5 × 38.3 | 8h01, 81.1 g | 1h01, 6.7 g | 0h08, 1.2 g | 6.6 g | 16h08, 155.9 g |
| .357 Magnum | 89.2 × 143.3 × 49.0 | 10h23, 105.4 g | 1h26, 10.1 g | 0h09, 1.4 g | 10.1 g | 23h19, 221.0 g |
| .22 LR | 66.6 × 119.1 × 34.0 | 6h14, 61.3 g | 0h46, 4.7 g | 0h06, 1.0 g | 4.6 g | 13h09, 123.6 g |
| .308 Win | 91.9 × 161.8 × 79.7 | 14h09, 149.0 g | 2h18, 18.7 g | 0h09, 1.4 g | 18.5 g | 34h10, 358.8 g |

The sleeve in PLA as v3's; the cassette and lid sliced with the cartridge inserts' PETG cassette settings (0.4 mm
nozzle). PrusaSlicer warns about the tall, thin cassette's stability: print it standing, with a brim. The drawer and
fit test are v3's (table below). The tallest part, the .45 sleeve standing, is 163.1 mm: it still fits a 180 mm bed.

Files in `models/v4/<caliber>/`: `<caliber>_sleeve.stl` (standing on its closed end), `<caliber>_silica-cassette.stl`
(standing, as it prints), `<caliber>_silica-cassette-lid.stl` (plate down), `_assembly/`, `checks.json`; the drawer and
fit test are in `models/v3/` (`models/v1/` for 9mm), as config.json says.

## v3

| Caliber | Box (with ribs), mm | Stack pitch | Sleeve | Drawer | A box | Fit test |
|---|---|---|---|---|---|---|
| 9mm Luger | 80.2 × 122.0 × 38.3 | 37.3 | 7h44, 75.9 g | 6h57, 66.8 g | 14h41, 142.7 g | 2h59, 29.5 g |
| .45 ACP | 95.5 × 158.6 × 41.0 | 40 | 11h17, 115.4 g | 10h14, 110.6 g | 21h31, 226.0 g | 3h15, 33.5 g |
| .38 TPC | 80.2 × 122.0 × 38.3 | 37.3 | 7h46, 75.9 g | 6h58, 66.9 g | 14h44, 142.8 g | 2h59, 29.5 g |
| .357 Magnum | 89.2 × 134.8 × 49.0 | 48 | 9h49, 99.5 g | 11h21, 104.1 g | 21h10, 203.6 g | 3h33, 35.9 g |
| .22 LR | 66.6 × 110.6 × 34.0 | 33 | 5h50, 56.9 g | 6h03, 56.6 g | 11h53, 113.5 g | 2h39, 26.3 g |
| .308 Win | 91.9 × 153.3 × 79.7 | 78.7 | 13h35, 141.9 g | 17h34, 189.7 g | 31h09, 331.6 g | 4h35, 46.3 g |

PrusaSlicer 2.7.2 estimates: 0.4 mm nozzle, 0.2 mm layers, 3 perimeters, 15 % gyroid, PLA; not timed prints. Every part
fits a 180 mm bed (the tallest, the .45 sleeve standing, is 154.6 mm).

Files in `models/v3/<caliber>/`:

| File | What |
|---|---|
| `<caliber>_sleeve.stl` | sleeve, stored standing on its closed end, as it prints |
| `<caliber>_drawer.stl` | drawer, flat |
| `<caliber>_coupon-sleeve.stl`, `<caliber>_coupon-drawer.stl` | fit test: a short sleeve piece (standing, use a brim) and the drawer's latch end. Print these first |
| `_assembly/` | copies of the latches, ribs and grooves, for the viewer's animations |
| `checks.json` | the build's checks: no overlap shut or stacked, rounds to roof, print sizes |

**Not printed yet.** The 0.3 mm clearance per side, the 0.6 mm bumps and the 1.6 mm arms are assumptions for a 0.4 mm
nozzle in PLA: print the fit test first and change them if the drawer is too tight, too loose or doesn't click.

## What's here

```
config.json                 the product for the viewer: v4, v3, v2 and v1 (written by generator/build.py; v4 inherits from v3)
generator/build.py          builds v4, v3, v2 and v1 from C1-D, for any caliber: models/<version>/ and the versions entries of
                            config.json. The foam cartridge slider's generator calls it too
generator/build_c1.py       builds prototype C1 and holds the geometry; set_caliber() sizes it for a caliber (needs
                            manifold3d, trimesh, numpy, matplotlib; reuses the cartridge inserts' generator and the foam
                            inserts' helpers)
models/v4/<caliber>/        v4's new files: the longer sleeve, the silica cassette and lid
models/v3/<caliber>/        v3's files (tables above), also v4's drawer and fit test; the 9mm files are v1's
models/v2/9mm-luger/        v2, kept for comparison: its light foam drawer (the rest is v1's)
models/v1/9mm-luger/        v1, kept for comparison (standard and foam drawers)
prototype/c1/               the five concepts (D chosen), their fit tests, checks.json, renders
viewer-meshes/              small copies of the STL files for the viewer (tools/viewer_meshes.py)
```

Rebuild: `python3 generator/build.py` (every version; `python3 generator/build.py v3` for one) and
`python3 generator/build_c1.py` (C1), from this folder or anywhere. Both refresh the viewer's small copies. Their slicer
estimates (`SLICED` and, for v4, `SLICED_SILICA`, per caliber) are filled in by hand after a change;
`python3 tools/estimates.py` (repository root) says which ones a change made out of date, and `tools/build_all.py`
rebuilds every product in order.

In the viewer: the caliber buttons pick the caliber (v3), **Standard drawer / Foam drawer** picks the drawer (v1, v2),
**1 box / Stack of 2 / 3** stacks them, **Drawer open** pulls the top drawer out, **Rounds** fills it, **Print planner**
counts boxes, time, PLA, foam, and in v4 the cassettes' PETG and silica, for a number of rounds, and **▶ Animate** shows
opening, shutting and stacking (with v1's and v2's foam drawer: the pad going in first; in v4 the silica cassette
going in first).

Scope: storage and presentation only. The drawer holds rounds standing in their holes; nothing here feeds, loads or
retains ammunition for use.

Viewer addresses: `#cartridge-slider/v3/<caliber>/insert/<boxes>/<flags>`,
`#cartridge-slider/v2|v1/9mm-luger/insert|insert_foam/<boxes>/<flags>` (flags: `shut`, `r<rounds>`, `plan`); prototypes:
`#cartridge-slider/prototype/c1/9mm-luger/<model>?view=shut|open|stack|coupon`.
