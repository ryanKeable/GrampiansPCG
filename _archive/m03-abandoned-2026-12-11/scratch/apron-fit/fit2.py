"""Second reading of out/rows.json (after review 1): the apron's share of the relief, and its
slope against the cliff height. Writes out/fit2.json. Run from this folder with Tools/.venv's
Python. The strip crest tracker (04's strip_crest) is checked only inside C3: rows outside C3
are "tracker unverified"."""
import json
import numpy as np

rows = json.load(open("out/rows.json"))
A = {k: np.array([r[k] for r in rows], float) for k in ("r", "cliff_h", "apron_w", "apron_h", "relief")}
c3 = np.array([r["c3"] for r in rows])
sl = np.degrees(np.arctan(A["apron_h"] / A["apron_w"]))
rk = lambda x: np.argsort(np.argsort(x))  # noqa: E731
out = {}
for name, m in (("C3", c3), ("not_C3_tracker_unverified", ~c3)):
    b = np.polyfit(A["cliff_h"][m], sl[m], 1)
    out[name] = {"rows": int(m.sum()),
                 "apron_share_of_relief_p10_50_90": np.percentile(A["apron_h"][m] / A["relief"][m], [10, 50, 90]).round(2).tolist(),
                 "apron_slope_deg_p10_50_90": np.percentile(sl[m], [10, 50, 90]).round(1).tolist(),
                 "rho_cliff_slope": round(float(np.corrcoef(rk(A["cliff_h"][m]), rk(sl[m]))[0, 1]), 2),
                 "slope_deg_fit": [round(b[1], 1), round(b[0], 4)],
                 "slope_resid_std_deg": round(float((sl[m] - np.polyval(b, A["cliff_h"][m])).std()), 1)}
bC = np.polyfit(A["cliff_h"][c3], sl[c3], 1)
thirds = {}
for nm, (lo, hi) in (("S", (533, 600)), ("mid", (466, 533)), ("N", (400, 466))):
    m = (A["r"] >= lo) & (A["r"] < hi)
    R, ch = np.median(A["relief"][m]), np.median(A["cliff_h"][m])
    ah = 0.5 * R
    thirds[nm] = {"measured_apron_w": round(float(np.median(A["apron_w"][m]))),
                  "share_slope_model_w": round(float(ah / np.tan(np.radians(np.polyval(bC, R - ah))))),
                  "cliff_only_fit_w": round(500 + 2.27 * ch)}
out["C3_thirds_model_check"] = thirds
open("out/fit2.json", "w").write(json.dumps(out, indent=1))
print(json.dumps(out, indent=1))
