# Cartridge inserts

**[Open the 3D viewer →](https://luizschaly.github.io/cartridge-inserts/viewer.html)** (always shows the latest models on `main`)

3D-printable storage trays for **9mm Luger, .45 ACP, .38 TPC, .357 Magnum, .22 LR and .308 Winchester**. They're sized to drop into a 90 × 255 mm outer box (the box isn't modeled).

## v5: P2 Forge (current default)

P2 Forge was picked from the five .308 prototypes and is now built for every caliber. Its look is the same on all six:

- 7 mm chamfered corners and a faceted finger notch (30 mm wide, 10 deep) on both long sides
- fluted grip panels on the sides and a diamond-knurl top
- **hexagonal cartridge holes**, as wide across the flats as the old round holes (1.0 mm over the rim), in staggered rows across the width
- the cartridges in two blocks, with the caliber name on a recessed plate in the band between the finger notches (raised lettering), and caliber and count on both end faces
- countersunk **hex stacking sockets** in all four corners, with hex posts

Capacities come in multiples of 50. .22 LR holds 150 per tray and has a 50-round tray (100 = 2 × 50, 200 = 150 + 50). 9mm and .38 TPC hold 100 per tray and also have a 50-round tray, so 150 = 100 + 50. .357 Magnum holds 100 per tray (200 = 2 trays). .45 ACP and .308 hold 50 per tray and reach 100 / 150 / 200 by stacking 2 / 3 / 4 trays.

| Caliber | Rounds per tray | Layout | Min. wall | Insert (mm) | Mass, PLA | Post | Box inner height for 100 / 150 / 200 rounds |
|---|---|---|---|---|---|---|---|
| 9mm Luger | 100 (+ 50 tray) | two blocks of 50, rows 6-5 | 1.7 | 85 × 250 × 14.96 | 126 g (50 tray: 119 g) | hex AF 7 | 33.3 / 66.6 / 66.6 |
| .45 ACP | 50 | two blocks of 25, rows 4-3 | 2.4 | 85 × 250 × 16.18 | 119 g | hex AF 7 | 72.0 / 108.0 / 144.0 |
| .38 TPC (Taurus) | 100 (+ 50 tray) | two blocks of 50, rows 6-5 | 1.7 | 85 × 250 × 14.44 | 123 g (50 tray: 116 g) | hex AF 7 | 32.1 / 64.3 / 64.3 |
| .357 Magnum | 100 | six lengthwise columns, 14-18-18-18-18-14 | 1.4 | 85 × 250 × 19.78 | 142 g | hex AF 7 | 44.0 / – / 88.0 |
| .22 Long Rifle | 150 (+ 50 tray) | two blocks of 75, rows 8-7 | 2.2 | 85 × 250 × 13.03 | 155 g (50 tray: 114 g) | hex AF 7 | 58.0 / 29.0 / 58.0 |
| .308 Winchester | 50 | two blocks of 25, rows 4-3 | 2.4 | 85 × 250 × 31.60 | 238 g | hex AF 10 | 149.4 / 224.2 / 298.9 |

- **Every tray except the .357** has its cartridges in two blocks with the caliber plate in the band between the finger notches, like the 9mm; 50-round trays are two blocks of 25 in rows of 4 and 3. The count is on the end faces.
- **.22 LR holds 150 per tray**: two blocks of 75 in rows of 8 and 7, with 2.2 mm walls between holes.
- **.357 Magnum is the exception to the 1.6 mm rule.** With hex holes, side notches and corner sockets, 100 only fits with 0.7 mm clearance over the rim (0.35 mm per side at the flats, against 1.0 mm on every other caliber) and 1.4 mm walls between holes. The holes run in six lengthwise columns, so there is no top plate: the caliber and count are on both end faces. A centre plate would cut it to 92–94 holes. There is no 50-round .357 tray. **Print one .357 tray and check the fit before printing a set.**
- **.45 ACP and .308 hold 50 per tray.** With finger notches on both long sides and 1.6 mm walls, 100 doesn't fit in the 85 × 250 mm footprint. v4 reached 100 on them only by moving the notches to the ends.
- **Sockets follow the stack height.** The tall .308 posts (73 mm) are hex AF 10 in AF 10.4 countersunk sockets. Every other caliber uses AF 7 posts in AF 7.4 sockets, set closer to the corners.
- The minimum wall in the table is between holes. Walls to the edges, notches, sockets and plates are at least 1.6 mm (1.4 mm on .357), and every model is watertight.

