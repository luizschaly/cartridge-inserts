"""Prototype K2: five ways to replace the two end (corner) cassettes, keeping the centre cassette (9mm).

    cd products/foam-cartridge-inserts
    python3 generator/build_k2.py

K1 replaced all three cassettes; K2 keeps at least one cassette a layer. Every concept keeps the v2 centre cassette and
its lid, unchanged (the v2 files: most of the silica, 6.7 of 13.1 g, and the caliber on its lid), and replaces only the
two end cassettes and their lids (2 × 6.1 g of PETG, 2 × 3.2 g of silica). The end supports stand on the same tray
(foam inserts v2), on its end-band pins, are the same 18.33 mm tall and carry the next tray on the same pins:

  A end fins: K1-C's end fin, a 1.2 mm upright plate with hexagonal windows and a tube at each pin.
  B rail columns: a hexagonal column on each end-band pin, tied by a low rail along the deck: one part, can't tip.
  C pin props: K1-D's loose hexagonal column on each pin, four a layer.
  D sachet frames: K1-B's open end frame; a silica gel sachet goes in each, so the ends still add silica.
  E tray legs: the columns printed on the tray itself, over its end-band pins: no end parts at all.

Writes prototype/k2/9mm-luger/<model>/ (parts in their print pose, model.json), prototype/k2/checks.json and refreshes
the viewer's small copies. Uses build_k1's parts and checks.
"""
import json
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_k1 as K                                               # noqa: E402
import common as F                                                 # noqa: E402
from common import circle, ext                                    # noqa: E402
from geometry import PETG, PLA, L, grams, hexagon                  # noqa: E402

IT, CID = "k2", K.CID
OUT = F.PROD / "prototype" / IT
UP = K.UP                                                          # ../../../../models/v2/<cal>/
COL_AF = 5.6           # B, E: hexagonal columns, 5.6 mm across flats (1.0 mm round a Ø3.6 socket at the flats)
RAIL_T, RAIL_H = 1.2, 2.0   # B: the rail that ties the two columns, along the deck
# PrusaSlicer 2.7.2 estimates (as K1: PETG parts on the v8 cassette profile; E's tray on the v2 tray profile, PLA), per
# part file; refreshed by hand after a change. TRAY_V2: the v2 tray on the same profile.
SLICED = {
    "9mm-luger_k2a_end-fin.stl": ("0h16", 1.81),
    "9mm-luger_k2b_rail-columns.stl": ("0h13", 1.39),
    "9mm-luger_k2c_end-prop.stl": ("0h09", 0.74),
    "9mm-luger_k2d_end-frame.stl": ("0h21", 2.38),
    "9mm-luger_k2e_insert.stl": ("8h41", 70.25),
}
TRAY_V2 = ("8h16", 67.7)


def column(x, y, z0, G, socket):
    m = ext(hexagon(COL_AF, x, y, 0.0), z0, G)
    if socket:
        m -= K.sockets([(x, y)])
    return m


def rail_columns(pins, G):
    (xa, y), (xb, _) = sorted(pins)
    m = K.add([column(xa, y, 0.0, G, False), column(xb, y, 0.0, G, False),
               ext(K.rect(xa, y - RAIL_T / 2, xb, y + RAIL_T / 2), 0.0, RAIL_H)])
    return m - K.sockets(pins) + K.top_pins(pins, G)


def tray_legs(tray, pins, H, G):
    """The tray with a column on each end-band pin, from inside the deck up to the next tray, ending in a pin."""
    legs = K.add([column(x, y, H - 0.6, H + G, False) for x, y in pins])
    return tray + legs + K.top_pins(pins, H + G)


