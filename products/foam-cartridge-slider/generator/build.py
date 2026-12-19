"""Foam cartridge slider: the cartridge slider's box (prototype C1-D, locking stack) with the light foam drawer, for
every caliber.

    cd products/foam-cartridge-slider
    python3 generator/build.py

The geometry and the builder are the cartridge slider's (../cartridge-slider/generator/build.py and build_c1.py): the
same sleeve and the drawer with a 6.45 mm recess for a drop-in 6.35 mm closed-cell foam pad (the foam cartridge inserts'
pad, holes 0.90 x the case base). Under the pad only the floor with the round openings and a few posts that carry the pad
are left: the rounds stand on the floor and the foam holds them upright (the cartridge slider's v2 foam drawer). 50
rounds, 10 staggered rows of 5, sized from the cartridge inserts v8 hole, pitch and height.

Writes models/<version>/<caliber>/ and config.json, then refreshes the viewer's small copies.
"""
import sys
from pathlib import Path

PROD = Path(__file__).resolve().parent.parent                       # products/foam-cartridge-slider
sys.path.insert(0, str(PROD.parent / "cartridge-slider" / "generator"))
import build as S                                                    # noqa: E402  (the cartridge slider's builder)

VERSIONS = {                                           # newest first
    "v2": dict(drawers={"insert": "light"}, calibers=S.ALL, silica=True, inherits="v1", title="Silica cassette at the closed end",
               version="2.0",
               description="v1 with the cartridge slider v4's sleeve, 8.5 mm longer at its closed end: room behind the drawer for "
                           "an optional silica cassette (PETG, vented walls and lid). The foam drawer, the fit test and the "
                           "stacking ribs are v1's."),
    "v1": dict(drawers={"insert": "light"}, calibers=S.ALL, title="Light foam drawer", version="1.0",
               description="The cartridge slider's sleeve with the light foam drawer (its v2 foam drawer) for all six calibers, "
                           "50 rounds each: a 6.35 mm closed-cell foam pad over the floor and a few posts that carry it."),
}


def main():
    S.write_config(PROD, VERSIONS, sys.argv[1:] or list(VERSIONS), {
        "title": "Foam cartridge slider",
        "description": "A stackable box for 50 rounds in six calibers: the cartridge slider's sleeve and click drawer, with a "
                       "drop-in 6.35 mm closed-cell foam pad. Under the pad only the floor and a few posts that carry it: the "
                       "rounds stand on the floor and the foam holds them upright.",
        "variants": {"insert": "Foam drawer"},
        "unit": "Box"})


if __name__ == "__main__":
    main()
