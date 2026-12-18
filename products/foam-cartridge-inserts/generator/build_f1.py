"""Foam cartridge inserts, iteration F1: five ways to make the 9mm Luger insert from foam, with tighter holes.

    python3 products/foam-cartridge-inserts/generator/build_f1.py

Every concept keeps the cartridge inserts' v8 tray: 85 x 250 mm, the same 100 hole positions, finger notches, caliber
pocket and silica cassette bands. This script reuses that product's generator (products/cartridge-inserts/generator)
for the layout and the v8 tray, and writes prototype/f1/9mm-luger/<model>/: STL files (each part in its print or cut
pose), SVG cut files for the foam sheets, a fit-test strip per concept and model.json. Then it refreshes the viewer's
small copies (tools/viewer_meshes.py).

Hole sizes are starting points, not verified fits: every concept has a fit strip with five graded holes to print, cut or
cast first. Sizes are set relative to the rim diameter in the cartridge inserts' config.json (9.96 mm for 9mm Luger).
"""
import json
import math
import shutil
import subprocess
import sys
from contextlib import contextmanager
from pathlib import Path

PROD = Path(__file__).resolve().parent.parent                  # products/foam-cartridge-inserts
CI = PROD.parent / "cartridge-inserts"
sys.path.insert(0, str(CI / "generator"))

from manifold3d import CrossSection, JoinType, Manifold, OpType   # noqa: E402

import build as B                                                  # noqa: E402
import geometry as G                                               # noqa: E402
import layout as LAY                                               # noqa: E402
from geometry import L, W, PETG, PLA, circle, ext, flip, prism, rrect, text2d, to_mesh, union   # noqa: E402

CID, IT = "9mm-luger", "f1"
OUT = PROD / "prototype" / IT / CID
SHARED = PROD / "prototype" / IT / "_shared"

SHEET_BASE, SHEET_TOP, SHEET_PAD = 3.2, 12.7, 6.35   # 1/8, 1/2 and 1/4 inch: common closed-cell foam sheet thicknesses
RIM_WALL = 1.2           # printed wall kept round a foam region (C recess, D and E cavities)
PAD_CLR = 0.25           # foam pad smaller than its recess, per side
FOAMY = (0.814, 0.945)   # Filaflex Foamy TDS (2023): g/cm3 printed at 80 % and 90 % flow, 250 C
SOMA15 = 0.240           # Soma Foama 15, free-rise density 240 kg/m3 (Smooth-On)
TPU = 1.22               # varioShore TPU unfoamed (colorFabb); used here for a generic 95A TPU: check your spool

# hole diameter relative to the rim (mm), per concept: what the files are drawn at, and the fit strip's five steps
FIT = {
    "a": dict(drawn=-1.0, strip=(-1.6, -1.3, -1.0, -0.7, -0.4)),   # cut sheet foam: the cut widens holes by its kerf
    "b": dict(drawn=-0.3, strip=(-0.9, -0.6, -0.3, 0.0, 0.3)),     # foamed TPU print, about 60-65 Shore A
    "c": dict(drawn=-1.0, strip=(-1.6, -1.3, -1.0, -0.7, -0.4)),   # cut foam pad
    "d": dict(drawn=-0.6, strip=(-1.2, -0.9, -0.6, -0.3, 0.0)),    # cast silicone foam
    "e": dict(drawn=-0.2, strip=(-0.6, -0.4, -0.2, 0.0, 0.2)),     # 0.9 mm rings of TPU 95A
}
C_CAS, C_FOAM, C_FOAM2, C_TRAY, C_STRIP = "#E3A33B", "#3B4550", "#2E3742", "#7E8A94", "#B0742F"


@contextmanager
def patched(*triples):
    old = [(o, n, getattr(o, n)) for o, n, _ in triples]
    for o, n, v in triples:
        setattr(o, n, v)
    try:
        yield
    finally:
        for o, n, v in old:
            setattr(o, n, v)


def fmt(v):
    return "±0.0" if abs(v) < 1e-9 else f"{v:+.1f}".replace("-", "−")


def circles(points, dia, seg=64):
    return union([circle(dia / 2, x, y, seg) for x, y in points])


def vol(m):
    return m.volume() / 1000.0          # cm3


def smooth(cs, r=1.0):
    """Close up v8's 0.8 mm side flutes: grip grooves are for printed trays, not for foam."""
    return cs.offset(r, JoinType.Round).offset(-r, JoinType.Round)


def inside_pts(region, pts):
    return [(x, y) for x, y in pts if (circle(0.05, x, y, 8) - region).area() < 1e-9]


def save(m, path, flip_it=False):
    """Write a part in its print / cut pose (resting on z = 0, turned over if flip_it); return the z it came from."""
    path.parent.mkdir(parents=True, exist_ok=True)
    b = m.bounding_box()
    m = m.translate((0, 0, -b[2]))
    if flip_it:
        m = flip(m)
    mesh = to_mesh(m)
    assert mesh.is_watertight, path
    mesh.export(path)
    return round(b[2], 3)