CONCEPTS = [
    dict(key="a", folder="a-end-fins", code="K2-A", name="End fins",
         summary="The v2 centre cassette and lid, and K1-C's hex fin at each end: a 1.2 mm upright plate with hexagonal "
                 "windows and a tube at each pin."),
    dict(key="b", folder="b-rail-columns", code="K2-B", name="Rail columns",
         summary="The v2 centre cassette and lid, and at each end two hexagonal columns over the end-band pins, tied by a "
                 "2 mm rail along the deck: one part per end that can't tip, and open between the columns."),
    dict(key="c", folder="c-pin-props", code="K2-C", name="Pin props",
         summary="The v2 centre cassette and lid, and K1-D's loose hexagonal prop on each of the four end-band pins."),
    dict(key="d", folder="d-sachet-frames", code="K2-D", name="Sachet frames",
         summary="The v2 centre cassette and lid, and K1-B's open frame at each end: a silica gel sachet goes in each, so "
                 "the ends still add silica; the tray above closes them."),
    dict(key="e", folder="e-tray-legs", code="K2-E", name="Tray legs",
         summary="The v2 centre cassette and lid, and four hexagonal legs printed on the tray over its end-band pins: no "
                 "end parts to print, place or lose. A new tray file (the v2 tray with legs)."),
]
USE = {"a": "Set the centre cassette (filled, lid on) in its pocket and an end fin on the pins at each end, then the next tray.",
       "b": "Set the centre cassette (filled, lid on) in its pocket and a rail column pair on the pins at each end, then the next tray.",
       "c": "Set the centre cassette (filled, lid on) in its pocket and a prop on each of the four end-band pins, then lower the next tray onto them.",
       "d": "Put a silica sachet in each end frame and set the frames on the end-band pins, the centre cassette (filled, lid on) in its pocket, then the next tray.",
       "e": "Set the centre cassette (filled, lid on) in its pocket, then the next tray straight onto the legs."}


