"""Step 7 of the pipeline, diagnostics only (no thresholds): the same reads on C3 and on each Seed.
- dip valleys: the dip-valleys card's `measure.read` (20 m block mean, 04's crest tracker);
- valley low line: lowest cell per row from the crest + 300 m to the east edge, 150 m running
  median; its bearing against the crest's, bends, fall, gap to the crest south and north
  (the valley-line card's measure, on 10 m heights).
Run from the repo root with Tools/.venv python: checks.py <folder> -> out/<folder>/checks.json"""
import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / ".scratch/dip-valleys"))
sys.path.insert(0, str(ROOT / "Tools"))
from measure import read  # noqa: E402
from compare.sheet import crest_line  # noqa: E402

D = Path(__file__).resolve().parent / "out" / sys.argv[1]
dem = np.array(Image.open(ROOT / "Tools/data/grampians_clip_dem10m.tif"), dtype=np.float64)
c3 = dem[2800 + 800:2800 + 1200, 2400 + 400:2400 + 800]  # C3 = strip rows 400-600 at 20 m
panels = {"C3": c3, **{str(s): np.load(D / f"seed{s}.npz")["z"].astype(np.float64) for s in (42, 101, 202, 303)}}
Y = 4000 - (np.arange(400) + 0.5) * 10
res = {}
for n, z in panels.items():
    z20 = z.reshape(200, 2, 200, 2).mean(axis=(1, 3))
    r = read(z20)
    sp = np.array(r["spacing_m"])
    dv = {k: r[k] for k in r if k not in ("valleys",)}
    dv["spacing_cv"] = round(float(sp.std() / sp.mean()), 2) if len(sp) > 1 else None
    cf = np.repeat(crest_line(z20), 2) * 2 + 1  # crest col per 10 m row
    xc = (cf + 0.5) * 10
    X = (np.arange(400) + 0.5) * 10
    lo = np.array([int(np.argmin(np.where(X > xc[i] + 300, z[i], np.inf))) for i in range(400)])
    xl = (lo + 0.5) * 10
    xm = np.array([np.median(xl[max(0, i - 7):i + 8]) for i in range(400)])
    bv, bc = np.polyfit(Y, xm, 1), np.polyfit(Y, xc, 1)
    zl = z[np.arange(400), lo]
    res[n] = {
        "dip_valleys": dv,
        "low_bearing_minus_crest_deg": round(float(np.degrees(np.arctan(bv[0])) - np.degrees(np.arctan(bc[0]))), 1),
        "low_bends_std_m": round(float((xm - np.polyval(bv, Y)).std())),
        "low_fall_m_per_km": round(float((zl[-1] - zl[0]) / 4.0), 1),
        "gap_crest_to_low_south_north_m": [round(float(xm[-1] - xc[-1])), round(float(xm[0] - xc[0]))],
    }
    print(n, res[n])
(D / "checks.json").write_text(json.dumps(res, indent=1))
