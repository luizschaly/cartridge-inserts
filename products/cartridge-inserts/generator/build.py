"""Build the current models (v8) from config.json and write them to models/v8/, then update config.json.

    cd products/cartridge-inserts
    pip install -r generator/requirements.txt
    python3 generator/build.py                 # every caliber
    python3 generator/build.py 9mm-luger       # one or more calibers

It finishes by refreshing the viewer's small copies of the models (tools/viewer_meshes.py at the repository root).

Inputs read from config.json (versions.v8.calibers[]): id, name, label, cartridge (rim diameter, overall length) and
capacity. Everything else is computed here. Outputs: per caliber one tray, one centre cassette and lid, one end
cassette and lid (two of each end part per layer), and the computed fields of the caliber's config entry. Fields the
build doesn't compute (colour, notes, print estimates from the slicer, ...) are left as they are.

Per layer: a tray, then three silica cassettes standing on it (one in the caliber band between the finger notches,
one in each end band). The cassettes are the full gap tall and carry the next tray on their solid end blocks; pins
on the blocks drop into blind holes under the tray above. The end cassettes locate on two pins on each end band, the
centre cassette in a 0.8 mm pocket. The lids are exported plate-down, the way they print.
"""
import json
import math
import re
import subprocess
import sys
import time
from pathlib import Path

from manifold3d import JoinType, Manifold, OpType

import layout as LAY
from geometry import (W, L, PLA, PETG, rrect, circle, ext, prism, cut_from_top, to_mesh, grams, drop, flip, rot180,
                      caliber, make_tray_body, hole_disks, cassette)

REPO = Path(__file__).resolve().parent.parent          # the product folder, products/cartridge-inserts
VERSION = "v8"
PIN_H = 2.4                  # cassette pins stand this far above the cassette (into the tray above)
BL = 6.0                     # cassette end-block length
POCKET_D, POCKET_CLR = 0.8, 0.25   # centre cassette pocket in the tray: depth, clearance per side
TEXT_D = 0.4                 # caliber name engraved into the pocket floor
DECK = {"308-win": 1.6, "357-mag": 1.6, "22-lr": 1.6}   # deck over the core pockets (default 2.4)
WALL_CAP = {"308-win": 1.8}  # walls between holes grow up to this (default 2.4)
END_Y1 = {"9mm-luger": 11.4, "38-tpc": 11.4}            # end band depth kept from v6-v7 (otherwise from the holes)
C_CAS, C_LID = "#E3A33B", "#C98A2A"


def bands(d):
    """Cassette footprints (x0, x1, y0, y1): the caliber band in the middle and the front end band."""
    end_y1 = END_Y1.get(d.cal["id"]) or min(hole_disks(d).bounds()[1] - 0.6, 15.0)
    s = min(d.corners, key=lambda s: s.x + s.y)
    x0 = max(13.0, s.x + s.af / math.sqrt(3) + s.chamfer + 0.8)
    pb = d.notes["plate"].bounds()
    return dict(centre=(pb[0] - 2.5, pb[2] + 2.5, pb[1] - 1.4, pb[3] + 1.4), end=(x0, W - x0, 1.0, round(end_y1, 2)))