# ---------------------------------------------------------------- v8 tray, with variations
def round_hole_cutter(dia, chamfer=0.8):
    def cutter(d):
        H, depth, r = d.H, d.cal["depth"], dia / 2
        c = Manifold.cylinder(depth + 1, r, r, 64).translate((0, 0, H - depth))
        c += Manifold.cylinder(chamfer + 0.01, r, r + chamfer + 0.01, 64).translate((0, 0, H - chamfer))
        fo = d.cal["opening"] / 2
        return c + Manifold.cylinder(H + 2, fo, fo, 64).translate((0, 0, -1))
    return cutter


def no_texture(orig):
    def design(*a, **k):
        d = orig(*a, **k)
        d.texture = {}
        return d
    return design


def core_outside(regions):
    """v8 core pockets, kept out of the foam regions (they are open at the bottom and would pierce the floor)."""
    orig = G.core_pocket
    keep_out = union([r.offset(RIM_WALL, JoinType.Round) for r in regions])

    def core(d):
        m, pocket = orig(d)
        return m - ext(keep_out, -2, d.H + 2), pocket - keep_out
    return core


def v8_parts(c, hole_dia=None, texture=True, core_regions=None, wrap=None):
    patches = []
    if hole_dia:
        patches.append((G, "hole_cutter", round_hole_cutter(hole_dia)))
    if not texture:
        patches.append((LAY, "design", no_texture(LAY.design)))
    if core_regions:
        patches.append((G, "core_pocket", core_outside(core_regions)))
    if wrap:
        patches.append((B, "make_tray_body", wrap(B.make_tray_body)))
    with patched(*patches):
        return B.parts(c)


def foam_regions(p):
    """The two hole blocks as foam regions: the deck outline less RIM_WALL (with straight long sides), from the end cassette band to the centre
    pocket (front block) and mirrored (back block). Every hole of a block lies inside its region."""
    d, bd = p["d"], p["bd"]
    y0 = bd["end"][3] + 0.6                                   # 0.6 mm past the end cassette footprint
    y1 = bd["centre"][2] - B.POCKET_CLR - 0.8                 # 0.8 mm wall to the centre pocket
    side = 0.8 + RIM_WALL                                     # straight long sides, RIM_WALL behind v8's 0.8 mm flutes
    inner = d.deck_outline().offset(-RIM_WALL, JoinType.Round) ^ CrossSection.square((W - 2 * side, L + 2)).translate((side, -1))
    band = lambda a, b: CrossSection.square((W + 2, b - a)).translate((-1, a))
    return [inner ^ band(y0, y1), inner ^ band(L - y1, L - y0)]


def stand_in_rounds(cal, holes, z):
    """Stylised rounds (rim diameter and overall length only), for the assembled views."""
    r, L0 = cal["rim"] / 2, cal["oal"]
    cl = 0.64 * L0
    one = Manifold.cylinder(cl, r * 0.97, r * 0.97, 32)
    one += Manifold.cylinder(0.3 * (L0 - cl), r * 0.9, r * 0.9, 32).translate((0, 0, cl))
    one += Manifold.cylinder(0.7 * (L0 - cl), r * 0.9, r * 0.35, 32).translate((0, 0, cl + 0.3 * (L0 - cl)))
    return Manifold.batch_boolean([one.translate((x, y, z)) for x, y in holes], OpType.Add)


def min_web(cs, lo=0.1, hi=6.0):
    """Thinnest place in a region, roughly: the widest opening (erode then dilate) that keeps 99.5 % of its area."""
    a0 = cs.area()
    for _ in range(14):
        mid = (lo + hi) / 2
        back = cs.offset(-mid / 2, JoinType.Round).offset(mid / 2, JoinType.Round)
        if back.area() > a0 * 0.995:
            lo = mid
        else:
            hi = mid
    return round(lo, 1)


# ---------------------------------------------------------------- SVG cut files
def svg(path, layers, note):
    """layers: [(CrossSection, 'cut' | 'engrave')], millimetres. The model's y up becomes the file's y down."""
    b = union([cs for cs, _ in layers]).bounds()
    w, h = b[2] - b[0] + 4, b[3] - b[1] + 4
    ox, oy = b[0] - 2, b[1] - 2

    def d_of(cs):
        return " ".join("M" + " L".join(f"{x - ox:.3f},{h - (y - oy):.3f}" for x, y in poly) + "Z" for poly in cs.to_polygons())
    body = []
    for cs, kind in layers:
        if kind == "cut":
            body.append(f'<path d="{d_of(cs)}" fill="none" stroke="#ff0000" stroke-width="0.1"/>')
        else:
            body.append(f'<path d="{d_of(cs)}" fill="#000000" fill-rule="evenodd"/>')
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<!-- {note} Red hairlines: cut through. Black: engrave or '
                    f'mark. Units: mm, 1:1. -->\n<svg xmlns="http://www.w3.org/2000/svg" width="{w:.2f}mm" height="{h:.2f}mm" '
                    f'viewBox="0 0 {w:.2f} {h:.2f}">\n' + "\n".join(body) + "\n</svg>\n")


