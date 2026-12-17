# Design Audit: Cartridge Insert Collection (v2.4)

*Audit date: 2026-12-16. No models were changed during this audit.*

**Method:** every STL in `models/` was loaded and measured directly: mesh slices, wall distances, overhang and bridge areas, bed contact, and top-face features. The measurements were then cross-checked against the generator specs. The scripts and raw numbers came from the audit session, and the figures in `docs/audit/` are drawn from real mesh slices.

Every finding below is tagged by type:
- **[Measured]**: objectively verified on the CAD files.
- **[Derived]**: follows from measured values plus a stated assumption.
- **[Opinion]**: a subjective design judgement.

---

## 1. Overview of the current collection

| | 9mm Luger | .45 ACP | .38 TPC | .22 LR | .308 Win |
|---|---|---|---|---|---|
| Grid (cols × rows), minus notch holes | 5×18 − 4 | 5×16 − 4 | 5×18 − 4 | 7×20 − 4 | 5×16 − 4 |
| **Capacity** | 86 | 76 | 86 | 136 | 76 |
| Insert height | 14.96 | 16.18 | 14.44 | 13.03 | 31.60 |
| Hole Ø (measured) | 10.96 | 13.19 | 10.96 | 8.06 | 13.01 |
| Min wall between holes (measured) | 2.63 | **2.06** | 2.63 | 3.03 | 2.26 |
| Hole pitch x / y | 15.91 / 13.59 | 15.35 / 15.25 | 15.91 / 13.59 | 11.09 / 12.31 | 15.40 / 15.27 |
| Mass, standard / ridged (PLA, solid) | 135 / 138 g | 145 / 148 g | 131 / 134 g | 134 / 137 g | 255 / 261 g |
| STL size / triangles (standard) | 5.7 MB / 114k | 4.5 MB / 90k | 5.7 MB / 115k | 8.0 MB / 159k | 4.6 MB / 92k |
| Bed contact | 61 % | 72 % | 61 % | 57 % | 71 % |

**Shared by every caliber:**
- an 85 × 250 mm envelope, sized for a 90 × 255 mm box with an assumed 2 mm wall and 0.5 mm clearance per side;
- 1.0 mm top and 0.4 mm bottom chamfers;
- R 1.5 mm corners;
- finger notches 22 × 10 mm at mid-length on both long sides;
- a hex-dimple texture on the top deck;
- the caliber name engraved on both short ends;
- a cored underside (1.2 mm tubes, 2.0 mm skin, 2.0 mm deck);
- loose stacking posts in the 4 corner holes.

**Confirmed healthy [Measured]:**
- All 15 meshes are watertight.
- Measured hole diameters match the spec.
- Tube walls are 1.19 mm, as designed.
- Long-side skin is 2.0 mm.
- The widest bridge is 10.7 mm, and no steep overhangs exist on the standard variant (12–51 mm²).
- Bed contact is 57–72 %.
- The ridged variant reaches exactly the same 85.0 mm envelope as the standard one.
- The stacking interference check from v2.2 still passes.

![sections](audit/fig1_sections_9mm.png)

---

## 2. Model-by-model analysis

### 2.1 Findings that apply to every model

