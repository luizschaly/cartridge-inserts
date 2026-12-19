"""Prototype C2: a sealed cartridge slider, 9mm Luger. The product's box (sleeve, click drawer, silica cassette) with
its open end closed by a separate cap that seals inside the sleeve's mouth, so the silica cassette keeps a closed box
dry instead of the room.

    cd products/cartridge-slider
    python3 generator/build_c2.py

Why a cap, and not the drawer's own front plate: the drawer prints flat, so its plate starts at the sleeve's floor and
can't cover the floor's end face, and every seal carried by the drawer has a gap at the bottom edge. A separate cap
prints face down and can seal all the way round.

What changes from the product (cartridge slider v4, 9mm Luger):
- Sleeve: 14 mm longer at the open end (the mouth), with a 0.8 mm lead-in; no finger notches (they would be a hole in
  the box). Ribs, grooves, flutes, roof label, dimples and the silica bay as before.
- Drawer: the front plate is the size of the opening (0.3 mm all round) instead of the sleeve's end; a pull fin in front
  of it replaces the finger notches. Holes, arms and bumps as before.
- Cap: a face the shape of the sleeve's end (with two grip ears at the sides and the caliber engraved) and a skirt that
  goes 9.4 mm into the mouth. A: PLA or PETG, a channel round the skirt for a self-adhesive closed-cell foam strip. B:
  all TPU 95A, two wiper lips round the skirt.
- Seal test cup: the sleeve's mouth on a short closed box, to try a cap's fit and seal before printing a whole box.

The silica cassette is the product's (same bay, same files). Every number marked "assumption" is an engineering
choice, not a tested one. Writes prototype/c2/ (not part of tools/build_all.py: an iteration is a snapshot).
"""
import json
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build as SB                                                   # noqa: E402  (the slider product's builder)
import slider as C                                                   # noqa: E402
from slider import F, G, PLA, grams, rect, along_y, poly        # noqa: E402
from common import JoinType, Manifold                                # noqa: E402

CID = "9mm-luger"
OUT = C.PROD / "prototype" / "c2"
PROD_REL = "../../../../models/v4/9mm-luger/"            # the product's files, from a model folder

POCKET = 14.0        # the mouth: the sleeve this much longer in front of the drawer's plate (assumption)
LEAD = 0.8           # lead-in chamfer at the mouth
FACE_T = 2.4         # cap face thickness
GAP = 0.4            # cap skirt to the sleeve's bore, per side (assumption)
EAR = (4.0, 20.0)    # grip ears on the cap's sides: out, tall
PLATE_IN = 0.3       # drawer plate to the bore, per side (the drawer's own clearance)
SKIRT_END = -C.PLATE - 0.6                               # the skirt stops 0.6 mm in front of the drawer plate
FIN = (3.0, 22.0)    # pull fin: thick, tall (its front end: 11 mm)
FOAM = (6.0, 3.0)    # A: self-adhesive closed-cell foam strip, wide x thick (assumption: a common weatherstrip size)
CHAN_D = 1.7         # A: channel depth: the strip stands FOAM[1] - (GAP + CHAN_D) = 0.9 mm proud of the bore (30 %)
SKIRT_A = 3.0        # A: skirt wall
SKIRT_B = 2.0        # B: skirt wall
WIPER = (1.6, 0.8)   # B: wiper lip base along y, height: 0.4 mm into the bore (assumption)
WIPERS_Y = (-11.0, -7.5)
CUP_IN = 26.0        # seal test cup: the box goes on this far behind y = 0, then a WALL back
TPU = 1.21           # g/cm3: an assumed typical TPU 95A density; check your filament's datasheet
C_CAP_A, C_CAP_B, C_FOAMSTRIP = "#5E6B75", "#2F3A44", "#1E2328"

# PrusaSlicer 2.7.2 estimates of the files (0.4 mm nozzle, 0.2 mm layers, 3 perimeters, 15 % gyroid), filled in by hand.
# Cap B sliced with the same profile and a TPU density of 1.21: its grams hold, its time doesn't (TPU prints slower).
# PrusaSlicer warns about the seal test cup's stability (it stands on its closed end): print it with a brim.
SLICED = {"shared": {"sleeve": ("8h54", 90.8), "drawer": ("6h52", 65.9), "cup": ("2h41", 31.8)},
          "a": {"cap": ("0h55", 11.9)}, "b": {"cap": ("1h00", 12.7)}}


