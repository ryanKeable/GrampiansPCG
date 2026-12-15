"""Measure the real crest on the 16 km strip, to set the generator's spreads. Read-only.

Usage: python measure.py
Writes out/measure.json and out/measure_profiles.png:
- peak spacings and peak-to-saddle drops along the crest (04 step 4c), outside the ridge gap;
- crest planform for C3 and C5: bearing and bend size about a straight line;
- cross-sections about the crest (crest height minus ground) for C3 and C5, south/mid/north.
"""
import json

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from common import CELL, CELLS, GAP_M, OUT, crest_extremes, strip_crest, strip_z


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    z = strip_z()
    nr, nc = z.shape
    cf = strip_crest(z)
    ch, keep, det = crest_extremes(z, cf)
    y_n = (nr - np.arange(nr)) * CELL - CELL / 2          # metres north of strip's south edge
    ok = lambda r: not (GAP_M[0] <= y_n[r] <= GAP_M[1])
    keep = [r for r in keep if ok(r)]
    peaks = [r for r in keep if det[r] > 0]
    sp = [abs(b - a) * CELL for a, b in zip(peaks, peaks[1:])
          if all(ok(q) for q in range(min(a, b), max(a, b)))]
    drops = []
    for a, b in zip(keep, keep[1:]):
        if (det[a] > 0) != (det[b] > 0) and all(ok(q) for q in range(a, b)):
            drops.append(abs(ch[a] - ch[b]))
    res = {"peak_spacing_m": sorted(sp), "peak_saddle_drop_m": sorted(round(d, 1) for d in drops)}

    # planform and cross-sections in C3 and C5
    offs = np.arange(-75, 76)                              # +-1500 m about the crest
    fig, axs = plt.subplots(1, 2, figsize=(12, 4.5), sharey=True)
    for j, (name, (r0, c0)) in enumerate(CELLS.items()):
        rows = np.arange(r0, r0 + 200)
        x = (cf[rows] - c0) * CELL
        yy = (r0 + 200 - rows) * CELL - CELL / 2
        A = np.vstack([yy, np.ones_like(yy)]).T
        k, b = np.linalg.lstsq(A, x, rcond=None)[0]
        resid = x - (k * yy + b)
        prof = {}
        for t, (a0, a1) in zip(("south", "mid", "north"), ((133, 200), (67, 133), (0, 67))):
            P = []
            for r in rows[a0:a1]:
                cols = np.clip(np.round(cf[r]).astype(int) + offs, 0, nc - 1)
                P.append(ch[r] - z[r, cols])
            P = np.median(np.array(P), axis=0)
            prof[t] = {int(o * CELL): round(float(v), 1) for o, v in zip(offs[::5], P[::5])}
            axs[j].plot(offs * CELL, -P, label=t)
        axs[j].set_title(f"{name}: ground minus crest height, about the crest")
        axs[j].set_xlabel("m east of crest"); axs[j].legend(); axs[j].grid(alpha=.3)
        res[name] = {
            "crest_x_south_north_m": [round(float(x[-1])), round(float(x[0]))],
            "bearing_deg_east_of_north": round(float(np.degrees(np.arctan(k))), 1),
            "bend_about_line_m_std_max": [round(float(resid.std()), 1), round(float(np.abs(resid).max()), 1)],
            "crest_height_min_max": [round(float(ch[rows].min())), round(float(ch[rows].max()))],
            "summit_y_m": round(float(yy[int(np.argmax(ch[rows]))])),
            "drop_below_crest": prof,
        }
    axs[0].set_ylabel("m")
    fig.tight_layout(); fig.savefig(OUT / "measure_profiles.png", dpi=90)
    (OUT / "measure.json").write_text(json.dumps(res, indent=1))
    print(json.dumps({k: v for k, v in res.items() if k not in ("C3", "C5")}))
    for n in CELLS:
        print(n, {k: v for k, v in res[n].items() if k != "drop_below_crest"})
        for t, p in res[n]["drop_below_crest"].items():
            print("  ", t, p)


if __name__ == "__main__":
    main()
