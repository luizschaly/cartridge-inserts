"""The cartridge slider's geometry: a 50-round box made of a sleeve and a click drawer, for any caliber of the
cartridge inserts. Used by generator/build.py here and by the foam cartridge slider's.

The drawer is a tray with our hexagonal holes (the cartridge inserts' hole: 1.0 mm over the rim, 45 % of the round
deep, flats facing the sides, round opening in the floor) in 10 staggered rows of 5, at the cartridge inserts' pitch. A
front plate closes the sleeve's open end and carries the caliber name. The sleeve has our chamfered edges, 0.8 mm
flutes, faceted finger notches and lettering.

Coordinates of the assembled box: x across, y along (the open end at y = 0, the closed end at y = LS), z up. The drawer's
front plate sits in front of y = 0. The sleeve prints standing on its closed end; its STL is stored in that pose and
config.json shows it laid down with "stand": true. The drawer prints flat, as assembled.

The design is concept D of prototype C1 (in the repository's history): two arms in the drawer's sides carry small bumps
that drop into dimples in the sleeve walls when the drawer is shut (it clicks shut), and two ribs on the roof with two
grooves underneath keep stacked boxes in line. The foam drawer adds a recess over the holes for a drop-in foam pad.

Every number below marked "assumption" is an engineering choice, not a measured one: print the fit test first.
"""
import json
import sys
from pathlib import Path

PROD = Path(__file__).resolve().parent.parent                       # products/cartridge-slider
ROOT = PROD.parent.parent
sys.path.insert(0, str(PROD.parent / "foam-cartridge-inserts" / "generator"))
import common as F                                                   # noqa: E402  (also puts the cartridge inserts generator on the path)
from common import CrossSection, JoinType, Manifold, OpType, ext, union   # noqa: E402
import geometry as G                                                 # noqa: E402
from geometry import PLA, grams                                      # noqa: E402

# ---------------------------------------------------------------- sizes
CI_CFG = json.loads((ROOT / "products" / "cartridge-inserts" / "config.json").read_text())
CI_CALS = next(iter(CI_CFG["versions"].values()))["calibers"]   # the current version
COLS, ROWS = 5, 10                                     # 50 rounds: 10 rows of 5, every other row offset half a pitch


def set_caliber(cid):
    """Size everything below for one caliber of the cartridge inserts: its hole, pitch and block height."""
    global CID, INS, CAL, PX, PY, AF, AC, BLOCK_W, BLOCK_L, WD, LD, HD, WS, C_DRAWER
    CID = cid
    INS = next(c for c in CI_CALS if c["id"] == cid)
    CAL = G.caliber(INS)                                # 9mm: d 10.96, depth 13.36, H 14.96, oal 29.69, floor 1.6
    PX, PY = INS["layout"]["pitch_x_y"]                 # 9mm: 12.685 x 11.031 (walls 1.72 between holes)
    AF, AC = CAL["d"], CAL["d"] * 2 / 3 ** 0.5         # hex across flats (x), across corners (y)
    BLOCK_W = (COLS - 0.5) * PX + AF                   # hole block across (9mm: 68.04)
    BLOCK_L = (ROWS - 1) * PY + AC                     # hole block along (9mm: 111.94)
    WD = BLOCK_W + 2 * SIDE                            # drawer width
    LD = FRONT_GAP + BLOCK_L + REAR                    # drawer body length (inside the sleeve)
    HD = CAL["H"]                                      # drawer height = the inserts' hole block height (9mm: 14.96)
    WS = WD + 2 * (CLR + WALL)                         # sleeve outside width
    C_DRAWER = INS["color"]


WALL = 2.0          # sleeve walls, roof, floor and closed end (assumption)
CLR = 0.3           # drawer to sleeve, per side and over the drawer (assumption for a 0.4 mm nozzle)
SIDE = 3.8          # drawer side walls: 1.6 arm + 1.0 slot + 1.2 to the holes (the arm needs the room)
FRONT_GAP = 1.6     # drawer: front plate to the first hole
REAR = 2.0          # drawer: last hole to the rear face
PLATE = 4.0         # front plate thickness
REAR_CLR = 0.5      # drawer rear face to the sleeve's closed end
BAY = 0.0           # silica bay: the sleeve this much longer behind the drawer (set by the builder)
HEAD = 1.2          # room between the rounds' tips and the roof (assumption)
CH = 2.0            # sleeve outer edge chamfer (along y)

X0 = WALL + CLR                                        # drawer's left face
NOTCH = (30.0, 10.0)                                   # finger notch: 30 long at the edge, 10 deep (v8's notch)

