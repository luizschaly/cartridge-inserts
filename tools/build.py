#!/usr/bin/env python3
"""Build the cartridge insert family from calibers.json + standards.json.

Everything is derived from the box the inserts must fit (box_* in standards.json). Change
the box and every insert re-solves its layout, capacity, ID band, notches, ridges and posts.
Functional sizes (clearances, wall minimums, chamfers, label minimums) never scale, so a
bigger or smaller box can't produce a weaker part; the build validates every output.

Usage:
    python3 tools/build.py                          # every caliber, current box
    python3 tools/build.py 22-lr 9mm-luger          # selected calibers
    python3 tools/build.py --box 100x300            # another box (outer W x L, mm)
    python3 tools/build.py --box 100x300 --set box_wall=2.5 --set box_inner_corner_radius=5
    python3 tools/build.py --set 22-lr.columns=7    # per-caliber override
    python3 tools/build.py --box 100x300 --out builds/box-100x300   # keep the default set untouched
    python3 tools/build.py --no-render              # geometry + checks only

Per caliber, under <out>/<id>/:
    <id>_insert.stl, <id>_insert-ridged.stl, <id>_stack-post.stl
    <id>_spec.json             box fit, layout, stacking, validation results
    <id>_{insert,insert-ridged,underside,stack}_preview.png
"""
import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np
import trimesh
from manifold3d import CrossSection, JoinType, Manifold, OpType
from matplotlib.font_manager import FontProperties
from matplotlib.textpath import TextPath

ROOT = Path(__file__).resolve().parent.parent
TOKEN_COLOR = "#C9A65E"
POST_COLOR = "#2E333B"


# ---------------------------------------------------------------- helpers
def load():
    cals = json.loads((ROOT / "calibers.json").read_text())["calibers"]
    std = json.loads((ROOT / "standards.json").read_text())
    return cals, std


def rrect(w, h, r, x=0.0, y=0.0):
    r = max(min(r, w / 2 - 0.01, h / 2 - 0.01), 0.01)
    return (
        CrossSection.square((w - 2 * r, h - 2 * r))
        .translate((x + r, y + r))
        .offset(r, JoinType.Round, quality=48)
    )


def slab(w, l, r, z0, z1, inset=0.0, x=0.0, y=0.0):
    return Manifold.extrude(rrect(w - 2 * inset, l - 2 * inset, r - inset, x + inset, y + inset), z1 - z0).translate((0, 0, z0))


def chamfered_block(w, l, h, r, top_c, bot_c, x=0.0, y=0.0):
    """Rounded-rectangle block with 45-degree chamfers on top and bottom edges."""
    parts = [
        slab(w, l, r, 0, 0.01, bot_c, x, y),
        slab(w, l, r, bot_c, h - top_c, 0, x, y),
        slab(w, l, r, h - 0.01, h, top_c, x, y),
    ]
    return Manifold.batch_hull(parts)


def text_section(text, height, font):
    family, _, weight = font.partition(":")
    fp = FontProperties(family=family, weight=weight or "normal")
    polys = [p for p in TextPath((0, 0), text, size=1.0, prop=fp).to_polygons() if len(p) >= 3]
    cs = CrossSection()
    for p in polys:  # even-odd fill so counters (0, 8, A, R) stay open
        p = np.asarray(p, dtype=float)
        x, y = p[:, 0], p[:, 1]
        if np.dot(x, np.roll(y, -1)) - np.dot(y, np.roll(x, -1)) < 0:
            p = p[::-1]
        c = CrossSection(p)
        cs = (cs - c) + (c - cs)
    # Scale by cap height ("H") so every label has the same visual size.
    ref = TextPath((0, 0), "H", size=1.0, prop=fp).get_extents()
    lo = np.array(cs.bounds()[:2])
    s = height / ref.height
    cs = cs.translate((-lo[0], -ref.y0)).scale((s, s))
    b = cs.bounds()
    return cs, (b[2] - b[0], b[3] - b[1]), b[1]


def text_cutter(text, height, font, depth, max_w=None):
    """Text extruded along +Z, centred on the origin in XY, occupying z in [-depth, 1]."""
    cs, (tw, th), y0 = text_section(text, height, font)
    if max_w and tw > max_w:
        k = max_w / tw
        cs, tw, th, y0 = cs.scale((k, k)), tw * k, th * k, y0 * k
    cap = height if not max_w or tw <= max_w else height * (max_w / tw)
    cs = cs.translate((-tw / 2, -cap / 2))
    return Manifold.extrude(cs, depth + 1).translate((0, 0, -depth))


def on_end_faces(cutter, length, cx, cz):
    """Place a text cutter on the front (y=0) and back (y=length) faces, both readable from outside."""
    rx = cutter.rotate((90, 0, 0))  # text XY -> XZ, extrusion -> -Y; cut zone y in [-1, depth]
    front = rx.translate((cx, 0, cz))
    back = rx.rotate((0, 0, 180)).translate((cx, length, cz))
    return front + back


def to_trimesh(m):
    mesh = m.to_mesh()
    return trimesh.Trimesh(vertices=mesh.vert_properties[:, :3], faces=mesh.tri_verts)


# ---------------------------------------------------------------- dimensions
def envelope(std):
    """Insert envelope from the box: outer - 2 walls - 2 clearances (per axis)."""
    W = std["box_outer_width"] - 2 * std["box_wall"] - 2 * std["box_insert_clearance"]
    L = std["box_outer_length"] - 2 * std["box_wall"] - 2 * std["box_insert_clearance"]
    return W, L


