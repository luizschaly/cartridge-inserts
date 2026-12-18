# F1 · Foam inserts, five ways

**[Open in the viewer →](https://luizschaly.github.io/gun-3d-accessories/viewer.html#foam-cartridge-inserts/prototype)**

| | |
|---|---|
| Identifier | F1, revision 1 (2026-12-18) |
| Based on | Cartridge inserts **v8**, 9mm Luger: 85 × 250 mm, 100 holes in the same positions, finger notches, caliber pocket, v8 silica cassettes |
| Objective | The same insert made from foam, or with a foam layer, with tighter holes |
| Status | Concept: nothing printed, cut or cast yet |
| Built by | [`../../generator/build_f1.py`](../../generator/build_f1.py) |

## What "tighter" means here

v8 holes are 10.96 mm hexagons, 1.0 mm over the 9.96 mm rim, so rounds drop in loosely. Foam can take holes **smaller
than the rim**: it gives way as the round goes in and closes round it, so the rounds sit snug and don't rattle. How much
smaller depends on the material, and nobody has published numbers for 9mm in these foams, so every value below is a
**starting point** (an engineering assumption), bracketed by a fit strip:

| Concept | Material | Hole as drawn | Fit strip (5 holes) |
|---|---|---|---|
| A | closed-cell PE (XLPE) or EVA sheet, cut | Ø 8.96 (rim − 1.0) before kerf | 8.36 · 8.66 · 8.96 · 9.26 · 9.56 |
| B | foaming TPU, printed | Ø 9.66 (rim − 0.3) | 9.06 · 9.36 · 9.66 · 9.96 · 10.26 |
| C | closed-cell PE or EVA pad, cut | Ø 8.96 (rim − 1.0) before kerf | 8.36 · 8.66 · 8.96 · 9.26 · 9.56 |
| D | silicone foam, cast round pins | Ø 9.36 (rim − 0.6) | 8.76 · 9.06 · 9.36 · 9.66 · 9.96 |
| E | TPU 95A rings 0.9 mm thick | Ø 9.76 (rim − 0.2) | 9.36 · 9.56 · 9.76 · 9.96 · 10.16 |

Cut or print the strip from the same material with the same settings, push a round into each hole by hand and pick the
smallest hole that takes it without tearing and lets it lift out easily. Change `FIT` in the build script to that size
and rebuild. Laser and knife cuts widen a hole by the kerf (0.2–0.6 mm reported for EVA), which is why the cut concepts
start smaller.

## The five concepts

```
A  sheet foam        ███ foam ███████████████   two glued sheets, no printing, one layer only
B  foamed TPU        ▓▓▓ printed soft v8 ▓▓▓▓   one print, v8 stacking kept
C  v8 + foam deck    ░░░ PLA v8 ░░░ + ███ pad   rigid tray, 6.35 mm foam pads drop in on top
D  cast foam         ░░ PETG carrier ░░ + ███   pour, press pin plate, cure, pull
E  ring lattice      ○○○ TPU 95A rings ○○○○○○   any TPU, no foaming filament
```

| | A · Sheet foam | B · Foamed TPU | C · v8 + foam deck | D · Cast foam | E · Ring lattice |
|---|---|---|---|---|---|
| Hole drawn | 8.96 | 9.66 | 8.96 (pad) | 9.36 | 9.76 |
| Printed | nothing | 143 cm³ foaming TPU, 117–135 g | 101 g PLA tray (v8: 126.9 g) | 69 g PETG carrier + 124 g reusable pin plates | 99 cm³ TPU 95A, about 121 g |
| Foam | 218 cm³ sheet | (the print) | 65 cm³ sheet, 2 pads | 130 cm³, about 31 g of Soma Foama 15 | (the lattice) |
| Thinnest foam | 2.0 mm | — | 2.1 mm | — | 0.9 mm rings |
| Stacks on v8 cassettes | no | yes, load untested | **yes, as v8** | **yes, as v8** | yes, load untested |
| Silica cassettes | v8, in pockets | v8 | v8 | v8 | v8 |
| Tools needed | laser, drag knife or craft knife | printer that foams TPU (hot end to 250 °C) | printer + knife or laser | printer, silicone foam, scale | printer with a flexible-filament extruder |
| Worn holes | recut the sheet | reprint | **swap the pads** | recast in the same carrier | reprint |

Masses are CAD volume × a density: PLA 1.24 and PETG 1.27 g/cm³ (the repository's values), Filaflex Foamy 0.81–0.95
g/cm³ printed at 80–90 % flow, varioShore TPU 1.22 g/cm³ unfoamed (used for E's generic TPU 95A; check your spool),
Soma Foama 15 at its 240 kg/m³ free-rise density. Foam sheet densities aren't given: they vary by grade and supplier.
v8's own clash check passes for B–E: two stacked layers with cassettes overlap nowhere and the bosses clear the holes.
(For B and E it reports the tray overlapping the stand-in rounds: that is the tighter fit, 5356 and 3631 mm³ per tray.)

**A · Sheet foam, cut.** Two sheets cut from the SVG files (red: cut, black: engrave) and glued with an adhesive made for
PE/EVA foam: a 3.2 mm (1/8 in) base with the caliber name, a 12.7 mm (1/2 in) hole sheet with pockets for the v8
cassettes (the end pockets open at the ends). The foam sides are smooth: v8's grip flutes are left out. 15.9 mm tall
against v8's 14.96. Cheapest and softest; it can't carry a layer above it, so it's the top or only layer.

**B · Foamed TPU, printed.** The v8 tray, unchanged except for round tight holes and no knurl, printed in a foaming TPU:
the filament expands as it leaves the hot nozzle, and flow is turned down to match. One print, every v8 feature kept.

**C · v8 tray + foam deck (recommended).** The v8 tray as printed now, with a 6.45 mm recess over each hole block (1.2 mm
printed wall round it); a 6.35 mm (1/4 in) foam pad with the tight holes drops in, 0.25 mm smaller than the recess per
side. Under the pad the tray keeps v8's 10.96 mm hex holes, so the foam does all the gripping and the PLA does all the
carrying. Pads can also be printed in foaming TPU (6.35 mm tall, same outline).

**D · Cast silicone foam.** The carrier (v8 with the hole blocks opened up to the 1.6 mm floor) is the mould and stays in
the insert. A 45° lip round the top of each cavity keeps the cured foam in. The pin plate (hollow pins, Ø 9.36) presses
on from above; a tip on each pin goes through the floor opening and locates it, vents between the pins let air and
excess foam out, and tabs at the sides pull it off. Soma Foama 15 rises about 4×, so a quarter of the cavity volume is
mixed. The holes come out smooth and every one the same.

**E · TPU ring lattice.** "Printed foam" made from geometry: each hole is a 0.9 mm ring of ordinary TPU 95A, joined to its
neighbours and the walls by 1.0 mm spokes, open in between. The rings flex instead of the material foaming, so any
TPU prints it. Solid v8 end bands, caliber pocket and pins. (A gyroid lattice was tried first: about 2 million triangles
for one block at a 0.5 mm edge, too heavy for the files and the viewer, so the rings replaced it.)

## Recommendation

**Start with C.** It changes v8 least: the rigid tray still carries the stack and the cassettes, a 6.35 mm sheet of
closed-cell foam is cheap, and the tight fit is tuned by recutting pads, not reprinting trays. **D** gives the best
holes if casting is an option; **A** is the quickest way to try foam at all (one layer, no printing). B and E are
worth a fit strip each, but whether a soft tray carries the layers above it needs a test before trusting them in a stack.

## Research and sources

- Closed-cell polyethylene (XLPE) is the usual choice for gun and ammo case inserts; open-cell polyurethane holds moisture.
  [Crate Club: foam in gun cases](https://crateclub.com/blogs/loadout/what-type-of-foam-is-used-in-gun-cases-a-comprehensive-guide-to-foam-choices-for-firearm-protection) ·
  layered closed-cell tool-control foam: [FastCap Kaizen foam](https://fastcap.com/product/kaizen-foam?cat=28)
- Laser cutting EVA and PE foam, kerf and settings: [ULS: EVA foam](https://www.ulsinc.com/materials/eva-foam) ·
  [xTool: laser cut foam](https://www.xtool.com/blogs/xtool-academy/laser-cut-foam-1) ·
  [Thunder Laser: laser cut foam](https://www.thunderlaserusa.com/blog/laser-cut-foam) ·
  [Keyence: laser cutting foam](https://www.keyence.com/products/marker/laser-marker/resources/laser-marking-resources/laser-cutting-foam.jsp).
  Guidance on laser-cutting polyethylene foam differs between sources: check the sheet's safety data sheet, and never
  laser foam that contains PVC.
- Foaming TPU: [colorFabb varioShore TPU](https://colorfabb.com/varioshore-tpu) and
  [how to print it](https://colorfabb.com/nl/how-to-print-with-varioshore-tpu) (unfoamed 92A at 190–200 °C, foams from
  about 230 °C) · [CNC Kitchen test](https://www.cnckitchen.com/blog/testing-colorfabb-varioshore-tpu-foaming-3d-printing-filament) ·
  [Recreus Filaflex Foamy](https://recreus.com/en/products/filaflex-foamy) and its
  [datasheet](https://cdn.shopify.com/s/files/1/0413/1065/0535/files/FILAFLEX_FOAMY___TECHNICAL_DATA_SHEET___TDS___2023.pdf)
  (78A at 1.05 g/cm³ unfoamed; 65A at 0.945 g/cm³ and 61A at 0.814 g/cm³ printed at 90 % and 80 % flow, 250 °C).
- Silicone foam: [Smooth-On Soma Foama 15](https://www.smooth-on.com/products/soma-foama-15/) (240 kg/m³, about 4×
  expansion) · [Soma Foama 25](https://www.smooth-on.com/products/soma-foama-25/) (400 kg/m³, firmer) ·
  [technical bulletin](https://www.smooth-on.com/tb/files/SOMA_FOAMA_TB.pdf).
- Lattices in TPU as a foam substitute: [Frontiers in Bioengineering, 2024](https://frontiersin.org/journals/bioengineering-and-biotechnology/articles/10.3389/fbioe.2024.1432587/pdf).
- Considered and not used: foaming PLA ([colorFabb LW-PLA](https://colorfabb.com/media/datasheets/tds/colorfabb/TDS_E%20ColorFabb%20LW-PLA-HT.pdf),
  [Polymaker LW-PLA](https://cdn.shopify.com/s/files/1/0548/7299/7945/files/PolyLite_LW-PLA_TDS_US_5.1.pdf), about
  0.4–0.5 g/cm³ foamed) is light but stays rigid, so it can't take tighter holes.

## Files

```
f1/
  prototype.json, README.md
  _shared/                     v8 cassettes (copied unchanged) and stand-in rounds for the assembled views
  9mm-luger/
    a-sheet-foam/              base and hole sheets (STL + SVG), fit strip
    b-foamed-tpu/              insert, fit strip
    c-foam-deck/               tray, front and back pads (STL + SVG), fit strip
    d-cast-foam/               carrier, cast foam (for the viewer), two pin plates, fit cup and pin bar
    e-ring-lattice/            insert, fit strip
```

STL files are in their print or cut pose (pin plates and the fit pin bar are turned plate-down). The SVG files are 1:1 in
millimetres.
