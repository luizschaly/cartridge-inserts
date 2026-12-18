"""Cartridge slider: the chosen design, prototype C1-D (locking stack), in two drawers: standard and foam.

    cd products/cartridge-slider
    python3 generator/build.py

Writes models/<version>/<caliber>/ for every version below and the "versions" entry of config.json, then refreshes the
viewer's small copies. The geometry is prototype C1's (generator/build_c1.py): the D sleeve (closed end, dimples, roof
ribs, floor grooves), the D drawer (two arms with click bumps), and a foam drawer: the same drawer with C1-E's 6.45 mm
recess and a drop-in 6.35 mm closed-cell foam pad (the foam cartridge inserts' pad, holes 0.90 x the case base).

v1: the foam drawer keeps the hexagonal holes under the pad. v2: light foam drawer: under the pad only the floor (with
the round openings) and a few posts that carry the pad are left; the rounds stand on the floor and the foam alone holds
them upright. The sleeve, the standard drawer and the fit test are the same in both.

Coordinates in config.json are the drawer's: the drawer stands on z = 0, shut; the sleeve sits fl (its floor) lower.
"""
import hashlib
import json
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_c1 as C                                                 # noqa: E402
from build_c1 import CAL, CID, F, G, PLA, grams                     # noqa: E402

PROD, ROOT = C.PROD, C.ROOT
C_PAD = F.C_FOAM
OUT, REL = None, None                                  # the version being written: set by build_version()
VERSIONS = {                                           # newest first
    "v2": dict(light=True, title="Locking stack, light foam drawer", version="2.0",
               description="v1 with a lighter foam drawer: under the foam pad only the floor (with the round openings) and "
                           "a few posts that carry the pad are left. The rounds stand on the floor; the foam holds them "
                           "upright. Sleeve, standard drawer and fit test as v1."),
    "v1": dict(light=False, title="Locking stack (C1-D)", version="1.0",
               description="A sleeve and a click drawer for 50 rounds, stackable rib into groove, with a standard drawer or "
                           "a foam drawer (a 6.35 mm closed-cell foam pad over the holes). From prototype C1, concept D."),
}
POST_SPACING = 22.0                                    # light drawer: posts at least this far apart (mm), as the foam inserts

# PrusaSlicer 2.7.2 estimates of the files below (0.4 mm nozzle, 0.2 mm layers, 3 perimeters, 15 % gyroid, PLA): time,
# grams. Refreshed by hand after a change (see the README).
SLICED = {"sleeve": ("7h44", 75.9), "drawer": ("6h57", 66.8), "drawer-foam": ("5h18", 52.2),
          "coupon-sleeve": ("1h31", 16.1), "coupon-drawer": ("1h28", 13.4), "drawer-foam-v2": ("3h30", 36.1)}


def tsum(*ts):
    m = sum(int(t.split("h")[0]) * 60 + int(t.split("h")[1]) for t in ts)
    return f"{m // 60}h{m % 60:02d}"


def sha(p):
    return hashlib.sha1(p.read_bytes()).hexdigest()


def anim_items(box, ov, oy=0.0, foam=False):
    """The scene of an animation, in the drawer's frame: sleeve fl lower; the drawer group starts oy along y."""
    fl, hs = box.floor, box.hs
    zc = (hs - fl) / 2                                     # the front plate's middle, drawer frame
    sleeve = C.A_item("sleeve", REL + f"{CID}_sleeve.stl", "Sleeve", C.C_SLEEVE, (0, 0, -fl), stand=True)
    main = REL + f"{CID}_drawer{'-foam' if foam else ''}.stl"
    d = [C.A_item("drawer", main, "Foam drawer" if foam else "Drawer", C.C_DRAWER, (0, oy, 0), ["drawer"]),
         {"id": "rounds", "rounds": True, "name": "Rounds", "at": [0, round(oy, 2), 0], "group": ["drawer"]}]
    lat = [C.A_item("drawer-latch", REL + ov["drawer"], "Drawer latch", C.C_DRAWER, (0, oy, 0), ["drawer", "latch"], overlay=True),
           C.A_item("sleeve-latch", REL + ov["sleeve"], "Sleeve latch", C.C_SLEEVE, (0, 0, -fl), ["latch"], overlay=True)]
    arrows = [C.arrow("pull", (0, -30, 0), (C.WS / 2, oy - C.PLATE - 3, zc), ["drawer"]),
              C.arrow("push", (0, 30, 0), (C.WS / 2, oy - C.PLATE - 35, zc), ["drawer"])]
    return sleeve, d, lat, arrows


