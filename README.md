# Cartridge inserts

**[Open the 3D viewer →](https://luizschaly.github.io/cartridge-inserts/viewer.html)** (always shows the latest models on `main`)

3D-printable storage trays for **9mm Luger, .45 ACP, .38 TPC, .357 Magnum, .22 LR and .308 Winchester**, sized to drop
into a 90 × 255 mm outer box (the box isn't modeled). Every tray is 85 × 250 mm.

## Current design: v7 (L2, cassette-carried)

Each layer is one tray and three silica-gel cassettes. The cassettes sit in the empty bands between the rounds (one
around the caliber plate between the finger notches, one at each end) and are the full gap tall, so they **carry the
tray above**. Pins locate everything; there are no posts.

- Two short pins on each end band locate the end cassettes.
- Each cassette has a Ø 3.1 mm pin on each end block that drops into a blind hole under the tray above.
- Trays: hexagonal holes (1.0 mm over the rim) in two blocks, the caliber name on a plate between the faceted finger
  notches, caliber and count on both end faces, fluted sides and a knurled deck.

| Caliber | Rounds per tray | Layout | Tray (PLA) | Silica per layer | Cassettes per layer (PETG) | Box inner height |
|---|---|---|---|---|---|---|
| 9mm Luger | 100 | two blocks of 50, rows 6-5-6-5-6-5-6-5-6 | 126.9 g | 12.8 g | 21.5 g | 35.9 / 69.2 mm for 100 / 200 rounds |
| .45 ACP | 50 | two blocks of 25, rows 4-3-4-3-4-3-4 | 119.9 g | 14.0 g | 22.8 g | 38.6 / 74.6 / 110.6 / 146.6 mm for 50 / 100 / 150 / 200 rounds |
| .38 TPC (Taurus) | 100 | two blocks of 50, rows 6-5-6-5-6-5-6-5-6 | 123.4 g | 12.3 g | 21.1 g | 34.7 / 66.9 mm for 100 / 200 rounds |
| .357 Magnum | 75 | two blocks, 8 + 7 staggered rows of 5 (40 + 35) | 154.8 g | 20.3 g | 29.3 g | 46.6 / 90.6 / 134.6 mm for 75 / 150 / 225 rounds |
| .22 Long Rifle | 150 | two blocks of 75, rows 8-7-8-7-8-7-8-7-8-7 | 155.1 g | 13.1 g | 22.3 g | 31.6 / 60.6 mm for 150 / 300 rounds |
| .308 Winchester | 50 | two blocks of 25, rows 4-3-4-3-4-3-4 | 235.6 g | 35.0 g | 47.9 g | 77.3 / 152.0 / 226.8 / 301.5 mm for 50 / 100 / 150 / 200 rounds |

The box height includes the 2.4 mm pins on top of the stack. .45 ACP and .308 hold 50 per tray (100 doesn't fit with
finger notches on both sides); .357 Magnum holds 75 (40 + 35: the back block has one row fewer, spaced a little wider).

**Using them:** set the end cassettes on the pins of each end band and the centre cassette around the caliber plate,
fill them about 85 % with silica beads, close the lids, then set the next tray on top so the cassette pins drop into
it. Lift a tray to reach the lids below it. Trays and cassettes of different versions don't mix.

**Printing:** trays in PLA or PETG, top up, 0.4 mm nozzle, 0.2 mm layers, 3 perimeters, 10–15 % infill, no supports
(slow the outer perimeters for crisp flutes). Cassettes and lids in **PETG** (dry the silica beads, not the
cassettes), cassettes open side up, lids top side up, no supports.

## Previous versions

Kept for comparison; pick them in the viewer's version menu. All are in `models/<version>/` and `config.json`.

| Version | Design | Rounds per tray | Stacking | Notes |
|---|---|---|---|---|
| v6 | H1-C silica cassettes | as v7 | 4 hex posts | v5 trays and posts plus the cassettes (not load-bearing); .357 tray of 75 |
| v5 | P2 Forge | 9mm, .38: 100 · .22: 150 · .45, .308: 50 · .357: 100 | 4 hex posts | the tray design v6 and v7 build on; .357 at 100 needs a tight 0.7 mm clearance and 1.4 mm walls |
| v4 | 100 rounds | 100 on every caliber | 4 posts | standard and grip-ridged trays; .45 and .308 have their notches at the ends |
| v3.2 | first release | 60–100 | 4 round posts | square hole grid, round holes, standard and grip-ridged trays |

## Prototypes

New design iterations go in [`prototype/`](prototype/), one folder per iteration, and show up in the viewer under
**Prototypes** without any other change; [`prototype/README.md`](prototype/README.md) explains how. None are in
development right now. The ones that led here are in the git history: the H1 humidity concepts (H1-C became v6) at
[`032227f`](https://github.com/luizschaly/cartridge-inserts/tree/032227f/prototype/h1), and the L-series
(L2 became v7) at [`a738fb2`](https://github.com/luizschaly/cartridge-inserts/tree/a738fb2/prototype).

## What's here

```
models/v7/<caliber>/<caliber>_insert.stl              tray
models/v7/<caliber>/<caliber>_centre-cassette.stl     centre cassette, 1 per layer (+ _centre-cassette-lid)
models/v7/<caliber>/<caliber>_end-cassette.stl        end cassette, 2 per layer (+ _end-cassette-lid)
models/v6/ … models/v3.2/                             previous versions (v6 reuses the v5 trays and posts)
prototype/                                            design iterations (empty for now)
config.json                                           every dimension, capacity, mass and file path, by version
viewer.html                                           3D viewer
```

## Viewer

`viewer.html` is a single file with its own renderer: no libraries, no install. It shows the real STL files.

- **Online:** https://luizschaly.github.io/cartridge-inserts/viewer.html, published by GitHub Pages from `main` a minute
  or two after every push.
- **Locally:** run `python3 -m http.server` in this folder and open http://localhost:8000/viewer.html, or double-click
  `viewer.html` and use **Open folder…** to pick this folder (nothing is uploaded).
- The top bar picks the version, caliber, 1–3 layers and cassettes (posts and grip ridges on older versions).
  **Compare with …** shows another version side by side with one camera; **Section** cuts the models.
- The view is kept in the address: [`#v7/308-win/insert/2`](https://luizschaly.github.io/cartridge-inserts/viewer.html#v7/308-win/insert/2)
  opens a 2-layer v7 .308 stack, [`#v5/9mm-luger/insert/2/posts/v4`](https://luizschaly.github.io/cartridge-inserts/viewer.html#v5/9mm-luger/insert/2/posts/v4)
  compares v5 and v4 9mm stacks with posts. Add `nocas` to the flags to hide cassettes.

GitHub also previews any `.stl` in 3D when you click it, and every slicer opens them directly.

## Notes

- **.38 TPC** dimensions are provisional (derived from the 9mm Luger case). Check them against Taurus/CBC data before
  relying on the fit.
- Print one tray of a caliber and check the fit before printing a set.