def bore():
    b = C.Box()
    return rect(C.WALL, b.floor, C.WS - C.WALL, b.floor + b.hin)


def outline():
    return G.chamfer_rect(C.WS, C.Box().hs, C.CH)


class SealedBox(C.Box):
    def notch_cutters(self):
        return []                                          # no finger notches: they would open the box

    def sleeve(self):
        S = super().sleeve()
        S += along_y(outline() - bore(), -POCKET, 0.5)
        lead = Manifold.batch_hull([along_y(bore().offset(LEAD, JoinType.Miter), -POCKET - 1, -POCKET),
                                    along_y(bore(), -POCKET + LEAD, -POCKET + LEAD + 0.01)])
        return S - lead

    def drawer(self):
        """The product's drawer with a plate the size of the opening and a pull fin in front of it."""
        fl = self.floor
        body = G.prism(G.chamfer_rect(C.WD, C.LD + 1, 1.5, C.X0, -1), fl, fl + C.HD, top=("chamfer", 1.0), bottom=("chamfer", 0.6))
        plate = along_y(G.chamfer_rect(C.WD, self.hin - PLATE_IN, 1.0, C.X0, fl), -C.PLATE, 0)
        t, h = FIN
        y1 = -POCKET + 2.0                                  # 2 mm behind the cap's face
        z0 = fl + GAP + SKIRT_A + 0.6                       # over the cap's skirt; the underside rises at 45 degrees (prints flat)
        zt = z0 + h
        prof = poly([(-C.PLATE + 0.01, z0), (y1, z0 + (-C.PLATE - y1)), (y1, zt - 3), (y1 + 3, zt), (-C.PLATE + 0.01, zt)])
        fin = Manifold.extrude(prof, t).transform([[0, 0, 1, C.WS / 2 - t / 2], [1, 0, 0, 0], [0, 1, 0, 0]])   # (y, z, w) -> (x, y, z)
        return C.add([body, plate, fin]) - C.hole_cutters(C.holes(), fl)


def face():
    """The cap's face, assembled: the sleeve's end with a grip ear on each side, 0.6 mm chamfer round the front, the
    caliber engraved 0.6 mm deep (it prints face down: the letters are in its bed face)."""
    hs = C.Box().hs
    w, h = EAR
    cs = outline() + G.chamfer_rect(w + 2, h, 1.5, -w, hs / 2 - h / 2) + G.chamfer_rect(w + 2, h, 1.5, C.WS - 2, hs / 2 - h / 2)
    y1 = -POCKET
    f = G.prism(cs, 0, FACE_T, top=("chamfer", 0.6)).rotate((90, 0, 0)).translate((0, y1, 0))   # z = FACE_T -> the front
    txt = G.text2d(C.INS["label"], 10.0, max_w=36).translate((C.WS / 2, hs / 2))
    return f - along_y(txt, y1 - FACE_T - 1, y1 - FACE_T + 0.6)


def skirt_outer():
    return bore().offset(-GAP, JoinType.Miter)


def cap_a():
    """Concept A: the skirt carries a CHAN_D deep channel for the foam strip; its far wall is 45 degrees (the cap prints
    face down, so the channel's far wall would otherwise overhang). Returns the cap and the strip (uncompressed)."""
    out = skirt_outer()
    y0 = -POCKET + 0.4
    y1 = y0 + FOAM[0] + 0.2
    solid = along_y(out, -POCKET - 0.01, SKIRT_END)
    floor_cs = out.offset(-CHAN_D, JoinType.Miter)
    core = C.add([along_y(floor_cs, y0 - 1, y1 + 0.01),
                  Manifold.batch_hull([along_y(floor_cs, y1, y1 + 0.01), along_y(out, y1 + CHAN_D, y1 + CHAN_D + 1)])])
    chan = along_y(out.offset(1, JoinType.Miter), y0, y1 + CHAN_D) - core
    cap = face() + ((solid - chan) - along_y(out.offset(-SKIRT_A, JoinType.Miter), -POCKET, SKIRT_END + 1))
    strip = along_y(floor_cs.offset(FOAM[1], JoinType.Miter) - floor_cs, y0 + 0.1, y0 + 0.1 + FOAM[0])
    return cap, strip


