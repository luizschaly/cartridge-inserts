"""Prototype S1: the foam v1 9mm tray split in half, one half model printed twice, five ways to join the halves.

    cd products/foam-cartridge-inserts
    python3 generator/build_s1.py

The two halves are the same part: the second copy is turned 180 degrees about the vertical axis, so every joint
feature on one half meets its socket on the other. A half is about 85 x 134 mm and fits a 180 x 180 mm bed.

How a half is made: the v1 tray T (with solid material in the joint band) is cut along y = 125. In each height band
("slab") the front half owns a plan region: everything in front of the joint, plus its joint features, less the room
the other copy's features need. Both copies shrink by half the clearance, so every sliding face has CLR between
them. Snap bumps and press-fit rings are designed interference, reported by the checks.

Writes prototype/s1/9mm-luger/<model>/ (half STL, rotated copy for the views, joint test coupon, model.json) and
prototype/s1/_shared/ (stand-in rounds), then refreshes the viewer's small copies.
"""
import json
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import common as F                                                 # noqa: E402
from common import B, CrossSection, JoinType, Manifold, OpType, circle, ext, union  # noqa: E402
from geometry import PLA, W, grams                                 # noqa: E402

IT, CID = "s1", "9mm-luger"
OUT = F.PROD / "prototype" / IT
Y0 = 125.0                        # the joint line, half way along the 250 mm tray
CLR = 0.15                        # clearance between sliding faces (assumption for a 0.4 mm nozzle; test with the coupon)
LOCK_Z = 7.0                      # latches, hooks and pegs live under this height, so the other half roofs them over
# PrusaSlicer 2.7.2 estimates (0.4 mm nozzle, 0.2 mm layers, 3 perimeters, 15 % gyroid, PLA, MK3S-class speeds), one
# half and one coupon; refreshed by hand after a change. The v1 one-piece tray: 11h56, 95.8 g on the same settings.
SLICED = {"a": ("6h14", 50.7, "57 min", 8.5), "b": ("6h03", 49.7, "44 min", 7.4), "c": ("6h07", 50.4, "46 min", 8.1),
          "d": ("5h58", 49.2, "38 min", 6.9), "e": ("6h03", 49.7, "45 min", 7.5)}
C_A, C_B, C_POS = "#7E8A94", "#5F8FB8", "#C9A54C"
HALF = CrossSection.square((140, 160)).translate((-30, Y0 - 160))   # plan: everything in front of the joint


def union3(ms):
    return Manifold.batch_boolean(ms, OpType.Add)


def rect(x0, y0, x1, y1):
    return CrossSection.square((x1 - x0, y1 - y0)).translate((x0, y0))


def poly(pts):
    a = sum(x0 * y1 - x1 * y0 for (x0, y0), (x1, y1) in zip(pts, pts[1:] + pts[:1]))
    return CrossSection([pts if a > 0 else pts[::-1]])


def rot2(cs):
    return cs.rotate(180).translate((W, 2 * Y0))


def rot3(m):
    return m.rotate((0, 0, 180)).translate((W, 2 * Y0, 0))


def mirror_x(pts, xc):
    return [(2 * xc - x, y) for x, y in pts]


# ---------------------------------------------------------------- the five joints
# Each returns slabs [(z0, z1, plan region the front half owns)], extras [(z0, z1, region added after the clearance
# cut: press-fit interference)] and voids [(z0, z1, region left empty: slits)]. Coordinates: the front half, joint at Y0.

def joint_a():
    """Jigsaw knobs: round heads on necks, drop the second half on from above. A slit in each head makes the press fit."""
    heads, males, voids, extras = [], [], [], []
    for xc in (22.0, 36.0):
        knob = rect(xc - 2.2, Y0 - 1, xc + 2.2, Y0 + 3.2) + circle(3.3, xc, Y0 + 5.0, 64)
        males.append(knob)
        extras.append(circle(3.3 + CLR / 2 + 0.10, xc, Y0 + 5.0, 64))   # 0.10 mm interference round the head
        voids.append(rect(xc - 0.4, Y0 + 1.6, xc + 0.4, Y0 + 9))        # 0.8 mm slit lets the head squeeze
        heads.append(xc)
    m = union(males)
    own = (HALF - rot2(m)) + m - union(voids)
    return [(-1, 30, own)], [(-1, 30, union(extras))], [(-1, 30, union(voids))]


