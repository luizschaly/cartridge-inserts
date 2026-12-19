"""Prototype C1: the cartridge slider, a 50-round 9mm box made of a sleeve and a drawer, five ways to build it.

    cd products/cartridge-slider
    python3 generator/build_c1.py

The drawer is a tray with our hexagonal holes (the cartridge inserts' 9mm hole: 1.0 mm over the rim, 45 % of the round
deep, flats facing the sides, round opening in the floor) in 10 staggered rows of 5, at the v8 9mm pitch. A front
plate closes the sleeve's open end and carries the caliber name. The sleeve has our chamfered edges, 0.8 mm flutes,
faceted finger notches and lettering.

Coordinates of the assembled box: x across, y along (the open end at y = 0, the closed end at y = LS), z up. The drawer's
front plate sits in front of y = 0. The sleeve prints standing on its closed end; its STL is stored in that pose and
model.json shows it laid down with "stand": true. The drawer prints flat, as assembled.

Concepts: A matchbox (open both ends, friction slide), B click drawer (two cantilever arms with bumps that drop into
dimples when shut), C stop drawer (hooks that run in grooves and stop the drawer about 70 % out; press them through
two windows to take it out), D locking stack (B plus ribs on top and grooves underneath), E foam drawer (B plus a foam
pad over the holes, from the foam cartridge inserts).

Every number below marked "assumption" is an engineering choice, not a measured one: print the coupons first.
Writes prototype/c1/9mm-luger/<model>/ and prototype/c1/_shared/, then refreshes the viewer's small copies.
"""
import json
import subprocess
import sys
from pathlib import Path

PROD = Path(__file__).resolve().parent.parent                       # products/cartridge-slider
ROOT = PROD.parent.parent
sys.path.insert(0, str(PROD.parent / "foam-cartridge-inserts" / "generator"))
import common as F                                                   # noqa: E402  (also puts the v8 generator on the path)
from common import CrossSection, JoinType, Manifold, OpType, ext, union   # noqa: E402
import geometry as G                                                 # noqa: E402
from geometry import PLA, grams                                      # noqa: E402

OUT = PROD / "prototype" / "c1"

# ---------------------------------------------------------------- sizes
CI_CFG = json.loads((ROOT / "products" / "cartridge-inserts" / "config.json").read_text())
COLS, ROWS = 5, 10                                     # 50 rounds: 10 rows of 5, every other row offset half a pitch


def set_caliber(cid):
    """Size everything below for one caliber of the cartridge inserts v8: its hole, pitch and block height. Prototype C1
    is 9mm Luger only (the default); the slider products call this for each caliber."""
    global CID, V8, CAL, PX, PY, AF, AC, BLOCK_W, BLOCK_L, WD, LD, HD, WS, C_DRAWER
    CID = cid
    V8 = next(c for c in CI_CFG["versions"]["v8"]["calibers"] if c["id"] == cid)
    CAL = G.caliber(V8)                                # 9mm: d 10.96, depth 13.36, H 14.96, oal 29.69, floor 1.6
    PX, PY = V8["layout"]["pitch_x_y"]                 # 9mm: 12.685 x 11.031 (walls 1.72 between holes)
    AF, AC = CAL["d"], CAL["d"] * 2 / 3 ** 0.5         # hex across flats (x), across corners (y)
    BLOCK_W = (COLS - 0.5) * PX + AF                   # hole block across (9mm: 68.04)
    BLOCK_L = (ROWS - 1) * PY + AC                     # hole block along (9mm: 111.94)
    WD = BLOCK_W + 2 * SIDE                            # drawer width
    LD = FRONT_GAP + BLOCK_L + REAR                    # drawer body length (inside the sleeve)
    HD = CAL["H"]                                      # drawer height = the v8 hole block height (9mm: 14.96)
    WS = WD + 2 * (CLR + WALL)                         # sleeve outside width
    C_DRAWER = V8["color"]


WALL = 2.0          # sleeve walls, roof, floor and closed end (assumption)
CLR = 0.3           # drawer to sleeve, per side and over the drawer (assumption for a 0.4 mm nozzle)
SIDE = 3.8          # drawer side walls: 1.6 arm + 1.0 slot + 1.2 to the holes (the arm needs the room)
FRONT_GAP = 1.6     # drawer: front plate to the first hole
REAR = 2.0          # drawer: last hole to the rear face
PLATE = 4.0         # front plate thickness
REAR_CLR = 0.5      # drawer rear face to the sleeve's closed end
BAY = 0.0           # silica bay: the sleeve this much longer behind the drawer (set by the slider builder; C1 has none)
HEAD = 1.2          # room between the rounds' tips and the roof (assumption)
CH = 2.0            # sleeve outer edge chamfer (along y)

X0 = WALL + CLR                                        # drawer's left face
NOTCH = (30.0, 10.0)                                   # finger notch: 30 long at the edge, 10 deep (v8's notch)

# latches (assumptions; the coupons are there to tune them)
ARM_T, SLOT = 1.6, 1.0
BUMP = 0.6          # B/D/E bump stands this far out of the drawer side: slides with BUMP - CLR = 0.3 mm of arm flex
DIMPLE = 0.6        # ... and drops into a 0.6 mm groove in the sleeve wall when shut
ARM_B = (13.0, 39.0)    # B/D/E arm along y (root, free end), near the front: it only rubs in the last 26 mm of travel
TOOTH = 1.0         # C hook stands 1.0 out of the drawer side
GROOVE = 0.9        # ... runs free in a 0.9 mm groove; meets the groove's end with TOOTH - CLR = 0.7 mm
ARM_C = (82.0, 108.0)
TRAVEL_C = 82.0     # C opens this far, 7 of the 10 rows out
RIB = (5.0, 3.0, 1.0)    # D: rib base, top, height (y runs along the box)
RIB_CLR = 0.3
FLOOR_D = 2.8       # D: thicker floor over the grooves
PAD_INSET = 3.6     # E: foam recess this far in from the drawer sides

IT = "c1"
set_caliber("9mm-luger")

