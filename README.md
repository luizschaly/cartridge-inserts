# Gun 3D accessories

**[Open the 3D viewer →](https://luizschaly.github.io/gun-3d-accessories/viewer.html)** (always shows the latest models on `main`)

3D-printable storage and display accessories, each product in its own folder with its models, notes and the code that
builds them. The viewer shows any of them: pick the product in the top-left menu.

The repository was called `cartridge-inserts` until December 2026. GitHub forwards the old repository links, but not the
old viewer address (`luizschaly.github.io/cartridge-inserts/…`): use the one above.

| Product | What it is | Folder |
|---|---|---|
| **Foam cartridge inserts** (main) | Stackable storage trays for 9mm Luger, .45 ACP, .38 TPC, .357 Magnum, .22 LR and .308 Win in a 90 × 255 mm box: a foam deck with tighter holes (drop-in closed-cell foam pads with cut files; nothing under the pads but the floor and a few posts); v4 keeps the centre silica gel cassette in every layer and replaces the two end cassettes with light rail columns. Every tray also comes split in two halves for 180 mm print beds. The viewer opens it first | [`products/foam-cartridge-inserts/`](products/foam-cartridge-inserts/) |
| **Cartridge inserts** | The same trays without foam (v8; v10 keeps the centre silica gel cassette and replaces the end ones with rail columns), also split in two halves for 180 mm beds; the base the foam inserts are built from | [`products/cartridge-inserts/`](products/cartridge-inserts/) |
| **Cartridge slider** (v4) | A stackable 50-round box for the same six calibers: a drawer with our hexagonal holes clicks shut in a sleeve; ribs and grooves line up a stack; an optional silica cassette fits behind the drawer. v1 and v2 (9mm Luger) also had a foam drawer. Prototype C1 compares the five ways tried | [`products/cartridge-slider/`](products/cartridge-slider/) |
| **Foam cartridge slider** (v2) | The cartridge slider with a light foam drawer, six calibers: a drop-in closed-cell foam pad over the drawer floor holds the 50 rounds upright; an optional silica cassette fits behind the drawer | [`products/foam-cartridge-slider/`](products/foam-cartridge-slider/) |

## What's here

```
products.json                     the list of products: id, name, folder (the viewer's product menu)
products/<product>/               one folder per product: README.md, config.json, models/, prototype/, its own code
viewer.html                       3D viewer for every product
tools/viewer_meshes.py            makes the small copies of the models the viewer downloads
tools/dedupe.py                   stores each identical file once (see below); --check lists missing files
tools/configlib.py                reads config.json, resolving versions that inherit from another version
tools/build_all.py                rebuilds every product from its generators in order, then the steps below (--prototypes: those too)
tools/estimates.py                warns when a slicer estimate's file changed (fingerprints in tools/estimates.json)
assets/                           link preview image and icons
_config.yml                       link preview for the GitHub Pages front page
```

[`products/README.md`](products/README.md) explains how to add a product.

**Each file is stored once.** When several versions or products use a byte-identical STL or SVG file, only the oldest
copy is kept (in this order: cartridge inserts, cartridge slider, foam cartridge inserts, foam cartridge slider; older
versions first) and every config.json points at it, sometimes in another product's folder
(`../cartridge-inserts/models/v8/…`). So a version's folder holds only the files that are new in it: look up a
version's files in its config.json, or download them from the viewer. `python3 tools/dedupe.py` runs after the
generators (they write every file again) and records what it removed in `tools/dedupe-map.json`.

**Rebuilding.** `python3 tools/build_all.py` runs every generator in the order they depend on each other (cartridge
inserts, their split halves and rail columns; foam inserts; cartridge slider; foam slider), then `tools/dedupe.py`,
`tools/viewer_meshes.py`, `tools/estimates.py` and `tools/dedupe.py --check`. With nothing changed it leaves
`git status` clean (2 min here). The generators need manifold3d, trimesh, numpy and matplotlib.

**Slicer estimates.** Each print time and filament mass in a config.json was read off PrusaSlicer for one file.
`tools/estimates.json` keeps a fingerprint of that file per estimate; `python3 tools/estimates.py` lists the estimates
whose file has changed since. Slice those again, update the estimate, then `python3 tools/estimates.py --record <key>`.

## Viewer

`viewer.html` is a single file with its own renderer: no libraries, no install. It shows the models of every product.

- **Online:** https://luizschaly.github.io/gun-3d-accessories/viewer.html, published by GitHub Pages from `main` a minute
  or two after every push.
- **Locally:** run `python3 -m http.server` in this folder and open http://localhost:8000/viewer.html, or double-click
  `viewer.html` and use **Open folder…** to pick this folder (nothing is uploaded).
- The top-left menu picks the **product**. **Current models** shows its released versions, **Prototypes** its design
  iterations. **Compare with …** shows another version side by side with one camera; **Section** cuts the models.
- The view is kept in the address, starting with the product:
  [`#cartridge-inserts/v8/308-win/insert/2`](https://luizschaly.github.io/gun-3d-accessories/viewer.html#cartridge-inserts/v8/308-win/insert/2).
  Older links without the product (`#v8/…`) still open the cartridge inserts.
  A product's README lists what else its address can hold.
- **On a phone or tablet:** the top bar shows the product's models (swipe sideways) and a ⟲ reset button; ☰ opens the
  other controls, the product menu included. Tap the bar at the bottom for the details. One finger rotates, two fingers
  zoom and pan, a double-tap resets the view. **Compare with …** stacks the two versions top and bottom in portrait.
- **Animations:** **▶ Animate** plays how a model goes together, step by step with a caption: for the current
  models, the trays layer by layer (split halves joined, foam pads, rounds, cassettes, lids and the other supports dropping in, the next
  layer stacked on top) and the sliders opening, shutting and stacking (with a foam drawer, the pad going in); for prototypes, what their model files define (the slider drawers opening and shutting, the
  split trays joining, stacking, fit tests), listed under **Animations** in the view menu. Moving parts glow orange,
  arrows show where to push, pull or press, and parts in the way turn see-through. Pause, step (the dots), change the
  speed or close it (Esc).
- **Small downloads:** the viewer loads small copies of the models from each product's `viewer-meshes/` folder, about
  15 times smaller than the STL files (a 9mm tray: 0.44 MB instead of 6.5 MB) with the same triangles, positions
  rounded to 0.004 mm. They are made by `python3 tools/viewer_meshes.py`, which only redoes the STL files that changed;
  run it after adding or changing any STL. When a small copy is missing, the viewer loads the STL. The STL files are the
  ones to print.
- **Link previews:** a link to the viewer or the site shows `assets/preview.png` in chat apps and social sites.

GitHub also previews any `.stl` in 3D when you click it, and every slicer opens them directly.