## v4: 100 rounds per tray (previous version)

Every caliber now holds **100 rounds** in the same 85 × 250 mm footprint, and each also has a **50-round tray**. Every tray comes standard or with grip ridges. Trays of one caliber, 100 or 50, stack on the same posts, so any multiple of 50 fits.

| Caliber | Rounds | Layout | Finger notches | Insert (mm) | Mass, PLA (100 / 50) | Box inner height, 1 / 2 layers |
|---|---|---|---|---|---|---|
| 9mm Luger | 100 | hex blocks (6-5 rows) | 2 side | 85 × 250 × 14.96 | 111 / 116 g | 33.3 / 66.6 |
| .45 ACP | 100 | staggered columns | 4 end bays | 85 × 250 × 16.18 | 99 / 111 g | 36.0 / 72.0 |
| .38 TPC (Taurus) | 100 | hex blocks (6-5 rows) | 2 side | 85 × 250 × 14.44 | 109 / 114 g | 32.1 / 64.3 |
| .357 Magnum | 100 | staggered columns | 2 side | 85 × 250 × 19.78 | 116 / 133 g | 44.0 / 88.0 |
| .22 Long Rifle | 100 | 5 × 20 grid | 2 side | 85 × 250 × 13.03 | 111 / 114 g | 29.0 / 58.0 |
| .308 Winchester | 100 | staggered columns | 4 end bays | 85 × 250 × 31.60 | 165 / 181 g | 74.7 / 149.4 |

What changed from v3.2:

- **Tighter hole layouts.** Neighbouring rows or columns nest half a step apart instead of sitting on a square grid. Clearance stays 1.0 mm over the rim.
- **Thinner walls where needed:** 2.4 mm on 9mm, .38 and .22; 1.5 mm on .357; 1.2–1.4 mm on .45 and .308.
- **End notch bays on .45 ACP and .308.** A side notch would cost holes there, so the finger notches move to four shallower bays (18.2 × 6.4 mm) in the end faces. The stacking posts stand in those bays.
- **Labels** on the end faces now include the round count.
- The 50-round trays use the v3.2-style square grid, with the same notches and post positions as the 100-round tray of that caliber.

Box inner height is the layer pitch × the number of layers (mm).

### v3.2 (previous version, kept for comparison)

| Caliber | Rounds | Grid | Insert (mm) | Mass, PLA |
|---|---|---|---|---|
| 9mm Luger | 80 | 5 × 16 | 85 × 250 × 14.96 | 102 g |
| .45 ACP | 70 | 5 × 14 | 85 × 250 × 16.18 | 103 g |
| .38 TPC (Taurus) | 80 | 5 × 16 | 85 × 250 × 14.44 | 100 g |
| .22 Long Rifle | 100 | 5 × 20 | 85 × 250 × 13.03 | 111 g |
| .308 Winchester | 60 | 5 × 12 | 85 × 250 × 31.60 | 176 g |

## Prototypes

