"""Prototype C2: a sealed cartridge slider, 9mm Luger. The product's box (sleeve, click drawer, silica cassette) with
its open end closed by a sealing front clipped onto the drawer: it seals inside the sleeve's mouth and comes out with
the drawer, so the silica cassette keeps a closed box dry instead of the room. Revision 2; revision 1 had a separate cap.

    cd products/cartridge-slider
    python3 generator/build_c2.py

Why a front clipped on, and not a seal on the drawer's own plate: the drawer prints flat, so a seal round its plate
would need a channel and lips across the plate's bottom edge, which can't print on the bed. The front prints face down,
so its seal runs all the way round, and two hooks lock it onto the drawer for good.

What changes from the product (cartridge slider v4, 9mm Luger):
- Sleeve: 14 mm longer at the open end (the mouth), with a 0.8 mm lead-in; no finger notches (they would be a hole in
  the box). Ribs, grooves, flutes, roof label, dimples and the silica bay as before.
- Drawer: the front plate is the size of the opening (0.3 mm all round) instead of the sleeve's end, with two slots for
  the front's hooks and a pocket behind each where the hook's barb catches. Holes, arms and bumps as before.
- Sealing front: a face the shape of the sleeve's end (with two grip ears at the sides, which replace the finger notches,
  and the caliber engraved), a skirt that goes 9.75 mm into the mouth, and two hooks that snap through the drawer's plate.
  A: PLA or PETG, a channel round the skirt for a self-adhesive closed-cell foam strip. B: all TPU 95A, two wiper lips.
- Seal test cup: the sleeve's mouth on a short closed box, to try a front's fit and seal before printing a whole box.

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
from slider import F, G, PLA, ext, grams, rect, along_y, poly   # noqa: E402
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
HOOK = (1.6, 8.0)    # hooks: arm thickness (x, the way it flexes), height (assumptions)
BARB = 0.8           # ... the barb stands this far out of the arm: the arm flexes this much going through the plate
HOOK_CLR = 0.25      # hook to slot, barb to the plate's back, skirt to the plate's front
HOOK_Z = 5.0         # hooks start this far over the drawer's bottom (clear of the front's skirt)
SKIRT_END = -C.PLATE - HOOK_CLR                          # the skirt stops HOOK_CLR in front of the drawer plate: the front's
                                                         # play on the drawer is 2 x HOOK_CLR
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
# PrusaSlicer warns about the stability of the seal test cup (it stands on its closed end: print it with a brim) and of
# the fronts (their two hooks stand 15.5 mm tall on the face: print them a little slower).
SLICED = {"shared": {"sleeve": ("8h54", 90.8), "drawer": ("6h53", 65.7), "cup": ("2h41", 31.8)},
          "a": {"cap": ("1h00", 12.2)}, "b": {"cap": ("1h05", 12.9)}}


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
        """The product's drawer with a plate the size of the opening, two slots through it for the front's hooks and a
        pocket behind each, open at the top, where the barb catches (and where you press it to take the front off)."""
        fl = self.floor
        body = G.prism(G.chamfer_rect(C.WD, C.LD + 1, 1.5, C.X0, -1), fl, fl + C.HD, top=("chamfer", 1.0), bottom=("chamfer", 0.6))
        plate = along_y(G.chamfer_rect(C.WD, self.hin - PLATE_IN, 1.0, C.X0, fl), -C.PLATE, 0)
        _, slots, pockets = hooks()
        return C.add([body, plate]) - C.hole_cutters(C.holes(), fl) - slots - pockets


def hook_gaps():
    """The hooks sit between the front row's first two holes and its last two, where the drawer is solid for
    about 4 mm behind the plate. Returns (x, outward direction) for each."""
    xs = sorted(x for x, y in C.holes() if abs(y - C.holes()[0][1]) < 0.01)
    return [((xs[0] + xs[1]) / 2, -1), ((xs[-2] + xs[-1]) / 2, 1)]


def hooks():
    """The front's two hooks (assembled), the slots they go through in the drawer's plate and the pockets behind it.
    Each hook is an arm from the front's face to 1.45 mm behind the plate, with a barb on its outer side whose square
    face catches on the plate's back; it flexes BARB going through the slot. Returns (hooks, slots, pockets)."""
    fl, c, t, h = C.Box().floor, HOOK_CLR, HOOK[0], HOOK[1]
    z0, z1 = fl + HOOK_Z, fl + HOOK_Z + h
    out, slots, pockets = [], [], []
    for g, s in hook_gaps():
        arm = rect(g - t / 2, -POCKET - 0.5, g + t / 2, c + 0.4 + BARB)
        e = g + s * t / 2                                 # the arm's outer face
        barb = poly([(e, c), (e + s * BARB, c), (e + s * BARB, c + 0.4), (e, c + 0.4 + BARB)])
        out.append(ext(arm + barb, z0, z1))
        i = g - s * t / 2                                 # its inner face
        lo, hi = sorted((e + s * c, i - s * (BARB + c)))  # the slot: the arm, and room to flex BARB inwards; the barb at rest
        slots.append(ext(rect(lo, -C.PLATE - 1, hi, 0.01), z0 - c, z1 + c))   # sits outside it, behind the plate
        lo, hi = sorted((e + s * (BARB + c), i - s * (BARB + c)))
        pockets.append(ext(rect(lo, -0.01, hi, c + 0.4 + BARB + 0.6), z0 - c, fl + C.HD + 1))
    return C.add(out), C.add(slots), C.add(pockets)


