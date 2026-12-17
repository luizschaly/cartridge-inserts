#!/usr/bin/env python3
"""Build cartridge insert trays from calibers.json + standards.json.

Usage:
    python3 tools/build.py              # build every caliber
    python3 tools/build.py 9mm-luger    # build selected caliber ids

For each caliber writes, under models/<id>/:
    <id>_insert.stl   printable mesh (mm, Z up, top face up)
    <id>_preview.png  shaded render
    <id>_spec.json    computed dimensions
and regenerates docs/overview.png with every built caliber.
"""
import json
import sys
from pathlib import Path

import numpy as np
import trimesh
from manifold3d import CrossSection, JoinType, Manifold, OpType
from matplotlib.font_manager import FontProperties
from matplotlib.textpath import TextPath

ROOT = Path(__file__).resolve().parent.parent


def load():
    cals = json.loads((ROOT / "calibers.json").read_text())["calibers"]
    std = json.loads((ROOT / "standards.json").read_text())
    return cals, std


def rounded_rect(w, h, r):
    return CrossSection.square((w - 2 * r, h - 2 * r)).translate((r, r)).offset(
        r, JoinType.Round, quality=32
    )


def text_section(text, height, font):
    family, _, weight = font.partition(":")
    fp = FontProperties(family=family, weight=weight or "normal")
    tp = TextPath((0, 0), text, size=1.0, prop=fp)
    polys = [p for p in tp.to_polygons() if len(p) >= 3]
    # Even-odd fill (keeps the counters of 0, 8, A, R...): XOR each contour in.
    cs = CrossSection()
    for p in polys:
        p = np.asarray(p, dtype=float)
        x, y = p[:, 0], p[:, 1]
        if np.dot(x, np.roll(y, -1)) - np.dot(y, np.roll(x, -1)) < 0:
            p = p[::-1]
        c = CrossSection(p)
        cs = (cs - c) + (c - cs)
    lo, hi = np.array(cs.bounds()[:2]), np.array(cs.bounds()[2:])
    cs = cs.translate(tuple(-lo))
    s = height / (hi[1] - lo[1])
    return cs.scale((s, s)), (hi - lo) * s


def compute(cal, std):
    cols, rows = cal["layout"]
    hole_d = cal["rim_dia"] + std["hole_clearance"]
    pitch = hole_d + std["wall_between_holes"]
    depth = round(min(cal["oal"] * std["hole_depth_ratio"], std["hole_depth_max"]), 2)
    m = std["outer_margin"]
    width = cols * pitch - std["wall_between_holes"] + 2 * m
    length = rows * pitch - std["wall_between_holes"] + 2 * m + std["label_strip_width"]
    return {
        "id": cal["id"],
        "name": cal["name"],
        "capacity": cols * rows,
        "layout_cols_x_rows": [cols, rows],
        "hole_diameter": round(hole_d, 2),
        "hole_pitch": round(pitch, 2),
        "hole_depth": depth,
        "cartridge_exposed_above_tray": round(cal["oal"] - depth, 2),
        "tray_width_x": round(width, 2),
        "tray_length_y": round(length, 2),
        "tray_height_z": round(depth + std["floor_thickness"], 2),
    }


def build_tray(cal, std, spec):
    W, L, H = spec["tray_width_x"], spec["tray_length_y"], spec["tray_height_z"]
    seg = std["circle_segments"]
    body = Manifold.extrude(rounded_rect(W, L, std["corner_radius"]), H)

    r = spec["hole_diameter"] / 2
    c = std["top_chamfer"]
    depth = spec["hole_depth"]
    hole = Manifold.cylinder(depth + 1, r, r, seg).translate((0, 0, H - depth))
    hole += Manifold.cylinder(c + 0.01, r, r + c + 0.01, seg).translate((0, 0, H - c))
    if std["pushout_hole_dia"] > 0:
        pr = std["pushout_hole_dia"] / 2
        hole += Manifold.cylinder(H + 2, pr, pr, 32).translate((0, 0, -1))

    cols, rows = spec["layout_cols_x_rows"]
    p, m = spec["hole_pitch"], std["outer_margin"]
    y0 = std["label_strip_width"] + m + r
    holes = [
        hole.translate((m + r + i * p, y0 + j * p, 0)) for i in range(cols) for j in range(rows)
    ]
    body -= Manifold.batch_boolean(holes, OpType.Add)

    # Engraved label centered in the front strip.
    txt, (tw, th) = text_section(cal["label"], std["label_height"], std["label_font"])
    max_w = W - 2 * m
    if tw > max_w:
        k = max_w / tw
        txt, tw, th = txt.scale((k, k)), tw * k, th * k
    cx = (W - tw) / 2
    cy = (std["label_strip_width"] + m - th) / 2
    d = std["label_depth"]
    body -= Manifold.extrude(txt, d + 1).translate((cx, cy, H - d))

    mesh = body.to_mesh()
    return trimesh.Trimesh(vertices=mesh.vert_properties[:, :3], faces=mesh.tri_verts)


def render(stl_path, color, png_path):
    """Shaded WebGL render via three.js + headless Chromium (tools/render.mjs)."""
    import os
    import subprocess

    env = dict(os.environ)
    groot = subprocess.run(["npm", "root", "-g"], capture_output=True, text=True).stdout.strip()
    env["NODE_PATH"] = os.pathsep.join(filter(None, [env.get("NODE_PATH"), groot]))
    subprocess.run(
        ["node", str(ROOT / "tools" / "render.mjs"), str(stl_path), str(png_path), color],
        check=True,
        env=env,
    )


def overview(cals):
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.image as mpimg
    import matplotlib.pyplot as plt

    built = [c for c in cals if (ROOT / "models" / c["id"] / f"{c['id']}_preview.png").exists()]
    if not built:
        return
    fig, axes = plt.subplots(1, len(built), figsize=(4 * len(built), 3.4), dpi=120)
    for ax, c in zip(np.atleast_1d(axes), built):
        spec = json.loads((ROOT / "models" / c["id"] / f"{c['id']}_spec.json").read_text())
        ax.imshow(mpimg.imread(ROOT / "models" / c["id"] / f"{c['id']}_preview.png"))
        ax.set_title(f"{c['name']}\n{spec['capacity']} rounds", fontsize=11, color=c["color"])
        ax.set_axis_off()
    fig.tight_layout()
    fig.savefig(ROOT / "docs" / "overview.png", facecolor="white")
    plt.close(fig)


def main(ids):
    cals, std = load()
    chosen = [c for c in cals if not ids or c["id"] in ids]
    for cal in chosen:
        spec = compute(cal, std)
        out = ROOT / "models" / cal["id"]
        out.mkdir(parents=True, exist_ok=True)
        mesh = build_tray(cal, std, spec)
        spec["watertight"] = bool(mesh.is_watertight)
        spec["triangles"] = len(mesh.faces)
        mesh.export(out / f"{cal['id']}_insert.stl")
        (out / f"{cal['id']}_spec.json").write_text(json.dumps(spec, indent=2) + "\n")
        render(out / f"{cal['id']}_insert.stl", cal["color"], out / f"{cal['id']}_preview.png")
        print(
            f"{cal['id']:<12} {spec['capacity']:>3} rds  "
            f"{spec['tray_width_x']} x {spec['tray_length_y']} x {spec['tray_height_z']} mm  "
            f"hole {spec['hole_diameter']} mm  watertight={spec['watertight']}"
        )
    overview(cals)


if __name__ == "__main__":
    main(sys.argv[1:])
