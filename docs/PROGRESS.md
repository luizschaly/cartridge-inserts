# Progress log

## 2026-12-17: v3.2, minimum material

Every insert is **20–32 % lighter**. The things that matter are unchanged: capacity, hole fit and depth, outer size, outer 2 mm skin, labels, texture and stacking. v3.1 sources and specs are archived in `archive/v3.1/`.

Measured first: in v3.1, the tube walls standing full height around every hole were 58–77 % of the plastic. The deck was 20–28 % and the hole floors 15–20 %. Changes:

- **Tube windows** (`core_windows`). Each hole tube is cut away on its four diagonals, between a **2 mm cup** above the floor and a **1.5 mm collar** under the deck. The arcs where neighbouring tubes meet stay as four full-height columns per hole, tying the deck to the floor. A round is still guided by the deck, the collar and the cup.
  - A clean-up step removes leftovers narrower than about 1.1 mm, so columns end blunt instead of in printable spikes.
  - Windows never touch the outer skin, the notch walls or the post sockets.
- **Ledge floors** (`floor_rim_overlap` 1.0). The rim rests on a 1 mm ledge and the middle of each hole floor is open: Ø7.96 on 9mm/.38 TPC, 10.19 on .45, 5.06 on .22 LR and 10.01 on .308. Even with the round pushed to one side, at least 0.5 mm of rim stays on the ledge. The post sockets keep their 3.5 mm peg holes.
- **Deck** 2.0 → **1.6 mm** (8 layers at 0.2). It is 1.3 mm under the dimples and still thicker under the engraved ID band.

| Id | v3.1 standard / ridged | v3.2 standard / ridged | Saving |
|---|---|---|---|
| `9mm-luger` | 139 / 139 g | 102 / 102 g | −27 % |
| `45-acp` | 148 / 150 g | 103 / 105 g | −31 % |
| `38-tpc` | 136 / 136 g | 100 / 100 g | −26 % |
| `22-lr` | 138 / 137 g | 111 / 110 g | −20 % |
| `308-win` | 259 / 263 g | 176 / 179 g | −32 % |

That is about **200 g of filament saved** across one of each standard insert.

**Validation.**
- Hole tubes must now be fully solid in the cup and collar.
- At mid-height, every hole must keep its four columns; the worst single hole is reported.
- The skins, notch walls, post sockets and stacking checks are unchanged.

All 10 inserts PASS and are watertight. The 100 × 300 example was rebuilt and passes.

**Printing.** Window tops are short curved bridges (about 5–9 mm) inside the tube walls. The deck bridges over the pockets are unchanged (≤ 11 mm). No supports are needed.

**Not changed, but the next biggest lever: hole depth.** Wall material scales with insert height. Holding rounds at 35 % of their length instead of 45 % would save roughly another 10–15 %; on .308 that is about 25 mm instead of 30. That changes how firmly rounds sit, so it is left as a setting (`hole_depth_ratio`, `hole_depth_max`) rather than applied. **Decision (2026-12-17): declined. The depth stays at 45 % of overall length (max 30 mm).**

## 2026-12-16: v3.1, dedicated corner post sockets

The stacking posts no longer use the four corner cartridge holes. v3 is archived in `archive/v3/`.

- **Sockets:** each insert has a **Ø6.0 post socket in every corner**, outside the cartridge grid (`post_hole_dia` in `standards.json`). A socket is as deep as the cartridge holes, with the 3.5 mm peg hole through its floor and a 1.2 mm cored tube around it, like a cartridge hole.
- **Posts:** now Ø5.7 and solid; a bore would be too thin to be worth it. They weigh 0.9–2.3 g each. Height and shoulder are unchanged, so the layer pitch is unchanged.
- **Capacity:** a stacked layer now holds its full count (it used to lose 4).
- **Placement:** the solver places the sockets and keeps them at least `wall_between_holes` from the nearest cartridge hole, and the build validates that wall. The ID band shrinks slightly on .45 ACP (22.5 → 19.0) to make room, so capacities are unchanged.