| # | Finding | Type | Evidence |
|---|---|---|---|
| F1 | **The caliber can't be identified from above while the insert is in its box.** The top face has no text (only hole loops and the outline at z = H − 0.45), and the labels sit on the short end faces, which face the box walls. Color is the only cue. | Measured | Fig. 2 |
| F2 | **The label engraving thins the end walls to 1.40 mm.** That's below the 2.0 mm skin standard; the 0.6 mm engraving cuts into the 2.0 mm cored skin. Long sides measure 2.0 mm. | Measured | Fig. 1, middle |
| F3 | **The texture is too fine for FDM.** About 2,550–2,620 dimples per deck, 0.3 mm deep and about 1.2 mm across. At 0.2 mm layers that's 1–2 layers, so it will print as faint, inconsistent stipple. It also accounts for roughly a third of each mesh's triangles, and tiny pits collect dust and residue. | Derived (layer height) | mesh slice at H − 0.12 |
| F4 | **The hole grid isn't square on three calibers.** Pitch x/y is 1.17 on 9mm and .38 TPC and 0.90 on .22 LR (about 1.0 elsewhere). Holes are spread to fill the field, so the grid looks visibly stretched and differs between calibers. | Measured | Fig. 3 |
| F5 | **Capacities are irregular counts:** 86 / 76 / 136. Ammunition is sold in 20 / 50 / 100, so counting and inventory take effort (86 = 1.72 boxes of 50). The 4 holes removed for the notches cause most of this. | Measured / Opinion | Fig. 3 |
| F6 | **The end margin is only 3.9 mm** (hole edge to end face), against 5.2 mm on the sides. There's no room at the ends for a top label, index marks or a grip feature. | Measured | |
| F7 | **The R 1.5 mm corners could clash with the real box.** Molded boxes usually have larger inside corner radii. The insert's corners are its tightest point, and the box's wall thickness, corner radius and inside height are all unverified. | Derived | standards.json |
| F8 | **Label wording is inconsistent.** "9MM" has no case designation, while the others do (".45 ACP", ".308 WIN"); "9MM" alone is ambiguous between 9×19, 9×18 and 9×21. | Measured | calibers.json |
| F9 | **.38 TPC dimensions are still provisional.** The rim and overall length are derived from the 9mm parent case. | Measured | calibers.json |

### 2.2 Standard vs ridged variant

| # | Finding | Type |
|---|---|---|
| F10 | **The ridges overhang more than 45°.** The ridged variant has 730–770 mm² of overhang steeper than 45°, against 12–51 mm² on the standard one. That's the lower half of each half-round ridge, and it will droop slightly on the underside. | Measured |
| F11 | **Inside the box, the ridges can't do their job.** They end 15 mm from the notch centre, so the notch (the only place fingers can reach) has no grip feature. The rest of each ridge sits 0.5 mm from the box wall, out of reach. | Measured / Derived |
| F12 | Apart from that, the two variants are consistent: same holes, labels, notches and stacking. The ridged body is 2.4 mm narrower, so its cored skin follows it inward. | Measured |

### 2.3 Caliber-specific notes

- **9mm / .38 TPC:** these are geometrically identical except for height (0.52 mm) and post length (1.15 mm). Their posts have the same diameter and are unlabeled, so they're easy to mix up. Swapping them is harmless (the tip clearance stays ≥ 0.85 mm), but it's still unlabeled clutter. [Measured]
- **.45 ACP:** the thinnest wall between holes in the collection, 2.06 mm, close to the 2.0 mm rule. [Measured]
- **.22 LR:** the only 7-column layout, so its rows don't group by 5 like the other calibers. It has the densest top (65.5 % solid deck) and the biggest STL (8 MB). [Measured]
- **.308 Win:** at 31.6 mm, more than twice as tall as the others, and it needs 72.7 mm of inside box height to hold rounds. A 3-layer stack is 222 mm tall. Its tall end faces carry a 6 mm label, the same size as the 13 mm-tall .22 LR, which looks undersized. [Measured / Opinion]
- **Stacking posts:** they're loose parts with no marking and no place to keep them, and each stacked layer gives up its 4 corner holes. [Measured / Opinion]

![top view](audit/fig2_top_view_in_box.png)
![consistency](audit/fig3_consistency.png)

---

## 3. Internet research: comparable products

I couldn't download product photographs, because this environment's network blocks image and retail hosts. Each reference below links to the page with its photos, and the figures in this report are drawn from our own CAD files.

