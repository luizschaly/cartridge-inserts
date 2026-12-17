#!/usr/bin/env python3
"""Build the cartridge insert family from calibers.json + standards.json.

Inserts are sized to fit a 90 x 255 mm outer box (box_* in standards.json); the box
itself is not modeled.

Usage:
    python3 tools/build.py              # every caliber
    python3 tools/build.py 22-lr        # selected caliber ids
    python3 tools/build.py --no-render  # geometry only

Per caliber, under models/<id>/:
    <id>_insert.stl            standard insert
    <id>_insert-ridged.stl     grip-ridge variant (same envelope)
    <id>_stack-post.stl        stacking post (print 4 per stacked layer)
    <id>_spec.json             target box vs insert dimensions, stacking, mesh checks
    <id>_{insert,insert-ridged,underside,stack}_preview.png
and docs/overview.png (all calibers x both variants x stack).

Placeholder "rounds" in the previews are generic display tokens, render-only (never in the STLs).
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
def compute(cal, std):
    W_env = std["box_outer_width"] - 2 * std["box_wall"] - 2 * std["box_insert_clearance"]
    L_env = std["box_outer_length"] - 2 * std["box_wall"] - 2 * std["box_insert_clearance"]
    ridge = std["ridge_radius"]
    body_w_ridged = W_env - 2 * ridge
    # Hole field is sized for the narrower ridged body so both variants share one layout.
    field_w = body_w_ridged - 2 * std["hole_margin"]
    field_l = L_env - 2 * std["hole_margin"]

    cols, rows = cal["layout"]
    hole_d = cal["rim_dia"] + std["hole_clearance"]
    px = (field_w - hole_d) / (cols - 1) if cols > 1 else 0
    py = (field_l - hole_d) / (rows - 1) if rows > 1 else 0
    wall = min(px if cols > 1 else 1e9, py if rows > 1 else 1e9) - hole_d
    if wall < std["wall_between_holes"] - 1e-6:
        raise SystemExit(f"{cal['id']}: layout {cols}x{rows} leaves {wall:.2f} mm walls "
                         f"(< {std['wall_between_holes']}); reduce the layout.")
    depth = round(min(cal["oal"] * std["hole_depth_ratio"], std["hole_depth_max"]), 2)
    H = round(depth + std["floor_thickness"], 2)
    exposed = round(cal["oal"] - depth, 2)

    interior_w = std["box_outer_width"] - 2 * std["box_wall"]
    interior_l = std["box_outer_length"] - 2 * std["box_wall"]
    spec = {
        "id": cal["id"],
        "name": cal["name"],
        "capacity": cols * rows,
        "layout_cols_x_rows": [cols, rows],
        "target_box_not_modeled": {
            "outer_W_x_L": [std["box_outer_width"], std["box_outer_length"]],
            "assumed_wall": std["box_wall"],
            "interior_W_x_L": [interior_w, interior_l],
            "min_interior_height_for_insert_plus_rounds": round(H + exposed, 2),
        },
        "insert": {
            "envelope_W_x_L": [round(W_env, 2), round(L_env, 2)],
            "clearance_to_box_per_side": std["box_insert_clearance"],
            "height": H,
            "standard_body_W": round(W_env, 2),
            "ridged_body_W": round(body_w_ridged, 2),
            "ridge_protrusion": ridge,
            "hole_diameter": round(hole_d, 2),
            "hole_pitch_x_y": [round(px, 2), round(py, 2)],
            "min_wall_between_holes": round(wall, 2),
            "hole_depth": depth,
            "cartridge_exposed_above_insert": exposed,
            "finger_notch_W_x_depth": [std["notch_width"], std["notch_depth"]],
        },
        **({"provisional": cal["provisional"]} if cal.get("provisional") else {}),
    }
    full = len(grid_centers(spec, std))
    spec["capacity"] = len(hole_centers(spec, std))
    spec["holes_omitted_for_notches"] = full - spec["capacity"]
    return spec


def notch_axes(spec, std):
    """Vertical axes of the two finger-notch cylinders, mid-length on each long side."""
    W, L = spec["insert"]["envelope_W_x_L"]
    R = std["notch_width"] / 2
    off = std["notch_depth"] - R  # measured from the shared envelope edge
    return R, [(off, L / 2), (W - off, L / 2)]


def hole_centers(spec, std):
    """Grid positions minus any hole that would break into a finger notch."""
    R, axes = notch_axes(spec, std)
    lim = R + spec["insert"]["hole_diameter"] / 2 + std["notch_min_wall"]
    return [(x, y) for x, y in grid_centers(spec, std)
            if all(np.hypot(x - ax, y - ay) >= lim for ax, ay in axes)]


def grid_centers(spec, std):
    ins = spec["insert"]
    W, L = ins["envelope_W_x_L"]
    cols, rows = spec["layout_cols_x_rows"]
    px, py = ins["hole_pitch_x_y"]
    r = ins["hole_diameter"] / 2
    x0 = W / 2 - (cols - 1) * px / 2
    y0 = std["hole_margin"] + r
    return [(x0 + i * px, y0 + j * py) for i in range(cols) for j in range(rows)]


# ---------------------------------------------------------------- insert
def build_insert(cal, std, spec, ridged):
    ins = spec["insert"]
    W, L = ins["envelope_W_x_L"]
    H = ins["height"]
    rr = std["ridge_radius"]
    bw = ins["ridged_body_W"] if ridged else W
    bx = (W - bw) / 2
    tc, bc = std["insert_top_chamfer"], std["insert_bottom_chamfer"]
    body = chamfered_block(bw, L, H, std["insert_corner_radius"], tc, bc, bx, 0)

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
    if std["pushout_hole_dia"] > 0:
        pr = std["pushout_hole_dia"] / 2
        hole += Manifold.cylinder(H + 2, pr, pr, 32).translate((0, 0, -1))
    cutters = [hole.translate((x, y, 0)) for x, y in centers]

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
    cpts = np.array(centers)
    dy = p * np.sqrt(3) / 2
    y = margin + cr
    row = 0
    while y <= L - margin - cr:
        x = bx + margin + cr + (p / 2 if row % 2 else 0)
        while x <= bx + bw - margin - cr:
            if np.min(np.hypot(cpts[:, 0] - x, cpts[:, 1] - y)) > keep_out:
                cutters.append(dimple.translate((x, y, 0)))
            x += p
        y += dy
        row += 1

    # Caliber name on both short end faces.
    lh = min(std["end_label_height"], (H - tc - bc) * 0.55)
    txt = text_cutter(cal["label"], lh, std["label_font"], std["label_depth"], max_w=bw - 12)
    cutters.append(on_end_faces(txt, L, W / 2, (H + bc - tc) / 2))

    if std.get("core_enabled"):
        cutters.append(core_pockets(std, spec, centers, bx, bw, L, H))

    body -= Manifold.batch_boolean(cutters, OpType.Add)
    return body


def core_region(std, spec, centers, bx, bw, L):
    """2D area under the deck that can be hollowed: everything except walls around holes,
    the outer skin and the finger notches. Slivers narrower than core_min_feature are dropped,
    and ribs split any area wider than core_max_span so every pocket ceiling bridges cleanly."""
    ow = std["core_outer_wall"]
    region = rrect(bw - 2 * ow, L - 2 * ow, max(std["insert_corner_radius"] - ow, 0.5), bx + ow, ow)
    rk = spec["insert"]["hole_diameter"] / 2 + std["core_hole_wall"]
    keep = [CrossSection.circle(rk, 48).translate((x, y)) for x, y in centers]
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


def core_pockets(std, spec, centers, bx, bw, L, H):
    region = core_region(std, spec, centers, bx, bw, L)
    top = H - std["core_deck"]
    return Manifold.extrude(region, top + 1).translate((0, 0, -1))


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
def corner_holes(spec, std):
    """The four outermost holes: always present (notches only remove mid-length holes)."""
    pts = np.array(hole_centers(spec, std))
    xs, ys = (pts[:, 0].min(), pts[:, 0].max()), (pts[:, 1].min(), pts[:, 1].max())
    return [(x, y) for x in xs for y in ys]


def stacking(cal, std, spec):
    ins = spec["insert"]
    od = ins["hole_diameter"] - std["post_fit_clearance"]
    shoulder = round(cal["oal"] + std["stack_gap"], 2)  # measured from the hole floor
    pitch = round(std["floor_thickness"] + shoulder, 2)
    H, exposed = ins["height"], ins["cartridge_exposed_above_insert"]
    return {
        "method": "4 loose stacking posts in the corner holes; peg on top keys into the push-out hole above",
        "posts_per_layer": 4,
        "post_od": round(od, 2),
        "post_height_incl_peg": round(shoulder + std["floor_thickness"] - std["post_peg_short"], 2),
        "post_shoulder_above_hole_floor": shoulder,
        "clearance_round_tip_to_insert_above": std["stack_gap"],
        "layer_pitch": pitch,
        "stack_height_2_layers": round(H + pitch + exposed, 2),
        "stack_height_3_layers": round(H + 2 * pitch + exposed, 2),
        "holes_used_by_posts_per_stacked_layer": 4,
    }


def build_post(cal, std, spec):
    """Hollow tube: sits on the hole floor, shoulder carries the insert above, peg locates it."""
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


def overview(cals):
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.image as mpimg
    import matplotlib.pyplot as plt

    views = [("insert", "Standard"), ("insert-ridged", "Grip ridges"), ("underside", "Underside (cored)"),
             ("stack", "Stacked (3 layers)")]
    built = [c for c in cals if (ROOT / "models" / c["id"] / f"{c['id']}_insert_preview.png").exists()]
    if not built:
        return
    fig, axes = plt.subplots(len(built), len(views), figsize=(5.3 * len(views), 3.8 * len(built)), dpi=110)
    axes = np.atleast_2d(axes)
    for r, c in enumerate(built):
        spec = json.loads((ROOT / "models" / c["id"] / f"{c['id']}_spec.json").read_text())
        for k, (v, title) in enumerate(views):
            ax = axes[r, k]
            ax.imshow(mpimg.imread(ROOT / "models" / c["id"] / f"{c['id']}_{v}_preview.png"))
            ax.set_axis_off()
            if r == 0:
                ax.set_title(title, fontsize=13, pad=10)
        axes[r, 0].text(-0.02, 0.5, f"{c['name']}\n{spec['capacity']} rounds", transform=axes[r, 0].transAxes,
                        ha="right", va="center", fontsize=13, color=c["color"], fontweight="bold")
    fig.tight_layout()
    fig.savefig(ROOT / "docs" / "overview.png", facecolor="white", bbox_inches="tight")
    plt.close(fig)


# ---------------------------------------------------------------- main
def main(args):
    do_render = "--no-render" not in args
    ids = [a for a in args if not a.startswith("--")]
    cals, std = load()
    for cal in [c for c in cals if not ids or c["id"] in ids]:
        spec = compute(cal, std)
        spec["stacking"] = stacking(cal, std, spec)
        out = ROOT / "models" / cal["id"]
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

            # Stacked preview: N layers, posts in the corner holes of every layer but the top one.
            corners = corner_holes(spec, std)
            tok_s = out / ".tokens-stack.stl"
            to_trimesh(build_tokens(cal, std, spec, skip=corners)).export(tok_s)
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
                    {"stl": str(tok if top else tok_s), "color": TOKEN_COLOR, "roughness": 0.35, "metalness": 0.6, "offset": z},
                ]
                if not top:
                    parts.append({"stl": str(posts), "color": POST_COLOR, "roughness": 0.5, "offset": z})
            render(parts, out / f"{cid}_stack_preview.png", view="box")
            for f in (tok, tok_s, posts):
                f.unlink()

        ins = spec["insert"]
        ok = all(c["watertight"] for c in checks.values())
        print(f"{cid:<10} {spec['capacity']:>3} rds (-{spec['holes_omitted_for_notches']} for notches) | "
              f"insert {ins['envelope_W_x_L'][0]}x{ins['envelope_W_x_L'][1]}x{ins['height']} | "
              f"pitch {spec['stacking']['layer_pitch']} | post {spec['stacking']['post_od']}x{spec['stacking']['post_height_incl_peg']} | watertight={ok}")
    if do_render:
        overview(cals)
    import viewer  # keep the interactive three.js scene in sync with every build

    viewer.main()


if __name__ == "__main__":
    main(sys.argv[1:])