def joint_b():
    """Latch arms: a 1.6 mm cantilever with a hook, pushed in from the side; it clicks behind a shoulder in the other
    half. The hook pocket is open underneath, so a small screwdriver pushes the hook back to separate the halves."""
    sock, arms, relief = [], [], []
    for a in (21.0, 35.0):
        tip = Y0 + 8.0
        beam = rect(a, Y0 - 5, a + 1.6, tip)
        hook = poly([(a + 1.5, tip - 3), (a + 2.3, tip - 3), (a + 2.3, tip - 1.6), (a + 1.5, tip)])
        arms.append(beam + hook)
        sock.append(rect(a - 1.2, Y0 - 0.5, a + 1.6, tip + 0.3) + rect(a + 1.6, tip - 3, a + 2.3, tip + 0.3))
        relief.append(rect(a - 1.2, Y0 - 5, a, Y0) + rect(a + 1.6, Y0 - 5, a + 2.1, Y0))
    s, arm, rel = union(sock), union(arms), union(relief)
    low = ((HALF - rel) - rot2(s + arm)) + arm
    return [(-1, LOCK_Z, low), (LOCK_Z, 30, HALF)], [], []


def joint_c():
    """Detent fingers: a box joint of 5 mm fingers, 12 mm deep. A 1 x 2 mm rib on some finger sides runs in a groove
    (stops the halves lifting apart); a 0.3 mm bump near each finger root clicks over the other finger's tip."""
    D = 6.0
    cells = [42.5 + 5 * i for i in (-4, -2, 0, 2)]                       # front fingers; the other copy fills the gaps
    fing = union([rect(x0, Y0 - 1, x0 + 5, Y0 + D) for x0 in cells])
    ribs = union([rect(27.5, Y0 - D, 28.5, Y0 + D), rect(31.5, Y0 - D, 32.5, Y0 + D), rect(37.5, Y0 - D, 38.5, Y0 + D)])
    yb = Y0 - D + 1.2
    bumps = union([circle(0.6, 27.5 - 0.3, yb, 32), circle(0.6, 32.5 + 0.3, yb, 32), circle(0.6, 37.5 - 0.3, yb, 32)])
    base = (HALF - rot2(fing)) + fing
    plain = (base + bumps) - rot2(bumps)
    ribbed = (base + bumps + ribs) - rot2(bumps + ribs)
    return [(-1, 6.0, plain), (6.0, 8.0, ribbed), (8.0, 30, plain)], [], []


def joint_d():
    """Slide-lock hooks: push the halves together 13 mm out of line, then slide them into line. Each hook runs in a
    tunnel under the other half and ends under a tongue; a bump under the hook arm clicks into place at the end."""
    dx = 13.0
    stem, arm = rect(32, Y0 - 1, 36, Y0 + 6), rect(36, Y0 + 3, 48, Y0 + 6)
    bump = circle(0.6, 45.5, Y0 + 3 - 0.3, 32)
    hook = stem + arm + bump
    sweep = rect(32 - dx, Y0 - 0.5, 36, Y0 + 6) + rect(36 - dx, Y0 + 3, 48, Y0 + 6) + bump
    low = (HALF - rot2(sweep)) + hook
    return [(-1, LOCK_Z, low), (LOCK_Z, 30, HALF)], [], []


def joint_e():
    """Arrow pegs: split pegs with barbs, pushed in from the side. The two prongs squeeze together through the socket
    and spring out behind its shoulder. Meant to stay together."""
    pegs, socks, voids = [], [], []
    for xc in (23.0, 37.0):
        half = [(xc, Y0 - 1), (xc + 2.1, Y0 - 1), (xc + 2.1, Y0 + 5.4), (xc + 2.5, Y0 + 5.4), (xc + 2.5, Y0 + 6.6),
                (xc + 1.4, Y0 + 8.6), (xc, Y0 + 8.6)]
        pegs.append(poly(half + mirror_x(half, xc)[::-1][1:-1]))
        socks.append(rect(xc - 2.1, Y0 - 0.5, xc + 2.1, Y0 + 8.6) + rect(xc - 2.5, Y0 + 5.4, xc + 2.5, Y0 + 8.6))
        voids.append(rect(xc - 0.5, Y0 - 3, xc + 0.5, Y0 + 9) + rect(xc - 2.6, Y0 - 3, xc - 2.1, Y0) + rect(xc + 2.1, Y0 - 3, xc + 2.6, Y0))
    peg, sock, void = union(pegs), union(socks), union(voids)
    low = ((HALF - void) - rot2(sock + peg)) + (peg - void)
    return [(-1, LOCK_Z, low), (LOCK_Z, 30, HALF)], [], [(-1, LOCK_Z, void)]


