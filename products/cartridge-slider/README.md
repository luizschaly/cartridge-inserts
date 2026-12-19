# Cartridge slider

A stackable box for 50 rounds: a drawer with our hexagonal holes slides into a sleeve. Inspired by sliding ammo boxes
(a drawer in a sleeve, with the caliber on the front), drawn in our own visual identity: the cartridge inserts'
hexagonal holes, chamfered edges, 0.8 mm flutes, faceted finger notches, DejaVu Sans Mono lettering and the caliber
colours.

**Current version: v4, six calibers**: 9mm Luger, .45 ACP, .38 TPC, .357 Magnum, .22 LR and .308 Win. Open it in the
[viewer](https://luizschaly.github.io/gun-3d-accessories/viewer.html#cartridge-slider). The foam drawer is its own
product, the [foam cartridge slider](../foam-cartridge-slider/).

- A sleeve with a closed end and a drawer that clicks shut: two 0.6 mm bumps on arms in the drawer's sides drop into
  dimples in the sleeve walls.
- Two 1 mm ribs on the roof and two grooves underneath: stacked boxes line up and can't slide off.
- 50 rounds in every caliber, 10 staggered rows of 5, in the cartridge inserts' hole (hexagonal, 1.0 mm over the rim),
  at their pitch and block height. Only the 9mm was prototyped (C1, concept D: locking stack); the other calibers are
  the same box resized, so the clearances, bumps and ribs are the same.
- A bay at the closed end for an optional **silica cassette** (below).
- **.308 Win:** 50 rounds like the others (a .308 box usually holds 20), so the box is 79.7 mm tall and heavy (about
  32 h and 339 g of PLA for the sleeve and drawer). Design choice, easy to change (`ROWS` in `generator/slider.py`).
- Two things change with the caliber besides the size: the roof label shows the short label (".22 LR") where the full
  name would shrink under 3.5 mm, in a panel narrowed to stay clear of the ribs; and in the low .22 LR sleeve the finger
  notches are 26.2 mm long instead of 30, so they don't cut the floor or the roof.

| Caliber | Box (with ribs), mm | Stack pitch | Sleeve | Drawer | Cassette (PETG) | Lid (PETG) | Silica | A box with the cassette | 0.6 mm nozzle | Fit test |
|---|---|---|---|---|---|---|---|---|---|---|
| 9mm Luger | 80.2 × 130.5 × 38.3 | 37.3 | 7h58, 81.2 g | 6h57, 66.8 g | 1h02, 6.7 g | 0h08, 1.2 g | 6.6 g | 16h05, 155.9 g | 8h21, 157.7 g | 2h59, 29.5 g |
| .45 ACP | 95.5 × 167.1 × 41.0 | 40 | 11h49, 121.6 g | 10h14, 110.6 g | 1h21, 8.7 g | 0h10, 1.5 g | 8.7 g | 23h34, 242.4 g | 11h54, 246.0 g | 3h15, 33.5 g |
| .38 TPC | 80.2 × 130.5 × 38.3 | 37.3 | 8h00, 81.2 g | 6h58, 66.9 g | 1h02, 6.7 g | 0h08, 1.2 g | 6.6 g | 16h08, 156.0 g | 8h20, 158.2 g | 2h59, 29.5 g |
| .357 Magnum | 89.2 × 143.3 × 49.0 | 48 | 10h20, 105.6 g | 11h21, 104.1 g | 1h28, 10.2 g | 0h09, 1.4 g | 10.1 g | 23h18, 221.3 g | 11h40, 222.6 g | 3h33, 35.9 g |
| .22 LR | 66.6 × 119.1 × 34.0 | 33 | 6h23, 61.3 g | 6h03, 56.6 g | 0h47, 4.8 g | 0h07, 1.0 g | 4.6 g | 13h20, 123.7 g | 6h37, 125.1 g | 2h39, 26.3 g |
| .308 Win | 91.9 × 161.8 × 79.7 | 78.7 | 14h14, 149.3 g | 17h34, 189.7 g | 2h23, 18.8 g | 0h09, 1.4 g | 18.5 g | 34h20, 359.2 g | 17h39, 359.9 g | 4h35, 46.3 g |

PrusaSlicer 2.7.2 estimates, MK3S-class speeds: 0.4 mm nozzle, 0.2 mm layers, 3 perimeters, 15 % gyroid; "0.6 mm
nozzle" is the whole box with the cassette at 0.3 mm layers and 2 perimeters (about half the time; the viewer's print
planner has a nozzle choice). Sleeve, drawer and fit test in PLA, the cassette and lid with the cartridge inserts' PETG
cassette settings; not timed prints. Every part fits a 180 mm
bed (the tallest, the .45 sleeve standing, is 163.1 mm).

**Print files (3MF).** One PrusaSlicer project per print, the parts laid out in their print pose:
`<caliber>_print-box.3mf` (PLA: the sleeve standing and the drawer flat), `_print-cassette.3mf` (PETG, on its pads),
`_print-lid.3mf` (PETG, 3 mm brim, with the filament change for the two-colour label: the bottom 0.6 mm in the first
colour) and `_print-fit-test.3mf` (PLA, a 5 mm brim on the standing piece). Brims and 15 % gyroid infill are
per-object settings; there is no printer or filament profile in them, so PrusaSlicer uses yours. Made by
`tools/print_3mf.py`; the viewer links them under **Print files**.