C_SLEEVE, C_ROUND = "#7E8A94", "#C9A54C"
# PrusaSlicer 2.7.2 estimates (0.4 mm nozzle, 0.2 mm layers, 3 perimeters, 15 % gyroid, PLA): sleeve standing, drawer
# flat, the two coupon pieces together, the box (sleeve + drawer). Refreshed by hand after a change (see the README).
SLICED = {"a": ("6h08", 58.7, "6h40", 65.0, "1h38", 15.9, "12h48", 123.7),
          "b": ("6h31", 66.8, "6h57", 66.8, "2h51", 26.2, "13h28", 133.7),
          "c": ("6h16", 63.2, "6h55", 66.3, "2h16", 21.0, "13h11", 129.5),
          "d": ("7h44", 75.9, "6h57", 66.8, "2h59", 29.5, "14h41", 142.7),
          "e": ("6h31", 66.8, "5h18", 52.2, "2h39", 24.3, "11h49", 119.1)}


def rect(x0, y0, x1, y1):
    return CrossSection.square((x1 - x0, y1 - y0)).translate((x0, y0))


def poly(pts):
    a = sum(x0 * y1 - x1 * y0 for (x0, y0), (x1, y1) in zip(pts, pts[1:] + pts[:1]))
    return CrossSection([pts if a > 0 else pts[::-1]])


def add(ms):
    return Manifold.batch_boolean(ms, OpType.Add)


def along_y(cs, y0, y1):
    """A cross-section drawn in (x, z), extruded along y from y0 to y1."""
    return Manifold.extrude(cs, y1 - y0).rotate((90, 0, 0)).translate((0, y1, 0))


def mirror_box(m, xc):
    """Mirror a cutter or feature across x = xc (the box's centre line)."""
    return m.mirror((1, 0, 0)).translate((2 * xc, 0, 0))


def holes():
    """Hole centres, front row first, in drawer coordinates (= assembled, drawer shut)."""
    pts = []
    for r in range(ROWS):
        y = FRONT_GAP + AC / 2 + r * PY
        x0 = X0 + SIDE + AF / 2 + (PX / 2 if r % 2 else 0.0)
        pts += [(x0 + i * PX, y) for i in range(COLS)]
    return pts


def hole_cutters(pts, z0):
    d = G.Design(cal=CAL, outline=None, notches=None, holes=pts)
    one = G.hole_cutter(d)                               # hex, 0.6 top chamfer, round opening in the floor
    return add([one.translate((x, y, z0)) for x, y in pts])


# ---------------------------------------------------------------- the box
class Box:
    def __init__(self, floor=WALL, closed=True):
        self.floor = floor
        self.hin = round(CAL["floor"] + CAL["oal"] + HEAD - 0.01, 1)   # inside height over the floor: rounds + HEAD
        self.hs = floor + self.hin + WALL
        self.closed = closed
        self.bay = BAY if closed else 0.0
        self.ls = LD + (REAR_CLR + self.bay + WALL if closed else 0.0)

    # sleeve ----------------------------------------------------------
    def sleeve(self):
        hs, ls, fl = self.hs, self.ls, self.floor
        body = along_y(G.chamfer_rect(WS, hs, CH), 0, ls)
        inner_end = ls - WALL if self.closed else ls + 1
        body -= along_y(rect(WALL, fl, WS - WALL, fl + self.hin), -1, inner_end)
        body -= add(self.notch_cutters())
        body -= add(self.flutes())
        body -= self.roof_label()
        return body

    def notch_cutters(self):
        """Faceted finger notches through both side walls at the open end (both ends for an open sleeve): you pinch
        the front plate and the drawer's sides there."""
        L, D = min(NOTCH[0], self.hin - 2.0), NOTCH[1]      # shorter in a low sleeve (.22 LR): floor and roof stay whole
        zc = self.hs / 2
        pts = [(-1, zc - L / 2 - 0.8), (0, zc - L / 2), (D, zc - 7), (D, zc + 7), (0, zc + L / 2), (-1, zc + L / 2 + 0.8)]
        cs = poly(pts)                                    # drawn in (y, z)
        cut = Manifold.extrude(cs, WS + 2).transform([[0, 0, 1, -1], [1, 0, 0, 0], [0, 1, 0, 0]])   # (y, z, w) -> (w - 1, y, z)
        out = [cut]
        if not self.closed:
            out.append(cut.mirror((0, 1, 0)).translate((0, self.ls, 0)))
        return out

    def flutes(self):
        """0.8 mm flutes on both sides, upper half only (the latches live in the lower half)."""
        z0, z1 = self.hs / 2 + 0.5, self.hs - 4.5
        out, y, y_end = [], 14.0, self.ls - (4.0 if self.closed else 14.0)
        while y + 1.6 <= y_end:
            f = ext(rect(-1, y, 0.8, y + 1.6), z0, z1)
            out += [f, mirror_box(f, WS / 2)]
            y += 3.2
        return out

    def roof_label(self):
        """A recessed panel on the roof, the caliber name standing in it."""
        top = self.hs
        pw = min(32.0, WS / 2 - 8.0)                      # 1.5 mm clear of the ribs' feet in a narrow box
        name = V8["name"].upper()
        b = G.text2d(name, 5.0).bounds()
        if (pw - 5) / (b[2] - b[0]) < 0.7:              # a long name would shrink under 3.5 mm: the short label
            name = V8["label"]
        panel = G.chamfer_rect(pw, 12, 1.5, WS / 2 - pw / 2, 8.0)
        txt = G.text2d(name, 5.0, max_w=pw - 5).translate((WS / 2, 14.0))
        return ext(panel - txt, top - 0.6, top + 1)

    # drawer ----------------------------------------------------------
    def drawer(self):
        """Drawer, shut, in assembled coordinates (bottom at z = floor)."""
        fl = self.floor
        body = G.prism(G.chamfer_rect(WD, LD + 1, 1.5, X0, -1), fl, fl + HD, top=("chamfer", 1.0), bottom=("chamfer", 0.6))
        top_z = self.hs
        plate_cs = poly([(0, fl), (WS, fl), (WS, top_z - CH), (WS - CH, top_z), (CH, top_z), (0, top_z - CH)])
        plate = along_y(plate_cs, -PLATE, 0)
        zc = (fl + top_z) / 2
        panel = G.chamfer_rect(42, 16, 1.5, WS / 2 - 21, zc - 8)
        txt = G.text2d(V8["label"], 10.0, max_w=36).translate((WS / 2, zc))
        plate -= along_y(panel - txt, -PLATE - 1, -PLATE + 0.8)
        d = add([body, plate]) - hole_cutters(holes(), fl)
        return d

    def rounds_z(self):
        return self.floor + CAL["floor"]


