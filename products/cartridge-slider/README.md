# Cartridge slider

A stackable box for 50 rounds: a drawer with our hexagonal holes slides into a sleeve. Inspired by sliding ammo boxes
(a drawer in a sleeve, with the caliber on the front), drawn in our own visual identity: the cartridge inserts'
hexagonal holes, chamfered edges, 0.8 mm flutes, DejaVu Sans Mono lettering and the caliber colours.

**Current version: v5, six calibers**: 9mm Luger, .45 ACP, .38 TPC, .357 Magnum, .22 LR and .308 Win. Open it in the
[viewer](https://luizschaly.github.io/gun-3d-accessories/viewer.html#cartridge-slider). The foam drawer is its own
product, the [foam cartridge slider](../foam-cartridge-slider/).

- A sleeve with a closed end and a drawer that clicks shut: two 0.6 mm bumps on arms in the drawer's sides drop into
  dimples in the sleeve walls.
- **Sealed** (prototype C2-A): a sealing front clicks onto the drawer and fills a 14 mm mouth at the sleeve's open end;
  a self-adhesive closed-cell foam strip round it closes the box, so the silica cassette dries a closed box (below).
- **Rails:** two 0.6 mm rails along the sleeve floor run in grooves under the drawer and steer it; the silica cassette
  stands on them.
- Two 1 mm ribs on the roof and two grooves underneath: stacked boxes line up and can't slide off.
- **Side by side:** a dovetail rail on each sleeve's right side slides into a channel on the next box's left side, so
  boxes also join in a row, fronts in line (below). The same height on every caliber: different calibers join too.
- 50 rounds in every caliber, 10 staggered rows of 5, in the cartridge inserts' hole (hexagonal, 1.0 mm over the rim),
  at their pitch and block height. Only the 9mm was prototyped (C1, concept D: locking stack); the other calibers are
  the same box resized, so the clearances, bumps and ribs are the same.
- A bay at the closed end for an optional **silica cassette** (below).
- **.308 Win:** 50 rounds like the others (a .308 box usually holds 20), so the box is 79.7 mm tall and heavy (about
  36 h and 384 g of PLA for the sleeve, drawer and front). Design choice, easy to change (`ROWS` in `generator/slider.py`).
- One thing changes with the caliber besides the size: the roof label shows the short label (".22 LR") where the full
  name would shrink under 3.5 mm, in a panel narrowed to stay clear of the ribs.

| Caliber | Box (with front, ribs and side joint), mm | Stack / row pitch | Sleeve | Drawer | Sealing front | Cassette (PETG) | Lid (PETG) | Foam strip | Silica | A box with the cassette | 0.6 mm nozzle | Fit test | Seal test cup |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 9mm Luger | 86.2 × 142.9 × 38.3 | 37.3 / 83.74 | 10h14, 97.2 g | 6h55, 66.0 g | 1h04, 12.2 g | 1h01, 6.6 g | 0h08, 1.2 g | 201 mm | 6.5 g | 19h22, 183.2 g | 9h58, 186.2 g | 3h10, 30.4 g | 1h27, 18.2 g |
| .45 ACP | 101.5 × 179.5 × 41.0 | 40 / 99.04 | 14h33, 140.3 g | 10h08, 109.9 g | 1h17, 15.0 g | 1h20, 8.6 g | 0h10, 1.5 g | 237 mm | 8.6 g | 27h28, 275.3 g | 13h44, 279.9 g | 3h26, 34.5 g | 1h44, 22.1 g |
| .38 TPC | 86.2 × 142.9 × 38.3 | 37.3 / 83.75 | 10h15, 97.2 g | 6h52, 66.2 g | 1h05, 12.3 g | 1h02, 6.6 g | 0h08, 1.2 g | 201 mm | 6.5 g | 19h22, 183.5 g | 9h59, 186.7 g | 3h10, 30.4 g | 1h28, 18.2 g |
| .357 Magnum | 95.2 × 155.7 × 49.0 | 48 / 92.68 | 12h53, 123.5 g | 11h14, 103.2 g | 1h21, 16.2 g | 1h26, 10.1 g | 0h09, 1.4 g | 240 mm | 10.0 g | 27h03, 254.4 g | 13h40, 257.7 g | 3h44, 37.0 g | 1h48, 23.2 g |
| .22 LR | 72.6 × 131.5 × 34.0 | 33 / 70.07 | 8h13, 75.4 g | 6h01, 55.9 g | 0h53, 9.6 g | 0h46, 4.6 g | 0h07, 1.0 g | 165 mm | 4.5 g | 16h00, 146.5 g | 8h02, 148.7 g | 2h48, 27.2 g | 1h12, 14.5 g |
| .308 Win | 97.9 × 174.2 × 79.7 | 78.7 / 95.35 | 17h04, 170.1 g | 17h25, 188.5 g | 1h54, 24.9 g | 2h22, 18.6 g | 0h09, 1.4 g | 307 mm | 18.3 g | 38h54, 403.5 g | 20h06, 407.0 g | 4h46, 47.5 g | 2h28, 33.1 g |

PrusaSlicer 2.7.2 estimates, MK3S-class speeds: 0.4 mm nozzle, 0.2 mm layers, 3 perimeters, 15 % gyroid; "0.6 mm
nozzle" is the whole box with the front and the cassette at 0.3 mm layers and 2 perimeters (about half the time; the viewer's print
planner has a nozzle choice). Sleeve, drawer, front, fit test and seal test cup in PLA, the cassette and lid with the cartridge inserts' PETG
cassette settings; not timed prints. Every part fits a 180 mm
bed (the tallest, the .45 sleeve standing, is 177.1 mm).