def face():
    """The front's face, assembled: the sleeve's end from the floor up (as the product's drawer plate: it stands on the
    table with the drawer) with a grip ear on each side, 0.6 mm chamfer round the front, the caliber engraved 0.6 mm
    deep (it prints face down: the letters are in its bed face)."""
    hs, fl = C.Box().hs, C.Box().floor
    w, h = EAR
    cs = outline() + G.chamfer_rect(w + 2, h, 1.5, -w, hs / 2 - h / 2) + G.chamfer_rect(w + 2, h, 1.5, C.WS - 2, hs / 2 - h / 2)
    cs = cs ^ rect(-w - 1, fl, C.WS + w + 1, hs + 1)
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
    cap = face() + ((solid - chan) - along_y(out.offset(-SKIRT_A, JoinType.Miter), -POCKET, SKIRT_END + 1)) + hooks()[0]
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
    return face() + (solid - along_y(out.offset(-SKIRT_B, JoinType.Miter), -POCKET, SKIRT_END + 1)) + hooks()[0]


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
    fl = box.floor
    rep["pocket_mm"] = POCKET
    A, strip = cap_a()
    B = cap_b()
    cupm, cup_l = cup()
    hk, slots, pockets = hooks()
    for nm, m in (("front A", A), ("front B", B), ("cup", cupm)):
        assert C.components(m) == 1, (nm, C.components(m))
    # the hooks' pockets keep at least 0.8 mm of wall to the holes
    rep["hook_pocket_to_holes_mm3"] = round((C.hole_cutters(C.holes(), fl) ^ C.add(
        [ext(rect(b[0] - 0.8, -1, b[3] + 0.8, b[4] + 0.8), b[2], b[5]) for b in (p.bounding_box() for p in pockets.decompose())])).volume(), 3)
    assert rep["hook_pocket_to_holes_mm3"] < 0.01, rep
    # fit: the fronts clear the sleeve and the shut drawer (the foam strip and the wipers are meant to press on the bore)
    rigid_b = B ^ (face() + along_y(skirt_outer(), -POCKET - 1, 2) + hk)    # B without its wiper lips
    for k, cap, rigid in (("a", A, A), ("b", B, rigid_b)):
        rep[f"front_{k}_sleeve_overlap_mm3"] = round((S ^ rigid).volume(), 3)
        rep[f"front_{k}_drawer_overlap_mm3"] = round((D ^ cap).volume(), 3)
        rep[f"front_{k}_cassette_overlap_mm3"] = round(((cas + lid) ^ cap).volume(), 3)
    rep["front_b_wiper_interference_mm3"] = round((S ^ B).volume(), 1)
    rep["foam_strip_compressed_mm3"] = round((S ^ strip).volume(), 1)
    rep["foam_strip_front_overlap_mm3"] = round((A ^ strip).volume(), 3)
    for k in ("front_a_sleeve_overlap_mm3", "front_a_drawer_overlap_mm3", "front_b_drawer_overlap_mm3", "front_a_cassette_overlap_mm3",
              "front_b_cassette_overlap_mm3", "front_b_sleeve_overlap_mm3", "foam_strip_front_overlap_mm3"):
        assert rep[k] < 0.01, (k, rep)
    # the lock: pulled forward, the barbs catch on the plate's back; pushed back, the skirt stops on the plate's front
    rep["hook_flex_mm"] = BARB
    rep["barb_catch_mm"] = round(BARB - HOOK_CLR, 2)         # how far each barb overlaps the plate's back, worst case
    rep["front_play_on_drawer_mm"] = round(2 * HOOK_CLR, 2)
    rep["barbs_catch_pulled_mm3"] = round((D ^ hk.translate((0, -2 * HOOK_CLR - 0.1, 0))).volume(), 2)
    rep["skirt_stops_pushed_mm3"] = round((D ^ A.translate((0, HOOK_CLR + 0.1, 0))).volume(), 2)
    assert rep["barbs_catch_pulled_mm3"] > 0.5 and rep["skirt_stops_pushed_mm3"] > 0.5, rep
    arm_l = POCKET + HOOK_CLR + 0.4
    rep["hook_arm_strain_pct"] = round(100 * 1.5 * HOOK[0] * BARB / arm_l ** 2, 2)   # a cantilever's root strain, flexed BARB
    # pushing the front on: the barbs go through the slots with the arms flexed BARB inwards
    flexed = C.add([ext(rect(b[0] + (BARB if g < C.WS / 2 else -BARB), b[1], b[3] + (BARB if g < C.WS / 2 else -BARB), b[4]), b[2], b[5])
                    for (g, _), b in zip(hook_gaps(), (h.bounding_box() for h in sorted(hk.decompose(), key=lambda m: m.bounding_box()[0])))])
    rep["flexed_hooks_through_slots_mm3"] = round((D ^ flexed.translate((0, 0, 0))).volume(), 3)
    assert rep["flexed_hooks_through_slots_mm3"] < 0.01, rep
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
    # the drawer with its front comes out through the mouth (the drawer's bumps left off: they flex, as in the product;
    # the seal left off: it slides on the walls), and so does the silica cassette
    cut, bump, _ = C.bump_feature(box)
    unit = SealedBox().drawer() - cut + A
    rep["drawer_out_overlap_mm3"] = max(round((S ^ unit.translate((0, -dy, 0))).volume(), 3) for dy in range(0, int(C.LD + POCKET) + 6, 5))
    _, cbump, _ = SB.cassette_detent(box, C.LD + C.REAR_CLR)
    y_cas = C.LD + C.REAR_CLR + SB.SILICA_T
    rep["cassette_out_overlap_mm3"] = max(round((S ^ (cas - cbump + lid).translate((0, -dy, 0))).volume(), 3)
                                         for dy in range(0, int(y_cas + POCKET) + 6, 5))
    assert max(rep["drawer_out_overlap_mm3"], rep["cassette_out_overlap_mm3"]) < 0.01, rep
    # stacked, fronts on; the front stands on the table with the drawer (both bottoms at the floor's height)
    boxA = S + A
    rep["stacked_overlap_with_fronts_mm3"] = round((boxA ^ boxA.translate((0, 0, box.hs))).volume(), 3)
    assert rep["stacked_overlap_with_fronts_mm3"] < 0.01, rep
    rep["front_bottom_to_drawer_bottom_mm"] = round(A.bounding_box()[2] - D.bounding_box()[2], 3)
    assert abs(rep["front_bottom_to_drawer_bottom_mm"]) < 0.01, rep
    rep["cup_front_a_overlap_mm3"] = round((cupm ^ A).volume(), 3)
    assert rep["cup_front_a_overlap_mm3"] < 0.01, rep
    rep["box_mm"] = [round(C.WS + 2 * EAR[0], 1), round(box.ls + POCKET + FACE_T, 1), round(box.hs + C.RIB[2], 1)]
    rep["box_without_ears_mm"] = [round(C.WS, 1)] + rep["box_mm"][1:]
    sp = C.stand_pose(S, box.ls).bounding_box()
    rep["sleeve_print_mm"] = [round(sp[3] - sp[0], 1), round(sp[4] - sp[1], 1), round(sp[5] - sp[2], 1)]
    rep["sleeve_g"], rep["drawer_g"] = grams(S, PLA), grams(D, PLA)
    rep["front_a_g"], rep["front_b_g_tpu"], rep["cup_g"] = grams(A, PLA), grams(B, TPU), grams(cupm, PLA)
    rep["strip_length_mm"] = round(2 * (skirt_outer().bounds()[2] - skirt_outer().bounds()[0] + skirt_outer().bounds()[3] - skirt_outer().bounds()[1]), 0)
    return box, S, D, A, B, strip, (cupm, cup_l), rep, gel_g, lid, hk


