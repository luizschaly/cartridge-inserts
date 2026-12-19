"""The cartridge slider's geometry: a 50-round box made of a sleeve and a click drawer, for any caliber of the
cartridge inserts. Used by generator/build.py here and by the foam cartridge slider's.

The drawer is a tray with our hexagonal holes (the cartridge inserts' hole: 1.0 mm over the rim, 45 % of the round
deep, flats facing the sides, round opening in the floor) in 10 staggered rows of 5, at the cartridge inserts' pitch. The
sleeve has our chamfered edges, 0.8 mm flutes and lettering, and a mouth at its open end. A sealing front clicks onto the
drawer's plate once and stays there (two hooks): it carries the caliber name and a finger pull to pull the drawer out
by (nothing sticks out at the sides: the box is as wide as the sleeve), and seals inside the mouth with a self-adhesive
closed-cell foam strip in a channel round its skirt, so the silica cassette dries a closed box. Two low rails along the sleeve floor run in grooves under the drawer and carry the cassette.

Coordinates of the assembled box: x across, y along (the open end at y = 0, the closed end at y = LS), z up. The drawer's
front plate sits in front of y = 0. The sleeve prints standing on its closed end; its STL is stored in that pose and
config.json shows it laid down with "stand": true. The drawer prints flat, as assembled.

The design is concept D of prototype C1 with prototype C2-A's sealing front (both in the repository's history): two arms
in the drawer's sides carry small bumps that drop into dimples in the sleeve walls when the drawer is shut (it clicks
shut), and two ribs on the roof with two grooves underneath keep stacked boxes in line. The foam drawer adds a recess
over the holes for a drop-in foam pad.

Why the seal is on a separate front and not the drawer's own plate: the drawer prints flat, so a seal channel round its
plate would cross the plate's bottom edge, on the bed. The front prints face down and its seal runs all the way round.

Every number below marked "assumption" is an engineering choice, not a measured one: print the fit test first.
"""
import json
import sys
from pathlib import Path

PROD = Path(__file__).resolve().parent.parent                       # products/cartridge-slider
ROOT = PROD.parent.parent
sys.path.insert(0, str(PROD.parent / "foam-cartridge-inserts" / "generator"))
import common as F                                                   # noqa: E402  (also puts the cartridge inserts generator on the path)
from common import JoinType, Manifold, ext, union                    # noqa: E402
import geometry as G                                                 # noqa: E402
from geometry import PLA, add, grams, poly, rect, save               # noqa: E402

# ---------------------------------------------------------------- sizes
CI_CFG = json.loads((ROOT / "products" / "cartridge-inserts" / "config.json").read_text())
CI_CALS = next(iter(CI_CFG["versions"].values()))["calibers"]   # the current version
# ---------------------------------------------------------------- the module
# Every box is one module: the .308 Win box, which sets it (its 50 rounds in 10 staggered rows of 5 at the cartridge
# inserts' .308 pitch), is the full module. Every caliber's box has the module's width and depth exactly, and its
# height or half of it (the power-of-two steps: 1, 1/2, 1/4 ...; the smallest that holds the round), so any mix of
# boxes stacks and joins side by side: two half-height boxes are one full-height box. Widths: no caliber fits 50 rounds
# in half the width (the hole walls at least WALL_MIN), so every box is full width.
REF_CID = "308-win"
COLS, ROWS = 5, 10                                     # the .308's: 10 rows of 5, every other row offset half a pitch
# per caliber: rows, holes per row, and whether the offset rows have one hole fewer. The default is the .308's
# arrangement; the holes spread evenly over the module's drawer.
LAYOUTS = {"22-lr": (20, 5, False),                    # 100 rounds: the same rows of 5, twice as many rows
           "45-acp": (11, 5, True)}                    # 50 rounds: rows of 5 don't fit the width with walls >= WALL_MIN
WALL_MIN = 1.72                                        # thinnest wall between holes: the 9mm's in the cartridge inserts
HEAD_MIN = 0.5                                         # least room over the round's maximum overall length (assumption)


def hex_wall(px, py, af):
    """The thinnest wall between hexagonal holes (flats facing x) at this pitch: neighbours in a row, in the next row
    (offset half a pitch) and two rows on. Separating-axis gap over the three flat normals."""
    normals = [(1.0, 0.0), (0.5, 3 ** 0.5 / 2), (-0.5, 3 ** 0.5 / 2)]
    return min(max(abs(dx * nx + dy * ny) for nx, ny in normals) - af for dx, dy in ((px, 0), (px / 2, py), (0, 2 * py)))