**Print files (3MF).** One PrusaSlicer project per print, the parts laid out in their print pose:
`<caliber>_print-box.3mf` (PLA: the sleeve standing, the drawer flat with a 3 mm brim), `_print-front.3mf` (PLA, face
down, two colours as the lid), `_print-cassette.3mf` (PETG, on its pads),
`_print-lid.3mf` (PETG, 3 mm brim, with the filament change for the two-colour label: the bottom 0.6 mm in the first
colour), `_print-fit-test.3mf` (PLA, a 5 mm brim on the standing piece, 3 mm on the drawer piece) and
`_print-seal-test.3mf` (PLA, the seal test cup). Brims and 15 % gyroid infill are
per-object settings; there is no printer or filament profile in them, so PrusaSlicer uses yours. Made by
`tools/print_3mf.py`; the viewer links them under **Print files**.

## Sealing front

The sleeve is 14 mm longer at its open end than the drawer: a mouth with a 0.8 mm lead-in. A sealing front fills it.

- **On the drawer, once.** The front has two hooks (1.6 mm arms, 0.8 mm barbs) above the hole block that go through
  two slots in the drawer's plate and catch behind it: push it on once and it stays there, with 0.25 mm of play each way.
  To take it off, squeeze each hook's barb inwards from behind the plate (drawer out) and pull.
- **Seal.** A 6 × 3 mm self-adhesive closed-cell foam strip (weatherstrip) goes in a 1.7 mm channel round the front's
  skirt; shut, it is squeezed 0.9 mm (30 %) against the mouth's walls all the way round. The build checks that the strip
  closes the whole perimeter. About 165 mm (.22 LR) to 307 mm (.308 Win) of strip per box.
- **Opening.** A finger pull under the engraved caliber name: an 11 mm opening (30 mm wide, 23.4 mm on the .22 LR,
  between the hooks) with a 3.5 mm lip above it that a fingertip hooks behind. Pull; push the front in until the
  drawer clicks shut. The drawer and front come out through the mouth together. Behind the face the pull's walls close
  at 45 degrees, so the front still prints face down without bridges, and they close it off from the inside of the box.
  Nothing sticks out at the sides: the box is as wide as the sleeve (the first v5 had 4 mm grip ears).
- **Two colours.** `_print-front.3mf` has a filament change at Z 0.6 mm: the engraved caliber shows in the second
  colour, as on the cassette lids. Skip the change for one colour.
- **Why a separate front:** the drawer prints flat, so a seal channel round its plate would cross the plate's bottom
  edge, on the bed. The front prints face down and its channel runs all the way round.
