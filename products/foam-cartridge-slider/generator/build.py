"""Foam cartridge slider: the cartridge slider's box (prototype C1-D, locking stack, with C2-A's sealing front and
floor rails) with a light foam drawer, for every
caliber, with the cartridge slider's bay for an optional silica cassette.

    cd products/foam-cartridge-slider
    python3 generator/build.py

The geometry and the builder are the cartridge slider's (../cartridge-slider/generator/build.py and slider.py): the
same sleeve, sealing front and silica cassette, and the drawer with a 6.45 mm recess for a drop-in 6.35 mm closed-cell foam pad (the
foam cartridge inserts' pad, holes 0.90 x the case base). Under the pad only the floor with the round openings and a
few posts that carry the pad are left: the rounds stand on the floor and the foam holds them upright. 50 rounds, 10
staggered rows of 5, sized from the cartridge inserts' hole, pitch and height.

Writes models/v4/<caliber>/ and config.json, then refreshes the viewer's small copies.
"""
import sys
from pathlib import Path

PROD = Path(__file__).resolve().parent.parent                       # products/foam-cartridge-slider
sys.path.insert(0, str(PROD.parent / "cartridge-slider" / "generator"))
import build as S                                                    # noqa: E402  (the cartridge slider's builder)

VERSION = dict(key="v4", drawer="light", title="Modular sealed light foam drawer with a silica cassette", version="4.0",
               description="The cartridge slider's sleeve with a light foam drawer for all six calibers in the cartridge "
                           "slider's modular size (the .308 box's width and depth, its height or half of it), 50 rounds each "
                           "(the .22 LR 100): a "
                           "6.35 mm closed-cell foam pad over the floor and a few posts that carry it. The sleeve's closed end "
                           "has a bay for an optional silica cassette (PETG, vented walls and lid). A sealing front clicks onto the "
                           "drawer and closes the sleeve's mouth with a foam strip; the drawer runs on two floor rails.")


def main():
    S.write_config(PROD, VERSION, {
        "title": "Foam cartridge slider",
        "description": "A stackable, sealed box for 50 rounds in six calibers: the cartridge slider's sleeve, click drawer and "
                       "sealing front, with a drop-in 6.35 mm closed-cell foam pad. Under the pad only the floor and a few posts that carry it: the "
                       "rounds stand on the floor and the foam holds them upright.",
        "variants": {"insert": "Foam drawer"},
        "unit": "Box"})


if __name__ == "__main__":
    main()
