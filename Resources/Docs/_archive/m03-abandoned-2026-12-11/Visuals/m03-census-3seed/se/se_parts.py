"""SE box: which macro part builds the Seeds' SE (upland ramp, outlier hills, SE spurs), and C3's grain at two bands. Analysis only."""
import json
import sys
from dataclasses import replace, fields
from pathlib import Path

import numpy as np
from scipy import ndimage

ROOT = Path(__file__).resolve().parents[5]
sys.path.insert(0, str(ROOT / "Tools"))
from relief import macro, visual_audit as va  # noqa: E402

RUN = ROOT / "Tools/data/relief_out/current_2026-11-30"
rec = json.loads((RUN / "run.json").read_text())["recipe"]
names = {f.name for f in fields(macro.GrampiansRecipe)}
base = macro.GrampiansRecipe(**{k: v for k, v in rec.items() if k in names})
base = replace(base, cell_m=20.0)          # coarse macro, enough for box parts
out = {}
for s in (42, 101, 202):
    r = replace(base, seed=s)
    S = macro._structure(r)
    m = macro._margin(r)
    crop = lambda a: np.flipud(a[m:-m, m:-m])[:200, :200]     # row 0 = south -> north-up
    box = (slice(75, 200), slice(125, 200))
    up = crop(S["up"] * r.east_upland_rise_m)[box]
    hills = crop(S["hills"])
    # where are the hills (whole Patch) and how tall
    hz = hills.max()
    iy, ix = np.unravel_index(hills.argmax(), hills.shape)
    out[s] = dict(upland_rise_in_box_p10_p90_m=[round(float(np.percentile(up, 10)), 1), round(float(np.percentile(up, 90)), 1)],
                  outlier_max_m=round(float(hz), 1), outlier_peak_xy_m=[int(ix * 20), int((199 - iy) * 20)],
                  outlier_area_km2_over_15m=round(float((hills > 15).sum() * 400 / 1e6), 3),
                  outlier_in_box_max_m=round(float(hills[box].max()), 1))
# C3 grain at two bands
z3 = va.windows20(("C3",))["C3"]
for lo, hi in ((40, 300), (100, 600), (200, 1000)):
    sm = ndimage.gaussian_filter(z3, lo / 20) - ndimage.gaussian_filter(z3, hi / 20)
    gy, gx = np.gradient(sm)
    ge, gn = gx[75:200, 125:200], -gy[75:200, 125:200]
    j = np.array([[(ge * ge).mean(), (ge * gn).mean()], [(ge * gn).mean(), (gn * gn).mean()]])
    th = 0.5 * np.arctan2(2 * j[0, 1], j[0, 0] - j[1, 1])
    w = np.linalg.eigvalsh(j)
    out[f"C3_band_{lo}_{hi}"] = dict(bearing=round(float(((90 - np.degrees(th)) % 180 + 90) % 180), 1), coherence=round(float((w[1] - w[0]) / w.sum()), 2))
print(json.dumps(out, indent=1))
(Path(__file__).parent / "parts.json").write_text(json.dumps(out, indent=1))