def set_caliber(cid):
    """Size everything below for one caliber of the cartridge inserts: its hole and block height, in the module."""
    global CID, INS, CAL, PX, PY, AF, AC, BLOCK_W, BLOCK_L, WD, LD, HD, WS, C_DRAWER, NROWS, NCOLS, ALT
    ref = next(c for c in CI_CALS if c["id"] == REF_CID)
    rcal = G.caliber(ref)
    rpx, rpy = ref["layout"]["pitch_x_y"]
    BLOCK_W = (COLS - 0.5) * rpx + rcal["d"]            # the module's hole block across (79.65) ...
    BLOCK_L = (ROWS - 1) * rpy + rcal["d"] * 2 / 3 ** 0.5   # ... and along (143.24)
    WD = BLOCK_W + 2 * SIDE                            # drawer width
    LD = FRONT_GAP + BLOCK_L + REAR                    # drawer body length (inside the sleeve)
    WS = WD + 2 * (CLR + WALL)                         # sleeve outside width
    CID = cid
    INS = next(c for c in CI_CALS if c["id"] == cid)
    CAL = G.caliber(INS)                                # 9mm: d 10.96, depth 13.36, H 14.96, oal 29.69, floor 1.6
    AF, AC = CAL["d"], CAL["d"] * 2 / 3 ** 0.5         # hex across flats (x), across corners (y)
    NROWS, NCOLS, ALT = LAYOUTS.get(cid, (ROWS, COLS, False))
    PX = (BLOCK_W - AF) / (NCOLS - 1 if ALT else NCOLS - 0.5)   # spread over the block (the .308: its own pitch)
    PY = (BLOCK_L - AC) / (NROWS - 1)
    if cid == REF_CID:
        PX, PY = rpx, rpy                              # the module's own: exactly, not to the last digit of the spread
    assert hex_wall(PX, PY, AF) >= WALL_MIN - 1e-9, (cid, PX, PY, hex_wall(PX, PY, AF))
    HD = CAL["H"]                                      # drawer height = the inserts' hole block height (9mm: 14.96)
    C_DRAWER = INS["color"]


WALL = 2.0          # sleeve walls, roof, floor and closed end (assumption)
CLR = 0.3           # drawer to sleeve, per side and over the drawer (assumption for a 0.4 mm nozzle)
SIDE = 3.8          # drawer side walls: 1.6 arm + 1.0 slot + 1.2 to the holes (the arm needs the room)
FRONT_GAP = 1.6     # drawer: front plate to the first hole
REAR = 2.0          # drawer: last hole to the rear face
PLATE = 4.0         # drawer front plate thickness
REAR_CLR = 0.5      # drawer rear face to the sleeve's closed end
BAY = 0.0           # silica bay: the sleeve this much longer behind the drawer (set by the builder)
HEAD = 1.2          # room between the rounds' tips and the roof: the .308's, which sets the module height (assumption)
CH = 2.0            # sleeve outer edge chamfer (along y)

X0 = WALL + CLR                                        # drawer's left face

# latches (assumptions; the coupons are there to tune them)
ARM_T, SLOT = 1.6, 1.0
BUMP = 0.6          # the bump stands this far out of the drawer side: slides with BUMP - CLR = 0.3 mm of arm flex
DIMPLE = 0.6        # ... and drops into a 0.6 mm groove in the sleeve wall when shut
ARM_B = (13.0, 39.0)    # the arm along y (root, free end), near the front: it only rubs in the last 26 mm of travel
RIB = (5.0, 3.0, 1.0)    # rib base, top, height (y runs along the box)
RIB_CLR = 0.3
FLOOR_D = 2.8       # the floor: thicker over the grooves
PAD_INSET = 3.6     # foam drawer: the recess this far in from the drawer sides

# the seal (prototype C2-A; assumptions: print the fit test and the seal test first)
POCKET = 14.0       # the mouth: the sleeve this much longer in front of the drawer's plate
LEAD = 0.8          # lead-in chamfer at the mouth
FACE_T = 2.4        # sealing front: face thickness
GAP = 0.4           # ... its skirt to the sleeve's bore, per side
PULL = (11.0, 3.5, 30.0)   # ... finger pull in its face: opening tall, undercut behind the lip above it, widest (assumptions)
PULL_WALL = 1.2     # ... the pull's walls behind the face
PLATE_IN = 0.3      # drawer plate to the bore, per side (the drawer's own clearance)
FOAM = (6.0, 3.0)   # self-adhesive closed-cell foam strip, wide x thick (a common weatherstrip size)
CHAN_D = 1.7        # its channel's depth: the strip stands FOAM[1] - (GAP + CHAN_D) = 0.9 mm proud of the bore (30 %)
SKIRT = 3.0         # skirt wall
HOOK = (1.6, 8.0)   # hooks: arm thickness (x, the way it flexes), height
BARB = 0.8          # the barb stands this far out of the arm: the arm flexes this much going through the plate
HOOK_CLR = 0.25     # hook to slot, barb to the plate's back, skirt to the plate's front
SKIRT_END = -PLATE - HOOK_CLR                          # the front's play on the drawer: 2 x HOOK_CLR along the box
CUP_IN = 4.0        # seal test cup: room behind y = 0 for the front's hooks (they reach 1.45 mm), then a WALL back
# floor rails, in grooves under the drawer's side walls; the silica cassette rides on them
RAIL = (2.6, 1.4, 0.6)   # base, top, height (45 degree flanks)
RAIL_CLR = 0.15     # rail to groove, per flank and over the rail: less than CLR, so the rails steer the drawer
RAIL_RAMP = 3.0     # the rails start at the drawer plate's front with a ramp this long
# side joint: boxes join side by side, a dovetail rail on the right side sliding into a channel on the left side of the
# next box (assumptions; the same height for every caliber, so mixed calibers join too)
DOVE = (2.5, 5.0, 8.0)  # rail: stands out, neck (at the wall), tip
DOVE_CLR = 0.2          # rail to channel, per side
DOVE_Z = 8.5            # its centre over the table
DOVE_LIP = 2.0          # the channel's lips over the rail's tip
DOVE_BACK = 0.8         # the channel block behind the rail's tip
DOVE_SEG = 30.0         # the rail in two pieces this long, at the front and the back (less to slide)
DOVE_Q = DOVE[0] + DOVE_CLR + DOVE_BACK                # the channel block stands out this far: boxes this far apart
# accessories, the same for every caliber (the module's footprint, the joint at one height): a stack base and the covers
# for a row's two open ends (assumptions)
BASE_T = 2.4            # stack base plate thickness; the roof's ribs stand on it
COVER_T = WALL          # channel cover: the plate over the channel's mouth
REF_CAL = G.caliber(next(c for c in CI_CALS if c["id"] == REF_CID))
set_caliber("9mm-luger")