def cap_b():
    """Concept B: all TPU, two wiper lips round the skirt, 45 degree flanks, WIPER[1] - GAP into the bore."""
    out = skirt_outer()
    base, ht = WIPER
    lips = [Manifold.batch_hull([along_y(out, y - base / 2, y - base / 2 + 0.01),
                                 along_y(out.offset(ht, JoinType.Miter), y - 0.005, y + 0.005),
                                 along_y(out, y + base / 2 - 0.01, y + base / 2)]) for y in WIPERS_Y]
    solid = C.add([along_y(out, -POCKET - 0.01, SKIRT_END)] + lips)
    return face() + (solid - along_y(out.offset(-SKIRT_B, JoinType.Miter), -POCKET, SKIRT_END + 1))


def cup():
    """The seal test cup: the sleeve's mouth (POCKET + CUP_IN long, with the lead-in) closed by a WALL back."""
    ln = CUP_IN
    m = along_y(outline() - bore(), -POCKET, ln) + along_y(outline(), ln, ln + C.WALL)
    lead = Manifold.batch_hull([along_y(bore().offset(LEAD, JoinType.Miter), -POCKET - 1, -POCKET),
                                along_y(bore(), -POCKET + LEAD, -POCKET + LEAD + 0.01)])
    hs = C.Box().hs
    txt = G.text2d("SEAL TEST", 5.0, max_w=40).translate((C.WS / 2, hs / 2))   # on the back, read from behind
    back = along_y(txt.mirror((1, 0)).translate((C.WS, 0)), ln + C.WALL - 0.6, ln + C.WALL + 1)
    return m - lead - back, ln + C.WALL


def cap_print(cap):
    """Cap print pose: face down. Assembled (x, y, z) -> (x, -z, y + POCKET + FACE_T)."""
    return cap.rotate((90, 0, 0)).translate((0, 0, POCKET + FACE_T))


def slab(cs, y, t=0.1):
    return along_y(cs, y - t / 2, y + t / 2)