def it(file, name, color, at=(0, 0, 0), role="part", **kw):
    return {"file": file, "name": name, "color": color, "at": [round(v, 2) for v in at], "role": role, **kw}


def tsum(*ts):
    m = sum(int(t.split("h")[0]) * 60 + int(t.split("h")[1]) for t in ts)
    return f"{m // 60}h{m % 60:02d}"


MODELS = [
    dict(key="a", folder="a-foam-sealed-front", code="C2-A", name="Foam-sealed front",
         summary="A PLA or PETG front clipped onto the drawer plugs the sleeve's mouth when the drawer is shut; a self-adhesive "
                 "closed-cell foam strip round its skirt presses on all four walls. Bought strip, simple print."),
    dict(key="b", folder="b-tpu-sealed-front", code="C2-B", name="TPU-sealed front",
         summary="The front printed in TPU 95A, two wiper lips round its skirt pressing 0.4 mm into the walls. Nothing to buy, "
                 "but it needs a printer that handles TPU, and its hooks are TPU too."),
]


def main():
    box, S, D, A, B, strip, (cupm, cup_l), rep, gel_g, lid, hk = build()
    fl, hs, rz = box.floor, box.hs, box.rounds_z()
    for f in OUT.rglob("*.stl") if OUT.exists() else []:     # renders, README and prototype.json stay
        f.unlink()
    sh = OUT / "_shared"
    st = f"{CID}_c2"
    F.save(F.stand_in_rounds(C.CAL, C.holes(), 0.0), sh / f"{CID}_rounds.stl")
    F.save(C.stand_pose(S, box.ls), sh / f"{st}_sleeve.stl")
    F.save(D, sh / f"{st}_drawer.stl")
    F.save(C.stand_pose(cupm, cup_l), sh / f"{st}_seal-test-cup.stl")
    C.save_raw(hk, sh / "_assembly" / f"{st}_hooks.stl")
    SR = "../../_shared/"
    cas_at = (0, 0, fl)                                    # the product's cassette (as used) and lid (stored plate down)
    lid_at = (0, 0, round(lid.bounding_box()[2], 3))
    ov = {"drawer": PROD_REL + f"_assembly/{CID}_drawer-latch.stl", "sleeve": PROD_REL + f"_assembly/{CID}_sleeve-latch.stl"}
    oy = -(C.LD - 30.0)
    G_, S_ = {"sleeve": {"alpha": 0.3}}, C.S_
    for m in MODELS:
        k = m["key"]
        cap = A if k == "a" else B
        folder = OUT / CID / m["folder"]
        stc = f"{CID}_c2{k}"
        F.save(cap_print(cap), folder / f"{stc}_front.stl")
        C.save_raw(cap, folder / "_assembly" / f"{stc}_front.stl")
        if k == "a":
            C.save_raw(strip, folder / "_assembly" / f"{stc}_foam-strip.stl")
        cap_c = C_CAP_A if k == "a" else C_CAP_B
        sleeve = it(SR + f"{st}_sleeve.stl", "Sleeve", C.C_SLEEVE, (0, -POCKET, 0), stand=True)
        drawer = lambda dy=0: it(SR + f"{st}_drawer.stl", "Drawer", C.C_DRAWER, (0, dy, fl))
        rounds = lambda dy=0: it(SR + f"{CID}_rounds.stl", "Rounds (stand-ins)", C.C_ROUND, (0, dy, rz), "rounds")
        silica = [it(PROD_REL + f"_assembly/{CID}_silica-cassette.stl", "Silica cassette", SB.C_CAS, cas_at, "accessory"),
                  it(PROD_REL + f"{CID}_silica-cassette-lid.stl", "Silica cassette lid", SB.C_LID, lid_at, "accessory", flip=True)]
        front = lambda dy=0, z=0: [it(f"_assembly/{stc}_front.stl", "Sealing front", cap_c, (0, dy, z))] + (
            [it(f"_assembly/{stc}_foam-strip.stl", "Foam strip (bought)", C_FOAMSTRIP, (0, dy, z), "accessory")] if k == "a" else [])
        unit = lambda dy=0: [drawer(dy), rounds(dy)] + front(dy)
        stack = []
        for n in range(3):
            z = n * hs
            stack += [{**sleeve, "at": [0, -POCKET, round(z, 2)]}, {**drawer(), "at": [0, 0, round(z + fl, 2)]},
                      {**front()[0], "at": [0, 0, round(z, 2)]}]
        views = {
            "sealed": {"name": "Sealed", "description": "Drawer shut, its front in the sleeve's mouth; rounds and the silica cassette inside.",
                       "items": [sleeve] + unit() + silica},
            "open": {"name": "Drawer open", "description": "Pulled out by the front's grip ears, 30 mm left in the sleeve: the front comes with the drawer.",
                     "items": [sleeve] + unit(oy) + silica},
            "fit": {"name": "Fitting the front", "description": "Once, out of the sleeve: the front pushes onto the drawer's plate and its two hooks click behind it.",
                    "items": [drawer(), rounds()] + front(-25)},
            "stack": {"name": "Stack of 3", "description": "Three sealed boxes, ribs in grooves.", "items": stack},
            "seal-test": {"name": "Seal test", "description": "The seal test cup and the front: try the fit and the seal before a whole box.",
                          "items": [it(SR + f"{st}_seal-test-cup.stl", "Seal test cup", C.C_SLEEVE, (0, -POCKET, 0), stand=True)] + front(-30)},
        }
        hooks_i = lambda grp: C.A_item("hooks", SR + f"_assembly/{st}_hooks.stl", "Hooks", cap_c, (0, 0, 0), grp, overlay=True)
        fr = [{**f_, "id": ["front", "strip"][n], "group": ["drawer", "front"]} for n, f_ in enumerate(front())]
        zc = (fl + hs) / 2
        open_items = [
            {**sleeve, "id": "sleeve"}, *silica,
            {**drawer(), "id": "drawer", "group": ["drawer"]}, {**rounds(), "id": "rounds", "group": ["drawer"]}, *fr,
            hooks_i(["drawer"]),
            C.A_item("drawer-latch", ov["drawer"], "Drawer latch", C.C_DRAWER, (0, 0, fl), ["drawer", "latch"], overlay=True),
            C.A_item("sleeve-latch", ov["sleeve"], "Sleeve latch", C.C_SLEEVE, (0, 0, 0), ["latch"], overlay=True),
            C.arrow("pull", (0, -30, 0), (C.WS / 2, -POCKET - FACE_T - 3, zc), ["drawer"]),
            C.arrow("push", (0, 30, 0), (C.WS / 2, -POCKET - FACE_T - 35, zc), ["drawer"])]
        seal = (f"a {FOAM[0]:g} × {FOAM[1]:g} mm foam strip round its skirt stands {rep['foam_reach_mm']:g} mm proud of the walls and is "
                f"squeezed {rep['foam_compression_pct']} % all round" if k == "a" else
                f"two TPU wiper lips round its skirt press {rep['wiper_reach_mm']:g} mm into the walls all round")
        seal_ghost = {**G_, "front": {"alpha": 0.35}, "strip": {"alpha": 0.35}}
        open_steps = [
            S_(f"Sealed. The drawer's front sits in the sleeve's mouth: its skirt goes {SKIRT_END + POCKET:g} mm in and {seal} "
               "(sleeve shown see-through).", {**G_, "front": {"hl": 1}}, 0.8, 3.0),
            S_(f"The front is locked onto the drawer: two hooks go through its plate and their barbs catch {rep['barb_catch_mm']:g} mm "
               "behind it (front shown see-through).", {**seal_ghost, "hooks": {"hl": 1}}, 0.6, 2.6),
            S_(f"Pull the front by its two grip ears: the drawer comes with it, and its {C.BUMP:g} mm bumps click out of their dimples.",
               {**G_, "drawer": {"move": [0, -4, 0]}, "front": {"alpha": 1}, "strip": {"alpha": 1}, "pull": {}, "latch": {"hl": 1}}, 1.0, 1.8),
            S_("The seal leaves the mouth and the drawer slides out.", {**G_, "drawer": {"move": [0, oy + 4, 0]}, "pull": {}}, 2.4, 0.6),
            S_(f"Open: {C.rows_out(oy)} of the {C.ROWS} rows are out. The silica cassette stays in the bay at the back.", {"sleeve": {"alpha": 1}}, 0.6, 2.2),
            S_("Push it back by the front: the seal slides into the mouth…", {**G_, "drawer": {"move": [0, -oy - 4, 0]}, "push": {}, "front": {"hl": 1}}, 2.4, 0.6),
            S_("…until the front's face meets the sleeve and the bumps click: sealed.", {**G_, "drawer": {"move": [0, 4, 0]}, "push": {}, "latch": {"hl": 1}}, 0.8, 1.8),
            S_("Shut: the silica dries the air in the box, not the room's.", {"sleeve": {"alpha": 1}}, 0.6, 2.0)]
        lift = 25
        fit_items = [{**drawer(), "id": "drawer"}, {**rounds(), "id": "rounds"},
                     *[{**f_, "at": [0, -lift, 0], "id": ["front", "strip"][n], "group": ["front"]} for n, f_ in enumerate(front())],
                     C.A_item("hooks", SR + f"_assembly/{st}_hooks.stl", "Hooks", cap_c, (0, -lift, 0), ["front"], overlay=True),
                     C.arrow("on", (0, 20, 0), (C.WS / 2, -POCKET - FACE_T - lift - 25, zc), ["front"])]
        fit_steps = [
            S_("Once, before the first use: the drawer, out of its sleeve, and its sealing front.", {}, 0.4, 1.8),
            S_(f"Push the front straight onto the drawer's plate. Its two hooks go through the slots in the plate, each flexing "
               f"{BARB:g} mm…", {"front": {"move": [0, lift - 1.0, 0], "alpha": 0.4}, "strip": {"alpha": 0.4}, "on": {}, "hooks": {"hl": 1}}, 1.8, 0.8),
            S_(f"…and click behind it: the barbs catch on the plate's back, {rep['barb_catch_mm']:g} mm each. The front stays on the "
               f"drawer for good, with {rep['front_play_on_drawer_mm']:g} mm of play so it lines up in the mouth by itself.",
               {"front": {"move": [0, 1.0, 0], "alpha": 0.4}, "strip": {"alpha": 0.4}, "hooks": {"hl": 1}}, 0.6, 2.8),
            S_("To take it off, press the two barbs in from above, through the pockets behind the plate, and pull.",
               {"front": {"alpha": 0.4}, "strip": {"alpha": 0.4}, "hooks": {"hl": 1}}, 0.4, 2.6),
            S_("On.", {"front": {"alpha": 1}, "strip": {"alpha": 1}}, 0.6, 1.2)]
        anims = {"open": {"name": "Opening and sealing", "description": "Pull by the front, the drawer comes with it; push it back in.",
                          "items": open_items, "steps": open_steps},
                 "fit": {"name": "Fitting the front", "description": "Once: the front clicks onto the drawer.", "items": fit_items, "steps": fit_steps}}
        sh_t, cap_t = SLICED["shared"], SLICED[k]["cap"]
        if k == "a":
            box_print = (f"about {tsum(sh_t['sleeve'][0], sh_t['drawer'][0], cap_t[0])}, {round(sh_t['sleeve'][1] + sh_t['drawer'][1] + cap_t[1], 1)} g "
                         f"PLA: sleeve {sh_t['sleeve'][0]}, {sh_t['sleeve'][1]} g standing on its closed end; drawer {sh_t['drawer'][0]}, "
                         f"{sh_t['drawer'][1]} g flat; front {cap_t[0]}, {cap_t[1]} g face down, PLA or PETG (slicer estimates, 0.4 mm nozzle)")
        else:
            box_print = (f"sleeve {sh_t['sleeve'][0]}, {sh_t['sleeve'][1]} g PLA standing on its closed end; drawer {sh_t['drawer'][0]}, "
                         f"{sh_t['drawer'][1]} g PLA flat (slicer estimates, 0.4 mm nozzle); front about {cap_t[1]} g TPU 95A face down "
                         f"(at an assumed 1.21 g/cm³), {cap_t[0]} at PLA speeds: longer at the slow speeds TPU needs")
        specs = {
            "Holds": f"50 rounds of {C.INS['name']}, case head down in hexagonal holes (10 rows of 5), and the product's silica cassette ({gel_g:g} g of silica gel)",
            "Box": (f"{rep['box_mm'][0]} × {rep['box_mm'][1]} × {rep['box_mm'][2]} mm with the front's grip ears and the ribs "
                    f"({rep['box_without_ears_mm'][0]} wide without the ears); boxes stack {hs:g} mm apart"),
            "Seal": (f"a {FOAM[0]:g} × {FOAM[1]:g} mm self-adhesive closed-cell foam strip (EPDM or neoprene sponge weatherstrip; the size is an "
                     f"assumption), about {rep['strip_length_mm'] / 10:.0f} cm, in a {CHAN_D:g} mm channel round the front's skirt: "
                     f"{rep['foam_reach_mm']:g} mm proud of the walls, squeezed {rep['foam_compression_pct']} % when shut. Start and "
                     "end the strip at the middle of the bottom, ends butted" if k == "a" else
                     f"two wiper lips round the TPU front's skirt, {WIPER[0]:g} mm at the base, 45° flanks, {rep['wiper_reach_mm']:g} mm into the walls"),
            "Front on the drawer": (f"two hooks ({HOOK[0]:g} × {HOOK[1]:g} mm arms) through slots in the drawer's plate; their barbs catch "
                                    f"{rep['barb_catch_mm']:g} mm behind it. Push the front on once: each arm flexes {BARB:g} mm and clicks. "
                                    f"It stays on, with {rep['front_play_on_drawer_mm']:g} mm of play so it lines up in the mouth; to take it off, "
                                    "press the barbs in from above through the pockets behind the plate"),
            "Print": box_print,
            "Use": ("Pull the front by its grip ears: the drawer comes with it (it clicks out, as the product's). Push it back by the front "
                    "until the face meets the sleeve and it clicks."),
            "Holds shut": "the product's two click bumps, plus the seal's grip on the walls",
            "Fit": f"front skirt {GAP} mm per side inside the sleeve; drawer plate {PLATE_IN} mm per side; hooks {HOOK_CLR} mm; the rest as the product",
            "Seal test": (f"{st}_seal-test-cup.stl, the sleeve's mouth on a {CUP_IN:g} mm closed box ({sh_t['cup'][0]}, {sh_t['cup'][1]} g PLA "
                          "standing, with a brim): try the front's fit and pull, then leave it in with indicator silica inside"),
        }
        parts = [{"file": SR + f"{st}_sleeve.stl", "name": "Sleeve (prints standing)", "color": C.C_SLEEVE},
                 {"file": SR + f"{st}_drawer.stl", "name": "Drawer", "color": C.C_DRAWER},
                 {"file": f"{stc}_front.stl", "name": "Sealing front (prints face down)" + (", TPU 95A" if k == "b" else ""), "color": cap_c},
                 {"file": SR + f"{st}_seal-test-cup.stl", "name": "Seal test cup (prints standing)", "color": C.C_SLEEVE},
                 {"file": PROD_REL + f"{CID}_silica-cassette.stl", "name": "Silica cassette (the product's, PETG)", "color": SB.C_CAS},
                 {"file": PROD_REL + f"{CID}_silica-cassette-lid.stl", "name": "Silica cassette lid (the product's, PETG)", "color": SB.C_LID}]
        meta = {"code": m["code"], "name": m["name"], "status": "concept", "summary": m["summary"], "specs": specs, "caliber": CID,
                "parts": parts, "views": views,
                "roles": {"part": "Box", "rounds": "Rounds (stand-ins)", "accessory": "Silica cassette" + (" and foam strip" if k == "a" else "")},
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
