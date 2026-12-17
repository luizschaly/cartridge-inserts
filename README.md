# Cartridge Inserts

Parametric, 3D-printable storage trays (ammo-box inserts) for cartridges. By default they're sized to drop into a 90 × 255 mm outer box (the box itself isn't modeled). Change the box and every insert re-solves its own layout (see [Scaling to another box](#scaling-to-another-box)). Each caliber has two insert variants: **standard** and **grip ridges**.

| Caliber | Capacity | Grid | Insert height |
|---|---|---|---|
| 9mm Luger | 80 | 5 × 16 | 14.96 |
| .45 ACP | 70 | 5 × 14 | 16.18 |
| .38 TPC | 80 | 5 × 16 | 14.44 |
| .22 LR | 100 | 5 × 20 | 13.03 |
| .308 Win | 60 | 5 × 12 | 31.60 |

![overview](docs/overview.png)

## Layout

```
cartridge-inserts/
├── calibers.json        # one entry per caliber: id, label, rim Ø, OAL, count step, color
├── standards.json       # box inputs first, then the shared insert standard
├── tools/               # build.py (solver + geometry + validation), viewer.py, render.mjs/html
├── builds/<name>/       # optional builds for other boxes (--out), same structure as models/
├── models/<id>/
│   ├── <id>_insert.stl          # standard insert
│   ├── <id>_insert-ridged.stl   # grip-ridge insert (same envelope)
│   ├── <id>_stack-post.stl      # stacking post, print 4 per stacked layer
│   ├── <id>_spec.json           # box fit, solved layout, stacking, mesh checks, validation
│   └── <id>_{insert,insert-ridged,underside,stack}_preview.png
├── docs/viewer.html     # open in a browser: interactive 3D of all inserts + real-STL viewer
├── docs/overview.png    # 5 calibers × (2 variants, underside, stacked)
├── docs/PROGRESS.md     # revision log, dimensions, decisions
└── archive/v1/, v2.4/   # previous revisions, untouched
```

## Naming conventions

- **Caliber id**: lowercase, hyphenated, no leading dot: `9mm-luger`, `38-tpc`, `308-win`.
- **Files**: `<id>_<part>[-<variant>].<ext>` inside `models/<id>/`.
- **Label**: uppercase stamp (`9MM`, `.38 TPC`) in DejaVu Sans Bold, sized by cap height.
- **Units**: millimetres. Z is up, and every part is modeled in its print orientation.

## Dimension chain (shared by all calibers)

Box outer 90 × 255 (`box_outer_width/length`) → minus the box wall 2.0 (`box_wall`) → interior 86 × 251 → minus 0.5 mm clearance per side (`box_insert_clearance`) → **insert envelope 85 × 250**. The ridged insert body is 82.6 wide, and its ridges reach the same 85 mm. Insert corners are R3.2, or the box's inside corner radius if that is larger, so an insert can't jam in a molded box. Heights follow the cartridge: see `docs/PROGRESS.md`.

## Layout solver

The grid isn't typed in; it is solved per caliber from the envelope:

1. **Columns**: 5 (rows of five, easy to count), reduced only if 5 can't fit the width.
2. **Pitch**: square. The wall between holes is 2.4, squeezed only as far as the 2.0 minimum when the columns need it.
3. **ID band**: a smooth strip across the middle, between the finger notches, at least 18 mm wide (wider if the outer holes would come too close to a notch). It carries the caliber name and "N ROUNDS", engraved so they're readable from above with the insert in its box.
4. **Rows**: the same number in both blocks, as many as fit, then reduced until the total is a multiple of the caliber's `count_step` (10, or 50 for .22 LR, 20 for .308).
5. **Spare length** is split equally between the band and both end margins.

If a box is too small for any count that meets the rule, the most rows that fit are used and the build prints "capacity not a multiple of N". If even one row can't fit, that caliber is skipped with the reason.

## Key standards (`standards.json`)

| Rule | Value |
|---|---|
| Hole Ø / depth | max rim Ø + 1.0 (0.5 all round, allows for FDM hole shrinkage) / 45 % of OAL (max 30) |
| Wall between holes | target 2.4, never below 2.0 (validated at build) |
| Texture | hex dimples, 1.6 pitch, 0.3 deep, 2.5 smooth border |
| Finger notches | 22 W × 10 D U-pocket, mid-length on both long sides, 3 mm floor, inside the ID band |
| Underside coring | 1.2 tube around holes, 2.0 outer and notch walls, 1.6 top deck; ≤ 14 mm bridge spans |
| Material saving | tube windows on the diagonals between a 2 mm cup and a 1.5 mm collar (4 full-height columns per hole); ledge floors (rim rests on 1 mm, middle open); 20–32 % lighter than v3.1 |
| Stacking | 4 posts (Ø5.7) in dedicated Ø6.0 corner sockets outside the cartridge grid; shoulder 2 mm above round tips; 3.2 mm peg keys into the socket floor hole above; no cartridge holes used |
| Ridges | 2 per long side, R 1.2, at 36 % / 70 % of height, broken around the notch |
| Edges | 1.0 top / 0.4 bottom chamfer |
| Labels | 0.6 deep engraving on both short ends (end skin stays 2.0 behind it); ID band on top: name 6.5 + "N ROUNDS" 3.5 cap height |
| Preview | three.js; caliber-colored insert, generic display tokens (render-only) |

## Build

```bash
pip install manifold3d trimesh matplotlib numpy
(cd tools && npm install)          # three.js; Playwright + Chromium must be available
python3 tools/build.py             # all calibers
python3 tools/build.py 22-lr       # one caliber
python3 tools/build.py --no-render # STLs + specs only
```

Every build validates every insert and prints PASS or FAIL per caliber; a FAIL exits non-zero. It slices each insert at mid-height and checks that the 2.0 side and end skins, the notch walls and the 1.2 tubes around every cartridge hole and post socket are fully solid. It also checks the wall between each post socket and the nearest cartridge hole. It also checks that the meshes are watertight and inside the envelope, that posts, inserts and stored rounds don't touch in a stack, and that the box is deep enough when `box_inner_height` is set. The results go in `<id>_spec.json` under `validation`.

## Scaling to another box

Measure the box and pass it in. Only the box changes; every functional size stays fixed, so a bigger or smaller box can't produce a weaker part. Those sizes are hole clearance, wall minimums, skins, chamfers, notch and label sizes, and post fit.

```bash
python3 tools/build.py --box 100x300 --out builds/box-100x300          # outer W x L in mm
python3 tools/build.py --box 100x300 --set box_wall=2.5 --set box_inner_corner_radius=5 --set box_inner_height=40 --out builds/my-box
python3 tools/build.py --set 22-lr.columns=7 --set 22-lr.count_step=10 # per-caliber override (140 rounds)
```

- `--box WxL` is the box's **outer** size. Set `box_wall` to its wall thickness, or measure the inside and use `--set box_wall=0` with the inside size.
- `--set key=value` overrides any `standards.json` key. `--set <caliber-id>.key=value` sets `columns`, `count_step`, `capacity` (an exact target) or `band_label` for one caliber.
- `--out DIR` writes a separate set, with its own `overview.png` and `viewer_scene.js`, and leaves `models/` alone. Without `--out` the default set is overwritten.
- For a permanent change, edit `standards.json` / `calibers.json` instead of passing flags.

`builds/box-100x300/` is a worked example: 100 / 80 / 100 / 100 / 80 rounds, all PASS.

## Interactive 3D viewer

**Open `docs/viewer.html` in any browser** (double-click it; no install or internet needed). The **All inserts** tab shows every caliber, standard and ridged, with posts seated in the corner sockets. The **Open STL files** tab lets you drop in the real STLs from `models/<id>/` and shows each one's size and triangle count. You can also open the STLs directly in a slicer (PrusaSlicer, Bambu Studio, Cura, OrcaSlicer) or the system 3D viewer (Windows 3D Viewer, macOS Preview / Quick Look). A `--out` build writes its own `viewer.html` next to its `viewer_scene.js`.

Every build also writes `docs/viewer_scene.js` (or `<out>/viewer_scene.js`), a self-contained three.js scene of all inserts (standard and ridged) and their stacking posts, rebuilt from the same parameters as the STLs. It expects the globals `THREE`, `OrbitControls`, `canvas`, `width` and `height`. The STL files remain the source of truth, and the dimple texture is shown as a bump map.

## Stacking

Each insert has a 6 mm post socket in every corner, outside the cartridge grid. A socket is as deep as the cartridge holes and has a 3.5 mm peg hole through its floor. To stack:
1. Drop a post into each of the 4 sockets.
2. Set the next insert of the same caliber on top. Each post's peg enters the floor hole of the socket above, which locks the layers in line.

Every cartridge hole stays usable on every layer. Layer pitch is the floor plus the cartridge length plus 2 mm (see `docs/PROGRESS.md`). The sockets are placed by the solver: at least 2.0 mm from any cartridge hole and from the outside (ridged body, end label included), and inside the rounded corner whatever the box's corner radius. If a socket would crowd the first row, the end margin grows.

## Adding a caliber

Append an entry to `calibers.json` (id, name, label, maximum rim diameter, maximum overall length, `count_step`, color) and run the build. The solver works out the grid, and validation says whether the result is sound. No code changes are needed.

## Print suggestions

PLA or PETG, 0.2 mm layers (0.12–0.16 shows the texture better), 3–4 walls, 15 % infill, no supports. The finger notches are open at the top, and the underside pockets bridge (max 11 mm), so no supports are needed. The inserts are now almost entirely thin walls: use **3 perimeters at a 0.4 mm nozzle**, so the 1.2 mm tubes and columns print as solid walls. Infill then hardly matters (10–15 %). The window tops inside the tubes are short bridges (about 5–9 mm). The ridges are half-round and print fine on vertical walls.