def build():
    C.set_caliber(CID)
    C.BAY = SB.SILICA_T + SB.SILICA_CLR
    C.Box, base = SealedBox, C.Box
    try:
        box, S, D, rep = C.build()
    finally:
        C.Box = base
    S, cas, lid, _, gel_g = SB.silica_cassette(box, S, D, rep)
    rep["pocket_mm"] = POCKET
    A, strip = cap_a()
    B = cap_b()
    cupm, cup_l = cup()
    for nm, m in (("cap A", A), ("cap B", B), ("cup", cupm)):
        assert C.components(m) == 1, (nm, C.components(m))
    # fit: the caps clear the sleeve and the shut drawer (the foam strip and the wipers are meant to press on the bore)
    lips_off = along_y(skirt_outer(), -POCKET - 1, 1)     # the skirt's own envelope
    for k, cap in (("a", A), ("b", B)):
        rep[f"cap_{k}_sleeve_overlap_mm3"] = round((S ^ cap).volume(), 3) if k == "a" else round((S ^ (cap ^ (face() + lips_off))).volume(), 3)
        rep[f"cap_{k}_drawer_overlap_mm3"] = round((D ^ cap).volume(), 3)
        rep[f"cap_{k}_cassette_overlap_mm3"] = round(((cas + lid) ^ cap).volume(), 3)
    rep["cap_b_wiper_interference_mm3"] = round((S ^ B).volume(), 1)
    rep["foam_strip_compressed_mm3"] = round((S ^ strip).volume(), 1)
    rep["foam_strip_cap_overlap_mm3"] = round((A ^ strip).volume(), 3)
    for k in ("cap_a_sleeve_overlap_mm3", "cap_a_drawer_overlap_mm3", "cap_b_drawer_overlap_mm3", "cap_a_cassette_overlap_mm3",
              "cap_b_cassette_overlap_mm3", "cap_b_sleeve_overlap_mm3", "foam_strip_cap_overlap_mm3"):
        assert rep[k] < 0.01, (k, rep)
    # seal: a thin slice of the opening, the bore grown by how far the seal should reach into it, is filled all round
    bo = bore()
    reach_a = FOAM[1] - GAP - CHAN_D                       # 0.9
    reach_b = WIPER[1] - GAP                              # 0.4
    ym = -POCKET + 0.5 + FOAM[0] / 2
    rep["foam_reach_mm"], rep["foam_compression_pct"] = round(reach_a, 2), round(100 * reach_a / FOAM[1])
    ring = lambda reach, wall: bo.offset(reach - 0.02, JoinType.Miter) - skirt_outer().offset(-wall + 0.02, JoinType.Miter)
    rep["foam_seal_gap_mm3"] = round((slab(ring(reach_a, SKIRT_A), ym) - A - strip).volume(), 4)
    rep["wiper_reach_mm"] = round(reach_b, 2)
    rep["wiper_seal_gap_mm3"] = [round((slab(ring(reach_b, SKIRT_B), y, 0.004) - B).volume(), 5) for y in WIPERS_Y]
    assert rep["foam_seal_gap_mm3"] < 1e-3 and max(rep["wiper_seal_gap_mm3"]) < 1e-4, rep
    # the drawer and the cassette come out through the mouth (the drawer's bumps left off: they flex, as in the product)
    cut, bump, _ = C.bump_feature(box)
    plain = SealedBox().drawer() - cut
    rep["drawer_out_overlap_mm3"] = max(round((S ^ plain.translate((0, -dy, 0))).volume(), 3) for dy in range(0, int(C.LD + POCKET) + 6, 5))
    _, cbump, _ = SB.cassette_detent(box, C.LD + C.REAR_CLR)
    y_cas = C.LD + C.REAR_CLR + SB.SILICA_T
    rep["cassette_out_overlap_mm3"] = max(round((S ^ (cas - cbump + lid).translate((0, -dy, 0))).volume(), 3)
                                         for dy in range(0, int(y_cas + POCKET) + 6, 5))
    assert max(rep["drawer_out_overlap_mm3"], rep["cassette_out_overlap_mm3"]) < 0.01, rep
    # stacked and side by side, caps on
    boxA = S + A
    rep["stacked_capped_overlap_mm3"] = round((boxA ^ boxA.translate((0, 0, box.hs))).volume(), 3)
    assert rep["stacked_capped_overlap_mm3"] < 0.01, rep
    rep["cup_cap_a_overlap_mm3"] = round((cupm ^ A).volume(), 3)
    assert rep["cup_cap_a_overlap_mm3"] < 0.01, rep
    rep["box_mm"] = [round(C.WS + 2 * EAR[0], 1), round(box.ls + POCKET + FACE_T, 1), round(box.hs + C.RIB[2], 1)]
    rep["box_without_ears_mm"] = [round(C.WS, 1)] + rep["box_mm"][1:]
    sp = C.stand_pose(S, box.ls).bounding_box()
    rep["sleeve_print_mm"] = [round(sp[3] - sp[0], 1), round(sp[4] - sp[1], 1), round(sp[5] - sp[2], 1)]
    rep["sleeve_g"], rep["drawer_g"] = grams(S, PLA), grams(D, PLA)
    rep["cap_a_g"], rep["cap_b_g_tpu"], rep["cup_g"] = grams(A, PLA), grams(B, TPU), grams(cupm, PLA)
    rep["strip_length_mm"] = round(2 * (skirt_outer().bounds()[2] - skirt_outer().bounds()[0] + skirt_outer().bounds()[3] - skirt_outer().bounds()[1]), 0)
    return box, S, D, A, B, strip, (cupm, cup_l), rep, gel_g, lid


def it(file, name, color, at=(0, 0, 0), role="part", **kw):
    return {"file": file, "name": name, "color": color, "at": [round(v, 2) for v in at], "role": role, **kw}


def t2m(t):
    h, m = t.split("h")
    return int(h) * 60 + int(m)


def tsum(*ts):
    m = sum(t2m(t) for t in ts)
    return f"{m // 60}h{m % 60:02d}"


MODELS = [
    dict(key="a", folder="a-foam-seal-cap", code="C2-A", name="Foam seal cap",
         summary="A PLA or PETG cap plugs the sleeve's mouth; a self-adhesive closed-cell foam strip in a channel round its skirt "
                 "presses on all four walls. Bought strip, simple print."),
    dict(key="b", folder="b-tpu-wiper-cap", code="C2-B", name="TPU wiper cap",
         summary="The cap printed in TPU 95A, two wiper lips round its skirt pressing 0.4 mm into the walls. Nothing to buy, "
                 "but it needs a printer that handles TPU."),
]