C_SLEEVE, C_ROUND = "#7E8A94", "#C9A54C"
C_FRONT, C_STRIP = "#5E6B75", "#1E2328"


def along_y(cs, y0, y1):
    """A cross-section drawn in (x, z), extruded along y from y0 to y1."""
    return Manifold.extrude(cs, y1 - y0).rotate((90, 0, 0)).translate((0, y1, 0))


def along_x(cs, x0, x1):
    """A cross-section drawn in (y, z), extruded along x from x0 to x1."""
    return Manifold.extrude(cs, x1 - x0).transform([[0, 0, 1, x0], [1, 0, 0, 0], [0, 1, 0, 0]])


def mirror_box(m, xc):
    """Mirror a cutter or feature across x = xc (the box's centre line)."""
    return m.mirror((1, 0, 0)).translate((2 * xc, 0, 0))


def holes():
    """Hole centres, front row first, in drawer coordinates (= assembled, drawer shut)."""
    pts = []
    for r in range(NROWS):
        y = FRONT_GAP + AC / 2 + r * PY
        x0 = X0 + SIDE + AF / 2 + (PX / 2 if r % 2 else 0.0)
        pts += [(x0 + i * PX, y) for i in range(NCOLS - (1 if ALT and r % 2 else 0))]
    return pts


def front_label():
    """What the sealing front says: the caliber and how many rounds the drawer holds."""
    return f"{INS['label']} · {len(holes())}"


def layout_text():
    """The arrangement in words: "10 staggered rows of 5", "11 staggered rows of 5 and 4"."""
    return f"{NROWS} staggered rows of {NCOLS}" + (f" and {NCOLS - 1}" if ALT else "")


def hole_cutters(pts, z0):
    d = G.Design(cal=CAL, outline=None, notches=None, holes=pts)
    one = G.hole_cutter(d)                               # hex, 0.6 top chamfer, round opening in the floor
    return add([one.translate((x, y, z0)) for x, y in pts])