# ---------------------------------------------------------------- latches
def arm_cut(y0, y1, x_face=X0):
    """Plan cutter that frees a cantilever arm ARM_T thick in the left drawer wall: root at y0, free end at y1."""
    xi = x_face + ARM_T
    return rect(xi, y0, xi + SLOT, y1 + SLOT) + rect(x_face - 1, y1, xi + SLOT, y1 + SLOT)


def both_sides(m):
    return add([m, mirror_box(m, WS / 2)])


def bump_feature(box):
    """B/D/E: a rounded bump on each arm's free end; the matching dimple (a round groove) in each sleeve wall."""
    y0, y1 = ARM_B
    yb = y1 - 2.0
    z0, z1 = box.floor, box.floor + HD
    cut = ext(arm_cut(y0, y1), z0 - 1, z1 + 1)
    r = 1.6
    bump = ext(F.circle(r, X0 - BUMP + r, yb, 48) ^ rect(X0 - BUMP - 0.01, yb - r, X0 + 0.01, yb + r), z0 + 0.6, z1 - 0.6)
    dimple = ext(F.circle(r + 0.2, X0 - CLR - DIMPLE + r + 0.2, yb, 48), z0, z1 + 0.5)
    return both_sides(cut), both_sides(bump), both_sides(dimple)


def tooth_feature(box):
    """C: a hook on each arm's free end (flat face to the front, ramp to the back); a groove in each sleeve wall from
    the stop to the closed end, with a release window at the stop."""
    y0, y1 = ARM_C
    z0, z1 = box.floor, box.floor + HD
    cut = ext(arm_cut(y0, y1), z0 - 1, z1 + 1)
    yf = y1 - 4.5                                       # the hook's flat face
    tooth = ext(poly([(X0 + 0.01, yf), (X0 - TOOTH, yf), (X0 - TOOTH, yf + 1.0), (X0 + 0.01, yf + 3.5)]), z0 + 0.6, z1 - 0.6)
    g0 = yf - TRAVEL_C                                  # where the hook stops: the groove's front end
    xw = WALL - GROOVE
    groove = ext(rect(xw, g0, WALL + 0.01, box.ls - WALL + 0.01), z0 - 0.01, z1 + 0.5)
    window = ext(rect(-1, g0, WALL + 0.01, g0 + 10.0), z0 + 2.0, z1 - 2.0)
    return both_sides(cut), both_sides(tooth), both_sides(add([groove, window])), g0


def ribs(box):
    """D: two ribs on the roof and two grooves underneath, both a little shorter than the box, so a box stacked on
    another lines up across and along."""
    b, t, h = RIB
    xs = (WS * 0.25, WS * 0.75)
    ya, yb = 8.0, box.ls - box.bay - 8.0                # as long as without a silica bay: boxes with and without stack
    rib = add([along_y(poly([(x - b / 2, box.hs - 0.01), (x + b / 2, box.hs - 0.01), (x + t / 2, box.hs + h), (x - t / 2, box.hs + h)]), ya, yb) for x in xs])
    c = RIB_CLR
    grv = add([along_y(poly([(x - b / 2 - c, -1), (x + b / 2 + c, -1), (x + b / 2 + c, 0), (x + t / 2 + c, h + c), (x - t / 2 - c, h + c), (x - b / 2 - c, 0)]), ya - c, yb + c) for x in xs])
    return rib, grv


def case_base():
    """The case base diameter, from the foam cartridge inserts (their pad holes are 0.90 x this)."""
    foam = json.loads((ROOT / "products" / "foam-cartridge-inserts" / "config.json").read_text())
    return next(c for c in foam["versions"]["v1"]["calibers"] if c["id"] == CID)["cartridge"]["case_base_diameter"]


def foam_pad(box, D):
    """E (and the slider v1 foam drawer): a recess over the holes for a 6.35 mm closed-cell foam pad, as in the foam
    cartridge inserts. Returns the drawer with the recess and the pad {cs, solid, dia, web, overlap}."""
    pts = holes()
    zt = box.floor + HD
    rec = rect(X0 + PAD_INSET, 0.8, X0 + WD - PAD_INSET, LD - 1.2)
    D = D - ext(rec, zt - F.RECESS, zt + 1)
    dp = round(0.90 * case_base(), 2)
    pad_cs = rec.offset(-F.PAD_CLR, JoinType.Round) - F.circles(pts, dp)
    pads = dict(cs=pad_cs, solid=ext(pad_cs, zt - F.RECESS, zt - F.RECESS + F.SHEET_PAD), dia=dp, web=F.min_web(pad_cs))
    pads["overlap"] = round((pads["solid"] ^ D).volume(), 3)
    assert pads["overlap"] < 0.5, pads["overlap"]
    return D, pads


def pad_svg(path, pads, tag, title):
    """The pad and a fit strip (holes 0.84 to 0.96 x the case base), 1:1, as a cut sheet."""
    base = case_base()
    w, h, xs, yh = F.strip_layout({"rim": CAL["rim"]}, 5)
    dias = [round(f * base, 2) for f in (0.84, 0.87, 0.90, 0.93, 0.96)]
    strip = G.rrect(w, h, 2.0) - union([F.circle(dd / 2, x, yh) for x, dd in zip(xs, dias)])
    lab = F.labels(xs, h - 3.4, dias)
    pb = pads["cs"].bounds()
    sy = pb[1] - h - 8
    note = F.text2d(f"{tag} pad {pads['dia']:.2f} 6.35 mm closed-cell foam", 3.0).translate(((pb[0] + pb[2]) / 2, sy - 6))
    F.svg(path, [(pads["cs"], "cut"), (strip.translate((pb[0], sy)), "cut"), (lab.translate((pb[0], sy)), "engrave"), (note, "engrave")],
          f"{title}: the drawer's foam pad and a fit strip, 1:1, for 6.35 mm (1/4 in) "
          f"closed-cell polyethylene (XLPE) or EVA foam. Pad holes drawn {pads['dia']:.2f} mm (0.90 x the "
          f"{base} mm case base); the cut widens them by its kerf. Cut and try the fit strip first.")
    return dias


