"""Cartridge slider: a stackable box for 50 rounds, a sleeve and a click drawer with our hexagonal holes, for every
caliber, with a bay at the sleeve's closed end for an optional silica cassette.

    cd products/cartridge-slider
    python3 generator/build.py

Writes models/v4/<caliber>/ and config.json, then refreshes the viewer's small copies. The geometry is in
generator/slider.py (prototype C1's concept D, locking stack): the sleeve (closed end, dimples, roof ribs, floor
grooves) and the drawer (two arms with click bumps), sized for each caliber from the cartridge inserts' hole, pitch and
block height: 50 rounds, 10 staggered rows of 5. The sleeve is SILICA_T + SILICA_CLR longer at its closed end than the
drawer needs: the bay for the silica cassette.

The foam cartridge slider (products/foam-cartridge-slider) calls write_config() below with its light foam drawer: under
a drop-in 6.35 mm closed-cell foam pad only the floor with the round openings and a few posts that carry the pad; the
rounds stand on the floor, the foam holds them upright.

Coordinates in config.json are the drawer's: the drawer stands on z = 0, shut; the sleeve sits fl (its floor) lower.
"""
import json
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import slider as C                                                   # noqa: E402
from slider import F, PLA, ext, grams                               # noqa: E402

PROD, ROOT = C.PROD, C.ROOT
C_PAD = F.C_FOAM
ALL = [c["id"] for c in C.CI_CALS]                                   # 9mm, .45, .38 TPC, .357, .22 LR, .308
VERSION = dict(key="v4", drawer="std", title="Locking stack with a silica cassette", version="4.0",
               description="A sleeve and a click drawer for 50 rounds (10 rows of 5) in every caliber, stackable rib into "
                           "groove, sized from the cartridge inserts' holes, pitch and height. The sleeve's closed end has a "
                           "bay for an optional silica cassette (the cartridge inserts' cassette design, PETG, vented walls "
                           "and lid).")
SILICA_T = 8.0                                         # silica cassette: thickness along the box, 1.2 mm walls (assumption)
SILICA_CLR = 0.5                                       # ... to the sleeve's closed end and under the roof (assumption)
C_CAS, C_LID = "#E3A33B", "#C98A2A"                    # the cartridge inserts' cassette colours
TAB_W, TAB_L, TAB_SLOT = 2.4, 10.0, 0.8                # cassette click tab: width, length, slots round it (assumptions)
TAB_BUMP, TAB_R, TAB_BUMP_H = 0.6, 1.2, 3.0            # ... its bump: stands out, radius, height (0.3 mm of flex, as the drawer's)
PAD_R, PAD_T = 5.0, 0.4                                # cassette print pads (mouse ears): radius, thickness; snip them off
LABEL_W, LABEL_H, LABEL_D = 34.0, 4.0, 0.6             # caliber on the cassette lid: band width, cap height, depth
POST_SPACING = 22.0                                    # light drawer: posts at least this far apart (mm), as the foam inserts