| Id | Socket centre (from corner) | Wall to nearest cartridge hole | Post OD × height |
|---|---|---|---|
| `9mm-luger` | 6.2, 5.6 | 4.67 | 5.7 × 32.9 |
| `45-acp` | 6.2, 5.6 | 2.92 | 5.7 × 35.6 |
| `38-tpc` | 6.2, 5.6 | 4.67 | 5.7 × 31.7 |
| `22-lr` | 6.2, 5.6 | 10.77 | 5.7 × 28.6 |
| `308-win` | 6.2, 5.6 | 12.49 | 5.7 × 74.3 |

All five calibers PASS, with zero stacking interference. The 100 × 300 example was rebuilt and passes. A test with R8 box corners also passes: the sockets move in to (7.1, 5.9) automatically.

**Note:** posts from v3 or earlier (Ø10.7–12.9) don't fit the new sockets. Reprint them from `models/<id>/<id>_stack-post.stl`.

## 2026-12-16: v3, audit fixes H1–H4 and a box-driven solver

Implements recommendations H1–H4 from `docs/DESIGN_AUDIT.md`. H5 (replace the dimple texture) was declined, so the texture stays as it was. v2.4 is archived in `archive/v2.4/`.

- **H1, top-visible ID band.** A smooth band across the middle, between the finger notches, now carries the caliber name and "N ROUNDS" (0.6 deep, 6.5 / 3.5 cap height). It is readable from above with the insert in its box. The pockets under the band stop 0.6 lower, so the deck stays 2.0 under the letters.
- **H2, square pitch and round capacities.** Holes are on a square grid in rows of five. Capacity is a multiple of the caliber's count step: 10, or 50 for .22 LR and 20 for .308. The wall between holes is 2.4 where it fits (2.16 on .45 ACP).
- **H3, box fit as inputs.** The box's outer size, wall, inside corner radius and inner height (optional) are now the first keys in `standards.json`. Insert corners went from R1.5 to R3.2, or the box's inside radius if larger.
- **H4, end walls under the labels.** The outer skin is inset by the label depth at both ends. The end skin behind the engraving is 2.0 again (it was 1.40).
- **Dynamic scaling.** The layout is solved from the box (`--box WxL`, `--set`, `--out`, see README). Fixed functional sizes never scale. Every build now validates every insert (skins, notch walls, hole tubes, watertight, envelope, stacking interference, box height) and exits non-zero on a FAIL.

| Id | Capacity (v2.4) | Grid | Pitch | Wall | Band | End margin | Mass standard / ridged |
|---|---|---|---|---|---|---|---|
| `9mm-luger` | 80 (86) | 5 × 16 | 13.36 | 2.40 | 23.0 | 9.0 | 138 / 138 g |
| `45-acp` | 70 (76) | 5 × 14 | 15.35 | 2.16 | 22.5 | 8.5 | 146 / 150 g |
| `38-tpc` | 80 (86) | 5 × 16 | 13.36 | 2.40 | 23.0 | 9.0 | 134 / 135 g |
| `22-lr` | 100 (136) | 5 × 20 | 10.46 | 2.40 | 24.5 | 10.5 | 139 / 138 g |
| `308-win` | 60 (76) | 5 × 12 | 15.40 | 2.39 | 32.7 | 18.7 | 257 / 261 g |

**Capacity trade-off.** Round counts cost holes, most of all on .22 LR (136 → 100). Per-caliber overrides get them back while keeping the counts round. `--set 22-lr.columns=7 --set 22-lr.count_step=10` gives 140; `--set 308-win.count_step=10` gives 70. Both pass validation.

**Scaling tests.**
- 100 × 300 box: 100 / 80 / 100 / 100 / 80, all PASS (`builds/box-100x300/`).
- 75 × 180 box with R5 corners: 40 / 32 / 40 / 50 / 32, all PASS. Two calibers are flagged as not a multiple of their count step.
- 60 × 120 box with a 20 mm inner height: the build correctly FAILs every caliber as "box too shallow".

