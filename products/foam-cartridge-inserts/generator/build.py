"""Foam cartridge inserts: the cartridge inserts' v8 tray with a foam deck (prototype F1-C), for all six calibers.

    cd products/foam-cartridge-inserts
    python3 generator/build.py              # the newest version (v2), every caliber
    python3 generator/build.py v1 22-lr     # one version, one caliber

v2 (light deck): under each pad only the floor (with its round openings) and a few posts that carry the pad are left;
the rounds stand on the floor and the foam alone holds them upright. v1 keeps v8's hex holes under the pads (below).

Each tray is the v8 tray with a recess over each hole block; a 6.35 mm (1/4 in) pad of closed-cell foam with holes
smaller than the case drops into each recess. Under the pad the tray keeps v8's hex holes, the stacking pins and the
silica cassettes (copied unchanged from v8), so a layer stacks exactly as v8 does.

Each tray also comes split in two halves for 180 mm beds (the cartridge inserts' generator/split.py, slide-lock hooks
from prototype S1-D): <caliber>_insert-half.stl printed twice, or front and back halves where the tray isn't the same
turned round.

Writes models/v1/<caliber>/ (tray, split halves, two pads, cassettes and lids, fit strip STL, one SVG cut sheet), updates
config.json and refreshes the viewer's small copies (tools/viewer_meshes.py). Reads the v8 entries of
../cartridge-inserts/config.json and uses the helpers in common.py.
"""
import json
import shutil
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import common as F                                                 # noqa: E402  (also puts the cartridge generator on the path)
from common import B, JoinType, ext, rrect, union   # noqa: E402
from geometry import PLA, W, grams                                 # noqa: E402
import split as SPLIT                                              # noqa: E402  (the cartridge inserts' split trays)

PROD, CI = F.PROD, F.CI
VERSIONS = {                     # newest first; config.json lists them in this order
    "v2": dict(light=True, title="Light foam deck: floor and posts under the pads", version="2.0", design="F1-C, light deck",
               description="v1 with the plastic under the foam pads taken away: only the floor (with its round openings) and "
                           "a few posts that carry the pads are left. The rounds stand on the floor; the foam holds them "
                           "upright. Same pads, envelope, capacities, cassettes and stacking as v1."),
    "v1": dict(light=False, title="v8 tray with foam deck pads (F1-C)", version="1.0", design="F1-C",
               description="Cartridge inserts v8 with a 6.45 mm recess over each hole block and two drop-in 6.35 mm "
                           "closed-cell foam pads with holes 0.90 x the case base diameter. Same envelope, capacities, "
                           "cassettes and stacking as v8."),
}
POST_SPACING = 22.0              # light deck: posts at least this far apart (mm; assumption: the pad spans the rest)
PAD_T = F.SHEET_PAD              # foam sheet thickness, 6.35 mm (1/4 in)
GRIP = 0.90                      # pad hole = GRIP x case base diameter (prototype F1-C: 8.96 for 9mm, i.e. 0.90 x 9.93)
STRIP = (0.84, 0.87, 0.90, 0.93, 0.96)
C_FOAM = "#2E3742"

# Case diameter just above the rim / extractor groove, where the pad holds the case (mm). From published cartridge
# tables (Wikipedia's cartridge articles and its table of handgun and rifle cartridges; Outdoor Life for .22 LR); not
# SAAMI drawings, which weren't reachable. .38 TPC has no published figure: its 9mm Luger parent case is used.
CASE_BASE = {
    "9mm-luger": (9.93, "0.391 in, 9mm Luger tables"),
    "45-acp": (12.09, "0.476 in, .45 ACP tables"),
    "38-tpc": (9.93, "provisional: the 9mm Luger parent case's 0.391 in; no published .38 TPC figure found"),
    "357-mag": (9.63, "0.379 in, .357 Magnum tables"),
    "22-lr": (5.74, "0.226 in, .22 LR tables"),
    "308-win": (11.96, "0.4709 in, .308 Winchester tables"),
}