# ---------------------------------------------------------------- the box
class Box:
    def __init__(self):
        self.floor = FLOOR_D
        hs_ref = self.floor + round(REF_CAL["floor"] + REF_CAL["oal"] + HEAD - 0.01, 1) + WALL   # the module: 78.7
        need = self.floor + CAL["floor"] + CAL["oal"] + HEAD_MIN + WALL
        self.module_h = max(k for k in range(5) if hs_ref / 2 ** k >= need)   # height 1 / 2^k of the module
        self.hs = hs_ref / 2 ** self.module_h
        self.hin = self.hs - self.floor - WALL              # inside height over the floor
        self.head = self.hin - CAL["floor"] - CAL["oal"]    # room over the round's maximum length
        self.bay = BAY
        self.ls = LD + REAR_CLR + self.bay + WALL

    # sleeve ----------------------------------------------------------
    def sleeve(self):
        hs, ls, fl = self.hs, self.ls, self.floor
        body = along_y(G.chamfer_rect(WS, hs, CH), 0, ls)
        inner_end = ls - WALL
        body -= along_y(rect(WALL, fl, WS - WALL, fl + self.hin), -1, inner_end)
        body -= add(self.flutes())
        body -= self.roof_label()
        body += along_y(G.chamfer_rect(WS, hs, CH) - self.bore(), -POCKET, 0.5)          # the mouth
        body -= self.lead_in()
        return body + self.rails()

    def dovetail(self):
        """The side joint: (rail, channel block, channel) in sleeve coordinates. The rail stands out of the right side in
        two pieces; the channel block stands out of the left side, its channel open at the back and closed at the front
        by a 45 degree end (the sleeve prints standing on its closed end: no bridge), which stops the next box's rail with
        the fronts in line. The rail pieces' ends are 45 degrees too (they find the channel, and print without overhang). All
        along y: upright in print."""
        P, n, t = DOVE
        c, zc, q = DOVE_CLR, DOVE_Z, DOVE_Q
        assert zc + t / 2 + c + DOVE_LIP + 0.6 < self.hs / 2 + 0.5, (CID, self.hs)   # under the flutes
        prof = poly([(WS - 0.01, zc - n / 2), (WS + P, zc - t / 2), (WS + P, zc + t / 2), (WS - 0.01, zc + n / 2)])
        root = rect(WS - 0.01, zc - n / 2, WS + 0.01, zc + n / 2)
        y_c = -POCKET + 1.0                                  # the channel's end at the face (its 45 degree end from here)
        y_r = y_c + c                                        # the rail's front: on the channel's end, fronts in line

        def seg(y0, y1):                                     # 45 degrees at both ends: no overhang either way up
            return (Manifold.batch_hull([along_y(root, y0, y0 + 0.01), along_y(prof, y0 + P, y0 + P + 0.01)]) + along_y(prof, y0 + P, y1 - P)
                    + Manifold.batch_hull([along_y(prof, y1 - P - 0.01, y1 - P), along_y(root, y1 - 0.01, y1)]))
        y_end = self.ls - 1.0
        rail = seg(y_r, y_end) if y_end - y_r < 2 * DOVE_SEG + 10 else seg(y_r, y_r + DOVE_SEG) + seg(y_end - DOVE_SEG, y_end)
        h0 = zc - t / 2 - c - DOVE_LIP
        block = along_y(G.chamfer_rect(q + 1.0, t + 2 * c + 2 * DOVE_LIP, 0.6, -q, h0), -POCKET, self.ls)
        x0 = -q                                              # the block's face: the neighbour's wall
        cav = poly([(x0 - 1, zc - n / 2 - c), (x0, zc - n / 2 - c), (x0 + P + c, zc - t / 2 - c), (x0 + P + c, zc + t / 2 + c),
                    (x0, zc + n / 2 + c), (x0 - 1, zc + n / 2 + c)])
        mouth = rect(x0 - 1, zc - n / 2 - c, x0 + 0.01, zc + n / 2 + c)
        flare = cav.offset(0.5, JoinType.Miter)
        chan = (Manifold.batch_hull([along_y(mouth, y_c, y_c + 0.01), along_y(cav, y_c + P + c, y_c + P + c + 0.01)])
                + along_y(cav, y_c + P + c, self.ls + 1)
                + Manifold.batch_hull([along_y(cav, self.ls - 0.6, self.ls - 0.59), along_y(flare, self.ls + 0.01, self.ls + 1)]))
        return rail, block, chan

    def bore(self):
        return rect(WALL, self.floor, WS - WALL, self.floor + self.hin)

    def lead_in(self):
        return Manifold.batch_hull([along_y(self.bore().offset(LEAD, JoinType.Miter), -POCKET - 1, -POCKET),
                                    along_y(self.bore(), -POCKET + LEAD, -POCKET + LEAD + 0.01)])

    def rail_xs(self):
        return (X0 + SIDE / 2, X0 + WD - SIDE / 2)        # under the drawer's side walls

    def rails(self):
        """Two rails along the floor from the drawer plate's front to the closed end, a ramp at their front."""
        b, t, h = RAIL
        fl, y0, y1 = self.floor, -PLATE, self.ls - WALL + 0.01
        out = []
        for x in self.rail_xs():
            prof = poly([(x - b / 2, fl - 0.01), (x + b / 2, fl - 0.01), (x + t / 2, fl + h), (x - t / 2, fl + h)])
            flat = poly([(x - b / 2, fl - 0.01), (x + b / 2, fl - 0.01), (x + b / 2, fl + 0.001), (x - b / 2, fl + 0.001)])
            out += [Manifold.batch_hull([along_y(flat, y0, y0 + 0.01), along_y(prof, y0 + RAIL_RAMP, y0 + RAIL_RAMP + 0.01)]),
                    along_y(prof, y0 + RAIL_RAMP, y1)]
        return add(out)

    def grooves(self):
        """The rails' grooves under the drawer (plate included), RAIL_CLR round the rail, with a 45 degree peaked roof
        (the drawer prints flat: no bridge)."""
        b, t, h = RAIL
        c, fl = RAIL_CLR, self.floor
        return add([along_y(poly([(x - b / 2 - c, fl - 1), (x + b / 2 + c, fl - 1), (x + b / 2 + c, fl), (x + t / 2 + c, fl + h + c),
                                  (x, fl + h + t / 2 + 2 * c), (x - t / 2 - c, fl + h + c), (x - b / 2 - c, fl)]), -PLATE - 1, LD + 1)
                    for x in self.rail_xs()])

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
        """Drawer, shut, in assembled coordinates (bottom at z = floor): the hole block, a plate that fills the sleeve's
        opening (PLATE_IN all round) with two slots for the sealing front's hooks, and the rails' grooves underneath."""
        fl = self.floor
        body = G.prism(G.chamfer_rect(WD, LD + 1, 1.5, X0, -1), fl, fl + HD, top=("chamfer", 1.0), bottom=("chamfer", 0.6))
        plate = along_y(G.chamfer_rect(WD, self.hin - PLATE_IN, 1.0, X0, fl), -PLATE, 0)
        _, slots = self.hooks()
        return add([body, plate]) - hole_cutters(holes(), fl) - slots - self.grooves()

    # sealing front ----------------------------------------------------
    def hooks(self):
        """The front's two hooks (assembled) and their slots in the drawer's plate. They sit above the drawer's hole
        block, a quarter of the way in from each side, where there's nothing behind the plate: each is an arm from the
        front's face to 1.45 mm behind the plate, with a barb on its outer side whose square face catches on the plate's
        back. It flexes BARB going through its slot, which has a 45 degree peaked top (the drawer prints flat: no bridge).
        Returns (hooks, slots)."""
        fl, c, (t, h) = self.floor, HOOK_CLR, HOOK
        z0 = fl + HD + 1.0
        z1 = z0 + h
        assert z1 + c < fl + self.hin - GAP - SKIRT - 0.5, (CID, z1)   # under the skirt's top wall
        out, slots = [], []
        for g, s in ((X0 + WD / 4, -1), (X0 + WD * 3 / 4, 1)):
            arm = rect(g - t / 2, -POCKET - 0.5, g + t / 2, c + 0.4 + BARB)
            e, i = g + s * t / 2, g - s * t / 2               # the arm's outer and inner faces
            barb = poly([(e, c), (e + s * BARB, c), (e + s * BARB, c + 0.4), (e, c + 0.4 + BARB)])
            out.append(ext(arm + barb, z0, z1))
            lo, hi = sorted((e + s * c, i - s * (BARB + c)))  # the arm and room to flex BARB inwards; the barb at rest
            top = z1 + c                                      # sits outside it, behind the plate
            slots.append(along_y(poly([(lo, z0 - c), (hi, z0 - c), (hi, top), ((lo + hi) / 2, top + (hi - lo) / 2), (lo, top)]), -PLATE - 1, 0.01))
        return add(out), add(slots)

    def layout(self):
        """Where the finger pull and the caliber go on the front: (pull bottom a, its opening's top b, label centre,
        label height). Pull and label are centred on the face as a group, the pull's walls inside the skirt."""
        hs, fl = self.hs, self.floor
        o, u, _ = PULL
        hh = o + u                                         # the pull's height behind the face
        lab = min(8.0, hs - CH - fl - 5.0 - hh - 2.0)      # the label above it, 2 mm clear of the lip
        a = max(fl + 5.0, (fl + hs) / 2 - (hh + 2.0 + lab) / 2)
        top = fl + self.hin - GAP - SKIRT                  # the inside of the skirt
        assert a - PULL_WALL > fl + GAP + SKIRT + 0.2 and a + hh + PULL_WALL < top - 0.2 and lab >= 5.0, (CID, a, lab)
        return a, a + o, a + hh + 2.0 + lab / 2, lab

    def pull(self):
        """The finger pull: an opening through the face with an undercut behind the lip above it, for a fingertip to
        hook behind and pull. Behind the face its walls close at 45 degrees (it prints face down: no bridge), between the
        hooks (clear of them flexed). Returns (cavity, walls)."""
        a, b, _, _ = self.layout()
        o, u, wmax = PULL
        t, yf = PULL_WALL, -POCKET - FACE_T                # the front's face
        hw = min(wmax / 2, WD / 4 - HOOK[0] / 2 - BARB - 1.0 - t)   # the hooks' inner faces, flexed, 1 mm and the wall clear
        hh = o + u
        yb = yf + FACE_T                                   # the face's back
        tri = poly([(yb, a), (yb, a + hh), (yb + hh / 2, a + hh / 2)])
        hole = rect(yf - 1, a, yb + 0.01, b)
        x0, x1 = WS / 2 - hw, WS / 2 + hw
        cav = along_x(tri, x0, x1) + along_x(hole, x0, x1)
        walls = along_x(tri.offset(t, JoinType.Miter) ^ rect(yb - 0.01, -100, 100, 300), x0 - t, x1 + t)
        return cav, walls

    def face(self):
        """The front's face: the sleeve's end from the floor up (as the drawer: it stands on the table with it), 0.6 mm
        chamfer round the front, the caliber and the round count ("9MM · 50") engraved 0.6 mm deep above the finger pull,
        8 mm clear of the sides (it prints face down: the letters are in its bed face)."""
        hs, fl = self.hs, self.floor
        cs = G.chamfer_rect(WS, hs, CH) ^ rect(-1, fl, WS + 1, hs + 1)
        f = G.prism(cs, 0, FACE_T, top=("chamfer", 0.6)).rotate((90, 0, 0)).translate((0, -POCKET, 0))   # z = FACE_T -> the front
        _, _, zl, lab = self.layout()
        txt = G.text2d(front_label(), lab, max_w=WS - 16).translate((WS / 2, zl))
        return f - along_y(txt, -POCKET - FACE_T - 1, -POCKET - FACE_T + 0.6)

    def front(self):
        """The sealing front, assembled: face, a skirt SKIRT thick into the mouth with a CHAN_D deep channel for the
        foam strip (its far wall 45 degrees: it prints face down), and the hooks. Returns (front, strip uncompressed)."""
        out = self.bore().offset(-GAP, JoinType.Miter)
        y0 = -POCKET + 0.4
        y1 = y0 + FOAM[0] + 0.2
        solid = along_y(out, -POCKET - 0.01, SKIRT_END)
        floor_cs = out.offset(-CHAN_D, JoinType.Miter)
        core = add([along_y(floor_cs, y0 - 1, y1 + 0.01),
                    Manifold.batch_hull([along_y(floor_cs, y1, y1 + 0.01), along_y(out, y1 + CHAN_D, y1 + CHAN_D + 1)])])
        chan = along_y(out.offset(1, JoinType.Miter), y0, y1 + CHAN_D) - core
        skirt = (solid - chan) - along_y(out.offset(-SKIRT, JoinType.Miter), -POCKET, SKIRT_END + 1)
        strip = along_y(floor_cs.offset(FOAM[1], JoinType.Miter) - floor_cs, y0 + 0.1, y0 + 0.1 + FOAM[0])
        cav, walls = self.pull()
        return self.face() + skirt + walls + self.hooks()[0] - cav, strip

    def seal_cup(self):
        """The seal test cup: the sleeve's mouth (POCKET + CUP_IN long, with the lead-in) closed by a WALL back."""
        ln, hs = CUP_IN, self.hs
        m = along_y(G.chamfer_rect(WS, hs, CH) - self.bore(), -POCKET, ln) + along_y(G.chamfer_rect(WS, hs, CH), ln, ln + WALL)
        txt = G.text2d("SEAL TEST", 5.0, max_w=40).translate((WS / 2, hs / 2))   # on the back, read from behind
        back = along_y(txt.mirror((1, 0)).translate((WS, 0)), ln + WALL - 0.6, ln + WALL + 1)
        return m - self.lead_in() - back, ln + WALL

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
    box.no_joint = S                                   # the fit-test piece is cut from this
    rail, block, chan = box.dovetail()
    S = S + rail + block - chan

    # ---- checks
    for nm, part in (("sleeve", S), ("drawer", D)):
        assert components(part) == 1, (nm, components(part))
    rep["shut_overlap_mm3"] = round((S ^ D).volume(), 3)
    assert rep["shut_overlap_mm3"] < 0.01, rep
    rz = box.rounds_z()
    rep["rounds_to_roof_mm"] = round(box.floor + box.hin - (rz + CAL["oal"]), 2)
    assert rep["rounds_to_roof_mm"] >= HEAD_MIN, rep
    rep["stacked_overlap_mm3"] = round((S ^ S.translate((0, 0, box.hs))).volume(), 3)
    assert rep["stacked_overlap_mm3"] < 0.01, rep
    side_checks(box, S, rep)
    sp = stand_pose(S, box.ls)
    b = sp.bounding_box()
    rep["sleeve_print_mm"] = [round(b[3] - b[0], 1), round(b[4] - b[1], 1), round(b[5] - b[2], 1)]
    bd = D.bounding_box()
    rep["drawer_print_mm"] = [round(bd[3] - bd[0], 1), round(bd[4] - bd[1], 1), round(bd[5] - bd[2], 1)]
    assert max(rep["sleeve_print_mm"][:2] + rep["drawer_print_mm"][:2]) <= 180 and rep["sleeve_print_mm"][2] <= 180, rep
    rep["box_mm"] = [round(WS + DOVE[0] + DOVE_Q, 1), round(box.ls + POCKET + FACE_T, 1), round(box.hs + RIB[2], 1)]
    rep["layout"] = dict(rows=NROWS, per_row=NCOLS, alternate=ALT, pitch_mm=[round(PX, 3), round(PY, 3)],
                         thinnest_wall_mm=round(hex_wall(PX, PY, AF), 2), rounds=len(holes()), head_mm=round(box.head, 2))
    assert box.head >= HEAD_MIN - 1e-9, rep["layout"]
    rep["sleeve_g"], rep["drawer_g"] = grams(S, PLA), grams(D, PLA)
    rails = box.rails()                                # the rails steer: the drawer moved sideways less than CLR hits them
    rep["rails_steer_mm3"] = round((rails ^ D.translate((RAIL_CLR + 0.05, 0, 0))).volume(), 2)
    assert rep["rails_steer_mm3"] > 0.5 and (rails ^ D).volume() < 0.01, rep
    box.front, box.strip = seal_checks(box, S, D, D - bump, rep)
    rep["module"] = module_check(box, S, box.front)
    return box, S, D, rep


