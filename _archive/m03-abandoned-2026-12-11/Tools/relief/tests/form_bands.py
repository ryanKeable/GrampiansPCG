"""Data gate D4 (scale bands) and D5 (regularity) from relief/VALIDATION.md section 2.
python -m relief.tests.form_bands RUN_FOLDER --name FORM --box x0 y0 x1 y1 --bearing DEG --seeds 42 101 202 [--compare C5:x0,y0,x1,y1 ...] [--out PATH]
Boxes are window metres from the SW corner; grids are 20 m, row 0 = north, col 0 = west."""
import argparse
import json
import sys
from pathlib import Path

import numpy as np
from scipy import ndimage

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

CELL = 20.0
SIGMAS = (1, 3, 6, 12)
GUESS_FRAC = 0.30
PEAK_MARGIN = 0.15


def cut(a, box):
    x0, y0, x1, y1 = box
    return a[round((4000 - y1) / CELL):round((4000 - y0) / CELL), round(x0 / CELL):round(x1 / CELL)]


def d4_values(z, box):
    # filter the whole grid first so the box cut adds no edge effects
    return {s: float(np.std(cut(z - ndimage.gaussian_filter(z, s, mode="reflect"), box))) for s in SIGMAS}


def d5_peak(z, box, bearing):
    """(peak height, lag in m) of the mean autocorrelation of detrended lines along the bearing."""
    x0, y0, x1, y1 = box
    b = np.radians(bearing)
    d = np.array([np.sin(b), np.cos(b)])  # (east, north) along the lines
    p = np.array([np.cos(b), -np.sin(b)])  # across them
    ctr = np.array([(x0 + x1) / 2, (y0 + y1) / 2])
    half = np.hypot(x1 - x0, y1 - y0) / 2
    ss = np.arange(-half, half + CELL, CELL)
    lines = []
    for t in np.arange(-half, half + CELL, CELL):
        pts = ctr + t * p + ss[:, None] * d
        ok = (pts[:, 0] >= x0) & (pts[:, 0] <= x1) & (pts[:, 1] >= y0) & (pts[:, 1] <= y1)
        if ok.sum() >= 10:
            xy = pts[ok]
            lines.append(ndimage.map_coordinates(z, [(4000 - xy[:, 1]) / CELL, xy[:, 0] / CELL], order=1, mode="nearest"))
    if not lines:
        return 0.0, 0.0
    keep = [l for l in lines if len(l) >= 0.8 * max(len(l2) for l2 in lines)]
    n = min(len(l) for l in keep)
    acfs = []
    for l in keep:
        l = l[:n]
        # a linear detrend leaves the long slope wave, which hides a ~300 m spur repeat; 12 cells = largest D4 scale
        l = l - ndimage.gaussian_filter1d(l, 12, mode="reflect")
        l = l - l.mean()
        v = float(l @ l)
        if v > 0:
            acfs.append(np.array([l[:n - k] @ l[k:] for k in range(n // 2)]) / v)
    if not acfs:
        return 0.0, 0.0
    acf = np.mean(acfs, axis=0)
    neg = np.nonzero(acf <= 0)[0]
    if len(neg) == 0:
        return 0.0, 0.0
    tail = acf[neg[0]:]
    k = int(np.argmax(tail))
    return (float(tail[k]), float((neg[0] + k) * CELL)) if tail[k] > 0 else (0.0, 0.0)


def run(c3, seeds, box, bearing=None, compare=(), d5_skipped_on_purpose=False):
    """c3: C3 grid; seeds: {seed: grid}; compare: [(name, grid, box)]. Returns the result dict."""
    ref = d4_values(c3, box)
    comp = {n: d4_values(g, b) for n, g, b in compare}
    guess = not comp
    band = {}
    for s in SIGMAS:
        vals = [ref[s]] + [c[s] for c in comp.values()]
        # ±30 % of C3 is the minimum width; compare boxes only widen it (one near-identical box gave a 1-4 % band, review 2026-11-30)
        band[s] = [min(vals + [ref[s] * (1 - GUESS_FRAC)]), max(vals + [ref[s] * (1 + GUESS_FRAC)])]
    out = {"box": list(box), "bearing": bearing, "sigma_cells": list(SIGMAS), "band_is_guess": guess,
           "c3": {"d4": ref}, "compare_d4": comp, "band": band, "seeds": {}}
    if bearing is not None:
        out["c3"]["d5_peak"], out["c3"]["d5_lag_m"] = d5_peak(c3, box, bearing)
    for seed, z in seeds.items():
        v = d4_values(z, box)
        r = {"d4": v, "d4_pass": {s: bool(band[s][0] <= v[s] <= band[s][1]) for s in SIGMAS}}
        r["d4_ok"] = all(r["d4_pass"].values())
        if bearing is not None:
            r["d5_peak"], r["d5_lag_m"] = d5_peak(z, box, bearing)
            r["d5_ok"] = bool(r["d5_peak"] <= out["c3"]["d5_peak"] + PEAK_MARGIN)
        out["seeds"][str(seed)] = r
    out["d5"] = "run" if bearing is not None else ("skipped (--no-d5)" if d5_skipped_on_purpose else "not run")
    out["pass"] = all(r["d4_ok"] and r.get("d5_ok", True) for r in out["seeds"].values()) \
        and (bearing is not None or d5_skipped_on_purpose)
    return out


def table(res):
    sig = res["sigma_cells"]
    lines = ["D4 std of z-gauss(sigma), m" + ("  (band is a guess, +-30 % of C3)" if res["band_is_guess"] else ""),
             "%-8s" % "" + "".join("%18s" % ("s=%d (%dm)" % (s, s * 20)) for s in sig)]
    lines.append("%-8s" % "band" + "".join("%18s" % ("%.3f-%.3f" % tuple(res["band"][s])) for s in sig))
    lines.append("%-8s" % "C3" + "".join("%18.3f" % res["c3"]["d4"][s] for s in sig))
    for k, r in res["seeds"].items():
        lines.append("%-8s" % k + "".join("%18s" % ("%.3f %s" % (r["d4"][s], "ok" if r["d4_pass"][s] else "FAIL")) for s in sig))
    if "d5_peak" in res["c3"]:
        lines.append("D5 autocorrelation peak (pass <= C3 + %.2f)" % PEAK_MARGIN)
        lines.append("%-8s peak %.3f at %.0f m" % ("C3", res["c3"]["d5_peak"], res["c3"]["d5_lag_m"]))
        for k, r in res["seeds"].items():
            lines.append("%-8s peak %.3f at %.0f m  %s" % (k, r["d5_peak"], r["d5_lag_m"], "ok" if r["d5_ok"] else "FAIL"))
    if res["d5"] != "run":
        lines.append("D5: " + res["d5"] + (" -- fails the run" if not res["pass"] and res["d5"] == "not run" else ""))
    lines.append("OVERALL: " + ("PASS" if res["pass"] else "FAIL"))
    return "\n".join(lines)


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("run_folder")
    ap.add_argument("--name", required=True)
    ap.add_argument("--box", nargs=4, type=float, required=True)
    ap.add_argument("--bearing", type=float)
    ap.add_argument("--seeds", nargs="+", type=int, required=True)
    ap.add_argument("--compare", nargs="*", default=[], help="C5:x0,y0,x1,y1")
    ap.add_argument("--no-d5", action="store_true", help="skip D5 on purpose; without it a missing --bearing fails the run")
    ap.add_argument("--out")
    a = ap.parse_args(argv)
    from relief import measures, visual_audit
    comps = [(c.split(":")[0], tuple(float(v) for v in c.split(":")[1].split(","))) for c in a.compare]
    wins = visual_audit.windows20(tuple(sorted({"C3"} | {n for n, _ in comps})))
    seeds = {s: measures.seed_grid(a.run_folder, s) for s in a.seeds}
    res = run(wins["C3"], seeds, tuple(a.box), a.bearing, [(n, wins[n], b) for n, b in comps],
              d5_skipped_on_purpose=a.no_d5)
    res["form"] = a.name
    out = Path(a.out) if a.out else Path(a.run_folder) / "numbers.json"
    data = json.loads(out.read_text()) if out.exists() else {}
    data[a.name] = res  # one top-level key per form; other forms' entries stay
    out.write_text(json.dumps(data, indent=1))
    print(table(res))
    print("wrote", out)
    return 0 if res["pass"] else 1


if __name__ == "__main__":
    sys.exit(main())