# ---------------------------------------------------------------- fit strips
def strip_layout(cal, n=5):
    px = cal["rim"] + 5.0
    w, h = n * px + 6, cal["rim"] + 13
    xs = [3 + px / 2 + i * px for i in range(n)]
    return w, h, xs, 4.0 + cal["rim"] / 2 + 1.0


def labels(xs, y, dias, cap=2.4):
    return union([text2d(f"{dd:.2f}", cap).translate((x, y)) for x, dd in zip(xs, dias)])


def foam_strip(cal, dias, folder, stem, thick, note):
    w, h, xs, yh = strip_layout(cal, len(dias))
    cs = rrect(w, h, 2.0) - union([circle(dd / 2, x, yh) for x, dd in zip(xs, dias)])
    lab = labels(xs, h - 3.4, dias)
    svg(folder / f"{stem}_fit-strip_{thick:g}mm.svg", [(cs, "cut"), (lab, "engrave")], note)
    save(ext(cs, 0, thick) - ext(lab, thick - 0.3, thick + 1), folder / f"{stem}_fit-strip.stl")
    return f"{stem}_fit-strip.stl"


def printed_strip(cal, dias, folder, stem):
    """A short bar of the tray: full height, five graded round holes with their floor openings, sizes on top."""
    w, h, xs, yh = strip_layout(cal, len(dias))
    H = cal["H"]
    fake = type("D", (), {"H": H, "cal": cal})()
    body = prism(rrect(w, h, 2.0), 0, H, top=("chamfer", 0.6), bottom=("chamfer", 0.4))
    cut = [round_hole_cutter(dd)(fake).translate((x, yh, 0)) for x, dd in zip(xs, dias)]
    cut.append(ext(labels(xs, h - 3.4, dias), H - 0.6, H + 1))
    save(body - Manifold.batch_boolean(cut, OpType.Add), folder / f"{stem}_fit-strip.stl")
    return f"{stem}_fit-strip.stl"


def ring_strip(cal, dias, folder, stem):
    w, h, xs, yh = strip_layout(cal, len(dias))
    H, fl = cal["H"], cal["floor"]
    outer = rrect(w, h, 2.0)
    region = rrect(w - 2 * RIM_WALL, cal["rim"] + 5, 1.0, RIM_WALL, yh - (cal["rim"] + 5) / 2)
    body = prism(outer, 0, H, top=("chamfer", 0.4)) - ext(region, fl, H + 1)
    body -= Manifold.batch_boolean([Manifold.cylinder(fl + 2, cal["opening"] / 2, cal["opening"] / 2, 48).translate((x, yh, -1)) for x in xs], OpType.Add)
    body += ext(union([ring_lattice([(x, yh)], region, dd) for x, dd in zip(xs, dias)]), fl - 0.01, H)
    body -= ext(labels(xs, h - 3.4, dias, 2.2), H - 0.6, H + 1)
    save(body, folder / f"{stem}_fit-strip.stl")
    return f"{stem}_fit-strip.stl"


def cast_strip(cal, dias, folder, stem):
    """A small carrier cup and a pin bar with five graded pins: one pour tells which pin size to use."""
    w, _, xs, _ = strip_layout(cal, len(dias))
    H, fl = cal["H"], cal["floor"]
    h = cal["rim"] + 8
    yh = h / 2
    outer = rrect(w, h, 2.0)
    cav = outer.offset(-RIM_WALL - 0.4, JoinType.Round)
    cup = prism(outer, 0, H, top=("chamfer", 0.4)) - cast_cavity(cav, fl, H) - \
        Manifold.batch_boolean([Manifold.cylinder(fl + 2, cal["opening"] / 2, cal["opening"] / 2, 48).translate((x, yh, -1)) for x in xs], OpType.Add)
    pins, bores = cast_pins(cal, [(x, yh) for x in xs], dias, H)
    bar_cs = outer.offset(1.5, JoinType.Round) + rrect(w + 3, 7, 2.0, -1.5, h)      # a strip along the back for the sizes
    vents = union([circle(1.2, (a + b) / 2, yh, 24) for a, b in zip(xs, xs[1:])])
    lab = labels(xs, h + 3.4, dias, 2.2)
    bar = ext(bar_cs - vents, H, H + 3.0) - ext(lab, H - 1, H + 0.5)          # engraved on the face printed on the bed
    save(cup, folder / f"{stem}_fit-cup.stl")
    save(bar + pins - bores, folder / f"{stem}_fit-pin-bar.stl", flip_it=True)
    return f"{stem}_fit-pin-bar.stl", f"{stem}_fit-cup.stl"


# ---------------------------------------------------------------- concept helpers
def ring_lattice(holes, region, id_, wall=0.9, spoke=1.0, reach=14.5):
    """Thin rings round the holes, tied to their neighbours and to the walls by short spokes, open in between."""
    od = id_ + 2 * wall
    parts = [circles(holes, od)]
    for i, (x, y) in enumerate(holes):
        for u, v in holes[i + 1:]:
            if math.hypot(u - x, v - y) < reach:
                parts.append(bar2d((x, y), (u, v), spoke))
        for a in range(0, 360, 30):
            e = (x + (od / 2 + 4.0) * math.cos(math.radians(a)), y + (od / 2 + 4.0) * math.sin(math.radians(a)))
            b = bar2d((x, y), e, spoke)
            if (b - region).area() > 0.05:                         # this spoke reaches a wall
                parts.append(b)
    return (union(parts) ^ region) - circles(holes, id_)


