"""Cartridge slider: a stackable box for 50 rounds, a sleeve and a click drawer with our hexagonal holes, for every
caliber, with a bay at the sleeve's closed end for an optional silica cassette.

    cd products/cartridge-slider
    python3 generator/build.py

Writes models/v6/<caliber>/ and config.json, then refreshes the viewer's small copies. The geometry is in
generator/slider.py (prototype C1's concept D, locking stack, with prototype C2-A's sealing front): the sleeve
(mouth, closed end, dimples, roof ribs, floor grooves, floor rails), the drawer (two arms with click bumps, grooves for
the rails) and the sealing front (two hooks, a foam strip round its skirt), sized for each caliber from the cartridge inserts' hole and
block height in one modular size: the .308 Win box (50 rounds, 10 staggered rows of 5) is the module; every caliber's box
has its width and depth and its height or half of it (slider.py: REF_CID, LAYOUTS), and holds 50 rounds (the .22 LR 100). The sleeve is SILICA_T + SILICA_CLR longer at its closed end than the
drawer needs: the bay for the silica cassette.

The foam cartridge slider (products/foam-cartridge-slider) calls write_config() below with its light foam drawer: under
a drop-in 6.35 mm closed-cell foam pad only the floor with the round openings and a few posts that carry the pad; the
rounds stand on the floor, the foam holds them upright.

Coordinates in config.json are the drawer's: the drawer stands on z = 0, shut; the sleeve sits fl (its floor) lower.
"""
import json
import math
import sys
from pathlib import Path
from types import SimpleNamespace

sys.path.insert(0, str(Path(__file__).resolve().parent))
import slider as C                                                   # noqa: E402
from slider import F, PLA, ext, grams, save                         # noqa: E402
from geometry import refresh_viewer                                  # noqa: E402

