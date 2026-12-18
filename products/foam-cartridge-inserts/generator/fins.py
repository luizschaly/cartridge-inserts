"""Foam cartridge inserts v3: the v2 trays (light foam deck), unchanged, with hex fins instead of the silica cassettes.

    cd products/foam-cartridge-inserts
    python3 generator/fins.py

The fins are the cartridge inserts' (products/cartridge-inserts/generator/fins.py): the trays share their bands, pins
and layer pitch, so each caliber's fins are the same parts, checked here against the foam trays.
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "cartridge-inserts" / "generator"))
import fins as FN                                                  # noqa: E402

if __name__ == "__main__":
    FN.write_version(HERE.parent, "v3", "v2", "Light foam deck with fins (v2 trays, K1-C fins)",
                     "The v2 trays and foam pads, unchanged, with three hex fins a layer instead of the silica cassettes "
                     "(prototype K1-C): about a quarter of the PETG. The v2 cassettes still fit the same pins for layers that "
                     "should hold silica gel.")
