# S1: split trays, one half printed twice

The foam v1 9mm tray is 250 mm long, too long for a 180 × 180 mm bed. S1 cuts it across the middle (y = 125 mm).
Both halves are **the same part**: print the half twice, turn the second copy 180° about the vertical axis and join
them. Each half carries its own joint features and the sockets for the other copy's, so they always match.

**Outcome: D, slide-lock hooks, was chosen.** Every caliber of the foam inserts v1 and the cartridge inserts v8 now
also comes split this way: tick **Split in half** in the viewer. The release version is built by
[`products/cartridge-inserts/generator/split.py`](../../../cartridge-inserts/generator/split.py) and differs from S1-D
in one detail: the caliber name stays in the centre pocket, small, once on each side of the joint. This folder stays
as it was, for comparison.

Five ways to join them. All are joints between the two tray halves only; the rounds still sit in the foam pads as in v1.

| | Concept | Join by | Holds | Comes apart | Each half (slicer) | Coupon |
|---|---|---|---|---|---|---|
| **A** | Jigsaw knobs | lowering one half onto the other | sideways and apart; **not** against lifting (press fit only) | pull up | 6h14, 50.7 g | 57 min |
| **B** | Latch arms | pushing end to end, two clicks | every direction | push each hook in from underneath | 6h03, 49.7 g | 44 min |
| **C** | Detent fingers | pushing end to end, bumps click | sideways and lifting by fingers and ribs; apart by bumps only | pull apart | 6h07, 50.4 g | 46 min |
| **D** | Slide-lock hooks | pushing together 13 mm out of line, then sliding into line | every direction once slid home | slide back past the click | 5h58, 49.2 g | 38 min |
| **E** | Arrow pegs | pushing end to end, two snaps | every direction, firmest | hard: squeeze both prongs of each peg from underneath | 6h03, 49.7 g | 45 min |

The v1 tray in one piece: 11h56 and 95.8 g on the same settings (PrusaSlicer 2.7.2, 0.4 mm nozzle, 0.2 mm layers,
3 perimeters, 15 % gyroid, PLA). Two halves take about the same time and 4–6 g more, because the joint is solid.

Before testing, B was the first pick; D was chosen instead. B holds in every direction and comes apart again without
tools beyond a small screwdriver; C has no thin parts but only small bumps stop it sliding apart. A is the simplest
but relies on the box to keep the halves down. D needs room to slide 13 mm. E is for a tray you never split again.

## How the halves are made

`generator/build_s1.py` starts from the v1 tray with solid material within 9 mm of the joint (no core pockets there).
In each height band the front half owns a plan region: everything in front of the joint, plus its features, less the
room the other copy's features need. Turned 180°, that region gives the other half exactly.

- **Clearance:** both halves shrink by half of 0.15 mm, so sliding faces have 0.15 mm between them, sideways and in
  height. An assumption for a 0.4 mm nozzle: if the coupons are tight, raise `CLR` and rebuild.
- **Designed interference:** A's knob heads are 0.10 mm bigger than their sockets all round (the slit lets them
  squeeze). B's hooks (0.7 mm), C's and D's bumps (0.3 mm) and E's barbs (0.4 mm) pass a narrower spot and spring back;
  at rest they don't overlap the other half. The build checks that: A 88.9 mm³ of press fit, B–E none.
- **Roofed over:** B, D and E keep their latches, hooks and pegs in the bottom 7 mm; above that the other half is
  solid, so the halves can't lift apart. Their pockets are open underneath (that is how B and E are released).
- **Printing:** every face is vertical or flat, so nothing needs supports. The pocket roofs are short bridges (D's
  tunnel the longest, about 17 mm). Use elephant-foot compensation, or the first layer can make A, C and D tight.
- **Checks in the build:** each half is one piece and fits 180 × 180 mm; the two copies overlap only by the designed
  press fit; the assembled tray passes the v8 stacking check (two layers with stand-in rounds and cassettes, no
  clashes); the cassette pin holes on the joint line (x = 15 and 70 mm) are intact; the foam pads still fit.

## What's left out or limited

- The caliber name in the centre pocket floor would be cut in half, so it is left out; the name on both end faces stays.
  The cassette hides that pocket anyway.
- Only the 9mm layout is the same turned 180°. The .357 Magnum tray (40 + 35 rounds) is not, so it can't be one part
  printed twice; the other calibers need checking one by one.
- Nothing has been printed: clearances, bump sizes and how often B, C and D can be taken apart are untested.

## Files (per concept folder)

```
9mm-luger_s1<x>_half.stl            the half: print 2
9mm-luger_s1<x>_joint-coupon.stl    the 20 mm round the joint: print 2 first, to test the fit
_assembly/                          the second copy, already turned, and the joint areas that glow in the
                                    animations: for the viewer only
model.json, renders/                viewer data and pictures
```

Animations (▶ Animate, or the view menu): **Joining the halves** (the second copy turned, brought in the way the
joint needs, the joint glowing; then the pads, rounds, cassettes and lids) and **Joint test** (the same with the
coupons).

The foam pads are v1's (`models/v1/9mm-luger/`), one per half.