PROD = C.PROD
C_PAD = F.C_FOAM
ALL = [c["id"] for c in C.CI_CALS]                                   # 9mm, .45, .38 TPC, .357, .22 LR, .308
VERSION = dict(key="v6", drawer="std", title="Modular sealed stack with a silica cassette", version="6.0",
               description="A sleeve and a click drawer in one modular size: every caliber's box has the .308 box's width and "
                           "depth and its height or half of it, so any boxes stack and join side by side; 50 rounds (the .22 LR "
                           "100) in staggered rows of hexagonal holes, stackable rib into groove. A sealing front clicks onto the "
                           "drawer and closes the sleeve's mouth with a foam strip; the drawer runs on two rails along the "
                           "sleeve floor. The sleeve's closed end has a bay for an optional silica cassette (the cartridge "
                           "inserts' cassette design, PETG, vented walls and lid).")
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
# (standing), the drawers (flat; "drawer-light": the foam cartridge slider's), the sealing front (face down), the seal
# test cup (on its back) and the fit test pieces; PETG with the cartridge inserts' cassette settings for the silica
# cassette and lid (standing on its pads). PrusaSlicer's stability check flags: the tall, thin cassette (print it with a
# brim); the drawers and the drawer fit test piece, whose rail grooves take some of the bed contact (low bed adhesion,
# mostly at 0.6: gone with a 3 mm brim, which the 3MF files have); the front, cup and lid for the short bridges over
# the letters engraved in their bed face (checked: without the letters the front slices clean). Brims are not in the
# estimates. Refreshed by hand after a change (see the README;
# tools/estimates.py tells which).
SLICED = {"0.4": {
    "9mm-luger": {"sleeve": ("13h43", 131.7), "drawer": ("9h17", 100.7), "drawer-light": ("4h24", 49.4), "front": ("1h14", 14.3), "seal-cup": ("1h40", 21.1),
                "coupon-sleeve": ("1h53", 19.5), "coupon-drawer": ("1h20", 13.5), "cassette": ("1h15", 8.0), "cassette-lid": ("0h09", 1.4)},
    "45-acp": {"sleeve": ("13h56", 131.7), "drawer": ("10h39", 101.8), "drawer-light": ("4h33", 48.0), "front": ("1h15", 14.4), "seal-cup": ("1h40", 21.1),
             "coupon-sleeve": ("1h53", 19.5), "coupon-drawer": ("1h38", 15.1), "cassette": ("1h14", 8.0), "cassette-lid": ("0h09", 1.4)},
    "38-tpc": {"sleeve": ("13h43", 131.7), "drawer": ("9h17", 100.7), "drawer-light": ("4h25", 49.4), "front": ("1h15", 14.4), "seal-cup": ("1h40", 21.1),
             "coupon-sleeve": ("1h53", 19.5), "coupon-drawer": ("1h21", 13.5), "cassette": ("1h15", 8.0), "cassette-lid": ("0h09", 1.4)},
    "357-mag": {"sleeve": ("17h04", 170.2), "drawer": ("12h34", 138.7), "drawer-light": ("6h07", 67.0), "front": ("1h56", 25.0), "seal-cup": ("2h28", 33.1),
              "coupon-sleeve": ("2h18", 24.3), "coupon-drawer": ("1h42", 16.7), "cassette": ("2h24", 18.6), "cassette-lid": ("0h09", 1.4)},
    "22-lr": {"sleeve": ("13h56", 131.7), "drawer": ("15h02", 121.2), "drawer-light": ("4h24", 47.1), "front": ("1h15", 14.4), "seal-cup": ("1h40", 21.1),
            "coupon-sleeve": ("1h53", 19.5), "coupon-drawer": ("1h34", 14.0), "cassette": ("1h15", 8.0), "cassette-lid": ("0h09", 1.4)},
    "308-win": {"sleeve": ("17h04", 170.1), "drawer": ("17h25", 188.5), "drawer-light": ("7h54", 82.5), "front": ("1h55", 25.0), "seal-cup": ("2h28", 33.1),
             "coupon-sleeve": ("2h18", 24.3), "coupon-drawer": ("2h28", 23.2), "cassette": ("2h22", 18.6), "cassette-lid": ("0h09", 1.4)},
}, "0.6": {
    "9mm-luger": {"sleeve": ("7h00", 131.5), "drawer": ("4h46", 106.2), "drawer-light": ("2h12", 48.5), "front": ("0h37", 15.6), "seal-cup": ("0h50", 21.7),
                "coupon-sleeve": ("0h58", 19.4), "coupon-drawer": ("0h40", 13.7), "cassette": ("0h42", 7.9), "cassette-lid": ("0h05", 1.5)},
    "45-acp": {"sleeve": ("6h52", 131.5), "drawer": ("5h30", 104.1), "drawer-light": ("2h14", 47.3), "front": ("0h38", 15.6), "seal-cup": ("0h50", 21.7),
             "coupon-sleeve": ("0h58", 19.4), "coupon-drawer": ("0h49", 15.0), "cassette": ("0h42", 7.9), "cassette-lid": ("0h05", 1.5)},
    "38-tpc": {"sleeve": ("7h00", 131.5), "drawer": ("4h46", 106.2), "drawer-light": ("2h12", 48.5), "front": ("0h38", 15.6), "seal-cup": ("0h50", 21.7),
             "coupon-sleeve": ("0h58", 19.4), "coupon-drawer": ("0h40", 13.7), "cassette": ("0h42", 7.9), "cassette-lid": ("0h05", 1.5)},
    "357-mag": {"sleeve": ("8h33", 170.6), "drawer": ("6h19", 142.6), "drawer-light": ("3h03", 66.8), "front": ("0h59", 28.1), "seal-cup": ("1h14", 34.5),
              "coupon-sleeve": ("1h10", 24.2), "coupon-drawer": ("0h48", 15.8), "cassette": ("1h18", 18.3), "cassette-lid": ("0h05", 1.5)},
    "22-lr": {"sleeve": ("6h53", 131.5), "drawer": ("7h28", 124.7), "drawer-light": ("2h13", 46.1), "front": ("0h38", 15.6), "seal-cup": ("0h50", 21.7),
            "coupon-sleeve": ("0h58", 19.4), "coupon-drawer": ("0h45", 13.7), "cassette": ("0h42", 7.9), "cassette-lid": ("0h05", 1.5)},
    "308-win": {"sleeve": ("8h39", 170.6), "drawer": ("9h05", 188.5), "drawer-light": ("3h55", 82.1), "front": ("0h59", 28.1), "seal-cup": ("1h14", 34.5),
             "coupon-sleeve": ("1h10", 24.1), "coupon-drawer": ("1h12", 23.4), "cassette": ("1h18", 18.3), "cassette-lid": ("0h05", 1.5)},
}}
SLICED["0.4"]["accessories"] = {"stack-base": ("2h29", 40.4), "rail-cover": ("0h25", 5.2), "channel-cover": ("0h27", 5.8)}
SLICED["0.6"]["accessories"] = {"stack-base": ("1h20", 48.6), "rail-cover": ("0h14", 5.6), "channel-cover": ("0h14", 6.4)}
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
    zc = (hs - fl) / 2                                     # the front's middle, drawer frame
    sleeve = C.A_item("sleeve", rel + f"{cid}_sleeve.stl", "Sleeve", C.C_SLEEVE, (0, -C.POCKET, -fl), stand=True)
    main = rel + f"{cid}_drawer{'-foam' if foam else ''}.stl"
    d = [C.A_item("drawer", main, "Foam drawer" if foam else "Drawer", C.C_DRAWER, (0, oy, 0), ["drawer"]),
         {"id": "rounds", "rounds": True, "name": "Rounds", "at": [0, round(oy, 2), 0], "group": ["drawer"]},
         C.A_item("front", rel + f"_assembly/{cid}_sealing-front.stl", "Sealing front", C.C_FRONT, (0, oy - FIT, -fl), ["drawer", "sealfront"]),
         C.A_item("strip", rel + f"_assembly/{cid}_foam-strip.stl", "Foam strip", C.C_STRIP, (0, oy - FIT, -fl), ["drawer", "sealfront"])]
    lat = [C.A_item("drawer-latch", rel + ov["drawer"], "Drawer latch", C.C_DRAWER, (0, oy, 0), ["drawer", "latch"], overlay=True),
           C.A_item("sleeve-latch", rel + ov["sleeve"], "Sleeve latch", C.C_SLEEVE, (0, 0, -fl), ["latch"], overlay=True)]
    yf = oy - C.POCKET - C.FACE_T                         # the front's face
    arrows = [C.arrow("pull", (0, -30, 0), (C.WS / 2, yf - 3, zc), ["drawer"]),
              C.arrow("push", (0, 30, 0), (C.WS / 2, yf - 35, zc), ["drawer"])]
    return sleeve, d, lat, arrows