def corner_radius(std):
    # Never tighter than the box's inside corner, so the insert can't jam in a molded box.
    return max(std["insert_min_corner_radius"], std["box_inner_corner_radius"] or 0)


def post_hole_offset(std):
    """Centre of the corner post socket, measured from its corner of the envelope.

    Sized for the narrower ridged body so both variants share the same sockets (posts are
    interchangeable). Keeps core_outer_wall to the side, core_outer_wall + label_depth to the end
    and stays inside the rounded corner, whatever the box's corner radius is."""
    rp = std["post_hole_dia"] / 2
    ow, rr, rc = std["core_outer_wall"], std["ridge_radius"], corner_radius(std)
    a, b = rr + ow + rp, ow + std["label_depth"] + rp
    cx, cy, q = rr + rc, rc, rc - ow - rp  # corner arc centre; allowed radius around it
    if a >= cx or b >= cy or np.hypot(cx - a, cy - b) <= max(q, 0):
        return a, b
    if q <= 0:
        return max(a, cx), max(b, cy)
    t = np.sqrt(0.5)
    return max(a, cx - q * t), max(b, cy - q * t)


class LayoutError(Exception):
    """The caliber physically cannot fit this box (not even one row per block)."""


def solve_layout(cal, std, W, L):
    """Square-pitch grid in two blocks around a central ID band.

    Columns: cal.columns or default_columns (reduced only if they cannot fit).
    Wall:    wall_target, squeezed down to wall_between_holes if needed for the columns.
    Band:    id_band_min, widened if the outer holes would come too close to a finger notch.
    Rows:    as many as fit, then reduced until capacity is a multiple of count_step
             (or equals cal.capacity if given). Both blocks hold the same number of rows.
             If no row count meets the rule (small box), the most rows that fit are used and
             the layout is flagged count_step_relaxed.
    Spare:   leftover length is split in three: both end margins and the band grow equally.
    """
    d = cal["rim_dia"] + std["hole_clearance"]
    r = d / 2
    field_w = W - 2 * std["ridge_radius"] - 2 * std["hole_margin"]  # sized for the narrower ridged body
    rp = std["post_hole_dia"] / 2
    wmin, wtgt = std["wall_between_holes"], std["wall_target"]
    cols = cal.get("columns", std["default_columns"])
    while cols > 1 and cols * d + (cols - 1) * wmin > field_w:
        cols -= 1
    wall = wtgt if cols == 1 else min(wtgt, (field_w - cols * d) / (cols - 1))
    p = d + wall
    x0 = W / 2 - (cols - 1) * p / 2
    # End margin: hole_margin, or more if the corner post socket needs room beside the first row.
    xp, yp = post_hole_offset(std)
    need = r + rp + wmin
    dx = abs(x0 - xp)
    y_first = max(std["hole_margin"] + r, yp + np.sqrt(max(need * need - dx * dx, 0.0)))
    m_end = y_first - r
    field_l = L - 2 * m_end
    # Band wide enough that the outer columns clear the notches by notch_min_wall.
    R = std["notch_width"] / 2
    ax = std["notch_depth"] - R
    lim = R + r + std["notch_min_wall"]
    dx = x0 - ax
    dy_req = np.sqrt(max(lim * lim - dx * dx, 0.0))
    band = max(std["id_band_min"], 2 * (dy_req - r) + 0.01)
    half = (field_l - band) / 2
    n = n_max = int(np.floor((half + wall) / p + 1e-9))
    if n_max < 1:
        raise LayoutError(f"{cal['id']}: does not fit a {W:.1f} x {L:.1f} insert (needs >= {2 * p - 2 * wall + band + 2 * m_end:.1f} mm length)")
    step = cal.get("count_step", std["count_step"])
    target = cal.get("capacity")
    while n > 0:
        cap = cols * 2 * n
        if (target and cap == target) or (not target and cap % step == 0):
            break
        n -= 1
    relaxed = n <= 0
    if relaxed:
        n = n_max
    # Spare length (left after rounding capacity down) is shared equally by the band and both ends.
    used = 2 * (n * p - wall) + band
    band += max(field_l - used, 0) / 3
    return {"cols": cols, "rows_per_block": n, "hole_d": d, "wall": wall, "pitch": p, "band": band, "x0": x0,
            "relaxed": relaxed}