| Product / system | Relevant features (from listings and documentation) | Link |
|---|---|---|
| **MTM Case-Gard P-100 flip-top** | 100-round counts; caliber marked on the box; textured, scuff-resistant surface; stackable; load-data label | [Scheels](https://www.scheels.com/p/26057-P-100-3-10/) · [Tractor Supply](https://www.tractorsupply.com/tsc/product/mtm-9mm-380-caliber-flip-top-polypropylene-ammo-box-holds-100-rounds-clear-red) |
| **MTM ammo-can trays / Ammo Crate** | Removable trays with fold-down handles that stack; crates with molded-in stacking ridges; O-ring dust/water seal | [Gun Digest](https://gundigest.com/gear-ammo/getting-your-ammo-in-order-with-the-mtm-metal-ammo-can-tray/amp) · [Guns.com](https://www.guns.com/news/review/gear-review-organize-your-ammo-stash-with-mtms-ammo-crates) |
| **Berry's 50-round hinged boxes** | Clear lid with a label inside, so the ID shows from above; 50-round counts; polypropylene | [Graf's](https://www.grafs.com/catalog/product/productId/78220) |
| **3D-printed ammo-can tray systems (MakerWorld)** | Counts sized to fill a can; spacer for the can floor; PETG recommended, ASA for heat (car trunk) | [MakerWorld .308 tray system](https://makerworld.com/models/2858056) · [MakerWorld](https://www.makerworld.com/en/models/2582107) |
| **ANSI/SLAS microplate standard** | Standard footprint; R 3.18 mm corners; A1 corner chamfer for orientation; alphanumeric well positions | [SLAS standards](https://slas.org/education/ansi-slas-microplate-standards/) · [Footprint PDF](https://slas.org:443/SLAS/assets/File/public/standards/ANSI_SLAS_1-2004_FootprintDimensions.pdf) |
| **JEDEC matrix trays** | 45° chamfered "pin 1" corner as an orientation cue; side scallop to lock orientation; stack only within the same family | [TopLine JEDEC tray guide](https://topline.tv/JEDEC_Tray.html) · [WikiChip](https://en.wikichip.org/wiki/jedec_tray) |
| **Gridfinity** | Open modular standard; stacking lip; label shelf/tab; magnets | [Gridfinity spec (Printables)](https://www.printables.com/model/417152-gridfinity-specification) · [gridfinity.xyz](https://gridfinity.xyz/specification/) |
| **Thermo reversible microtube rack** | Alphanumeric grid; lid that protects contents and lets racks stack; several colors | [Thermo Fisher](https://thermofisher.com/order/catalog/product/8670) |
| **Bel-Art Switch-Grid rack** | One frame with interchangeable, color-coded grid inserts | [Avantor](https://www.avantorsciences.com/us/en/product/9898642/sp-bel-art-switch-grid-test-tube-racks-bel-art-products-a-part-of-sp) |
| **Two-tone Kaizen / shadow foam** | Contrasting under-layer shows at a glance which positions are empty | [FastCap](https://fastcap.com/product/kaizen-foam?cat=28) · [Creative Safety Supply](https://www.creativesafetysupply.com/foam-tool-kits) |
| **Systainer T-Loc** | Stack-and-couple system; dimples in lid and base hold inserts in place | [Pro Tool Reviews](https://www.protoolreviews.com/?p=107574) |
| **Slicer fuzzy skin** | Wall-only texture from the slicer; not applied to top surfaces | [Prusa help](https://help.prusa3d.com/en/article/fuzzy-skin_246186/) |

## 4. Comparison with existing products

| Capability | Ours (v2.4) | Commercial or reference practice | Gap |
|---|---|---|---|
| ID visible from above | ✗ (color only) | Berry's: label visible through the lid; MTM: caliber marking | **Yes**, F1 |
| Round, countable capacity | ✗ (86 / 76 / 136) | 20 / 50 / 100 (MTM, Berry's) | **Yes**, F5 |
| Position indexing / counting aids | ✗ | Microplates and tube racks: alphanumeric grid | Yes |
| Orientation cue | ✗ (symmetric) | SLAS / JEDEC corner chamfer | Yes (small) |
| Stacking | ✓ loose posts | Lids or molded ridges that stack (Thermo, MTM) | Partial: loose parts, unmarked |
| Dust protection | Relies on the outer box | Lid or O-ring (MTM, Thermo) | Box-dependent |
| Grip / handling | ✓ notches; ridges not reachable in the box | Handles on removable trays (MTM) | Partial, F11 |
| Surface finish | Fine dimples, likely to print poorly | Molded scuff-resistant texture (MTM) | Yes, F3 |
| Material guidance | PLA | PETG / ASA for heat (MakerWorld makers) | Yes |
| Customizable label | ✗ | Load labels (MTM, Berry's), label tabs (Gridfinity) | Yes |
| Material efficiency | ✓ cored, ~45 % saved | Molded thin-wall parts | On par |
| Consistent family system | ✓ shared envelope and rules | Gridfinity, Systainer | Strength |

---

## 5. Missing features and opportunities

The feature list stays within storage and presentation, and nothing here touches how cartridges are held or removed. Usefulness, complexity and visual impact are rated U / C / V, from 1 (low) to 5 (high).

| Feature | U | C | V | Fit with the current design |
|---|---|---|---|---|
| ID band on the top deck, between the notches | 5 | 2 | 5 | Excellent: the notch already breaks the grid there |
| Round capacities + square pitch | 4 | 2 | 4 | Layout change only |
| Two-tone print (color change at H − 0.6 mm) | 4 | 1 | 5 | No geometry change |
| Row and count index ticks (every 5 rows) | 4 | 2 | 3 | Fits in the 5.2 mm side margin |
| Orientation corner chamfer | 2 | 1 | 3 | Trivial |
| Larger corner radius (R 3–4) + box-fit inputs | 4 | 1 | 2 | Trivial, adds safety |
| Coarser, printable texture, or a smooth deck | 4 | 1 | 3 | Simplifies the mesh |
| Ridge rework (45° profile, grip inside the notch) | 3 | 2 | 2 | Contained to the ridged variant |
| Marked, color-keyed posts | 3 | 1 | 2 | Trivial |
| Swappable label tab (load notes) | 2 | 3 | 3 | Needs the ID band |
| Stack lid / dust cover that sits on the posts | 2 | 2 | 2 | Overlaps with the outer box |
| Universal frame + caliber grid plates | 2 | 4 | 3 | Risk of over-engineering |

---

## 6. Prioritized recommendations

### High priority

**H1. Top-visible caliber ID band.**
1. *Change:* make a 16–20 mm smooth band across the deck between the two finger notches. Remove the remaining middle-row holes there (H2 rebalances the capacity). Engrave or emboss the caliber name and the capacity, e.g. "9MM LUGER · 80".
2. *Problem:* F1, the insert can't be identified inside the box.
3. *Benefit:* it's identifiable at a glance in a box or a stack. The band also becomes the family's visual signature, and with two-tone printing (M1) the name reads strongly.
4. *Trade-off:* about 3–6 holes per caliber, offset by the H2 layout.
5. *Applies to:* all 10 inserts.
6. *Reference:* Berry's ID visible through the lid; MTM caliber marking.

**H2. Square pitch and round capacities ("rows of five").**
1. *Change:* use one square pitch per caliber (the larger of the two minimums) and centre the grid. Pick rows so capacity is a retail multiple, and give the leftover length to the H1 band and the end margins.
2. *Problem:* F4 (stretched grids), F5 (86 / 76 / 136), F6 (3.9 mm end margins).
3. *Benefit:* easy counting, a uniform look across calibers, and room for the ID band. Feasibility check: square pitch = hole Ø + 2.0 mm wall, an 18 mm band, and outer-column holes kept clear of the notches with ≥ 1.6 mm of wall (all checked by calculation; final layouts get verified when modeled):

   | Caliber | Current | Option A (with ID band) |
   |---|---|---|
   | 9mm / .38 TPC | 86 | **80** (5 × 16) |
   | .45 ACP | 76 | **70** (5 × 14) or 60 |
   | .22 LR | 136 | **100** (5 × 20), 120 (6 × 20), or 140 (7 × 20, today's density) |
   | .308 Win | 76 | **60** (5 × 12 = 3 × 20) or 70 (5 × 14) |

4. *Trade-off:* fewer rounds per insert, 7–36 depending on caliber.
5. *Applies to:* all 10 inserts. Posts are unaffected.
6. *Reference:* MTM 100-round and Berry's 50-round counts; microplate grid regularity.

**H3. Make the box fit explicit, and soften the corners.**
1. *Change:* treat the box's wall thickness, inside corner radius and inside height as measured inputs. Raise the insert corner radius to about R 3.2 (the SLAS microplate figure), and print a "fit check" table of the inside height each caliber needs, single and stacked.
2. *Problem:* F7.
3. *Benefit:* avoids a 130–260 g print that doesn't drop into the box.
4. *Trade-off:* none measurable; the corner-hole clearance stays above 5 mm.
5. *Applies to:* all.
6. *Reference:* the SLAS footprint standard's corner radius (3.18 ± 1.6 mm).

**H4. Restore end-wall thickness under the labels.**
1. *Change:* thicken the cored skin locally to 2.6 mm behind the labels, or cut the engraving to 0.4 mm. With H1, the end labels can become secondary.
2. *Problem:* F2, the 1.4 mm wall.
3. *Benefit:* meets the 2.0 mm standard and gives a sturdier end grip.
4. *Trade-off:* about 1–2 g per insert.
5. *Applies to:* all 10 inserts.

**H5. Replace the micro-dimple texture.**
1. *Change:* make the deck smooth, or use a printable texture (≥ 2.4 mm pitch, ≥ 0.6 mm deep, which is 3+ layers at 0.2 mm) only as a border frame around the ID band. Leave textured walls to slicer fuzzy skin on the side walls, if wanted.
2. *Problem:* F3: it won't resolve, adds about a third of the triangles, and collects dust.
3. *Benefit:* a predictable finish, easier cleaning, about 35 % smaller files, and the clearer smooth/textured contrast the brief asked for.
4. *Trade-off:* less "granular" look on the top surface; the texture becomes a deliberate accent, not an overall treatment.
5. *Applies to:* all.
6. *Reference:* Prusa fuzzy skin (walls only); MTM molded scuff-resistant texture.

### Medium priority

**M1. Two-tone print profile.**
- *Change:* add a filament color change at H − 0.6 mm, documented per caliber in a table.
- *Problem / benefit:* empty holes show the contrasting under-color, and engraved text reads clearly. No geometry change, and it works on any single-nozzle printer with a pause.
- *Trade-off:* one manual filament swap per print.
- *Applies to:* all.
- *Reference:* two-tone Kaizen shadow foam.

**M2. Ridge rework.**
- *Change:* give the ridges a 45° teardrop profile so they print without droop (F10), and add a few short ridges inside the notch walls, where fingers actually go (F11).
- *Trade-off:* a slightly different silhouette.
- *Applies to:* the 5 ridged inserts.

**M3. Count and row index marks.**
- *Change:* small engraved ticks in the side margin every 5 rows, with numbers at 10, 20 and so on.
- *Benefit:* fast counting and a precision-instrument look.
- *Trade-off:* small features need ≥ 0.6 mm engraving width; these depend on H2.
- *Applies to:* all.
- *Reference:* microplate and tube-rack alphanumeric grids.

**M4. Marked, keyed stacking posts.**
- *Change:* emboss the caliber on the post shoulder, and recommend a fixed post color.
- *Benefit:* fixes the 9mm / .38 TPC mix-up risk and makes loose parts traceable.
- *Trade-off:* none.
- *Applies to:* the 5 posts.

**M5. Orientation corner chamfer.**
- *Change:* a 5 mm × 45° chamfer on one corner, marking the "front" (the label end) so stacks and labels line up consistently.
- *Trade-off:* purely visual; the corner hole stays clear by 5.2 mm.
- *Reference:* JEDEC pin-1 chamfer; SLAS A1 notch.

**M6. Material guidance.**
- *Change:* recommend PETG, or ASA for vehicles and heat, over PLA, which softens around 55–60 °C.
- *Reference:* MakerWorld tray makers.

### Low priority / experimental

- **L1. Snap-in label tab in the ID band** for load or lot notes (Gridfinity-style label tabs).
- **L2. Stack lid / dust sheet** that rests on the top layer's posts (Thermo rack lid). Mostly redundant if the outer box closes.
- **L3. Universal frame + caliber grid plates** (Bel-Art Switch-Grid). Interesting, but adds parts and tolerances, so not recommended now.
- **L4. Label naming standard:** "9MM LUGER", ".45 ACP", ".38 TPC", ".22 LR", ".308 WIN", with a fixed cap-height ratio to insert height (e.g. ≥ 8 mm on .308).
- **L5. Palette system:** a neutral body with a caliber accent (two-tone), instead of five unrelated saturated colors. [Opinion]

---

## 7. Cross-caliber consistency

**Standardize across the whole family:**
- envelope and corner radius;
- edge chamfers;
- notch geometry and position;
- ID band size, typography (font, cap height, naming format) and position;
- the texture rule;
- wall rules (2.0 mm between holes, 2.0 mm skin including under labels);
- one square pitch rule per caliber;
- capacities as retail multiples;
- the orientation chamfer;
- post design and marking;
- the two-tone layer rule (H − 0.6 mm).

**Keep caliber-specific:**
- hole diameter and depth;
- insert height;
- the row and column counts that produce the capacity;
- post length and diameter;
- the caliber color or accent;
- label text.

**Inconsistencies found today:**
- grid stretch: 1.17 / 1.01 / 1.17 / 0.90 / 1.01;
- 7 columns on .22 LR against 5 everywhere else;
- wall between holes from 2.06 to 3.03 mm;
- label wording ("9MM" vs ".45 ACP");
- the same 6 mm label on a 13 mm and a 31.6 mm tall insert;
- end walls 1.4 mm against 2.0 mm long-side walls.

---

## 8. Visual references

| Reference | Feature worth considering | How to adapt it | Already in our design? |
|---|---|---|---|
| Berry's clear-lid box ([link](https://www.grafs.com/catalog/product/productId/78220)) | ID readable from above | H1 ID band on the deck | **No** (end labels only) |
| MTM P-100 ([link](https://www.scheels.com/p/26057-P-100-3-10/)) | 100-count layout, caliber marking, scuff texture | H2 round counts; H5 deliberate texture | Partly (texture exists but won't print well) |
| MTM ammo-can trays ([link](https://gundigest.com/gear-ammo/getting-your-ammo-in-order-with-the-mtm-metal-ammo-can-tray/amp)) | Handles for lifting trays | M2 grip inside the notch | Partly (notches yes, grip in notch no) |
| SLAS microplate ([link](https://slas.org/education/ansi-slas-microplate-standards/)) | Corner radius, A1 chamfer, indexed grid | H3, M5, M3 | No |
| JEDEC tray ([link](https://topline.tv/JEDEC_Tray.html)) | Pin-1 chamfer; stack only same family | M5; M4 keyed or marked posts | Stacking yes; orientation no |
| Gridfinity ([link](https://gridfinity.xyz/specification/)) | Label tab; open modular rules | L1; documenting our own family spec | Family rules yes; tab no |
| Kaizen two-tone foam ([link](https://fastcap.com/product/kaizen-foam?cat=28)) | Contrast shows empty positions | M1 two-tone print | No |
| Thermo reversible rack ([link](https://thermofisher.com/order/catalog/product/8670)) | Lid doubles as stacking platform | L2 | Stacking yes (posts); lid no |
| Bel-Art Switch-Grid ([link](https://www.avantorsciences.com/us/en/product/9898642/sp-bel-art-switch-grid-test-tube-racks-bel-art-products-a-part-of-sp)) | Common frame, color-coded grids | L3 (not recommended now) | No |
| MakerWorld tray systems ([link](https://makerworld.com/models/2858056)) | Material guidance (PETG / ASA) | M6 | No (README says PLA) |

---

## 9. Proposed direction for v3: "ID-band" family

1. **Layout:** square pitch, rows of 5, round capacities (H2), with the ID band between the notches (H1). One layout serves both variants.
2. **Surfaces:** a smooth deck, the textured accent only as a frame around the ID band (H5), a two-tone print profile (M1), and R 3.2 corners (H3).
3. **Identity:** a unified label standard (L4) on the band and on the end faces (reinforced, H4), plus an orientation chamfer at the front-left corner (M5).
4. **Ridged variant:** 45° teardrop ridges and grip ribs inside the notches (M2).
5. **Stacking:** posts marked with the caliber (M4); the rest unchanged.
6. **Documentation:** a box-fit table and material guidance (H3, M6).

**Decisions needed from you before v3:** the real box's wall thickness, inside corner radius and inside height; which capacity option per caliber (table in H2); whether one filament swap for two-tone printing is acceptable.