def other_box(n, rel, foam, x, y, z, fl):
    """Box n of an animation, hidden at first: its sleeve, drawer (shut, at x, y, z), foam pad, front and rounds."""
    cid, g, b = C.CID, [f"box{n}"], f", box {n}"
    items = [C.A_item(f"sleeve{n}", rel + f"{cid}_sleeve.stl", "Sleeve" + b, C.C_SLEEVE, (x, y - C.POCKET, z - fl), g, stand=True, alpha=0),
             C.A_item(f"drawer{n}", rel + f"{cid}_drawer{'-foam' if foam else ''}.stl", "Drawer" + b, C.C_DRAWER, (x, y, z), g, alpha=0)]
    if foam:
        items.append(C.A_item(f"pad{n}", rel + f"{cid}_foam-pad.stl", "Foam pad" + b, C_PAD, (x, y, z + C.HD - F.RECESS), g, alpha=0))
    return items + [C.A_item(f"front{n}", rel + f"_assembly/{cid}_sealing-front.stl", "Sealing front" + b, C.C_FRONT, (x, y, z - fl), g, alpha=0),
                    {"id": f"rounds{n}", "rounds": True, "name": "Rounds" + b, "at": [round(x, 2), round(y, 2), round(z, 2)], "group": g, "alpha": 0}]


def stack_part(box, ov, rel, foam):
    """A second box above the first, and the ribs and grooves that line them up."""
    fl, hs, rise = box.floor, box.hs, box.hs + 45
    items = [C.A_item("ribs", rel + ov["ribs"], "Ribs", C.C_SLEEVE, (0, 0, -fl), overlay=True)] + other_box(2, rel, foam, 0, 0, rise, fl) + \
            [C.A_item("grooves", rel + ov["grooves"], "Grooves", C.C_SLEEVE, (0, 0, rise - fl), ["box2"], overlay=True)]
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


def row_part(box, ov, rel, foam):
    """A third box joined beside the first: it slides back along the side dovetail from a box length ahead."""
    fl, pitch, slide = box.floor, C.WS + C.DOVE_Q, box.ls + C.POCKET + 20
    items = [C.A_item("rail", rel + ov["rail"], "Side rail", C.C_SLEEVE, (0, 0, -fl), overlay=True)] + other_box(3, rel, foam, pitch, -slide, 0, fl) + \
            [C.A_item("channel3", rel + ov["channel"], "Side channel", C.C_SLEEVE, (pitch, -slide, -fl), ["box3"], overlay=True)]
    S_, see = C.S_, {"box3": {"alpha": 0}, "sleeve3": {"alpha": 0.16}, "rail": {"hl": 1}, "channel3": {"hl": 1}}
    steps = [
        S_(f"Side by side: a dovetail rail on each box's right side, in two {C.DOVE_SEG:g} mm pieces.", {"rail": {"hl": 1}}, 0.6, 2.0),
        S_("Another box goes beside it, a box length ahead, the channel on its left side lined up with the rail…",
           {"box3": {"alpha": 1}, "rail": {"hl": 1}}, 1.0, 1.0),
        S_(f"…and slides back along the rail, {C.DOVE_CLR:g} mm clear all round (box shown see-through)…",
           {**see, "box3": {"alpha": 0, "move": [0, slide, 0]}}, 2.6, 0.6),
        S_("…until the channel's closed end stops it with the fronts in line. It can't come away sideways or lift off; it "
           "slides off only to the front.", see, 0.4, 3.0),
        S_(f"Side by side: one box every {pitch:.1f} mm. The joint is at the same height on every caliber, so different "
           "calibers join too.", {"box3": {"alpha": 1}}, 0.6, 2.4)]
    return items, steps


def riding(box):
    """The silica cassette rides on the floor rails: as if the floor were RAIL[2] higher and the inside as much lower."""
    return SimpleNamespace(floor=box.floor + C.RAIL[2], hin=box.hin - C.RAIL[2])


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
    box = riding(box)                                      # the cassette's own floor: on the rails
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
    slide = [round((S ^ (plain + lid).translate((0, -dy, 0))).volume(), 3) for dy in range(0, int(y0 + SILICA_T + C.POCKET) + 5, 5)]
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
        S_(f"First, once: push the sealing front onto the drawer. Its two hooks go through the slots in the drawer's plate, flex "
           f"{C.BARB:g} mm and their barbs catch behind it; the foam strip goes in the channel round its skirt.",
           {"sealfront": {"move": [0, FIT, 0]}, "front": {"hl": 1}}, 1.6, 2.4),
        S_(f"Optional: a silica cassette. The sleeve is {bay:g} mm longer at its closed end to make room for it behind the "
           "drawer (sleeve shown see-through).", {**GHOST, "cas": {"hl": 1}}, 0.6, 2.4),
        S_(f"Fill the cassette with about {gel_g:g} g of silica gel beads and press the lid on: its lip locates inside the walls.",
           {**GHOST, "caslid": {"alpha": 1, "move": [0, 0, -lift]}}, 1.4, 1.6),
        S_("With the drawer out, slide the cassette into the sleeve, lid up…", {**GHOST, "cassette": {"move": [0, y_in, 0]}}, 2.4, 0.4),
        S_(f"…to the closed end, where a {TAB_BUMP:g} mm bump on a tab in each of its ends clicks into a dimple in the sleeve "
           "wall: it stays put with the drawer out. 1.0 mm vent slots in its two long walls and in the lid let the air at the silica.",
           {**GHOST, "cassette": {"hl": 1}}, 0.4, 3.0),
        S_((f"Push the drawer in: its front stops it {C.REAR_CLR:g} mm clear of the cassette, which stays at the back. "
            if end_y == 0 else f"Put the drawer back in front of it: shut, its front stops it {C.REAR_CLR:g} mm "
            "clear of the cassette. ") + "To recharge the silica, take the drawer out and tip the cassette out.",
           {**GHOST, "drawer": {"move": [0, end_y - start, 0]}, "push": {}}, 2.4, 1.6)]
    return start, items, steps


