"""Cartridge slider: the chosen design, prototype C1-D (locking stack), for every caliber.

    cd products/cartridge-slider
    python3 generator/build.py              # every version below
    python3 generator/build.py v3           # only these versions; the others keep their config.json entries

Writes models/<version>/<caliber>/ for the versions built and their "versions" entries in config.json, then refreshes
the viewer's small copies. The geometry is prototype C1's (generator/build_c1.py): the D sleeve (closed end, dimples,
roof ribs, floor grooves) and the D drawer (two arms with click bumps), sized for each caliber from the cartridge inserts
v8 hole, pitch and block height: 50 rounds, 10 staggered rows of 5.

v3: the standard drawer, all six calibers. The foam drawer is now its own product (products/foam-cartridge-slider, whose
generator calls write_config() below). v2 and v1, 9mm Luger only, also had a foam drawer: the standard drawer with
C1-E's 6.45 mm recess and a drop-in 6.35 mm closed-cell foam pad (v1), or the light one (v2: under the pad only the
floor with the round openings and a few posts that carry the pad; the rounds stand on the floor, the foam holds them
upright).

Coordinates in config.json are the drawer's: the drawer stands on z = 0, shut; the sleeve sits fl (its floor) lower.
"""
import hashlib
import json
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "tools"))
import configlib                                                     # noqa: E402
import build_c1 as C                                                 # noqa: E402
from build_c1 import F, PLA, grams                                  # noqa: E402

PROD, ROOT = C.PROD, C.ROOT
C_PAD = F.C_FOAM
ALL = [c["id"] for c in C.CI_CFG["versions"]["v8"]["calibers"]]     # 9mm, .45, .38 TPC, .357, .22 LR, .308
VERSIONS = {                                           # newest first; drawers: variant key -> "std", "foam" or "light"
    "v4": dict(drawers={"insert": "std"}, calibers=ALL, silica=True, inherits="v3", title="Silica cassette at the closed end",
               version="4.0",
               description="v3 with a sleeve 8.5 mm longer at its closed end: room behind the drawer for an optional silica "
                           "cassette (the cartridge inserts' cassette design, PETG, vented walls and lid). The drawer, the fit "
                           "test and the stacking ribs are v3's: v3 and v4 boxes stack together."),
    "v3": dict(drawers={"insert": "std"}, calibers=ALL, title="Locking stack, every caliber", version="3.0",
               description="The standard drawer for all six calibers, 50 rounds each (10 rows of 5), sized from the cartridge "
                           "inserts v8 holes, pitch and height. The foam drawer is now its own product, the foam cartridge "
                           "slider. Sleeve, drawer and fit test as v1."),
    "v2": dict(drawers={"insert": "std", "insert_foam": "light"}, calibers=["9mm-luger"],
               title="Locking stack, light foam drawer", version="2.0",
               description="v1 with a lighter foam drawer: under the foam pad only the floor (with the round openings) and "
                           "a few posts that carry the pad are left. The rounds stand on the floor; the foam holds them "
                           "upright. Sleeve, standard drawer and fit test as v1."),
    "v1": dict(drawers={"insert": "std", "insert_foam": "foam"}, calibers=["9mm-luger"],
               title="Locking stack (C1-D)", version="1.0",
               description="A sleeve and a click drawer for 50 rounds, stackable rib into groove, with a standard drawer or "
                           "a foam drawer (a 6.35 mm closed-cell foam pad over the holes). From prototype C1, concept D."),
}
SILICA_T = 8.0                                         # silica cassette: thickness along the box, 1.2 mm walls (assumption)
SILICA_CLR = 0.5                                       # ... to the sleeve's closed end and under the roof (assumption)
C_CAS, C_LID = "#E3A33B", "#C98A2A"                    # the cartridge inserts' cassette colours
POST_SPACING = 22.0                                    # light drawer: posts at least this far apart (mm), as the foam inserts