CONCEPTS = [
    dict(key="a", folder="a-jigsaw-knobs", code="S1-A", name="Jigsaw knobs", fn=joint_a, motion="down",
         assembly="Lay one half on the table, lower the other onto it from above.",
         locks="sideways and apart by the knobs; lifting apart is held by the press fit only",
         summary="Two round knobs per half, like a jigsaw puzzle, full height. Lower the second half onto the first; a "
                 "slit in each knob head lets it squeeze into its socket (0.10 mm press fit). The simplest shape; the "
                 "halves can be pulled up apart again, so this relies on the box and the layer above to keep it closed."),
    dict(key="b", folder="b-latch-arms", code="S1-B", name="Latch arms", fn=joint_b, motion="push",
         assembly="Put the halves end to end on the table and push them together until both latches click.",
         locks="in every direction: the hooks hold it together, the other half roofs the arms over",
         summary="Two flexible arms per half (1.6 mm thick, 13 mm free length) with hooks that click behind a shoulder "
                 "in the other half. The hook pockets are open underneath: push each hook in with a small screwdriver "
                 "to take the tray apart again. Arms sit in the bottom 7 mm, so the other half covers them."),
    dict(key="c", folder="c-detent-fingers", code="S1-C", name="Detent fingers", fn=joint_c, motion="push",
         assembly="Put the halves end to end and push the fingers into each other until the bumps click.",
         locks="sideways and up/down by the fingers and ribs; apart by small detent bumps only",
         summary="A box joint of eight 5 mm fingers, 12 mm deep. Ribs on three finger sides run in grooves, so the "
                 "halves can't lift apart; 0.3 mm bumps at the finger roots click over the other fingers' tips. Most "
                 "glue-like contact area, no thin flexing parts."),
    dict(key="d", folder="d-slide-lock", code="S1-D", name="Slide-lock hooks", fn=joint_d, motion="slide",
         assembly="Put the halves end to end 13 mm out of line, push them together, then slide them into line until the bump clicks.",
         locks="in every direction once slid home; the click bump stops it sliding back",
         summary="One L-shaped hook per half, in the bottom 7 mm. Push the halves together offset by 13 mm, then slide "
                 "them into line: each hook runs into a tunnel in the other half and ends under a tongue, and a 0.3 mm "
                 "bump under the hook clicks into a dip. Nothing flexes much, but the halves must be slid to assemble."),
    dict(key="e", folder="e-arrow-pegs", code="S1-E", name="Arrow pegs", fn=joint_e, motion="push",
         assembly="Put the halves end to end and push them together until both pegs snap.",
         locks="in every direction; meant to stay together (the barbs are hard to reach)",
         summary="Two split arrow pegs per half, in the bottom 7 mm. The prongs squeeze through a narrower throat and "
                 "spring out behind its shoulder, like a push-in rivet. Firmest hold of the five; taking it apart means "
                 "squeezing both prongs of each peg from underneath."),
]


# ---------------------------------------------------------------- build and check
def base_tray():
    ci = json.loads((F.CI / "config.json").read_text())
    c = next(x for x in ci["versions"]["v8"]["calibers"] if x["id"] == CID)
    p8 = B.parts(c)
    H = p8["cal"]["H"]
    regions = F.foam_regions(p8)
    band = rect(-2, Y0 - 8, W + 2, Y0 + 8)            # solid (no core pockets) 1.2 mm beyond this band

    def no_centre_label(d):
        d.extra = [d.extra[0]] + d.extra[2:]          # the caliber name in the centre pocket would be cut in half
    p = F.v8_parts(c, core_regions=[band], wrap=F.recess_wrap(union(regions), H, no_centre_label))
    return c, p, regions


