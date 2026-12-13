import sys, json, os
sys.path.insert(0, r"D:/Unreal/Projects/PGenAusLandscape/Tools")
import numpy as np
from scipy.optimize import curve_fit
from relief import measures, visual_audit as VA, c3_features as cf
from gen import score, common as cm
import dem_stats as ds

def fit_range_m(lags_m, gamma, model="spherical"):
    h, g = np.asarray(lags_m, float), np.asarray(gamma, float)
    sph = lambda h, n, s, r: np.where(h < r, n + s * (1.5 * h / r - 0.5 * (h / r) ** 3), n + s)
    expo = lambda h, n, s, r: n + s * (1 - np.exp(-3 * h / r))
    (n, s, r), _ = curve_fit({"spherical": sph, "exponential": expo}[model], h, g,
                             p0=[g.min(), g.max(), h.max() / 2], bounds=([0, 0, 1e-9], [np.inf, np.inf, np.inf]))
    return {"nugget": float(n), "sill": float(s), "range_m": None if r >= h.max() else float(r)}

FOLDER = r"D:/Unreal/Projects/PGenAusLandscape/Tools/data/relief_out/f6_try13"
fields = {"Seed42": measures.seed_grid(FOLDER, 42), "C3": VA.windows20(("C3",))["C3"]}
BINS = [0, 5, 10, 15, 20, 30, 45, 90]
out = {}
for k, z in fields.items():
    z = np.asarray(z, float)
    sl = score.slope_deg(z)
    h, _ = np.histogram(sl[np.isfinite(sl)], bins=BINS)
    dirs, lags, G = cf.directional_variogram(z, 20.0, lags_m=(20, 40, 60, 100, 150, 200, 300, 500, 700, 1000))
    _, plan = cf.curvatures(z, 20.0, sigma=1.5)
    out[k] = {"shape": list(z.shape), "cell_m": 20,
              "slope_hist_deg_share": {f"{a}-{b}": round(float(x), 4) for a, b, x in zip(BINS[:-1], BINS[1:], h / h.sum())},
              "geomorphon": {n: round(float(v), 4) for n, v in zip(score.GEO, score.geomorphon_hist(z))},
              "drainage_density_km_km2": round(float(ds.drainage_density(z, 20.0)), 4),
              "variogram": fit_range_m(lags, G.mean(axis=0)),
              "mean_plan_curv_sigma1.5cells": float(np.nanmean(plan))}
json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "result.json"), "w"), indent=1, sort_keys=True)
print(json.dumps(out, indent=1, sort_keys=True))
