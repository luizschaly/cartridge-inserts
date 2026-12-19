"""Rail columns: the end supports of prototype K2-B (foam inserts), for every caliber, and the product version that uses
them: the centre silica cassette stays in every layer, the two end cassettes are replaced.

    cd products/cartridge-inserts
    python3 generator/rails.py             # cartridge inserts v10: the v8 trays and centre cassette, rail columns

The foam cartridge inserts call write_version() too (their generator/rails.py: v4, from v2).

A rail column pair stands on the tray's two end-band pins (sockets in its feet): a hexagonal column over each pin, the
full gap tall, ending in a Ø3.1 pin that drops into the tray above, and a 2 mm rail along the deck that ties the two
columns, so the part can't tip. The same file goes at both ends. The centre cassette and its lid are the base version's
files, unchanged; so are the trays.
"""
import json
import subprocess
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build as B                                                  # noqa: E402
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "tools"))
import configlib                                                   # noqa: E402
from geometry import L, PETG, circle, ext, grams, hexagon, prism, to_mesh   # noqa: E402
from manifold3d import CrossSection, Manifold, Mesh, OpType        # noqa: E402
import trimesh                                                     # noqa: E402


PROD = Path(__file__).resolve().parent.parent                       # products/cartridge-inserts
ROOT = PROD.parent.parent
PIN_R, SOCKET_R = 1.55, 1.8          # pins as the cassettes' (Ø3.1); sockets over the tray's end-band pins


def add(ms):
    return Manifold.batch_boolean([m for m in ms if m is not None], OpType.Add)


def rect(x0, y0, x1, y1):
    return CrossSection.square((x1 - x0, y1 - y0)).translate((x0, y0))


def load(path):
    m = trimesh.load(path)
    return Manifold(Mesh(vert_properties=np.asarray(m.vertices, np.float32), tri_verts=np.asarray(m.faces, np.uint32)))


def save(m, path):
    """Write a part resting on z = 0; return the z it came from."""
    b = m.bounding_box()
    mesh = to_mesh(m.translate((0, 0, -b[2])))
    assert mesh.is_watertight, path
    path.parent.mkdir(parents=True, exist_ok=True)
    mesh.export(path)
    return round(b[2], 2)
RAIL_T, RAIL_H = 1.2, 2.0            # the rail: 1.2 mm wide (three lines of a 0.4 mm nozzle), 2 mm tall


def col_af(G):
    """Column size across flats: 5.6 mm (1.0 mm round the Ø3.6 socket at the flats); 6.4 mm in the 43 mm .308 gap
    (assumption: stiffer, and steadier on the bed)."""
    return 5.6 if G <= 25 else 6.4


def rail_columns(pins, G):
    (xa, y), (xb, _) = sorted(pins)
    af = col_af(G)
    m = add([ext(hexagon(af, xa, y, 0.0), 0.0, G), ext(hexagon(af, xb, y, 0.0), 0.0, G),
                ext(rect(xa, y - RAIL_T / 2, xb, y + RAIL_T / 2), 0.0, RAIL_H)])
    m -= add([ext(circle(SOCKET_R, x, y0), -1, 2.6) for x, y0 in pins])
    return m + add([prism(circle(PIN_R, x, y0), G - 0.01, G + B.PIN_H, top=("chamfer", 0.5)) for x, y0 in pins])


