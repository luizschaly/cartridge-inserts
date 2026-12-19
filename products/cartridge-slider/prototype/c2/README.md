# C2: sealed slider (9mm Luger)

**Status:** in progress, nothing printed. **Based on:** cartridge slider v4, 9mm Luger.
**Built by:** [`../../generator/build_c2.py`](../../generator/build_c2.py); geometry checks in [`checks.json`](checks.json).

## Why

The v4 slider is not closed: the drawer's front plate sits over the sleeve's open end with 0.3 mm clearance round the
drawer, and the finger notches are holes through both side walls. Air moves in and out freely, so its silica cassette
dries the room's air, not the box's. C2 closes the box.

The drawer itself can't carry the seal: it prints flat, so its front plate starts at the sleeve's floor and can't cover
the floor's end face, and every seal on the drawer has a gap along the bottom edge. A separate cap prints face down and
can seal all the way round.

## What changes from v4

| Part | v4 | C2 |
|---|---|---|
| Sleeve | finger notches through both sides | no notches; 14 mm longer at the open end (the mouth), 0.8 mm lead-in |
| Drawer | front plate the size of the sleeve's end | plate fills the opening (0.3 mm all round), 3 mm pull fin in front |
| Cap | — | face like the sleeve's end, 2 grip ears, 9MM engraved; skirt 9.4 mm into the mouth, 0.4 mm per side |
| Box | 80.2 × 130.5 × 38.3 mm | 88.2 × 142.9 × 38.3 mm with the ears (80.2 wide without); stacks 37.3 mm apart, as v4 |
| Silica | cassette in a bay at the closed end | the same cassette and bay (v4's files) |

## The two caps

| | A · Foam seal cap (recommended) | B · TPU wiper cap |
|---|---|---|
| Cap | PLA or PETG, 0h55, 11.9 g | TPU 95A, about 12.7 g; slow (TPU speeds) |
| Seal | 6 × 3 mm self-adhesive closed-cell foam strip (EPDM or neoprene sponge weatherstrip), about 21 cm, in a 1.7 mm channel | two wiper lips, 45° flanks, 1.6 mm at the base |
| Squeeze | 0.9 mm proud of the walls: 30 % of the strip | 0.4 mm into the walls |
| To buy | the foam strip | nothing |
| Weak point | the strip turns four square corners and its ends butt together | a 0.4 mm interference leaves little room for print variation |

A is recommended to try first: it prints in the box's own material, and 0.9 mm of foam takes up more print variation
than 0.4 mm of TPU. The strip size is an assumption (a common weatherstrip size), not a tested choice: the channel is
`FOAM` and `CHAN_D` in the generator.

Fit the strip: start and end it at the middle of the bottom, press it into the channel all round, and butt its ends.

## Use

Pull the cap off by its two grip ears. Pinch the pull fin and pull the drawer: it clicks out as v4's does. Push the
drawer in until it clicks, then push the cap in until its face meets the sleeve. The silica cassette goes in and out
as in v4, with the drawer out.

## Print

| File | | Time, PLA |
|---|---|---|
| `_shared/9mm-luger_c2_sleeve.stl` | sleeve, standing on its closed end | 8h54, 90.8 g (v4: 7h58, 81.2 g) |
| `_shared/9mm-luger_c2_drawer.stl` | drawer, flat | 6h52, 65.9 g |
| `9mm-luger/a-foam-seal-cap/9mm-luger_c2a_cap.stl` | cap A, face down | 0h55, 11.9 g |
| `9mm-luger/b-tpu-wiper-cap/9mm-luger_c2b_cap.stl` | cap B, face down, TPU 95A | 12.7 g (time not estimated) |
| `_shared/9mm-luger_c2_seal-test-cup.stl` | seal test cup, standing on its closed end, with a brim | 2h41, 31.8 g |

PrusaSlicer 2.7.2 estimates: 0.4 mm nozzle, 0.2 mm layers, 3 perimeters, 15 % gyroid; not timed prints. TPU grams at
an assumed 1.21 g/cm³ (check your filament's datasheet). The silica cassette and its lid are v4's
(`models/v4/9mm-luger/`), in PETG.

For a tighter box, print the sleeve with enough perimeters that its 2 mm walls come out solid (about 4 at 0.45 mm
lines; check the slicer preview), and prefer PETG. Thin FDM walls with infill let some moisture through; how much is
untested.

**Try the seal first.** The seal test cup is the sleeve's mouth on a short closed box (26 mm deep behind the drawer's
plate position). Print it and a cap, check the cap goes in and comes out by its ears without too much force, then put
indicator silica (beads or a card) inside, cap it, and leave it beside an open dish of the same silica: the one in the
cup should change colour much later.

## Checks (`checks.json`)

All in CAD, at the 9mm Luger sizes:

- the caps clear the sleeve, the shut drawer and the silica cassette (0 mm³ overlap); the drawer still clears the sleeve
  shut;
- the seal fills the whole perimeter: a thin slice through the foam strip (A) or each wiper's tip (B), across the ring
  between the skirt's inner wall and 0.9 mm (A) or 0.4 mm (B) beyond the sleeve's walls, has no gap;
- the drawer (bumps left off: they flex) and the silica cassette come out through the mouth without touching it;
- capped boxes stack (0 mm³ overlap), and cap A fits the seal test cup.

## Limitations

- Nothing has been printed. The skirt clearance, the strip size and squeeze, the wiper interference and the force to
  pull a cap off are assumptions.
- The opening's corners stay square: the drawer and the silica cassette fill them. A foam strip can pucker at square
  corners, and its butted ends are a likely leak path.
- The cap holds by the seal's grip only (no latch), and it is a separate part to put down while the drawer is open.
- No finger notches: the drawer comes out by its pull fin.
- B needs a printer that handles flexible filament.
- Only 9mm Luger.