def module_check(box, S, front):
    """The box as built, measured: its whole outline (sleeve, ribs, side joint, front) less the parts that nest into the
    next box (the side rail into the neighbour's gap, the ribs into the grooves of the box above): the module it fills.
    The width and depth are the module's; the height is the module's over a power of two."""
    b = (S + front).bounding_box()
    out = dict(width_mm=round(b[3] - b[0] - DOVE[0], 3), depth_mm=round(b[4] - b[1], 3), height_mm=round(b[5] - b[2] - RIB[2], 3),
               outline_mm=[round(b[3] - b[0], 3), round(b[4] - b[1], 3), round(b[5] - b[2], 3)],
               width_factor="1", height_factor="1" if box.module_h == 0 else f"1/{2 ** box.module_h}")
    out["width_mm_expected"] = round(WS + DOVE_Q, 3)
    assert abs(out["width_mm"] - out["width_mm_expected"]) < 1e-3 and abs(out["height_mm"] - box.hs) < 1e-3, out
    return out


def side_checks(box, S, rep):
    """Two boxes side by side: the next box (to the right, DOVE_Q apart) slides on from the front without touching and
    stops with the fronts in line; once on, it can't come away sideways or up, or go further back."""
    pitch = WS + DOVE_Q
    nxt = S.translate((pitch, 0, 0))
    rep["row_pitch_mm"] = round(pitch, 2)
    rep["side_joint_overlap_mm3"] = max(round((S ^ nxt.translate((0, -dy, 0))).volume(), 3) for dy in range(0, int(box.ls + POCKET) + 6, 5))
    assert rep["side_joint_overlap_mm3"] < 0.01, rep
    held = {k: round((S ^ nxt.translate(v)).volume(), 2) for k, v in
            (("apart", (0.5, 0, 0)), ("up", (0, 0, 0.5)), ("down", (0, 0, -0.5)), ("back", (0, 0.5, 0)))}
    rep["side_joint_held_mm3"] = held
    assert min(held.values()) > 0.5, held
    rep["side_joint_clearance_mm"] = DOVE_CLR