# PrusaSlicer 2.7.2 estimates of the files below, per nozzle, caliber and part: time, grams. "0.4": 0.2 mm layers,
# 0.45 mm lines, 3 perimeters; "0.6": 0.3 mm layers, 0.65 mm lines, 2 perimeters; both 15 % gyroid. PLA for the sleeve
# (standing), the drawers (flat; "drawer-light": the foam cartridge slider's) and the fit test pieces; PETG with the
# cartridge inserts' cassette settings for the silica cassette and lid (standing on its pads). PrusaSlicer warns about the
# tall, thin cassette's stability: print it with a brim. Refreshed by hand after a change (see the README;
# tools/estimates.py tells which).
SLICED = {"0.4": {
    "9mm-luger": {"sleeve": ("7h58", 81.2), "drawer": ("6h57", 66.8), "drawer-light": ("3h30", 36.1),
                  "coupon-sleeve": ("1h31", 16.1), "coupon-drawer": ("1h28", 13.4), "cassette": ("1h02", 6.7), "cassette-lid": ("0h08", 1.2)},
    "45-acp": {"sleeve": ("11h49", 121.6), "drawer": ("10h14", 110.6), "drawer-light": ("4h49", 51.7),
               "coupon-sleeve": ("1h46", 19.1), "coupon-drawer": ("1h29", 14.4), "cassette": ("1h21", 8.7), "cassette-lid": ("0h10", 1.5)},
    "38-tpc": {"sleeve": ("8h00", 81.2), "drawer": ("6h58", 66.9), "drawer-light": ("3h31", 36.1),
               "coupon-sleeve": ("1h31", 16.1), "coupon-drawer": ("1h28", 13.4), "cassette": ("1h02", 6.7), "cassette-lid": ("0h08", 1.2)},
    "357-mag": {"sleeve": ("10h20", 105.6), "drawer": ("11h21", 104.1), "drawer-light": ("4h56", 51.0),
                "coupon-sleeve": ("1h45", 18.9), "coupon-drawer": ("1h48", 17.0), "cassette": ("1h28", 10.2), "cassette-lid": ("0h09", 1.4)},
    "22-lr": {"sleeve": ("6h23", 61.3), "drawer": ("6h03", 56.6), "drawer-light": ("2h43", 28.4),
              "coupon-sleeve": ("1h17", 13.3), "coupon-drawer": ("1h22", 13.0), "cassette": ("0h47", 4.8), "cassette-lid": ("0h07", 1.0)},
    "308-win": {"sleeve": ("14h14", 149.3), "drawer": ("17h34", 189.7), "drawer-light": ("8h04", 83.8),
                "coupon-sleeve": ("2h07", 23.1), "coupon-drawer": ("2h28", 23.2), "cassette": ("2h23", 18.8), "cassette-lid": ("0h09", 1.4)},
}, "0.6": {
    "9mm-luger": {"sleeve": ("4h00", 80.8), "drawer": ("3h40", 68.9), "drawer-light": ("1h46", 36.3),
                  "coupon-sleeve": ("0h47", 16.0), "coupon-drawer": ("0h43", 13.4), "cassette": ("0h36", 6.7), "cassette-lid": ("0h05", 1.3)},
    "45-acp": {"sleeve": ("5h55", 120.9), "drawer": ("5h08", 115.0), "drawer-light": ("2h26", 52.2),
               "coupon-sleeve": ("0h54", 18.9), "coupon-drawer": ("0h42", 13.5), "cassette": ("0h45", 8.6), "cassette-lid": ("0h06", 1.5)},
    "38-tpc": {"sleeve": ("3h59", 80.8), "drawer": ("3h40", 69.4), "drawer-light": ("1h46", 36.3),
               "coupon-sleeve": ("0h47", 16.0), "coupon-drawer": ("0h43", 13.4), "cassette": ("0h36", 6.7), "cassette-lid": ("0h05", 1.3)},
    "357-mag": {"sleeve": ("5h07", 105.2), "drawer": ("5h39", 105.9), "drawer-light": ("2h30", 51.4),
                "coupon-sleeve": ("0h54", 18.8), "coupon-drawer": ("0h52", 17.0), "cassette": ("0h49", 10.1), "cassette-lid": ("0h05", 1.4)},
    "22-lr": {"sleeve": ("3h06", 60.9), "drawer": ("3h00", 58.4), "drawer-light": ("1h22", 28.5),
              "coupon-sleeve": ("0h39", 13.2), "coupon-drawer": ("0h38", 12.3), "cassette": ("0h27", 4.7), "cassette-lid": ("0h04", 1.1)},
    "308-win": {"sleeve": ("7h03", 149.3), "drawer": ("9h12", 190.6), "drawer-light": ("4h03", 84.6),
                "coupon-sleeve": ("1h04", 22.9), "coupon-drawer": ("1h11", 23.6), "cassette": ("1h19", 18.5), "cassette-lid": ("0h05", 1.5)},
}}
# The nozzle profiles above, for the viewer's planner (the cartridge inserts' print profiles, PLA).
PROFILES = {"0.4": {"nozzle": 0.4, "layer_height": 0.2, "extrusion_width": 0.45, "perimeters": 3, "infill": "15 % gyroid"},
            "0.6": {"nozzle": 0.6, "layer_height": 0.3, "extrusion_width": 0.65, "perimeters": 2, "infill": "15 % gyroid",
                    "note": "about half the print time; the click bumps and the hex holes are coarser: print the fit test at 0.6 too"}}


def tsum(*ts):
    m = sum(int(t.split("h")[0]) * 60 + int(t.split("h")[1]) for t in ts)
    return f"{m // 60}h{m % 60:02d}"


def sliced(cid, part, nozzle="0.4"):
    t = SLICED[nozzle].get(cid, {}).get(part)
    if t is None:                                      # not sliced yet: slice it and add it above
        print(f"  no slicer estimate for {cid} {part} at {nozzle}", flush=True)
        return ("0h00", 0.0)
    return t


def anim_items(box, ov, rel, oy=0.0, foam=False):
    """The scene of an animation, in the drawer's frame: sleeve fl lower; the drawer group starts oy along y."""
    fl, hs, cid = box.floor, box.hs, C.CID
    zc = (hs - fl) / 2                                     # the front plate's middle, drawer frame
    sleeve = C.A_item("sleeve", rel + f"{cid}_sleeve.stl", "Sleeve", C.C_SLEEVE, (0, 0, -fl), stand=True)
    main = rel + f"{cid}_drawer{'-foam' if foam else ''}.stl"
    d = [C.A_item("drawer", main, "Foam drawer" if foam else "Drawer", C.C_DRAWER, (0, oy, 0), ["drawer"]),
         {"id": "rounds", "rounds": True, "name": "Rounds", "at": [0, round(oy, 2), 0], "group": ["drawer"]}]
    lat = [C.A_item("drawer-latch", rel + ov["drawer"], "Drawer latch", C.C_DRAWER, (0, oy, 0), ["drawer", "latch"], overlay=True),
           C.A_item("sleeve-latch", rel + ov["sleeve"], "Sleeve latch", C.C_SLEEVE, (0, 0, -fl), ["latch"], overlay=True)]
    arrows = [C.arrow("pull", (0, -30, 0), (C.WS / 2, oy - C.PLATE - 3, zc), ["drawer"]),
              C.arrow("push", (0, 30, 0), (C.WS / 2, oy - C.PLATE - 35, zc), ["drawer"])]
    return sleeve, d, lat, arrows