## Silica cassette

The sleeve is 8.5 mm longer at its closed end than the drawer needs; behind the shut drawer that leaves a bay for a
silica cassette, the cartridge inserts' cassette design: 1.2 mm PETG walls, 1.0 mm vent slots in both long walls, a
vented lid with a locating lip. It is as wide as the drawer and 8 mm thick.

- **Click.** A 2.4 mm tab is cut free in each end wall (two side slots and one across the top, 0.8 mm wide, 10 mm
  long); a 0.6 mm half-round bump on each tab drops into a dimple in the sleeve wall when the cassette is all the way in,
  so it stays put with the drawer out. 0.3 mm of the bump is flex (the drawer's click: 0.6 mm bump, 0.3 mm clearance).
- **Label.** The caliber's short label (9MM, .45 ACP, ...) is engraved 0.6 mm into a solid band across the vented lid.
- **Print pads.** The cassette file has four Ø10 × 0.4 mm pads at its footprint corners (mouse ears) to hold the tall,
  thin part down; snip them off after printing. The viewer shows the cassette without them.

- **Optional.** Without the cassette the bay is empty: the drawer stops by its front plate, not against the cassette.
- **In and out.** Fill the cassette, press the lid on, take the drawer out and slide the cassette in, lid up; the drawer
  goes in after it and stops 0.5 mm in front of it. To recharge the silica, take the drawer out and tip the cassette out.
  The build checks that it clears the sleeve all the way in (and the shut drawer).
- **Stacking:** the ribs stop short of the bay, so boxes with and without it stack, fronts in line.
- **Printing:** standing, on its pads (add a brim if it still lifts: PrusaSlicer warns about the tall, thin cassette's
  stability). The lid prints plate down; for a two-colour label change filament at Z 0.6 mm.
- **Assumptions:** the 8 mm thickness, 0.5 mm clearances and the click's 0.3 mm of tab flex in PETG; the silica mass assumes 0.70 g/cm³ beads filled to 85 %
  (as for the inserts). How much silica 50 rounds in a closed box need is not measured.

## Files

In `models/v4/<caliber>/`:

| File | What |
|---|---|
| `<caliber>_sleeve.stl` | sleeve, stored standing on its closed end, as it prints |
| `<caliber>_drawer.stl` | drawer, flat |
| `<caliber>_silica-cassette.stl`, `<caliber>_silica-cassette-lid.stl` | the silica cassette (standing, as it prints, with its four print pads) and its lid (plate down: the label is in its bed face) |
| `<caliber>_coupon-sleeve.stl`, `<caliber>_coupon-drawer.stl` | fit test: a short sleeve piece (standing, use a brim) and the drawer's latch end. Print these first |
| `_assembly/` | copies of the latches, ribs and grooves, and the cassette without its pads, for the viewer |
| `<caliber>_print-box.3mf`, `_print-cassette.3mf`, `_print-lid.3mf`, `_print-fit-test.3mf` | print-ready PrusaSlicer projects (above) |
| `checks.json` | the build's checks: no overlap shut or stacked, rounds to roof, cassette clearances, print sizes |

**Not printed yet.** The 0.3 mm clearance per side, the 0.6 mm bumps and the 1.6 mm arms are assumptions for a 0.4 mm
nozzle in PLA: print the fit test first (or the [calibration plate](../../calibration/), which has a narrow one) and
change them if the drawer is too tight, too loose or doesn't click.

## What's here

```
config.json                 the product for the viewer (written by generator/build.py)
generator/build.py          builds v4 for every caliber: models/v4/ and config.json. The foam cartridge slider's
                            generator calls it too
generator/slider.py         the geometry (sleeve, drawer, latches, ribs, fit test, foam drawer); set_caliber() sizes it
                            for a caliber (needs manifold3d, trimesh, numpy, matplotlib; reuses the cartridge inserts'
                            generator and the foam inserts' helpers)
generator/build_c2.py       builds prototype C2 (sealed slider, 9mm Luger): prototype/c2/
models/v4/<caliber>/        the files above
prototype/                  design iterations: C2, a sealed slider (in development)
viewer-meshes/              small copies of the STL files for the viewer (tools/viewer_meshes.py)
```

Rebuild: `python3 generator/build.py`, from this folder or anywhere; it refreshes the viewer's small copies. The slicer
estimates (`SLICED`, per nozzle and caliber) are filled in by hand after a change; `python3 tools/estimates.py` (repository root)
says which ones a change made out of date, and `tools/build_all.py` rebuilds every product in order. Earlier versions
(v1 and v2 in 9mm with a foam drawer, v3 without the bay) and prototype C1 are in the repository's history, last in
commit [`a538232`](https://github.com/luizschaly/gun-3d-accessories/tree/a538232/products/cartridge-slider).

In the viewer: the caliber buttons pick the caliber, **1 box / Stack of 2 / 3** stacks them, **Drawer open** pulls the
top drawer out, **Rounds** fills it, **Print planner** counts boxes, time, PLA, the cassettes' PETG and silica for a
number of rounds, and **▶ Animate** shows the silica cassette going in, opening, shutting and stacking.

Scope: storage and presentation only. The drawer holds rounds standing in their holes; nothing here feeds, loads or
retains ammunition for use.

Viewer addresses: `#cartridge-slider/v4/<caliber>/insert/<boxes>/<flags>` (flags: `shut`, `r<rounds>`, `plan`).