def build_caliber(c, v8c, ver="v2"):
    cid, light = c["id"], VERSIONS[ver]["light"]
    p8 = B.parts(v8c)
    cal, d8 = p8["cal"], p8["d"]
    H, holes = cal["H"], d8.holes
    regions = F.foam_regions(p8)
    block_holes = [F.inside_pts(r, holes) for r in regions]
    assert sum(map(len, block_holes)) == len(holes) == c["capacity"], (cid, [len(b) for b in block_holes])
    p = F.v8_parts(v8c, wrap=F.recess_wrap(union(regions), H))
    zpad = H - F.RECESS
    spacing = POST_SPACING

    rec = union(regions)
    # v8's hollow cores reach 1 mm past the pads (recess_wrap): that band is made solid up to the pads, so nothing is
    # left roofed over an empty core
    band = (rec.offset(1.0 + 0.05, JoinType.Round) - rec) ^ p["d"].deck_outline().offset(-0.4, JoinType.Round)

    def lighten(tray):                   # v2: nothing under the pads but the floor and the posts
        return F.lighten(tray, rec, holes, cal["rim"], cal["opening"], 0.0, H - cal["depth"], zpad, spacing, solid=band)
    posts = None
    if light:
        full_g = grams(p["tray"], PLA)
        p["tray"], posts = lighten(p["tray"])
        assert len(p["tray"].decompose()) == 1, cid
        rounds = F.stand_in_rounds(cal, holes, H - cal["depth"])
        assert (rounds ^ p["tray"]).volume() < 0.01, (cid, "posts in the rounds' way")
    clashes, bosses_ok = B.check(p)
    assert not clashes and bosses_ok, (cid, clashes, bosses_ok)

    base, base_src = CASE_BASE[cid]
    dp = round(GRIP * base, 2)
    pads = [r.offset(-F.PAD_CLR, JoinType.Round) - F.circles(bh, dp) for r, bh in zip(regions, block_holes)]
    webs = [F.min_web(pp) for pp in pads]

    out = PROD / "models" / ver / cid
    if out.exists():
        shutil.rmtree(out)
    out.mkdir(parents=True)
    rel = lambda n: f"models/{ver}/{cid}/{n}"
    z = F.save(p["tray"], out / f"{cid}_insert.stl")
    assert z == 0, z
    pad_solids = [ext(pp, zpad, zpad + PAD_T) for pp in pads]
    for pp, nm in zip(pad_solids, ("front", "back")):
        F.save(pp, out / f"{cid}_foam-pad-{nm}.stl")

    # the pads must stay clear of the tray and of the cassettes, on this layer and under the next one
    eb, el, _ = p["end"]
    cb, cl, _ = p["centre"]
    from geometry import rot180
    others = [p["tray"], p["tray"].translate((0, 0, cal["layer_pitch"]))] + \
             [m.translate((0, 0, H)) for m in (eb, el, rot180(eb), rot180(el), cb, cl)]
    overlap = sum((ps ^ o).volume() for ps in pad_solids for o in others)
    assert overlap < 0.5, (cid, overlap)

    # cassettes: v8's, copied unchanged
    items = []
    for it in v8c["cassettes"]["items"]:
        name = Path(it["file"]).name
        if not (out / name).exists():
            shutil.copyfile(CI / it["file"], out / name)
        items.append({**it, "file": rel(name)})

    # fit strip and the cut sheet: both pads side by side, the fit strip under them
    dias = [round(f * base, 2) for f in STRIP]
    w, h, xs, yh = F.strip_layout({"rim": max(cal["rim"], 7.0)}, len(dias))
    strip_cs = rrect(w, h, 2.0) - union([F.circle(dd / 2, x, yh) for x, dd in zip(xs, dias)])
    strip_lab = F.labels(xs, h - 3.4, dias)
    F.save(ext(strip_cs, 0, PAD_T) - ext(strip_lab, PAD_T - 0.3, PAD_T + 1), out / f"{cid}_fit-strip.stl")
    b0, b1 = pads[0].bounds(), pads[1].bounds()
    back = pads[1].translate((W + 6 - b1[0] + b0[0], b0[1] - b1[1]))
    sy = b0[1] - h - 8
    label = F.text2d(f"{c['name']} {ver} · pads {dp:.2f} · 6.35 mm closed-cell foam", 3.0).translate((b0[0] + (2 * W + 6) / 2, sy - 6))
    sheet = [(pads[0], "cut"), (back, "cut"), (strip_cs.translate((b0[0], sy)), "cut"),
             (strip_lab.translate((b0[0], sy)), "engrave"), (label, "engrave")]
    svg_name = f"{cid}_foam-pads_6.35mm.svg"
    F.svg(out / svg_name, sheet,
          f"Foam cartridge inserts {ver}, {c['name']}: the two deck pads and a fit strip, 1:1, for 6.35 mm (1/4 in) "
          f"closed-cell polyethylene (XLPE) or EVA foam. Pad holes drawn {dp:.2f} mm ({GRIP:.2f} x the {base} mm case "
          f"base); the cut widens them by its kerf. Cut and try the fit strip first. The label line is only a note.")

    pad_area = sum(pp.area() for pp in pads) / 100.0
    tray_g = grams(p["tray"], PLA)
    files = {"insert": rel(f"{cid}_insert.stl"), "foam_pad_front": rel(f"{cid}_foam-pad-front.stl"),
             "foam_pad_back": rel(f"{cid}_foam-pad-back.stl"), "fit_strip": rel(f"{cid}_fit-strip.stl"),
             "cut_sheet": rel(svg_name)}
    for k in ("centre_cassette", "centre_cassette_lid", "end_cassette", "end_cassette_lid"):
        files[k] = rel(Path(v8c["files"][k]).name)
    pad_items = [{"file": files["foam_pad_front"], "name": "Foam pad, front", "at": [0, 0, round(zpad, 2)], "color": C_FOAM},
                 {"file": files["foam_pad_back"], "name": "Foam pad, back", "at": [0, 0, round(zpad, 2)], "color": C_FOAM}]

    entry = {k: v8c[k] for k in ("id", "name", "label", "color", "cartridge", "capacity", "layout", "finger_notches", "height",
                                 "hole_shape", "hole_diameter", "hole_depth", "floor_opening", "round_exposed_above_insert",
                                 "layer_pitch", "stacks", "centre_pocket", "deck_over_core", "holes")}
    entry["cartridge"] = {**v8c["cartridge"], "case_base_diameter": base, "case_base_source": base_src}
    entry["hole_label"] = f"Foam pad Ø{dp:.2f} over hex {v8c['hole_diameter']} across flats"
    entry["pad"] = {"hole_diameter": dp, "rule": f"{GRIP:.2f} × case base diameter", "thickness": PAD_T,
                    "recess_depth": round(F.RECESS, 2), "clearance_per_side": F.PAD_CLR, "count": 2,
                    "area_cm2": round(pad_area, 1), "thinnest_foam": min(webs), "fit_strip": dias,
                    "material": "closed-cell polyethylene (XLPE) or EVA foam sheet, 6.35 mm (1/4 in)"}
    entry["mass_g"] = {"insert": tray_g, "cassettes_per_layer": v8c["mass_g"]["cassettes_per_layer"]}
    entry["files"] = files
    entry["parts"] = pad_items
    entry["cassettes"] = {**v8c["cassettes"], "items": items}
    note = (f"The v8 {c['name']} tray with a {F.RECESS:.2f} mm recess over each hole block and two drop-in pads of 6.35 mm "
            f"closed-cell foam (cut sheet: {svg_name}). Pad holes Ø{dp:.2f}, {GRIP:.2f} × the {base} mm case base: a "
            f"starting point, not a tested fit; cut the fit strip first ({dias[0]:.2f}–{dias[-1]:.2f}).")
    if base < cal["rim"] - 0.5:
        note += f" Rimmed case: the {cal['rim']} mm rim has to squeeze through the pad hole on the way in."
    if cid == "38-tpc":
        note += " .38 TPC: case size taken from its 9mm Luger parent, like the rim (provisional)."
    if light:
        rmin = min(r for _, _, r in posts)
        entry["hole_label"] = f"Foam pad Ø{dp:.2f}; no hex holes under it"
        entry["light_deck"] = {"posts": len(posts), "post_diameter_min": round(2 * rmin, 1), "floor": round(H - cal["depth"], 2),
                               "saves_g": round(full_g - tray_g, 1)}
        note = (f"Light deck: under the pads only the {H - cal['depth']:.1f} mm floor with its round openings and {len(posts)} posts "
                f"(Ø{2 * rmin:.1f} and up) that carry the pads are left, {full_g - tray_g:.1f} g less than v1. The rounds stand on the "
                "floor and the foam alone holds them upright: untested. " + note)
    entry["note"] = note

    # split version: the same tray cut in two halves joined by slide-lock hooks (the cartridge inserts' split.py)
    solid_pads = [ext(r.offset(-F.PAD_CLR, JoinType.Round), zpad, zpad + PAD_T) for r in regions]

    def pads_fit(both):
        assert sum((sp ^ both).volume() for sp in solid_pads) < 0.5, (cid, "pads in the split tray")
    ps = SPLIT.tray_for_split(v8c, wrap=F.recess_wrap(union(regions), H))
    if light:
        ps["tray"] = lighten(ps["tray"])[0]
    front, back, facts = SPLIT.split_caliber(ps, extra_check=pads_fit)
    entry["split"] = SPLIT.write(c, front, back, facts, out, rel)
    return entry, {"tray_g": tray_g, "v8_g": v8c["mass_g"]["insert"], "pad_hole": dp, "pad_cm2": round(pad_area, 1),
                   "thinnest_foam": min(webs), "holes": len(holes), **({"posts": len(posts), "saves_g": entry["light_deck"]["saves_g"]} if light else {})}


