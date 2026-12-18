# Prototypes

Design iterations of the cartridge slider. Each iteration has its own folder (`c1/`, `c2/` …); earlier rounds stay for
comparison until a design is chosen.

- **C1: sleeve and drawer, five ways** (9mm Luger). D was chosen and is v1. See [`c1/README.md`](c1/README.md).

The folder layout, `prototype.json` and `model.json` work as in the cartridge inserts; see
[`../../cartridge-inserts/prototype/README.md`](../../cartridge-inserts/prototype/README.md). One addition: a view item
with `"stand": true` is stored standing on its end, the way it prints, and the viewer lays it down (its top end to the
front, y = 0, z = 0) before moving it by `at`. Folders starting with `_` hold files the models use and are not listed
as models.