All 10 inserts are watertight and pass validation, with zero stacking interference.

## 2026-12-16: v2.4, looser cartridge fit

- Hole clearance went from **+0.5 to +1.0 mm** over the SAAMI maximum rim diameter (0.5 mm all round). FDM holes usually print 0.1–0.3 mm small, so the old fit could end up nearly zero-clearance.
- The minimum wall between holes went from 2.4 to 2.0 mm (5 perimeters at a 0.4 mm nozzle), so every layout and capacity stays the same.
- The stacking posts (hole − 0.3), the coring tubes and the notch keep-outs follow the hole size automatically.

| Id | Hole Ø (was) | Min wall | Widest bridge | Insert mass, standard / ridged |
|---|---|---|---|---|
| `9mm-luger` | 10.96 (10.46) | 2.63 | 10.6 | 135 / 138 g |
| `45-acp` | 13.19 (12.69) | 2.06 | 10.6 | 145 / 148 g |
| `38-tpc` | 10.96 (10.46) | 2.63 | 10.6 | 131 / 134 g |
| `22-lr` | 8.06 (7.56) | 3.03 | 7.4 | 134 / 137 g |
| `308-win` | 13.01 (12.51) | 2.26 | 10.7 | 255 / 261 g |

All meshes are watertight, and the stacking re-check found zero interference.

## 2026-12-16: v2.3, cored undersides

The inserts are now hollowed from below. The top surface, holes, notches, ridges, labels and stacking are unchanged.

What stays solid:
- a **1.2 mm wall around every hole**, so each hole is its own tube down to the floor and keeps its push-out hole;
- a **2 mm outer skin** and **2 mm walls around both finger notches**;
- a **2 mm top deck** under the textured surface.

Everything else between them is pocketed from the bottom. Slivers narrower than 1.6 mm are filled back in, so no fragile thin walls are left. If any area were wider than 14 mm, the build would add 1.2 mm ribs, but none of the current layouts needs them.

**Printability:** the insert prints top-up as before. The pocket ceilings print as bridges, and the widest is 11.0 mm (7.7 mm on .22 LR), well inside what PLA and PETG bridge cleanly. No supports are needed.

| Id | Standard: solid → cored | Ridged: solid → cored |
|---|---|---|
| `9mm-luger` | 264 → **133 g** | 255 → **136 g** |
| `45-acp` | 244 → **147 g** | 235 → **150 g** |
| `38-tpc` | 255 → **130 g** | 247 → **133 g** |
| `22-lr` | 248 → **130 g** | 241 → **132 g** |
| `308-win` | 471 → **257 g** | 451 → **262 g** |

That's 36–49 % less plastic per insert (PLA, solid-volume basis), before infill savings, which are now smaller because most walls are thin perimeters. The stacking re-check against the cored inserts found zero interference for every caliber. Turn coring off with `"core_enabled": false` in `standards.json`.

## 2026-12-16: v2.2, stacking

**Method: loose stacking posts that use the holes the inserts already have.** The inserts themselves didn't change.

- A post drops into a **corner cartridge hole** and stands on the hole floor. The hole acts as its socket, so the post stays upright and rigid.
- Its flat top (the shoulder) sits **2 mm above the round tips** and carries the insert above.
- A **3.2 mm peg** on top keys into the **push-out hole** in the floor of the matching hole above. Every insert of a caliber shares the same hole layout, so layers align themselves and can't slide.
- The peg (1.2 mm) is shorter than the floor (1.6 mm), so the **hole above each post still holds a round**. Each stacked layer gives up only the 4 holes holding posts; the top layer gives up nothing.
- Posts are **hollow tubes** (1.6 mm wall, open bottom, closed top). Print them upright with no supports. 4 per stacked layer, reusable, caliber-specific (`<id>_stack-post.stl`).
- Checked by boolean intersection for every caliber: posts don't touch either insert, rounds don't touch the insert above, and pegs sit inside the push-out holes.

