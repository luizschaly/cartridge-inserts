"""Foam cartridge inserts v4: the v2 trays (light foam deck) and centre cassette, unchanged, with rail columns instead of
the end cassettes (prototype K2-B).

    cd products/foam-cartridge-inserts
    python3 generator/rails.py

The rail columns are the cartridge inserts' (products/cartridge-inserts/generator/rails.py): the trays share their
bands, pins and layer pitch, so each caliber's rail columns are the same part, checked here against the foam trays.
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "cartridge-inserts" / "generator"))
import rails as R                                                  # noqa: E402

if __name__ == "__main__":
    R.write_version(HERE.parent, "v4", "v2", "Light foam deck, centre cassette and rail columns (v2 trays, K2-B)",
                    "The v2 trays, foam pads and centre silica cassette, unchanged, with a rail column pair at each end instead "
                    "of the end cassettes (prototype K2-B): about 40 % less PETG a layer, and the centre cassette's silica. "
                    "The v2 end cassettes still fit the same pins.")
