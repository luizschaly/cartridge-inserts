# H1-E · Twist-Capsule Box (reference)

| | |
|---|---|
| Identifier | **H1-E** (from iteration H1, revision 1, 2026-12-17) |
| Status | Reference: kept for comparison, not in development |
| Calibers | 9mm Luger |
| Based on | v5 · 9mm Luger insert (P2 Forge, 100 rounds) and its hex stack posts |
| Model | [Twist-Capsule Box](9mm-luger/e-twist-capsule-box/) |
| Report | [report.html](report.html): the H1 research, all five concepts, comparison and recommendation (historical) |
| View in 3D | [viewer → Prototypes → H1-E](https://luizschaly.github.io/cartridge-inserts/viewer.html#prototype/h1-e) |

## Why it is here

H1 (Stackable Humidity-Controlled Storage System) compared five concepts. **H1-C Band Cassettes was promoted to
production as v6** (see the [main README](../../README.md#v6-h1-c-current-default)); H1-A Base Tray, H1-B Drawer Box
and H1-D End Chimneys were retired. H1-E stays as the reference for a sealed box with serviceable desiccant: a new
printed box with three round silica capsules in a sealed floor plenum, each twisting out from underneath (bayonet +
O-ring) without opening the lid, and a plug lid with a window over a humidity indicator card.

The model files are exactly as they were in H1. Every H1 concept as reviewed (including the original H1-C files) is
preserved in the git tag [`h1-concepts`](https://github.com/luizschaly/cartridge-inserts/tree/h1-concepts/prototype/h1).

## Known limitations

- 9mm Luger only.
- Not printed or tested yet. Seal fit (cord groove, O-rings), the bayonet turn and the silica figures are calculated, not measured.
- Silica figures assume the compartment is filled to 85 % with beads at 0.70 g/cm³.

## Printing notes

PETG for the box, lid, capsules and covers (0.4 mm nozzle, 0.2 mm layers, 4 perimeters on box walls). Part STLs sit on
z = 0 in their assembled orientation: print the box and capsules as they are, and turn the lid and covers top-down.
Regenerate the silica beads, not the parts: PETG softens near 70–80 °C.
