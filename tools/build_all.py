"""Rebuild every product from its generator, in the order the generators depend on each other, then tidy up.

    python3 tools/build_all.py

Order: the cartridge inserts first (trays, centre cassettes and rail columns, then their split halves), because the foam
cartridge inserts use their cassettes and rail columns and reuse their geometry; then the foam inserts; then the
cartridge slider, whose generator the foam cartridge slider calls; last the calibration plate, cut from all of them. After
the generators:

    tools/print_3mf.py     the print-ready 3MF files, one per print, from the STL files
    tools/dedupe.py        the generators write every file again: store each identical file once
    tools/viewer_meshes.py the viewer's small copies (the generators skip it while this runs)
    tools/estimates.py     warn about slicer estimates whose file changed
    tools/dedupe.py --check   every file a config.json or model.json names exists

The generators need manifold3d, trimesh, numpy and matplotlib (products/cartridge-inserts/generator/requirements.txt).
A rebuild with nothing changed leaves `git status` clean. Stops at the first step that fails.
"""
import os
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
P = "products/"
GENERATORS = [
    (P + "cartridge-inserts/generator/build.py", []),
    (P + "cartridge-inserts/generator/split.py", []),
    (P + "foam-cartridge-inserts/generator/build.py", []),
    (P + "cartridge-slider/generator/build.py", []),
    (P + "foam-cartridge-slider/generator/build.py", []),
    ("calibration/build.py", []),
]
AFTER = [
    ("tools/print_3mf.py", []),
    ("tools/dedupe.py", []),
    ("tools/viewer_meshes.py", ["--now"]),
    ("tools/estimates.py", []),
    ("tools/dedupe.py", ["--check"]),
]


def run(script, args, env):
    t0 = time.time()
    print(f"== {script} {' '.join(args)}", flush=True)
    script = ROOT / script
    r = subprocess.run([sys.executable, str(script), *args], cwd=script.parent.parent if "generator" in script.parts else ROOT,
                       env=env, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    tail = r.stdout.strip().splitlines()[-20 if r.returncode else -3:]
    print("\n".join("   " + line for line in tail), f"\n   ({time.time() - t0:.0f} s, exit {r.returncode})", flush=True)
    return r.returncode


def main(args):
    env = {**os.environ, "BUILD_ALL": "1"}
    for script, a in GENERATORS:
        if run(script, a, env):
            print(f"stopped: {script} failed")
            return 1
    warned = 0
    for script, a in AFTER:
        code = run(script, a, env)
        if code and script.endswith("estimates.py"):
            warned = 1                       # out-of-date estimates are a warning: slice those parts again
        elif code:
            print(f"stopped: {script} failed")
            return 1
    print("done" + (": some slicer estimates are out of date (tools/estimates.py lists them)" if warned else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