- **Seal test cup.** `<caliber>_seal-test-cup.stl` is the sleeve's mouth closed 4 mm behind it (room for the hooks):
  push a front with its strip in, on its own, and feel how it seals before printing a set. 1h27 and 18.2 g for the
  9mm (it was 2h41 and 31.8 g with 26 mm behind the mouth).
- **Stacking:** the fronts stand level with the drawers, so stacked boxes line up with them on.
- **Assumptions:** the strip's 30 % squeeze, the 0.4 mm skirt gap, the hooks' 0.8 mm barbs and the pull's size. Whether the closed box
  keeps humidity out, and for how long, is not measured.

## Rails

Two rails along the sleeve floor, under the drawer's side walls: 2.6 mm wide at the base, 1.4 mm on top, 0.6 mm high,
45 degree flanks. They start at the drawer plate's front with a 3 mm ramp (the mouth's floor stays flat for the front's
skirt) and run to the closed end. The drawer has matching grooves underneath, 0.15 mm clear of each flank: less than the
drawer's 0.3 mm side clearance, so the rails steer the drawer and its sides don't rub. The grooves have a peaked 45
degree roof, so the drawer still prints flat without bridges. The silica cassette stands on the rails.

## Side by side

A sliding dovetail joins boxes in a row. On the sleeve's right side a rail stands out 2.5 mm, 5.0 mm wide at the wall
and 8.0 mm at its tip, in two 30 mm pieces (one at the front, one at the back: less to slide), their ends at 45
degrees. On the left side a block stands out 3.3 mm along the whole sleeve, with the matching channel in it, 0.2 mm
clear of the rail all round, open at the back and closed at the front.

- **Joining:** put the new box beside the row, its front a box length ahead, line its channel up with the rail on the
  last box's right side and slide it back until the channel's closed end stops it: the fronts are then in line (within
  the 0.2 mm). Boxes sit side by side at the "row pitch" in the table; a row of n boxes is n × the row pitch + 2.5 mm
  wide.
- Joined, a box can't come away sideways or lift off its neighbour; it slides off only to the front. The build checks
  this: a box sliding on along the whole length touches nothing, and moved 0.5 mm apart, up, down or further back it
  hits the other one (`side_joint_*` in `checks.json`).
- The joint is 2.3 to 14.7 mm up on every caliber, under the side flutes, so a .22 LR box joins a .308 Win box.
  Their fronts line up; their heights differ.
- The sleeve prints standing on its closed end, so the rail and channel print upright, with no overhang (the rail
  pieces' 45 degree ends and the channel's 45 degree closed end see to that). It adds about 6 g and 1 h 10 min to
  a 9mm sleeve at 0.4 mm.
- Rows and stacks mix: the ribs on the roof and the joint on the sides don't meet.
- **Assumption:** the 0.2 mm clearance is not printed yet. The [calibration plate](../../calibration/) has a rail
  piece and channels at 0.1, 0.2 and 0.3 mm: print it first and set `DOVE_CLR` in `generator/slider.py` to the one
  that slides by hand without play. If it is loose, the boxes still can't come apart sideways, only rattle.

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

- **Optional.** Without the cassette the bay is empty: the drawer stops by its front, not against the cassette.
- **In and out.** Fill the cassette, press the lid on, take the drawer out and slide the cassette in, lid up; the drawer
  goes in after it and stops 0.5 mm in front of it. To recharge the silica, take the drawer out and tip the cassette out.
  The build checks that it clears the sleeve all the way in (and the shut drawer).
- **Stacking:** the ribs stop short of the bay, so boxes with and without it stack, fronts in line.
- **Printing:** standing, on its pads (add a brim if it still lifts: PrusaSlicer warns about the tall, thin cassette's
  stability). The lid prints plate down; for a two-colour label change filament at Z 0.6 mm.
- **Assumptions:** the 8 mm thickness, 0.5 mm clearances and the click's 0.3 mm of tab flex in PETG; the silica mass assumes 0.70 g/cm³ beads filled to 85 %
  (as for the inserts). How much silica 50 rounds in the sealed box need is not measured.

## Files

In `models/v5/<caliber>/`:

