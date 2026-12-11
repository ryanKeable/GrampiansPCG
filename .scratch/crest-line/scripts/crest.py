"""Runner for the crest layer, which now lives in Tools/pgen/crest.py (moved 2026-12-11;
try 4's own code is kept in out/crest_try4.py.txt).

Usage: python crest.py [seed ...]        (default: 42 101 202 303)
Writes out/seed<N>.npz (z at 10 m, crest x per row, the trend) and out/seed<N>.json (every
drawn value).
"""

import json
import sys

import numpy as np

from common import OUT, ROOT

sys.path.insert(0, str(ROOT / "Tools"))  # until the generator has its own environment
from pgen import Dials, build  # noqa: E402


def main(seeds):
    OUT.mkdir(parents=True, exist_ok=True)
    for sd in seeds:
        z, xc, h, info = build(sd, Dials())
        np.savez_compressed(OUT / f"seed{sd}.npz", z=z, xc=xc, h=h)
        (OUT / f"seed{sd}.json").write_text(json.dumps(info, indent=1, default=float))
        print(sd, "z %.0f-%.0f" % (z.min(), z.max()), "summit y %.0f z %.0f" % (info["summit_y"], info["summit_z"]),
              "peaks", len(info["peaks_y"]))


if __name__ == "__main__":
    main([int(a) for a in sys.argv[1:]] or [42, 101, 202, 303])
