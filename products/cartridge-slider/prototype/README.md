# Prototypes

Design iterations of the cartridge slider. Each iteration gets its own folder (`c2/`, `c3/` …) and shows up in the
viewer under **Prototypes** by itself.

- **C2: sealed slider** (9mm Luger, in development): the product's box with a sealing front locked onto the drawer
  that seals the open end, so the silica cassette dries a closed box; the drawer still opens with one pull. A: foam seal
  (PLA or PETG with a bought foam strip), B: TPU seal. See
  [`c2/README.md`](c2/README.md).

- **C1: sleeve and drawer, five ways** (9mm Luger): matchbox, click drawer, stop drawer, locking stack, foam drawer. D
  (locking stack) was chosen and is the product's design; the foam drawer became the foam cartridge slider. C1 is in the
  repository's history:
  [`a538232`](https://github.com/luizschaly/gun-3d-accessories/tree/a538232/products/cartridge-slider/prototype/c1).

The folder layout, `prototype.json` and `model.json` work as in the cartridge inserts; see
[`../../cartridge-inserts/prototype/README.md`](../../cartridge-inserts/prototype/README.md). One addition: a view item
with `"stand": true` is stored standing on its end, the way it prints, and the viewer lays it down (its top end to the
front, y = 0, z = 0) before moving it by `at`. Folders starting with `_` hold files the models use and are not listed
as models.