# latches (assumptions; the coupons are there to tune them)
ARM_T, SLOT = 1.6, 1.0
BUMP = 0.6          # the bump stands this far out of the drawer side: slides with BUMP - CLR = 0.3 mm of arm flex
DIMPLE = 0.6        # ... and drops into a 0.6 mm groove in the sleeve wall when shut
ARM_B = (13.0, 39.0)    # the arm along y (root, free end), near the front: it only rubs in the last 26 mm of travel
RIB = (5.0, 3.0, 1.0)    # rib base, top, height (y runs along the box)
RIB_CLR = 0.3
FLOOR_D = 2.8       # the floor: thicker over the grooves
PAD_INSET = 3.6     # foam drawer: the recess this far in from the drawer sides

set_caliber("9mm-luger")

C_SLEEVE, C_ROUND = "#7E8A94", "#C9A54C"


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
    def __init__(self):
        self.floor = FLOOR_D
        self.hin = round(CAL["floor"] + CAL["oal"] + HEAD - 0.01, 1)   # inside height over the floor: rounds + HEAD
        self.hs = self.floor + self.hin + WALL
        self.bay = BAY
        self.ls = LD + REAR_CLR + self.bay + WALL

    # sleeve ----------------------------------------------------------
    def sleeve(self):
        hs, ls, fl = self.hs, self.ls, self.floor
        body = along_y(G.chamfer_rect(WS, hs, CH), 0, ls)
        inner_end = ls - WALL
        body -= along_y(rect(WALL, fl, WS - WALL, fl + self.hin), -1, inner_end)
        body -= add(self.notch_cutters())
        body -= add(self.flutes())
        body -= self.roof_label()
        return body

    def notch_cutters(self):
        """Faceted finger notches through both side walls at the open end: you pinch
        the front plate and the drawer's sides there."""
        L, D = min(NOTCH[0], self.hin - 2.0), NOTCH[1]      # shorter in a low sleeve (.22 LR): floor and roof stay whole
        zc = self.hs / 2
        pts = [(-1, zc - L / 2 - 0.8), (0, zc - L / 2), (D, zc - 7), (D, zc + 7), (0, zc + L / 2), (-1, zc + L / 2 + 0.8)]
        cs = poly(pts)                                    # drawn in (y, z)
        cut = Manifold.extrude(cs, WS + 2).transform([[0, 0, 1, -1], [1, 0, 0, 0], [0, 1, 0, 0]])   # (y, z, w) -> (w - 1, y, z)
        return [cut]

    def flutes(self):
        """0.8 mm flutes on both sides, upper half only (the latches live in the lower half); none along the silica bay,
        where the cassette's dimples are."""
        z0, z1 = self.hs / 2 + 0.5, self.hs - 4.5
        out, y, y_end = [], 14.0, self.ls - 4.0 - self.bay
        while y + 1.6 <= y_end:
            f = ext(rect(-1, y, 0.8, y + 1.6), z0, z1)
            out += [f, mirror_box(f, WS / 2)]
            y += 3.2
        return out

    def roof_label(self):
        """A recessed panel on the roof, the caliber name standing in it."""
        top = self.hs
        pw = min(32.0, WS / 2 - 8.0)                      # 1.5 mm clear of the ribs' feet in a narrow box
        name = INS["name"].upper()
        b = G.text2d(name, 5.0).bounds()
        if (pw - 5) / (b[2] - b[0]) < 0.7:              # a long name would shrink under 3.5 mm: the short label
            name = INS["label"]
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
        txt = G.text2d(INS["label"], 10.0, max_w=36).translate((WS / 2, zc))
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
    """A rounded bump on each arm's free end; the matching dimple (a round groove) in each sleeve wall."""
    y0, y1 = ARM_B
    yb = y1 - 2.0
    z0, z1 = box.floor, box.floor + HD
    cut = ext(arm_cut(y0, y1), z0 - 1, z1 + 1)
    r = 1.6
    bump = ext(F.circle(r, X0 - BUMP + r, yb, 48) ^ rect(X0 - BUMP - 0.01, yb - r, X0 + 0.01, yb + r), z0 + 0.6, z1 - 0.6)
    dimple = ext(F.circle(r + 0.2, X0 - CLR - DIMPLE + r + 0.2, yb, 48), z0, z1 + 0.5)
    return both_sides(cut), both_sides(bump), both_sides(dimple)


def ribs(box):
    """Two ribs on the roof and two grooves underneath, both a little shorter than the box, so a box stacked on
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
    cals = next(iter(foam["versions"].values()))["calibers"]
    return next(c for c in cals if c["id"] == CID)["cartridge"]["case_base_diameter"]


def foam_pad(box, D):
    """The foam drawer: a recess over the holes for a 6.35 mm closed-cell foam pad, as in the foam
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


def stand_pose(m, ls):
    """Sleeve print pose: closed end down. (x, y, z) -> (x, z, ls - y); the viewer's "stand" undoes it."""
    return m.rotate((-90, 0, 0)).translate((0, 0, ls))


def components(m):
    return len(m.decompose())