# ---------------------------------------------------------------- concepts
CONCEPTS = [
    dict(key="a", folder="a-matchbox", code="C1-A", name="Matchbox", motion="open",
         summary="A sleeve open at both ends and a plain drawer: push it out from the back or pull the front plate. "
                 "Nothing flexes and nothing wears; only friction holds it shut, so it can slide open if tipped.",
         use="Push the drawer out from the back, or pinch the front plate in the finger notches and pull.",
         holds="friction only (0.3 mm clearance per side)"),
    dict(key="b", folder="b-click-drawer", code="C1-B", name="Click drawer", motion="click",
         summary="A sleeve with a closed end. Two arms in the drawer's sides carry small bumps that drop into dimples in "
                 "the sleeve walls when the drawer is shut: it clicks shut and stays shut. The drawer pulls all the way out.",
         use="Pinch the front plate in the finger notches and pull; push it in until it clicks.",
         holds="shut by the two bumps (0.6 mm, in 0.6 mm dimples); free when open"),
    dict(key="c", folder="c-stop-drawer", code="C1-C", name="Stop drawer", motion="stop",
         summary="Two hooks on the drawer's sides run in grooves in the sleeve walls. The grooves end 70 % of the way "
                 "out, so the drawer stops there and can't fall out. To take the drawer out, press both hooks in "
                 "through the two windows in the sleeve's sides.",
         use="Pull the drawer until it stops (7 of 10 rows out). To take it out, press the hooks through the side windows.",
         holds="stops 82 mm out (hooks meet the groove ends); shut by friction only"),
    dict(key="d", folder="d-locking-stack", code="C1-D", name="Locking stack", motion="click",
         summary="The click drawer with two ribs on top and two grooves underneath: boxes stacked on each other line "
                 "up and can't slide off sideways or along. The floor is 0.8 mm thicker over the grooves.",
         use="As B. Stack the boxes rib into groove.",
         holds="as B; stacked boxes held in line by the ribs (0.3 mm clearance)"),
    dict(key="e", folder="e-foam-drawer", code="C1-E", name="Foam drawer", motion="click",
         summary="The click drawer with a 6.35 mm closed-cell foam pad over the holes, cut from the included sheet "
                 "(the foam cartridge inserts' pad: holes 0.90 × the case base). The rounds sit in the foam, quieter and "
                 "without rattling.",
         use="As B. Cut the pad from the SVG (try the fit strip first) and drop it into the drawer.",
         holds="as B"),
]


def item(f, nm, col, at=(0, 0, 0), role="part", stand=False):
    it = {"file": f, "name": nm, "color": col, "at": [round(v, 2) for v in at], "role": role}
    if stand:
        it["stand"] = True
    return it


def stand_pose(m, ls):
    """Sleeve print pose: closed end down. (x, y, z) -> (x, z, ls - y); the viewer's "stand" undoes it."""
    return m.rotate((-90, 0, 0)).translate((0, 0, ls))


def components(m):
    return len(m.decompose())


def build(m):
    k = m["key"]
    box = Box(floor=FLOOR_D if k == "d" else WALL, closed=k != "a")
    S, D = box.sleeve(), box.drawer()
    rep, extra = {}, {}
    if k in "bde":
        cut, bump, dimple = bump_feature(box)
        D = D - cut + bump
        S = S - dimple
        rep["slide_flex_mm"] = round(BUMP - CLR, 2)
    if k == "c":
        cut, tooth, groove, g0 = tooth_feature(box)
        D = D - cut + tooth
        S = S - groove
        rep["stop_engage_mm"] = round(TOOTH - CLR, 2)
        rep["insert_flex_mm"] = round(TOOTH - CLR, 2)
        extra["g0"] = g0
    if k == "d":
        rib, grv = ribs(box)
        S = S + rib - grv
        extra["rib"] = True
    pads = None
    if k == "e":
        D, pads = foam_pad(box, D)
        rep["pad_overlap_mm3"] = pads["overlap"]

    # ---- checks
    for nm, part in (("sleeve", S), ("drawer", D)):
        assert components(part) == 1, (k, nm, components(part))
    rep["shut_overlap_mm3"] = round((S ^ D).volume(), 3)
    assert rep["shut_overlap_mm3"] < 0.01, rep
    rz = box.rounds_z()
    rep["rounds_to_roof_mm"] = round(box.floor + box.hin - (rz + CAL["oal"]), 2)
    assert rep["rounds_to_roof_mm"] >= 1.0, rep
    if k == "c":
        at_stop = D.translate((0, -TRAVEL_C, 0))
        rep["at_stop_overlap_mm3"] = round((S ^ at_stop).volume(), 3)
        assert rep["at_stop_overlap_mm3"] < 0.01, rep
        past = D.translate((0, -TRAVEL_C - 0.5, 0))           # half a millimetre further: the hooks must hit the groove ends
        rep["past_stop_overlap_mm3"] = round((S ^ past).volume(), 2)
        assert rep["past_stop_overlap_mm3"] > 1.0, rep
    if k == "d":
        rep["stacked_overlap_mm3"] = round((S ^ S.translate((0, 0, box.hs))).volume(), 3)
        assert rep["stacked_overlap_mm3"] < 0.01, rep
    sp = stand_pose(S, box.ls)
    b = sp.bounding_box()
    rep["sleeve_print_mm"] = [round(b[3] - b[0], 1), round(b[4] - b[1], 1), round(b[5] - b[2], 1)]
    bd = D.bounding_box()
    rep["drawer_print_mm"] = [round(bd[3] - bd[0], 1), round(bd[4] - bd[1], 1), round(bd[5] - bd[2], 1)]
    assert max(rep["sleeve_print_mm"][:2] + rep["drawer_print_mm"][:2]) <= 180 and rep["sleeve_print_mm"][2] <= 180, rep
    rep["box_mm"] = [round(WS, 1), round(box.ls + PLATE, 1), round(box.hs + (RIB[2] if k == "d" else 0), 1)]
    rep["sleeve_g"], rep["drawer_g"] = grams(S, PLA), grams(D, PLA)
    return box, S, D, pads, rep, extra


def coupons(k, box, S, D, extra):
    """The latch and the slide fit on short pieces: a drawer piece and a sleeve piece (open both ends)."""
    big = 400
    if k == "c":
        dy0, dy1 = ARM_C[0] - 4, LD + 1
        g0 = extra["g0"]
        sy0, sy1 = -1, g0 + 18
    else:
        dy0, dy1 = -1, (ARM_B[1] + 7 if k != "a" else 30)
        sy0, sy1 = -1, dy1 + 4
    dc = D ^ ext(rect(-big, max(dy0, 0.5), big, dy1), -1, 80)       # no front plate: the coupon slides right through
    dc -= ext(rect(X0 + 9.0, -big, X0 + WD - 9.0, big), box.floor + 1.6, 80)   # keep 9 mm side bands on a 1.6 mm floor
    sc = S ^ ext(rect(-big, sy0, big, sy1), -50, box.hs / 2)   # the lower half: floor, sides, latch (the flutes start above)
    return dc, sc, sy1