GHOST, SOLID = {"sleeve": {"alpha": 0.3}}, {"sleeve": {"alpha": 1}}
EXPLODE = 30.0                                         # exploded view: the gap between parts pulled apart
FIT = 30.0                                             # the animations start with the sealing front this far off the drawer
HL_ALL, HL_D = {"latch": {"hl": 1}}, {"drawer-latch": {"hl": 1}}
SHUT = C.S_("Shut and sealed.", {**SOLID, "strip": {"hl": 1}}, 0.6, 1.4)
SEALED = C.S_(f"Shut and sealed: the sealing front fills the sleeve's mouth, and a {C.FOAM[0]:g} × {C.FOAM[1]:g} mm closed-cell foam strip "
              f"round its skirt presses on the mouth's walls all the way round, so the silica cassette dries a closed box.",
              {**SOLID, "strip": {"hl": 1}}, 0.6, 2.6)


def std_animation(box, ov, rel, silica):
    S_, oy = C.S_, C.open_y()
    start, xitems, xsteps = silica_intro(box, rel, *silica, 0.0)
    sleeve, d, lat, arrows = anim_items(box, ov, rel, start)
    sitems, ssteps = stack_part(box, ov, rel, False)
    ritems, rsteps = row_part(box, ov, rel, False)
    yb = C.ARM_B[1] - 2.0
    return {"name": "The sealing front, the silica cassette, opening, shutting, stacking and side by side",
            "items": [sleeve] + d + lat + arrows + xitems + sitems + ritems, "steps": xsteps + [
        SEALED,
        S_(f"Shut. Two arms in the drawer's sides carry {C.BUMP:g} mm bumps that sit in dimples in the sleeve walls (sleeve shown see-through).",
           {**GHOST, **HL_ALL}, 1.0, 2.6),
        S_(f"Hook a finger behind the lip of the pull under the caliber name and pull: the bumps ride out of the dimples, each arm flexing {C.BUMP - C.CLR:.1f} mm. Click.",
           {**GHOST, "drawer": {"move": [0, -4, 0]}, "pull": {}, **HL_ALL}, 1.0, 1.4),
        S_(f"The bumps rub lightly on the sleeve walls until they leave the sleeve, {yb + C.POCKET:.0f} mm out; then the drawer slides freely "
           "on the two floor rails.",
           {**GHOST, "drawer": {"move": [0, oy + 4, 0]}, "pull": {}, **HL_D}, 2.4, 0.8),
        S_(f"Open: {C.rows_out(oy)} of the {C.NROWS} rows are out of the sleeve. The drawer comes out completely if you keep pulling.", SOLID, 0.8, 2.2),
        S_("Push it back by the front…", {**GHOST, "drawer": {"move": [0, -oy - 4, 0]}, "push": {}, **HL_D}, 2.4, 0.3),
        S_("…until the bumps click into the dimples: they hold it shut.", {**GHOST, "drawer": {"move": [0, 4, 0]}, "push": {}, **HL_ALL}, 0.8, 2.0),
        SHUT] + ssteps + rsteps}