def stack_part(box, ov, rel, foam):
    """A second box above the first, and the ribs and grooves that line them up."""
    fl, hs, rise, cid = box.floor, box.hs, box.hs + 45, C.CID
    main = rel + f"{cid}_drawer{'-foam' if foam else ''}.stl"
    items = [C.A_item("ribs", rel + ov["ribs"], "Ribs", C.C_SLEEVE, (0, 0, -fl), overlay=True),
             C.A_item("sleeve2", rel + f"{cid}_sleeve.stl", "Sleeve, box 2", C.C_SLEEVE, (0, 0, rise - fl), ["box2"], stand=True, alpha=0),
             C.A_item("drawer2", main, "Drawer, box 2", C.C_DRAWER, (0, 0, rise), ["box2"], alpha=0),
             {"id": "rounds2", "rounds": True, "name": "Rounds, box 2", "at": [0, 0, round(rise, 2)], "group": ["box2"], "alpha": 0},
             C.A_item("grooves", rel + ov["grooves"], "Grooves", C.C_SLEEVE, (0, 0, rise - fl), ["box2"], overlay=True)]
    if foam:
        items.insert(3, C.A_item("pad2", rel + f"{cid}_foam-pad.stl", "Foam pad, box 2", C_PAD, (0, 0, rise + C.HD - F.RECESS), ["box2"], alpha=0))
    S_ = C.S_
    steps = [
        S_(f"Stacking: two {C.RIB[2]:g} mm ribs run along the roof.", {"ribs": {"hl": 1}}, 0.6, 2.0),
        S_("A second box comes down on top…", {"box2": {"alpha": 1, "move": [0, 0, -27]}, "ribs": {"hl": 1}}, 1.4, 0.6),
        S_(f"…its two grooves underneath fit over the ribs, with {C.RIB_CLR:g} mm clearance (top box shown see-through)…",
           {"box2": {"alpha": 0, "move": [0, 0, -18]}, "sleeve2": {"alpha": 0.16}, "ribs": {"hl": 1}, "grooves": {"hl": 1}}, 1.2, 2.2),
        S_("…and the ribs stop 8 mm short of each end, inside the grooves' ends: the boxes can't slide sideways or along.",
           {"box2": {"alpha": 0}, "sleeve2": {"alpha": 0.16}, "ribs": {"hl": 1}, "grooves": {"hl": 1}}, 0.4, 3.0),
        S_(f"Stacked: one box every {hs:g} mm.", {"box2": {"alpha": 1}}, 0.6, 2.0)]
    return items, steps


def cassette_detent(box, y0):
    """The cassette's click: in each end wall a tab freed by TAB_SLOT slots on three sides (root at the bottom), with a
    rounded bump on its outer face near the top, and a dimple in the sleeve wall where the bump sits with the cassette
    in. The bump stands TAB_BUMP out, CLR of it in the gap: the tab flexes TAB_BUMP - CLR while the cassette slides. It
    sits higher than the drawer's dimples, so it doesn't click into them on the way in. Returns (cut, bump, dimple),
    both ends."""
    fl, yc = box.floor, y0 + SILICA_T / 2
    zb0 = fl + C.HD + 1.0                                 # the bump: above the drawer's dimples (they end HD + 0.5 up)
    zb1 = zb0 + TAB_BUMP_H
    zt = zb1 + 1.0                                        # the tab's free end
    zr = zt - TAB_L                                       # its root
    top = fl + box.hin - SILICA_CLR - 1.2                 # where the lid sits on the walls
    assert zr > fl + 2.0 and zt + TAB_SLOT < top - 2.5, (C.CID, zr, zt, top)   # clear of the floor and the lid's lip
    w2 = TAB_W / 2
    x0, x1 = C.X0 - 1, C.X0 + 1.2 + 0.01                  # through the end wall
    cut = C.add([ext(C.rect(x0, yc - w2 - TAB_SLOT, x1, yc - w2), zr, zt + TAB_SLOT),
                 ext(C.rect(x0, yc + w2, x1, yc + w2 + TAB_SLOT), zr, zt + TAB_SLOT),
                 ext(C.rect(x0, yc - w2 - TAB_SLOT, x1, yc + w2 + TAB_SLOT), zt, zt + TAB_SLOT)])
    r = TAB_R
    bump = ext(F.circle(r, C.X0 - TAB_BUMP + r, yc, 48) ^ C.rect(C.X0 - TAB_BUMP - 0.01, yc - r, C.X0 + 0.01, yc + r), zb0, zb1)
    dimple = ext(F.circle(r + 0.2, C.X0 - C.CLR - C.DIMPLE + r + 0.2, yc, 48), zb0 - 0.5, zb1 + 0.5)
    return C.both_sides(cut), C.both_sides(bump), C.both_sides(dimple)


