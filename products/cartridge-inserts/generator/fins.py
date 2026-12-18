"""Hex fins: the supports that carry the tray above in place of the silica cassettes (prototype K1-C of the foam
inserts), for every caliber, and the product version that uses them.

    cd products/cartridge-inserts
    python3 generator/fins.py              # cartridge inserts v9: the v8 trays with fins

The foam cartridge inserts call write_version() too (their generator/fins.py: v3, the v2 trays with fins).

A layer has three fins, standing where the cassettes stood and as tall (the gap between two trays): one in each end
band, standing on the tray's two end-band pins, and one in the caliber band, on a ring that sits in the tray's 0.8 mm
pocket. Each fin is an upright plate along the band with hexagonal windows (one row, or a honeycomb in the taller .357
and .308 gaps) and a Ø5.2 tube at each pin; the tubes carry the six Ø3.1 pins that drop into the tray above. The trays
don't change: a new version points at the previous version's tray files and adds only the fins, and the silica
cassettes still fit the same pins, so any layer can take them instead.
"""
import json
import subprocess
import sys
from pathlib import Path

import numpy as np
import trimesh
from manifold3d import CrossSection, JoinType, Manifold, Mesh, OpType

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build as B                                                  # noqa: E402
from geometry import L, PETG, circle, ext, grams, hexagon, prism, rrect, to_mesh, union   # noqa: E402

PROD = Path(__file__).resolve().parent.parent                       # products/cartridge-inserts
ROOT = PROD.parent.parent
PIN_R, SOCKET_R, TUBE_R = 1.55, 1.8, 2.6     # pins as the cassettes' (Ø3.1); sockets over the tray's pins; tubes round both
WIN_AF, WEB, RAIL = 9.0, 1.6, 2.0            # windows: hexagons 9 across flats, 1.6 mm between, 2 mm solid at top and bottom
RING = 1.2                                    # centre fin: the ring in the pocket


def fin_t(G):
    """Fin thickness: three lines of a 0.4 mm nozzle; four in the tall .308 gap (assumption: stiffer against bowing)."""
    return 1.2 if G <= 25 else 1.6


def rect(x0, y0, x1, y1):
    return CrossSection.square((x1 - x0, y1 - y0)).translate((x0, y0))


def add(ms):
    return Manifold.batch_boolean([m for m in ms if m is not None], OpType.Add)


def along_x(cs, y0, y1):
    """A cross-section drawn in (x, z), extruded along y from y0 to y1."""
    return Manifold.extrude(cs, y1 - y0).rotate((90, 0, 0)).translate((0, y1, 0))


