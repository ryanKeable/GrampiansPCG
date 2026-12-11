"""Cliff and apron per row on the 16 km strip, 04's (d) method (signatures.py check_d), kept per
row and extended from C3's 200 rows to the whole strip. Read-only.
Run from Tools/: .venv/Scripts/python.exe ../.scratch/apron-fit/measure.py
Writes out/rows.json and out/fit.json: apron width against cliff height (and against relief =
crest z - apron-end z), per window."""
import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "clean-harness" / "assets" / "04-dem"))
from signatures import strip_crest  # noqa: E402

dem = np.array(Image.open(HERE.parents[1] / "Tools" / "data" / "grampians_clip_dem10m.tif"), dtype=np.float64)
z, cf = strip_crest(dem)
rows = []
for r in range(z.shape[0]):
    prof = z[r]; c0 = int(round(cf[r]))
    s = np.degrees(np.arctan(np.abs(np.gradient(prof, 20.0))))
    steep = np.where(s[c0:c0 + 40] > 25)[0]
    if len(steep) == 0:
        continue
    foot = c0 + steep.max()
    top = prof[c0:c0 + 5].max()
    seg = prof[foot:foot + 150]
    if len(seg) < 3:
        continue
    end = lowest = foot + int(np.argmin(seg))
    ss = s[foot + 1:lowest]
    for i in range(len(ss) - 2):
        if (ss[i:i + 3] < 3).all():
            end = foot + 1 + i; break
    width = (end - foot) * 20.0
    if width <= 0:
        continue
    rows.append({"r": r, "y_strip": 16000 - r * 20 - 10, "cliff_h": top - prof[foot], "cliff_w": (foot - c0) * 20.0,
                 "apron_w": width, "apron_h": prof[foot] - prof[end], "relief": top - prof[end],
                 "c3": 400 <= r < 600})
(HERE / "out").mkdir(exist_ok=True)
(HERE / "out" / "rows.json").write_text(json.dumps(rows, indent=0, default=float))
A = {k: np.array([x[k] for x in rows], float) for k in rows[0] if k != "c3"}
c3 = np.array([x["c3"] for x in rows])
fit = {}
for name, m in (("C3", c3), ("strip", np.ones_like(c3)), ("strip_not_C3", ~c3)):
    h, w, R = A["cliff_h"][m], A["apron_w"][m], A["relief"][m]
    b = np.polyfit(h, w, 1); res = w - np.polyval(b, h)
    fit[name] = {"rows": int(m.sum()), "apron_w_per_cliff_m": round(b[0], 2), "apron_w_at_0_m": round(b[1]),
                 "resid_std_m": round(res.std()), "rho_cliff_w": round(float(np.corrcoef(np.argsort(np.argsort(h)), np.argsort(np.argsort(w)))[0, 1]), 2),
                 "apron_share_of_relief_p10_50_90": [round(v, 2) for v in np.percentile(A["apron_h"][m] / R, [10, 50, 90])],
                 "cliff_h_p10_50_90": [round(v) for v in np.percentile(h, [10, 50, 90])],
                 "apron_w_p10_50_90": [round(v) for v in np.percentile(w, [10, 50, 90])]}
# C3 by thirds, south to north
for i, (lo, hi) in enumerate(((533, 600), (466, 533), (400, 466))):
    m = np.array([lo <= x["r"] < hi for x in rows])
    fit[f"C3_third_{['S','mid','N'][i]}"] = {k: round(float(np.median(A[k][m]))) for k in ("cliff_h", "cliff_w", "apron_w", "apron_h", "relief")}
(HERE / "out" / "fit.json").write_text(json.dumps(fit, indent=1))
print(json.dumps(fit, indent=1))
