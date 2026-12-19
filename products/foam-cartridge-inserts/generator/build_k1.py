"""Prototype K1: five ways to carry the tray above with less plastic than the silica cassettes (9mm).

    cd products/foam-cartridge-inserts
    python3 generator/build_k1.py

Today (v2, as v8) three PETG silica cassettes with lids stand between two trays: one in the caliber band, one in each
end band. They carry the tray above and locate it with six Ø3.1 pins: 21.7 g of PETG a layer for the 9mm, holding
13.1 g of silica gel. Every K1 concept stands in the same places on the same tray (foam inserts v2, unchanged), is
the same 18.33 mm tall and has the same six pins, so a stack goes together as before:

  A light cassettes: the cassettes with 0.8 mm walls, floor and lid (two lines of a 0.4 mm nozzle) instead of 1.2, and
    hollow end blocks round the pins.
  B sachet frames: open frames with no floor and no lid; a silica gel sachet goes inside instead of loose beads.
  C hex fins: no silica; one 1.2 mm upright fin per band, with hexagonal windows, and a tube at each pin.
  D pin props: no silica; a hexagonal column at each end-band pin and one centre piece (two columns on a foot).
  E centre cassette and end fins: A's light centre cassette (most of the silica) and C's fins at the ends.

The end supports locate on the tray's end-band pins, as the end cassettes do; the centre ones in its 0.8 mm pocket.
Writes prototype/k1/9mm-luger/<model>/ (parts in their print pose, model.json), prototype/k1/_shared/ and checks.json,
then refreshes the viewer's small copies.
"""
import json
import subprocess
import sys
from pathlib import Path

import numpy as np
import trimesh

sys.path.insert(0, str(Path(__file__).resolve().parent))
import common as F                                                 # noqa: E402
from common import B, CrossSection, JoinType, Manifold, OpType, circle, ext, prism, rrect, text2d, union  # noqa: E402
import geometry as GE                                              # noqa: E402
from geometry import PETG, SILICA, FILL, W, L, grams, rot180      # noqa: E402
from manifold3d import Mesh                                        # noqa: E402

IT, CID = "k1", "9mm-luger"
OUT = F.PROD / "prototype" / IT
TRAY = F.PROD / "models" / "v2" / CID
UP = f"../../../../models/v2/{CID}/"
PIN_R, PIN_H, SOCKET_R = 1.55, B.PIN_H, 1.8          # as the v8 cassettes: Ø3.1 pins, Ø3.6 sockets over the tray's pins
TUBE_R = 2.6                                          # solid round the pins and sockets (0.8 mm round a socket)
THIN = 0.8                                            # A, E: walls, floor and lid (assumption: two lines of a 0.4 mm nozzle)
FIN_T = 1.2                                           # C, E: fin thickness (three lines)
PROP_AF = 6.0                                         # D: hexagonal props, across flats
C_SUP, C_LID, C_TRAY, C_POS, C_SACHET = "#E3A33B", "#C98A2A", "#5F8FB8", "#C9A54C", "#E8E4D8"
# PrusaSlicer 2.7.2 estimates (0.4 mm nozzle, 0.2 mm layers, 3 perimeters, 15 % gyroid, PETG, the v8 cassette profile),
# per part file (the profile of the v8 cassette estimates); refreshed by hand after a change. BASE_SLICED: the v2
# cassettes and lids on the same settings.
SLICED = {
    "9mm-luger_k1a_centre-cassette-lid.stl": ("0h06", 1.0),
    "9mm-luger_k1a_centre-cassette.stl": ("0h45", 4.7),
    "9mm-luger_k1a_end-cassette-lid.stl": ("0h05", 0.6),
    "9mm-luger_k1a_end-cassette.stl": ("0h36", 3.6),
    "9mm-luger_k1b_centre-frame.stl": ("0h24", 2.9),
    "9mm-luger_k1b_end-frame.stl": ("0h21", 2.4),
    "9mm-luger_k1c_centre-fin.stl": ("0h20", 2.3),
    "9mm-luger_k1c_end-fin.stl": ("0h16", 1.8),
    "9mm-luger_k1d_centre-props.stl": ("0h17", 2.0),
    "9mm-luger_k1d_end-prop.stl": ("0h09", 0.7),
    "9mm-luger_k1e_centre-cassette-lid.stl": ("0h06", 1.0),
    "9mm-luger_k1e_centre-cassette.stl": ("0h45", 4.7),
    "9mm-luger_k1e_end-fin.stl": ("0h16", 1.8),
}
BASE_SLICED = {"centre-cassette": ("0h57", 8.0), "centre-cassette-lid": ("0h09", 1.5), "end-cassette": ("0h44", 5.2), "end-cassette-lid": ("0h06", 0.9)}