def seal_checks(box, S, D, plain, rep):
    """The sealing front and its checks: it clears the sleeve, the drawer and the rounds; the foam strip closes the whole
    perimeter; the hooks pass their slots flexed and catch when pulled; the skirt stops on the plate when pushed; the
    drawer with its front comes out through the mouth (plain: the drawer without its click bumps, which flex); boxes stack
    with their fronts on. Returns (front, strip)."""
    front, strip = box.front_parts = box.front()
    hk, _ = box.hooks()
    fl = box.floor
    assert components(front) == 1, components(front)
    rounds = F.stand_in_rounds(CAL, holes(), fl + CAL["floor"])
    for k, m in (("sleeve", S), ("drawer", D), ("rounds", rounds), ("strip", strip)):
        rep[f"front_{k}_overlap_mm3"] = round((front ^ m).volume(), 3)
        assert rep[f"front_{k}_overlap_mm3"] < 0.01, (k, rep)
    reach = FOAM[1] - GAP - CHAN_D
    ring = box.bore().offset(reach - 0.02, JoinType.Miter) - box.bore().offset(-GAP - SKIRT + 0.02, JoinType.Miter)
    ym = -POCKET + 0.5 + FOAM[0] / 2
    rep["foam_reach_mm"], rep["foam_squeeze_pct"] = round(reach, 2), round(100 * reach / FOAM[1])
    rep["foam_seal_gap_mm3"] = round((along_y(ring, ym - 0.05, ym + 0.05) - front - strip).volume(), 4)
    assert rep["foam_seal_gap_mm3"] < 1e-3, rep
    rep["barb_catch_mm"], rep["hook_flex_mm"] = round(BARB - HOOK_CLR, 2), BARB
    rep["barbs_catch_pulled_mm3"] = round((D ^ hk.translate((0, -2 * HOOK_CLR - 0.1, 0))).volume(), 2)
    rep["skirt_stops_pushed_mm3"] = round((D ^ front.translate((0, HOOK_CLR + 0.1, 0))).volume(), 2)
    assert rep["barbs_catch_pulled_mm3"] > 0.5 and rep["skirt_stops_pushed_mm3"] > 0.5, rep
    flexed = add([h.translate((BARB if h.bounding_box()[0] < WS / 2 else -BARB, 0, 0)) for h in hk.decompose()])
    rep["flexed_hooks_through_slots_mm3"] = round((D ^ flexed).volume(), 3)
    assert rep["flexed_hooks_through_slots_mm3"] < 0.01, rep
    cav, walls = box.pull()
    rep["pull_cuts_hooks_mm3"] = round((cav ^ hk).volume(), 3)
    rep["flexed_hooks_to_pull_mm3"] = round((flexed ^ walls).volume(), 3)
    assert rep["pull_cuts_hooks_mm3"] < 0.01 and rep["flexed_hooks_to_pull_mm3"] < 0.01, rep
    pb = cav.bounding_box()
    rep["pull_mm"] = [round(pb[3] - pb[0], 1), PULL[0], PULL[1]]           # opening wide, tall; undercut
    cup, _ = box.seal_cup()
    rep["front_in_cup_overlap_mm3"] = round((cup ^ front).volume(), 3)     # the front alone, pushed in to its face
    assert rep["front_in_cup_overlap_mm3"] < 0.01, rep
    rep["hook_arm_strain_pct"] = round(100 * 1.5 * HOOK[0] * BARB / (POCKET + HOOK_CLR + 0.4) ** 2, 2)   # cantilever root
    unit = plain + front
    rep["drawer_out_overlap_mm3"] = max(round((S ^ unit.translate((0, -dy, 0))).volume(), 3) for dy in range(0, int(LD + POCKET) + 6, 5))
    assert rep["drawer_out_overlap_mm3"] < 0.01, rep
    boxf = S + front
    rep["stacked_with_fronts_overlap_mm3"] = round((boxf ^ boxf.translate((0, 0, box.hs))).volume(), 3)
    assert rep["stacked_with_fronts_overlap_mm3"] < 0.01, rep
    assert abs(front.bounding_box()[2] - D.bounding_box()[2]) < 0.01            # the front stands level with the drawer
    rep["rail_flank_clearance_mm"] = RAIL_CLR
    rep["front_g"] = grams(front, PLA)
    rep["strip_length_mm"] = round(2 * sum(box.bore().offset(-GAP - CHAN_D, JoinType.Miter).bounds()[2:]) -
                                   2 * sum(box.bore().offset(-GAP - CHAN_D, JoinType.Miter).bounds()[:2]))
    return front, strip