# PrusaSlicer 2.7.2 estimates of the files below (0.4 mm nozzle, 0.2 mm layers, 3 perimeters, 15 % gyroid, PLA): time,
# grams, per caliber and part ("drawer-foam": v1's foam drawer, "drawer-light": the light one). Refreshed by hand after
# a change (see the README).
SLICED = {
    "9mm-luger": {"sleeve": ("7h44", 75.9), "drawer": ("6h57", 66.8), "drawer-foam": ("5h18", 52.2), "drawer-light": ("3h30", 36.1),
                  "coupon-sleeve": ("1h31", 16.1), "coupon-drawer": ("1h28", 13.4)},
    "45-acp": {"sleeve": ("11h17", 115.4), "drawer": ("10h14", 110.6), "drawer-light": ("4h49", 51.7), "coupon-sleeve": ("1h46", 19.1), "coupon-drawer": ("1h29", 14.4)},
    "38-tpc": {"sleeve": ("7h46", 75.9), "drawer": ("6h58", 66.9), "drawer-light": ("3h31", 36.1), "coupon-sleeve": ("1h31", 16.1), "coupon-drawer": ("1h28", 13.4)},
    "357-mag": {"sleeve": ("9h49", 99.5), "drawer": ("11h21", 104.1), "drawer-light": ("4h56", 51.0), "coupon-sleeve": ("1h45", 18.9), "coupon-drawer": ("1h48", 17.0)},
    "22-lr": {"sleeve": ("5h50", 56.9), "drawer": ("6h03", 56.6), "drawer-light": ("2h43", 28.4), "coupon-sleeve": ("1h17", 13.3), "coupon-drawer": ("1h22", 13.0)},
    "308-win": {"sleeve": ("13h35", 141.9), "drawer": ("17h34", 189.7), "drawer-light": ("8h04", 83.8), "coupon-sleeve": ("2h07", 23.1), "coupon-drawer": ("2h28", 23.2)},
}
# The silica versions (v4 here, the foam cartridge slider's v2): the longer sleeve in PLA as above, the cassette and its
# lid in PETG with the cartridge inserts' cassette settings (0.4 mm nozzle). PrusaSlicer warns about the tall, thin
# cassette's stability: print it with a brim.
SLICED_SILICA = {
    "9mm-luger": {"sleeve": ("8h01", 81.1), "cassette": ("1h02", 6.7), "cassette-lid": ("0h08", 1.2)},
    "45-acp": {"sleeve": ("11h49", 121.5), "cassette": ("1h17", 8.7), "cassette-lid": ("0h09", 1.5)},
    "38-tpc": {"sleeve": ("8h01", 81.1), "cassette": ("1h01", 6.7), "cassette-lid": ("0h08", 1.2)},
    "357-mag": {"sleeve": ("10h23", 105.4), "cassette": ("1h26", 10.1), "cassette-lid": ("0h09", 1.4)},
    "22-lr": {"sleeve": ("6h14", 61.3), "cassette": ("0h46", 4.7), "cassette-lid": ("0h06", 1.0)},
    "308-win": {"sleeve": ("14h09", 149.0), "cassette": ("2h18", 18.7), "cassette-lid": ("0h09", 1.4)},
}


def tsum(*ts):
    m = sum(int(t.split("h")[0]) * 60 + int(t.split("h")[1]) for t in ts)
    return f"{m // 60}h{m % 60:02d}"


def sha(p):
    return hashlib.sha1(p.read_bytes()).hexdigest()


def sliced(cid, part, table=None):
    t = (SLICED if table is None else table).get(cid, {}).get(part)
    if t is None:                                      # not sliced yet: slice it and add it above
        print(f"  no slicer estimate for {cid} {part}", flush=True)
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


