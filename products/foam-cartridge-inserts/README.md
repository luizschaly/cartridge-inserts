# Foam cartridge inserts

**[Open in the 3D viewer →](https://luizschaly.github.io/gun-3d-accessories/viewer.html#foam-cartridge-inserts)**

The [cartridge inserts](../cartridge-inserts/) made with foam, with tighter holes: the same 85 × 250 mm envelope for a
90 × 255 mm box, the same hole positions, finger notches and silica cassettes, but the rounds sit snug in foam instead
of loose in 1 mm-oversize hexagons.

**Prototype only.** There is no production version yet, so the viewer opens straight on **Prototypes**.

| Iteration | What it is | Status |
|---|---|---|
| [F1](prototype/f1/) | Five ways to do it for 9mm Luger: cut sheet foam, foamed TPU print, v8 tray with foam deck pads, cast silicone foam, TPU ring lattice. Each with a fit strip. | concept, C recommended |

## What's here

```
config.json        product facts for the viewer (no versions yet; caliber names)
prototype/         design iterations (f1/ …), never overwritten; see prototype/README.md
generator/         build_f1.py: builds F1 from the cartridge inserts' generator
viewer-meshes/     small copies of the STL files for the viewer (tools/viewer_meshes.py)
```

## Building

```
pip install -r ../cartridge-inserts/generator/requirements.txt
python3 generator/build_f1.py
```

It reads the v8 9mm entry of [`../cartridge-inserts/config.json`](../cartridge-inserts/config.json), reuses that
product's generator for the layout and the tray, writes `prototype/f1/` and refreshes `viewer-meshes/`. Hole sizes are
set in `FIT` at the top of the script, relative to the rim.