def accessories(box, S, front):
    """The stack base and the row end covers, assembled to box (sleeve coordinates), with their checks.

    base:          a plate under the box's footprint (front included) with the roof's two ribs on it: the bottom box of a
                   stack sits on it with its grooves over the ribs, as on another box.
    rail cover:    a strip with the side channel (the channel block of the next box, cut off at the sleeve's side): slides
                   onto the rail of the last box in a row from the front, and stops with the fronts in line.
    channel cover: the side rail on a COVER_T plate that closes the channel's mouth: slides into the channel of the first
                   box in a row from the back (the channel is open there) until the channel's closed front end stops it.
    Returns {name: (part assembled, part in its print pose)} and the checks."""
    rib, _ = ribs(box)
    y0 = -POCKET - FACE_T
    plate = G.prism(G.rrect(WS, box.ls - y0, 2.0, 0, y0), -BASE_T, 0.0, top=("chamfer", 0.6), bottom=("chamfer", 0.6))
    base = plate + rib.translate((0, 0, -box.hs))
    rail, block, chan = box.dovetail()
    pitch = WS + DOVE_Q
    rail_cover = ((block - chan) ^ ext(rect(-50, -100, 0, 400), -10, 200)).translate((pitch, 0, 0))
    h0, bh = DOVE_Z - DOVE[2] / 2 - DOVE_CLR - DOVE_LIP, DOVE[2] + 2 * DOVE_CLR + 2 * DOVE_LIP
    back = along_y(G.chamfer_rect(COVER_T, bh, 0.6, -DOVE_Q - COVER_T, h0), -POCKET, box.ls)
    chan_cover = rail.translate((-pitch, 0, 0)) + back
    rep = {}
    for nm, m in (("base", base), ("rail_cover", rail_cover), ("channel_cover", chan_cover)):
        assert components(m) == 1, nm
        rep[f"{nm}_overlap_mm3"] = round((m ^ (S + front)).volume(), 3)
        assert rep[f"{nm}_overlap_mm3"] < 0.01, (nm, rep)
    held = lambda m, moves: {k: round((S ^ m.translate(v)).volume(), 2) for k, v in moves}
    rep["base_held_mm3"] = held(base, (("left", (-0.5, 0, 0)), ("right", (0.5, 0, 0)), ("forward", (0, -0.5, 0)), ("back", (0, 0.5, 0))))
    rep["rail_cover_held_mm3"] = held(rail_cover, (("apart", (0.5, 0, 0)), ("up", (0, 0, 0.5)), ("down", (0, 0, -0.5)), ("back", (0, 0.5, 0))))
    rep["channel_cover_held_mm3"] = held(chan_cover, (("apart", (-0.5, 0, 0)), ("up", (0, 0, 0.5)), ("down", (0, 0, -0.5)), ("forward", (0, -0.5, 0))))
    for k in ("base_held_mm3", "rail_cover_held_mm3", "channel_cover_held_mm3"):
        assert min(rep[k].values()) > 0.5, (k, rep[k])
    for nm, m, sg in (("rail_cover", rail_cover, -1), ("channel_cover", chan_cover, 1)):   # slide on touching nothing
        rep[f"{nm}_slide_overlap_mm3"] = max(round((S ^ m.translate((0, sg * dy, 0))).volume(), 3) for dy in range(0, int(box.ls + POCKET) + 6, 5))
        assert rep[f"{nm}_slide_overlap_mm3"] < 0.01, (nm, rep)
    parts = {"stack-base": (base, base), "rail-cover": (rail_cover, rail_cover.rotate((0, 90, 0))),   # covers lie on their outer face
             "channel-cover": (chan_cover, chan_cover.rotate((0, -90, 0)))}
    for nm, (_, pp) in parts.items():
        b = pp.bounding_box()
        rep[f"{nm}_print_mm"] = [round(b[3] - b[0], 1), round(b[4] - b[1], 1), round(b[5] - b[2], 1)]
        rep[f"{nm}_g"] = grams(pp, PLA)
    return parts, rep