def stack_part(box, ov, foam):
    """A second box above the first, and the ribs and grooves that line them up."""
    fl, hs, rise = box.floor, box.hs, box.hs + 45
    main = REL + f"{CID}_drawer{'-foam' if foam else ''}.stl"
    items = [C.A_item("ribs", REL + ov["ribs"], "Ribs", C.C_SLEEVE, (0, 0, -fl), overlay=True),
             C.A_item("sleeve2", REL + f"{CID}_sleeve.stl", "Sleeve, box 2", C.C_SLEEVE, (0, 0, rise - fl), ["box2"], stand=True, alpha=0),
             C.A_item("drawer2", main, "Drawer, box 2", C.C_DRAWER, (0, 0, rise), ["box2"], alpha=0),
             {"id": "rounds2", "rounds": True, "name": "Rounds, box 2", "at": [0, 0, round(rise, 2)], "group": ["box2"], "alpha": 0},
             C.A_item("grooves", REL + ov["grooves"], "Grooves", C.C_SLEEVE, (0, 0, rise - fl), ["box2"], overlay=True)]
    if foam:
        items.insert(3, C.A_item("pad2", REL + f"{CID}_foam-pad.stl", "Foam pad, box 2", C_PAD, (0, 0, rise + C.HD - F.RECESS), ["box2"], alpha=0))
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