def silica_cassette(box, S, D, rep):
    """The optional silica cassette behind the drawer, in the bay the longer sleeve leaves: the cartridge inserts'
    cassette (1.2 mm walls, 1.0 mm vent slots in both long walls, a vented lid with a locating lip) standing on the
    sleeve floor, as wide as the drawer, SILICA_T thick. Checks that it clears the sleeve and the drawer shut, and the
    sleeve all the way along when it slides in or out with the drawer out. Returns body, lid (assembled) and grams."""
    y0 = C.LD + C.REAR_CLR
    body, lid, _, gel_g = C.G.cassette((C.X0, C.X0 + C.WD, y0, y0 + SILICA_T), box.hin - SILICA_CLR)
    body, lid = body.translate((0, 0, box.floor)), lid.translate((0, 0, box.floor))
    cas = body + lid
    assert C.components(body) == 1 and C.components(lid) == 1
    rep["cassette_sleeve_overlap_mm3"] = round((S ^ cas).volume(), 3)
    rep["cassette_drawer_overlap_mm3"] = round((D ^ cas).volume(), 3)
    slide = [round((S ^ cas.translate((0, -dy, 0))).volume(), 3) for dy in range(0, int(y0 + SILICA_T) + 5, 5)]
    rep["cassette_slide_overlap_mm3"] = max(slide)
    assert max(rep["cassette_sleeve_overlap_mm3"], rep["cassette_drawer_overlap_mm3"], rep["cassette_slide_overlap_mm3"]) < 0.01, rep
    rep["silica_g"] = gel_g
    rep["cassette_g_petg"] = [grams(body, C.G.PETG), grams(lid, C.G.PETG)]
    return body, lid, gel_g


def silica_intro(box, rel, cas_at, gel_g, end_y):
    """Animation steps before the box's own: the cassette filled, closed and slid into the bay; the drawer goes in after
    it and stops end_y along. The drawer starts all the way out."""
    S_, cid = C.S_, C.CID
    start = -(C.LD + 50.0)                               # drawer out, its rear face 50 mm in front of the sleeve
    y_in = C.LD + C.REAR_CLR + 40.0                      # the cassette starts 40 mm in front of the sleeve
    lift = 30.0
    items = [C.A_item("cas", rel + f"{cid}_silica-cassette.stl", "Silica cassette", C_CAS, (0, -y_in, 0), ["cassette"]),
             C.A_item("caslid", rel + f"{cid}_silica-cassette-lid.stl", "Silica cassette lid", C_LID, (0, -y_in, cas_at + lift),
                      ["cassette"], flip=True, alpha=0)]
    bay = SILICA_T + SILICA_CLR
    steps = [
        S_(f"Optional: a silica cassette. The sleeve is {bay:g} mm longer at its closed end to make room for it behind the "
           "drawer (sleeve shown see-through).", {**GHOST, "cas": {"hl": 1}}, 0.6, 2.4),
        S_(f"Fill the cassette with about {gel_g:g} g of silica gel beads and press the lid on: its lip locates inside the walls.",
           {**GHOST, "caslid": {"alpha": 1, "move": [0, 0, -lift]}}, 1.4, 1.6),
        S_("With the drawer out, slide the cassette into the sleeve, lid up…", {**GHOST, "cassette": {"move": [0, y_in, 0]}}, 2.4, 0.4),
        S_(f"…to the closed end. 1.0 mm vent slots in its two long walls and in the lid let the air at the silica.",
           {**GHOST, "cassette": {"hl": 1}}, 0.4, 2.4),
        S_((f"Push the drawer in: it stops by its front plate, {C.REAR_CLR:g} mm clear of the cassette, which stays at the back. "
            if end_y == 0 else f"Put the drawer back in front of it: shut, the drawer stops by its front plate, {C.REAR_CLR:g} mm "
            "clear of the cassette. ") + "To recharge the silica, take the drawer out and tip the cassette out.",
           {**GHOST, "drawer": {"move": [0, end_y - start, 0]}, "push": {}}, 2.4, 1.6)]
    return start, items, steps