def compute(cal, std):
    W, L = envelope(std)
    lay = solve_layout(cal, std, W, L)
    d, p, n, cols = lay["hole_d"], lay["pitch"], lay["rows_per_block"], lay["cols"]
    depth = round(min(cal["oal"] * std["hole_depth_ratio"], std["hole_depth_max"]), 2)
    H = round(depth + std["floor_thickness"], 2)
    exposed = round(cal["oal"] - depth, 2)
    end_margin = L / 2 - lay["band"] / 2 - d - (n - 1) * p
    need_h = round(H + exposed, 2)
    bih = std.get("box_inner_height")
    spec = {
        "id": cal["id"],
        "name": cal["name"],
        "capacity": cols * 2 * n,
        "layout": {"columns": cols, "rows": 2 * n, "rows_per_block": n, "id_band": round(lay["band"], 2),
                   "pitch_square": round(p, 2), "x0": round(lay["x0"], 3), "end_margin": round(end_margin, 2),
                   "count_step": cal.get("count_step", std["count_step"]),
                   "count_step_relaxed": lay["relaxed"]},
        "box_fit": {
            "box_outer_W_x_L": [std["box_outer_width"], std["box_outer_length"]],
            "box_wall": std["box_wall"],
            "box_interior_W_x_L": [std["box_outer_width"] - 2 * std["box_wall"], std["box_outer_length"] - 2 * std["box_wall"]],
            "box_inner_corner_radius": std["box_inner_corner_radius"],
            "insert_corner_radius": corner_radius(std),
            "inner_height_needed_1_layer": need_h,
            "box_inner_height": bih,
            "fits_height": None if bih is None else bool(bih >= need_h),
        },
        "insert": {
            "envelope_W_x_L": [round(W, 2), round(L, 2)],
            "clearance_to_box_per_side": std["box_insert_clearance"],
            "height": H,
            "standard_body_W": round(W, 2),
            "ridged_body_W": round(W - 2 * std["ridge_radius"], 2),
            "ridge_protrusion": std["ridge_radius"],
            "hole_diameter": round(d, 2),
            "hole_pitch_x_y": [round(p, 2), round(p, 2)],
            "min_wall_between_holes": round(lay["wall"], 2),
            "hole_depth": depth,
            "cartridge_exposed_above_insert": exposed,
            "finger_notch_W_x_depth": [std["notch_width"], std["notch_depth"]],
            "post_hole_diameter": std["post_hole_dia"],
            "floor_opening_diameter": round(floor_opening(cal, std), 2),
            "tube_windows": bool(std.get("core_windows")),
            "post_hole_centres": [[round(x, 3), round(y, 3)] for x, y in post_holes_from(std, W, L)],
        },
        **({"provisional": cal["provisional"]} if cal.get("provisional") else {}),
    }
    spec["holes_omitted_for_notches"] = len(grid_centers(spec, std)) - len(hole_centers(spec, std))
    hc = np.array(hole_centers(spec, std))
    spec["insert"]["post_hole_wall_to_cartridge_hole"] = round(float(min(
        np.min(np.hypot(hc[:, 0] - x, hc[:, 1] - y)) for x, y in post_holes(spec)) - d / 2 - std["post_hole_dia"] / 2), 2)
    return spec


def post_holes_from(std, W, L):
    xp, yp = post_hole_offset(std)
    return [(xp, yp), (W - xp, yp), (xp, L - yp), (W - xp, L - yp)]


def post_holes(spec):
    return [tuple(c) for c in spec["insert"]["post_hole_centres"]]


def notch_axes(spec, std):
    """Vertical axes of the two finger-notch cylinders, mid-length on each long side."""
    W, L = spec["insert"]["envelope_W_x_L"]
    R = std["notch_width"] / 2
    off = std["notch_depth"] - R  # measured from the shared envelope edge
    return R, [(off, L / 2), (W - off, L / 2)]


def hole_centers(spec, std):
    """Grid positions minus any hole that would break into a finger notch (none, by construction)."""
    R, axes = notch_axes(spec, std)
    lim = R + spec["insert"]["hole_diameter"] / 2 + std["notch_min_wall"]
    return [(x, y) for x, y in grid_centers(spec, std)
            if all(np.hypot(x - ax, y - ay) >= lim - 1e-6 for ax, ay in axes)]


def grid_centers(spec, std):
    lay, ins = spec["layout"], spec["insert"]
    L = ins["envelope_W_x_L"][1]
    p, r, n = lay["pitch_square"], ins["hole_diameter"] / 2, lay["rows_per_block"]
    lo0 = L / 2 - lay["id_band"] / 2 - r - (n - 1) * p
    hi0 = L / 2 + lay["id_band"] / 2 + r
    ys = [lo0 + j * p for j in range(n)] + [hi0 + j * p for j in range(n)]
    return [(lay["x0"] + i * p, y) for i in range(lay["columns"]) for y in ys]


