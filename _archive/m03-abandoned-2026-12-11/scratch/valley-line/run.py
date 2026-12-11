"""Layer 2 run: heights for Seeds 42, 101, 202, 303 into out/<tag>/, and the creek measure.
Run from Tools/: PYTHONPATH=. ../.pgen-venv/Scripts/python.exe ../.scratch/valley-line/run.py <tag>
Measure (per Seed, on the heights): the low line = lowest cell per row east of the cliff band
(from crest + 300 m to the east edge); its bearing against the crest's, its bends (std about a
straight fit, after a 150 m running median), and its fall."""
import json
import sys
from pathlib import Path

import numpy as np

from pgen import build
from pgen.shape import CELL, X, Y

OUT = Path(__file__).resolve().parent / "out" / sys.argv[1]
OUT.mkdir(parents=True, exist_ok=True)
res = {}
for s in (42, 101, 202, 303):
    z, xc, h, info = build(s)
    np.savez_compressed(OUT / f"seed{s}.npz", z=z, xc=xc, h=h)
    (OUT / f"seed{s}.json").write_text(json.dumps(info, indent=1, default=float))
    lo = np.array([int(np.argmin(np.where(X > xc[r] + 300, z[r], np.inf))) for r in range(len(Y))])
    xl = (lo + 0.5) * CELL
    xm = np.array([np.median(xl[max(0, r - 7): r + 8]) for r in range(len(Y))])
    bv, bc = np.polyfit(Y, xm, 1), np.polyfit(Y, xc, 1)
    zl = z[np.arange(len(Y)), lo]
    res[s] = {
        "low_bearing_deg": round(float(np.degrees(np.arctan(bv[0]))), 1),
        "crest_bearing_deg": round(float(np.degrees(np.arctan(bc[0]))), 1),
        "low_bends_std_m": round(float((xm - np.polyval(bv, Y)).std()), 0),
        "low_x_south_mid_north_m": [round(float(xm[i])) for i in (len(Y) - 1, len(Y) // 2, 0)],
        "fall_m_per_km": round(float((zl[-1] - zl[0]) / 4.0), 1),
        "gap_crest_to_low_south_north_m": [round(float(xm[i] - xc[i])) for i in (len(Y) - 1, 0)],
        "max_row_jump_m": float(np.abs(np.diff(xl)).max()),
    }
    print(s, res[s])
(OUT / "measure.json").write_text(json.dumps(res, indent=1))
