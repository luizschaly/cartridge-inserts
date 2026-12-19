# Prototypes

Design iterations of the foam cartridge inserts. Each iteration has its own folder (`s1/`, `s2/` …); the next round
goes in the next number, and earlier rounds stay for comparison until a design is chosen.

- **S1: split trays** (9mm). The tray cut in half to fit a 180 mm bed: one half printed twice, five ways to join the
  halves. See [`s1/README.md`](s1/README.md).
- **K2: end supports with the centre cassette kept** (9mm). The v2 centre cassette stays in every layer; five ways to
  replace only the two end cassettes: from 14.3 g (sachet frames) to 9.5 g (legs printed on the tray) of PETG a layer,
  instead of 21.7 g. **B (rail columns) was chosen**: v4 here and the cartridge inserts' v10, all six calibers. See [`k2/README.md`](k2/README.md).
- **K1: lighter tray supports** (9mm). Five ways to carry the tray above with less plastic than the silica
  cassettes (21.7 g of PETG a layer): from 14.5 g (light cassettes) to 4.8 g (pin props). C (hex fins) was released as v3 here and the
  cartridge inserts' v9, then replaced by K2's design, which keeps the centre cassette; v3 and v9 were removed. See [`k1/README.md`](k1/README.md).

F1, the five foam concepts, became v1 (concept C, the v8 tray with a foam deck) and was then removed; it is in the
repository's history (commit `68d716f`).

The folder layout, `prototype.json` and `model.json` work exactly as in the cartridge inserts; see
[`../../cartridge-inserts/prototype/README.md`](../../cartridge-inserts/prototype/README.md). Folders starting with `_`
(like `s1/_shared/` and each model's `_assembly/`) hold files the models use and are not listed as models.