def foam_animation(box, ov, rel, pads, posts, silica):
    S_, oy = C.S_, C.open_y()
    start, xitems, xsteps = silica_intro(box, rel, *silica, oy)
    sleeve, d, lat, arrows = anim_items(box, ov, rel, start, foam=True)
    lift = 40
    pad = C.A_item("pad", rel + f"{C.CID}_foam-pad.stl", "Foam pad", C_PAD, (0, start, C.HD - F.RECESS + lift), ["drawer"], alpha=0)
    d[1] = {**d[1], "at": [0, round(start, 2), lift + 30], "alpha": 0}
    sitems, ssteps = stack_part(box, ov, rel, True)
    ritems, rsteps = row_part(box, ov, rel, True)
    return {"name": "The sealing front, the silica cassette, the foam pad, shutting, stacking and side by side",
            "items": [sleeve] + d + [pad] + lat + arrows + xitems + sitems + ritems, "steps": xsteps + [
        S_(f"The foam drawer, pulled out of its sleeve: under the pad there's only the floor and {len(posts)} posts that carry the pad.", {}, 0.4, 2.2),
        S_(f"Cut the pad from {F.SHEET_PAD} mm closed-cell foam (cut sheet included) and drop it into the recess.",
           {"pad": {"alpha": 1, "move": [0, 0, -lift], "hl": 1}}, 1.4, 1.6),
        S_(f"The rounds go in through the pad's Ø{pads['dia']:.2f} holes (0.90 × the {C.case_base()} mm case base) "
           "and stand on the floor; the foam holds them upright and stops them rattling.",
           {"rounds": {"alpha": 1, "move": [0, 0, -lift - 30]}}, 1.6, 2.6),
        S_("Push the drawer in by its front (sleeve shown see-through)…", {**GHOST, "drawer": {"move": [0, -oy - 4, 0]}, "push": {}, **HL_D}, 2.4, 0.3),
        S_(f"…until the {C.BUMP:g} mm bumps on its two arms click into the dimples in the sleeve walls: they hold it shut. "
           "Pull it by the finger pull in the front to open it again.", {**GHOST, "drawer": {"move": [0, 4, 0]}, "push": {}, **HL_ALL}, 0.8, 2.6),
        SEALED] + ssteps + rsteps}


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
    save(C.stand_pose(S, box.ls), out / f"{st}_sleeve.stl")
    cas_z = round(save(cp, out / f"{st}_silica-cassette.stl") - fl, 2)                   # as printed: with its pads
    save(cb, out / "_assembly" / f"{st}_silica-cassette.stl")                            # as used, for the viewer
    lid_z = round(save(cl, out / f"{st}_silica-cassette-lid.stl", flip_it=True) - fl, 2)   # plate on the bed, lip up
    pads = posts = dias = None
    if foam:
        Df, pads = C.foam_pad(box, D)
        cav = C.rect(C.X0 + C.PAD_INSET, 0.8, C.X0 + C.WD - C.PAD_INSET, C.LD - 1.2)     # the recess, all the way down
        light, posts = F.lighten(Df, cav, C.holes(), CAL["rim"], CAL["opening"], fl, fl + CAL["floor"], fl + C.HD - F.RECESS, POST_SPACING,
                                   near_f=1.6 if C.NROWS > C.ROWS else 1.25)   # the .22 LR's 20 close rows: wider triangles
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
        save(Df, out / f"{st}_drawer-foam.stl")
        save(pads["solid"], out / f"{st}_foam-pad.stl")
        words = prod.name.replace("-", " ")
        tag, title = f"{INS['name']} {words.replace('cartridge ', '')} {ver}", f"{words.capitalize()} {ver}, {INS['name']}"
        dias = C.pad_svg(out / f"{st}_foam-pad_6.35mm.svg", pads, tag, title)
    else:
        save(D, out / f"{st}_drawer.stl")
    save(dc, out / f"{st}_coupon-drawer.stl")
    save(C.stand_pose(sc, sy1), out / f"{st}_coupon-sleeve.stl")
    save(C.front_print(box.front), out / f"{st}_sealing-front.stl")                     # face down
    save(box.front, out / "_assembly" / f"{st}_sealing-front.stl", rest=False)             # assembled, for the viewer
    save(box.strip, out / "_assembly" / f"{st}_foam-strip.stl", rest=False)
    cup, cup_l = box.seal_cup()
    save(C.stand_pose(cup, cup_l), out / f"{st}_seal-test-cup.stl")                     # standing on its back
    ov = C.overlays(box, S, D, out, st)
    print(ver, cid, json.dumps(rep), flush=True)

    T = {nz: {k: sliced(cid, k, nz) for k in ("sleeve", "front", "seal-cup", "coupon-sleeve", "coupon-drawer", "cassette", "cassette-lid")} for nz in SLICED}
    for nz in SLICED:
        T[nz]["drawer"] = sliced(cid, "drawer-light" if foam else "drawer", nz)
        T[nz]["fit"] = (tsum(T[nz]["coupon-sleeve"][0], T[nz]["coupon-drawer"][0]),
                        round(T[nz]["coupon-sleeve"][1] + T[nz]["coupon-drawer"][1], 1))
    T6, T = T["0.6"], T["0.4"]
    pitch = round(box.hs, 2)
    oy = round(C.open_y(), 2)
    fit_t, fit_g = T["fit"]
    files = {"insert": rel + f"{st}_drawer{'-foam' if foam else ''}.stl", "sleeve": rel + f"{st}_sleeve.stl",
             "front": rel + f"{st}_sealing-front.stl", "seal_test": rel + f"{st}_seal-test-cup.stl",
             "coupon_sleeve": rel + f"{st}_coupon-sleeve.stl", "coupon_drawer": rel + f"{st}_coupon-drawer.stl"}
    if foam:
        files.update(foam_pad=rel + f"{st}_foam-pad.stl", cut_sheet=rel + f"{st}_foam-pad_6.35mm.svg")
    files.update(silica_cassette=rel + f"{st}_silica-cassette.stl", silica_cassette_lid=rel + f"{st}_silica-cassette-lid.stl")
    rows, n = C.layout_text(), len(C.holes())
    area = round(pads["cs"].area() / 100, 1) if pads else None
    use = ("Click the sealing front onto the drawer once (its two hooks go through the slots in the drawer's plate). Pull the "
           "drawer by the finger pull in the front (a fingertip hooks behind its lip); push it in until it clicks. Stack the boxes "
           "rib into groove.")
    bay = SILICA_T + SILICA_CLR
    specs = {
        "Holds": (f"{n} rounds of {INS['name']}, case head down through a foam pad onto the drawer floor ({rows})" if foam else
                  f"{n} rounds of {INS['name']}, case head down in hexagonal holes ({rows})"),
        "Box": (f"{rep['box_mm'][0]} × {rep['box_mm'][1]} × {rep['box_mm'][2]} mm with the ribs, the side joint and the front; boxes stack "
                f"{pitch:g} mm apart, or sit side by side {rep['row_pitch_mm']:g} mm apart"),
        "Module": (f"width {rep['module']['width_factor']} × depth 1 × height {rep['module']['height_factor']} of the .308 box: "
                   f"{rep['module']['width_mm']:.2f} × {rep['module']['depth_mm']:.2f} × {rep['module']['height_mm']:.2f} mm, without the "
                   "side rail and the ribs, which nest into the next box. Any boxes stack (two half-height boxes are one full-height "
                   "box) and join side by side"),
        "Side joint": (f"a dovetail rail on the right side ({C.DOVE[0]:g} mm out, {C.DOVE[1]:g} mm at the root, {C.DOVE[2]:g} mm at the tip, in two "
                       f"{C.DOVE_SEG:g} mm pieces) slides from the front into the channel on the next box's left side ({C.DOVE_CLR:g} mm "
                       f"all round) until the channel's closed end stops it with the fronts in line; {C.DOVE_Z:g} mm up on every caliber, "
                       "so different calibers join too"),
        "Seal": (f"a sealing front clicks onto the drawer's plate (two hooks, {C.BARB:g} mm barbs) and fills the sleeve's {C.POCKET:g} mm mouth; "
                 f"a finger pull ({rep['pull_mm'][0]:g} × {C.PULL[0]:g} mm, {C.PULL[1]:g} mm lip) under the engraved caliber and round count ({C.front_label()}); "
                 f"a {C.FOAM[0]:g} × {C.FOAM[1]:g} mm self-adhesive closed-cell foam strip (about {rep['strip_length_mm']} mm) in a channel "
                 f"round its skirt is squeezed {rep['foam_reach_mm']} mm ({rep['foam_squeeze_pct']} %) against the mouth all round"),
        "Rails": (f"two {C.RAIL[2]:g} mm rails along the sleeve floor run in grooves under the drawer ({C.RAIL_CLR:g} mm per flank) and "
                  "carry the silica cassette")}
    if foam:
        specs["Drawer"] = (f"light foam drawer: under the {F.SHEET_PAD} mm closed-cell foam pad only the {CAL['floor']} mm floor with "
                           f"Ø{CAL['opening']:.2f} openings and {len(posts)} posts (Ø{2 * min(r for _, _, r in posts):.1f}) that carry the pad; "
                           "the rounds stand on the floor and the foam holds them upright")
        specs["Foam pad"] = (f"{area} cm² of {F.SHEET_PAD} mm closed-cell polyethylene (XLPE) or EVA foam, holes Ø{pads['dia']:.2f} (0.90 × the "
                             f"{C.case_base()} mm case base; fit strip {dias[0]}–{dias[-1]}); cut sheet {st}_foam-pad_6.35mm.svg")
    else:
        specs["Drawer"] = (f"hexagonal holes {CAL['d']:.2f} across flats × {CAL['depth']:.2f} deep (the cartridge inserts' hole), "
                           f"{rows} at {C.PX:.2f} × {C.PY:.2f} mm (walls {rep['layout']['thinnest_wall_mm']} mm and up)")
    specs.update({
        "Print": (f"about {tsum(T['sleeve'][0], T['drawer'][0], T['front'][0])}, {round(T['sleeve'][1] + T['drawer'][1] + T['front'][1], 1)} g "
                  f"PLA: sleeve {T['sleeve'][0]}, {T['sleeve'][1]} g standing on its closed end; {'foam drawer' if foam else 'drawer'} "
                  f"{T['drawer'][0]}, {T['drawer'][1]} g flat; sealing front {T['front'][0]}, {T['front'][1]} g face down (slicer estimates); "
                  f"with a 0.6 mm nozzle about {tsum(T6['sleeve'][0], T6['drawer'][0], T6['front'][0])}"),
        "Use": ("Cut the pad from the cut sheet (try the fit strip first) and drop it into the drawer. " if foam else "") + use,
        "Holds shut": f"two {C.BUMP:g} mm bumps on arms in the drawer's sides click into dimples in the sleeve walls",
        "Fit": f"{C.CLR} mm per side drawer to sleeve; rounds {rep['rounds_to_roof_mm']} mm under the roof",
        "Fit test": f"print {st}_coupon-sleeve.stl (standing, with a brim) and {st}_coupon-drawer.stl (a 3 mm brim) first: about {fit_t}, {fit_g} g",
        "Seal test": (f"optional: {st}_seal-test-cup.stl is the sleeve's mouth closed at the back ({T['seal-cup'][0]}, {T['seal-cup'][1]} g, "
                      "standing on its back): push the front with its strip in and feel it seal before printing a set"),
        "Silica": (f"optional: a cassette of about {gel_g:g} g of silica gel in a {bay:g} mm bay at the closed end, behind 1.0 mm vent "
                   f"slots in its long walls and lid, the caliber on the lid; slid in with the drawer out, it clicks in place ({TAB_BUMP:g} mm "
                   f"bumps on tabs in its ends, dimples in the sleeve walls) and stays {C.REAR_CLR:g} mm behind the shut drawer. "
                   f"Cassette {T['cassette'][0]}, {T['cassette'][1]} g (standing, on four {PAD_T:g} mm corner pads to snip off) and lid "
                   f"{T['cassette-lid'][0]}, {T['cassette-lid'][1]} g PETG. The ribs stop short of the bay: boxes with and without it stack, "
                   "fronts in line")})
    # exploded view: the drawer out of the mouth, the front off it with the strip between, the pad above the drawer, the
    # cassette behind the sleeve and its lid above it
    ex_front, ex_back = -EXPLODE, round(box.ls - C.LD + EXPLODE, 2)
    parts = [{"file": files["sleeve"], "name": "Sleeve", "color": C.C_SLEEVE, "at": [0, -C.POCKET, -round(fl, 2)], "stand": True},
             {"file": rel + f"_assembly/{st}_sealing-front.stl", "name": "Sealing front", "color": C.C_FRONT, "at": [0, 0, -round(fl, 2)],
              "with_drawer": True, "explode": [0, ex_front, 0]},
             {"file": rel + f"_assembly/{st}_foam-strip.stl", "name": "Foam strip", "color": C.C_STRIP, "at": [0, 0, -round(fl, 2)],
              "with_drawer": True, "explode": [0, round(ex_front / 2 + 4, 2), 0]}]
    if foam:
        parts.append({"file": files["foam_pad"], "name": "Foam pad", "color": C_PAD, "at": [0, 0, round(C.HD - F.RECESS, 2)], "with_drawer": True,
                      "explode": [0, 0, EXPLODE]})
    parts += [{"file": rel + f"_assembly/{st}_silica-cassette.stl", "name": "Silica cassette", "color": C_CAS, "at": [0, 0, cas_z], "explode": [0, ex_back, 0]},
              {"file": files["silica_cassette_lid"], "name": "Silica cassette lid", "color": C_LID, "at": [0, 0, lid_z], "flip": True,
               "explode": [0, ex_back, EXPLODE]}]
    def pp(name, k, **kw):                             # a printed part: the 0.4 mm estimate, and the 0.6 mm one beside it
        return {"name": name, "time": T[k][0], "g": T[k][1], **kw, "nozzle_0.6": {"time": T6[k][0], "g": T6[k][1]}}
    print_parts = [pp("Sleeve", "sleeve"), pp("Foam drawer" if foam else "Drawer", "drawer"), pp("Sealing front", "front"),
                   pp("Silica cassette", "cassette", mat="petg"), pp("Silica cassette lid", "cassette-lid", mat="petg")]
    if foam:
        print_parts.append({"name": f"Foam pad (cut, {F.SHEET_PAD} mm sheet)", "mat": "foam", "area_cm2": area, "thickness": F.SHEET_PAD})
    print_parts.append({"name": f"Foam strip ({C.FOAM[0]:g} × {C.FOAM[1]:g} mm, self-adhesive)", "mat": "foam", "length_mm": rep["strip_length_mm"]})
    print_parts.append(pp("Fit test pieces (once)", "fit", once=True))
    print_parts.append(pp("Seal test cup (once, optional)", "seal-cup", once=True))
    a = foam_animation(box, ov, rel, pads, posts, (lid_z, gel_g)) if foam else std_animation(box, ov, rel, (lid_z, gel_g))
    note = ("From prototypes C1 (concept D, locking stack) and C2 (A, the foam strip sealing front), prototyped in 9mm Luger" +
            (". " if cid == "9mm-luger" else ": this caliber is the same box sized from the cartridge inserts' hole, pitch and height. "))
    if cid == "308-win":
        note += (f"The .308 box is the module: every caliber's box has its width and depth, and its height or half of it. Like the other "
                 f"calibers it holds 50 rounds (10 rows of 5), which makes a tall box: the rounds stand {CAL['oal']} mm high. ")
    elif box.module_h == 0:
        note += (f"A full-height module: the rounds ({CAL['oal']} mm) don't fit half of it, so there are {box.head:.1f} mm over them "
                 f"and the roof doesn't keep them in their {CAL['depth']:.1f} mm holes if the box is turned over. ")
    if box.head < C.HEAD:
        note += (f"Half-height module: {box.head:.2f} mm over a round at its maximum length ({CAL['oal']} mm), less than the "
                 f"{C.HEAD:g} mm of the full-height boxes. ")
    note += ("Nothing has been printed yet: the 0.3 mm clearance and the 0.6 mm bumps are assumptions for a 0.4 mm nozzle in PLA, "
             "so print the fit test first. The seal's foam squeeze and the hooks' barbs are assumptions too: print the seal test cup "
             "and one front before a set.")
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
        "module": {"width": rep["module"]["width_factor"], "height": rep["module"]["height_factor"], "depth": "1",
                   "mm": [rep["module"]["width_mm"], rep["module"]["depth_mm"], rep["module"]["height_mm"]]},
        "open": [0, oy, 0],
        "row_pitch": round(C.WS + C.DOVE_Q, 2), "row_extra": C.DOVE[0],
        "explode": {"drawer": [0, round(-(C.LD + C.POCKET + EXPLODE), 2), 0]},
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


