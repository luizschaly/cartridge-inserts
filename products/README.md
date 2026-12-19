# Products

One folder per product. Each is self-contained: its models, its notes and the code that builds it. Nothing in one
product's folder changes another.

## Adding a product

1. Make a folder `products/<id>/`, with a short lowercase id (`display-block`, `cover-plate`).
2. Put the STL files in `products/<id>/models/<version>/…` and write `products/<id>/config.json` (below) and a
   `README.md`.
3. Add it to [`../products.json`](../products.json): `{"id": "<id>", "name": "…", "path": "products/<id>/", "summary": "…"}`.
   The first product in the list is the one the viewer opens by default. `"legacy_links": true` marks the product
   that addresses without a product id (links made before the product menu) open.
4. Run `python3 tools/viewer_meshes.py` from the repository root, so the viewer gets the small copies of the models.
5. Push. The viewer's product menu lists it; its address starts with `#<id>/`.

Design iterations go in `products/<id>/prototype/` and show up under **Prototypes** by themselves; see
[`cartridge-inserts/prototype/README.md`](cartridge-inserts/prototype/README.md) for the layout. A product with
prototypes only has a `config.json` without `versions`: the viewer then opens it on its prototypes and hides **Current
models**.

## `config.json`

The smallest config the viewer can show: versions, newest first, each with the models of its button row. Paths are
relative to the product folder.

```json
{
  "versions": {
    "v1": {
      "title": "first release",
      "version": "1.0",
      "items": [
        {
          "id": "small",
          "name": "Small",
          "color": "#3E6FB0",
          "files": {"main": "models/v1/small.stl"},
          "parts": [{"file": "models/v1/small_lid.stl", "name": "Lid", "at": [0, 0, 20], "color": "#C98A2A", "flip": true}],
          "specs": {"Size": "60 × 40 × 20 mm", "Material": "PETG"},
          "mass_g": {"insert": 18.2},
          "note": "Optional line under the specs."
        }
      ]
    }
  }
}
```

- `color` is `#rrggbb`. `parts` are drawn with the main model; `at` moves a part (mm) and `flip` turns a part that is
  stored in its print pose (upside down) over about X. `specs` fills the info panel, `mass_g.insert` adds a mass line.
- Everything else is optional. The cartridge inserts' config uses more fields (calibers, layers, cassettes, hole
  positions, print estimates) that switch on the viewer's stacking, rounds and print planner controls; a product
  without them simply doesn't show those controls.
- `split` (optional, per item) adds the **Split in half** switch: the tray drawn as two halves instead of the whole.
  `files.half` is one half printed twice (the viewer turns the second copy 180° about `turn_about`, `[x, y]`), or
  `files.front` and `files.back` are two different halves. `mass_g` (`half`, or `front` and `back`), `size_mm`,
  `assembly` and `print_estimate` (as the item's own, per half) fill the info panel and the planner. `joining`
  (optional) is the second half's moves from apart to joined, `[[x, y, z], …, [0, 0, 0]]` in mm, for the animation.
- `inherits` (optional, per version): `"inherits": "v8"` makes each item of the version list only what differs from the
  item with the same `id` in that version. A key given replaces the inherited one; a key set to `null` removes it. Keys
  of the version itself (`title`, `stacking`, …) are not inherited. The viewer and `tools/configlib.py` resolve it the
  same way. Use it only on a version the generators never rewrite, or one whose generator writes both (cartridge
  inserts v10 inherits from v8, whose trays it uses). Remove a version only after no other version inherits from it.
- File paths are relative to the product folder and may lead into another product's (`../cartridge-inserts/models/v8/…`):
  `tools/dedupe.py` stores a byte-identical file once and points every config at that copy. Run it after a generator.
- **▶ Animate** builds an assembly animation from these fields by itself: each layer's insert (or halves), `post`s,
  `parts`, rounds (`holes`), cassettes and lids drop in, layer by layer. Nothing to add.
- `light_deck` (per item; the foam inserts v2): `{posts, post_diameter_min, floor, saves_g}` adds an **Under the pads**
  row to the info panel for a tray with nothing under its foam pads but the floor and posts.
- More for products that aren't trays (the cartridge slider uses them all):
  - `"variants": {"insert": "Standard drawer", "insert_foam": "Foam drawer"}` at the top of the config names the
    variant menu's entries: each key is a `files` key holding a main model.
  - `"unit": "Box"` at the top: what one item is called in the layer menu and the planner (default: tray).
  - In `parts`: `"variants": [...]` draws a part only with those variants; `"stand": true` lays down a part stored
    standing on its end (as for prototypes); `"with_drawer": true` moves it with the main model when the drawer is open.
  - `"open": [x, y, z]`: how far the main model slides out; adds the **Drawer open** switch (the top item of a stack).
  - `"variant_specs": {"<variant>": {label: text}}`: info panel lines that replace or add to `specs` for that variant.
  - `"print_parts": [{name, time, g, variants, once, mat}]` and `"print_source"`: the planner's parts per item (`once`:
    one for the whole order, like a fit test; `mat: "foam"` with `area_cm2` and `thickness` for a cut foam pad;
    `mat: "petg"` for a PETG part, totalled apart from the PLA); `"silica_g"`: silica gel per item (planner);
    `"stack_extra"`: mm a stack adds on top of `layer_pitch` × items (ribs).
  - `"animations": [{name, variants, items, steps}]`: **▶ Animate** plays the first one for the chosen variant instead
    of building an assembly. Items and steps as in a prototype's `model.json` (see
    [`cartridge-inserts/prototype/README.md`](cartridge-inserts/prototype/README.md)), with files relative to the
    product folder; an item `{"id": "rounds", "rounds": true, "at": [...]}` is the stand-in rounds of `holes`.
