# Cartridge inserts

3D-printable storage trays for **9mm Luger, .45 ACP, .38 TPC, .22 LR and .308 Winchester**. They're sized to drop into a 90 × 255 mm outer box (the box isn't modeled). Each caliber has a standard insert, a grip-ridge insert and a stacking post.

| Caliber | Rounds | Grid | Insert (mm) | Mass, PLA |
|---|---|---|---|---|
| 9mm Luger | 80 | 5 × 16 | 85 × 250 × 14.96 | 102 g |
| .45 ACP | 70 | 5 × 14 | 85 × 250 × 16.18 | 103 g |
| .38 TPC (Taurus) | 80 | 5 × 16 | 85 × 250 × 14.44 | 100 g |
| .22 Long Rifle | 100 | 5 × 20 | 85 × 250 × 13.03 | 111 g |
| .308 Winchester | 60 | 5 × 12 | 85 × 250 × 31.60 | 176 g |

## What's here

```
models/<caliber>/<caliber>_insert.stl          standard insert
models/<caliber>/<caliber>_insert-ridged.stl   grip-ridge insert (same outer size)
models/<caliber>/<caliber>_stack-post.stl      stacking post (print 4 per stacked layer)
config.json                                    every dimension, capacity, mass and file path
viewer.html                                    3D viewer for the models
```

## Viewing the models

`viewer.html` is a single file with its own renderer: no libraries, no install, no internet. It shows the real STL files, with the caliber, variant, 1–3 layer stack and posts chosen from the top bar.

- **From your computer:** double-click `viewer.html`. If the browser won't read the files next to it, click **Open folder…** and pick this folder, or drop the folder onto the page. Nothing is uploaded.
- **Or serve the folder:** run `python3 -m http.server` in this folder, then open http://localhost:8000/viewer.html.
- **Online:** turn on GitHub Pages for this repository (Settings → Pages → branch `main`), then open `…/viewer.html` on the Pages address.
- The view is kept in the address, so `viewer.html#308-win/insert_ridged/3` opens a 3-layer .308 stack.

GitHub also previews any `.stl` in 3D when you click it, and every slicer opens them directly.

## Using them

- **Stacking:** put a post in each of the 4 corner sockets, then set the next insert of the same caliber on top. The post's peg drops into the socket floor of the insert above. Every cartridge hole stays usable.
- **Printing:** PLA or PETG, 0.4 mm nozzle, 0.2 mm layers, **3 perimeters**, 10–15 % infill, no supports. Print as modeled (top up) and print posts standing. The .308 posts are tall and thin, so print several at once or slow down.
- **.38 TPC** dimensions are provisional (derived from the 9mm Luger case). Check them against Taurus/CBC data before relying on the fit.

## History

The full toolchain that generated these models is kept on the [`v3.2-full`](../../tree/v3.2-full) branch: the parametric Python generator with resizing to any box, build validation, previews, the design audit and the earlier revisions. `main` holds only the finished models, their configuration and the viewer.