def check(p, tray, rails, back):
    """Two layers with stand-in rounds, the centre cassette and lid and the rail columns at both ends: nothing overlaps;
    each part is one piece. Returns the area the supports' tops meet the tray above (mm², pins left out)."""
    cal, H, P = p["cal"], p["cal"]["H"], p["cal"]["layer_pitch"]
    r = cal["rim"] / 2
    rnd = add([Manifold.cylinder(cal["oal"], r, r, 32).translate((x, y, cal["floor"])) for x, y in p["d"].holes])
    cb, cl, _ = p["centre"]
    placed = [("rails", rails.translate((0, 0, H))), ("rails_back", rails.translate((0, back, H))),
              ("centre", cb.translate((0, 0, H))), ("lid", cl.translate((0, 0, H)))]
    solids = [("tray0", tray), ("tray1", tray.translate((0, 0, P))), ("rounds0", rnd), ("rounds1", rnd.translate((0, 0, P)))] + placed
    for i in range(len(solids)):
        for j in range(i + 1, len(solids)):
            if solids[i][0].startswith("rounds") and solids[j][0].startswith("rounds"):
                continue
            v = (solids[i][1] ^ solids[j][1]).volume()
            assert v < 0.05, (cal["id"], solids[i][0], solids[j][0], v)
    assert len(rails.decompose()) == 1
    pins = add([ext(circle(PIN_R + 0.01, x, y), P - 0.5, P + 5) for x, y in p["tray_pins"] + p["pins_cen"]])
    top = (add([m for _, m in placed]) - pins) ^ ext(rect(-50, -50, 300, 300), P - 0.05, P + 0.05)
    return round(top.volume() / 0.1)


# PrusaSlicer 2.7.2 estimates of the rail-column files (PETG, the cassettes' profiles), per caliber and nozzle:
# (time, g). Refreshed by hand after a change.
SLICED = {
    "9mm-luger": {"nozzle_0.4": ("0h13", 1.39), "nozzle_0.6": ("0h07", 1.42)},
    "45-acp": {"nozzle_0.4": ("0h14", 1.49), "nozzle_0.6": ("0h07", 1.53)},
    "38-tpc": {"nozzle_0.4": ("0h13", 1.39), "nozzle_0.6": ("0h07", 1.42)},
    "357-mag": {"nozzle_0.4": ("0h17", 1.81), "nozzle_0.6": ("0h09", 1.85)},
    "22-lr": {"nozzle_0.4": ("0h12", 1.22), "nozzle_0.6": ("0h06", 1.24)},
    "308-win": {"nozzle_0.4": ("0h35", 4.09), "nozzle_0.6": ("0h17", 4.11)},
}