def split(T, slabs, extras, voids):
    own = union3([ext(o.offset(-CLR / 2, JoinType.Miter), z0, z1) for z0, z1, o in slabs])
    half = T ^ own
    # vertical clearance where the other half's region changes from one slab to the next
    half -= union3([ext(rot2(o).offset(CLR / 2, JoinType.Miter), z0 - CLR / 2, z1 + CLR / 2) for z0, z1, o in slabs])
    if extras:
        half += T ^ union3([ext(o, z0, z1) for z0, z1, o in extras])
    if voids:
        half -= union3([ext(v, z0, z1) for z0, z1, v in voids])
    return half


def interference(front, back):
    return round((front ^ back).volume(), 2)


def build(meta, c, p, T, pads_ok):
    slabs, extras, voids = meta["fn"]()
    front = split(T, slabs, extras, voids)
    back = rot3(front)
    both = front + back
    parts = front.decompose()
    assert len(parts) == 1, (meta["code"], [round(x.volume(), 1) for x in parts])
    b = front.bounding_box()
    assert b[3] - b[0] <= 180 and b[4] - b[1] <= 180, b
    over = interference(front, back)
    band = ext(rect(-5, Y0 - 12, W + 5, Y0 + 12), -1, 30)
    lost = round(((T - both) ^ band).volume(), 1)           # joint band only: the two ends differ a little in T
    clashes, bosses_ok = B.check({**p, "tray": both})
    clashes = [x for x in clashes if "tray" in x[0] or "tray" in x[1]]
    assert not clashes and bosses_ok, (meta["code"], clashes)
    assert pads_ok(both), meta["code"]
    pins = union3([ext(circle(1.85, x, y), 0.01, 3.99) for x, y in p["tray_pins"] + p["pins_cen"]])
    assert (both ^ pins).volume() < 0.05, meta["code"]
    return front, back, dict(interference_mm3=over, gaps_in_joint_mm3=lost, size=[round(b[3] - b[0], 1), round(b[4] - b[1], 1)],
                             grams=grams(front, PLA))


def item(f, nm, col, at=(0, 0, 0), role="part", flip_it=False):
    it = {"file": f, "name": nm, "color": col, "at": [round(v, 2) for v in at], "role": role}
    if flip_it:
        it["flip"] = True
    return it