# ---------------------------------------------------------------- insert
def build_insert(cal, std, spec, ridged):
    ins = spec["insert"]
    W, L = ins["envelope_W_x_L"]
    H = ins["height"]
    rr = std["ridge_radius"]
    bw = ins["ridged_body_W"] if ridged else W
    bx = (W - bw) / 2
    tc, bc = std["insert_top_chamfer"], std["insert_bottom_chamfer"]
    rc = corner_radius(std)
    body = chamfered_block(bw, L, H, rc, tc, bc, bx, 0)

    if ridged:
        # Two horizontal capsule ridges per long side, centred on the wall surface: half-embedded,
        # so they read as part of the body. Ridge tips land exactly on the shared envelope.
        seg = 32
        ridges = []
        gap = std["notch_width"] / 2 + 4.0  # ridges stop short of the finger notch
        spans = [(std["ridge_end_inset"], L / 2 - gap), (L / 2 + gap, L - std["ridge_end_inset"])]
        for f in std["ridge_heights"]:
            z = H * f
            for x in (bx, bx + bw):
                for y0, y1 in spans:
                    a = Manifold.sphere(rr, seg).translate((x, y0, z))
                    b = Manifold.sphere(rr, seg).translate((x, y1, z))
                    ridges.append(Manifold.batch_hull([a, b]))
        body = Manifold.batch_boolean([body] + ridges, OpType.Add)

    centers = hole_centers(spec, std)
    r = ins["hole_diameter"] / 2
    depth = ins["hole_depth"]
    c = std["hole_top_chamfer"]
    seg = std["circle_segments"]
    hole = Manifold.cylinder(depth + 1, r, r, seg).translate((0, 0, H - depth))
    hole += Manifold.cylinder(c + 0.01, r, r + c + 0.01, seg).translate((0, 0, H - c))
    fo = floor_opening(cal, std) / 2  # ledge floor: the rim rests on a ring, the middle is open
    if fo > 0:
        hole += Manifold.cylinder(H + 2, fo, fo, seg).translate((0, 0, -1))
    cutters = [hole.translate((x, y, 0)) for x, y in centers]
    # Corner post sockets: same floor level as the cartridge holes, peg hole through the floor.
    rp = std["post_hole_dia"] / 2
    sock = Manifold.cylinder(depth + 1, rp, rp, 48).translate((0, 0, H - depth))
    sock += Manifold.cylinder(c + 0.01, rp, rp + c + 0.01, 48).translate((0, 0, H - c))
    pr = std["pushout_hole_dia"] / 2
    sock += Manifold.cylinder(H + 2, pr, pr, 32).translate((0, 0, -1))
    cutters += [sock.translate((x, y, 0)) for x, y in post_holes(spec)]

    # Finger notches: rounded U-pockets mid-length on both long sides, open at the top,
    # so fingers can reach down beside the insert to lift it out of the box.
    R, axes = notch_axes(spec, std)
    nf = std["notch_floor"]
    for ax, ay in axes:
        n = Manifold.cylinder(H - nf + 1, R, R, 96).translate((ax, ay, nf))
        n += Manifold.cylinder(tc + 0.01, R, R + tc + 0.01, 96).translate((ax, ay, H - tc))
        cutters.append(n)

    # Granular texture: regular hex grid of shallow hexagonal-pyramid dimples on the top deck,
    # inside a smooth border band (texture vs. smooth contrast).
    p, cr, td = std["texture_pitch"], std["texture_cell_radius"], std["texture_depth"]
    margin = tc + std["texture_border"]
    keep_out = r + c + cr + 0.2
    dimple = Manifold.cylinder(td + 0.05, 0, cr * (td + 0.05) / td, 6).translate((0, 0, H - td))
    cpts = np.array(list(centers) + post_holes(spec))
    band = spec["layout"]["id_band"]
    band_keep = band / 2 + cr + 0.3  # the ID band stays smooth
    dy = p * np.sqrt(3) / 2
    y = margin + cr
    row = 0
    while y <= L - margin - cr:
        x = bx + margin + cr + (p / 2 if row % 2 else 0)
        while x <= bx + bw - margin - cr:
            if abs(y - L / 2) > band_keep and np.min(np.hypot(cpts[:, 0] - x, cpts[:, 1] - y)) > keep_out:
                cutters.append(dimple.translate((x, y, 0)))
            x += p
        y += dy
        row += 1

    # Caliber name on both short end faces.
    lh = min(std["end_label_height"], (H - tc - bc) * 0.55)
    txt = text_cutter(cal["label"], lh, std["label_font"], std["label_depth"], max_w=bw - 12)
    cutters.append(on_end_faces(txt, L, W / 2, (H + bc - tc) / 2))

    # ID band: caliber name + capacity engraved on the smooth band between the notches,
    # readable from the front end, visible from above when the insert sits in its box.
    cutters += id_band_cutters(cal, std, spec, H)

    if std.get("core_enabled"):
        cutters.append(core_pockets(std, spec, centers, bx, bw, L, H))
        if std.get("core_windows"):
            w = core_windows(std, spec, centers, bx, bw, L, H)
            if w is not None:
                cutters.append(w)

    body -= Manifold.batch_boolean(cutters, OpType.Add)
    return body


def core_region(std, spec, centers, bx, bw, L):
    """2D area under the deck that can be hollowed: everything except walls around holes,
    the outer skin and the finger notches. Slivers narrower than core_min_feature are dropped,
    and ribs split any area wider than core_max_span so every pocket ceiling bridges cleanly."""
    ow = std["core_outer_wall"]
    owe = ow + std["label_depth"]  # end faces carry engraved labels: keep a full skin behind them
    region = rrect(bw - 2 * ow, L - 2 * owe, max(corner_radius(std) - ow, 0.5), bx + ow, owe)
    rk = spec["insert"]["hole_diameter"] / 2 + std["core_hole_wall"]
    keep = [CrossSection.circle(rk, 48).translate((x, y)) for x, y in centers]
    rkp = std["post_hole_dia"] / 2 + std["core_hole_wall"]
    keep += [CrossSection.circle(rkp, 48).translate((x, y)) for x, y in post_holes(spec)]
    R, axes = notch_axes(spec, std)
    keep += [CrossSection.circle(R + std["core_notch_wall"], 96).translate((ax, ay)) for ax, ay in axes]
    region -= CrossSection.batch_boolean(keep, OpType.Add)
    h = std["core_min_feature"] / 2
    region = region.offset(-h, JoinType.Round, quality=24).offset(h, JoinType.Round, quality=24)
    # Bridging ribs: a square grid with pitch core_max_span, only where pockets would be too wide.
    span, rib = std["core_max_span"], std["core_rib"]
    wide = region.offset(-span / 2, JoinType.Round).offset(span / 2 + rib, JoinType.Round)
    if not wide.is_empty():
        W, Lx = spec["insert"]["envelope_W_x_L"]
        bars = [CrossSection.square((rib, Lx + 2)).translate((x - rib / 2, -1))
                for x in np.arange(span / 2, W, span)]
        bars += [CrossSection.square((W + 2, rib)).translate((-1, y - rib / 2))
                 for y in np.arange(span / 2, Lx, span)]
        region -= CrossSection.batch_boolean(bars, OpType.Add) ^ wide
        region = region.offset(-h, JoinType.Round, quality=24).offset(h, JoinType.Round, quality=24)
    return region


def floor_opening(cal, std):
    """Hole floor opening: the rim rests on a floor_rim_overlap ledge; never smaller than the push-out hole."""
    return max(std["pushout_hole_dia"], cal["rim_dia"] - 2 * std.get("floor_rim_overlap", 0)) if std["pushout_hole_dia"] > 0 else 0