def rect(x0, y0, x1, y1):
    return CrossSection.square((x1 - x0, y1 - y0)).translate((x0, y0))


def add(ms):
    ms = [m for m in ms if m is not None]
    return Manifold.batch_boolean(ms, OpType.Add) if ms else Manifold()


def along_x(cs, y0, y1):
    """A cross-section drawn in (x, z), extruded along y from y0 to y1."""
    return Manifold.extrude(cs, y1 - y0).rotate((90, 0, 0)).translate((0, y1, 0))


def hexagon_xz(af, x, z, rot=0.0):
    return GE.hexagon(af, x, z, rot)


def load(path):
    m = trimesh.load(path)
    return Manifold(Mesh(vert_properties=np.asarray(m.vertices, np.float32), tri_verts=np.asarray(m.faces, np.uint32)))


# ---------------------------------------------------------------- the layer they stand on
def layer():
    ci = json.loads((F.CI / "config.json").read_text())
    c = next(x for x in ci["versions"]["v8"]["calibers"] if x["id"] == CID)
    p = B.parts(c)                                    # band footprints, pin positions, the v8 cassettes
    return c, p


def top_pins(pts, G):
    return add([prism(circle(PIN_R, x, y), G - 0.01, G + PIN_H, top=("chamfer", 0.5)) for x, y in pts])


def sockets(pts):
    return add([ext(circle(SOCKET_R, x, y), -1, 2.6) for x, y in pts])


def tubes(pts, z0, z1):
    return add([ext(circle(TUBE_R, x, y), z0, z1) for x, y in pts])


# ---------------------------------------------------------------- A: light cassette
def light_cassette(fp, z0, G, pins, socket, label=None, bl=B.BL):
    """The v8 cassette with THIN walls, floor and lid; the end blocks are hollow, with a tube round each pin.
    Returns body, lid, silica solid, silica grams."""
    x0, x1, y0, y1 = fp
    cs = rrect(x1 - x0, y1 - y0, 2.0, x0, y0)
    zt = G - THIN                                     # lid plate from zt to G
    inner = cs.offset(-THIN, JoinType.Round)
    cross = rect(x0 + bl - THIN, y0 - 1, x0 + bl, y1 + 1) + rect(x1 - bl, y0 - 1, x1 - bl + THIN, y1 + 1)
    mid = rect(x0 + bl, y0 - 1, x1 - bl, y1 + 1)              # the silica part, between the cross walls
    body = prism(cs, z0, G, bottom=("chamfer", 0.4)) - ext(inner, z0 + THIN, G + 1)
    body -= ext(cs ^ mid, zt, G + 1)                          # the lid's place: walls of the silica part stop at zt
    body += ext(cs ^ cross, z0, G) + tubes(pins, z0, G)
    sl = GE._centred_slots(x0 + 4 + bl, x1 - 4 - bl, z0 + 3.0, zt - 2.5, 1.0, min(zt - z0 - 6.0, 14.0), 2.6)
    body -= GE._wall_cut(sl, y0) + GE._wall_cut(sl, y1)
    if socket:
        body -= sockets(pins)
    body += top_pins(pins, G)
    cav = inner ^ rect(x0 + bl, y0 - 1, x1 - bl, y1 + 1)
    lid_cs = cs ^ rect(x0 + bl + 0.2, y0 - 1, x1 - bl - 0.2, y1 + 1)
    lip = cav.offset(-0.25, JoinType.Round) - cav.offset(-0.25 - THIN, JoinType.Round)
    lid = prism(lid_cs, zt, G, top=("chamfer", 0.3)) + ext(lip, zt - 1.6, zt + 0.01)
    vents = cav.offset(-0.25 - THIN - 0.4, JoinType.Round)
    if label:
        t = text2d(label, min(6.0, (y1 - y0) - 8), max_w=30)
        lid -= ext(t.translate(((x0 + x1) / 2, (y0 + y1) / 2)), G - 0.6, G + 1)
        keep = rrect(34, y1 - y0, 2, (x0 + x1) / 2 - 17, y0)
        lid -= ext(GE._grid_slots(vents - keep, 1.0, 6.0, 2.6, 8.0), zt - 3, G + 1)
    else:
        lid -= ext(GE._grid_slots(vents, 6.0, 1.0, 8.0, 2.6), zt - 3, G + 1)
    z_cav = z0 + THIN
    fill_top = min(z_cav + (zt - z_cav) * FILL, zt - 2.3)
    gel = ext(cav.offset(-0.2, JoinType.Round), z_cav + 0.2, fill_top)
    return body, lid, gel, round(gel.volume() / 1000 * SILICA, 1)