# ---------------------------------------------------------------- animations (model.json "animations", played by the viewer)
def animations(m, folder, stem, front, back, coupon, layer, extra, zpad, H, off):
    """Joining the halves (and the joint test pieces), then filling the tray. The joint area of each half is written
    as an overlay (_assembly/*_joint*.stl) that glows while it acts; joints in the bottom LOCK_Z mm show through the
    see-through halves."""
    band = ext(rect(-5, Y0 - 9.8, W + 5, Y0 + 9.8), -1, (LOCK_Z + 0.5) if m["key"] in "bde" else H + 1)
    F.save(front ^ band, folder / "_assembly" / f"{stem}_joint.stl")
    F.save(back ^ band, folder / "_assembly" / f"{stem}_joint-turned.stl")
    j1, j2 = f"_assembly/{stem}_joint.stl", f"_assembly/{stem}_joint-turned.stl"
    moves = {"down": [(0, 0, 22)], "push": [(0, 22, 0)], "slide": [(13, 22, 0), (13, 0, 0)]}[m["motion"]] + [(0, 0, 0)]
    if m["motion"] == "slide":
        caps = ["Push them together…", "…then slide them into line until the bump clicks."]
    else:
        caps = [m["assembly"]]

    def st(caption, set_=None, duration=1.2, hold=1.2):
        return {"caption": caption, "set": set_ or {}, "duration": duration, "hold": hold}

    def join_steps(first, second, what):
        out = [st(f"The first {what}.", {}, 0.4, 1.4),
               st(f"The second copy, turned 180°{', goes end to end with it, 13 mm out of line' if m['motion'] == 'slide' else ''}.",
                  {"second": {"alpha": 1}}, 1.0, 1.0)]
        ghost = {"first": {"alpha": 0.35}, "second": {"alpha": 0.35}, "joint": {"hl": 1}}
        for mv, cap in zip(moves[1:], caps):
            out.append(st(cap + (" The halves are shown see-through." if m["key"] in "bde" and mv == moves[-1] and len(caps) == 1 else ""),
                          {**ghost, "second": {"alpha": 0.35, "at": list(mv)}}, 1.6, 1.2))
        out.append(st(f"Joined: held {m['locks']}.", {"first": {"alpha": 1}, "second": {"alpha": 1}, "joint": {"hl": 1}}, 0.6, 2.4))
        return out

    def it(d, id_, group, **kw):
        return {**d, "id": id_, "group": group, **kw}

    lift = 30.0
    half, turned = layer[0], layer[1]
    items = [it(half, "half", ["first"]), it(turned, "turned", ["second"], at=list(moves[0]), alpha=0),
             {"id": "j1", "file": j1, "name": "Joint", "color": C_A, "at": [0, 0, 0], "group": ["first", "joint"], "overlay": True},
             {"id": "j2", "file": j2, "name": "Joint", "color": C_B, "at": list(moves[0]), "group": ["second", "joint"], "overlay": True}]
    fill = layer[2:] + extra
    for n, d in enumerate(fill):
        items.append(it(d, f"f{n}", [], at=[d["at"][0], d["at"][1], round(d["at"][2] + lift, 2)], alpha=0))
    drop = lambda pick: {f"f{n}": {"alpha": 1, "move": [0, 0, -lift]} for n, d in enumerate(fill) if pick(d)}
    steps = join_steps("half", "turned", "half")
    steps += [st("The two foam pads drop into their recesses.", drop(lambda d: "pad" in d["name"].lower()), 1.0, 0.8),
              st("The rounds go in, case head down.", drop(lambda d: d.get("role") == "rounds"), 1.2, 0.8),
              st("The silica gel cassettes drop into their pockets…", drop(lambda d: d.get("role") == "silica" and not d.get("flip")), 1.0, 0.6),
              st("…and their lids close them.", drop(lambda d: d.get("role") == "silica" and d.get("flip")), 1.0, 2.0)]
    anims = {"join": {"name": "Joining the halves", "description": m["assembly"], "items": items, "steps": steps}}

    citems = [{"id": "c1", "file": f"{stem}_joint-coupon.stl", "name": "Joint coupon", "color": C_A, "at": [0, 0, 0], "group": ["first"]},
              {"id": "c2", "file": f"_assembly/{stem}_joint-coupon-turned.stl", "name": "Second coupon, turned", "color": C_B,
               "at": list(moves[0]), "group": ["second"], "alpha": 0},
              {"id": "j1", "file": j1, "name": "Joint", "color": C_A, "at": [0, 0, 0], "group": ["first", "joint"], "overlay": True},
              {"id": "j2", "file": j2, "name": "Joint", "color": C_B, "at": list(moves[0]), "group": ["second", "joint"], "overlay": True}]
    csteps = join_steps("c1", "c2", "joint coupon")
    csteps[-1]["caption"] += " If it's too tight or too loose, change the clearance and reprint the coupons before the 6 h halves."
    anims["coupon"] = {"name": "Joint test", "description": "Join two coupons first to check the fit.", "items": citems, "steps": csteps}
    return anims