Design iterations live in [`prototype/`](prototype/), one folder per iteration (H1 in `prototype/h1/`, H2 in `prototype/h2/` …),
apart from the production models. Earlier iterations are never overwritten. Open them in the viewer under
**[Prototypes](https://luizschaly.github.io/cartridge-inserts/viewer.html#prototype)**; [`prototype/README.md`](prototype/README.md)
explains how to add the next one (just add files; the viewer finds them).

| Iteration | Title | Status | Models |
|---|---|---|---|
| [H1](prototype/h1/) | Stackable Humidity-Controlled Storage System | in review | 9mm Luger: H1-A Base Tray, H1-B Drawer Box, H1-C Band Cassettes, H1-D End Chimneys, H1-E Twist-Capsule Box (recommended) |

## What's here

```
models/v5/<caliber>/<caliber>_insert.stl              v5 P2 Forge tray (150, 100 or 50 rounds, see the table)
models/v5/<caliber>/<caliber>_insert-50.stl           v5 50-round tray (9mm, .38 TPC, .22 LR)
models/v5/<caliber>/<caliber>_stack-post.stl          v5 hex stacking post (print 4 per stacked layer)
models/v4/<caliber>/<caliber>_insert.stl              v4 100-round tray
models/v4/<caliber>/<caliber>_insert-ridged.stl       v4 100-round tray, grip ridges
models/v4/<caliber>/<caliber>_insert-50.stl           v4 50-round tray
models/v4/<caliber>/<caliber>_insert-50-ridged.stl    v4 50-round tray, grip ridges
models/v4/<caliber>/<caliber>_stack-post.stl          v4 stacking post (print 4 per stacked layer)
models/<caliber>/...                                  v3.2 models, unchanged
prototype/h<n>/...                                    prototype iterations (see prototype/README.md)
config.json                                           every dimension, capacity, mass and file path (v3.2 at the top level, v4 and v5 under "v4" and "v5")
viewer.html                                           3D viewer for the models
```

## Viewing the models

`viewer.html` is a single file with its own renderer: no libraries, no install, no internet. It shows the real STL files, with the version (v5, v4 or v3.2), caliber, variant, 1–3 layer stack and posts chosen from the top bar.

- **Current products / Prototypes** at the top switch between the production models and the [prototype iterations](prototype/). Each side keeps its own view, so you can go back and forth.
- **Compare with …** splits the view in two with one shared camera: a product against another version (v5 against v4), or a prototype against the current product or against another prototype model.
- **Section** cuts the models across, along or level at the slider's position; the cut faces show in red. **Flip** keeps the other half.
- In **Prototypes**, the panel on the left lists the iterations (filter box, newest first), then the models of an iteration, then a model's specs, parts, renders and links. Click a part to see it alone; tick or untick parts, inserts, silica gel or your existing box to look inside an assembly.

- **Online (easiest):** https://luizschaly.github.io/cartridge-inserts/viewer.html, published by GitHub Pages from `main`. It updates about a minute after every push.
- **From your computer:** double-click `viewer.html`. If the browser won't read the files next to it, click **Open folder…** and pick this folder, or drop the folder onto the page. Nothing is uploaded.
- **Or serve the folder:** run `python3 -m http.server` in this folder, then open http://localhost:8000/viewer.html.
- Prototype links work the same way: [`viewer.html#prototype/h1/9mm-luger/e-twist-capsule-box?view=service&cmp=product`](https://luizschaly.github.io/cartridge-inserts/viewer.html#prototype/h1/9mm-luger/e-twist-capsule-box?view=service&cmp=product) opens H1-E in its service pose next to the current 9mm stack. On GitHub Pages the viewer finds the prototype folders through the GitHub API; served locally, through the folder listing.
- The view is kept in the address, so [`viewer.html#v5/308-win/insert/2/posts`](https://luizschaly.github.io/cartridge-inserts/viewer.html#v5/308-win/insert/2/posts) opens a 2-layer v5 .308 stack with posts, and [`viewer.html#v4/45-acp/insert/2`](https://luizschaly.github.io/cartridge-inserts/viewer.html#v4/45-acp/insert/2) a 2-layer v4 .45 ACP stack. The viewer opens v5 by default. Links without a version (from before v4) open the v3.2 models.

GitHub also previews any `.stl` in 3D when you click it, and every slicer opens them directly.

## Using them

- **Stacking:** put a post in each of the 4 sockets, then set the next insert of the same caliber on top. Every cartridge hole stays usable.
  - v5: hex posts in hex sockets in the corners. The post's hex peg drops into the socket floor of the tray above. A 100-round and a 50-round tray of the same caliber stack on the same posts.
  - v4 9mm, .38, .357 and .22 (and all of v3.2): the sockets are in the corners. The post's peg drops into the socket floor of the insert above.
  - v4 .45 ACP and .308: the posts stand in the four end bays. A peg at each end of the post keys into a small hole in the bay floor, both in this tray and in the tray above.
  - Use the post from the same folder as the tray.
- **Printing:** PLA or PETG, 0.4 mm nozzle, 0.2 mm layers, **3 perimeters**, 10–15 % infill, no supports. Print as modeled (top up) and print posts standing. The v5 knurl and flutes are fine details: a clean 0.4 mm nozzle at 0.2 mm layers prints them; slow the outer perimeters for crisp flutes. The v4 .45 ACP and .308 trays have 1.2–1.4 mm walls between holes: keep the 0.4 mm nozzle and 3 perimeters so they print solid. The .308 posts are tall and thin, so print several at once or slow down.
- **.38 TPC** dimensions are provisional (derived from the 9mm Luger case). Check them against Taurus/CBC data before relying on the fit.
