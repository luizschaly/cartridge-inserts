# C1: sleeve and drawer, five ways (9mm Luger)

A 50-round 9mm box: a drawer with our hexagonal holes slides into a sleeve. Five ways to build it, each with a short
fit test to print first. Open them in the viewer: **Cartridge slider → Prototypes → C1**.

Built by [`../../generator/build_c1.py`](../../generator/build_c1.py); `checks.json` holds the geometry checks.

## Common to all five

| | |
|---|---|
| Holds | 50 rounds of 9mm Luger, case head down, 10 staggered rows of 5 |
| Holes | the cartridge inserts v8 9mm hole: hexagon 10.96 across flats (1.0 mm over the 9.96 rim), 13.36 deep (45 % of the 29.69 round), flats facing the sides, 0.6 mm top chamfer, 7.96 round opening in the 1.6 mm floor |
| Pitch | 12.685 across, 11.031 between rows (v8 9mm), 1.72 mm walls between holes |
| Drawer | 75.6 × 115.5 × 15.0 mm, front plate 80.2 × 34.5 × 4 mm with **9MM** standing in a recessed panel; prints flat |
| Sleeve | 80.2 × 118.0 × 36.5 mm (A: 115.5 long, open both ends), 2 mm walls, 2 mm chamfered edges; prints standing on its closed end |
| Fit | 0.3 mm per side drawer to sleeve; the rounds' tips 1.21 mm under the roof |
| Identity | hexagonal holes, faceted finger notches (30 × 10) through both sides at the open end, 0.8 mm flutes on the upper half of the sides, **9MM LUGER** standing in a recessed panel on the roof, DejaVu Sans Mono Bold, 9mm blue drawer |

The rounds stand fully inside the shut box, so a box lies flat and stacks.

## The five

| | How it works | Holds shut | Box (mm) | Print (slicer) | Fit test |
|---|---|---|---|---|---|
| **A Matchbox** | Sleeve open at both ends; push the drawer out from the back | friction only | 80.2 × 119.5 × 36.5 | 12h48, 124 g | 1h38, 16 g |
| **B Click drawer** | Two 1.6 × 26 mm arms in the drawer's sides; a 0.6 mm bump on each drops into a dimple in the sleeve wall when shut | the two bumps | 80.2 × 122.0 × 36.5 | 13h28, 134 g | 2h51, 26 g |
| **C Stop drawer** | A hook on an arm in each side runs in a groove in the sleeve wall; the grooves end 82 mm out (7 of 10 rows out). Press both hooks through the side windows to take the drawer out | friction only | 80.2 × 122.0 × 36.5 | 13h11, 130 g | 2h16, 21 g |
| **D Locking stack** | B, plus two 1 mm ribs on the roof and two grooves underneath (0.3 mm clearance, stopped at both ends): stacked boxes stay in line | the two bumps | 80.2 × 122.0 × 38.3 (with ribs) | 14h41, 143 g | 2h59, 30 g |
| **E Foam drawer** | B, plus a 6.35 mm closed-cell foam pad in a 6.45 mm recess over the holes (holes Ø8.94, 0.90 × the 9.93 case base, as in the foam inserts v1); SVG cut sheet with a fit strip | the two bumps | 80.2 × 122.0 × 36.5 | 11h49, 119 g + foam | 2h39, 24 g |

Print times and grams: PrusaSlicer 2.7.2, 0.4 mm nozzle, 0.2 mm layers, 3 perimeters, 15 % gyroid, PLA; sleeve and
drawer together.

**Chosen: D**, released as the cartridge slider v1 (`../../models/v1/`), with a second drawer: D's drawer with E's foam
pad recess. It clicks shut, and boxes stacked on a shelf or in a bag stay in line; it costs about 1h15 and 9 g
more than B. Choose B if the boxes only ever sit flat on a shelf.

## Checks (in CAD, every build)

- Sleeve and drawer each one solid; every part fits a 180 × 180 mm bed (the sleeve stands 118 mm tall).
- Shut: sleeve and drawer don't overlap (bumps and hooks sit free in their dimples and grooves).
- The rounds clear the roof (1.21 mm).
- B, D, E: the bumps stand 0.3 mm into the sleeve wall while sliding (the arms flex that much), 0 when shut.
- C: at the stop the hooks touch the groove ends; 0.5 mm further they overlap them (9.6 mm³), so the drawer stops.
- D: a box stacked on another doesn't overlap it (ribs in grooves).
- E: the pad (without holes) clears the drawer; thinnest foam between holes 1.2 mm.

## Facts and assumptions

- **From our models:** hole size, depth and pitch (v8), the round's rim diameter and length (v8 config), the case base
  diameter for the foam pad (foam inserts v1 config).
- **Assumptions** (to settle with the fit tests): 0.3 mm sliding clearance, 2 mm walls, 1.2 mm head room, the arm size,
  the 0.6 mm bump and dimple, the 1.0 mm hook and 0.9 mm groove, the 82 mm stop, the rib size.
- **Not known:** anything about the reference model beyond its cover photo (a drawer sliding out of one end of a
  sleeve, a 9MM panel on the drawer front, recessed panels on top, a side finger cutout). Its sizes, capacity, licence
  and print settings were not read, and nothing here is copied from it.

## Files (each model folder)

- `9mm-luger_c1<x>_sleeve.stl`: in its print pose, standing on the closed end (the viewer lays it down).
- `9mm-luger_c1<x>_drawer.stl`: flat, as it prints.
- `9mm-luger_c1<x>_coupon-sleeve.stl` (standing, use a brim) and `9mm-luger_c1<x>_coupon-drawer.stl`: the fit test.
  Slide the drawer piece into the sleeve piece from the notched end.
- E: `9mm-luger_c1e_foam-pad.stl` (to see it) and `9mm-luger_c1e_foam-pad_6.35mm.svg` (to cut it, with a fit strip).
- `../_shared/9mm-luger_rounds.stl`: stand-in rounds for the views.

Views: **Shut**, **Drawer open**, **Stack of 3**, **Fit test**.

## Animations (▶ Animate, or the view menu)

- **Opening and shutting** (A, B, D, E): A is pushed out from the back and pulled by the plate; B, D and E show the
  bumps riding out of the dimples and clicking back in, with the sleeve see-through.
- **Opening, the stop, taking it out** (C): the hooks meet the groove ends 82 mm out; pressing them through the
  windows releases the drawer; putting it back, the ramps flex the arms in and the hooks snap into the grooves.
- **Stacking** (D): a second box comes down, its grooves over the ribs.
- **The foam pad** (E): the pad drops into the drawer, then the rounds.
- **Fit test** (all): how to use the two test pieces.

The glowing parts are copies of the latch areas in each model's `_assembly/` folder (`*_drawer-latch.stl`,
`*_sleeve-latch.stl`, D's `*_ribs.stl` and `*_grooves.stl`).