def core_windows(std, spec, centers, bx, bw, L, H):
    """Windows through the hole tubes on the diagonals, between a cup above the floor and a collar
    under the deck. The arcs where neighbouring tubes meet (0/90/180/270 deg) stay full height as
    columns tying deck to floor. Windows never touch the outer skin, notch walls or post sockets."""
    r = spec["insert"]["hole_diameter"] / 2
    hw = std["core_hole_wall"]
    z0 = std["floor_thickness"] + std["window_cup"]
    z1 = H - std["core_deck"] - std["window_collar"]
    if z1 - z0 < 1.0:
        return None
    a = np.radians(std["window_half_angle_deg"])
    ro = r + hw + 0.05
    sector = []
    for k in range(4):
        c = np.radians(45 + 90 * k)
        ts = np.linspace(c - a, c + a, 13)
        pts = [(0.0, 0.0)] + [(ro / np.cos(a / 6) * np.cos(t), ro / np.cos(a / 6) * np.sin(t)) for t in ts]
        sector.append(CrossSection([pts]))
    sec = CrossSection.batch_boolean(sector, OpType.Add) - CrossSection.circle(r - 0.05, 48)
    sec = sec ^ CrossSection.circle(ro, 48)
    win = CrossSection.batch_boolean([sec.translate((x, y)) for x, y in centers], OpType.Add)
    # Keep clear of the outer skin, the notch walls and the post-socket tubes.
    ow = std["core_outer_wall"]
    owe = ow + std["label_depth"]
    allowed = rrect(bw - 2 * ow, L - 2 * owe, max(corner_radius(std) - ow, 0.5), bx + ow, owe)
    R, axes = notch_axes(spec, std)
    allowed -= CrossSection.batch_boolean([CrossSection.circle(R + std["core_notch_wall"], 96).translate(ax) for ax in axes]
                                          + [CrossSection.circle(std["post_hole_dia"] / 2 + hw, 48).translate(c)
                                             for c in post_holes(spec)], OpType.Add)
    win = win ^ allowed
    # Clean-up: whatever would be left thinner than ~1.1 mm next to a window (cusp tips between
    # tangent tubes) is cut too, so the columns end blunt instead of in spikes. Limited to the
    # tube zone, so ribs and skins are never touched.
    solid = (allowed - core_region(std, spec, centers, bx, bw, L)
             - CrossSection.batch_boolean([CrossSection.circle(r, 48).translate(c) for c in centers], OpType.Add))
    rest = solid - win
    h = 0.55
    clean = rest.offset(-h, JoinType.Round, quality=24).offset(h, JoinType.Round, quality=24)
    zone = CrossSection.batch_boolean([CrossSection.circle(r + hw + 0.8, 48).translate(c) for c in centers], OpType.Add)
    win = (win + ((rest - clean) ^ zone)) ^ allowed
    return Manifold.extrude(win, z1 - z0).translate((0, 0, z0))


def core_pockets(std, spec, centers, bx, bw, L, H):
    """Pockets up to the deck. Under the engraved ID band the deck is thickened by the engraving
    depth, so the deck stays core_deck thick under the letters too."""
    region = core_region(std, spec, centers, bx, bw, L)
    top = H - std["core_deck"]
    band = spec["layout"]["id_band"] + 2 * std["id_band_pad"]
    strip = CrossSection.square((spec["insert"]["envelope_W_x_L"][0] + 2, band)).translate((-1, L / 2 - band / 2))
    under = region ^ strip
    main = region - strip
    out = Manifold.extrude(main, top + 1).translate((0, 0, -1))
    if not under.is_empty():
        out += Manifold.extrude(under, top - std["label_depth"] + 1).translate((0, 0, -1))
    return out


def id_band_cutters(cal, std, spec, H):
    W, L = spec["insert"]["envelope_W_x_L"]
    band = spec["layout"]["id_band"]
    avail_w = W - 2 * (std["notch_depth"] + 3.0)
    h1, h2, gap = std["id_label_height"], std["id_sub_height"], std["id_line_gap"]
    k = min(1.0, (band - 2 * std["id_band_pad"]) / (h1 + gap + h2))  # shrink only if the band is short
    h1, h2, gap = h1 * k, h2 * k, gap * k
    d = std["label_depth"]
    name = text_cutter(cal.get("band_label", cal["label"]), h1, std["label_font"], d, max_w=avail_w)
    sub = text_cutter(f"{spec['capacity']} ROUNDS", h2, std["label_font"], d, max_w=avail_w)
    yc = L / 2
    total = h1 + gap + h2
    return [name.translate((W / 2, yc + total / 2 - h1 / 2, H)),
            sub.translate((W / 2, yc - total / 2 + h2 / 2, H))]


def max_span(region):
    """Width of the widest pocket (diameter of the largest inscribed circle), by bisection."""
    lo, hi = 0.0, 60.0
    for _ in range(30):
        mid = (lo + hi) / 2
        if region.offset(-mid, JoinType.Round).is_empty():
            hi = mid
        else:
            lo = mid
    return 2 * lo


# ---------------------------------------------------------------- stacking
def stacking(cal, std, spec):
    ins = spec["insert"]
    od = std["post_hole_dia"] - std["post_fit_clearance"]
    shoulder = round(cal["oal"] + std["stack_gap"], 2)  # measured from the hole floor
    pitch = round(std["floor_thickness"] + shoulder, 2)
    H, exposed = ins["height"], ins["cartridge_exposed_above_insert"]
    return {
        "method": "4 loose stacking posts in dedicated corner sockets; peg on top keys into the socket floor hole above",
        "posts_per_layer": 4,
        "post_od": round(od, 2),
        "post_height_incl_peg": round(shoulder + std["floor_thickness"] - std["post_peg_short"], 2),
        "post_shoulder_above_hole_floor": shoulder,
        "clearance_round_tip_to_insert_above": std["stack_gap"],
        "layer_pitch": pitch,
        "stack_height_2_layers": round(H + pitch + exposed, 2),
        "stack_height_3_layers": round(H + 2 * pitch + exposed, 2),
        "holes_used_by_posts_per_stacked_layer": 0,
    }