def bar2d(p, q, w):
    (x0, y0), (x1, y1) = p, q
    ln = math.hypot(x1 - x0, y1 - y0)
    return CrossSection.square((ln, w)).translate((0, -w / 2)).rotate(math.degrees(math.atan2(y1 - y0, x1 - x0))).translate((x0, y0))


def cast_cavity(region, fl, H, lip=0.8, opening=1.2):
    """The mould cavity: the region from the floor up, closing in by `lip` on a 45-degree slope under the top, so
    the cured foam is held in by the carrier. Prints without supports (45 degrees)."""
    z_slope = H - opening - lip
    cav = ext(region, fl, z_slope + 0.01)
    n = 8
    for i in range(n):
        cav += ext(region.offset(-lip * (i + 1) / n, JoinType.Round), z_slope + lip * i / n, z_slope + lip * (i + 1) / n + 0.01)
    return cav + ext(region.offset(-lip, JoinType.Round), H - opening, H + 1)


def cast_pins(cal, pts, dias, H, plate_top=3.0, shell=1.2):
    """Hole-forming pins, from the carrier floor up into the plate; a tip through each floor opening locates them.
    Hollow (a bore from the plate side, `shell` walls) to save filament; returns (pins, bores)."""
    fl, tip = cal["floor"], cal["opening"] / 2 - 0.08
    if not isinstance(dias, (list, tuple)):
        dias = [dias] * len(pts)
    pins = Manifold.batch_boolean([Manifold.cylinder(H + plate_top - fl, dd / 2, dd / 2, 64).translate((x, y, fl)) +
                                   Manifold.cylinder(fl + 0.01, tip, tip, 48).translate((x, y, 0))
                                   for (x, y), dd in zip(pts, dias)], OpType.Add)
    bores = Manifold.batch_boolean([Manifold.cylinder(H + plate_top + 1 - (fl + 1.0), dd / 2 - shell, dd / 2 - shell, 48).translate((x, y, fl + 1.0))
                                    for (x, y), dd in zip(pts, dias)], OpType.Add)
    return pins, bores


def cassettes_on(c, z_deck, pocket=None):
    """The v8 cassettes standing on a deck at z_deck. pocket: the centre cassette's depth below that deck (v8: 0.8)."""
    out = []
    for it in c["cassettes"]["items"]:
        z = z_deck + it["at"][2]
        if pocket is not None and it["name"].startswith("Centre"):
            z += B.POCKET_D - pocket
        out.append({"file": f"../../_shared/{Path(it['file']).name}", "name": it["name"] + " (v8)", "color": it["color"],
                    "at": [it["at"][0], it["at"][1], round(z, 2)], "role": "silica", **({"flip": True} if it.get("flip") else {})})
    return out


def write_model(folder, meta, parts, assembly, strip_files, extra_views=None):
    plist = [{"file": f, "name": nm, "color": col} for f, nm, col, _ in parts]
    for f in strip_files:
        plist.append({"file": f, "name": "Fit strip" + (" cup" if "cup" in f else " pin bar" if "pin-bar" in f else ""),
                      "color": C_TRAY if "cup" in f else C_STRIP})
    views = {"assembly": {"name": "Assembled", "description": "One layer with stand-in rounds and the v8 silica cassettes.",
                          "items": assembly}}
    views.update(extra_views or {})
    svgs = sorted(f.name for f in folder.glob("*.svg"))
    if svgs:
        meta["specs"]["Cut files"] = ", ".join(svgs)
    thumb = folder / "renders" / f"{CID}_{IT}{folder.name[0]}_thumb.jpg"
    if thumb.exists():
        meta["thumbnail"] = f"renders/{thumb.name}"
    meta.update(caliber=CID, parts=plist, views=views,
                roles={"part": "Foam and printed parts", "silica": "v8 silica cassettes", "rounds": "Rounds (stand-ins)"})
    (folder / "model.json").write_text(json.dumps(meta, indent=1, ensure_ascii=False) + "\n")


def item(f, nm, col, z, role="part", flip_it=False):
    return {"file": f, "name": nm, "color": col, "at": [0, 0, z], "role": role, **({"flip": True} if flip_it else {})}


