"""Cause values for the layered-rock composition, measured on the 16 km strip (04's frame).

Strip = DEM rows 2800-4400, cols 2400-3800 (10 m), block-meaned to 20 m, row 0 north; C5 = strip
rows 0-200, C3 = rows 400-600 (Tools/compare/sheet.py). The crest per row (`cf`) and the valley
low line (`low`) are 04's (steps4_lines.npz). Read-only. Run with Tools/.venv python from the
repo root. Writes .scratch/overnight/out/causes_measured.json.

Per 4 km window (200 rows, step 100):
- bearing: straight-line fit to the crest's x along the window, degrees east of north.
- crest height: mean; plunge = fitted rise of the crest height northward, m/km.
- dip-slope gradient: the interfluve envelope (90th percentile of height over +-200 m of rows,
  per column), its fall from 100 m to 1300 m west of the crest, as a slope in degrees.
- cliff slope: 10 m DEM slope (central differences) in the band 0-400 m east of the crest,
  50th and 90th percentile, degrees.
- east rise: slope of the 60 m-blurred ground from the low line to 1 km east of it, median.
- relief: crest height minus the low line's height.
- detail: std of the 20 m height minus its 60 / 120 / 240 m Gaussian blur, C3 and C5.
"""
import json
from pathlib import Path

import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parents[2]
DEM = ROOT / "Tools/data/grampians_clip_dem10m.tif"
L = np.load(ROOT / ".scratch/clean-harness/assets/04-dem/steps4_lines.npz")
d10 = np.array(Image.open(DEM), dtype=np.float64)[2800:4400, 2400:3800]
z = d10.reshape(800, 2, 700, 2).mean(axis=(1, 3))
cf, low, ch = L["cf"], L["low"], L["ch"]
gy, gx = np.gradient(d10, 10.0)
s10 = np.degrees(np.arctan(np.hypot(gx, gy)))


def blur1(a, s):
    from scipy.ndimage import gaussian_filter
    return gaussian_filter(a, s)


zb = blur1(z, 3.0)
out = {}
for r0 in range(0, 601, 100):
    rows = np.arange(r0, r0 + 200)
    y_km = (800 - rows) * 0.02  # km north of strip south edge
    b = np.polyfit(y_km * 1000, cf[rows] * 20.0, 1)[0]
    bearing = float(np.degrees(np.arctan(b)))
    jump = float(np.max(np.abs(np.diff(cf[rows]))) * 20)
    pl = float(np.polyfit(y_km, ch[rows], 1)[0])
    grads, cl50, cl90, er, rel = [], [], [], [], []
    for r in rows[10:-10]:
        c = int(round(cf[r]))
        env = np.percentile(z[r - 10 : r + 11], 90, axis=0)
        if c - 65 >= 0:
            grads.append((env[c - 5] - env[c - 65]) / 1200.0)
        band = s10[2 * r : 2 * r + 2, 2 * c : 2 * c + 40]
        cl50.append(np.percentile(band, 50))
        cl90.append(np.percentile(band, 90))
        if not np.isnan(low[r]):
            k = int(low[r])
            if k + 50 < 700:
                er.append((zb[r, k + 50] - zb[r, k]) / 1000.0)
            rel.append(ch[r] - zb[r, k])
    out[f"rows_{r0}_{r0+200}"] = {
        "contains": "C5" if r0 == 0 else ("C3" if r0 == 400 else ""),
        "max_crest_row_jump_m": round(jump),
        "bearing_deg": round(bearing, 1),
        "crest_mean_m": round(float(ch[rows].mean())),
        "plunge_m_per_km_north": round(pl, 1),
        "dip_gradient_deg_p25_med_p75": [round(float(np.degrees(np.arctan(np.percentile(grads, q)))), 1) for q in (25, 50, 75)] if grads else None,
        "cliff_slope_deg_p50_p90": [round(float(np.median(cl50)), 1), round(float(np.median(cl90)), 1)],
        "east_rise_deg_median": round(float(np.degrees(np.arctan(np.median(er)))), 1) if er else None,
        "relief_m_p10_med_p90": [round(float(np.percentile(rel, q))) for q in (10, 50, 90)] if rel else None,
    }
# C3 halves: south (rows 500-600) and north (400-500), for the along-strike change
for name, (a, b2) in {"C3_north": (400, 500), "C3_south": (500, 600)}.items():
    rows = np.arange(a, b2)
    out[name] = {"crest_mean_m": round(float(ch[rows].mean())), "crest_max_m": round(float(ch[rows].max())), "crest_min_m": round(float(ch[rows].min()))}
# C3 west edge vs low line (02 says within ~20 m)
c3 = z[400:600, 200:400]
# Detail amplitude (row 14): std of the 20 m height minus its Gaussian blur, per reference cell
from scipy.ndimage import gaussian_filter
for nm, (rr, cc) in {"C3": (400, 200), "C5": (0, 200)}.items():
    pp = z[rr : rr + 200, cc : cc + 200]
    out[f"{nm}_detail_std_m_blur60_120_240"] = [round(float((pp - gaussian_filter(pp, s)).std()), 1) for s in (3, 6, 12)]
out["C3_west_edge_m_min_med_max"] = [round(float(v)) for v in (c3[:, 0].min(), np.median(c3[:, 0]), c3[:, 0].max())]
Path(ROOT / ".scratch/overnight/out/causes_measured.json").write_text(json.dumps(out, indent=1))
print(json.dumps(out, indent=1))