def build_post(cal, std, spec):
    """Post: sits on the socket floor, shoulder carries the insert above, peg locates it.
    Hollow (open bottom, closed cap) when there is room for a useful bore, otherwise solid."""
    st = spec["stacking"]
    od = st["post_od"]
    ro, ri = od / 2, od / 2 - std["post_wall"]
    S, cap = st["post_shoulder_above_hole_floor"], std["post_cap"]
    seg = std["circle_segments"]
    lead = 0.6
    tube = Manifold.batch_hull([
        Manifold.cylinder(0.01, ro - lead, ro - lead, seg),
        Manifold.cylinder(S - lead, ro, ro, seg).translate((0, 0, lead)),
    ])
    if ri >= 1.5:
        tube -= Manifold.cylinder(S - cap + 0.01, ri, ri, seg).translate((0, 0, -0.01))  # open bottom, closed cap
    pr = (std["pushout_hole_dia"] - std["post_peg_clearance"]) / 2
    ph = std["floor_thickness"] - std["post_peg_short"]
    peg = Manifold.batch_hull([
        Manifold.cylinder(ph - 0.3, pr, pr, 32).translate((0, 0, S - 0.01)),
        Manifold.cylinder(0.3, pr, pr - 0.3, 32).translate((0, 0, S + ph - 0.3)),
    ])
    return tube + peg


# ---------------------------------------------------------------- display tokens (render only)
def build_tokens(cal, std, spec, skip=()):
    """Generic stand-in shapes showing how far contents stand proud. Not a cartridge model."""
    ins = spec["insert"]
    H, depth = ins["height"], ins["hole_depth"]
    rb = cal["rim_dia"] / 2 - 0.15
    h = cal["oal"]
    body_h = h * 0.66
    tok = Manifold.cylinder(body_h, rb, rb, 32)
    tip_r = rb * 0.62
    tok += Manifold.batch_hull([
        Manifold.cylinder(0.01, rb * 0.92, rb * 0.92, 32).translate((0, 0, body_h - 0.01)),
        Manifold.sphere(tip_r, 24).translate((0, 0, h - tip_r)),
    ])
    tok = tok.translate((0, 0, H - depth))
    pts = [(x, y) for x, y in hole_centers(spec, std) if (x, y) not in skip]
    return Manifold.batch_boolean([tok.translate((x, y, 0)) for x, y in pts], OpType.Add)