def animations(box, ov, pads, posts=None):
    S_, oy = C.S_, -(C.LD - 30.0)
    ghost, solid = {"sleeve": {"alpha": 0.3}}, {"sleeve": {"alpha": 1}}
    hl_all, hl_d = {"latch": {"hl": 1}}, {"drawer-latch": {"hl": 1}}
    out = []

    sleeve, d, lat, arrows = anim_items(box, ov)
    sitems, ssteps = stack_part(box, ov, False)
    yb = C.ARM_B[1] - 2.0
    out.append({"name": "Opening, shutting and stacking", "variants": ["insert"], "items": [sleeve] + d + lat + arrows + sitems, "steps": [
        S_(f"Shut. Two arms in the drawer's sides carry {C.BUMP:g} mm bumps that sit in dimples in the sleeve walls (sleeve shown see-through).",
           {**ghost, **hl_all}, 1.0, 2.6),
        S_(f"Pinch the front plate in the finger notches and pull: the bumps ride out of the dimples, each arm flexing {C.BUMP - C.CLR:.1f} mm. Click.",
           {**ghost, "drawer": {"move": [0, -4, 0]}, "pull": {}, **hl_all}, 1.0, 1.4),
        S_(f"The bumps rub lightly on the sleeve walls until they leave the sleeve, {yb:.0f} mm out; then the drawer slides freely.",
           {**ghost, "drawer": {"move": [0, oy + 4, 0]}, "pull": {}, **hl_d}, 2.4, 0.8),
        S_(f"Open: {C.rows_out(oy)} of the 10 rows are out of the sleeve. The drawer comes out completely if you keep pulling.", solid, 0.8, 2.2),
        S_("Push it back by the front plate…", {**ghost, "drawer": {"move": [0, -oy - 4, 0]}, "push": {}, **hl_d}, 2.4, 0.3),
        S_("…until the bumps click into the dimples: they hold it shut.", {**ghost, "drawer": {"move": [0, 4, 0]}, "push": {}, **hl_all}, 0.8, 2.0),
        S_("Shut.", solid, 0.6, 1.2)] + ssteps})

    sleeve, d, lat, arrows = anim_items(box, ov, oy, foam=True)
    lift = 40
    pad = C.A_item("pad", REL + f"{CID}_foam-pad.stl", "Foam pad", C_PAD, (0, oy, C.HD - F.RECESS + lift), ["drawer"], alpha=0)
    d[1] = {**d[1], "at": [0, round(oy, 2), lift + 30], "alpha": 0}
    sitems, ssteps = stack_part(box, ov, True)
    out.append({"name": "The foam pad, shutting and stacking", "variants": ["insert_foam"], "items": [sleeve] + d + [pad] + lat + arrows + sitems, "steps": [
        S_(f"The foam drawer, pulled out of its sleeve: under the pad there's only the floor and {len(posts)} posts that carry the pad."
           if posts else f"The foam drawer, pulled out of its sleeve: a {F.RECESS:.2f} mm recess over the holes takes the pad.", {}, 0.4, 2.2),
        S_(f"Cut the pad from {F.SHEET_PAD} mm closed-cell foam (cut sheet included) and drop it into the recess.",
           {"pad": {"alpha": 1, "move": [0, 0, -lift], "hl": 1}}, 1.4, 1.6),
        S_(f"The rounds go in through the pad's Ø{pads['dia']:.2f} holes (0.90 × the {C.case_base()} mm case base) " +
           ("and stand on the floor; the foam holds them upright and stops them rattling." if posts else
            "into the hexagonal holes under it. The foam is there to stop them rattling."),
           {"rounds": {"alpha": 1, "move": [0, 0, -lift - 30]}}, 1.6, 2.6),
        S_("Push the drawer in by the front plate (sleeve shown see-through)…", {**ghost, "drawer": {"move": [0, -oy - 4, 0]}, "push": {}, **hl_d}, 2.4, 0.3),
        S_(f"…until the {C.BUMP:g} mm bumps on its two arms click into the dimples in the sleeve walls: they hold it shut. "
           "Pull the front plate to open it again.", {**ghost, "drawer": {"move": [0, 4, 0]}, "push": {}, **hl_all}, 0.8, 2.6),
        S_("Shut.", solid, 0.6, 1.2)] + ssteps})
    return out