def silica_cassette(box, S, D, rep):
    """The optional silica cassette behind the drawer, in the bay the longer sleeve leaves: the cartridge inserts'
    cassette (1.2 mm walls, 1.0 mm vent slots in both long walls, a vented lid with a locating lip) standing on the
    sleeve floor, as wide as the drawer, SILICA_T thick, with a click tab in each end (cassette_detent) and the caliber
    engraved in the lid. Checks that it clears the sleeve and the drawer shut, the sleeve all the way along when it
    slides in or out with the drawer out (the bumps apart), and that the bumps click. Returns the sleeve with its
    dimples, the body and lid (assembled), the body as printed (with corner pads) and the silica grams."""
    y0 = C.LD + C.REAR_CLR
    fp = (C.X0, C.X0 + C.WD, y0, y0 + SILICA_T)
    body, lid, _, gel_g = C.G.cassette(fp, box.hin - SILICA_CLR)
    body, lid = body.translate((0, 0, box.floor)), lid.translate((0, 0, box.floor))
    cut, bump, dimple = cassette_detent(box, y0)
    plain = body - cut                                     # without the bumps: for the slide check
    body = plain + bump
    S = S - dimple
    # the caliber on the lid, LABEL_H tall and LABEL_D deep in a band without vent slots (it prints face down)
    top = box.floor + box.hin - SILICA_CLR
    keep = C.G.rrect(LABEL_W, SILICA_T - 2.4, 1.0, C.WS / 2 - LABEL_W / 2, y0 + 1.2)
    lid += ext(keep, top - 1.2, top)
    lid -= ext(C.G.text2d(C.INS["label"], LABEL_H, max_w=LABEL_W - 4).translate((C.WS / 2, y0 + SILICA_T / 2)), top - LABEL_D, top + 1)
    assert C.components(body) == 1 and C.components(lid) == 1
    cas = body + lid
    rep["cassette_sleeve_overlap_mm3"] = round((S ^ cas).volume(), 3)
    rep["cassette_drawer_overlap_mm3"] = round((D ^ cas).volume(), 3)
    slide = [round((S ^ (plain + lid).translate((0, -dy, 0))).volume(), 3) for dy in range(0, int(y0 + SILICA_T) + 5, 5)]
    rep["cassette_slide_overlap_mm3"] = max(slide)
    assert max(rep["cassette_sleeve_overlap_mm3"], rep["cassette_drawer_overlap_mm3"], rep["cassette_slide_overlap_mm3"]) < 0.01, rep
    rep["cassette_click_mm"] = round(TAB_BUMP - C.CLR, 2)  # the tab's flex while sliding
    rep["cassette_bump_out_of_dimple_mm3"] = round((S ^ bump.translate((0, -3.0, 0))).volume(), 3)
    assert rep["cassette_bump_out_of_dimple_mm3"] > 0.1, rep  # 3 mm out, the bumps press on the walls: it clicks
    pads = C.add([ext(F.circle(PAD_R, x, y, 48), box.floor, box.floor + PAD_T) for x in fp[:2] for y in fp[2:]])
    printed = body + pads
    assert C.components(printed) == 1
    rep["silica_g"] = gel_g
    rep["cassette_g_petg"] = [grams(printed, C.G.PETG), grams(lid, C.G.PETG)]
    return S, body, lid, printed, gel_g