# ---------------------------------------------------------------- validation
def validate(cal, std, spec, meshes):
    """Geometric checks on the built solids. Any failure stops the build (non-zero exit)."""
    ins = spec["insert"]
    W, L = ins["envelope_W_x_L"]
    H, r = ins["height"], ins["hole_diameter"] / 2
    rc, tol = corner_radius(std), 0.05
    ow, ld = std["core_outer_wall"], std["label_depth"]
    owe = ow + ld
    R, axes = notch_axes(spec, std)
    centers = hole_centers(spec, std)
    res = {}
    for v, ridged in (("insert", False), ("insert-ridged", True)):
        m = meshes[v]
        tm = to_trimesh(m)
        bw = ins["ridged_body_W"] if ridged else W
        bx = (W - bw) / 2
        S = m.slice(H / 2)
        B = rrect(bw, L, rc, bx, 0)
        notch = CrossSection.batch_boolean([CrossSection.circle(R + 0.3, 96).translate(a) for a in axes], OpType.Add)
        endzones = (CrossSection.square((W + 2, 2 * owe)).translate((-1, -owe)) +
                    CrossSection.square((W + 2, 2 * owe)).translate((-1, L - owe)))
        side = (B - B.offset(-(ow - tol), JoinType.Round)) - notch - endzones
        ends = (CrossSection.square((bw - 2 * rc, owe - ld - 2 * tol)).translate((bx + rc, ld + tol)) +
                CrossSection.square((bw - 2 * rc, owe - ld - 2 * tol)).translate((bx + rc, L - owe + tol)))
        nwall = CrossSection.batch_boolean([CrossSection.circle(R + std["core_notch_wall"] - tol, 96).translate(a) -
                                            CrossSection.circle(R + tol, 96).translate(a) for a in axes], OpType.Add) ^ B
        rp = std["post_hole_dia"] / 2
        tubes = CrossSection.batch_boolean([CrossSection.circle(r + std["core_hole_wall"] - tol, 48).translate(c) -
                                            CrossSection.circle(r + tol, 48).translate(c) for c in centers] +
                                           [CrossSection.circle(rp + std["core_hole_wall"] - tol, 48).translate(c) -
                                            CrossSection.circle(rp + tol, 48).translate(c) for c in post_holes(spec)], OpType.Add)
        miss = lambda region, sl=S: round((region - sl).area(), 3)
        if std.get("core_windows"):
            # Windows: full tubes are required in the cup and the collar; at mid-height only the columns.
            zc = std["floor_thickness"] + std["window_cup"] / 2
            zk = H - std["core_deck"] - std["window_collar"] / 2
            a = np.radians(45 - std["window_half_angle_deg"]) * 0.8
            cols = []
            for k in range(4):
                cc = np.radians(90 * k)
                ts = np.linspace(cc - a, cc + a, 9)
                cols.append(CrossSection([[(0.0, 0.0)] + [(30 * np.cos(t), 30 * np.sin(t)) for t in ts]]))
            colsec = CrossSection.batch_boolean(cols, OpType.Add)
            colone = colsec ^ (CrossSection.circle(r + std["core_hole_wall"] - tol, 48) - CrossSection.circle(r + tol, 48))
            tube_miss = max(miss(tubes, m.slice(zc)), miss(tubes, m.slice(zk)))
            col_miss = max(miss(colone.translate(c)) for c in centers)  # worst single hole
        else:
            tube_miss, col_miss = None, 0.0
        res[v] = {"watertight": bool(tm.is_watertight),
                  "side_skin_missing_mm2": miss(side), "end_skin_missing_mm2": miss(ends),
                  "notch_wall_missing_mm2": miss(nwall),
                  "hole_tube_missing_mm2": miss(tubes) if tube_miss is None else tube_miss,
                  "tube_column_missing_worst_hole_mm2": col_miss,
                  "within_envelope": bool(np.all(tm.extents <= np.array([W, L, H]) + 0.01))}
    # Stacking: posts must not touch either insert; stored rounds must not touch the insert above.
    post = meshes["stack-post"]
    fz = H - ins["hole_depth"]
    posts = Manifold.batch_boolean([post.translate((x, y, fz)) for x, y in post_holes(spec)], OpType.Add)
    up = meshes["insert-ridged"].translate((0, 0, spec["stacking"]["layer_pitch"]))
    res["stacking_interference_mm3"] = round((posts ^ meshes["insert-ridged"]).volume() + (posts ^ up).volume() +
                                             (build_tokens(cal, std, spec) ^ up).volume(), 3)
    res["min_wall_between_holes"] = ins["min_wall_between_holes"]
    res["post_hole_wall_to_cartridge_hole"] = ins["post_hole_wall_to_cartridge_hole"]
    fails = []
    for v in ("insert", "insert-ridged"):
        for k, val in res[v].items():
            if (k.endswith("_mm2") and val > 0.5) or (k in ("watertight", "within_envelope") and not val):
                fails.append(f"{v}.{k}={val}")
    if res["stacking_interference_mm3"] > 0.01:
        fails.append(f"stacking_interference={res['stacking_interference_mm3']}")
    if res["min_wall_between_holes"] < std["wall_between_holes"] - 1e-6:
        fails.append("wall_between_holes")
    if res["post_hole_wall_to_cartridge_hole"] < std["wall_between_holes"] - 0.01:
        fails.append(f"post_hole_wall={res['post_hole_wall_to_cartridge_hole']}")
    if spec["box_fit"]["fits_height"] is False:
        fails.append(f"box too shallow: needs {spec['box_fit']['inner_height_needed_1_layer']} mm")
    res["passed"] = not fails
    res["failures"] = fails
    return res


# ---------------------------------------------------------------- rendering
def render(parts, png, view="insert"):
    env = dict(os.environ)
    groot = subprocess.run(["npm", "root", "-g"], capture_output=True, text=True).stdout.strip()
    env["NODE_PATH"] = os.pathsep.join(filter(None, [env.get("NODE_PATH"), groot]))
    with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as f:
        json.dump({"parts": parts, "view": view}, f)
    try:
        subprocess.run(["node", str(ROOT / "tools" / "render.mjs"), f.name, str(png)], check=True, env=env)
    finally:
        os.unlink(f.name)


def overview(cals, outroot, dest):
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.image as mpimg
    import matplotlib.pyplot as plt

    views = [("insert", "Standard"), ("insert-ridged", "Grip ridges"), ("underside", "Underside (cored)"),
             ("stack", "Stacked (3 layers)")]
    built = [c for c in cals if (outroot / c["id"] / f"{c['id']}_insert_preview.png").exists()]
    if not built:
        return
    fig, axes = plt.subplots(len(built), len(views), figsize=(5.3 * len(views), 3.8 * len(built)), dpi=110)
    axes = np.atleast_2d(axes)
    for r, c in enumerate(built):
        spec = json.loads((outroot / c["id"] / f"{c['id']}_spec.json").read_text())
        for k, (v, title) in enumerate(views):
            ax = axes[r, k]
            ax.imshow(mpimg.imread(outroot / c["id"] / f"{c['id']}_{v}_preview.png"))
            ax.set_axis_off()
            if r == 0:
                ax.set_title(title, fontsize=13, pad=10)
        axes[r, 0].text(-0.02, 0.5, f"{c['name']}\n{spec['capacity']} rounds", transform=axes[r, 0].transAxes,
                        ha="right", va="center", fontsize=13, color=c["color"], fontweight="bold")
    fig.tight_layout()
    fig.savefig(dest, facecolor="white", bbox_inches="tight")
    plt.close(fig)


# ---------------------------------------------------------------- main
def parse_args(args):
    """--box WxL, --set key=value (or <caliber-id>.key=value), --out DIR, --no-render, caliber ids."""
    opt = {"ids": [], "set": [], "out": None, "render": True}
    it = iter(args)
    for a in it:
        if a == "--no-render":
            opt["render"] = False
        elif a == "--box":
            w, l = next(it).lower().split("x")
            opt["set"] += [f"box_outer_width={float(w)}", f"box_outer_length={float(l)}"]
        elif a == "--set":
            opt["set"].append(next(it))
        elif a == "--out":
            opt["out"] = Path(next(it))
        elif a.startswith("--"):
            raise SystemExit(f"unknown option {a}")
        else:
            opt["ids"].append(a)
    return opt


