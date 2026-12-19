# C2: sealed slider (9mm Luger)

**Status:** in progress, nothing printed; revision 2. **Based on:** cartridge slider v4, 9mm Luger.
**Built by:** [`../../generator/build_c2.py`](../../generator/build_c2.py); geometry checks in [`checks.json`](checks.json).

Revision 1 closed the box with a separate cap; revision 2 locks the seal onto the drawer, so the box opens and shuts
like v4: pull the front, the drawer comes with it. Revision 1 is in the repository's history:
[`d56580d`](https://github.com/luizschaly/gun-3d-accessories/tree/d56580d/products/cartridge-slider/prototype/c2).

## Why

The v4 slider is not closed: the drawer's front plate sits over the sleeve's open end with 0.3 mm clearance round the
drawer, and the finger notches are holes through both side walls. Air moves in and out freely, so its silica cassette
dries the room's air, not the box's. C2 closes the box.

The seal can't be printed as part of the drawer: the drawer prints flat, so a seal channel or lips round its plate
would have to cross the plate's bottom edge, on the bed. So the seal is on a **sealing front**, printed face down,
that clicks onto the drawer's plate once and stays there.

## What changes from v4

| Part | v4 | C2 |
|---|---|---|
| Sleeve | finger notches through both sides | no notches; 14 mm longer at the open end (the mouth), 0.8 mm lead-in |
| Drawer | front plate the size of the sleeve's end, caliber on it | plate fills the opening (0.3 mm all round), two slots through it, a pocket behind each |
| Sealing front | — | face like the sleeve's end with two grip ears and 9MM engraved; skirt 9.75 mm into the mouth, 0.4 mm per side; two hooks |
| Box | 80.2 × 130.5 × 38.3 mm | 88.2 × 142.9 × 38.3 mm with the ears (80.2 wide without); stacks 37.3 mm apart, as v4 |
| Silica | cassette in a bay at the closed end | the same cassette and bay (v4's files) |

## How the front locks onto the drawer

Two hooks (1.6 × 8 mm arms, about 14.6 mm long) run from the back of the front's face through two slots in the drawer's
plate. Each has a 0.8 mm barb on its outer side with a square face. Push the front onto the drawer once, out of the
sleeve: the arms flex 0.8 mm inwards going through the slots and click, and the barbs catch on the plate's back, 0.55 mm
each at worst. Pulled, the barbs hold; pushed, the front's skirt stops on the plate. It has 0.5 mm of play along the box
and 0.25 mm across, so it lines up in the mouth by itself.

The hooks sit between the front row's first two holes and its last two, where the drawer is solid behind the plate.
Behind each slot a pocket open at the top holds the barb; to take the front off, press the two barbs in from above with a
small screwdriver and pull.

Flexing 0.8 mm puts about 0.9 % strain at an arm's root (a cantilever estimate), within what PLA and PETG take; how
many times it can come off and go back on is untested.

## The two fronts

| | A · Foam-sealed front (recommended) | B · TPU-sealed front |
|---|---|---|
| Front | PLA or PETG, 1h00, 12.2 g | TPU 95A, about 12.9 g; slow (TPU speeds) |
| Seal | 6 × 3 mm self-adhesive closed-cell foam strip (EPDM or neoprene sponge weatherstrip), about 21 cm, in a 1.7 mm channel | two wiper lips, 45° flanks, 1.6 mm at the base |
| Squeeze | 0.9 mm proud of the walls: 30 % of the strip | 0.4 mm into the walls |
| Hooks | PLA or PETG | TPU: they bend easily, so they hold less firmly |
| To buy | the foam strip | nothing |
| Weak point | the strip turns four square corners and its ends butt together | a 0.4 mm interference leaves little room for print variation |

A is recommended to try first: it prints in the box's own material, its hooks are stiff, and 0.9 mm of foam takes up
more print variation than 0.4 mm of TPU. The strip size is an assumption (a common weatherstrip size), not a tested
choice: the channel is `FOAM` and `CHAN_D` in the generator.

Fit the strip: start and end it at the middle of the bottom, press it into the channel all round, and butt its ends.

## Use

Pull the front by its two grip ears: the drawer comes out with it, clicking out of its dimples as v4's does. Push it
back by the front until the face meets the sleeve and the drawer clicks. The silica cassette goes in and out as in v4,
with the drawer out.

## Print

| File | | Time, PLA |
|---|---|---|
| `_shared/9mm-luger_c2_sleeve.stl` | sleeve, standing on its closed end | 8h54, 90.8 g (v4: 7h58, 81.2 g) |
| `_shared/9mm-luger_c2_drawer.stl` | drawer, flat | 6h53, 65.7 g |
| `9mm-luger/a-foam-sealed-front/9mm-luger_c2a_front.stl` | front A, face down, hooks up | 1h00, 12.2 g |
| `9mm-luger/b-tpu-sealed-front/9mm-luger_c2b_front.stl` | front B, face down, TPU 95A | 12.9 g (time not estimated) |
| `_shared/9mm-luger_c2_seal-test-cup.stl` | seal test cup, standing on its closed end, with a brim | 2h41, 31.8 g |

PrusaSlicer 2.7.2 estimates: 0.4 mm nozzle, 0.2 mm layers, 3 perimeters, 15 % gyroid; not timed prints. TPU grams at
an assumed 1.21 g/cm³ (check your filament's datasheet). The silica cassette and its lid are v4's
(`models/v4/9mm-luger/`), in PETG. PrusaSlicer flags the fronts' stability (the hooks stand 15.5 mm tall on the face):
print them a little slower.

For a tighter box, print the sleeve with enough perimeters that its 2 mm walls come out solid (about 4 at 0.45 mm
lines; check the slicer preview), and prefer PETG. Thin FDM walls with infill let some moisture through; how much is
untested.

**Try the seal first.** The seal test cup is the sleeve's mouth on a short closed box. Print it and a front, check the
front goes in and comes out by its ears without too much force, then put indicator silica (beads or a card) inside,
close it with the front, and leave it beside an open dish of the same silica: the one in the cup should change colour
much later.

## Checks (`checks.json`)

All in CAD, at the 9mm Luger sizes:

- the fronts clear the sleeve, the shut drawer and the silica cassette (0 mm³ overlap); the drawer still clears the
  sleeve shut;
- the lock: the hooks, flexed 0.8 mm, pass through the slots; pulled 0.6 mm forward, the barbs press on the plate's back;
  pushed, the skirt stops on the plate's front; the pockets keep at least 0.8 mm of wall to the holes;
- the seal fills the whole perimeter: a thin slice through the foam strip (A) or each wiper's tip (B), across the ring
  between the skirt's inner wall and 0.9 mm (A) or 0.4 mm (B) beyond the sleeve's walls, has no gap;
- the drawer with its front (bumps left off: they flex) and the silica cassette come out through the mouth without
  touching it;
- boxes stack with their fronts on; the front's bottom is level with the drawer's, so the drawer sits flat on a table.

## Limitations

- Nothing has been printed. The skirt clearance, the strip size and squeeze, the wiper interference, the hooks' grip
  and the force to pull the drawer open are assumptions.
- The opening's corners stay square: the drawer and the silica cassette fill them. A foam strip can pucker at square
  corners, and its butted ends are a likely leak path.
- No finger notches: the drawer comes out by the front's grip ears.
- B needs a printer that handles flexible filament, and its TPU hooks hold less firmly.
- Only 9mm Luger.