def silica_intro(box, rel, cas_at, gel_g, end_y):
    """Animation steps before the box's own: the cassette filled, closed and slid into the bay; the drawer goes in after
    it and stops end_y along. The drawer starts all the way out."""
    S_, cid = C.S_, C.CID
    start = -(C.LD + 50.0)                               # drawer out, its rear face 50 mm in front of the sleeve
    y_in = C.LD + C.REAR_CLR + 40.0                      # the cassette starts 40 mm in front of the sleeve
    lift = 30.0
    items = [C.A_item("cas", rel + f"_assembly/{cid}_silica-cassette.stl", "Silica cassette", C_CAS, (0, -y_in, 0), ["cassette"]),
             C.A_item("caslid", rel + f"{cid}_silica-cassette-lid.stl", "Silica cassette lid", C_LID, (0, -y_in, cas_at + lift),
                      ["cassette"], flip=True, alpha=0)]
    bay = SILICA_T + SILICA_CLR
    steps = [
        S_(f"Optional: a silica cassette. The sleeve is {bay:g} mm longer at its closed end to make room for it behind the "
           "drawer (sleeve shown see-through).", {**GHOST, "cas": {"hl": 1}}, 0.6, 2.4),
        S_(f"Fill the cassette with about {gel_g:g} g of silica gel beads and press the lid on: its lip locates inside the walls.",
           {**GHOST, "caslid": {"alpha": 1, "move": [0, 0, -lift]}}, 1.4, 1.6),
        S_("With the drawer out, slide the cassette into the sleeve, lid up…", {**GHOST, "cassette": {"move": [0, y_in, 0]}}, 2.4, 0.4),
        S_(f"…to the closed end, where a {TAB_BUMP:g} mm bump on a tab in each of its ends clicks into a dimple in the sleeve "
           "wall: it stays put with the drawer out. 1.0 mm vent slots in its two long walls and in the lid let the air at the silica.",
           {**GHOST, "cassette": {"hl": 1}}, 0.4, 3.0),
        S_((f"Push the drawer in: it stops by its front plate, {C.REAR_CLR:g} mm clear of the cassette, which stays at the back. "
            if end_y == 0 else f"Put the drawer back in front of it: shut, the drawer stops by its front plate, {C.REAR_CLR:g} mm "
            "clear of the cassette. ") + "To recharge the silica, take the drawer out and tip the cassette out.",
           {**GHOST, "drawer": {"move": [0, end_y - start, 0]}, "push": {}}, 2.4, 1.6)]
    return start, items, steps


GHOST, SOLID = {"sleeve": {"alpha": 0.3}}, {"sleeve": {"alpha": 1}}
HL_ALL, HL_D = {"latch": {"hl": 1}}, {"drawer-latch": {"hl": 1}}


def std_animation(box, ov, rel, silica):
    S_, oy = C.S_, -(C.LD - 30.0)
    start, xitems, xsteps = silica_intro(box, rel, *silica, 0.0)
    sleeve, d, lat, arrows = anim_items(box, ov, rel, start)
    sitems, ssteps = stack_part(box, ov, rel, False)
    yb = C.ARM_B[1] - 2.0
    return {"name": "The silica cassette, opening, shutting and stacking",
            "items": [sleeve] + d + lat + arrows + xitems + sitems, "steps": xsteps + [
        S_(f"Shut. Two arms in the drawer's sides carry {C.BUMP:g} mm bumps that sit in dimples in the sleeve walls (sleeve shown see-through).",
           {**GHOST, **HL_ALL}, 1.0, 2.6),
        S_(f"Pinch the front plate in the finger notches and pull: the bumps ride out of the dimples, each arm flexing {C.BUMP - C.CLR:.1f} mm. Click.",
           {**GHOST, "drawer": {"move": [0, -4, 0]}, "pull": {}, **HL_ALL}, 1.0, 1.4),
        S_(f"The bumps rub lightly on the sleeve walls until they leave the sleeve, {yb:.0f} mm out; then the drawer slides freely.",
           {**GHOST, "drawer": {"move": [0, oy + 4, 0]}, "pull": {}, **HL_D}, 2.4, 0.8),
        S_(f"Open: {C.rows_out(oy)} of the {C.ROWS} rows are out of the sleeve. The drawer comes out completely if you keep pulling.", SOLID, 0.8, 2.2),
        S_("Push it back by the front plate…", {**GHOST, "drawer": {"move": [0, -oy - 4, 0]}, "push": {}, **HL_D}, 2.4, 0.3),
        S_("…until the bumps click into the dimples: they hold it shut.", {**GHOST, "drawer": {"move": [0, 4, 0]}, "push": {}, **HL_ALL}, 0.8, 2.0),
        S_("Shut.", SOLID, 0.6, 1.2)] + ssteps}


def foam_animation(box, ov, rel, pads, posts, silica):
    S_, oy = C.S_, -(C.LD - 30.0)
    start, xitems, xsteps = silica_intro(box, rel, *silica, oy)
    sleeve, d, lat, arrows = anim_items(box, ov, rel, start, foam=True)
    lift = 40
    pad = C.A_item("pad", rel + f"{C.CID}_foam-pad.stl", "Foam pad", C_PAD, (0, start, C.HD - F.RECESS + lift), ["drawer"], alpha=0)
    d[1] = {**d[1], "at": [0, round(start, 2), lift + 30], "alpha": 0}
    sitems, ssteps = stack_part(box, ov, rel, True)
    return {"name": "The silica cassette, the foam pad, shutting and stacking",
            "items": [sleeve] + d + [pad] + lat + arrows + xitems + sitems, "steps": xsteps + [
        S_(f"The foam drawer, pulled out of its sleeve: under the pad there's only the floor and {len(posts)} posts that carry the pad.", {}, 0.4, 2.2),
        S_(f"Cut the pad from {F.SHEET_PAD} mm closed-cell foam (cut sheet included) and drop it into the recess.",
           {"pad": {"alpha": 1, "move": [0, 0, -lift], "hl": 1}}, 1.4, 1.6),
        S_(f"The rounds go in through the pad's Ø{pads['dia']:.2f} holes (0.90 × the {C.case_base()} mm case base) "
           "and stand on the floor; the foam holds them upright and stops them rattling.",
           {"rounds": {"alpha": 1, "move": [0, 0, -lift - 30]}}, 1.6, 2.6),
        S_("Push the drawer in by the front plate (sleeve shown see-through)…", {**GHOST, "drawer": {"move": [0, -oy - 4, 0]}, "push": {}, **HL_D}, 2.4, 0.3),
        S_(f"…until the {C.BUMP:g} mm bumps on its two arms click into the dimples in the sleeve walls: they hold it shut. "
           "Pull the front plate to open it again.", {**GHOST, "drawer": {"move": [0, 4, 0]}, "push": {}, **HL_ALL}, 0.8, 2.6),
        S_("Shut.", SOLID, 0.6, 1.2)] + ssteps}


