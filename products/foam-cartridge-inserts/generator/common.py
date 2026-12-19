"""Shared helpers for the foam cartridge inserts: the v8 tray from the cartridge inserts' generator, the foam regions
over the hole blocks, SVG cut files and fit strips. Used by build.py and the prototype build scripts."""
import sys
from contextlib import contextmanager
from pathlib import Path

import numpy as np

PROD = Path(__file__).resolve().parent.parent                  # products/foam-cartridge-inserts
CI = PROD.parent / "cartridge-inserts"
sys.path.insert(0, str(CI / "generator"))

from manifold3d import CrossSection, JoinType, Manifold, OpType   # noqa: E402

import build as B                                                  # noqa: E402
import geometry as G                                               # noqa: E402
import layout as LAY                                               # noqa: E402
from geometry import L, W, PETG, PLA, circle, ext, flip, prism, rrect, text2d, to_mesh, union   # noqa: E402,F401  (re-exported)

SHEET_PAD = 6.35          # 1/4 inch: a common closed-cell foam sheet thickness
RIM_WALL = 1.2           # printed wall kept round a foam region
PAD_CLR = 0.25           # foam pad smaller than its recess, per side
RECESS = SHEET_PAD + 0.1  # recess over the hole blocks: the pad's top sits 0.1 mm under the deck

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


def recess_wrap(rec, H, then=None):
    """Wrap the tray builder: recess `rec` from the top by RECESS, core pockets stop 1.6 mm under it. then(d): more changes."""
    def wrap(orig):
        def body(d):
            d.zone = d.zone + rec.offset(1.0, JoinType.Round)
            d.zone_top = min(d.zone_top, H - RECESS - 1.6)       # 1.6 mm deck under the pad, over the core pockets
            d.extra = d.extra + [ext(rec, H - RECESS, H + 1)]
            if then:
                then(d)
            return orig(d)
        return body
    return wrap


# ---------------------------------------------------------------- light deck: nothing under the foam but the floor
POST_CLR = 0.5           # a post's side to the nearest round's rim (assumption)
POST_R = (1.2, 2.0)      # post radius: at least, at most


def pad_posts(cav, holes, rim, spacing, near_f=1.25):
    """Where the posts that carry the pad go: centres of triangles of three neighbouring holes (the widest gaps between
    rounds; neighbours: up to near_f x the closest pair apart), at least `spacing` apart, the outermost first so the
    pad's edges are carried. Returns [(x, y, r)]."""
    P = np.array(holes, float)
    D = np.hypot(*(P[:, None, :] - P[None, :, :]).transpose(2, 0, 1))
    dmin = D[D > 0].min()
    near = D <= dmin * near_f
    cand = {}
    n = len(P)
    for i in range(n):
        for j in np.nonzero(near[i])[0]:
            if j <= i:
                continue
            for k in np.nonzero(near[i] & near[j])[0]:
                if k <= j:
                    continue
                c = P[[i, j, k]].mean(axis=0)
                cand[(round(c[0], 2), round(c[1], 2))] = c
    inner = cav.offset(-0.3, JoinType.Round)
    mid = np.array(holes).mean(axis=0)
    out = []
    for c in sorted(cand.values(), key=lambda c: -np.hypot(*(c - mid))):
        r = min(POST_R[1], np.hypot(*(P - c).T).min() - rim / 2 - POST_CLR)
        if r < POST_R[0] or (circle(r, c[0], c[1], 32) - inner).area() > 1e-6:
            continue
        if all(np.hypot(c[0] - x, c[1] - y) >= spacing for x, y, _ in out):
            out.append((float(c[0]), float(c[1]), float(r)))
    return out


def lighten(part, cav, holes, rim, opening, z0, floor_z, zpad, spacing, solid=None, near_f=1.25):
    """Take away everything under the foam pad (region cav, from the bottom z0 to the pad's underside zpad) and put back
    only the floor (z0 to floor_z) with its round openings under the rounds, and a few posts that carry the pad.
    The rounds stand on the floor; the foam alone holds them upright. solid: a region made solid from z0 to zpad (the
    band round cav where hollow cores would otherwise be left roofed over nothing). Returns the part and the posts."""
    posts = pad_posts(cav, holes, rim, spacing, near_f)
    out = part - ext(cav, z0 - 1, zpad)
    floor = ext(cav - circles(holes, opening), z0, floor_z)
    cols = [Manifold.cylinder(zpad - floor_z + 0.01, r, r, 32).translate((x, y, floor_z - 0.01)) for x, y, r in posts]
    fill = [ext(solid, z0, zpad)] if solid is not None else []
    return Manifold.batch_boolean([out, floor] + cols + fill, OpType.Add), posts
