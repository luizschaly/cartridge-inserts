"""Keep one copy of identical model files and point every reference at it; check that every referenced file exists.

    python3 tools/dedupe.py              # merge duplicates (STL and SVG under products/*/models and */prototype)
    python3 tools/dedupe.py --dry-run    # only list what would change
    python3 tools/dedupe.py --check      # only check that every file named in a config.json or model.json exists

Two files are merged only if they have the same name and the same bytes, so a file keeps its name wherever it is used
(the viewer's print planner and the slicer estimates go by name). The copy that stays is, in this order of preference:
a released model rather than a prototype's; one in the plain product rather than its foam variant (cartridge inserts,
then cartridge slider, then the foam products); the oldest version (old versions never change, newer ones are
rebuilt). References are rewritten in every products/*/config.json (paths relative to the product folder) and every
prototype model.json (paths relative to its folder); a reference may point into another product ("../cartridge-inserts/
models/v8/..."). The generators write their own copies again when they rebuild; tools/build_all.py runs this afterwards,
so the result is the same every time.

Removing a version: run --check afterwards. A file another version or product uses must be moved, not deleted.
"""
import collections
import hashlib
import json
import os
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PRODUCTS = ["cartridge-inserts", "cartridge-slider", "foam-cartridge-inserts", "foam-cartridge-slider"]
EXT = (".stl", ".svg")
MAP = ROOT / "tools" / "dedupe-map.json"     # every merged path and the copy that replaced it


def natural(s):
    return [int(t) if t.isdigit() else t for t in re.split(r"(\d+)", s)]


def rank(p):
    """Sort key: the copy to keep comes first."""
    rel = p.relative_to(ROOT / "products").parts             # (product, models|prototype, version|iteration, ...)
    prod = PRODUCTS.index(rel[0]) if rel[0] in PRODUCTS else len(PRODUCTS)
    return (rel[1] != "models", prod, natural(rel[2]), natural(str(p)))


def json_files():
    """(json path, folder its paths are relative to)."""
    for prod in sorted((ROOT / "products").iterdir()):
        if (prod / "config.json").exists():
            yield prod / "config.json", prod
        for mj in sorted((prod / "prototype").rglob("model.json")) if (prod / "prototype").exists() else []:
            yield mj, mj.parent


def strings(o):
    if isinstance(o, str):
        yield o
    elif isinstance(o, dict):
        for v in o.values():
            yield from strings(v)
    elif isinstance(o, list):
        for v in o:
            yield from strings(v)


def replace(o, f):
    if isinstance(o, str):
        return f(o)
    if isinstance(o, dict):
        return {k: replace(v, f) for k, v in o.items()}
    if isinstance(o, list):
        return [replace(v, f) for v in o]
    return o


def rel(target, base):
    return Path(os.path.relpath(target, base)).as_posix()


def check():
    missing = []
    for jf, base in json_files():
        for s in strings(json.loads(jf.read_text())):
            if s.lower().endswith(EXT + (".jpg", ".png")) and "/" in s and not (base / s).resolve().exists():
                missing.append(f"{jf.relative_to(ROOT)}: {s}")
    return missing


def dedupe(dry):
    groups = collections.defaultdict(list)
    for prod in sorted((ROOT / "products").iterdir()):
        for sub in ("models", "prototype"):
            for p in sorted((prod / sub).rglob("*")) if (prod / sub).exists() else []:
                if p.suffix.lower() in EXT and p.is_file() and "viewer-meshes" not in p.parts:
                    groups[(p.name, hashlib.sha1(p.read_bytes()).hexdigest())].append(p)
    moves = {}                                                 # duplicate -> the copy that stays (absolute paths)
    for ps in groups.values():
        if len(ps) > 1:
            ps = sorted(ps, key=rank)
            if "prototype" in ps[0].relative_to(ROOT / "products").parts[1:2]:
                continue                                       # nothing points into a prototype: they get deleted
            for d in ps[1:]:
                moves[d.resolve()] = ps[0].resolve()
    known = {(ROOT / k).resolve(): (ROOT / v).resolve() for k, v in (json.loads(MAP.read_text()) if MAP.exists() else {}).items()}
    redirect = {**{k: v for k, v in known.items() if v.exists() and not k.exists()}, **moves}   # only for a path still gone
    changed = 0
    for jf, base in json_files():
        old = json.loads(jf.read_text())

        def f(s, base=base):
            if not s.lower().endswith(EXT):
                return s
            t = redirect.get((base / s).resolve())
            return rel(t, base) if t else s
        new = replace(old, f)
        if new != old:
            changed += 1
            if not dry:
                jf.write_text(json.dumps(new, indent=1, ensure_ascii=False) + "\n")
    saved = sum(d.stat().st_size for d in moves)
    for d, t in sorted(moves.items()):
        if dry:
            print(f"{d.relative_to(ROOT)}  ->  {t.relative_to(ROOT)}")
        else:
            d.unlink()
    if not dry and moves:
        MAP.write_text(json.dumps(dict(sorted({**{str(k.relative_to(ROOT)): str(v.relative_to(ROOT)) for k, v in known.items()},
                                               **{str(k.relative_to(ROOT)): str(v.relative_to(ROOT)) for k, v in moves.items()}}.items())), indent=1) + "\n")
    if not dry:
        for prod in (ROOT / "products").iterdir():                # folders left empty
            for d in sorted(prod.rglob("*"), key=lambda p: -len(p.parts)):
                if d.is_dir() and not any(d.iterdir()):
                    d.rmdir()
    return len(moves), saved, changed


def main():
    if "--check" in sys.argv:
        m = check()
        print("\n".join(m) if m else "every referenced file exists")
        sys.exit(1 if m else 0)
    dry = "--dry-run" in sys.argv
    n, saved, changed = dedupe(dry)
    print(f"{'would merge' if dry else 'merged'} {n} duplicate files, {saved / 1e6:.1f} MB; {changed} JSON files {'to rewrite' if dry else 'rewritten'}")
    if not dry:
        m = check()
        if m:
            print("MISSING:\n" + "\n".join(m))
            sys.exit(1)


if __name__ == "__main__":
    main()