| Id | Post Ø × H | 4 posts (PLA) | Permanent 2 mm riser wall instead | Insert, solid | Layer pitch | Stack H, 2 / 3 layers |
|---|---|---|---|---|---|---|
| `9mm-luger` | 10.16 × 32.89 | 7.1 g | 30 g | 264 g | 33.29 | 64.58 / 97.87 |
| `45-acp` | 12.39 × 35.59 | 9.9 g | 33 g | 244 g | 35.99 | 69.98 / 105.97 |
| `38-tpc` | 10.16 × 31.74 | 6.9 g | 29 g | 255 g | 32.14 | 62.28 / 94.42 |
| `22-lr` | 7.26 × 28.6 | 4.0 g | 26 g | 248 g | 29.0 | 56.0 / 85.0 |
| `308-win` | 12.21 × 74.32 | 20.0 g | 71 g | 471 g | 74.72 | 147.44 / 222.16 |

Masses use PLA at 1.24 g/cm³ and solid volume; real prints with ~15 % infill weigh less, mostly for the inserts. The riser-wall column is the obvious integrated alternative, a wall around each insert's rim tall enough to clear the rounds. The posts use about 3–6× less material than that wall, add nothing to an insert that isn't stacked, and the insert stays 85 × 250 mm, so it still fits the target box. To stack inside the box, its interior height must be at least the stack height in the last column.

## 2026-12-16: v2.1, inserts only, finger notches moved to inserts

- **Box models removed.** The 90 × 255 mm box is now only a sizing target: the inserts are dimensioned to drop into it, and the box itself isn't modeled.
- **Finger notches moved onto the inserts**: 22 mm wide, 10 mm deep rounded U-pockets at mid-length on both long sides, open at the top, with a 3 mm floor left at the bottom. Fingers reach down beside the insert to lift it out of the box.
- To keep at least 1.6 mm of wall around each notch, the 4 holes next to the notches are left out on every caliber.
- On the ridged variant, the ridges stop 4 mm short of each notch, so each long side carries two ridges in two segments.

### Fit to the target box (not modeled)

| | W × L (mm) |
|---|---|
| Target outer box | 90.0 × 255.0 |
| Assumed box wall | 2.0 → interior 86.0 × 251.0 |
| Clearance | 0.5 per side |
| **Insert envelope (both variants)** | **85.0 × 250.0** |

| Id | Cartridge | Holes | Insert H | Hole Ø × depth | Min wall | Exposed above insert | Box interior height needed |
|---|---|---|---|---|---|---|---|
| `9mm-luger` | 9mm Luger | 5×18 − 4 = **86** | 14.96 | 10.46 × 13.36 | 3.16 | 16.33 | 31.29 |
| `45-acp` | .45 ACP | 5×16 − 4 = **76** | 16.18 | 12.69 × 14.58 | 2.6 | 17.81 | 33.99 |
| `38-tpc` | .38 TPC (Taurus) | 5×18 − 4 = **86** | 14.44 | 10.46 × 12.84 | 3.16 | 15.7 | 30.14 |
| `22-lr` | .22 Long Rifle | 7×20 − 4 = **136** | 13.03 | 7.56 × 11.43 | 3.61 | 13.97 | 27.0 |
| `308-win` | .308 Winchester | 5×16 − 4 = **76** | 31.6 | 12.51 × 30.0 | 2.79 | 41.12 | 72.72 |

If the real box's walls aren't 2 mm thick, change `box_wall` in `standards.json` and rebuild; the insert size follows automatically.

All 10 meshes are watertight.

## 2026-12-16: v2: packaging system and grip variant (superseded by v2.1)

v1 is preserved in `archive/v1/`. This revision covers 5 calibers × 2 insert variants (10 inserts), plus one outer box (base and lid) per caliber.

### Outer box vs. insert dimensions (identical footprint for every caliber)

