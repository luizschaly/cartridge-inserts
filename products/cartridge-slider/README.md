# Cartridge slider

A stackable box for 50 rounds: a drawer with our hexagonal holes slides into a sleeve. Inspired by sliding ammo boxes
(a drawer in a sleeve, with the caliber on the front), drawn in our own visual identity: the cartridge inserts'
hexagonal holes, chamfered edges, 0.8 mm flutes, faceted finger notches, DejaVu Sans Mono lettering and the caliber
colours.

**Status: prototypes only.** C1 compares five ways to build a 9mm Luger box; see
[`prototype/c1/README.md`](prototype/c1/README.md). Open them in the
[viewer](https://luizschaly.github.io/gun-3d-accessories/viewer.html#cartridge-slider/prototype/c1).

## What's here

```
config.json                 product description for the viewer (no released versions yet)
generator/build_c1.py       builds prototype C1 (needs manifold3d, trimesh, numpy, matplotlib; reuses the cartridge
                            inserts' generator and the foam inserts' helpers)
prototype/c1/               the five concepts, their fit tests, checks.json, renders
viewer-meshes/              small copies of the STL files for the viewer (tools/viewer_meshes.py)
```

Rebuild: `python3 generator/build_c1.py` (from this folder or anywhere). It rewrites the STL files, `model.json` and
`checks.json` of C1, keeps the renders, and refreshes the viewer's small copies. The slicer estimates in the script
(`SLICED`) are filled in by hand after a change.

Scope: storage and presentation only. The drawer holds rounds standing in their holes; nothing here feeds, loads or
retains ammunition for use.

Viewer address: `#cartridge-slider/prototype/c1/9mm-luger/<model>?view=shut|open|stack|coupon`.
