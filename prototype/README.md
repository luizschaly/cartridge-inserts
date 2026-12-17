# Prototypes

Design iterations that are not production models yet. Production models stay in [`models/`](../models) and are listed in
[`config.json`](../config.json); nothing in this folder changes them.

Every iteration gets its own folder and is never overwritten: a series letter and a number (`l1/`, `l2/` …), the next
round of a series goes in the next number. The [viewer](https://luizschaly.github.io/cartridge-inserts/viewer.html#prototype) finds new folders by itself:
**adding an iteration means adding files, nothing else.** You don't edit the viewer or `config.json`.

| Iteration | Title | Status | Calibers |
|---|---|---|---|
| [L5](l5/) | Spine Carriers: two spines in the notch channels carry every tray and lift the stack out | concept | 9mm Luger |
| [L4](l4/) | Interlocking Trays: bays and corner columns built into each tray, one part per layer | concept | 9mm Luger |
| [L3](l3/) | Hybrid Support Architecture: cassettes carry the load, 2 diagonal posts locate | concept · **recommended direction** | 9mm Luger |
| [L2](l2/) | Distributed Cassette Support: pinned cassettes, no posts, no sockets | concept | 9mm Luger |
| [L1](l1/) | Integrated Cassette Support: end bridges replace the posts | concept | 9mm Luger |
| [H1-E](h1-e/) | Twist-Capsule Box (from H1, Stackable Humidity-Controlled Storage System) | reference | 9mm Luger |

**H-series (humidity).** H1 compared five concepts. H1-C Band Cassettes became the production design (**v6** in
`models/v6/`); H1-A, H1-B and H1-D were retired and H1-E is kept as a reference in `h1-e/`. Everything H1 contained,
including the original H1-C files and the five-concept report, is preserved in commit
[`032227f`](https://github.com/luizschaly/cartridge-inserts/tree/032227f/prototype/h1), the last commit before the clean-up.

**L-series (load-bearing cassettes).** Can the v6 silica cassettes be the structural lifting and spacing elements of
the stack instead of the corner posts? L1–L3 start from v6 (H1-C) and keep its trays, look, capacities and box height.
L4 and L5 try substantially different stacking: the tray as its own crate (L4), and side spines that carry and lift
every layer (L5).

### L-series comparison (9mm Luger, 200 rounds)

| | H1-C (v6) | L1 | L2 | L3 | L4 | L5 |
|---|---|---|---|---|---|---|
| Supports between layers | 4 hex posts | 2 end bridges (no posts) | 3 pinned cassettes (no posts, no sockets) | 3 cassettes + 2 diagonal posts | none: built into each tray | 2 spines per stack |
| What carries the layer above | posts | bridge columns | cassette end blocks | cassettes (+ posts) | the tray's own corner columns | spine ledges (trays never touch) |
| Bearing area under layer 2 | 83.1 mm² | 247.8 mm² | 447.0 mm² | 332.7 mm² | 247.8 mm² | 62.0 mm² |
| Bearing extent (x × y) | 75.2 × 240.0 mm | 77.2 × 247.2 mm | 61.0 × 248.0 mm | 75.2 × 247.4 mm | 77.2 × 247.2 mm | 70.0 × 18.0 mm |
| Silica gel, 200 rounds | 30.3 g | 30.3 g | 25.4 g | 30.7 g | 30.3 g | 30.3 g |
| Plastic, 200 rounds | 289.0 g | 302.5 g | 296.8 g | 285.8 g | 307.0 g | 309.1 g |
| of which PETG (cassettes, bridges) | 29.7 g | 50.0 g | 43.1 g | 29.9 g | 7.9 g | 59.8 g |
| Printed pieces, 200 rounds | 18 | 14 | 14 | 16 | 8 | 16 |
| Part types | 5 | 4 | 6 | 5 | 4 | 7 |
| Trays | v5, unchanged | v5, unchanged | new (pins + bosses, no sockets) | v5, unchanged | new (bays and columns built in) | v5 with the notch floor opened |
| Box inner height, 200 rounds | 66.6 mm | 66.6 mm | 66.6 mm | 66.6 mm | 66.6 mm | 68.6 mm |
| Overlaps (100+100, 100+50, 50+50, with rounds) | none | none | none | none | none | none |

| Criterion | H1-C (v6) | L1 | L2 | L3 | L4 | L5 |
|---|---|---|---|---|---|---|
| Structural stability | 3 | 4 | 5 | 4 | 5 | 2 |
| Material efficiency | 4 | 3 | 3 | 5 | 3 | 3 |
| Printability | 5 | 2 | 4 | 5 | 4 | 4 |
| Modularity | 4 | 3 | 2 | 5 | 2 | 3 |
| Assembly | 3 | 4 | 4 | 4 | 5 | 2 |
| Packaging | 5 | 5 | 5 | 5 | 5 | 3 |
| Maintenance | 4 | 3 | 3 | 4 | 2 | 4 |
| Design quality | 4 | 3 | 3 | 4 | 4 | 3 |
| **Total (of 40)** | **32** | **27** | **29** | **36** | **30** | **24** |
| **Average** | **4.0** | **3.4** | **3.6** | **4.5** | **3.8** | **3.0** |

L3 scores highest: three times the bearing area of v6 over the full length, the lightest system, unchanged
trays, and it prints exactly like v6. L4 is the strongest and simplest to assemble (8 pieces per 200 rounds) but needs
new trays and fixes the silica bays in the tray. L2 is stiff but needs new trays and holds 16 % less silica; L1
removes all posts but is the hardest part to print; L5 lifts the whole stack out but holds each tray only at its
middle. Each iteration's README has the details.

## Layout

```
prototype/
  README.md                                  this file
  l1/                                        one folder per iteration: <series letter><number>, lowercase
    README.md                                identifier, objective, changes, calibers, status, limitations
    prototype.json                           the same facts for the viewer (optional but recommended)
    report.html                              optional: research, comparison, recommendation
    9mm-luger/                               one folder per caliber, named like the caliber ids in config.json
      a-base-tray/                           one folder per model: <letter>-<short-name>
        model.json                           name, summary, specs, parts and the views the viewer draws (optional)
        README.md                            optional
        9mm-luger_h1a_base-tray.stl          printed parts: <caliber>_<iteration><letter>_<part>.stl
        assembly/9mm-luger_h1a_silica.stl    extra pieces for the assembled/service views (fill, purchased parts, poses)
        renders/9mm-luger_h1a_iso.jpg        images; renders/<...>_thumb.jpg is the card picture in the viewer
```

Naming rules:

- Iteration folders: a series letter and a number (`h1`, `l1`, `l2`, … `l10`); a single model kept from an iteration can
  have its own folder (`h1-e`). Shown as L1, L2 … (or the `id` in `prototype.json`); sorted by name, newest first.
- Models inside an iteration: a letter and a short name (`a-base-tray`, `b-drawer-box`). The viewer shows `b-drawer-box`
  in `h2` as **H2-B · Drawer box** when there's no `model.json` to name it.
- Caliber folders use the ids from `config.json` (`9mm-luger`, `45-acp`, `38-tpc`, `357-mag`, `22-lr`, `308-win`); the viewer
  groups models by caliber and shows the caliber's name. A model can also sit straight in the iteration folder.
- Files: `<caliber>_<iteration><letter>_<part>.stl`, lowercase with hyphens, for example `9mm-luger_h2b_drawer-cover.stl`.
- Folders or files starting with `_` or `.` are ignored (use `_drafts/` for work in progress).

## Adding an iteration (L4, L5 …)

1. Create `prototype/l4/` with a `README.md` (copy the structure of [`l3/README.md`](l3/README.md)): identifier, design
   objective, changes from previous iterations, calibers, status, known limitations.
2. Add `prototype.json` (below). Without it the viewer still lists the iteration, titled from the README's first heading.
3. Add one folder per model with its STL files. That's enough for the viewer to show each part and all parts laid out.
4. Optional: add `model.json` for names, specs, an assembled view and a service view, and `renders/` images.
5. Commit and push to `main`. GitHub Pages republishes in a minute or two (the CDN can hold old files for up to 10 minutes),
   and the viewer's **Prototypes** list shows L4. The ↻ button in the list looks again.

Never change or delete the files of an earlier iteration; add a new one. To reuse a production part, reference it from
`model.json` (for example `../../../../models/v5/9mm-luger/9mm-luger_insert.stl`) instead of copying it.

## prototype.json

Every field is optional.

```json
{
 "id": "H2",
 "title": "Twist-Capsule Box, second round",
 "status": "in progress",
 "date": "2027-01-10",
 "revision": 1,
 "based_on": "H1-E Twist-Capsule Box",
 "objective": "What this iteration is for.",
 "changes": ["What changed from the previous iteration."],
 "calibers": ["9mm-luger"],
 "limitations": ["What is not done or not checked yet."],
 "report": "report.html",
 "recommended": "9mm-luger/a-capsule-box",
 "notes": "Anything else."
}
```

`status` drives the badge colour: *recommended, approved, released, chosen* show green; *in review, testing, pending*
amber; *concept, draft, in progress, planned* blue; *archived, superseded, rejected* grey. Any other word shows grey.
`recommended` is a model folder path inside the iteration.

## model.json

Every field is optional. Paths are relative to the model folder.

```json
{
 "code": "H1-E",
 "name": "Twist-Capsule Box",
 "caliber": "9mm-luger",
 "status": "recommended",
 "summary": "One or two sentences.",
 "specs": { "Silica gel": "43.5 g", "Added height": "+18.4 mm" },
 "parts": [
  { "file": "9mm-luger_h1e_box.stl", "name": "Box", "material": "PETG", "mass_g": 274.1, "size_mm": [90, 255, 85.03], "color": "#3B4550" }
 ],
 "views": {
  "assembly": { "name": "Assembled", "description": "Two layers as stored.", "items": [
   { "file": "9mm-luger_h1e_box.stl", "name": "Box", "color": "#3B4550", "at": [0, 0, 0], "role": "part" },
   { "file": "../../../../models/v5/9mm-luger/9mm-luger_insert.stl", "name": "Insert, layer 1", "color": "#7E8A94", "at": [2.5, 2.5, 18.4], "role": "product" }
  ] },
  "service": { "name": "Service", "items": [] }
 },
 "renders": { "iso": "renders/9mm-luger_h1e_iso.jpg" },
 "thumbnail": "renders/9mm-luger_h1e_thumb.jpg",
 "compare": { "product": "v5/9mm-luger", "variant": "insert", "layers": 2, "posts": true }
}
```

- `views`: each view is a list of STL files placed by a move (`at`, in mm; no rotation). The first view opens by default.
  The viewer adds **All parts, laid out** and one view per part from `parts` (or from the STL files in the folder).
- `role` sorts items into groups the viewer can hide: `part` (printed), `product` (production inserts and posts),
  `fill` (silica gel), `accessory` (cards, windows, purchased parts) and `context` (reference objects such as your
  existing box; hidden until ticked).
- `compare` names the current product shown next to the prototype in **Compare with current** (version/caliber id from
  `config.json`, variant, layers, posts). Without it the viewer uses the newest version of the model's caliber, 2 layers
  with posts.

## How the viewer finds prototypes

- **On GitHub Pages** it asks the GitHub API for the repository's file list (one request, cached for 2 minutes in the tab).
- **With `python3 -m http.server`** it reads the server's folder listings.
- **With Open folder… or a dropped folder** it uses the files you picked.

A folder with a `model.json` or with STL files is a model; `assembly/`, `renders/` and `parts/` belong to the model above
them. Missing or unreadable `prototype.json` or `model.json` files, empty iterations and missing STL files are reported in
the panel instead of stopping the viewer. Prototype links look like
`viewer.html#prototype/h1-e/9mm-luger/e-twist-capsule-box?view=service&cmp=product`.

The prototype files were generated from the CAD scripts that built the concepts (manifold3d); the STLs are the source of truth here.