def main():
    c, p = K.layer()
    cal, H, P = p["cal"], p["cal"]["H"], p["cal"]["layer_pitch"]
    G = round(P - H, 2)
    end = p["bd"]["end"]
    pe = p["tray_pins"][:2]
    back = (0.0, L - end[2] - end[3])
    tray = K.load(K.TRAY / f"{CID}_insert.stl")
    rounds = F.stand_in_rounds(cal, p["d"].holes, cal["floor"])
    pins_all = p["tray_pins"] + p["pins_cen"]
    v2 = next(x for x in json.loads((F.PROD / "config.json").read_text())["versions"]["v2"]["calibers"] if x["id"] == CID)
    cas = v2["cassettes"]
    mg = cas["mass_g_petg"]
    centre_g = round(mg["centre-cassette"] + mg["centre-cassette-lid"], 1)
    ends_g = round(2 * (mg["end-cassette"] + mg["end-cassette-lid"]), 1)
    base = dict(petg_g=v2["mass_g"]["cassettes_per_layer"], silica_g=cas["silica_g_per_layer"], centre_g=centre_g, ends_g=ends_g,
                centre_silica_g=cas["silica_g"]["centre"], ends_silica_g=round(2 * cas["silica_g"]["end"], 1))
    cb, cl, _ = p["centre"]
    eb, el, _ = p["end"]
    centre = [("Centre cassette (v2)", "centre-cassette", cb, "support", [(0, 0)]), ("Centre cassette lid (v2)", "centre-cassette-lid", cl, "lid", [(0, 0)])]
    base["bearing_mm2"] = K.check("v2", centre + [("e", "", eb, "support", [(0, 0), back]), ("el", "", el, "lid", [(0, 0), back])],
                                  tray, rounds, H, P, G, pins_all)
    base["centre_bearing_mm2"] = K.check("v2c", centre, tray, rounds, H, P, G, pins_all)
    cen_items = [it for it in cas["items"] if "Centre" in it["name"]]

    for f in OUT.rglob("*.stl") if OUT.exists() else []:
        f.unlink()
    F.save(rounds, OUT / "_shared" / f"{CID}_rounds.stl")
    report = {"v2 cassettes": base}
    zpad = round(H - F.RECESS, 2)
    for m in CONCEPTS:
        k = m["key"]
        folder, stem = OUT / CID / m["folder"], f"{CID}_{IT}{k}"
        t = tray
        ends, gel, note = [], None, {}
        if k == "a":
            ends = [("End fin (print 2)", "end-fin", K.hex_fin(end, 0.0, G, pe, True), "support", [(0, 0), back])]
        if k == "b":
            ends = [("Rail columns (print 2)", "rail-columns", rail_columns(pe, G), "support", [(0, 0), back])]
        if k == "c":
            dx = pe[1][0] - pe[0][0]
            ends = [("End prop (print 4)", "end-prop", K.prop(pe[0][0], pe[0][1], 0.0, G, True), "support",
                     [(0, 0), (dx, 0), back, (dx, back[1])])]
        if k == "d":
            fr, room = K.sachet_frame(end, 0.0, G, pe, True)
            ends = [("End frame (print 2)", "end-frame", fr, "support", [(0, 0), back])]
            note["sachet_room_mm"] = room
            x0, x1, y0, y1 = end
            xm, ym = (x0 + x1) / 2, (y0 + y1) / 2
            s = ext(F.rrect(room[0] - 1.0, room[1] - 1.0, 1.5, xm - (room[0] - 1.0) / 2, ym - (room[1] - 1.0) / 2), 0.5, room[2] - 3.0)
            gel = s + s.translate((back[0], back[1], 0))
        if k == "e":
            t = tray_legs(tray, p["tray_pins"], H, G)
            assert len(t.decompose()) == 1
        bearing = K.check(k, centre + ends, t, rounds, H, P, G, pins_all)
        if k == "e":                                                # the legs' tops under the next tray
            pins = K.add([ext(circle(K.PIN_R + 0.01, x, y), P - 0.5, P + 5) for x, y in pins_all])
            top = (t - pins) ^ ext(K.rect(-50, -50, 300, 300), P - 0.05, P + 0.05)
            bearing += round(top.volume() / 0.1)
        files, g_end, n_end = {}, 0.0, 0
        for nm, key, part, role, at in ends:
            fn = f"{stem}_{key}.stl"
            z = F.save(part, folder / fn)
            g = grams(part, PETG)
            g_end += g * len(at)
            n_end += len(at)
            b = part.bounding_box()
            files[key] = dict(file=fn, name=nm, z=z, at=at, g=g, size=[round(b[3] - b[0], 1), round(b[4] - b[1], 1), round(b[5] - b[2], 1)])
        tray_file, leg_g = UP + f"{CID}_insert.stl", 0.0
        if k == "e":
            F.save(t, folder / f"{stem}_insert.stl")
            tray_file = f"{stem}_insert.stl"
            leg_g = round(grams(t, PLA) - grams(tray, PLA), 1)
            note["legs_pla_g"] = leg_g
            note["tray_height_mm"] = round(t.bounding_box()[5] - t.bounding_box()[2], 2)
        g_layer = round(centre_g + g_end, 1)
        rep = dict(petg_g_per_layer=g_layer, ends_petg_g=round(g_end, 1), saves_pct=round(100 * (1 - g_layer / base["petg_g"])),
                   silica_g_per_layer=base["centre_silica_g"], parts_per_layer=2 + n_end, bearing_mm2=bearing,
                   parts={f["name"]: [f["g"], f["size"]] for f in files.values()}, **note)
        report[m["code"]] = rep
        print(m["code"], json.dumps(rep), flush=True)
        gz = F.save(gel, folder / "_assembly" / f"{stem}_sachets.stl") if gel is not None else None
        meta = model_json(m, stem, files, rep, base, H, G, P, zpad, gz, cal, tray_file, cen_items)
        (folder / "model.json").write_text(json.dumps(meta, indent=1, ensure_ascii=False) + "\n")
    (OUT / "checks.json").write_text(json.dumps(report, indent=1, ensure_ascii=False) + "\n")
    subprocess.run([sys.executable, str(F.PROD.parent.parent / "tools" / "viewer_meshes.py")], check=True)
    return report