# ---------------------------------------------------------------- animations (model.json "animations", played by the viewer)
def save_raw(m, path, dz=0.0):
    """Write an overlay in assembled coordinates (no drop to z = 0), moved by dz like the part it belongs to."""
    path.parent.mkdir(parents=True, exist_ok=True)
    mesh = G.to_mesh(m.translate((0, 0, dz)))
    assert mesh.is_watertight, path
    mesh.export(path)


def zone(x0, y0, x1, y1, z0, z1):
    b = ext(rect(x0, y0, x1, y1), z0, z1)
    return add([b, mirror_box(b, WS / 2)])


def overlays(k, box, S, D, extra, folder, stem):
    """Copies of the parts that do the work (arms and bumps, hooks, dimples, grooves, ribs), drawn over the parts and
    highlighted while they act. Returns the file names written."""
    fl, out = box.floor, {}
    if k == "a":
        return out
    if k == "c":
        y0, y1 = ARM_C
        g0 = extra["g0"]
        sl = S ^ add([zone(-1, g0 - 3, WALL + 0.01, g0 + 12, fl - 0.5, fl + HD + 1),
                      zone(WALL - GROOVE - 0.3, g0 + 12, WALL + 0.01, box.ls - WALL + 0.5, fl - 0.5, fl + HD + 1)])
    else:
        y0, y1 = ARM_B
        yb = y1 - 2.0
        sl = S ^ zone(-1, yb - 3, WALL + 0.01, yb + 3, fl - 0.5, fl + HD + 1)
    dl = D ^ zone(X0 - 1.5, y0 - 0.5, X0 + SIDE + 0.01, y1 + SLOT + 0.5, -1, 80)
    save_raw(dl, folder / "_assembly" / f"{stem}_drawer-latch.stl", -fl)
    save_raw(sl, folder / "_assembly" / f"{stem}_sleeve-latch.stl")
    _, _, sy1 = coupons(k, box, S, D, extra)                # the same, cut like the fit test's sleeve piece
    save_raw(sl ^ ext(rect(-50, -1, WS + 50, sy1), -50, box.hs / 2), folder / "_assembly" / f"{stem}_coupon-sleeve-latch.stl")
    out["coupon_sleeve"] = "_assembly/" + f"{stem}_coupon-sleeve-latch.stl"
    out.update(drawer="_assembly/" + f"{stem}_drawer-latch.stl", sleeve="_assembly/" + f"{stem}_sleeve-latch.stl")
    if k == "d":
        xs = (WS * 0.25, WS * 0.75)
        ribs = S ^ add([ext(rect(x - 3.5, -1, x + 3.5, box.ls + 1), box.hs - 0.01, box.hs + 3) for x in xs])
        grv = S ^ add([ext(rect(x - 4.5, -1, x + 4.5, box.ls + 1), -0.5, RIB[2] + RIB_CLR + 0.6) for x in xs])
        save_raw(ribs, folder / "_assembly" / f"{stem}_ribs.stl")
        save_raw(grv, folder / "_assembly" / f"{stem}_grooves.stl")
        out.update(ribs="_assembly/" + f"{stem}_ribs.stl", grooves="_assembly/" + f"{stem}_grooves.stl")
    return out


def A_item(id_, file, name, color, at=(0, 0, 0), group=(), **kw):
    d = {"id": id_, "file": file, "name": name, "color": color, "at": [round(v, 2) for v in at]}
    if group:
        d["group"] = list(group)
    d.update(kw)
    return d


def arrow(id_, vec, at, group=()):
    d = {"id": id_, "arrow": [round(v, 2) for v in vec], "at": [round(v, 2) for v in at], "name": "Arrow", "color": "#E8542F"}
    if group:
        d["group"] = list(group)
    return d


def S_(caption, set_=None, duration=1.2, hold=1.2):
    return {"caption": caption, "set": set_ or {}, "duration": duration, "hold": hold}


def rows_out(dy):
    return sum(1 for r in range(ROWS) if FRONT_GAP + AC / 2 + r * PY < -dy)