def module_validation(prod, ver, cals):
    """Every box against the .308's, from each caliber's checks.json (the boxes as built): the same width and depth, a
    power-of-two share of its height, rounds in fifties. Written to models/<ver>/module.json."""
    chk = {c["id"]: json.loads((prod / c["files"]["insert"]).parent.joinpath("checks.json").read_text()) for c in cals}
    ref = chk[C.REF_CID]["module"]
    rows = []
    for c in cals:
        m, lay = chk[c["id"]]["module"], chk[c["id"]]["layout"]
        k = round(math.log2(ref["height_mm"] / m["height_mm"]), 9)
        row = dict(id=c["id"], name=c["name"], width_mm=m["width_mm"], height_mm=m["height_mm"], depth_mm=m["depth_mm"],
                   outline_mm=m["outline_mm"], width_factor=m["width_mm"] / ref["width_mm"], height_factor=m["height_mm"] / ref["height_mm"],
                   rounds=lay["rounds"], layout=lay)
        row["checks"] = dict(width=abs(row["width_factor"] - 1) < 1e-6, depth=abs(m["depth_mm"] - ref["depth_mm"]) < 1e-6,
                             height_power_of_two=abs(k - round(k)) < 1e-6 and 0 <= round(k) <= 4, rounds_fifties=lay["rounds"] % 50 == 0,
                             walls=lay["thinnest_wall_mm"] >= C.WALL_MIN - 0.005, head=lay["head_mm"] >= C.HEAD_MIN - 0.005)
        assert all(row["checks"].values()), row
        rows.append(row)
    out = dict(reference=C.REF_CID, module_mm=dict(width=ref["width_mm"], depth=ref["depth_mm"], height=ref["height_mm"]), boxes=rows)
    (prod / "models" / ver / "module.json").write_text(json.dumps(out, indent=1) + "\n")