def build():
    """The sleeve and the drawer for the current caliber, with their checks. Returns (box, sleeve, drawer, report)."""
    box = Box()
    S, D = box.sleeve(), box.drawer()
    rep = {}
    cut, bump, dimple = bump_feature(box)
    D = D - cut + bump
    S = S - dimple
    rep["slide_flex_mm"] = round(BUMP - CLR, 2)
    rib, grv = ribs(box)
    S = S + rib - grv

    # ---- checks
    for nm, part in (("sleeve", S), ("drawer", D)):
        assert components(part) == 1, (nm, components(part))
    rep["shut_overlap_mm3"] = round((S ^ D).volume(), 3)
    assert rep["shut_overlap_mm3"] < 0.01, rep
    rz = box.rounds_z()
    rep["rounds_to_roof_mm"] = round(box.floor + box.hin - (rz + CAL["oal"]), 2)
    assert rep["rounds_to_roof_mm"] >= 1.0, rep
    rep["stacked_overlap_mm3"] = round((S ^ S.translate((0, 0, box.hs))).volume(), 3)
    assert rep["stacked_overlap_mm3"] < 0.01, rep
    sp = stand_pose(S, box.ls)
    b = sp.bounding_box()
    rep["sleeve_print_mm"] = [round(b[3] - b[0], 1), round(b[4] - b[1], 1), round(b[5] - b[2], 1)]
    bd = D.bounding_box()
    rep["drawer_print_mm"] = [round(bd[3] - bd[0], 1), round(bd[4] - bd[1], 1), round(bd[5] - bd[2], 1)]
    assert max(rep["sleeve_print_mm"][:2] + rep["drawer_print_mm"][:2]) <= 180 and rep["sleeve_print_mm"][2] <= 180, rep
    rep["box_mm"] = [round(WS, 1), round(box.ls + PLATE, 1), round(box.hs + RIB[2], 1)]
    rep["sleeve_g"], rep["drawer_g"] = grams(S, PLA), grams(D, PLA)
    return box, S, D, rep


def coupons(box, S, D):
    """The latch and the slide fit on short pieces: a drawer piece and a sleeve piece (open both ends)."""
    big = 400
    dy0, dy1 = -1, ARM_B[1] + 7
    sy0, sy1 = -1, dy1 + 4
    dc = D ^ ext(rect(-big, max(dy0, 0.5), big, dy1), -1, 80)       # no front plate: the coupon slides right through
    dc -= ext(rect(X0 + 9.0, -big, X0 + WD - 9.0, big), box.floor + 1.6, 80)   # keep 9 mm side bands on a 1.6 mm floor
    sc = S ^ ext(rect(-big, sy0, big, sy1), -50, box.hs / 2)   # the lower half: floor, sides, latch (the flutes start above)
    return dc, sc, sy1


# ---------------------------------------------------------------- animations (config.json "animations", played by the viewer)
def save_raw(m, path, dz=0.0):
    """Write an overlay in assembled coordinates (no drop to z = 0), moved by dz like the part it belongs to."""
    path.parent.mkdir(parents=True, exist_ok=True)
    mesh = G.to_mesh(m.translate((0, 0, dz)))
    assert mesh.is_watertight, path
    mesh.export(path)


def zone(x0, y0, x1, y1, z0, z1):
    b = ext(rect(x0, y0, x1, y1), z0, z1)
    return add([b, mirror_box(b, WS / 2)])


def overlays(box, S, D, folder, stem):
    """Copies of the parts that do the work (arms and bumps, dimples, ribs and grooves), drawn over the parts and
    highlighted while they act. Returns the file names written."""
    fl = box.floor
    y0, y1 = ARM_B
    yb = y1 - 2.0
    sl = S ^ zone(-1, yb - 3, WALL + 0.01, yb + 3, fl - 0.5, fl + HD + 1)
    dl = D ^ zone(X0 - 1.5, y0 - 0.5, X0 + SIDE + 0.01, y1 + SLOT + 0.5, -1, 80)
    save_raw(dl, folder / "_assembly" / f"{stem}_drawer-latch.stl", -fl)
    save_raw(sl, folder / "_assembly" / f"{stem}_sleeve-latch.stl")
    out = dict(drawer="_assembly/" + f"{stem}_drawer-latch.stl", sleeve="_assembly/" + f"{stem}_sleeve-latch.stl")
    xs = (WS * 0.25, WS * 0.75)
    ribs_ = S ^ add([ext(rect(x - 3.5, -1, x + 3.5, box.ls + 1), box.hs - 0.01, box.hs + 3) for x in xs])
    grv = S ^ add([ext(rect(x - 4.5, -1, x + 4.5, box.ls + 1), -0.5, RIB[2] + RIB_CLR + 0.6) for x in xs])
    save_raw(ribs_, folder / "_assembly" / f"{stem}_ribs.stl")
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