def main():
    c, p, regions = base_tray()
    cal, H = p["cal"], p["cal"]["H"]
    T = p["tray"]
    v1c = next(x for x in json.loads((F.PROD / "config.json").read_text())["versions"]["v1"]["calibers"] if x["id"] == CID)
    zpad = round(H - F.RECESS, 2)
    pads = [ext(r.offset(-F.PAD_CLR, JoinType.Round), zpad, zpad + F.SHEET_PAD) for r in regions]   # pads without their holes

    def pads_ok(tray):
        return sum((pd ^ tray).volume() for pd in pads) < 0.5

    for f in OUT.rglob("*.stl") if OUT.exists() else []:     # renders, README and prototype.json stay
        f.unlink()
    shared = OUT / "_shared"
    F.save(F.stand_in_rounds(cal, p["d"].holes, cal["floor"]), shared / f"{CID}_rounds.stl")
    up = "../../../../models/v1/" + CID + "/"
    report = {}
    for m in CONCEPTS:
        front, back, rep = build(m, c, p, T, pads_ok)
        folder = OUT / CID / m["folder"]
        stem = f"{CID}_{IT}{m['key']}"
        F.save(front, folder / f"{stem}_half.stl")
        F.save(back, folder / "_assembly" / f"{stem}_half-turned.stl")
        coupon = front ^ ext(rect(-5, Y0 - 9.8, W + 5, Y0 + 20), -1, H + 1)
        F.save(coupon, folder / f"{stem}_joint-coupon.stl")
        F.save(rot3(coupon), folder / "_assembly" / f"{stem}_joint-coupon-turned.stl")
        rep["coupon_g"] = grams(coupon, PLA)
        report[m["code"]] = rep
        print(m["code"], rep, flush=True)

        half, turned = f"{stem}_half.stl", f"_assembly/{stem}_half-turned.stl"
        layer = [item(half, "Half (print 2)", C_A), item(turned, "Second copy, turned 180°", C_B),
                 item(up + f"{CID}_foam-pad-front.stl", "Foam pad", F.C_FOAM2, (0, 0, zpad)),
                 item(up + f"{CID}_foam-pad-back.stl", "Foam pad", F.C_FOAM2, (0, 0, zpad))]
        extra = [item(f"../../_shared/{CID}_rounds.stl", "Rounds (stand-ins)", C_POS, (0, 0, cal["floor"]), "rounds")]
        for it in v1c["cassettes"]["items"]:
            extra.append(item(up + Path(it["file"]).name, it["name"], it["color"],
                              (it["at"][0], it["at"][1], it["at"][2] + H), "silica", it.get("flip", False)))
        off = {"down": (0, 0, 22), "push": (0, 22, 0), "slide": (13, 22, 0)}[m["motion"]]
        views = {
            "assembly": {"name": "Assembled", "description": "Both copies joined, with the foam pads, stand-in rounds and the v1 silica cassettes.",
                         "items": layer + extra},
            "exploded": {"name": "Before joining", "description": m["assembly"],
                         "items": [layer[0], {**layer[1], "at": list(off)}]},
            "coupon": {"name": "Joint test", "description": "Print two joint coupons first (under an hour each) to check the fit before the 6 h halves.",
                       "items": [item(f"{stem}_joint-coupon.stl", "Joint coupon (print 2)", C_A),
                                 item(f"_assembly/{stem}_joint-coupon-turned.stl", "Second coupon, turned", C_B, off)]},
        }
        anims = animations(m, folder, stem, front, back, coupon, layer, extra, zpad, H, off)
        sl = SLICED[m["key"]]
        meta = {
            "code": m["code"], "name": m["name"], "status": "chosen" if m["key"] == "d" else "concept", "summary": m["summary"],
            "specs": {
                "Print": f"the half twice: {rep['size'][0]} × {rep['size'][1]} mm, fits a 180 mm bed; "
                         f"about {sl[0]} and {sl[1]} g PLA each (slicer estimate; v1 in one piece: 11h56, 95.8 g)",
                "Assemble": m["assembly"],
                "Holds": m["locks"],
                "Fit": f"{CLR} mm clearance on sliding faces" + (f"; {rep['interference_mm3']} mm³ designed press fit"
                                                                    if rep["interference_mm3"] > 0.05 else ""),
                "Joint test": f"{stem}_joint-coupon.stl, print 2 (about {sl[2]}, {sl[3]} g each)",
                "Foam pads": "the v1 9mm pads, one per half",
            },
            "caliber": CID,
            "parts": [{"file": half, "name": "Half (print 2)", "color": C_A},
                      {"file": f"{stem}_joint-coupon.stl", "name": "Joint coupon (print 2)", "color": C_A}],
            "views": views,
            "animations": anims,
            "roles": {"part": "Printed halves and foam", "silica": "v1 silica cassettes", "rounds": "Rounds (stand-ins)"},
        }
        thumb = folder / "renders" / f"{stem}_thumb.jpg"
        if thumb.exists():
            meta["thumbnail"] = f"renders/{thumb.name}"
        (folder / "model.json").write_text(json.dumps(meta, indent=1, ensure_ascii=False) + "\n")
    report["v1 tray g"] = v1c["mass_g"]["insert"]
    return report


if __name__ == "__main__":
    rep = main()
    print(json.dumps(rep, indent=1))
    subprocess.run([sys.executable, str(F.PROD.parent.parent / "tools" / "viewer_meshes.py")], check=True)