def parts(c):
    cal = caliber(c)
    cid, H, P = cal["id"], cal["H"], cal["layer_pitch"]
    G = round(P - H, 2)
    d = LAY.design(cal, c["capacity"], WALL_CAP.get(cid, 2.4))
    bd = bands(d)
    ex0, ex1, ey0, ey1 = bd["end"]
    cx0, cx1, cy0, cy1 = bd["centre"]
    yc_e, yc_c = (ey0 + ey1) / 2, (cy0 + cy1) / 2
    pins_end = [(ex0 + BL / 2, yc_e), (ex1 - BL / 2, yc_e)]
    pins_cen = [(cx0 + BL / 2, yc_c), (cx1 - BL / 2, yc_c)]
    tray_pins = pins_end + [(x, L - y) for x, y in pins_end]
    deck = DECK.get(cid, 2.4)

    # tray: centre pocket with the name in its floor, core pockets stopping lower under it
    pocket2d = rrect(cx1 - cx0, cy1 - cy0, 2.0, cx0, cy0).offset(POCKET_CLR, JoinType.Round)
    d.smooth = [pocket2d.offset(1.0, JoinType.Round)]
    d.deck, d.zone, d.zone_top = deck, pocket2d.offset(1.0, JoinType.Round), H - POCKET_D - TEXT_D - 1.6
    d.extra = [cut_from_top(pocket2d, H, POCKET_D), cut_from_top(d.notes["label"], H - POCKET_D, TEXT_D)]
    tray = make_tray_body(d)
    # bosses under the six cassette pins of the layer below, blind holes in them, pins on the end bands
    bosses = [ext(circle(3.6, x, y), 0, H - deck + 0.5) for x, y in tray_pins] + \
             [ext(circle(3.6, x, y), 0, d.zone_top + 0.5) for x, y in pins_cen]
    tray += Manifold.batch_boolean(bosses, OpType.Add)
    tray -= Manifold.batch_boolean([ext(circle(1.85, x, y), -1, 4.0) for x, y in tray_pins + pins_cen], OpType.Add)
    tray += Manifold.batch_boolean([prism(circle(1.55, x, y), H - 0.3, H + 2.2, top=("chamfer", 0.5)) for x, y in tray_pins], OpType.Add)

    # cassettes (z = 0 on the deck of their tray); the centre one reaches POCKET_D down into the pocket
    eb, el, _, es = cassette((ex0, ex1, ey0, ey1), G, blocks=BL)
    cb, cl, _, cs = cassette((cx0, cx1, cy0, cy1), G + POCKET_D, label=cal["label"], blocks=BL)
    cb, cl = cb.translate((0, 0, -POCKET_D)), cl.translate((0, 0, -POCKET_D))
    eb -= Manifold.batch_boolean([ext(circle(1.8, x, y), -1, 2.6) for x, y in pins_end], OpType.Add)
    top_pin = lambda x, y: prism(circle(1.55, x, y), G - 0.01, G + PIN_H, top=("chamfer", 0.5))
    eb += Manifold.batch_boolean([top_pin(x, y) for x, y in pins_end], OpType.Add)
    cb += Manifold.batch_boolean([top_pin(x, y) for x, y in pins_cen], OpType.Add)
    return dict(cal=cal, d=d, bd=bd, G=G, deck=deck, tray=tray, tray_pins=tray_pins, pins_cen=pins_cen,
                end=(eb, el, es), centre=(cb, cl, cs))


def check(p):
    """Two layers with stand-in rounds must not overlap anywhere; the bosses must stay clear of the holes."""
    cal, H, P = p["cal"], p["cal"]["H"], p["cal"]["layer_pitch"]
    r = cal["rim"] / 2
    rnd = Manifold.batch_boolean([Manifold.cylinder(cal["oal"], r, r, 32).translate((x, y, cal["floor"])) for x, y in p["d"].holes], OpType.Add)
    eb, el, _ = p["end"]
    cb, cl, _ = p["centre"]
    solids = {}
    for k in range(2):
        z = k * P
        solids[f"tray{k}"] = p["tray"].translate((0, 0, z))
        solids[f"rounds{k}"] = rnd.translate((0, 0, z))
        for nm, m in (("cas_c", cb), ("cas_f", eb), ("cas_b", rot180(eb)), ("lid_c", cl), ("lid_f", el), ("lid_b", rot180(el))):
            solids[f"{nm}{k}"] = m.translate((0, 0, z + H))
    items, clashes = list(solids.items()), []
    for i in range(len(items)):
        for j in range(i + 1, len(items)):
            v = (items[i][1] ^ items[j][1]).volume()
            if v > 0.5:
                clashes.append((items[i][0], items[j][0], round(v, 1)))
    boss = Manifold.batch_boolean([ext(circle(4.6, x, y), 0, H) for x, y in p["tray_pins"] + p["pins_cen"]], OpType.Add)
    return clashes, (boss ^ ext(hole_disks(p["d"]), 0, H)).volume() < 1e-3


