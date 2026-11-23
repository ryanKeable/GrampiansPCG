"""Freeze the reference statistics (fresh-start brief, step 1): every score measure on C2-C6 at 20 m, plus how far the other real
windows sit from C3 on each texture statistic. Run once; refuses to overwrite unless --force (the score must not drift).
    Tools/.venv/Scripts/python.exe -m gen.reference_stats
"""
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
    spread = {k: float(np.mean([sc.tdist(meas[n]["texture"][k], c3[k]) for n in others])) for k in c3}
    ref = {"note": "Frozen 2026-11-23 by gen/reference_stats.py. Scoring grid 200 x 200 at 20 m (block mean of the 10 m DEM).",
           "spread": spread, "windows": meas}
    sc.REF.write_text(json.dumps(ref, indent=1))
    for k, v in spread.items():
        print(f"spread {k:18s} {v:.3f}")
    for k, v in meas["C3"]["forms"].items():
        print(f"C3 {k:24s} {v:9.2f}")


if __name__ == "__main__":
    main("--force" in sys.argv)