def front_print(front):
    """The sealing front's print pose: face down. Assembled (x, y, z) -> (x, -z, y + POCKET + FACE_T)."""
    return front.rotate((90, 0, 0)).translate((0, 0, POCKET + FACE_T))


def coupons(box, S, D):
    """The latch and the slide fit on short pieces: a drawer piece and a sleeve piece (open both ends)."""
    big = 400
    dy0, dy1 = -1, ARM_B[1] + 7
    sy0, sy1 = -1, dy1 + 4
    dc = D ^ ext(rect(-big, max(dy0, 0.5), big, dy1), -1, 80)       # no front plate: the coupon slides right through
    dc -= ext(rect(X0 + 9.0, -big, X0 + WD - 9.0, big), box.floor + 1.6, 80)   # keep 9 mm side bands on a 1.6 mm floor
    sc = box.no_joint ^ ext(rect(0, sy0, WS, sy1), -50, box.hs / 2)   # the lower half: floor, sides, latch (the flutes
    #                                                                   start above); not the side joint
    return dc, sc, sy1


# ---------------------------------------------------------------- animations (config.json "animations", played by the viewer)
def zone(x0, y0, x1, y1, z0, z1):
    b = ext(rect(x0, y0, x1, y1), z0, z1)
    return add([b, mirror_box(b, WS / 2)])


def overlays(box, S, D, folder, stem):
    """Copies of the parts that do the work (arms and bumps, dimples, ribs and grooves, the side joint), drawn over the parts and
    highlighted while they act. Returns the file names written."""
    fl = box.floor
    y0, y1 = ARM_B
    yb = y1 - 2.0
    xs = (WS * 0.25, WS * 0.75)
    parts = {   # key: (file name, overlay in assembled coordinates, the drawer's moved fl down like the drawer)
        "drawer": ("drawer-latch", (D ^ zone(X0 - 1.5, y0 - 0.5, X0 + SIDE + 0.01, y1 + SLOT + 0.5, -1, 80)).translate((0, 0, -fl))),
        "sleeve": ("sleeve-latch", S ^ zone(-1, yb - 3, WALL + 0.01, yb + 3, fl - 0.5, fl + HD + 1)),
        "ribs": ("ribs", S ^ add([ext(rect(x - 3.5, -1, x + 3.5, box.ls + 1), box.hs - 0.01, box.hs + 3) for x in xs])),
        "grooves": ("grooves", S ^ add([ext(rect(x - 4.5, -1, x + 4.5, box.ls + 1), -0.5, RIB[2] + RIB_CLR + 0.6) for x in xs])),
        "rail": ("side-rail", S ^ zone(WS + 0.01, -POCKET - 1, WS + DOVE[0] + 1, box.ls + 1, -1, box.hs / 2)),
        "channel": ("side-channel", S ^ zone(-DOVE_Q - 1, -POCKET - 1, -0.01, box.ls + 1, -1, box.hs / 2))}
    out = {}
    for k, (name, m) in parts.items():
        out[k] = f"_assembly/{stem}_{name}.stl"
        save(m, folder / out[k], rest=False)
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
    """Rows of rounds out of the sleeve (in front of its mouth) with the drawer pulled dy along y."""
    return sum(1 for r in range(NROWS) if FRONT_GAP + AC / 2 + r * PY < -dy - POCKET)


def open_y():
    """How far the drawer opens in the viewer: 30 mm of it left in the sleeve, mouth included."""
    return -(LD - 30.0 + POCKET)