def apply_overrides(cals, std, sets):
    by_id = {c["id"]: c for c in cals}
    for kv in sets:
        k, _, v = kv.partition("=")
        try:
            v = json.loads(v)
        except json.JSONDecodeError:
            pass
        cid, dot, key = k.partition(".")
        if dot and cid in by_id:
            by_id[cid][key] = v
        elif k in std:
            std[k] = v
        else:
            raise SystemExit(f"--set {k}: not a standards.json key or <caliber>.<key>")


def main(args):
    opt = parse_args(args)
    do_render = opt["render"]
    cals, std = load()
    apply_overrides(cals, std, opt["set"])
    default_out = opt["out"] is None
    outroot = ROOT / "models" if default_out else (opt["out"] if opt["out"].is_absolute() else ROOT / opt["out"])
    print(f"box {std['box_outer_width']} x {std['box_outer_length']} (wall {std['box_wall']}, inner corner "
          f"R{std['box_inner_corner_radius']}, inner height {std['box_inner_height']}) -> {outroot}")
    all_ok, skipped = True, set()
    for cal in [c for c in cals if not opt["ids"] or c["id"] in opt["ids"]]:
        try:
            spec = compute(cal, std)
        except LayoutError as e:
            print(f"{cal['id']:<10} SKIP  {e}")
            all_ok = False
            skipped.add(cal["id"])
            continue
        spec["stacking"] = stacking(cal, std, spec)
        out = outroot / cal["id"]
        out.mkdir(parents=True, exist_ok=True)
        cid = cal["id"]
        meshes = {
            "insert": build_insert(cal, std, spec, ridged=False),
            "insert-ridged": build_insert(cal, std, spec, ridged=True),
            "stack-post": build_post(cal, std, spec),
        }
        checks = {}
        for name, m in meshes.items():
            tm = to_trimesh(m)
            tm.export(out / f"{cid}_{name}.stl")
            checks[name] = {"watertight": bool(tm.is_watertight), "triangles": len(tm.faces),
                            "solid_volume_cm3": round(m.volume() / 1000, 1),
                            "solid_mass_pla_g": round(m.volume() / 1000 * 1.24, 1),
                            "bounds_mm": np.round(tm.extents, 2).tolist()}
        spec["mesh_checks"] = checks
        spec["validation"] = validate(cal, std, spec, meshes)
        all_ok &= spec["validation"]["passed"]
        (out / f"{cid}_spec.json").write_text(json.dumps(spec, indent=2) + "\n")

        if do_render:
            tok = out / ".tokens.stl"
            to_trimesh(build_tokens(cal, std, spec)).export(tok)
            ins_parts = lambda v: [
                {"stl": str(out / f"{cid}_{v}.stl"), "color": cal["color"], "roughness": 0.75},
                {"stl": str(tok), "color": TOKEN_COLOR, "roughness": 0.35, "metalness": 0.6},
            ]
            for v in ("insert", "insert-ridged"):
                render(ins_parts(v), out / f"{cid}_{v}_preview.png")
            render([{"stl": str(out / f"{cid}_insert.stl"), "color": cal["color"], "roughness": 0.75}],
                   out / f"{cid}_underside_preview.png", view="under")
            tok.unlink()

            # Stacked preview: N layers, posts in the corner sockets of every layer but the top one.
            corners = post_holes(spec)
            to_trimesh(build_tokens(cal, std, spec)).export(tok)
            posts = out / ".posts.stl"
            floor_z = spec["insert"]["height"] - spec["insert"]["hole_depth"]
            post_m = build_post(cal, std, spec)
            to_trimesh(Manifold.batch_boolean([post_m.translate((x, y, floor_z)) for x, y in corners],
                                              OpType.Add)).export(posts)
            n = std["stack_layers_preview"]
            pitch = spec["stacking"]["layer_pitch"]
            parts = []
            for k in range(n):
                z = [0, 0, k * pitch]
                top = k == n - 1
                parts += [
                    {"stl": str(out / f"{cid}_insert-ridged.stl"), "color": cal["color"], "roughness": 0.75, "offset": z},
                    {"stl": str(tok), "color": TOKEN_COLOR, "roughness": 0.35, "metalness": 0.6, "offset": z},
                ]
                if not top:
                    parts.append({"stl": str(posts), "color": POST_COLOR, "roughness": 0.5, "offset": z})
            render(parts, out / f"{cid}_stack_preview.png", view="box")
            for f in (tok, posts):
                f.unlink()


        ins, lay, v = spec["insert"], spec["layout"], spec["validation"]
        print(f"{cid:<10} {spec['capacity']:>3} rds ({lay['columns']}x{lay['rows']}, band {lay['id_band']}) | "
              f"insert {ins['envelope_W_x_L'][0]}x{ins['envelope_W_x_L'][1]}x{ins['height']} R{corner_radius(std)} | "
              f"wall {ins['min_wall_between_holes']} | " +
              (f"capacity not a multiple of {lay['count_step']} (box too small) | " if lay["count_step_relaxed"] else "") +
              ("PASS" if v["passed"] else "FAIL " + ", ".join(v["failures"])))
    if do_render:
        overview([c for c in cals if c["id"] not in skipped], outroot, ROOT / "docs" / "overview.png" if default_out else outroot / "overview.png")
    import viewer  # keep the interactive three.js scene in sync with every build

    viewer.main(cals, std, ROOT / "docs" / "viewer_scene.js" if default_out else outroot / "viewer_scene.js")
    if not all_ok:
        raise SystemExit("validation failed")


if __name__ == "__main__":
    main(sys.argv[1:])