def model_json(m, stem, files, rep, base, H, G, P, zpad, gz, cal, tray_file, cen_items):
    k, item, S_ = m["key"], K.item, K.S_
    tray = [item(tray_file, "Tray with legs" if k == "e" else "Tray (foam inserts v2)", K.C_TRAY, role="tray"),
            item(UP + f"{CID}_foam-pad-front.stl", "Foam pad", F.C_FOAM2, (0, 0, zpad), "tray"),
            item(UP + f"{CID}_foam-pad-back.stl", "Foam pad", F.C_FOAM2, (0, 0, zpad), "tray")]
    rounds = item(f"../../_shared/{CID}_rounds.stl", "Rounds (stand-ins)", K.C_POS, (0, 0, cal["floor"]), "rounds")
    cen = [item("../../../../" + it["file"], it["name"] + " (v2)", K.C_LID if it.get("flip") else K.C_SUP,
                (it["at"][0], it["at"][1], H + it["at"][2]), "cassette", bool(it.get("flip"))) for it in cen_items]
    sup = [item(f["file"], f["name"], K.C_SUP, (dx, dy, H + f["z"]), "support") for f in files.values() for dx, dy in f["at"]]
    gel = [item(f"_assembly/{stem}_sachets.stl", "Silica sachets (stand-ins)", K.C_SACHET, (0, 0, H + gz), "silica")] if gz is not None else []
    above = dict(tray[0], at=[0, 0, round(P, 2)])
    layout = [item(f["file"], f["name"], K.C_SUP, (0, 0, 0), "support") for f in files.values()]
    if k == "e":
        layout = [item(tray_file, "Tray with legs, as printed (top up)", K.C_TRAY, role="tray")]
    views = {
        "layer": {"name": "One layer", "description": "The foam inserts v2 tray with its pads, stand-in rounds, the v2 centre cassette and these end supports.",
                  "items": tray + [rounds] + cen + sup + gel},
        "stack": {"name": "Two layers", "description": "The next tray sits on the centre cassette's pins and the end supports' pins.",
                  "items": tray + [rounds] + cen + sup + gel + [above, dict(rounds, at=[0, 0, round(cal["floor"] + P, 2)])]},
        "print": {"name": "Parts as printed", "description": ("The tray prints top up; the legs grow straight up from its deck." if k == "e"
                                                             else "Each end support in its print pose, standing as it is used."), "items": layout},
    }
    lift = 30.0
    items = [dict(it, id=f"t{i}") for i, it in enumerate(tray + [rounds])]
    for i, it in enumerate(cen):
        items.append(dict(it, id=f"c{i}", group=["lid" if it.get("flip") else "cas"], alpha=0, at=[it["at"][0], it["at"][1], round(it["at"][2] + lift, 2)]))
    for i, it in enumerate(sup + gel):
        items.append(dict(it, id=f"s{i}", group=["sup"], alpha=0, at=[it["at"][0], it["at"][1], round(it["at"][2] + lift, 2)]))
    items.append(dict(above, id="above", group=["above"], alpha=0, at=[0, 0, round(P + 40, 2)]))
    drop = {"alpha": 1, "move": [0, 0, -lift]}
    what = {"a": "An end fin goes on the pins at each end.", "b": "A rail column pair goes on the pins at each end.",
            "c": "A prop goes on each of the four end-band pins.", "d": "An end frame goes on the pins at each end, a silica sachet in each.",
            "e": "Nothing to add at the ends: the legs are part of the tray."}[k]
    steps = [S_("A filled tray" + (" with its four legs." if k == "e" else " (foam inserts v2)."), {}, 0.4, 1.4),
             S_("The v2 centre cassette, filled with silica, drops into its pocket…", {"cas": drop}, 1.0, 0.6),
             S_("…and its lid closes it.", {"lid": drop}, 0.8, 0.8)]
    if k != "e":
        steps.append(S_(what, {"sup": drop}, 1.2, 1.0))
    steps += [S_("The next tray comes down onto the pins…", {"above": {"alpha": 1, "move": [0, 0, -30]}}, 1.4, 0.4),
              S_(f"…and rests on them, {G:g} mm above the tray below: {rep['petg_g_per_layer']} g of PETG a layer instead of "
                 f"{base['petg_g']} g.", {"above": {"alpha": 1, "move": [0, 0, -10]}}, 0.8, 2.6)]
    anims = {"stack": {"name": "Stacking", "description": "How the centre cassette and the end supports go on and carry the next tray.",
                       "items": items, "steps": steps}}

    sl = {key: SLICED.get(f["file"]) for key, f in files.items()}
    cs_t = K.tsum([(K.BASE_SLICED["centre-cassette"][0], 1), (K.BASE_SLICED["centre-cassette-lid"][0], 1)])
    if k == "e":
        se = SLICED.get(tray_file)
        prt = (f"the tray with legs {se[0]}, {se[1]} g PLA (v2 tray: {TRAY_V2[0]}, {TRAY_V2[1]} g)" if se and TRAY_V2 else
               f"the tray with legs: {rep['legs_pla_g']} g more PLA than the v2 tray (CAD)") + f"; centre cassette and lid {cs_t}, {centre_g_(base)} g PETG"
    elif all(sl.values()):
        f = next(iter(files.values())); s = sl[next(iter(files))]; n = len(f["at"])
        prt = (f"about {K.tsum([(cs_t, 1), (s[0], n)])}, {round(centre_g_(base) + s[1] * n, 1)} g PETG a layer: centre cassette and lid {cs_t}; "
               f"{f['name'].split(' (')[0].lower()} {s[0]}, {s[1]} g × {n} (v2 cassettes and lids: 2h46, 21.7 g)")
    else:
        prt = f"{rep['petg_g_per_layer']} g PETG a layer (CAD)"
    specs = {
        "Print": prt + " (slicer estimates, not timed prints)" if (k != "e" and all(sl.values())) or (k == "e" and SLICED.get(tray_file)) else prt,
        "Plastic": f"{rep['petg_g_per_layer']} g PETG a layer (CAD), {rep['saves_pct']} % less than the v2 cassettes' {base['petg_g']} g; "
                   + (f"the legs add {rep['legs_pla_g']} g of PLA to the tray" if k == "e" else f"the ends {rep['ends_petg_g']} g instead of {base['ends_g']} g"),
        "Silica": f"{base['centre_silica_g']} g of beads in the centre cassette (v2: {base['silica_g']} g)"
                  + (f", plus a sachet in each end frame (room {rep['sachet_room_mm'][0]:g} × {rep['sachet_room_mm'][1]:g} × {rep['sachet_room_mm'][2]:g} mm)" if k == "d" else ""),
        "Carries the tray above on": f"{rep['bearing_mm2']} mm² (v2 cassettes and lids: {base['bearing_mm2']} mm²; the centre cassette alone {base['centre_bearing_mm2']} mm²)",
        "Parts a layer": f"{rep['parts_per_layer']} (v2: 6)" + ("; the tray grows to " + f"{rep['tray_height_mm']:g} mm tall to print" if k == "e" else ""),
        "Use": USE[k],
    }
    parts = [{"file": f["file"], "name": f["name"], "color": K.C_SUP} for f in files.values()]
    if k == "e":
        parts = [{"file": tray_file, "name": "Tray with legs", "color": K.C_TRAY}]
    return {"code": m["code"], "name": m["name"], "status": "chosen" if k == "b" else "concept", "summary": m["summary"], "specs": specs, "caliber": CID,
            "parts": parts, "views": views, "animations": anims,
            "roles": {"support": "End supports (PETG)", "cassette": "Centre cassette (v2)", "tray": "Tray and foam pads",
                      "rounds": "Rounds (stand-ins)", "silica": "Silica"}}


def centre_g_(base):
    return base["centre_g"]


if __name__ == "__main__":
    main()