def write_version(prod, new, base, title, description):
    """Add version `new` to prod/config.json: `base`'s calibers with their trays and centre cassette (the same files),
    rail columns instead of the end cassettes. Writes prod/models/<new>/<caliber>/ (the rail columns and checks.json)."""
    cfg_p = prod / "config.json"
    raw = json.loads(cfg_p.read_text())
    cfg = configlib.resolve(raw)
    v8 = {c["id"]: c for c in configlib.load(PROD / "config.json")["versions"]["v8"]["calibers"]}
    src = cfg["versions"][base]
    cals, report = [], {}
    for c0 in src["calibers"]:
        cid = c0["id"]
        p = B.parts(v8[cid])
        G, end = p["G"], p["bd"]["end"]
        back = L - end[2] - end[3]
        rails = rail_columns(p["tray_pins"][:2], G)
        tray = load(prod / c0["files"]["insert"])
        bearing = check(p, tray, rails, back)
        out, rel = prod / "models" / new / cid, f"models/{new}/{cid}/"
        for f in out.glob("*") if out.exists() else []:
            f.unlink()
        zr = save(rails, out / f"{cid}_rail-columns.stl")
        cas = c0["cassettes"]
        mg = cas["mass_g_petg"]
        g_rail = grams(rails, PETG)
        centre_g = round(mg["centre-cassette"] + mg["centre-cassette-lid"], 1)
        per_layer = round(centre_g + 2 * g_rail, 1)
        old = c0["mass_g"]["cassettes_per_layer"]
        bb = rails.bounding_box()
        rep = dict(gap=G, column_af=col_af(G), rail_columns_g=g_rail, centre_cassette_and_lid_g=centre_g, g_per_layer=per_layer,
                   cassettes_g_per_layer=old, silica_g_per_layer=cas["silica_g"]["centre"], touches_tray_above_mm2=bearing,
                   size_rail_columns=[round(float(v), 1) for v in np.subtract(bb[3:], bb[:3])])
        (out / "checks.json").write_text(json.dumps(rep, indent=1) + "\n")
        report[cid] = rep
        print(new, cid, json.dumps(rep), flush=True)

        c = json.loads(json.dumps(c0))                              # the base entry: same tray files, split, pads
        for k in [k for k in c["files"] if k.startswith("end_cassette")]:
            del c["files"][k]
        c["files"]["rail_columns"] = rel + f"{cid}_rail-columns.stl"
        c.pop("cassettes")
        centre_items = [it for it in cas["items"] if it["name"].startswith("Centre")]
        c["supports"] = dict(
            label="Centre cassette and rail columns",
            per_layer="the centre silica cassette (with its lid) and a rail column pair at each end; they carry the tray above",
            caption="The centre cassette drops into its pocket; a rail column pair goes on the pins at each end.",
            height=G, pin_height=B.PIN_H, silica_g_per_layer=cas["silica_g"]["centre"],
            centre_footprint=cas.get("centre_footprint"),
            mass_g_petg={"centre-cassette": mg["centre-cassette"], "centre-cassette-lid": mg["centre-cassette-lid"], "rail-columns": g_rail},
            size_mm={**{k: v for k, v in cas["size_mm"].items() if k.startswith("centre")}, "rail-columns": rep["size_rail_columns"]},
            items=centre_items + [
                {"file": rel + f"{cid}_rail-columns.stl", "name": "Rail columns, front", "at": [0, 0, zr], "color": B.C_CAS},
                {"file": rel + f"{cid}_rail-columns.stl", "name": "Rail columns, back", "at": [0, round(back, 2), zr], "color": B.C_CAS}],
            print="PETG. The centre cassette and lid as before; the rail columns standing as they are used (pins up), rail on the bed. "
                  "PrusaSlicer warns about stability on these tall, slender parts: use a brim.",
            touches_tray_above_mm2=bearing)
        c["mass_g"] = {k: v for k, v in c["mass_g"].items() if k != "cassettes_per_layer"}
        c["mass_g"]["supports_per_layer"] = per_layer
        pe = c.get("print_estimate")
        if pe:
            sl = SLICED.get(cid, {})
            pe["source"] = (pe["source"].split(";")[0] + f"; tray in PLA and the centre cassette and lid in PETG (the same files and "
                            f"estimates as {base}), rail columns in PETG; not a timed print")
            for noz in [k for k in pe if k.startswith("nozzle_")]:
                parts = {k: v for k, v in pe[noz].get("parts", {}).items() if k.startswith("centre-cassette")}
                if sl.get(noz):
                    parts["rail-columns"] = {"time": sl[noz][0], "filament_g": sl[noz][1]}
                pe[noz]["parts"] = parts
        c["note"] = (f"The {base} tray and centre cassette with a rail column pair at each end instead of the end cassettes "
                     f"(prototype K2-B of the foam inserts): {per_layer} g of PETG a layer instead of {old} g, and "
                     f"{cas['silica_g']['centre']} g of silica (the centre cassette) instead of {cas['silica_g_per_layer']} g. "
                     f"The {base} end cassettes still fit the same pins. Not printed yet: the columns' load in a tall stack is untested."
                     + (" " + c0["note"] if c0.get("note") else ""))
        cals.append(c)
    entry = {"title": title, "version": f"{float(new[1:]):.1f}", "design": (src.get("design", "") + " + K2-B rail columns").strip(" +"),
             "description": description,
             "stacking": dict(src.get("stacking", {}), mode="centre cassette + rail columns", supports_per_layer="centre cassette + 2 rail column pairs"),
             "inherits": base, "calibers": configlib.compact(raw, base, cals)}   # stored as differences from base
    raw["versions"] = {new: entry, **{k: v for k, v in raw["versions"].items() if k != new}}
    cfg_p.write_text(json.dumps(raw, indent=1, ensure_ascii=False) + "\n")
    subprocess.run([sys.executable, str(ROOT / "tools" / "viewer_meshes.py")], check=True, cwd=ROOT)
    return report


def main():
    write_version(PROD, "v10", "v8", "Centre cassette and rail columns (v8 trays, K2-B)",
                  "The v8 trays and centre silica cassette, unchanged, with a rail column pair at each end instead of the end "
                  "cassettes: about 40 % less PETG a layer, and the centre cassette's silica. The v8 end cassettes still fit "
                  "the same pins.")


if __name__ == "__main__":
    main()
