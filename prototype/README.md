# Prototypes

Design iterations that are not production models yet. Production models stay in [`models/`](../models) and are listed in
[`config.json`](../config.json); nothing in this folder changes them.

Every iteration gets its own folder and is never overwritten: H1 lives in `h1/`, the next round goes in `h2/`, then `h3/`,
and so on. The [viewer](https://luizschaly.github.io/cartridge-inserts/viewer.html#prototype) finds new folders by itself:
**adding an iteration means adding files, nothing else.** You don't edit the viewer or `config.json`.

| Iteration | Title | Status | Calibers |
|---|---|---|---|
| [H1](h1/) | Stackable Humidity-Controlled Storage System | in review | 9mm Luger |

## Layout

```
prototype/
  README.md                                  this file
  h1/                                        one folder per iteration: h1, h2, h3 ... (lowercase)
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

- Iteration folders: `h` + number (`h1`, `h2`, … `h10`). Shown as H1, H2 …; sorted by number, newest first.
- Models inside an iteration: a letter and a short name (`a-base-tray`, `b-drawer-box`). The viewer shows `b-drawer-box`
  in `h2` as **H2-B · Drawer box** when there's no `model.json` to name it.
- Caliber folders use the ids from `config.json` (`9mm-luger`, `45-acp`, `38-tpc`, `357-mag`, `22-lr`, `308-win`); the viewer
  groups models by caliber and shows the caliber's name. A model can also sit straight in the iteration folder.
- Files: `<caliber>_<iteration><letter>_<part>.stl`, lowercase with hyphens, for example `9mm-luger_h2b_drawer-cover.stl`.
- Folders or files starting with `_` or `.` are ignored (use `_drafts/` for work in progress).

## Adding an iteration (H2, H3 …)

1. Create `prototype/h2/` with a `README.md` (copy the structure of [`h1/README.md`](h1/README.md)): identifier, design
   objective, changes from previous iterations, calibers, status, known limitations.
2. Add `prototype.json` (below). Without it the viewer still lists the iteration, titled from the README's first heading.
3. Add one folder per model with its STL files. That's enough for the viewer to show each part and all parts laid out.
4. Optional: add `model.json` for names, specs, an assembled view and a service view, and `renders/` images.
5. Commit and push to `main`. GitHub Pages republishes in a minute or two (the CDN can hold old files for up to 10 minutes),
   and the viewer's **Prototypes** list shows H2. The ↻ button in the list looks again.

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
`viewer.html#prototype/h1/9mm-luger/e-twist-capsule-box?view=service&cmp=product`.

The H1 files were generated from the CAD scripts that built the concepts (manifold3d); the STLs are the source of truth here.