GHOST, SOLID = {"sleeve": {"alpha": 0.3}}, {"sleeve": {"alpha": 1}}
HL_ALL, HL_D = {"latch": {"hl": 1}}, {"drawer-latch": {"hl": 1}}


def std_animation(box, ov, rel, silica=None):
    S_, oy = C.S_, -(C.LD - 30.0)
    start, xitems, xsteps = silica_intro(box, rel, *silica, 0.0) if silica else (0.0, [], [])
    sleeve, d, lat, arrows = anim_items(box, ov, rel, start)
    sitems, ssteps = stack_part(box, ov, rel, False)
    yb = C.ARM_B[1] - 2.0
    return {"name": "The silica cassette, opening, shutting and stacking" if silica else "Opening, shutting and stacking",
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


def foam_animation(box, ov, rel, pads, posts, silica=None):
    S_, oy = C.S_, -(C.LD - 30.0)
    start, xitems, xsteps = silica_intro(box, rel, *silica, oy) if silica else (oy, [], [])
    sleeve, d, lat, arrows = anim_items(box, ov, rel, start, foam=True)
    lift = 40
    pad = C.A_item("pad", rel + f"{C.CID}_foam-pad.stl", "Foam pad", C_PAD, (0, start, C.HD - F.RECESS + lift), ["drawer"], alpha=0)
    d[1] = {**d[1], "at": [0, round(start, 2), lift + 30], "alpha": 0}
    sitems, ssteps = stack_part(box, ov, rel, True)
    return {"name": "The silica cassette, the foam pad, shutting and stacking" if silica else "The foam pad, shutting and stacking",
            "items": [sleeve] + d + [pad] + lat + arrows + xitems + sitems, "steps": xsteps + [
        S_(f"The foam drawer, pulled out of its sleeve: under the pad there's only the floor and {len(posts)} posts that carry the pad."
           if posts else f"The foam drawer, pulled out of its sleeve: a {F.RECESS:.2f} mm recess over the holes takes the pad.", {}, 0.4, 2.2),
        S_(f"Cut the pad from {F.SHEET_PAD} mm closed-cell foam (cut sheet included) and drop it into the recess.",
           {"pad": {"alpha": 1, "move": [0, 0, -lift], "hl": 1}}, 1.4, 1.6),
        S_(f"The rounds go in through the pad's Ø{pads['dia']:.2f} holes (0.90 × the {C.case_base()} mm case base) " +
           ("and stand on the floor; the foam holds them upright and stops them rattling." if posts else
            "into the hexagonal holes under it. The foam is there to stop them rattling."),
           {"rounds": {"alpha": 1, "move": [0, 0, -lift - 30]}}, 1.6, 2.6),
        S_("Push the drawer in by the front plate (sleeve shown see-through)…", {**GHOST, "drawer": {"move": [0, -oy - 4, 0]}, "push": {}, **HL_D}, 2.4, 0.3),
        S_(f"…until the {C.BUMP:g} mm bumps on its two arms click into the dimples in the sleeve walls: they hold it shut. "
           "Pull the front plate to open it again.", {**GHOST, "drawer": {"move": [0, 4, 0]}, "push": {}, **HL_ALL}, 0.8, 2.6),
        S_("Shut.", SOLID, 0.6, 1.2)] + ssteps}


def build_caliber(prod, ver, spec, cid):
    """One caliber of one version: writes <prod>/models/<ver>/<cid>/ and returns its config.json entry."""
    C.set_caliber(cid)
    CAL, V8 = C.CAL, C.V8
    out, rel, st = prod / "models" / ver / cid, f"models/{ver}/{cid}/", cid
    for f in out.rglob("*") if out.exists() else []:
        if f.is_file():
            f.unlink()
    drawers, silica = spec["drawers"], spec.get("silica", False)
    foam_kind = next((k for k in drawers.values() if k != "std"), None)
    C.BAY = SILICA_T + SILICA_CLR if silica else 0.0       # a longer sleeve: room for the silica cassette
    box, S, D, _, rep, extra = C.build(next(m for m in C.CONCEPTS if m["key"] == "d"))
    fl = box.floor
    F.save(C.stand_pose(S, box.ls), out / f"{st}_sleeve.stl")
    if silica:
        cb, cl, gel_g = silica_cassette(box, S, D, rep)
        cas_z = round(F.save(cb, out / f"{st}_silica-cassette.stl") - fl, 2)
        lid_z = round(F.save(cl, out / f"{st}_silica-cassette-lid.stl", flip_it=True) - fl, 2)   # plate on the bed, lip up
    if "std" in drawers.values():
        F.save(D, out / f"{st}_drawer.stl")
    pads = posts = dias = None
    if foam_kind:
        Df, pads = C.foam_pad(box, D)
        if foam_kind == "light":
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
        if prod == PROD:
            tag, title = f"{V8['name']} slider {ver}", f"Cartridge slider {ver}, {V8['name']}"
        else:
            words = prod.name.replace("-", " ")
            tag, title = f"{V8['name']} {words.replace('cartridge ', '')} {ver}", f"{words.capitalize()} {ver}, {V8['name']}"
        dias = C.pad_svg(out / f"{st}_foam-pad_6.35mm.svg", pads, tag, title)
    if silica:                                              # the fit test is v3's: cut from the sleeve without the bay
        C.BAY = 0.0
        box0, S0, D0, _, _, extra0 = C.build(next(m for m in C.CONCEPTS if m["key"] == "d"))
        C.BAY = SILICA_T + SILICA_CLR
        dc, sc, sy1 = C.coupons("d", box0, S0, D0, extra0)
    else:
        dc, sc, sy1 = C.coupons("d", box, S, D, extra)
    F.save(dc, out / f"{st}_coupon-drawer.stl")
    F.save(C.stand_pose(sc, sy1), out / f"{st}_coupon-sleeve.stl")
    ov = C.overlays("d", box, S, D, extra, out, st)
    (out / ov.pop("coupon_sleeve")).unlink()                # the fit test's overlay: only the prototype's animation uses it
    if cid == "9mm-luger":                                  # the prototype's parts: its slicer estimates hold for them
        c1 = PROD / "prototype" / "c1" / cid
        same = {"sleeve": c1 / "d-locking-stack" / f"{cid}_c1d_sleeve.stl", "drawer": c1 / "d-locking-stack" / f"{cid}_c1d_drawer.stl",
                "drawer-foam": c1 / "e-foam-drawer" / f"{cid}_c1e_drawer.stl",
                "coupon-sleeve": c1 / "d-locking-stack" / f"{cid}_c1d_coupon-sleeve.stl", "coupon-drawer": c1 / "d-locking-stack" / f"{cid}_c1d_coupon-drawer.stl"}
        rep["same_as_prototype"] = {k: sha(out / f"{st}_{k}.stl") == sha(p) for k, p in same.items()
                                    if (out / f"{st}_{k}.stl").exists() and not (silica and k == "sleeve")}
    print(ver, cid, json.dumps(rep), flush=True)

    T = {k: sliced(cid, k) for k in ("sleeve", "drawer", "coupon-sleeve", "coupon-drawer")}
    if silica:
        T.update({k: sliced(cid, k, SLICED_SILICA) for k in ("sleeve", "cassette", "cassette-lid")})
    if foam_kind:
        T["drawer-foam"] = sliced(cid, "drawer-light" if foam_kind == "light" else "drawer-foam")
    pitch = round(box.hs, 2)
    oy = round(-(C.LD - 30.0), 2)
    fit_t, fit_g = tsum(T["coupon-sleeve"][0], T["coupon-drawer"][0]), round(T["coupon-sleeve"][1] + T["coupon-drawer"][1], 1)
    names = {"insert": "drawer.stl" if drawers["insert"] == "std" else "drawer-foam.stl", "insert_foam": "drawer-foam.stl",
             "sleeve": "sleeve.stl", "foam_pad": "foam-pad.stl", "cut_sheet": "foam-pad_6.35mm.svg",
             "coupon_sleeve": "coupon-sleeve.stl", "coupon_drawer": "coupon-drawer.stl"}
    keep = set(drawers) | {"sleeve", "coupon_sleeve", "coupon_drawer"} | ({"foam_pad", "cut_sheet"} if foam_kind else set())
    files = {k: rel + f"{st}_{v}" for k, v in names.items() if k in keep}
    if silica:
        files.update(silica_cassette=rel + f"{st}_silica-cassette.stl", silica_cassette_lid=rel + f"{st}_silica-cassette-lid.stl")
    foam_keys = [k for k, v in drawers.items() if v != "std"]
    rows, n = f"{C.ROWS} rows of {C.COLS}", len(C.holes())
    area = round(pads["cs"].area() / 100, 1) if pads else None

    def drawer_t(kind):
        return T["drawer"] if kind == "std" else T["drawer-foam"]

    def kind_specs(kind):
        t_, g_ = drawer_t(kind)
        o = {}
        if kind == "std":
            o["Drawer"] = (f"hexagonal holes {CAL['d']:.2f} across flats × {CAL['depth']:.2f} deep (the cartridge inserts v8 hole), "
                           f"{rows} at {C.PX} × {C.PY} mm")
        else:
            o["Drawer"] = ((f"light foam drawer: under the {F.SHEET_PAD} mm closed-cell foam pad only the {CAL['floor']} mm floor with "
                            f"Ø{CAL['opening']:.2f} openings and {len(posts)} posts (Ø{2 * min(r for _, _, r in posts):.1f}) that carry the pad; "
                            "the rounds stand on the floor and the foam holds them upright") if kind == "light" else
                           f"the standard drawer with a {F.RECESS:.2f} mm recess over the holes for a {F.SHEET_PAD} mm closed-cell foam pad")
            o["Foam pad"] = (f"{area} cm² of {F.SHEET_PAD} mm closed-cell polyethylene (XLPE) or EVA foam, holes Ø{pads['dia']:.2f} (0.90 × the "
                             f"{C.case_base()} mm case base; fit strip {dias[0]}–{dias[-1]}); cut sheet {st}_foam-pad_6.35mm.svg")
        o["Print"] = (f"about {tsum(T['sleeve'][0], t_)}, {round(T['sleeve'][1] + g_, 1)} g PLA: sleeve {T['sleeve'][0]}, {T['sleeve'][1]} g "
                      f"standing on its closed end; {'drawer' if kind == 'std' else 'foam drawer'} {t_}, {g_} g flat (slicer estimates)")
        return o

    main_kind = drawers["insert"]
    use = "Pinch the front plate in the finger notches and pull; push it in until it clicks. Stack the boxes rib into groove."
    specs = {
        "Holds": (f"{n} rounds of {V8['name']}, case head down in hexagonal holes ({rows})" if main_kind == "std" else
                  f"{n} rounds of {V8['name']}, case head down through a foam pad onto the drawer floor ({rows})"),
        "Box": f"{rep['box_mm'][0]} × {rep['box_mm'][1]} × {rep['box_mm'][2]} mm with the ribs; boxes stack {pitch:g} mm apart",
        **kind_specs(main_kind),
        "Use": use if main_kind == "std" else "Cut the pad from the cut sheet (try the fit strip first) and drop it into the drawer. " + use,
        "Holds shut": f"two {C.BUMP:g} mm bumps on arms in the drawer's sides click into dimples in the sleeve walls",
        "Fit": f"{C.CLR} mm per side drawer to sleeve; rounds {rep['rounds_to_roof_mm']} mm under the roof",
        "Fit test": f"print {st}_coupon-sleeve.stl (standing, with a brim) and {st}_coupon-drawer.stl first: about {fit_t}, {fit_g} g",
    }
    if silica:
        specs["Silica"] = (f"optional: a cassette of about {gel_g:g} g of silica gel in a {SILICA_T + SILICA_CLR:g} mm bay at the closed end "
                           f"(the sleeve is that much longer), behind 1.0 mm vent slots in its long walls and lid; slid in with the "
                           f"drawer out, it stays {C.REAR_CLR:g} mm behind the shut drawer. Cassette {T['cassette'][0]}, {T['cassette'][1]} g "
                           f"(standing, with a brim) and lid {T['cassette-lid'][0]}, {T['cassette-lid'][1]} g PETG. The ribs keep v3's length: boxes with and "
                           "without the bay stack, fronts in line")
    one = len(drawers) == 1                                 # one drawer: nothing to filter by variant
    parts = [{"file": files["sleeve"], "name": "Sleeve", "color": C.C_SLEEVE, "at": [0, 0, -round(fl, 2)], "stand": True}]
    if foam_kind:
        parts.append({"file": files["foam_pad"], "name": "Foam pad", "color": C_PAD, "at": [0, 0, round(C.HD - F.RECESS, 2)],
                      **({} if one else {"variants": foam_keys}), "with_drawer": True})
    print_parts = [{"name": "Sleeve", "time": T["sleeve"][0], "g": T["sleeve"][1]}]
    if silica:
        parts += [{"file": files["silica_cassette"], "name": "Silica cassette", "color": C_CAS, "at": [0, 0, cas_z]},
                  {"file": files["silica_cassette_lid"], "name": "Silica cassette lid", "color": C_LID, "at": [0, 0, lid_z], "flip": True}]
    for k, kind in drawers.items():
        t_, g_ = drawer_t(kind)
        print_parts.append({"name": "Drawer" if kind == "std" else "Foam drawer", "time": t_, "g": g_, **({} if one else {"variants": [k]})})
    if silica:
        print_parts += [{"name": "Silica cassette", "time": T["cassette"][0], "g": T["cassette"][1], "mat": "petg"},
                        {"name": "Silica cassette lid", "time": T["cassette-lid"][0], "g": T["cassette-lid"][1], "mat": "petg"}]
    if foam_kind:
        print_parts.append({"name": f"Foam pad (cut, {F.SHEET_PAD} mm sheet)", "mat": "foam", "area_cm2": area, "thickness": F.SHEET_PAD,
                            **({} if one else {"variants": foam_keys})})
    print_parts.append({"name": "Fit test pieces (once)", "time": fit_t, "g": fit_g, "once": True})
    anims = []
    for k, kind in drawers.items():
        sil = (lid_z, gel_g) if silica else None
        a = std_animation(box, ov, rel, sil) if kind == "std" else foam_animation(box, ov, rel, pads, posts, sil)
        anims.append({"name": a["name"], **({} if one else {"variants": [k]}), "items": a["items"], "steps": a["steps"]})
    note = "The chosen design from prototype C1 (C1-D, locking stack)."
    if cid != "9mm-luger":
        note += (" C1 was prototyped in 9mm Luger only: this caliber is the same box sized from the cartridge inserts v8 hole, "
                 "pitch and height.")
    if cid == "308-win":
        note += (" Like the other calibers it holds 50 rounds (10 rows of 5), which makes a tall box: the rounds stand "
                 f"{CAL['oal']} mm high.")
    note += (" Nothing has been printed yet: the 0.3 mm clearance and the 0.6 mm bumps are assumptions for a 0.4 mm nozzle in PLA, "
             "so print the fit test first.")
    if posts:
        note += " Light foam drawer: whether the foam alone keeps the rounds upright is untested; cut the fit strip first."
    if silica:
        note += (f" Silica cassette: the sleeve is {SILICA_T + SILICA_CLR:g} mm longer for it; the drawer, the fit test and the stacking "
                 f"are unchanged. The {SILICA_T:g} mm cassette size is an assumption, not a tested humidity figure.")
    cal = {
        "id": cid, "name": V8["name"], "label": V8["label"], "color": V8["color"], "capacity": n,
        "cartridge": {"rim_diameter": CAL["rim"], "overall_length": CAL["oal"], "case_base_diameter": C.case_base()},
        "height": round(C.HD, 2), "hole_depth": round(CAL["depth"], 2),
        "holes": [[round(x, 2), round(y, 2)] for x, y in C.holes()],
        "layer_pitch": pitch,
        "open": [0, oy, 0],
        "files": files,
        "parts": parts,
        "specs": specs,
    }
    if silica:
        cal["silica_g"] = gel_g
    if not one:
        cal["variant_specs"] = {k: kind_specs(kind) for k, kind in drawers.items() if k != "insert"}
    cal.update({"print_parts": print_parts,
                "print_source": "PrusaSlicer 2.7.2 estimates, 0.4 mm nozzle, 0.2 mm layers, 3 perimeters, 15 % gyroid, PLA; not a timed print",
                "stack_extra": C.RIB[2], "animations": anims, "note": note})
    (out / "checks.json").write_text(json.dumps(rep, indent=1) + "\n")
    return cal


def build_version(prod, ver, spec):
    cals = [build_caliber(prod, ver, spec, cid) for cid in spec["calibers"]]
    C.set_caliber("9mm-luger")
    C.BAY = 0.0
    return {"title": spec["title"], "version": spec["version"], "design": "C1-D", "description": spec["description"], "calibers": cals}


def inherit(new, ver, base):
    """Store version ver as differences from version base (tools/configlib.py)."""
    e = new[ver]
    cals = configlib.compact({"versions": new}, base, e["calibers"])
    new[ver] = {**{k: v for k, v in e.items() if k != "calibers"}, "inherits": base, "calibers": cals}


def write_config(prod, versions, which, top):
    """Build the versions named in `which`, keep the others' stored config.json entries (newest first); `top` holds the
    product's own fields (title, description, variants, unit)."""
    cfg_p = prod / "config.json"
    cfg = json.loads(cfg_p.read_text()) if cfg_p.exists() else {}
    old = cfg.get("versions", {})
    new = {ver: build_version(prod, ver, spec) if ver in which else old[ver] for ver, spec in versions.items() if ver in which or ver in old}
    for ver in which:
        if versions[ver].get("inherits") in new:
            inherit(new, ver, versions[ver]["inherits"])
    names = {c["id"]: c["name"] for v in configlib.resolve({"versions": new})["versions"].values() for c in v["calibers"]}
    cfg.update(top)
    cfg["status"] = next(iter(new))
    cfg["calibers"] = {cid: names[cid] for cid in ALL if cid in names}
    cfg["variants"] = top["variants"]
    cfg["unit"] = top["unit"]
    cfg["versions"] = new
    cfg_p.write_text(json.dumps(cfg, indent=1, ensure_ascii=False) + "\n")
    subprocess.run([sys.executable, str(ROOT / "tools" / "viewer_meshes.py")], check=True, cwd=ROOT)


def main():
    write_config(PROD, VERSIONS, sys.argv[1:] or list(VERSIONS), {
        "title": "Cartridge slider",
        "description": "A stackable box for 50 rounds in six calibers: a sleeve and a click drawer with our hexagonal holes "
                       "(prototype C1's concept D). v3 (models/v3) has every caliber; the foam drawer is now its own product, "
                       "the foam cartridge slider. v2 and v1 (9mm Luger, standard and foam drawers) stay in models/v2 and "
                       "models/v1, the other C1 concepts in prototype/c1.",
        "variants": {"insert": "Standard drawer", "insert_foam": "Foam drawer"},
        "unit": "Box"})


if __name__ == "__main__":
    main()