def windows(xa, xb, za, zb):
    """Hexagons with a corner up and down (no flat bridges), in rows: a honeycomb if the fin is tall enough. Odd rows
    are shifted half a pitch and hold one fewer."""
    ac = WIN_AF * 2 / 3 ** 0.5                                      # height of one hexagon (across corners)
    px, pz = WIN_AF + WEB, (WIN_AF + WEB) * 3 ** 0.5 / 2
    rows = max(1, int((zb - za - ac) // pz) + 1)
    n0 = int((xb - xa - WIN_AF) // px) + 1
    out = []
    for r in range(rows):
        n = n0 - (r % 2)
        x0, zc = (xa + xb) / 2 - (n - 1) * px / 2, (za + zb) / 2 + (r - (rows - 1) / 2) * pz
        out += [hexagon(WIN_AF, x0 + i * px, zc, 30.0) for i in range(n)]
    return union(out)


def fin(fp, z0, G, pins, socket, foot=False):
    x0, x1, y0, y1 = fp
    yc, t = (y0 + y1) / 2, fin_t(G)
    px = sorted(x for x, _ in pins)
    plate = rect(px[0], z0, px[1], G) - windows(px[0] + TUBE_R + WEB, px[1] - TUBE_R - WEB, z0 + RAIL, G - RAIL)
    m = along_x(plate, yc - t / 2, yc + t / 2)
    m += add([ext(circle(TUBE_R, x, y), z0, G) for x, y in pins])
    if foot:
        cs = rrect(x1 - x0, y1 - y0, 2.0, x0, y0)
        m += ext(cs - cs.offset(-RING, JoinType.Round), z0, 0.0)
    if socket:
        m -= add([ext(circle(SOCKET_R, x, y), -1, 2.6) for x, y in pins])
    return m + add([prism(circle(PIN_R, x, y), G - 0.01, G + B.PIN_H, top=("chamfer", 0.5)) for x, y in pins])


def fins(c):
    """The two fin parts of a caliber (assembled coordinates, z = 0 on the deck of the tray below) and the layer data."""
    p = B.parts(c)
    G, end, cen = p["G"], p["bd"]["end"], p["bd"]["centre"]
    pe = p["tray_pins"][:2]
    end_fin = fin(end, 0.0, G, pe, True)
    centre_fin = fin(cen, -B.POCKET_D, G, p["pins_cen"], False, foot=True)
    back = L - end[2] - end[3]                                      # the back end band: the front one moved along y
    return p, end_fin, centre_fin, back


def load(path):
    m = trimesh.load(path)
    return Manifold(Mesh(vert_properties=np.asarray(m.vertices, np.float32), tri_verts=np.asarray(m.faces, np.uint32)))


def check(p, tray, end_fin, centre_fin, back):
    """Two layers with stand-in rounds: no fin overlaps a tray, the rounds or another fin; every fin is one piece and
    reaches the tray above. Returns how much of the fins' tops meets the tray above (mm², pins left out)."""
    cal, H, P = p["cal"], p["cal"]["H"], p["cal"]["layer_pitch"]
    r = cal["rim"] / 2
    rnd = add([Manifold.cylinder(cal["oal"], r, r, 32).translate((x, y, cal["floor"])) for x, y in p["d"].holes])
    placed = [("end", end_fin.translate((0, 0, H))), ("back", end_fin.translate((0, back, H))), ("centre", centre_fin.translate((0, 0, H)))]
    solids = [("tray0", tray), ("tray1", tray.translate((0, 0, P))), ("rounds0", rnd), ("rounds1", rnd.translate((0, 0, P)))] + placed
    for i in range(len(solids)):
        for j in range(i + 1, len(solids)):
            if solids[i][0].startswith("rounds") and solids[j][0].startswith("rounds"):
                continue
            v = (solids[i][1] ^ solids[j][1]).volume()
            assert v < 0.05, (cal["id"], solids[i][0], solids[j][0], v)
    for m in (end_fin, centre_fin):
        assert len(m.decompose()) == 1
    pins = add([ext(circle(PIN_R + 0.01, x, y), P - 0.5, P + 5) for x, y in p["tray_pins"] + p["pins_cen"]])
    top = (add([m for _, m in placed]) - pins) ^ ext(rect(-50, -50, 300, 300), P - 0.05, P + 0.05)
    return round(top.volume() / 0.1)


def save(m, path):
    b = m.bounding_box()
    mesh = to_mesh(m.translate((0, 0, -b[2])))
    assert mesh.is_watertight, path
    path.parent.mkdir(parents=True, exist_ok=True)
    mesh.export(path)
    return round(b[2], 2)


# PrusaSlicer 2.7.2 estimates of the fin files (PETG, MK3S-class speeds, the cassettes' profiles), per caliber and
# nozzle: (time, g) for the end fin and the centre fin. Refreshed by hand after a change.
SLICED = {
    "9mm-luger": {"nozzle_0.4": (("0h16", 1.81), ("0h20", 2.26)), "nozzle_0.6": (("0h08", 1.79), ("0h10", 2.26))},
    "45-acp": {"nozzle_0.4": (("0h18", 1.98), ("0h21", 2.44)), "nozzle_0.6": (("0h09", 1.98), ("0h11", 2.45))},
    "38-tpc": {"nozzle_0.4": (("0h16", 1.81), ("0h20", 2.26)), "nozzle_0.6": (("0h08", 1.79), ("0h10", 2.26))},
    "357-mag": {"nozzle_0.4": (("0h21", 2.21), ("0h25", 2.69)), "nozzle_0.6": (("0h10", 2.22), ("0h12", 2.69))},
    "22-lr": {"nozzle_0.4": (("0h14", 1.51), ("0h18", 1.95)), "nozzle_0.6": (("0h07", 1.5), ("0h09", 1.96))},
    "308-win": {"nozzle_0.4": (("0h35", 4.02), ("0h44", 5.02)), "nozzle_0.6": (("0h17", 4.03), ("0h21", 5.01))},
}


def write_version(prod, new, base, title, description, note_extra=""):
    """Add version `new` to prod/config.json: `base`'s calibers with their trays (the same files), fins instead of the
    silica cassettes. Writes prod/models/<new>/<caliber>/ (the two fins and checks.json)."""
    cfg_p = prod / "config.json"
    cfg = json.loads(cfg_p.read_text())
    ci = json.loads((PROD / "config.json").read_text())
    v8 = {c["id"]: c for c in ci["versions"]["v8"]["calibers"]}
    src = cfg["versions"][base]
    cals, report = [], {}
    for c0 in src["calibers"]:
        cid = c0["id"]
        p, ef, cf, back = fins(v8[cid])
        H, G = p["cal"]["H"], p["G"]
        tray = load(prod / c0["files"]["insert"])
        bearing = check(p, tray, ef, cf, back)
        out, rel = prod / "models" / new / cid, f"models/{new}/{cid}/"
        for f in out.glob("*") if out.exists() else []:
            f.unlink()
        ze, zc = save(ef, out / f"{cid}_end-fin.stl"), save(cf, out / f"{cid}_centre-fin.stl")
        g = dict(end=grams(ef, PETG), centre=grams(cf, PETG))
        per_layer = round(2 * g["end"] + g["centre"], 1)
        old = c0["mass_g"].get("cassettes_per_layer")
        rep = dict(gap=G, fin_t=fin_t(G), g=g, g_per_layer=per_layer, cassettes_g_per_layer=old, touches_tray_above_mm2=bearing,
                   size_end=[round(v, 1) for v in np.subtract(ef.bounding_box()[3:], ef.bounding_box()[:3])],
                   size_centre=[round(v, 1) for v in np.subtract(cf.bounding_box()[3:], cf.bounding_box()[:3])])
        (out / "checks.json").write_text(json.dumps(rep, indent=1) + "\n")
        report[cid] = rep
        print(new, cid, json.dumps(rep), flush=True)

        c = json.loads(json.dumps(c0))                              # the base entry: same tray files, split, pads
        for k in [k for k in c["files"] if "cassette" in k]:
            del c["files"][k]
        c["files"]["end_fin"], c["files"]["centre_fin"] = rel + f"{cid}_end-fin.stl", rel + f"{cid}_centre-fin.stl"
        c.pop("cassettes", None)
        c["supports"] = dict(
            label="Fins", per_layer="1 centre + 2 end fins; they carry the tray above", height=G, pin_height=B.PIN_H,
            silica_g_per_layer=0, mass_g_petg={"end-fin": g["end"], "centre-fin": g["centre"]},
            size_mm={"end-fin": rep["size_end"], "centre-fin": rep["size_centre"]},
            items=[{"file": rel + f"{cid}_centre-fin.stl", "name": "Centre fin", "at": [0, 0, zc], "color": B.C_CAS},
                   {"file": rel + f"{cid}_end-fin.stl", "name": "End fin, front", "at": [0, 0, ze], "color": B.C_CAS},
                   {"file": rel + f"{cid}_end-fin.stl", "name": "End fin, back", "at": [0, round(back, 2), ze], "color": B.C_CAS}],
            print="PETG, standing as they are used (pins up). PrusaSlicer warns about stability on these tall, thin parts: use a brim.",
            touches_tray_above_mm2=bearing)
        c["mass_g"] = {k: v for k, v in c["mass_g"].items() if k != "cassettes_per_layer"}
        c["mass_g"]["supports_per_layer"] = per_layer
        pe = c.get("print_estimate")
        if pe:
            sl = SLICED.get(cid, {})
            pe["source"] = pe["source"].split(";")[0] + "; tray in PLA (the same file and estimate as " + base + "), fins in PETG; not a timed print"
            for noz in [k for k in pe if k.startswith("nozzle_")]:
                s = sl.get(noz)
                pe[noz]["parts"] = ({"end-fin": {"time": s[0][0], "filament_g": s[0][1]}, "centre-fin": {"time": s[1][0], "filament_g": s[1][1]}}
                                    if s else {})
        c["note"] = (f"The {base} tray with hex fins (prototype K1-C of the foam inserts) instead of the silica cassettes: "
                     f"{per_layer} g of PETG a layer instead of {old} g, no silica. The {base} cassettes still fit the same pins: "
                     f"use them in any layer that should hold silica gel." + note_extra +
                     " Not printed yet: the fins' load in a tall stack is untested." + (" " + c0["note"] if c0.get("note") else ""))
        cals.append(c)
    entry = {"title": title, "version": f"{float(new[1:]):.1f}", "design": (src.get("design", "") + " + K1-C fins").strip(" +"),
             "description": description, "stacking": dict(src.get("stacking", {}), mode="fins", supports_per_layer="3 fins (centre + 2 end)"),
             "calibers": cals}
    cfg["versions"] = {new: entry, **{k: v for k, v in cfg["versions"].items() if k != new}}
    cfg_p.write_text(json.dumps(cfg, indent=1, ensure_ascii=False) + "\n")
    subprocess.run([sys.executable, str(ROOT / "tools" / "viewer_meshes.py")], check=True, cwd=ROOT)
    return report


def main():
    write_version(PROD, "v9", "v8", "Fin-carried (v8 trays, K1-C fins)",
                  "The v8 trays, unchanged, with three hex fins a layer instead of the silica cassettes: about a quarter of "
                  "the PETG. The v8 cassettes still fit the same pins for layers that should hold silica gel.")


if __name__ == "__main__":
    main()