def animations(k, box, stem, ov, pads, extra):
    fl, hs, ls = box.floor, box.hs, box.ls
    rz, zc = box.rounds_z(), (box.floor + box.hs) / 2
    rounds_f = f"../../_shared/{CID}_rounds.stl"
    sleeve = A_item("sleeve", f"{stem}_sleeve.stl", "Sleeve", C_SLEEVE, stand=True)
    drawer = [A_item("drawer", f"{stem}_drawer.stl", "Drawer", C_DRAWER, (0, 0, fl), ["drawer"]),
              A_item("rounds", rounds_f, "Rounds (stand-ins)", C_ROUND, (0, 0, rz), ["drawer"], role="rounds")]
    if pads:
        drawer.append(A_item("pad", f"{stem}_foam-pad.stl", "Foam pad", F.C_FOAM, (0, 0, fl + HD - F.RECESS), ["drawer"]))
    lat = []
    if ov.get("drawer"):
        lat = [A_item("drawer-latch", ov["drawer"], "Drawer latch", C_DRAWER, (0, 0, fl), ["drawer", "latch"], overlay=True),
               A_item("sleeve-latch", ov["sleeve"], "Sleeve latch", C_SLEEVE, (0, 0, 0), ["latch"], overlay=True)]
    pull = arrow("pull", (0, -30, 0), (WS / 2, -PLATE - 3, zc), ["drawer"])
    push = arrow("push", (0, 30, 0), (WS / 2, -PLATE - 35, zc), ["drawer"])
    ghost, solid = {"sleeve": {"alpha": 0.3}}, {"sleeve": {"alpha": 1}}
    hl_all, hl_d = {"latch": {"hl": 1}}, {"drawer-latch": {"hl": 1}}
    anims = {}

    if k == "a":
        back = arrow("back", (0, -30, 0), (WS / 2, LD + 34, fl + HD * 0.6), ["drawer"])
        oy = -(LD - 30.0)
        anims["open"] = {"name": "Opening and shutting", "description": "Push it out from the back, pull it by the plate, push it shut.",
                         "items": [sleeve] + drawer + [pull, push, back], "steps": [
            S_("Shut. The sleeve is open at both ends; only friction holds the drawer (0.3 mm clearance per side).", {}, 0.4, 2.0),
            S_("Push the drawer's back through the open rear end…", {"drawer": {"move": [0, -30, 0]}, "back": {}}, 1.6, 0.6),
            S_("…then pinch the front plate in the finger notches and pull it out.", {"drawer": {"move": [0, oy + 30, 0]}, "pull": {}}, 1.8, 0.6),
            S_(f"Open: {rows_out(oy)} of the 10 rows are out of the sleeve.", {}, 0.4, 2.0),
            S_("Push it back by the front plate…", {"drawer": {"move": [0, -oy, 0]}, "push": {}}, 2.2, 0.4),
            S_("Shut. Tipped over, it can slide open: nothing holds it but friction.", {}, 0.4, 2.0)]}
    elif k == "c":
        g0, T = extra["g0"], TRAVEL_C
        zp = fl + HD / 2
        pl = arrow("press-l", (26, 0, 0), (-32, g0 + 2.5, zp))
        pr = arrow("press-r", (-26, 0, 0), (WS + 32, g0 + 2.5, zp))
        out = -(LD + 25)
        anims["open"] = {"name": "Opening, the stop, taking it out", "description": "How the hooks stop the drawer, and how to release them.",
                         "items": [sleeve] + drawer + lat + [pull, push, pl, pr], "steps": [
            S_("Shut. An arm in each side of the drawer carries a hook that runs in a groove in the sleeve wall (sleeve shown see-through).",
               {**ghost, **hl_all}, 1.0, 2.4),
            S_("Pull the front plate: the drawer slides out freely…", {**ghost, "drawer": {"move": [0, -T + 6, 0]}, "pull": {}, **hl_d}, 2.6, 0.2),
            S_(f"…and stops {T:g} mm out: the hooks' flat faces meet the ends of the grooves, at the windows. {rows_out(-T)} of the 10 rows are out.",
               {**ghost, "drawer": {"move": [0, -6, 0]}, "pull": {}, **hl_all}, 0.8, 2.6),
            S_("To take the drawer out, press both hooks in through the windows in the sleeve's sides…",
               {**ghost, "press-l": {}, "press-r": {}, **hl_d}, 0.8, 2.0),
            S_("…and pull it out while they're pressed.", {**ghost, "drawer": {"move": [0, out + T, 0]}, "pull": {}, **hl_d}, 2.0, 1.0),
            S_("To put it back, push it in: the hooks' ramps flex the arms in as they pass the mouth of the sleeve…",
               {**ghost, "drawer": {"move": [0, -T - 8 - out, 0]}, "push": {}, **hl_d}, 2.4, 0.8),
            S_("…then snap out into the grooves.", {**ghost, "drawer": {"move": [0, 14, 0]}, "push": {}, **hl_all}, 0.6, 1.4),
            S_("Push it the rest of the way: shut. Only friction holds it shut.", {**ghost, "drawer": {"move": [0, T - 6, 0]}, "push": {}, **hl_d}, 2.2, 0.6),
            S_("Shut.", solid, 0.6, 1.4)]}
    else:
        oy, yb = -(LD - 30.0), ARM_B[1] - 2.0
        anims["open"] = {"name": "Opening and shutting", "description": "How the bumps click the drawer shut.",
                         "items": [sleeve] + drawer + lat + [pull, push], "steps": [
            S_(f"Shut. Two arms in the drawer's sides carry {BUMP:g} mm bumps that sit in dimples in the sleeve walls (sleeve shown see-through).",
               {**ghost, **hl_all}, 1.0, 2.6),
            S_(f"Pinch the front plate in the finger notches and pull: the bumps ride out of the dimples, each arm flexing {BUMP - CLR:.1f} mm. Click.",
               {**ghost, "drawer": {"move": [0, -4, 0]}, "pull": {}, **hl_all}, 1.0, 1.4),
            S_(f"The bumps rub lightly on the sleeve walls until they leave the sleeve, {yb:.0f} mm out; then the drawer slides freely.",
               {**ghost, "drawer": {"move": [0, oy + 4, 0]}, "pull": {}, **hl_d}, 2.4, 0.8),
            S_(f"Open: {rows_out(oy)} of the 10 rows are out of the sleeve. The drawer comes out completely if you keep pulling.", solid, 0.8, 2.2),
            S_("Push it back by the front plate…", {**ghost, "drawer": {"move": [0, -oy - 4, 0]}, "push": {}, **hl_d}, 2.4, 0.3),
            S_("…until the bumps click into the dimples: they hold it shut.", {**ghost, "drawer": {"move": [0, 4, 0]}, "push": {}, **hl_all}, 0.8, 2.0),
            S_("Shut.", solid, 0.6, 1.4)]}

    if k == "d":
        rise = hs + 45
        box2 = [A_item("sleeve2", f"{stem}_sleeve.stl", "Sleeve, box 2", C_SLEEVE, (0, 0, rise), ["box2"], stand=True, alpha=0),
                A_item("drawer2", f"{stem}_drawer.stl", "Drawer, box 2", C_DRAWER, (0, 0, rise + fl), ["box2"], alpha=0),
                A_item("rounds2", rounds_f, "Rounds, box 2", C_ROUND, (0, 0, rise + rz), ["box2"], role="rounds", alpha=0),
                A_item("grooves", ov["grooves"], "Grooves", C_SLEEVE, (0, 0, rise), ["box2"], overlay=True)]
        box1 = [sleeve] + drawer[:2] + [A_item("ribs", ov["ribs"], "Ribs", C_SLEEVE, overlay=True)]
        anims["stack"] = {"name": "Stacking", "description": "How the ribs and grooves line up a stack.", "items": box1 + box2, "steps": [
            S_(f"One box. Two {RIB[2]:g} mm ribs run along its roof.", {"ribs": {"hl": 1}}, 0.6, 2.0),
            S_("A second box comes down on top…", {"box2": {"alpha": 1, "move": [0, 0, -27]}, "ribs": {"hl": 1}}, 1.4, 0.6),
            S_(f"…its two grooves underneath fit over the ribs, with {RIB_CLR:g} mm clearance (top box shown see-through)…",
               {"box2": {"alpha": 0, "move": [0, 0, -18]}, "sleeve2": {"alpha": 0.16}, "ribs": {"hl": 1}, "grooves": {"hl": 1}}, 1.2, 2.2),
            S_("…and the ribs stop 8 mm short of each end, inside the grooves' ends: the boxes can't slide sideways or along.",
               {"box2": {"alpha": 0}, "sleeve2": {"alpha": 0.16}, "ribs": {"hl": 1}, "grooves": {"hl": 1}}, 0.4, 3.0),
            S_("Stacked.", {"box2": {"alpha": 1}}, 0.6, 1.6)]}

    if pads:
        lift = 40
        items = [A_item("drawer", f"{stem}_drawer.stl", "Drawer", C_DRAWER, (0, 0, fl)),
                 A_item("pad", f"{stem}_foam-pad.stl", "Foam pad", F.C_FOAM, (0, 0, fl + HD - F.RECESS + lift), alpha=0),
                 A_item("rounds", rounds_f, "Rounds (stand-ins)", C_ROUND, (0, 0, rz + lift + 30), role="rounds", alpha=0)]
        anims["pad"] = {"name": "The foam pad", "description": "The pad goes into the drawer, then the rounds.", "items": items, "steps": [
            S_(f"The drawer, out of its sleeve: a {F.RECESS:.2f} mm recess over the holes takes the pad.", {}, 0.4, 2.0),
            S_(f"Cut the pad from {F.SHEET_PAD} mm closed-cell foam (cut sheet included) and drop it into the recess.",
               {"pad": {"alpha": 1, "move": [0, 0, -lift], "hl": 1}}, 1.4, 1.6),
            S_(f"The rounds go in through the pad's Ø{pads['dia']:.2f} holes (0.90 × the {V8_BASE} mm case base) into the hexagonal holes "
               "under it. The foam is there to stop them rattling.", {"rounds": {"alpha": 1, "move": [0, 0, -lift - 30]}}, 1.6, 2.6)]}

    # the fit test: the two short pieces
    cs = A_item("csleeve", f"{stem}_coupon-sleeve.stl", "Coupon sleeve piece", C_SLEEVE, stand=True)
    if k == "c":
        g0 = extra["g0"]
        start = -130.0
        cd = [A_item("cdrawer", f"{stem}_coupon-drawer.stl", "Coupon drawer piece", C_DRAWER, (0, start, fl), ["cd"])] + \
             [{**lat[0], "at": [0, start, round(fl, 2)], "group": ["cd", "latch"]}, {**lat[1], "file": ov["coupon_sleeve"]}]
        pl = arrow("press-l", (26, 0, 0), (-32, g0 + 2.5, fl + HD / 2))
        pr = arrow("press-r", (-26, 0, 0), (WS + 32, g0 + 2.5, fl + HD / 2))
        g = {"csleeve": {"alpha": 0.25}}
        steps = [
            S_("The fit test: a short piece of the sleeve with the windows, and the hook end of the drawer.", {}, 0.4, 2.0),
            S_("Push the hook end into the sleeve piece: the hooks should flex in past the mouth…",
               {**g, "cd": {"move": [0, -TRAVEL_C - 8 - start, 0]}, "drawer-latch": {"hl": 1}}, 2.0, 0.6),
            S_("…and snap out into the grooves.", {**g, "cd": {"move": [0, 16, 0]}, "latch": {"hl": 1}}, 0.8, 1.2),
            S_("Pull it back: it should stop where the grooves end.", {**g, "cd": {"move": [0, -8, 0]}, "latch": {"hl": 1}}, 0.8, 1.6),
            S_("Press the hooks through the windows: it should come out. Too stiff or too loose: change the hook or the groove and reprint the pieces.",
               {**g, "press-l": {}, "press-r": {}, "drawer-latch": {"hl": 1}}, 0.6, 1.6),
            S_("Out.", {**g, "cd": {"move": [0, start + TRAVEL_C, 0]}}, 1.6, 1.0)]
        items = [cs] + cd + [pl, pr]
    else:
        start = -60.0
        cd = [A_item("cdrawer", f"{stem}_coupon-drawer.stl", "Coupon drawer piece", C_DRAWER, (0, start, fl), ["cd"])]
        if lat:
            cd += [{**lat[0], "at": [0, start, round(fl, 2)], "group": ["cd", "latch"]}, {**lat[1], "file": ov["coupon_sleeve"]}]
        g = {"csleeve": {"alpha": 0.25}}
        if k == "a":
            steps = [S_("The fit test: a short piece of the sleeve and of the drawer.", {}, 0.4, 1.8),
                     S_("Slide the drawer piece into the sleeve piece: it should slide without forcing and without rattling. "
                        f"If not, change the {CLR} mm clearance and reprint the pieces.", {**g, "cd": {"move": [0, -start, 0]}}, 2.2, 2.4),
                     S_("If they fit, print the box.", {"csleeve": {"alpha": 1}}, 0.6, 1.4)]
        else:
            steps = [S_("The fit test: a short piece of the sleeve and of the drawer, with the arms and bumps.", {}, 0.4, 1.8),
                     S_("Slide the drawer piece in from the notched end: it should slide without forcing…",
                        {**g, "cd": {"move": [0, -start - 4, 0]}, "drawer-latch": {"hl": 1}}, 2.2, 0.4),
                     S_("…and click when its front is flush. Too tight, too loose or no click: change the clearance or the bump and reprint the pieces.",
                        {**g, "cd": {"move": [0, 4, 0]}, "latch": {"hl": 1}}, 0.8, 2.6),
                     S_("If they fit, print the box.", {"csleeve": {"alpha": 1}}, 0.6, 1.4)]
        items = [cs] + cd
    anims["fit"] = {"name": "Fit test", "description": "How to use the two test pieces.", "items": items, "steps": steps}
    return anims


