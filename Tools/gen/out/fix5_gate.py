"""Whole-range gate (revise brief, 2026-11-23), run on every fix: C3 | output contour pair (50 m, labels every 100 m) and three measures.
1. West-side contour wander: per row, walk west from the cliff top (gen.faults.cliff_top) to where the ground first drops under the level;
   sd of that x after removing a straight trend over the rows (levels 400-650 m). Rows where the level is never crossed are skipped.
2. Crest height every 400 m: the highest cell west of 2.2 km E in the row at that N.
3. Height difference after 500 m smoothing (25-cell box): areas where |out - C3| > 40 m, largest first.
Usage (from Tools/, PYTHONPATH=.): python gen/out/fix5_gate.py <tag> [<tag> ...]  reads gen/out/<tag>_z.npy; writes gen/out/<tag>_range.png.
   python gen/out/fix5_gate.py run <tag> key=value ...   generates fix 4f plus these dials (values read as Python literals, so tuples work),
   saves gen/out/<tag>_z.npy, then gates it. The range picture is C3 | fix 4f | output.
"""
import ast
import json
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from scipy import ndimage as ndi

from gen import common as cm
from gen.faults import cliff_top
from relief import steps

N, CELL = 200, 20.0
LEVELS = (400, 450, 500, 550, 600, 650)
CREST_N = (3900, 3500, 3100, 2700, 2300, 1900, 1500, 1100, 700, 300)


def wander(z):
    top = cliff_top(z)
    out, half = {}, {}
    for L in LEVELS:
        rows, xs = [], []
        for i in range(N):
            j = top[i]
            if z[i, j] < L:
                continue
            while j > 0 and z[i, j] >= L:
                j -= 1
            if z[i, j] < L:
                rows.append(i); xs.append(j * CELL)
        rows, xs = np.array(rows), np.array(xs)
        out[L] = round(float((xs - np.polyval(np.polyfit(rows, xs, 1), rows)).std()), 0) if len(rows) > 20 else None
        if len(rows) > 20:   # lobe size: mean run (m along the range) between sign changes of the 100 m-smoothed residual
            res = ndi.uniform_filter1d(xs - np.polyval(np.polyfit(rows, xs, 1), rows), 5)
            half[L] = round(len(rows) * CELL / max(1, int((np.diff(np.sign(res)) != 0).sum())), 0)
    return out, half


def crest_every_row(z3, zo):
    """Crest rms (m) on every row from 300 to 3900 N, not just the 400 m sample rows (review of fix 5a: pins sit on the sample rows)."""
    rows = range(int(100 / CELL), int(3700 / CELL) + 1)
    return round(float(np.sqrt(np.mean([(zo[i, :110].max() - z3[i, :110].max()) ** 2 for i in rows]))), 0)


def crest(z):
    return {n: int(z[int(round((4000 - n) / CELL)), :int(2200 / CELL)].max()) for n in CREST_N}


def diff_areas(z3, zo, cut=40.0):
    d = ndi.uniform_filter(zo, 25, mode="nearest") - ndi.uniform_filter(z3, 25, mode="nearest")
    res = []
    for sign in (1, -1):
        lab, n = ndi.label(sign * d > cut)
        for k in range(1, n + 1):
            m = lab == k
            r, c = np.nonzero(m)
            res.append({"km2": float(round(m.sum() * CELL * CELL / 1e6, 2)), "mean_m": float(round(float(d[m].mean()), 0)),
                        "E": [int(c.min() * CELL), int(c.max() * CELL)], "N": [int(4000 - r.max() * CELL), int(4000 - r.min() * CELL)]})
    return sorted(res, key=lambda a: -a["km2"]), round(float(np.abs(d).mean()), 1)


FIX4F = dict(east_up_shape=3, hill_x_m=3600, hill_y_m=1900, hill_r_m=380, hill_stretch=2.2, hill_bearing_deg=35, hill_h_m=140)


def contour_pair(z3, zo, label, path):
    zb = np.load(cm.GEN / "out" / "fix4f_hill_z.npy").astype(float)
    fig, ax = plt.subplots(1, 3, figsize=(15, 5.2), dpi=80)
    for a, z, t in zip(ax, (z3, zb, zo), ("C3", "before (fix 4f)", label)):
        a.imshow(cm.hillshade(z, CELL), cmap="gray", extent=(0, 4000, 0, 4000), origin="upper")
        cs = a.contour(np.arange(N) * CELL + 10, 4000 - np.arange(N) * CELL - 10, z, levels=np.arange(250, 1000, 50), colors="orange", linewidths=0.6)
        a.clabel(cs, levels=[l for l in cs.levels if l % 100 == 0], fontsize=6, fmt="%d")
        a.set_title(f"{t}: 50 m contours, labels every 100 m", fontsize=9); a.tick_params(labelsize=6)
    fig.savefig(path, bbox_inches="tight"); plt.close(fig)
    return path


def gate(tag):
    z3, zo = steps.c3(), np.load(cm.GEN / "out" / f"{tag}_z.npy").astype(float)
    areas, mad = diff_areas(z3, zo)
    (w3, h3), (wo, ho) = wander(z3), wander(zo)
    res = {"wander_c3": w3, "wander": wo, "lobe_c3": h3, "lobe": ho, "crest_c3": crest(z3), "crest": crest(zo),
           "crest_rms": round(float(np.sqrt(np.mean([(crest(zo)[n] - crest(z3)[n]) ** 2 for n in CREST_N]))), 0),
           "crest_rms_every_row": crest_every_row(z3, zo), "smoothed_mean_abs_diff_m": mad, "diff_areas_40m": areas[:6],
           "picture": str(contour_pair(z3, zo, tag, cm.GEN / "out" / f"{tag}_range.png"))}
    (cm.GEN / "out" / f"{tag}_gate.json").write_text(json.dumps(res, indent=1))
    return res


def run(tag, *overrides):
    from dataclasses import replace
    from gen import faults
    from relief import generator as g
    dials = {**FIX4F, **{k: ast.literal_eval(v) for k, v in (o.split("=", 1) for o in overrides)}}
    r = replace(g.C3_PRESET, seed=42, **dials)
    zo = steps.north_up(r, g.generate(r))
    np.save(cm.GEN / "out" / f"{tag}_z.npy", zo.astype(np.float32))
    f, _ = faults.find(steps.c3(), zo)
    print(f"{tag}: non-LATER fault total {sum(x['size'] for x in f if not x['later']):.1f}")


if __name__ == "__main__":
    args = sys.argv[1:]
    if args and args[0] == "run":
        run(*args[1:])
        args = args[1:2]
    for t in args:
        r = gate(t)
        print(t)
        print("  wander   C3", r["wander_c3"], "\n  wander  out", r["wander"])
        print("  lobe     C3", r["lobe_c3"], "\n  lobe    out", r["lobe"])
        print("  crest    C3", list(r["crest_c3"].values()), "\n  crest   out", list(r["crest"].values()), " rms", r["crest_rms"], " every row", r["crest_rms_every_row"])
        print("  smoothed |diff| mean", r["smoothed_mean_abs_diff_m"], "m; areas > 40 m:")
        for a in r["diff_areas_40m"]:
            print("   ", a)