def build_caliber(prod, ver, spec, cid):
    """One caliber: writes <prod>/models/<ver>/<cid>/ and returns its config.json entry."""
    C.set_caliber(cid)
    CAL, INS = C.CAL, C.INS
    out, rel, st = prod / "models" / ver / cid, f"models/{ver}/{cid}/", cid
    for f in out.rglob("*") if out.exists() else []:
        if f.is_file():
            f.unlink()
    foam = spec["drawer"] == "light"
    C.BAY = 0.0                                             # the fit test: cut from the sleeve without the bay (the same
    box0, S0, D0, _ = C.build()                             # piece, and the file its slicer estimate was made from)
    dc, sc, sy1 = C.coupons(box0, S0, D0)
    C.BAY = SILICA_T + SILICA_CLR                           # a longer sleeve: room for the silica cassette
    box, S, D, rep = C.build()
    fl = box.floor
    S, cb, cl, cp, gel_g = silica_cassette(box, S, D, rep)
    F.save(C.stand_pose(S, box.ls), out / f"{st}_sleeve.stl")
    cas_z = round(F.save(cp, out / f"{st}_silica-cassette.stl") - fl, 2)                   # as printed: with its pads
    F.save(cb, out / "_assembly" / f"{st}_silica-cassette.stl")                            # as used, for the viewer
    lid_z = round(F.save(cl, out / f"{st}_silica-cassette-lid.stl", flip_it=True) - fl, 2)   # plate on the bed, lip up
    pads = posts = dias = None
    if foam:
        Df, pads = C.foam_pad(box, D)
        cav = C.rect(C.X0 + C.PAD_INSET, 0.8, C.X0 + C.WD - C.PAD_INSET, C.LD - 1.2)     # the recess, all the way down
        light, posts = F.lighten(Df, cav, C.holes(), CAL["rim"], CAL["opening"], fl, fl + CAL["floor"], fl + C.HD - F.RECESS, POST_SPACING)
        rep["light_saves_g"] = round(grams(Df, PLA) - grams(light, PLA), 1)
        rep["posts"] = [[round(x, 2), round(y, 2), round(r, 2)] for x, y, r in posts]
        rounds = F.stand_in_rounds(CAL, C.holes(), fl + CAL["floor"])
        rep["rounds_overlap_mm3"] = round((rounds ^ light).volume(), 3)
        assert rep["rounds_overlap_mm3"] < 0.01, rep
        Df = light
        pads["overlap"] = round((pads["solid"] ^ Df).volume(), 3)
        assert pads["overlap"] < 0.5, pads["overlap"]
        assert C.components(Df) == 1
        rep["foam_shut_overlap_mm3"] = round((S ^ Df).volume(), 3)
        assert rep["foam_shut_overlap_mm3"] < 0.01, rep
        rep["pad_overlap_mm3"], rep["pad_hole"], rep["thinnest_foam_mm"] = pads["overlap"], pads["dia"], pads["web"]
        rep["drawer_foam_g"] = grams(Df, PLA)
        F.save(Df, out / f"{st}_drawer-foam.stl")
        F.save(pads["solid"], out / f"{st}_foam-pad.stl")
        words = prod.name.replace("-", " ")
        tag, title = f"{INS['name']} {words.replace('cartridge ', '')} {ver}", f"{words.capitalize()} {ver}, {INS['name']}"
        dias = C.pad_svg(out / f"{st}_foam-pad_6.35mm.svg", pads, tag, title)
    else:
        F.save(D, out / f"{st}_drawer.stl")
    F.save(dc, out / f"{st}_coupon-drawer.stl")
    F.save(C.stand_pose(sc, sy1), out / f"{st}_coupon-sleeve.stl")
    ov = C.overlays(box, S, D, out, st)
    print(ver, cid, json.dumps(rep), flush=True)

    T = {nz: {k: sliced(cid, k, nz) for k in ("sleeve", "coupon-sleeve", "coupon-drawer", "cassette", "cassette-lid")} for nz in SLICED}
    for nz in SLICED:
        T[nz]["drawer"] = sliced(cid, "drawer-light" if foam else "drawer", nz)
        T[nz]["fit"] = (tsum(T[nz]["coupon-sleeve"][0], T[nz]["coupon-drawer"][0]),
                        round(T[nz]["coupon-sleeve"][1] + T[nz]["coupon-drawer"][1], 1))
    T6, T = T["0.6"], T["0.4"]
    pitch = round(box.hs, 2)
    oy = round(-(C.LD - 30.0), 2)
    fit_t, fit_g = T["fit"]
    files = {"insert": rel + f"{st}_drawer{'-foam' if foam else ''}.stl", "sleeve": rel + f"{st}_sleeve.stl",
             "coupon_sleeve": rel + f"{st}_coupon-sleeve.stl", "coupon_drawer": rel + f"{st}_coupon-drawer.stl"}
    if foam:
        files.update(foam_pad=rel + f"{st}_foam-pad.stl", cut_sheet=rel + f"{st}_foam-pad_6.35mm.svg")
    files.update(silica_cassette=rel + f"{st}_silica-cassette.stl", silica_cassette_lid=rel + f"{st}_silica-cassette-lid.stl")
    rows, n = f"{C.ROWS} rows of {C.COLS}", len(C.holes())
    area = round(pads["cs"].area() / 100, 1) if pads else None
    use = "Pinch the front plate in the finger notches and pull; push it in until it clicks. Stack the boxes rib into groove."
    bay = SILICA_T + SILICA_CLR
    specs = {
        "Holds": (f"{n} rounds of {INS['name']}, case head down through a foam pad onto the drawer floor ({rows})" if foam else
                  f"{n} rounds of {INS['name']}, case head down in hexagonal holes ({rows})"),
        "Box": f"{rep['box_mm'][0]} × {rep['box_mm'][1]} × {rep['box_mm'][2]} mm with the ribs; boxes stack {pitch:g} mm apart"}
    if foam:
        specs["Drawer"] = (f"light foam drawer: under the {F.SHEET_PAD} mm closed-cell foam pad only the {CAL['floor']} mm floor with "
                           f"Ø{CAL['opening']:.2f} openings and {len(posts)} posts (Ø{2 * min(r for _, _, r in posts):.1f}) that carry the pad; "
                           "the rounds stand on the floor and the foam holds them upright")
        specs["Foam pad"] = (f"{area} cm² of {F.SHEET_PAD} mm closed-cell polyethylene (XLPE) or EVA foam, holes Ø{pads['dia']:.2f} (0.90 × the "
                             f"{C.case_base()} mm case base; fit strip {dias[0]}–{dias[-1]}); cut sheet {st}_foam-pad_6.35mm.svg")
    else:
        specs["Drawer"] = (f"hexagonal holes {CAL['d']:.2f} across flats × {CAL['depth']:.2f} deep (the cartridge inserts' hole), "
                           f"{rows} at {C.PX} × {C.PY} mm")
    specs.update({
        "Print": (f"about {tsum(T['sleeve'][0], T['drawer'][0])}, {round(T['sleeve'][1] + T['drawer'][1], 1)} g PLA: sleeve {T['sleeve'][0]}, "
                  f"{T['sleeve'][1]} g standing on its closed end; {'foam drawer' if foam else 'drawer'} {T['drawer'][0]}, {T['drawer'][1]} g "
                  f"flat (slicer estimates); with a 0.6 mm nozzle about {tsum(T6['sleeve'][0], T6['drawer'][0])}"),
        "Use": ("Cut the pad from the cut sheet (try the fit strip first) and drop it into the drawer. " if foam else "") + use,
        "Holds shut": f"two {C.BUMP:g} mm bumps on arms in the drawer's sides click into dimples in the sleeve walls",
        "Fit": f"{C.CLR} mm per side drawer to sleeve; rounds {rep['rounds_to_roof_mm']} mm under the roof",
        "Fit test": f"print {st}_coupon-sleeve.stl (standing, with a brim) and {st}_coupon-drawer.stl first: about {fit_t}, {fit_g} g",
        "Silica": (f"optional: a cassette of about {gel_g:g} g of silica gel in a {bay:g} mm bay at the closed end, behind 1.0 mm vent "
                   f"slots in its long walls and lid, the caliber on the lid; slid in with the drawer out, it clicks in place ({TAB_BUMP:g} mm "
                   f"bumps on tabs in its ends, dimples in the sleeve walls) and stays {C.REAR_CLR:g} mm behind the shut drawer. "
                   f"Cassette {T['cassette'][0]}, {T['cassette'][1]} g (standing, on four {PAD_T:g} mm corner pads to snip off) and lid "
                   f"{T['cassette-lid'][0]}, {T['cassette-lid'][1]} g PETG. The ribs stop short of the bay: boxes with and without it stack, "
                   "fronts in line")})
    parts = [{"file": files["sleeve"], "name": "Sleeve", "color": C.C_SLEEVE, "at": [0, 0, -round(fl, 2)], "stand": True}]
    if foam:
        parts.append({"file": files["foam_pad"], "name": "Foam pad", "color": C_PAD, "at": [0, 0, round(C.HD - F.RECESS, 2)], "with_drawer": True})
    parts += [{"file": rel + f"_assembly/{st}_silica-cassette.stl", "name": "Silica cassette", "color": C_CAS, "at": [0, 0, cas_z]},
              {"file": files["silica_cassette_lid"], "name": "Silica cassette lid", "color": C_LID, "at": [0, 0, lid_z], "flip": True}]
    def pp(name, k, **kw):                             # a printed part: the 0.4 mm estimate, and the 0.6 mm one beside it
        return {"name": name, "time": T[k][0], "g": T[k][1], **kw, "nozzle_0.6": {"time": T6[k][0], "g": T6[k][1]}}
    print_parts = [pp("Sleeve", "sleeve"), pp("Foam drawer" if foam else "Drawer", "drawer"),
                   pp("Silica cassette", "cassette", mat="petg"), pp("Silica cassette lid", "cassette-lid", mat="petg")]
    if foam:
        print_parts.append({"name": f"Foam pad (cut, {F.SHEET_PAD} mm sheet)", "mat": "foam", "area_cm2": area, "thickness": F.SHEET_PAD})
    print_parts.append(pp("Fit test pieces (once)", "fit", once=True))
    a = foam_animation(box, ov, rel, pads, posts, (lid_z, gel_g)) if foam else std_animation(box, ov, rel, (lid_z, gel_g))
    note = ("From prototype C1 (concept D, locking stack), prototyped in 9mm Luger" +
            (". " if cid == "9mm-luger" else ": this caliber is the same box sized from the cartridge inserts' hole, pitch and height. "))
    if cid == "308-win":
        note += f"Like the other calibers it holds 50 rounds (10 rows of 5), which makes a tall box: the rounds stand {CAL['oal']} mm high. "
    note += ("Nothing has been printed yet: the 0.3 mm clearance and the 0.6 mm bumps are assumptions for a 0.4 mm nozzle in PLA, "
             "so print the fit test first.")
    if foam:
        note += " Light foam drawer: whether the foam alone keeps the rounds upright is untested; cut the fit strip first."
    note += (f" Silica cassette: the {SILICA_T:g} mm cassette size is an assumption, not a tested humidity figure; so is its click "
             f"({TAB_BUMP - C.CLR:.1f} mm of tab flex): print the cassette and one sleeve before a set.")
    cal = {
        "id": cid, "name": INS["name"], "label": INS["label"], "color": INS["color"], "capacity": n,
        "cartridge": {"rim_diameter": CAL["rim"], "overall_length": CAL["oal"], "case_base_diameter": C.case_base()},
        "height": round(C.HD, 2), "hole_depth": round(CAL["depth"], 2),
        "holes": [[round(x, 2), round(y, 2)] for x, y in C.holes()],
        "layer_pitch": pitch,
        "open": [0, oy, 0],
        "files": files,
        "parts": parts,
        "specs": specs,
        "silica_g": gel_g,
        "print_parts": print_parts,
        "print_source": ("PrusaSlicer 2.7.2 estimates, MK3S-class speeds: 0.4 mm nozzle, 0.2 mm layers, 3 perimeters, or 0.6 mm nozzle, "
                         "0.3 mm layers, 2 perimeters; 15 % gyroid; PLA, the silica cassette and lid PETG; not a timed print"),
        "stack_extra": C.RIB[2], "animations": [a], "note": note}
    (out / "checks.json").write_text(json.dumps(rep, indent=1) + "\n")
    return cal


