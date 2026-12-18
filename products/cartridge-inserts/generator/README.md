# Generator

The code that builds the current models (v8) from [`config.json`](../config.json). Only the latest design is kept
here; older versions stay in `models/` as finished files.

```
cd products/cartridge-inserts
pip install -r generator/requirements.txt
python3 generator/build.py                 # every caliber, about 15 s
python3 generator/build.py 308-win         # one or more calibers
python3 generator/split.py                 # the split halves (180 mm beds), every caliber, about 20 s
python3 generator/fins.py                  # v9: the v8 trays with hex fins, every caliber, about 10 s
python3 generator/rails.py                 # v10: the v8 trays and centre cassette with rail columns, about 10 s
```

It writes `models/v8/<caliber>/*.stl`, refreshes the viewer's small copies of them (`viewer-meshes/`, with
[`tools/viewer_meshes.py`](../../../tools/viewer_meshes.py)) and updates the computed fields of each caliber in `config.json` (sizes,
layout, hole positions, cassette sizes, masses, file list). It reads each caliber's `cartridge` (rim diameter,
overall length) and `capacity` from `config.json`, so to change a caliber edit those and run it again. Colours,
notes and the slicer print estimates are not computed and are left as they are. Every run checks a two-layer stack
with stand-in rounds for overlaps and that every part is watertight; it exits with an error if a check fails.

| File | What it holds |
|---|---|
| `geometry.py` | shapes, text, the tray body (holes, knurl texture, end-face lettering, core pockets), the silica cassette |
| `layout.py` | the tray outline and notches, the hole layout search, the .357 Magnum's 40 + 35 layout |
| `build.py` | the v8 tray (centre pocket, bosses, pins), the cassettes, the checks, export and `config.json` update |
| `fins.py` | v9: the hex fins that carry the tray above instead of the cassettes, their checks against the v8 trays, slicer estimates and the v9 entries; the foam cartridge inserts' v3 uses it too |
| `rails.py` | v10: the rail columns that replace the end cassettes (the centre cassette stays), their checks against the v8 trays, slicer estimates and the v10 entries; the foam cartridge inserts' v4 uses it too |
| `split.py` | the tray cut in two halves joined by slide-lock hooks, its checks and the `split` entry of each caliber; the foam cartridge inserts use it too |

`split.py` rebuilds the tray with the joint band solid, cuts it at y = 125 mm and checks that each half is one piece
and fits 180 × 180 mm, that the halves don't overlap, that the assembled tray passes the same two-layer stack check and
keeps its pin holes. It keeps the slicer estimates in each `split` entry; re-slice the halves after changing them.
Run it after `build.py`.

`fins.py` copies each v8 caliber entry (tray files, split halves, estimates) into v9 and puts the fins in place of the
cassettes, so run it after `build.py` and `split.py`; `rails.py` (v10) works the same way. It checks a two-layer stack with stand-in rounds against the
v8 tray (no overlaps, each fin one piece) and measures how much of the fins meets the tray above (`models/v9/<caliber>/checks.json`).
The fins' slicer estimates are in `SLICED` in `fins.py`; re-slice them after changing the fins.

Design rules worth knowing before changing anything:

- Holes are hexagons 1.0 mm over the rim across flats, 45 % of the round deep (30 mm at most) on a 1.6 mm floor; the
  layer pitch is floor + round length + 2 mm.
- Walls between holes are at least 1.6 mm and grow up to 2.4 mm (1.8 mm on the .308) when there's room.
- The cassettes carry the tray above on their 6 mm end blocks; don't hollow the tray underside above them.
- The text is in DejaVu Sans Mono Bold, which comes with matplotlib, so the lettering is identical on any machine.