def main():
    global V8_BASE
    V8_BASE = case_base()
    for f in OUT.rglob("*.stl") if OUT.exists() else []:     # renders, README and prototype.json stay
        f.unlink()
    shared = OUT / "_shared"
    F.save(F.stand_in_rounds(CAL, holes(), 0.0), shared / f"{CID}_rounds.stl")
    report = {}
    for m in CONCEPTS:
        k = m["key"]
        sl = SLICED.get(k)
        box, S, D, pads, rep, extra = build(m)
        folder = OUT / CID / m["folder"]
        stem = f"{CID}_{IT}{k}"
        F.save(stand_pose(S, box.ls), folder / f"{stem}_sleeve.stl")
        F.save(D, folder / f"{stem}_drawer.stl")
        dc, sc, sy1 = coupons(k, box, S, D, extra)
        F.save(dc, folder / f"{stem}_coupon-drawer.stl")
        F.save(stand_pose(sc, sy1), folder / f"{stem}_coupon-sleeve.stl")
        rep["coupon_g"] = round(grams(dc, PLA) + grams(sc, PLA), 1)
        if pads:
            F.save(pads["solid"], folder / f"{stem}_foam-pad.stl")
            pad_svg(folder / f"{stem}_foam-pad_6.35mm.svg", pads, "9mm Luger slider C1-E", "Cartridge slider C1-E, 9mm Luger")
            rep["pad_hole"], rep["thinnest_foam_mm"] = pads["dia"], pads["web"]
        report[m["code"]] = rep
        print(m["code"], json.dumps(rep), flush=True)

        fl = box.floor
        sleeve = item(f"{stem}_sleeve.stl", "Sleeve", C_SLEEVE, stand=True)
        drawer_shut = item(f"{stem}_drawer.stl", "Drawer", C_DRAWER, (0, 0, fl))
        open_y = -TRAVEL_C if k == "c" else -(LD - 30.0)
        rounds = lambda dy, z0=0.0: item(f"../../_shared/{CID}_rounds.stl", "Rounds (stand-ins)", C_ROUND,
                                         (0, dy, z0 + box.rounds_z()), "rounds")
        pad_item = (lambda dy, z0=0.0: item(f"{stem}_foam-pad.stl", "Foam pad", F.C_FOAM, (0, dy, z0 + fl + HD - F.RECESS))) if pads else None
        shut = [sleeve, drawer_shut, rounds(0)] + ([pad_item(0)] if pads else [])
        opened = [sleeve, {**drawer_shut, "at": [0, round(open_y, 2), round(fl, 2)]}, rounds(open_y)] + ([pad_item(open_y)] if pads else [])
        stack = []
        for n in range(3):
            z = n * box.hs
            stack += [{**sleeve, "at": [0, 0, round(z, 2)]}, {**drawer_shut, "at": [0, 0, round(z + fl, 2)]}]
        coupon_items = [item(f"{stem}_coupon-sleeve.stl", "Coupon sleeve piece", C_SLEEVE, stand=True),
                        item(f"{stem}_coupon-drawer.stl", "Coupon drawer piece", C_DRAWER,
                             (0, (-(ARM_C[0] - 4) - 30 if k == "c" else -40), fl))]
        open_desc = {"a": "Pushed out from the back, 30 mm left in the sleeve.",
                     "c": f"At the stop: {TRAVEL_C:g} mm out, 7 of 10 rows reachable. The hooks sit in the side windows."}.get(
                         k, "Pulled out, 30 mm left in the sleeve.")
        views = {
            "shut": {"name": "Shut", "description": "Sleeve and drawer, full of stand-in rounds.", "items": shut},
            "open": {"name": "Drawer open", "description": open_desc, "items": opened},
            "stack": {"name": "Stack of 3", "description": "Three boxes on top of each other" +
                      (", ribs in grooves." if k == "d" else ", flat on flat."), "items": stack},
            "coupon": {"name": "Fit test", "description": "Print these two short pieces first (" + (f"about {sl[4]}" if sl else "a few hours") +
                       f", against {sl[6] if sl else 'about 13 h'} for the box) to check the slide" + ("" if k == "a" else " and the latch") + ".",
                       "items": coupon_items},
        }
        sizes = f"{rep['box_mm'][0]} × {rep['box_mm'][1]} × {rep['box_mm'][2]} mm"
        meta = {
            "code": m["code"], "name": m["name"], "status": "chosen" if k == "d" else "concept", "summary": m["summary"],
            "specs": {
                "Holds": "50 rounds of 9mm Luger, case head down in hexagonal holes (10 rows of 5)",
                "Box": sizes + (" (with ribs)" if k == "d" else ""),
                "Print": (f"about {sl[6]}, {sl[7]} g PLA: sleeve {sl[0]}, {sl[1]} g standing on its closed end"
                          + (" (open sleeve: use a brim)" if k == "a" else "") +
                          f"; drawer {sl[2]}, {sl[3]} g flat (slicer estimates)" if sl else
                          f"sleeve {rep['sleeve_g']} g standing on its end; drawer {rep['drawer_g']} g flat (CAD volume, solid)"),
                "Use": m["use"],
                "Holds shut": m["holds"],
                "Fit": f"{CLR} mm per side drawer to sleeve; rounds {rep['rounds_to_roof_mm']} mm under the roof",
                "Fit test": f"{stem}_coupon-sleeve.stl (standing, with a brim) and {stem}_coupon-drawer.stl" + (f": about {sl[4]}, {sl[5]} g for both" if sl else ""),
            },
            "caliber": CID,
            "parts": [{"file": f"{stem}_sleeve.stl", "name": "Sleeve (prints standing)", "color": C_SLEEVE},
                      {"file": f"{stem}_drawer.stl", "name": "Drawer", "color": C_DRAWER},
                      {"file": f"{stem}_coupon-sleeve.stl", "name": "Coupon sleeve piece", "color": C_SLEEVE},
                      {"file": f"{stem}_coupon-drawer.stl", "name": "Coupon drawer piece", "color": C_DRAWER}],
            "views": views,
            "roles": {"part": "Sleeve and drawer", "rounds": "Rounds (stand-ins)"},
        }
        if pads:
            meta["specs"]["Foam pad"] = (f"6.35 mm closed-cell foam, holes Ø{pads['dia']:.2f} (0.90 × the {V8_BASE} mm case "
                                         f"base); cut sheet {stem}_foam-pad_6.35mm.svg with a fit strip")
            meta["parts"].append({"file": f"{stem}_foam-pad.stl", "name": "Foam pad (cut, not printed)", "color": F.C_FOAM})
        meta["animations"] = animations(k, box, stem, overlays(k, box, S, D, extra, folder, stem), pads, extra)
        thumb = folder / "renders" / f"{stem}_thumb.jpg"
        if thumb.exists():
            meta["thumbnail"] = f"renders/{thumb.name}"
        (folder / "model.json").write_text(json.dumps(meta, indent=1, ensure_ascii=False) + "\n")
    (OUT / "checks.json").write_text(json.dumps(report, indent=1, ensure_ascii=False) + "\n")
    subprocess.run([sys.executable, str(ROOT / "tools" / "viewer_meshes.py")], check=True, cwd=ROOT)
    return report


V8_BASE = None

if __name__ == "__main__":
    main()