def export(c, p):
    cid, cal, d = c["id"], p["cal"], p["d"]
    out = REPO / "models" / VERSION / cid
    out.mkdir(parents=True, exist_ok=True)
    eb, el, es = p["end"]
    cb, cl, cs = p["centre"]
    files, mass, size, place, watertight = {}, {}, {}, {}, True
    for name, m in (("insert", p["tray"]), ("centre-cassette", cb), ("centre-cassette-lid", cl), ("end-cassette", eb), ("end-cassette-lid", el)):
        mz, z0 = drop(m)
        if name.endswith("-lid"):
            mz = flip(mz)                       # plate on the bed, lip up
        mesh = to_mesh(mz)
        watertight &= bool(mesh.is_watertight)
        fn = f"{cid}_{name}.stl"
        mesh.export(out / fn)
        files[name] = f"models/{VERSION}/{cid}/{fn}"
        mass[name] = grams(m, PLA if name == "insert" else PETG)
        b = mz.bounding_box()
        size[name] = [round(b[3] - b[0], 2), round(b[4] - b[1], 2), round(b[5] - b[2], 2)]
        place[name] = round(z0, 3)
    ob = [round(float(rot180(eb).bounding_box()[i] - eb.bounding_box()[i]), 3) for i in range(3)]
    item = lambda f, n, at, col, fl=False: dict(file=files[f], name=n, at=at, color=col, **({"flip": True} if fl else {}))
    items = [item("centre-cassette", "Centre cassette", [0, 0, place["centre-cassette"]], C_CAS),
             item("centre-cassette-lid", "Centre cassette lid", [0, 0, place["centre-cassette-lid"]], C_LID, True),
             item("end-cassette", "End cassette, front", [0, 0, place["end-cassette"]], C_CAS),
             item("end-cassette-lid", "End cassette lid, front", [0, 0, place["end-cassette-lid"]], C_LID, True),
             item("end-cassette", "End cassette, back", [ob[0], ob[1], place["end-cassette"]], C_CAS),
             item("end-cassette-lid", "End cassette lid, back", [ob[0], ob[1], place["end-cassette-lid"]], C_LID, True)]
    P, G = cal["layer_pitch"], p["G"]
    c.update(cartridge=dict(rim_diameter=cal["rim"], overall_length=cal["oal"]), height=cal["H"], hole_diameter=cal["d"],
             hole_depth=cal["depth"], floor_opening=cal["opening"], round_exposed_above_insert=cal["exposed"], layer_pitch=P)
    c["layout"].update(rows=d.notes["rows"], pitch_x_y=[d.notes["px"], d.notes["s"]], min_wall_between_holes=d.notes["wall"])
    c["holes"] = [[round(x, 2), round(y, 2)] for x, y in sorted(d.holes, key=lambda h: (round(h[1], 3), h[0]))]
    c["centre_pocket"] = dict(depth=POCKET_D, clearance_per_side=POCKET_CLR, label_engraved=TEXT_D)
    c["deck_over_core"] = p["deck"]
    c["cassettes"] = dict(
        per_layer="1 centre + 2 end cassettes, each with a lid; they carry the tray above",
        height=G, gap_to_next_layer=0.0, pin_height=PIN_H,
        centre_footprint=[round(x, 2) for x in p["bd"]["centre"]], end_footprint=[round(x, 2) for x in p["bd"]["end"]],
        silica_g_per_layer=round(cs + 2 * es, 1), silica_g=dict(centre=cs, end=es),
        mass_g_petg={k: mass[k] for k in ("centre-cassette", "centre-cassette-lid", "end-cassette", "end-cassette-lid")},
        size_mm={k: size[k] for k in ("centre-cassette", "centre-cassette-lid", "end-cassette", "end-cassette-lid")},
        items=items, print="PETG. Cassettes open side up (pins up); lids are exported plate-down, lip up, as they print. No supports.")
    c["files"] = {k.replace("-", "_"): f for k, f in files.items()}
    cas = round(mass["centre-cassette"] + mass["centre-cassette-lid"] + 2 * (mass["end-cassette"] + mass["end-cassette-lid"]), 1)
    c["mass_g"] = dict(insert=mass["insert"], cassettes_per_layer=cas)
    for st in c["stacks"].values():
        st["box_inner_height"] = round(len(st["trays"]) * P + PIN_H + 0.2, 1)
    return watertight


def write_config(cfg):
    """Two-space JSON with short number lists on one line, as the file has always been formatted."""
    s = json.dumps(cfg, indent=2, ensure_ascii=False)
    item = r"(?:\[[^\[\]\n]*\]|[^\[\]{}\n,]+)"
    pat = re.compile(r"\[\s*\n\s*(" + item + r"(?:,\s*\n\s*" + item + r")*)\s*\n\s*\]")
    for _ in range(2):
        s = pat.sub(lambda m: "[" + re.sub(r",\s*\n\s*", ", ", m.group(1)) + "]", s)
    (REPO / "config.json").write_text(s + "\n")


def main(only):
    cfg = json.loads((REPO / "config.json").read_text())
    ok = True
    for c in cfg["versions"][VERSION]["calibers"]:
        if only and c["id"] not in only:
            continue
        t0 = time.time()
        p = parts(c)
        clashes, bosses_clear = check(p)
        watertight = export(c, p)
        ok &= not clashes and bosses_clear and watertight
        print(f"{c['id']:9s} tray {c['mass_g']['insert']:6.1f} g  cassettes {c['mass_g']['cassettes_per_layer']:5.1f} g  "
              f"silica {c['cassettes']['silica_g_per_layer']:5.1f} g/layer  walls {c['layout']['min_wall_between_holes']}  "
              f"watertight {watertight}  bosses clear {bosses_clear}  clashes {clashes or 'none'}  ({time.time() - t0:.0f} s)", flush=True)
    write_config(cfg)
    subprocess.run([sys.executable, str(REPO.parent.parent / "tools" / "viewer_meshes.py")], check=True)
    return ok


if __name__ == "__main__":
    sys.exit(0 if main(sys.argv[1:]) else 1)