def main(args):
    ver = args[0] if args and args[0] in VERSIONS else next(iter(VERSIONS))
    only = [a for a in args if a not in VERSIONS]
    ci_cfg = json.loads((CI / "config.json").read_text())
    v8 = ci_cfg["versions"]["v8"]
    path = PROD / "config.json"
    cfg = json.loads(path.read_text())
    old = {c["id"]: c for c in cfg.get("versions", {}).get(ver, {}).get("calibers", [])}
    cals, report = [], {}
    for v8c in v8["calibers"]:
        cid = v8c["id"]
        if only and cid not in only:
            if cid in old:
                cals.append(old[cid])
            continue
        entry, rep = build_caliber(v8c, v8c, ver)
        if cid in old and "print_estimate" in old[cid]:
            entry["print_estimate"] = old[cid]["print_estimate"]   # refreshed by hand with the slicer; see README
        if cid in old and "print_estimate" in old[cid].get("split", {}):
            entry["split"]["print_estimate"] = old[cid]["split"]["print_estimate"]
        cals.append(entry)
        report[cid] = rep
        print(cid, rep, flush=True)
    for k in ("box", "insert"):
        cfg[k] = ci_cfg[k]
    cfg["print"] = {**ci_cfg["print"],
                    "material": "Trays PLA or PETG (PETG for anything that rides in a car); cassettes and lids PETG; pads cut from foam sheet",
                    "foam": "Pads: 6.35 mm (1/4 in) closed-cell polyethylene (XLPE) or EVA foam, cut by laser, CNC drag knife "
                            "or a craft knife round a 1:1 print of the SVG. Laser: check the sheet's safety data sheet, and "
                            "never laser foam that contains PVC. Pads can also be printed in a foaming TPU from the pad STL files."}
    spec = VERSIONS[ver]
    built = {"title": spec["title"], "version": spec["version"], "design": spec["design"], "description": spec["description"],
             "stacking": v8["stacking"], "calibers": cals}
    have = cfg.get("versions", {})
    later = {v: e for v, e in have.items() if v not in VERSIONS}      # versions other generators add (v4: generator/rails.py)
    cfg["versions"] = {**later, **{v: built if v == ver else have[v] for v in VERSIONS if v == ver or v in have}}
    cfg["calibers"] = {c["id"]: c["name"] for c in cals}
    path.write_text(json.dumps(cfg, indent=1, ensure_ascii=False) + "\n")
    return report


if __name__ == "__main__":
    rep = main(sys.argv[1:])
    print(json.dumps(rep, indent=1))
    subprocess.run([sys.executable, str(PROD.parent.parent / "tools" / "viewer_meshes.py")], check=True)