def main():
    box, S, D, A, B, strip, (cupm, cup_l), rep, gel_g, lid = build()
    fl, hs, rz = box.floor, box.hs, box.rounds_z()
    for f in OUT.rglob("*.stl") if OUT.exists() else []:     # renders, README and prototype.json stay
        f.unlink()
    sh = OUT / "_shared"
    st = f"{CID}_c2"
    F.save(F.stand_in_rounds(C.CAL, C.holes(), 0.0), sh / f"{CID}_rounds.stl")
    F.save(C.stand_pose(S, box.ls), sh / f"{st}_sleeve.stl")
    F.save(D, sh / f"{st}_drawer.stl")
    F.save(C.stand_pose(cupm, cup_l), sh / f"{st}_seal-test-cup.stl")
    SR = "../../_shared/"
    cas_at = (0, 0, fl)                                    # the product's cassette (as used) and lid (stored plate down)
    lid_at = (0, 0, round(lid.bounding_box()[2], 3))
    ov = {"drawer": PROD_REL + f"_assembly/{CID}_drawer-latch.stl", "sleeve": PROD_REL + f"_assembly/{CID}_sleeve-latch.stl"}
    oy = -(C.LD - 30.0)
    for m in MODELS:
        k = m["key"]
        cap = A if k == "a" else B
        folder = OUT / CID / m["folder"]
        stc = f"{CID}_c2{k}"
        F.save(cap_print(cap), folder / f"{stc}_cap.stl")
        C.save_raw(cap, folder / "_assembly" / f"{stc}_cap.stl")
        if k == "a":
            C.save_raw(strip, folder / "_assembly" / f"{stc}_foam-strip.stl")
        sl = SLICED.get(k, {})
        cap_c = C_CAP_A if k == "a" else C_CAP_B
        sleeve = it(SR + f"{st}_sleeve.stl", "Sleeve", C.C_SLEEVE, (0, -POCKET, 0), stand=True)
        drawer = it(SR + f"{st}_drawer.stl", "Drawer", C.C_DRAWER, (0, 0, fl))
        rounds = lambda dy: it(SR + f"{CID}_rounds.stl", "Rounds (stand-ins)", C.C_ROUND, (0, dy, rz), "rounds")
        silica = [it(PROD_REL + f"_assembly/{CID}_silica-cassette.stl", "Silica cassette", SB.C_CAS, cas_at, "accessory"),
                  it(PROD_REL + f"{CID}_silica-cassette-lid.stl", "Silica cassette lid", SB.C_LID, lid_at, "accessory", flip=True)]
        capi = lambda dy: [it(f"_assembly/{stc}_cap.stl", "Cap", cap_c, (0, dy, 0))] + (
            [it(f"_assembly/{stc}_foam-strip.stl", "Foam strip (bought)", C_FOAMSTRIP, (0, dy, 0), "accessory")] if k == "a" else [])
        stack = []
        for n in range(3):
            z = n * hs
            stack += [{**sleeve, "at": [0, -POCKET, round(z, 2)]}, {**drawer, "at": [0, 0, round(z + fl, 2)]},
                      {**capi(0)[0], "at": [0, 0, round(z, 2)]}]
        cup_items = [it(SR + f"{st}_seal-test-cup.stl", "Seal test cup", C.C_SLEEVE, (0, -POCKET, 0), stand=True)] + capi(-30)
        views = {
            "sealed": {"name": "Sealed", "description": "Cap in, drawer shut, rounds and the silica cassette inside.",
                       "items": [sleeve, drawer, rounds(0)] + silica + capi(0)},
            "capoff": {"name": "Cap off", "description": "The cap pulled off: the drawer's plate sits 10 mm inside the mouth, the pull fin in front of it.",
                       "items": [sleeve, drawer, rounds(0)] + silica + capi(-45)},
            "open": {"name": "Drawer open", "description": "Cap off, drawer pulled out, 30 mm left in the sleeve.",
                     "items": [sleeve, {**drawer, "at": [0, round(oy, 2), round(fl, 2)]}, rounds(oy)] + silica + capi(oy - 45)},
            "stack": {"name": "Stack of 3", "description": "Three capped boxes, ribs in grooves.", "items": stack},
            "seal-test": {"name": "Seal test", "description": "The seal test cup and the cap: try the fit and the seal before a whole box.",
                          "items": cup_items},
        }
        anim_items = [
            {**sleeve, "id": "sleeve"}, *silica,
            {**drawer, "id": "drawer", "group": ["drawer"]}, {**rounds(0), "id": "rounds", "group": ["drawer"]},
            C.A_item("drawer-latch", ov["drawer"], "Drawer latch", C.C_DRAWER, (0, 0, fl), ["drawer", "latch"], overlay=True),
            C.A_item("sleeve-latch", ov["sleeve"], "Sleeve latch", C.C_SLEEVE, (0, 0, 0), ["latch"], overlay=True)]
        for n, ci in enumerate(capi(0)):
            anim_items.append({**ci, "id": ["cap", "strip"][n], "group": ["cap"]})
        zf = fl + GAP + SKIRT_A + 0.6 + FIN[1] / 2
        anim_items += [C.arrow("pull-cap", (0, -30, 0), (C.WS / 2, -POCKET - FACE_T - 3, hs / 2), ["cap"]),
                       C.arrow("push-cap", (0, 30, 0), (C.WS / 2, -POCKET - FACE_T - 35, hs / 2), ["cap"]),
                       C.arrow("pull", (0, -30, 0), (C.WS / 2, -POCKET + 2 - 3, zf), ["drawer"]),
                       C.arrow("push", (0, 30, 0), (C.WS / 2, -POCKET + 2 - 35, zf), ["drawer"])]
        G_, S_ = {"sleeve": {"alpha": 0.3}}, C.S_
        seal = (f"a {FOAM[0]:g} × {FOAM[1]:g} mm foam strip in a channel round it stands {rep['foam_reach_mm']:g} mm proud of the walls "
                f"and is squeezed {rep['foam_compression_pct']}% all round" if k == "a" else
                f"two TPU wiper lips round it press {rep['wiper_reach_mm']:g} mm into the walls all round")
        lift = 110                                         # clear of the open drawer
        steps = [
            S_(f"Sealed. The cap's skirt goes {SKIRT_END + POCKET:g} mm into the sleeve's mouth; {seal} (sleeve shown see-through).",
               {**G_, "cap": {"hl": 1}}, 0.8, 3.0),
            S_("Hold the cap by its two grip ears and pull it off.", {**G_, "cap": {"move": [0, -lift, 0]}, "pull-cap": {}}, 1.6, 0.8),
            S_(f"Behind it, the drawer's plate fills the opening, {POCKET - C.PLATE:g} mm inside the mouth. Pinch the pull fin and pull: "
               f"the {C.BUMP:g} mm bumps click out of their dimples, as in the product.",
               {**G_, "drawer": {"move": [0, -4, 0]}, "pull": {}, "latch": {"hl": 1}}, 1.0, 2.2),
            S_("The drawer slides out through the mouth.", {**G_, "drawer": {"move": [0, oy + 4, 0]}, "pull": {}}, 2.4, 0.6),
            S_(f"Open: {C.rows_out(oy)} of the {C.ROWS} rows are out. The silica cassette stays in the bay at the back.", {"sleeve": {"alpha": 1}}, 0.6, 2.2),
            S_("Push the drawer back until it clicks…", {**G_, "drawer": {"move": [0, -oy, 0]}, "push": {}, "latch": {"hl": 1}}, 2.4, 0.8),
            S_("…then push the cap in until its face meets the sleeve: the seal slides along the walls and closes the box.",
               {**G_, "cap": {"move": [0, lift, 0], "hl": 1}, "push-cap": {}}, 1.6, 2.0),
            S_("Sealed: the silica now dries the air in the box, not the room's.", {"sleeve": {"alpha": 1}}, 0.6, 2.0)]
        anims = {"open": {"name": "Opening and sealing", "description": "Cap off, drawer out, drawer in, cap on.",
                          "items": anim_items, "steps": steps}}
        sh_t, cap_t = SLICED["shared"], sl["cap"]
        if k == "a":
            box_print = (f"about {tsum(sh_t['sleeve'][0], sh_t['drawer'][0], cap_t[0])}, {round(sh_t['sleeve'][1] + sh_t['drawer'][1] + cap_t[1], 1)} g "
                         f"PLA: sleeve {sh_t['sleeve'][0]}, {sh_t['sleeve'][1]} g standing on its closed end; drawer {sh_t['drawer'][0]}, "
                         f"{sh_t['drawer'][1]} g flat; cap {cap_t[0]}, {cap_t[1]} g face down, PLA or PETG (slicer estimates, 0.4 mm nozzle)")
        else:
            box_print = (f"sleeve {sh_t['sleeve'][0]}, {sh_t['sleeve'][1]} g PLA standing on its closed end; drawer {sh_t['drawer'][0]}, "
                         f"{sh_t['drawer'][1]} g PLA flat (slicer estimates, 0.4 mm nozzle); cap about {cap_t[1]} g TPU 95A face down "
                         f"(at an assumed 1.21 g/cm³), {cap_t[0]} at PLA speeds: longer at the slow speeds TPU needs")
        specs = {
            "Holds": f"50 rounds of {C.INS['name']}, case head down in hexagonal holes (10 rows of 5), and the product's silica cassette ({gel_g:g} g of silica gel)",
            "Box": (f"{rep['box_mm'][0]} × {rep['box_mm'][1]} × {rep['box_mm'][2]} mm with the cap's grip ears and the ribs "
                    f"({rep['box_without_ears_mm'][0]} wide without the ears); boxes stack {hs:g} mm apart"),
            "Seal": (f"a {FOAM[0]:g} × {FOAM[1]:g} mm self-adhesive closed-cell foam strip (EPDM or neoprene sponge weatherstrip; the size is an "
                     f"assumption), about {rep['strip_length_mm'] / 10:.0f} cm, in a {CHAN_D:g} mm channel round the cap's skirt: "
                     f"{rep['foam_reach_mm']:g} mm proud of the walls, squeezed {rep['foam_compression_pct']} % with the cap in. Start and "
                     "end the strip at the middle of the bottom, ends butted" if k == "a" else
                     f"two wiper lips round the TPU cap's skirt, {WIPER[0]:g} mm at the base, 45° flanks, {rep['wiper_reach_mm']:g} mm into the walls"),
            "Print": box_print,
            "Use": ("Pull the cap off by its grip ears; pinch the pull fin and pull the drawer (it clicks, as the product's). Push the "
                    "drawer in until it clicks, then the cap until its face meets the sleeve."),
            "Holds shut": "the cap: only the seal's grip (no latch; how firmly is untested); the drawer: the product's two click bumps",
            "Fit": f"cap skirt {GAP} mm per side inside the sleeve; drawer plate {PLATE_IN} mm per side; the rest as the product",
            "Seal test": (f"{st}_seal-test-cup.stl, the sleeve's mouth on a {CUP_IN:g} mm closed box"
                          + f" ({sh_t['cup'][0]}, {sh_t['cup'][1]} g PLA standing, with a brim)" +
                          ": try the cap's fit and pull, then leave it capped with indicator silica inside"),
        }
        parts = [{"file": SR + f"{st}_sleeve.stl", "name": "Sleeve (prints standing)", "color": C.C_SLEEVE},
                 {"file": SR + f"{st}_drawer.stl", "name": "Drawer", "color": C.C_DRAWER},
                 {"file": f"{stc}_cap.stl", "name": "Cap (prints face down)" + (", TPU 95A" if k == "b" else ""), "color": cap_c},
                 {"file": SR + f"{st}_seal-test-cup.stl", "name": "Seal test cup (prints standing)", "color": C.C_SLEEVE},
                 {"file": PROD_REL + f"{CID}_silica-cassette.stl", "name": "Silica cassette (the product's, PETG)", "color": SB.C_CAS},
                 {"file": PROD_REL + f"{CID}_silica-cassette-lid.stl", "name": "Silica cassette lid (the product's, PETG)", "color": SB.C_LID}]
        meta = {"code": m["code"], "name": m["name"], "status": "concept", "summary": m["summary"], "specs": specs, "caliber": CID,
                "parts": parts, "views": views,
                "roles": {"part": "Box and cap", "rounds": "Rounds (stand-ins)", "accessory": "Silica cassette" + (" and foam strip" if k == "a" else "")},
                "animations": anims}
        thumb = folder / "renders" / f"{stc}_thumb.jpg"
        if thumb.exists():
            meta["thumbnail"] = f"renders/{thumb.name}"
        (folder / "model.json").write_text(json.dumps(meta, indent=1, ensure_ascii=False) + "\n")
    (OUT / "checks.json").write_text(json.dumps(rep, indent=1) + "\n")
    print(json.dumps(rep))
    subprocess.run([sys.executable, str(C.ROOT / "tools" / "viewer_meshes.py")], check=True, cwd=C.ROOT)


if __name__ == "__main__":
    main()