# ---------------------------------------------------------------- B: sachet frame
def sachet_frame(fp, z0, G, pins, socket, wall=1.0, rail=2.0, bar=1.6, win=9.0):
    """An open frame: a wall ring with big windows, no floor, no lid; tubes at the pins. Returns frame, room (the box a
    sachet must fit in: x, y, z mm)."""
    x0, x1, y0, y1 = fp
    cs = rrect(x1 - x0, y1 - y0, 2.0, x0, y0)
    inner = cs.offset(-wall, JoinType.Round)
    fr = ext(cs, z0, G) - ext(inner, z0 - 1, G + 1)
    fr = prism(cs, z0, G, bottom=("chamfer", 0.4)) - ext(inner, z0 - 1, G + 1)
    xa, xb = x0 + B.BL, x1 - B.BL                       # windows between the tubes
    n = max(1, int((xb - xa + bar) // (win + bar)))
    w = (xb - xa - (n - 1) * bar) / n
    wins = union([rect(xa + i * (w + bar), z0 + rail, xa + i * (w + bar) + w, G - rail) for i in range(n)])
    fr -= GE._wall_cut(wins, y0) + GE._wall_cut(wins, y1)
    fr += tubes(pins, z0, G)
    if socket:
        fr -= sockets(pins)
    fr += top_pins(pins, G)
    px = sorted(x for x, _ in pins)
    room = (round(px[1] - px[0] - 2 * TUBE_R, 1), round(y1 - y0 - 2 * wall, 1), round(G - z0, 1))
    return fr, room


# ---------------------------------------------------------------- C: hex fin
def hex_fin(fp, z0, G, pins, socket, foot=None):
    """A FIN_T upright plate along the band, through the pins, with hexagonal windows; a tube at each pin."""
    x0, x1, y0, y1 = fp
    yc = (y0 + y1) / 2
    px = sorted(x for x, _ in pins)
    plate = rect(px[0], z0, px[1], G)
    af, web, rail = 9.0, 1.6, 2.0
    h = G - z0 - 2 * rail                              # window rows: one row of hexagons (vertices up and down)
    af = min(af, h * 3 ** 0.5 / 2)
    pitch = af + web
    xa, xb = px[0] + TUBE_R + web, px[1] - TUBE_R - web
    n = int((xb - xa - af) // pitch) + 1
    xs = [(xa + xb) / 2 + (i - (n - 1) / 2) * pitch for i in range(n)]
    zc = (z0 + G) / 2
    wins = union([hexagon_xz(af, x, zc, 30.0) for x in xs])   # vertices up and down: no flat bridge
    fin = along_x(plate - wins, yc - FIN_T / 2, yc + FIN_T / 2)
    fin += tubes(pins, z0, G)
    if foot is not None:
        fin += foot
    if socket:
        fin -= sockets(pins)
    return fin + top_pins(pins, G)


def pocket_ring(fp, z0, w=1.2):
    """C, D, E centre: a ring that sits in the tray's 0.8 mm pocket and locates the piece."""
    x0, x1, y0, y1 = fp
    cs = rrect(x1 - x0, y1 - y0, 2.0, x0, y0)
    return ext(cs - cs.offset(-w, JoinType.Round), z0, 0.0)


# ---------------------------------------------------------------- D: pin props
def prop(x, y, z0, G, socket):
    m = ext(GE.hexagon(PROP_AF, x, y, 0.0), z0, G)
    if socket:
        m -= sockets([(x, y)])
    return m + top_pins([(x, y)], G)


def centre_props(fp, z0, G, pins):
    x0, x1, y0, y1 = fp
    yc = (y0 + y1) / 2
    cs = rrect(x1 - x0, y1 - y0, 2.0, x0, y0)
    feet = cs ^ (rect(x0, y0, x0 + 7.0, y1) + rect(x1 - 7.0, y0, x1, y1) + rect(x0, yc - 0.8, x1, yc + 0.8))
    m = ext(feet, z0, 0.0) + ext(rect(x0 + 3, yc - 0.8, x1 - 3, yc + 0.8), z0, 1.6)   # a rail ties the two columns
    return m + add([prop(x, y, -0.01, G, False) for x, y in pins])   # columns start on the deck: they overhang the pocket


CONCEPTS = [
    dict(key="a", folder="a-light-cassettes", code="K1-A", name="Light cassettes",
         summary="The same three cassettes and lids with 0.8 mm walls, floor and lid instead of 1.2 mm, and hollow end blocks "
                 "with a tube round each pin. Same silica, same use."),
    dict(key="b", folder="b-sachet-frames", code="K1-B", name="Sachet frames",
         summary="Open frames with no floor and no lid, mostly windows: a silica gel sachet goes in each instead of loose "
                 "beads, and the tray above closes the top. No lids to print, no beads to spill."),
    dict(key="c", folder="c-hex-fins", code="K1-C", name="Hex fins",
         summary="No silica. One 1.2 mm upright fin per band, with hexagonal windows, and a tube at each pin: the end fins "
                 "stand on the tray's end-band pins, the centre fin on a ring in the pocket."),
    dict(key="d", folder="d-pin-props", code="K1-D", name="Pin props",
         summary="No silica. A hexagonal column on each of the four end-band pins, and one centre piece: two columns on a "
                 "foot that sits in the pocket. The least plastic, the most loose parts."),
    dict(key="e", folder="e-centre-cassette-end-fins", code="K1-E", name="Centre cassette, end fins",
         summary="A's light centre cassette (most of the silica, and the caliber label) and C's fins at the ends."),
]


def supports(k, p, G):
    """The parts of one layer in assembled coordinates (z = 0 on the deck of the tray below): list of
    (name, file key, manifold, role, copies at [(dx, dy)]), the silica solid and grams, and notes."""
    end, cen = p["bd"]["end"], p["bd"]["centre"]
    pe, pc = p["pins_end"] if "pins_end" in p else p["tray_pins"][:2], p["pins_cen"]
    zc = -B.POCKET_D
    back = (0.0, L - end[2] - end[3])                          # the back end band: the front one moved along y
    out, gel, sil, note = [], [], 0.0, {}
    if k in "ae":
        cb, cl, cg, cs = light_cassette(cen, zc, G, pc, False, label=p["cal"]["label"])
        out += [("Centre cassette", "centre-cassette", cb, "support", [(0, 0)]),
                ("Centre cassette lid", "centre-cassette-lid", cl, "lid", [(0, 0)])]
        gel.append(cg)
        sil += cs
    if k == "a":
        eb, el, eg, es = light_cassette(end, 0.0, G, pe, True)
        out += [("End cassette (print 2)", "end-cassette", eb, "support", [(0, 0), back]),
                ("End cassette lid (print 2)", "end-cassette-lid", el, "lid", [(0, 0), back])]
        gel += [eg, eg.translate((back[0], back[1], 0))]
        sil += 2 * es
    if k == "b":
        cf, cr = sachet_frame(cen, zc, G, pc, False)
        ef, er = sachet_frame(end, 0.0, G, pe, True)
        out += [("Centre frame", "centre-frame", cf, "support", [(0, 0)]),
                ("End frame (print 2)", "end-frame", ef, "support", [(0, 0), back])]
        note["sachet_room_mm"] = {"centre": cr, "end": er}
        for (x0, x1, y0, y1), r, z0 in ((cen, cr, zc), (end, er, 0.0)):        # stand-in sachets for the views
            xm, ym = (x0 + x1) / 2, (y0 + y1) / 2
            s = ext(rrect(r[0] - 1.0, r[1] - 1.0, 1.5, xm - (r[0] - 1.0) / 2, ym - (r[1] - 1.0) / 2), z0 + 0.5, z0 + r[2] - 3.0)
            gel += [s] if z0 < 0 else [s, s.translate((back[0], back[1], 0))]
    if k in "ce":
        ef = hex_fin(end, 0.0, G, pe, True)
        out += [("End fin (print 2)", "end-fin", ef, "support", [(0, 0), back])]
    if k == "c":
        cf = hex_fin(cen, zc, G, pc, False, foot=pocket_ring(cen, zc))
        out += [("Centre fin", "centre-fin", cf, "support", [(0, 0)])]
    if k == "d":
        out += [("End prop (print 4)", "end-prop", prop(pe[0][0], pe[0][1], 0.0, G, True), "support",
                 [(0, 0), (pe[1][0] - pe[0][0], 0), back, (pe[1][0] - pe[0][0] + back[0], back[1])]),
                ("Centre props", "centre-props", centre_props(cen, zc, G, pc), "support", [(0, 0)])]
    return out, add(gel) if gel else None, round(sil, 1), note


# ---------------------------------------------------------------- checks
def check(k, parts, tray, rounds, H, P, G, pins_all):
    """Two layers: no part may overlap a tray, the rounds or another part; every support reaches the tray above."""
    placed = []
    for nm, _, m, role, at in parts:
        for i, (dx, dy) in enumerate(at):
            placed.append((f"{nm}#{i}", m.translate((dx, dy, H))))
    solids = [("tray0", tray), ("tray1", tray.translate((0, 0, P))), ("rounds0", rounds), ("rounds1", rounds.translate((0, 0, P)))] + placed
    clashes = []
    for i in range(len(solids)):
        for j in range(i + 1, len(solids)):
            if solids[i][0].startswith("rounds") and solids[j][0].startswith("rounds"):
                continue
            v = (solids[i][1] ^ solids[j][1]).volume()
            if v > 0.05:
                clashes.append((solids[i][0], solids[j][0], round(v, 2)))
    assert not clashes, (k, clashes)
    pins = add([ext(circle(PIN_R + 0.01, x, y), P - 0.5, P + PIN_H + 0.5) for x, y in pins_all])
    bearing = 0.0
    for nm, _, m, role, at in parts:
        assert len(m.decompose()) == 1, (k, nm, len(m.decompose()))
        top = (m.translate((0, 0, H)) - pins) ^ ext(rect(-50, -50, 300, 300), P - 0.05, P + 0.05)
        bearing += top.volume() / 0.1 * len(at)
    return round(bearing)


V2_COUNT = {"centre-cassette": 1, "centre-cassette-lid": 1, "end-cassette": 2, "end-cassette-lid": 2}


def tsum(pairs):
    m = 0
    for t, n in pairs:
        h, mm = t.split("h")
        m += n * (int(h) * 60 + int(mm))
    return f"{m // 60}h{m % 60:02d}"


def item(f, nm, col, at=(0, 0, 0), role="part", flip_it=False, **kw):
    it = {"file": f, "name": nm, "color": col, "at": [round(v, 2) for v in at], "role": role}
    if flip_it:
        it["flip"] = True
    it.update(kw)
    return it


def S_(caption, set_=None, duration=1.2, hold=1.2):
    return {"caption": caption, "set": set_ or {}, "duration": duration, "hold": hold}


USE = {"a": "As today: fill the cassettes about 85 % with silica beads, close the lids, set them on the tray (the end ones "
            "on the end-band pins, the centre one in its pocket), then set the next tray on their pins.",
       "b": "Put a silica gel sachet in each frame, set the frames on the tray (the end ones on the end-band pins, the "
            "centre one in its pocket), then set the next tray on their pins: it closes the frames.",
       "c": "Set the end fins on the end-band pins and the centre fin in its pocket, then set the next tray on their pins.",
       "d": "Set a prop on each of the four end-band pins and the centre piece in its pocket, then lower the next tray "
            "onto the six pins.",
       "e": "Fill the centre cassette about 85 % with silica beads and close its lid; set it in its pocket and the end fins "
            "on the end-band pins, then set the next tray on their pins."}


def model_json(m, stem, files, rep, base, H, G, zpad, gz, cal):
    k = m["key"]
    tray = [item(UP + f"{CID}_insert.stl", "Tray (foam inserts v2)", C_TRAY, role="tray"),
            item(UP + f"{CID}_foam-pad-front.stl", "Foam pad", F.C_FOAM2, (0, 0, zpad), "tray"),
            item(UP + f"{CID}_foam-pad-back.stl", "Foam pad", F.C_FOAM2, (0, 0, zpad), "tray")]
    rounds = item(f"../../_shared/{CID}_rounds.stl", "Rounds (stand-ins)", C_POS, (0, 0, cal["floor"]), "rounds")
    sup = []
    for key, f in files.items():
        col = C_LID if f["role"] == "lid" else C_SUP
        for i, (dx, dy) in enumerate(f["at"]):
            sup.append(item(f["file"], f["name"], col, (dx, dy, H + f["z"]), "support", f["role"] == "lid"))
    gel = [item(f"_assembly/{stem}_silica.stl", "Silica sachets (stand-ins)" if k == "b" else "Silica gel (stand-in)",
                C_SACHET if k == "b" else "#D9DEE3", (0, 0, H + gz), "silica")] if gz is not None else []
    P = H + G
    above = [dict(it, at=[it["at"][0], it["at"][1], round(it["at"][2] + P, 2)]) for it in tray[:1]]
    layout = []
    for key, f in files.items():                                  # the parts as printed; lids beside their cassettes
        layout.append(item(f["file"], f["name"], C_LID if f["role"] == "lid" else C_SUP, (70.0 if f["role"] == "lid" else 0.0, 0, 0), "support"))
    views = {
        "layer": {"name": "One layer", "description": "The foam inserts v2 tray with its pads, stand-in rounds and these supports.",
                  "items": tray + [rounds] + sup + gel},
        "stack": {"name": "Two layers", "description": "The next tray sits on the supports' six pins, as on the v2 cassettes.",
                  "items": tray + [rounds] + sup + gel + above + [dict(rounds, at=[0, 0, round(cal["floor"] + P, 2)])]},
        "print": {"name": "Parts as printed", "description": "Each support file in its print pose" +
                  (" (lids plate-down)." if k in "ae" else ", standing as it is used."), "items": layout},
    }
    lift = 30.0
    items = [dict(it, id=f"t{i}") for i, it in enumerate(tray + [rounds])]
    for i, it in enumerate(sup):
        items.append(dict(it, id=f"s{i}", group=["lids" if it.get("flip") else "sup"], alpha=0,
                          at=[it["at"][0], it["at"][1], round(it["at"][2] + lift, 2)]))
    for i, it in enumerate(gel):
        items.append(dict(it, id=f"g{i}", group=["gel"], alpha=0, at=[it["at"][0], it["at"][1], round(it["at"][2] + lift, 2)]))
    items.append(dict(above[0], id="above", group=["above"], alpha=0, at=[0, 0, round(P + 40, 2)]))
    drop = {"alpha": 1, "move": [0, 0, -lift]}
    what = {"a": "the three light cassettes", "b": "the three frames", "c": "the three fins", "d": "the four props and the centre piece",
            "e": "the light centre cassette and the two end fins"}[k]
    steps = [S_("A filled tray (foam inserts v2).", {}, 0.4, 1.4)]
    if k == "b":
        steps.append(S_(f"The frames go on: the end ones over the end-band pins, the centre one into its pocket.", {"sup": drop}, 1.2, 0.8))
        steps.append(S_("A silica gel sachet drops into each frame (stand-ins shown; fit any sachet up to "
                        f"{rep['sachet_room_mm']['end'][0]:g} × {rep['sachet_room_mm']['end'][1]:g} mm at the ends).", {"gel": drop}, 1.0, 1.6))
    else:
        steps.append(S_(f"{what[0].upper() + what[1:]} go on: the end ones over the end-band pins, the centre one into its pocket.",
                        {"sup": drop, "gel": drop}, 1.2, 1.0))
    if k in "ae":
        steps.append(S_("The lids close the silica.", {"lids": drop}, 0.8, 0.8))
    steps += [S_(f"The next tray comes down onto the six Ø{2 * PIN_R:g} pins…", {"above": {"alpha": 1, "move": [0, 0, -30]}}, 1.4, 0.4),
              S_(f"…and rests on them, {G:g} mm above the tray below: {rep['petg_g_per_layer']} g of PETG a layer instead of "
                 f"{base['petg_g']} g.", {"above": {"alpha": 1, "move": [0, 0, -10]}}, 0.8, 2.6)]
    anims = {"stack": {"name": "Stacking", "description": "How the supports go on and carry the next tray.", "items": items, "steps": steps}}

    sl = {key: SLICED.get(f["file"]) for key, f in files.items()}
    have = all(sl.values())
    pr = []
    for key, f in files.items():
        n = len(f["at"])
        pr.append(f"{f['name'].split(' (')[0].lower()} " + (f"{sl[key][0]}, {sl[key][1]} g" if have else f"{f['g']} g (CAD)") + (f" × {n}" if n > 1 else ""))
    tot = (f"about {tsum([(sl[key][0], len(f['at'])) for key, f in files.items()])}, "
           f"{round(sum(sl[key][1] * len(f['at']) for key, f in files.items()), 1)} g PETG a layer (slicer estimates; v2 cassettes and lids: "
           f"{tsum([(BASE_SLICED[n][0], c) for n, c in V2_COUNT.items()])}, {round(sum(BASE_SLICED[n][1] * c for n, c in V2_COUNT.items()), 1)} g)" if have else
           f"{rep['petg_g_per_layer']} g PETG a layer (CAD volume)")
    specs = {
        "Print": tot + ": " + "; ".join(pr),
        "Plastic": f"{rep['petg_g_per_layer']} g PETG a layer (CAD), {rep['saves_pct']} % less than the v2 cassettes' {base['petg_g']} g",
        "Silica": (f"{rep['silica_g_per_layer']} g of beads a layer (v2: {base['silica_g']} g)" if rep["silica_g_per_layer"] else
                   ("one sachet per frame: room for " + ", ".join(f"{a:g} × {b:g} × {c:g} mm ({w})" for w, (a, b, c) in rep["sachet_room_mm"].items()))
                   if k == "b" else "none: these only carry the tray above"),
        "Carries the tray above on": f"{rep['bearing_mm2']} mm² (v2 cassettes and lids: {base['bearing_mm2']} mm²), located by the same six pins",
        "Parts a layer": f"{rep['parts_per_layer']} (v2: 6, three cassettes and three lids)",
        "Use": USE[k],
    }
    parts = [{"file": f["file"], "name": f["name"], "color": C_LID if f["role"] == "lid" else C_SUP} for f in files.values()]
    return {"code": m["code"], "name": m["name"], "status": "chosen" if m["code"] == "K1-C" else "concept", "summary": m["summary"], "specs": specs, "caliber": CID,
            "parts": parts, "views": views, "animations": anims,
            "roles": {"support": "Supports (PETG)", "tray": "Tray and foam pads", "rounds": "Rounds (stand-ins)", "silica": "Silica"}}


def main():
    c, p = layer()
    cal, H, P = p["cal"], p["cal"]["H"], p["cal"]["layer_pitch"]
    G = round(P - H, 2)
    p["pins_end"] = p["tray_pins"][:2]
    tray = load(TRAY / f"{CID}_insert.stl")
    rounds = F.stand_in_rounds(cal, p["d"].holes, cal["floor"])
    pins_all = p["tray_pins"] + p["pins_cen"]
    v2 = next(x for x in json.loads((F.PROD / "config.json").read_text())["versions"]["v2"]["calibers"] if x["id"] == CID)
    base = dict(petg_g=v2["mass_g"]["cassettes_per_layer"], silica_g=v2["cassettes"]["silica_g_per_layer"])
    # the v2 cassettes' bearing area, for comparison
    eb, el, _ = p["end"]
    cb, cl, _ = p["centre"]
    v2parts = [("c", "", cb, "support", [(0, 0)]), ("e", "", eb, "support", [(0, 0), (0, L - 12.4)]),
               ("cl", "", cl, "lid", [(0, 0)]), ("el", "", el, "lid", [(0, 0), (0, L - 12.4)])]
    base["bearing_mm2"] = check("v2", v2parts, tray, rounds, H, P, G, pins_all)

    for f in OUT.rglob("*.stl") if OUT.exists() else []:      # renders, README and prototype.json stay
        f.unlink()
    shared = OUT / "_shared"
    F.save(rounds, shared / f"{CID}_rounds.stl")
    report = {"v2 cassettes": base}
    zpad = round(H - F.RECESS, 2)
    for m in CONCEPTS:
        k = m["key"]
        parts, gel, sil, note = supports(k, p, G)
        bearing = check(k, parts, tray, rounds, H, P, G, pins_all)
        folder = OUT / CID / m["folder"]
        stem = f"{CID}_{IT}{k}"
        g_layer, files, n_parts = 0.0, {}, 0
        rows = []
        for nm, key, part, role, at in parts:
            fn = f"{stem}_{key}.stl"
            z = F.save(part, folder / fn, flip_it=(role == "lid"))
            g = grams(part, PETG)
            g_layer += g * len(at)
            n_parts += len(at)
            files[key] = dict(file=fn, name=nm, z=z, at=at, role=role, g=g)
            b = part.bounding_box()
            rows.append([nm, g, [round(b[3] - b[0], 1), round(b[4] - b[1], 1), round(b[5] - b[2], 1)]])
        rep = dict(petg_g_per_layer=round(g_layer, 1), saves_g=round(base["petg_g"] - g_layer, 1),
                   saves_pct=round(100 * (1 - g_layer / base["petg_g"])), parts_per_layer=n_parts,
                   silica_g_per_layer=sil, bearing_mm2=bearing, parts=rows, **note)
        report[m["code"]] = rep
        print(m["code"], json.dumps(rep), flush=True)
        gz = F.save(gel, folder / "_assembly" / f"{stem}_silica.stl") if gel is not None else None
        meta = model_json(m, stem, files, rep, base, H, G, zpad, gz, cal)
        thumb = folder / "renders" / f"{stem}_thumb.jpg"
        if thumb.exists():
            meta["thumbnail"] = f"renders/{thumb.name}"
        (folder / "model.json").write_text(json.dumps(meta, indent=1, ensure_ascii=False) + "\n")
    (OUT / "checks.json").write_text(json.dumps(report, indent=1, ensure_ascii=False) + "\n")
    subprocess.run([sys.executable, str(F.PROD.parent.parent / "tools" / "viewer_meshes.py")], check=True)
    return report


if __name__ == "__main__":
    main()