def build_version(ver, spec):
    global OUT, REL
    OUT, REL = PROD / "models" / ver / CID, f"models/{ver}/{CID}/"
    for f in OUT.rglob("*") if OUT.exists() else []:
        if f.is_file():
            f.unlink()
    box, S, D, _, rep, extra = C.build(next(m for m in C.CONCEPTS if m["key"] == "d"))
    Df, pads = C.foam_pad(box, D)
    posts = None
    if spec["light"]:
        fl = box.floor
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
    fl = box.floor
    st = f"{CID}"
    F.save(C.stand_pose(S, box.ls), OUT / f"{st}_sleeve.stl")
    F.save(D, OUT / f"{st}_drawer.stl")
    F.save(Df, OUT / f"{st}_drawer-foam.stl")
    F.save(pads["solid"], OUT / f"{st}_foam-pad.stl")
    dias = C.pad_svg(OUT / f"{st}_foam-pad_6.35mm.svg", pads, f"9mm Luger slider {ver}", f"Cartridge slider {ver}, 9mm Luger")
    dc, sc, sy1 = C.coupons("d", box, S, D, extra)
    F.save(dc, OUT / f"{st}_coupon-drawer.stl")
    F.save(C.stand_pose(sc, sy1), OUT / f"{st}_coupon-sleeve.stl")
    ov = C.overlays("d", box, S, D, extra, OUT, st)
    (OUT / ov.pop("coupon_sleeve")).unlink()                # the fit test's overlay: only the prototype's animation uses it
    # the same parts as the prototype's: the slicer estimates of C1-D (and of C1-E's drawer) hold for them
    c1 = PROD / "prototype" / "c1" / CID
    same = {"sleeve": c1 / "d-locking-stack" / f"{CID}_c1d_sleeve.stl", "drawer": c1 / "d-locking-stack" / f"{CID}_c1d_drawer.stl",
            "drawer-foam": c1 / "e-foam-drawer" / f"{CID}_c1e_drawer.stl",
            "coupon-sleeve": c1 / "d-locking-stack" / f"{CID}_c1d_coupon-sleeve.stl", "coupon-drawer": c1 / "d-locking-stack" / f"{CID}_c1d_coupon-drawer.stl"}
    rep["same_as_prototype"] = {k: sha(OUT / f"{st}_{k}.stl") == sha(p) for k, p in same.items()}
    print(ver, json.dumps(rep), flush=True)

    T = {**SLICED, "drawer-foam": SLICED["drawer-foam-v2"]} if spec["light"] else SLICED
    pitch = round(box.hs, 2)
    oy = round(-(C.LD - 30.0), 2)
    area = round(pads["cs"].area() / 100, 1)
    std_t, std_g = tsum(T["sleeve"][0], T["drawer"][0]), round(T["sleeve"][1] + T["drawer"][1], 1)
    foam_t, foam_g = tsum(T["sleeve"][0], T["drawer-foam"][0]), round(T["sleeve"][1] + T["drawer-foam"][1], 1)
    fit_t, fit_g = tsum(T["coupon-sleeve"][0], T["coupon-drawer"][0]), round(T["coupon-sleeve"][1] + T["coupon-drawer"][1], 1)
    files = {k: REL + f"{st}_{v}" for k, v in {"insert": "drawer.stl", "insert_foam": "drawer-foam.stl", "sleeve": "sleeve.stl",
             "foam_pad": "foam-pad.stl", "cut_sheet": "foam-pad_6.35mm.svg", "coupon_sleeve": "coupon-sleeve.stl",
             "coupon_drawer": "coupon-drawer.stl"}.items()}
    cal = {
        "id": CID, "name": C.V8["name"], "label": C.V8["label"], "color": C.V8["color"], "capacity": len(C.holes()),
        "cartridge": {"rim_diameter": CAL["rim"], "overall_length": CAL["oal"], "case_base_diameter": C.case_base()},
        "height": round(C.HD, 2), "hole_depth": round(CAL["depth"], 2),
        "holes": [[round(x, 2), round(y, 2)] for x, y in C.holes()],
        "layer_pitch": pitch,
        "open": [0, oy, 0],
        "files": files,
        "parts": [{"file": files["sleeve"], "name": "Sleeve", "color": C.C_SLEEVE, "at": [0, 0, -round(fl, 2)], "stand": True},
                  {"file": files["foam_pad"], "name": "Foam pad", "color": C_PAD, "at": [0, 0, round(C.HD - F.RECESS, 2)],
                   "variants": ["insert_foam"], "with_drawer": True}],
        "specs": {
            "Holds": "50 rounds of 9mm Luger, case head down in hexagonal holes (10 rows of 5)",
            "Box": f"{rep['box_mm'][0]} × {rep['box_mm'][1]} × {rep['box_mm'][2]} mm with the ribs; boxes stack {pitch:g} mm apart",
            "Drawer": f"hexagonal holes {CAL['d']:.2f} across flats × {CAL['depth']:.2f} deep (the cartridge inserts v8 hole), "
                      f"10 rows of 5 at {C.PX} × {C.PY} mm",
            "Print": f"about {std_t}, {std_g} g PLA: sleeve {T['sleeve'][0]}, {T['sleeve'][1]} g standing on its closed end; "
                     f"drawer {T['drawer'][0]}, {T['drawer'][1]} g flat (slicer estimates)",
            "Use": "Pinch the front plate in the finger notches and pull; push it in until it clicks. Stack the boxes rib into groove.",
            "Holds shut": f"two {C.BUMP:g} mm bumps on arms in the drawer's sides click into dimples in the sleeve walls",
            "Fit": f"{C.CLR} mm per side drawer to sleeve; rounds {rep['rounds_to_roof_mm']} mm under the roof",
            "Fit test": f"print {st}_coupon-sleeve.stl (standing, with a brim) and {st}_coupon-drawer.stl first: about {fit_t}, {fit_g} g",
        },
        "variant_specs": {"insert_foam": {
            "Drawer": (f"light foam drawer: under the {F.SHEET_PAD} mm closed-cell foam pad only the {CAL['floor']} mm floor with "
                       f"Ø{CAL['opening']:.2f} openings and {len(posts)} posts (Ø{2 * min(r for _, _, r in posts):.1f}) that carry the pad; "
                       "the rounds stand on the floor and the foam holds them upright") if posts else
                      f"the standard drawer with a {F.RECESS:.2f} mm recess over the holes for a {F.SHEET_PAD} mm closed-cell foam pad",
            "Foam pad": f"{area} cm² of {F.SHEET_PAD} mm closed-cell polyethylene (XLPE) or EVA foam, holes Ø{pads['dia']:.2f} (0.90 × the "
                        f"{C.case_base()} mm case base; fit strip {dias[0]}–{dias[-1]}); cut sheet {st}_foam-pad_6.35mm.svg",
            "Print": f"about {foam_t}, {foam_g} g PLA: sleeve {T['sleeve'][0]}, {T['sleeve'][1]} g standing on its closed end; "
                     f"foam drawer {T['drawer-foam'][0]}, {T['drawer-foam'][1]} g flat (slicer estimates)"}},
        "print_parts": [
            {"name": "Sleeve", "time": T["sleeve"][0], "g": T["sleeve"][1]},
            {"name": "Drawer", "time": T["drawer"][0], "g": T["drawer"][1], "variants": ["insert"]},
            {"name": "Foam drawer", "time": T["drawer-foam"][0], "g": T["drawer-foam"][1], "variants": ["insert_foam"]},
            {"name": f"Foam pad (cut, {F.SHEET_PAD} mm sheet)", "mat": "foam", "area_cm2": area, "thickness": F.SHEET_PAD, "variants": ["insert_foam"]},
            {"name": "Fit test pieces (once)", "time": fit_t, "g": fit_g, "once": True}],
        "print_source": "PrusaSlicer 2.7.2 estimates, 0.4 mm nozzle, 0.2 mm layers, 3 perimeters, 15 % gyroid, PLA; not a timed print",
        "stack_extra": C.RIB[2],
        "animations": animations(box, ov, pads, posts),
        "note": "The chosen design from prototype C1 (C1-D, locking stack). Nothing has been printed yet: the 0.3 mm clearance and the "
                "0.6 mm bumps are assumptions for a 0.4 mm nozzle in PLA, so print the fit test first." +
                (" Light foam drawer: whether the foam alone keeps the rounds upright is untested; cut the fit strip first." if posts else ""),
    }
    (OUT / "checks.json").write_text(json.dumps(rep, indent=1) + "\n")
    return {"title": spec["title"], "version": spec["version"], "design": "C1-D", "description": spec["description"], "calibers": [cal]}


def main():
    cfg_p = PROD / "config.json"
    cfg = json.loads(cfg_p.read_text())
    cfg["description"] = ("A stackable box for 50 rounds: a sleeve and a click drawer with our hexagonal holes, with a standard drawer or "
                          "a foam drawer. Prototype C1's concept D: v2 (models/v2) has a light foam drawer, v1 (models/v1) the first one; "
                          "the other C1 concepts stay in prototype/c1.")
    cfg["status"] = next(iter(VERSIONS))
    cfg["variants"] = {"insert": "Standard drawer", "insert_foam": "Foam drawer"}
    cfg["unit"] = "Box"
    cfg["versions"] = {ver: build_version(ver, spec) for ver, spec in VERSIONS.items()}
    cfg_p.write_text(json.dumps(cfg, indent=1, ensure_ascii=False) + "\n")
    subprocess.run([sys.executable, str(ROOT / "tools" / "viewer_meshes.py")], check=True, cwd=ROOT)


if __name__ == "__main__":
    main()