| File | What |
|---|---|
| `<caliber>_sleeve.stl` | sleeve, stored standing on its closed end, as it prints |
| `<caliber>_drawer.stl` | drawer, flat |
| `<caliber>_sealing-front.stl` | sealing front, face down (the caliber is engraved in its bed face); the foam strip is bought |
| `<caliber>_seal-test-cup.stl` | seal test: the sleeve's mouth closed 4 mm behind it, standing on its back |
| `<caliber>_silica-cassette.stl`, `<caliber>_silica-cassette-lid.stl` | the silica cassette (standing, as it prints, with its four print pads) and its lid (plate down: the label is in its bed face) |
| `<caliber>_coupon-sleeve.stl`, `<caliber>_coupon-drawer.stl` | fit test: a short sleeve piece (standing, use a brim) and the drawer's latch end (3 mm brim), with a stretch of the rails. Print these first |
| `_assembly/` | copies of the latches, ribs and grooves, the side rail and channel, the front and its foam strip as assembled, and the cassette without its pads, for the viewer |
| `<caliber>_print-box.3mf`, `_print-front.3mf`, `_print-cassette.3mf`, `_print-lid.3mf`, `_print-fit-test.3mf`, `_print-seal-test.3mf` | print-ready PrusaSlicer projects (above) |
| `checks.json` | the build's checks: no overlap shut, stacked or side by side, rounds to roof, the seal closing all round, hooks catching and passing their slots, rails steering, cassette clearances, print sizes |

**Not printed yet.** The 0.3 mm clearance per side, the 0.6 mm bumps and the 1.6 mm arms, the rails' 0.15 mm, and the
front's hooks and foam squeeze are assumptions for a 0.4 mm nozzle in PLA: print the fit test first (or the
[calibration plate](../../calibration/), which has a narrow one) and the seal test cup with one front, and change them if
the drawer is too tight, too loose or doesn't click, or the front doesn't seal.

## What's here

```
config.json                 the product for the viewer (written by generator/build.py)
generator/build.py          builds v5 for every caliber: models/v5/ and config.json. The foam cartridge slider's
                            generator calls it too
generator/slider.py         the geometry (sleeve, drawer, sealing front, rails, latches, ribs, fit test, seal test cup,
                            foam drawer); set_caliber() sizes it
                            for a caliber (needs manifold3d, trimesh, numpy, matplotlib; reuses the cartridge inserts'
                            generator and the foam inserts' helpers)
models/v5/<caliber>/        the files above
prototype/                  design iterations (none right now; C1 and C2 are in the history)
viewer-meshes/              small copies of the STL files for the viewer (tools/viewer_meshes.py)
```

Rebuild: `python3 generator/build.py`, from this folder or anywhere; it refreshes the viewer's small copies. The slicer
estimates (`SLICED`, per nozzle and caliber) are filled in by hand after a change; `python3 tools/estimates.py` (repository root)
says which ones a change made out of date, and `tools/build_all.py` rebuilds every product in order. Earlier versions
(v1 and v2 in 9mm with a foam drawer, v3 without the bay) and prototype C1 are in the repository's history, last in
commit [`a538232`](https://github.com/luizschaly/gun-3d-accessories/tree/a538232/products/cartridge-slider); v4 (finger
notches, not sealed) and prototype C2 in [`0bf1bb3`](https://github.com/luizschaly/gun-3d-accessories/tree/0bf1bb3/products/cartridge-slider).

In the viewer: the caliber buttons pick the caliber, **1 box / Stack of 2 / 3** stacks them (**Side by side** puts them in a row instead), **Drawer open** pulls the
top drawer out, **Exploded** takes the top box apart (drawer, front, foam strip, cassette and lid pulled away from the
sleeve), **Rounds** fills it, **Print planner** counts boxes, time, PLA, the cassettes' PETG and silica for a
number of rounds (with the foam strip), and **▶ Animate** shows the silica cassette going in, the seal, opening,
shutting, stacking and a box sliding on beside another along the side joint.

Scope: storage and presentation only. The drawer holds rounds standing in their holes; nothing here feeds, loads or
retains ammunition for use.

Viewer addresses: `#cartridge-slider/v5/<caliber>/insert/<boxes>/<flags>` (flags: `shut`, `exploded`, `row`, `r<rounds>`, `plan`).