| | W × L (mm) | How it's derived |
|---|---|---|
| **Outer box, outside** | **90.0 × 255.0** | brief |
| Box wall / floor | 2.0 / 2.0 | |
| Box interior | 86.0 × 251.0 | outer − 2 × wall |
| Insert clearance | 0.5 per side | slip fit for FDM |
| **Insert envelope** | **85.0 × 250.0** | interior − 2 × clearance |
| Standard insert body | 85.0 wide | fills the envelope |
| Ridged insert body | 82.6 wide + 1.2 ridges per side | ridge tips land on the same 85.0 envelope |

Heights vary by caliber, because they follow cartridge length:

| Id | Cartridge | Grid | Insert H | Hole Ø × depth | Min wall | Exposed above insert | Box base / closed H |
|---|---|---|---|---|---|---|---|
| `9mm-luger` | 9mm Luger | 5×18 = 90 | 14.96 | 10.46 × 13.36 | 3.16 | 16.33 | 38.29 / 40.29 |
| `45-acp` | .45 ACP | 5×16 = 80 | 16.18 | 12.69 × 14.58 | 2.6 | 17.81 | 40.99 / 42.99 |
| `38-tpc` | .38 TPC (Taurus) | 5×18 = 90 | 14.44 | 10.46 × 12.84 | 3.16 | 15.7 | 37.14 / 39.14 |
| `22-lr` | .22 Long Rifle | 7×20 = 140 | 13.03 | 7.56 × 11.43 | 3.61 | 13.97 | 34.0 / 36.0 |
| `308-win` | .308 Winchester | 5×16 = 80 | 31.6 | 12.51 × 30.0 | 2.79 | 41.12 | 79.72 / 81.72 |

All 20 meshes are watertight (checked per build in `<id>_spec.json` → `mesh_checks`).

### Requested changes and how each was applied
1. **Texture**: a regular hex grid of 0.3 mm hexagonal-pyramid dimples at 1.6 mm pitch on the top deck, kept clear of the holes and inside a 2.5 mm smooth border band.
2. **Caliber ID**: moved off the top. It's now engraved on both short end faces of each insert, and on both short ends of the outer box, spine-style, so it stays readable when boxes stand side by side.
3. **Accessibility**: previews show generic placeholder tokens (render-only, never in the STLs) so you can see how far the contents stand above the insert. Hole geometry is unchanged from v1.
4. **Grip variant**: two half-embedded capsule ridges per long side, at 36 % and 70 % of the insert height, ending 18 mm from each end. The variant uses the same envelope, hole layout, label and texture as the standard insert.
5. **Outer box**: 90 × 255 mm on every caliber. The insert size comes from wall and clearance (table above), not the other way round.

### Changes I made on my own judgment (beyond the brief)
- **One shared footprint**: every insert is 85 × 250, so the trays are interchangeable between boxes. Capacity changed as a result (v1 sizes: 50/50/50/100/20).
- **Even hole spread**: holes are spaced evenly across the whole field, and both variants use the same layout.
- **Edge treatment**: 1.0 mm top chamfer and 0.4 mm bottom chamfer on the insert (the bottom one also offsets elephant's foot). 0.6 mm chamfers on the box.
- **Finger notches**: 32 mm U-notches in the middle of both long box walls, so the insert can be pinched out at the ridges.
- **Lid**: drop-in locating lip, with the caliber in large type and the capacity in small type.
- **Colors**: graphite box with a caliber-colored insert, a hierarchy that also shows in print.

### Open items
- **.38 TPC dimensions are provisional**: rim 9.96 mm and OAL 28.54 mm, derived from the 9mm Luger parent case with an 18 mm case. Wikipedia isn't reachable from this environment. Confirm against Taurus or CBC data before printing.
- The end-face labels are shallow (0.6 mm), so a filament swap at the label height would add contrast (see suggestions).
- Do a test print of the insert-in-box fit (0.5 mm clearance per side).

## 2026-12-16: v1 (archived)
Five standalone trays with labels on top, in retail box counts. See `archive/v1/`.