def build_accessories(prod, ver):
    """The stack base and the row end covers (slider.accessories), the same for every caliber: writes
    <prod>/models/<ver>/accessories/ and returns the version's "accessories" entry. Positions are in a box's drawer
    frame, as its parts'."""
    C.set_caliber(C.REF_CID)
    C.BAY = SILICA_T + SILICA_CLR
    box, S, _, _ = C.build()
    parts, rep = C.accessories(box, S, box.front)
    out, rel, fl = prod / "models" / ver / "accessories", f"models/{ver}/accessories/", box.floor
    names = {"stack-base": "Stack base", "rail-cover": "Rail cover", "channel-cover": "Channel cover"}
    notes = {"stack-base": f"under the bottom box of a stack: a {C.BASE_T:g} mm plate with the roof's two ribs, which the box's "
                           "grooves sit over; prints flat, ribs up",
             "rail-cover": "slides onto the side rail of the last box in a row, from the front, until the fronts are in line; "
                           "prints lying on its outer face",
             "channel-cover": "slides into the side channel of the first box in a row from the back (the channel is open there) "
                              "until the channel's front end stops it; prints lying on its plate"}
    items = []
    for k, (asm, pp) in parts.items():
        save(pp, out / f"{k}.stl")
        if k == "stack-base":
            view, at = rel + f"{k}.stl", [0, 0, round(-fl - C.BASE_T, 2)]       # flat: the print pose, lowered
        else:
            save(asm, out / "_assembly" / f"{k}.stl", rest=False)
            view, at = rel + f"_assembly/{k}.stl", [0, 0, round(-fl, 2)]
        T = {nz: sliced("accessories", k, nz) for nz in SLICED}
        items.append({"id": k, "name": names[k], "file": rel + f"{k}.stl", "view": view, "at": at, "color": C.C_SLEEVE,
                      "size_mm": rep[f"{k}_print_mm"], "time": T["0.4"][0], "g": T["0.4"][1],
                      "nozzle_0.6": {"time": T["0.6"][0], "g": T["0.6"][1]}, "note": notes[k]})
    (out / "checks.json").write_text(json.dumps(rep, indent=1) + "\n")
    print(ver, "accessories", json.dumps(rep), flush=True)
    return {"items": items, "base_t": C.BASE_T, "cover_t": C.COVER_T,
            "note": "PLA, one stack base under each stack and a cover on each open side of a row's boxes (a side with no box "
                    "standing beside the box's foot). The same parts for every caliber. Assumptions, not printed yet: the base's "
                    f"{C.BASE_T:g} mm plate and the covers' fit, the side joint's {C.DOVE_CLR:g} mm clearance."}