# ---------------------------------------------------------------- the five concepts
def build():
    cfg = json.loads((CI / "config.json").read_text())
    c = next(x for x in cfg["versions"]["v8"]["calibers"] if x["id"] == CID)
    p8 = B.parts(c)
    cal, d8 = p8["cal"], p8["d"]
    rim, H, fl, holes = cal["rim"], cal["H"], cal["floor"], d8.holes
    cx0, cx1, cy0, cy1 = p8["bd"]["centre"]
    ex0, ex1, ey0, ey1 = p8["bd"]["end"]
    regions = foam_regions(p8)
    block_holes = [inside_pts(r, holes) for r in regions]
    assert sum(map(len, block_holes)) == len(holes) == c["capacity"], [len(b) for b in block_holes]
    v8_g = c["mass_g"]["insert"]
    rep = {"caliber": cal["name"], "rim": rim, "v8_tray_g_pla": v8_g, "models": {}}

    # shared pieces: the v8 cassettes, copied unchanged so the prototype stays as it was built; stand-in rounds
    SHARED.mkdir(parents=True, exist_ok=True)
    for it in c["cassettes"]["items"]:
        src = CI / it["file"]
        dst = SHARED / src.name
        if not dst.exists() or dst.read_bytes() != src.read_bytes():
            shutil.copyfile(src, dst)
    z_r = save(stand_in_rounds(cal, holes, fl), SHARED / f"{CID}_{IT}_rounds.stl")
    z_ra = save(stand_in_rounds(cal, holes, SHEET_BASE), SHARED / f"{CID}_{IT}_rounds-on-sheet.stl")
    (SHARED / "README.md").write_text(
        "Shared by the F1 models (folders starting with `_` are not listed as models by the viewer):\n\n"
        "- the cartridge inserts' v8 9mm cassettes and lids, copied unchanged from "
        "`products/cartridge-inserts/models/v8/9mm-luger/` so this iteration keeps them as they were;\n"
        "- stylised stand-in rounds (rim diameter and overall length only) for the assembled views.\n")
    rounds = lambda f, z: {"file": f"../../_shared/{f}", "name": "Rounds (stand-ins)", "color": "#C9A54C", "at": [0, 0, z], "role": "rounds"}

    # ---------------- A: two sheets of cut closed-cell foam, no printed parts
    m = OUT / "a-sheet-foam"
    st = f"{CID}_{IT}a"
    da = rim + FIT["a"]["drawn"]
    pockets = union([rrect(cx1 - cx0, cy1 - cy0, 2.0, cx0, cy0).offset(0.4, JoinType.Round),
                     rrect(ex1 - ex0, ey1 + 2.0, 2.0, ex0, -2.0).offset(0.4, JoinType.Round),          # open at the ends
                     rrect(ex1 - ex0, ey1 + 2.0, 2.0, ex0, L - ey1).offset(0.4, JoinType.Round)])
    base_cs = smooth(d8.outline)
    top_cs = smooth(d8.deck_outline()) - circles(holes, da) - pockets
    label = d8.notes["label"]
    za = save(ext(base_cs, 0, SHEET_BASE) - ext(label, SHEET_BASE - 0.4, SHEET_BASE + 1), m / f"{st}_base-sheet.stl")
    zt = save(ext(top_cs, SHEET_BASE, SHEET_BASE + SHEET_TOP), m / f"{st}_hole-sheet.stl")
    svg(m / f"{st}_base-sheet_3.2mm.svg", [(base_cs, "cut"), (label, "engrave")],
        "F1-A base sheet: 3.2 mm (1/8 in) closed-cell polyethylene (XLPE) or EVA foam.")
    svg(m / f"{st}_hole-sheet_12.7mm.svg", [(top_cs, "cut")],
        f"F1-A hole sheet: 12.7 mm (1/2 in) closed-cell polyethylene (XLPE) or EVA foam. Holes drawn {da:.2f} mm "
        f"(rim {fmt(FIT['a']['drawn'])} mm); the cut widens them by its kerf, so set the size with the fit strip first.")
    dias = [rim + o for o in FIT["a"]["strip"]]
    sa = foam_strip(cal, dias, m, st, SHEET_TOP, "F1-A fit strip: cut it from the hole-sheet foam with the same settings. "
                    "Push a round into each hole by hand; pick the smallest hole that takes it without tearing the foam and lets it lift out easily.")
    va = vol(ext(base_cs, 0, SHEET_BASE)) + vol(ext(top_cs, 0, SHEET_TOP))
    rep["models"]["a"] = dict(hole=round(da, 2), foam_cm3=round(va, 1), min_web=min_web(top_cs))
    write_model(m, {
        "code": "F1-A", "name": "Sheet foam, cut", "status": "concept",
        "summary": "No printing: two sheets of closed-cell foam, cut from the SVG files (laser, CNC drag knife, or a craft "
                   "knife round a paper print) and glued. A 3.2 mm base with the caliber name, and a 12.7 mm hole sheet "
                   "with the tight holes and pockets for the v8 silica cassettes. The cheapest and softest; one layer only.",
        "specs": {"Holes": f"Ø{da:.2f} drawn (rim {fmt(FIT['a']['drawn'])} mm), before the kerf; fit strip {dias[0]:.2f}–{dias[-1]:.2f}",
                  "Foam": "closed-cell polyethylene (XLPE) or EVA: 3.2 mm + 12.7 mm sheets, 15.9 mm in all (v8 tray: 14.96)",
                  "Foam volume": f"{va:.0f} cm³ (mass = volume × your foam's density; not specified here)",
                  "Thinnest foam": f"{rep['models']['a']['min_web']} mm (between holes and pockets)",
                  "Silica": "v8 centre and end cassettes stand in pockets on the base sheet; the end pockets open at the ends",
                  "Stacking": "none: foam can't carry a layer. Use it as the only or the top layer.",
                  "Glue": "contact adhesive or double-sided tape made for PE/EVA foam"}},
        [(f"{st}_base-sheet.stl", "Base sheet (foam)", C_FOAM2, za), (f"{st}_hole-sheet.stl", "Hole sheet (foam)", C_FOAM, zt)],
        [item(f"{st}_base-sheet.stl", "Base sheet (foam)", C_FOAM2, za), item(f"{st}_hole-sheet.stl", "Hole sheet (foam)", C_FOAM, zt),
         rounds(f"{CID}_{IT}_rounds-on-sheet.stl", z_ra)] + cassettes_on(c, SHEET_BASE, pocket=0.0),
        [sa])

    # ---------------- B: the v8 tray printed in one piece in a foaming TPU
    m = OUT / "b-foamed-tpu"
    st = f"{CID}_{IT}b"
    db = rim + FIT["b"]["drawn"]
    pb = v8_parts(c, hole_dia=db, texture=False)
    zb = save(pb["tray"], m / f"{st}_insert.stl")
    sb = printed_strip(cal, [rim + o for o in FIT["b"]["strip"]], m, st)
    vb = vol(pb["tray"])
    rep["models"]["b"] = dict(hole=round(db, 2), cm3=round(vb, 1), g=[round(vb * FOAMY[0]), round(vb * FOAMY[1])])
    write_model(m, {
        "code": "F1-B", "name": "Foamed TPU, printed", "status": "concept",
        "summary": "The v8 tray printed in one piece from a foaming TPU (Filaflex Foamy, colorFabb varioShore TPU). The "
                   "filament foams as it leaves the nozzle, so the tray comes out soft. Round, tighter holes and no knurl; "
                   "otherwise v8, so the v8 cassettes and stacking pins fit as they are.",
        "specs": {"Holes": f"Ø{db:.2f} round (rim {fmt(FIT['b']['drawn'])} mm); v8 is a 10.96 mm hex. Fit strip {rim + FIT['b']['strip'][0]:.2f}–{rim + FIT['b']['strip'][-1]:.2f}",
                  "Volume": f"{vb:.1f} cm³",
                  "Mass": f"{vb * FOAMY[0]:.0f}–{vb * FOAMY[1]:.0f} g at 0.81–0.95 g/cm³ (Filaflex Foamy datasheet, 80–90 % flow); v8 in PLA: {v8_g} g",
                  "Print": "at the filament's foaming temperature with reduced flow (datasheet values); the fit strip uses the same settings",
                  "Stacking": "v8 pins, bosses and cassettes. Whether foamed TPU carries the next layer is untested."}},
        [(f"{st}_insert.stl", "Insert (foamed TPU)", "#2F6F8F", zb)],
        [item(f"{st}_insert.stl", "Insert (foamed TPU)", "#2F6F8F", zb), rounds(f"{CID}_{IT}_rounds.stl", z_r)] + cassettes_on(c, H),
        [sb])

    # ---------------- C: v8 rigid tray with a recess over each hole block and drop-in foam pads
    m = OUT / "c-foam-deck"
    st = f"{CID}_{IT}c"
    dc = rim + FIT["c"]["drawn"]
    rec = union(regions)
    depth_c = SHEET_PAD + 0.1

    def wrap_c(orig):
        def body(d):
            d.zone = d.zone + rec.offset(1.0, JoinType.Round)
            d.zone_top = min(d.zone_top, H - depth_c - 1.6)
            d.extra = d.extra + [ext(rec, H - depth_c, H + 1)]
            return orig(d)
        return body
    pc = v8_parts(c, wrap=wrap_c)
    zc = save(pc["tray"], m / f"{st}_insert.stl")
    pads = [r.offset(-PAD_CLR, JoinType.Round) - circles(bh, dc) for r, bh in zip(regions, block_holes)]
    zp = []
    for pad, nm in zip(pads, ("front", "back")):
        zp.append(save(ext(pad, H - depth_c, H - depth_c + SHEET_PAD), m / f"{st}_deck-pad-{nm}.stl"))
        svg(m / f"{st}_deck-pad-{nm}_6.35mm.svg", [(pad, "cut")],
            f"F1-C deck pad ({nm}): 6.35 mm (1/4 in) closed-cell polyethylene (XLPE) or EVA foam. Holes drawn {dc:.2f} mm "
            f"(rim {fmt(FIT['c']['drawn'])} mm) before the kerf.")
    sc = foam_strip(cal, [rim + o for o in FIT["c"]["strip"]], m, st, SHEET_PAD,
                    "F1-C fit strip: cut it from the pad foam with the same settings; pick the smallest hole that takes a round by hand without tearing and lets it lift out easily.")
    vpad = sum(vol(ext(pp, 0, SHEET_PAD)) for pp in pads)
    gc = vol(pc["tray"]) * PLA
    rep["models"]["c"] = dict(hole=round(dc, 2), tray_g=round(gc, 1), pad_cm3=round(vpad, 1), min_web=min(min_web(pp) for pp in pads))
    write_model(m, {
        "code": "F1-C", "name": "v8 tray + foam deck", "status": "concept",
        "summary": "The v8 tray, printed as now, with a 6.45 mm recess over each hole block. A foam pad with the tight holes "
                   "drops into each recess. The rigid tray keeps v8's strength, stacking and cassettes; the foam only grips the "
                   "rounds, and a worn pad is replaced without reprinting. Pads are cut from 1/4 in sheet or printed in foaming TPU.",
        "specs": {"Holes": f"pad Ø{dc:.2f} drawn (rim {fmt(FIT['c']['drawn'])} mm); below the pad the tray keeps v8's 10.96 mm hex",
                  "Tray": f"{gc:.0f} g PLA (v8: {v8_g} g)",
                  "Pads": f"2 × 6.35 mm closed-cell PE (XLPE) or EVA, {vpad:.0f} cm³ in all, {PAD_CLR} mm smaller than the recess per side",
                  "Thinnest foam": f"{rep['models']['c']['min_web']} mm (pad edge by the finger notches)",
                  "Stacking": "as v8: rigid tray, v8 pins and cassettes"}},
        [(f"{st}_insert.stl", "Tray (PLA)", C_TRAY, zc), (f"{st}_deck-pad-front.stl", "Deck pad, front (foam)", C_FOAM, zp[0]),
         (f"{st}_deck-pad-back.stl", "Deck pad, back (foam)", C_FOAM, zp[1])],
        [item(f"{st}_insert.stl", "Tray (PLA)", C_TRAY, zc), item(f"{st}_deck-pad-front.stl", "Deck pad, front (foam)", C_FOAM, zp[0]),
         item(f"{st}_deck-pad-back.stl", "Deck pad, back (foam)", C_FOAM, zp[1]), rounds(f"{CID}_{IT}_rounds.stl", z_r)] + cassettes_on(c, H),
        [sc])

    # ---------------- D: silicone foam cast into a printed carrier, holes formed by a pin plate
    m = OUT / "d-cast-foam"
    st = f"{CID}_{IT}d"
    dd = rim + FIT["d"]["drawn"]
    pd = v8_parts(c, texture=False, core_regions=regions)
    carrier = pd["tray"]
    foam, plates = Manifold(), []
    for reg, bh in zip(regions, block_holes):
        cav = cast_cavity(reg, fl, H)
        carrier -= cav
        pins, bores = cast_pins(cal, bh, dd, H)
        foam += (cav ^ ext(reg.offset(1, JoinType.Round), fl, H)) - pins
        rb = reg.bounds()
        ym = (rb[1] + rb[3]) / 2
        plate_cs = reg.offset(2.0, JoinType.Round) + rrect(12, 24, 3, -10, ym - 12) + rrect(12, 24, 3, W - 2, ym - 12)   # pull tabs
        rows = {}
        for x, y in bh:
            rows.setdefault(round(y, 1), []).append(x)
        vents = union([circle(1.2, (a + b) / 2, y, 24) for y, xs in rows.items() for a, b in zip(sorted(xs), sorted(xs)[1:])])
        plates.append(ext(plate_cs - vents, H, H + 3.0) + pins - bores)
    zcar = save(carrier, m / f"{st}_carrier.stl")
    zf = save(foam, m / f"{st}_foam-cast.stl")
    zpl = [save(pp, m / f"{st}_pin-plate-{nm}.stl", flip_it=True) for pp, nm in zip(plates, ("front", "back"))]
    sd = cast_strip(cal, [rim + o for o in FIT["d"]["strip"]], m, st)
    vf, gcar, gpl = vol(foam), vol(carrier) * PETG, sum(vol(pp) for pp in plates) * PETG
    rep["models"]["d"] = dict(hole=round(dd, 2), carrier_g=round(gcar, 1), foam_cm3=round(vf, 1), foam_g=round(vf * SOMA15, 1), plates_g=round(gpl, 1))
    write_model(m, {
        "code": "F1-D", "name": "Cast silicone foam", "status": "concept",
        "summary": "The printed carrier is its own mould. Pour platinum silicone foam (Smooth-On Soma Foama 15) into each "
                   "hole block, press the pin plate on, let it cure and pull the plate. The pins leave smooth, tight holes, "
                   "and the foam stays in the carrier, held under a 45° lip. Carrier and plates are reusable for the next tray.",
        "specs": {"Holes": f"Ø{dd:.2f} pins (rim {fmt(FIT['d']['drawn'])} mm); fit cup and pin bar {rim + FIT['d']['strip'][0]:.2f}–{rim + FIT['d']['strip'][-1]:.2f}",
                  "Carrier": f"{gcar:.0f} g PETG; stays in the insert (v8 tray in PLA: {v8_g} g)",
                  "Foam": f"{vf:.0f} cm³, about {vf * SOMA15:.0f} g of Soma Foama 15 at its 240 kg/m³ free-rise density; it rises about 4×, so mix about a quarter of the cavity volume and let the rest vent",
                  "Pin plates": f"2, {gpl:.0f} g PETG in all, reusable. Tips through the floor openings locate them; vents between the pins let air and excess foam out",
                  "Release": "release agent on the pins and plate (for example Smooth-On Ease Release 200). Pour the fit cup first: it checks the cure against your printed plastic and release agent, and the hole size",
                  "Stacking": "as v8: rigid carrier, v8 pins and cassettes"}},
        [(f"{st}_carrier.stl", "Carrier (PETG)", C_TRAY, zcar), (f"{st}_foam-cast.stl", "Cast foam (silicone)", C_FOAM, zf),
         (f"{st}_pin-plate-front.stl", "Pin plate, front (mould)", C_CAS, zpl[0]), (f"{st}_pin-plate-back.stl", "Pin plate, back (mould)", C_CAS, zpl[1])],
        [item(f"{st}_carrier.stl", "Carrier (PETG)", C_TRAY, zcar), item(f"{st}_foam-cast.stl", "Cast foam (silicone)", C_FOAM, zf),
         rounds(f"{CID}_{IT}_rounds.stl", z_r)] + cassettes_on(c, H),
        list(sd),
        {"casting": {"name": "Casting", "description": "The carrier with both pin plates pressed on, as the foam cures.",
                     "items": [item(f"{st}_carrier.stl", "Carrier (PETG)", C_TRAY, zcar), item(f"{st}_foam-cast.stl", "Cast foam (silicone)", C_FOAM, zf),
                               item(f"{st}_pin-plate-front.stl", "Pin plate, front", C_CAS, zpl[0], flip_it=True),
                               item(f"{st}_pin-plate-back.stl", "Pin plate, back", C_CAS, zpl[1], flip_it=True)]}})

    # ---------------- E: standard TPU 95A as a ring lattice: foam made from geometry
    m = OUT / "e-ring-lattice"
    st = f"{CID}_{IT}e"
    de = rim + FIT["e"]["drawn"]
    pe = v8_parts(c, texture=False, core_regions=regions)
    te = pe["tray"]
    for reg, bh in zip(regions, block_holes):
        te = te - ext(reg, fl, H + 1) + ext(ring_lattice(bh, reg, de), fl - 0.01, H)
    ze = save(te, m / f"{st}_insert.stl")
    se = ring_strip(cal, [rim + o for o in FIT["e"]["strip"]], m, st)
    ve = vol(te)
    rep["models"]["e"] = dict(hole=round(de, 2), cm3=round(ve, 1), g=round(ve * TPU, 1))
    write_model(m, {
        "code": "F1-E", "name": "TPU ring lattice", "status": "concept",
        "summary": "Foam made from geometry instead of a foaming filament: each hole is a 0.9 mm ring of ordinary TPU 95A, "
                   "tied to its neighbours and to the walls by 1 mm spokes and open in between, like a coarse foam. Each "
                   "ring flexes round its round. Solid v8 end bands, caliber pocket and pins keep the cassettes and stacking.",
        "specs": {"Holes": f"Ø{de:.2f} rings (rim {fmt(FIT['e']['drawn'])} mm), 0.9 mm walls, 1.0 mm spokes; fit strip {rim + FIT['e']['strip'][0]:.2f}–{rim + FIT['e']['strip'][-1]:.2f}",
                  "Volume": f"{ve:.1f} cm³",
                  "Mass": f"about {ve * TPU:.0f} g at {TPU} g/cm³ (assumed: check your TPU's datasheet); v8 in PLA: {v8_g} g",
                  "Print": "any TPU 95A, no foaming needed; rings and spokes are two extrusion lines wide with a 0.4 mm nozzle",
                  "Stacking": "v8 pins and cassettes on solid TPU bands. Whether 95A carries the next layer is untested."}},
        [(f"{st}_insert.stl", "Insert (TPU 95A)", "#5E7F3A", ze)],
        [item(f"{st}_insert.stl", "Insert (TPU 95A)", "#5E7F3A", ze), rounds(f"{CID}_{IT}_rounds.stl", z_r)] + cassettes_on(c, H),
        [se])

    # v8's own check: two layers with stand-in rounds and cassettes must not overlap; bosses clear of the holes.
    # (For D and E it checks the carrier before the foam cavities are cut, which only removes material.)
    for k, pp in (("b", pb), ("c", pc), ("d", pd), ("e", pe)):
        if k in ("d", "e"):
            pp = dict(pp, tray=carrier if k == "d" else te)
        cl, ok = B.check(pp)
        fit = [v for a, b, v in cl if a.startswith("tray") and b.startswith("rounds")]
        rep["models"][k]["v8_stack_check"] = dict(clashes=[x for x in cl if not (x[0].startswith("tray") and x[1].startswith("rounds"))],
                                                  bosses_clear=ok, interference_mm3_per_tray=fit[0] if fit else 0.0)
    (PROD / "prototype" / IT / "_build.json").write_text(json.dumps(rep, indent=1) + "\n")
    return rep


if __name__ == "__main__":
    print(json.dumps(build(), indent=1))
    subprocess.run([sys.executable, str(PROD.parent.parent / "tools" / "viewer_meshes.py")], check=True)