def write_config(prod, spec, top):
    """Build version spec["key"] for every caliber and write config.json; `top` holds the product's own fields (title,
    description, variants, unit)."""
    ver = spec["key"]
    cals = [build_caliber(prod, ver, spec, cid) for cid in ALL]
    C.set_caliber(ALL[0])
    C.BAY = 0.0
    cfg = {"title": top["title"], "description": top["description"], "status": ver, "calibers": {c["id"]: c["name"] for c in cals},
           "variants": top["variants"], "unit": top["unit"], "print": {"profiles": PROFILES},
           "versions": {ver: {"title": spec["title"], "version": spec["version"], "design": "C1-D", "description": spec["description"],
                              "calibers": cals}}}
    (prod / "config.json").write_text(json.dumps(cfg, indent=1, ensure_ascii=False) + "\n")
    subprocess.run([sys.executable, str(ROOT / "tools" / "viewer_meshes.py")], check=True, cwd=ROOT)


def main():
    write_config(PROD, VERSION, {
        "title": "Cartridge slider",
        "description": "A stackable box for 50 rounds in six calibers: a sleeve and a click drawer with our hexagonal holes "
                       "(prototype C1's concept D), with a bay at the closed end for an optional silica cassette. The foam "
                       "drawer is its own product, the foam cartridge slider.",
        "variants": {"insert": "Standard drawer"},
        "unit": "Box"})


if __name__ == "__main__":
    main()