def write_config(prod, spec, top):
    """Build version spec["key"] for every caliber and write config.json; `top` holds the product's own fields (title,
    description, variants, unit)."""
    ver = spec["key"]
    cals = [build_caliber(prod, ver, spec, cid) for cid in ALL]
    module_validation(prod, ver, cals)
    acc = build_accessories(prod, ver)
    C.set_caliber(ALL[0])
    C.BAY = 0.0
    cfg = {"title": top["title"], "description": top["description"], "status": ver, "calibers": {c["id"]: c["name"] for c in cals},
           "variants": top["variants"], "unit": top["unit"], "print": {"profiles": PROFILES},
           "versions": {ver: {"title": spec["title"], "version": spec["version"], "design": "C1-D + C2-A",
                              "description": spec["description"], "calibers": cals, "accessories": acc}}}
    (prod / "config.json").write_text(json.dumps(cfg, indent=1, ensure_ascii=False) + "\n")
    refresh_viewer()


def main():
    write_config(PROD, VERSION, {
        "title": "Cartridge slider",
        "description": "A stackable, sealed box for 50 rounds in six calibers: a sleeve and a click drawer with our hexagonal "
                       "holes (prototype C1's concept D), a sealing front with a foam strip (prototype C2-A), rails along the "
                       "floor and a bay at the closed end for an optional silica cassette. The foam drawer is its own product, "
                       "the foam cartridge slider.",
        "variants": {"insert": "Standard drawer"},
        "unit": "Box"})


if __name__ == "__main__":
    main()
