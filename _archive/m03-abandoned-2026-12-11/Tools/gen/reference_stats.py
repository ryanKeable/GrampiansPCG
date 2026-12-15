"""Freeze the reference statistics (fresh-start brief, step 1): every score measure on C2-C6 at 20 m, plus how far the other real
windows sit from each other on each texture statistic (median of the 6 pairs among C2, C4, C5, C6). Run once; refuses to overwrite unless --force (the score must not drift).
    Tools/.venv/Scripts/python.exe -m gen.reference_stats
"""
import itertools
import json
import sys

import numpy as np

from gen import common as cm
from gen import score as sc


def main(force=False):
    if sc.REF.exists() and not force:
        sys.exit(f"{sc.REF.name} is frozen; pass --force to rebuild it")
    wins = cm.load_windows()
    meas = {n: sc.measure(z) for n, z in wins.items()}
    c3 = meas["C3"]["texture"]
    others = [n for n in cm.WINDOWS if n != "C3"]
    pairs = list(itertools.combinations(others, 2))                     # X2: real-to-real scale, not distance to C3 (6 pairs)
    spread = {k: float(np.median([sc.tdist(meas[a]["texture"][k], meas[b]["texture"][k]) for a, b in pairs])) for k in c3}
    ref = {"note": "Frozen by gen/reference_stats.py (2026-11-23; spread rebuilt 2026-11-24 as the median pairwise texture distance "
                   "among C2, C4, C5, C6, Phase 1 X2). Scoring grid 200 x 200 at 20 m (block mean of the 10 m DEM).",
           "spread": spread, "windows": meas}
    sc.REF.write_text(json.dumps(ref, indent=1))
    for k, v in spread.items():
        print(f"spread {k:18s} {v:.3f}")
    for k, v in meas["C3"]["forms"].items():
        print(f"C3 {k:24s} {v:9.2f}")


if __name__ == "__main__":
    main("--force" in sys.argv)
