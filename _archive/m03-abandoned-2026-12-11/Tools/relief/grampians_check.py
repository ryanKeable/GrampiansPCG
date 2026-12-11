"""Multi-Seed validation for relief/generator.py (author 2026-11-23): no pixel-wise RMS against C3 and no box-by-box faults.
Per Seed: landforms check.check_field on the 201 x 201 grid at 20 m, and the frozen score's whole-window distributions (gen/score.py, read-only:
elevation histogram = hypsometry, slope-angle histogram, radial power spectrum), each divided by how far real windows C2-C6 sit from C3
(1.0 = as far as a typical real window). Writes validation.json and validation_sheet.png (C3 + every Seed, hillshade with contours, then the
three distributions overlaid).
"""
import json
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402

from relief import generator as g  # noqa: E402

KEYS = ("strike_deg", "asymmetry", "against_dip_median_slope_deg", "with_dip_median_slope_deg",
        "crest_height_min_m", "crest_height_median_m", "crest_height_max_m")
DIST = ("tex.hypsometry", "tex.slope_hist", "tex.psd")


def to200(z, cm):
    """Node grid (n - 1 divisible by 200, e.g. 1001 at 4 m) to 200 x 200 at 20 m by block mean of the cells. gen/common.to20 resamples these
    with ndi.zoom, whose constant mode writes 0 m into the last row and column (reviewer, 2026-11-23); 400 x 400 windows go through to20."""
    n = z.shape[0]
    if (n - 1) % 200:
        return cm.to20(z)
    k = (n - 1) // 200
    return z[:-1, :-1].reshape(200, k, 200, k).mean(axis=(1, 3))


def _check(z_north, name):
    sys.path.insert(0, str(g.TOOLS))
    import ridges.c3ref  # noqa: F401  puts Tools/landforms on the path
    import check
    summary, ok = check.check_field(z_north, name)
    attrs = {k: v for d in summary["attributes"].values() for k, v in d.items()}
    return {k: {"value": attrs.get(k), "pass": bool(ok.get(k, False))} for k in KEYS}, int(sum(ok.values())), len(ok)


def validate(r0, fields, out):
    from gen import common as cm, score as sc
    import dem_stats as ds
    ref = sc.load_ref()
    c3 = cm.load_windows(("C3",))["C3"]                                       # north-up, 10 m
    rep, north = {}, {}
    for s, z in fields.items():
        r = g.replace(r0, seed=s)
        zn = np.flipud(z)                                                     # north-up for every frozen measure
        north[s] = zn
        rows, npass, nall = _check(to200(zn, cm), f"grampians_seed{s}")             # block mean, as C3's 2 x 2 at 10 m (X3; was every 5th node)
        meas = sc.measure(to200(zn, cm))
        sco = sc.score_measured(meas, ref)
        rep[s] = {"gate": _gate(to200(zn, cm)), "texture_vs_window": texture_vs(meas, ref, sc), "fine_relief_raw": [round(float(x), 3) for x in meas["texture"]["fine_relief"]],
"check_field": rows, "check_pass": f"{npass}/{nall}",
                  "distributions_vs_C3_over_real_spread": {k: sco["terms"][k] for k in DIST},
                  "score": {k: round(sco[k], 3) for k in ("total", "texture", "layout", "form")}, "terms": sco["terms"]}
    (out / "validation.json").write_text(json.dumps({str(k): v for k, v in rep.items()}, indent=1) + "\n")
    print(f"{'':30s}" + "".join(f"{'seed ' + str(s):>16s}" for s in fields))
    for k in KEYS:
        print(f"{k:30s}" + "".join(f"{_fmt(rep[s]['check_field'][k]):>16s}" for s in fields))
    for p in ("A", "B"):
        print(f"{'gate part ' + p + ' rows passing':30s}" + "".join(
            f"{(str(sum(ok for _, ok in rep[s]['gate'][p].values())) + '/' + str(len(rep[s]['gate'][p]))) if rep[s]['gate'] else '-':>16s}" for s in fields))
    print(f"{'texture vs C3 / held-out C2 C4 C5 C6':30s}" + "".join(f"{_tv(rep[s]):>16s}" for s in fields))
    print(f"{'fine_relief raw (C3 ' + str([round(float(x), 3) for x in ref['windows']['C3']['texture']['fine_relief']]) + ')':30s}"
          + "".join(f"{str(rep[s]['fine_relief_raw']):>22s}" for s in fields))
    for k in DIST + ("total",):
        print(f"{k:30s}" + "".join(f"{(rep[s]['terms'].get(k) if k != 'total' else rep[s]['score']['total']):>16.2f}" for s in fields))
    sheet(r0, c3, north, rep, out / "validation_sheet.png", ds, cm)
    summary(rep, out / "validation_summary.md")
    return rep


HELD = ("C2", "C4", "C5", "C6")


def _gate(z20):
    """The frozen two-part gate (landforms/gate.py, gate.json): {part: {row: [value, pass]}}, or None before the freeze."""
    sys.path.insert(0, str(g.TOOLS / "landforms"))
    import gate as G
    if not G.GATE.exists():
        return None
    return {p: {k: [None if not np.isfinite(v) else round(v, 3), ok] for k, (v, ok) in d.items()}
            for p, d in G.check(G.measure(z20), G.load()).items()}


def texture_vs(meas, ref, sc):
    """X5: mean texture term (distance / real spread, clipped as the score clips) against C3 and each held-out window C2, C4, C5, C6.
    A Seed close to C3 only shows the quilt's C3 stamps flattering the score."""
    out = {}
    for w in ("C3",) + HELD:
        t = ref["windows"][w]["texture"]
        out[w] = round(float(np.mean([min(sc.tdist(meas["texture"][k], t[k]) / ref["spread"][k], sc.CLIP) for k in t])), 3)
    return out


def _tv(r):
    t = r["texture_vs_window"]
    return f"{t['C3']:.2f}/{np.mean([t[w] for w in HELD]):.2f}"


def summary(rep, path):
    """validation_summary.md: the same table as the console, plus the sheet."""
    seeds = list(rep)
    head = "| | " + " | ".join(f"Seed {s}" for s in seeds) + " |\n|---|" + "---|" * len(seeds) + "\n"
    rows = [f"| {k} | " + " | ".join(_fmt(rep[s]["check_field"][k]) for s in seeds) + " |" for k in KEYS]
    rows += [f"| {k} (C3 distance / real spread) | " + " | ".join(f"{rep[s]['terms'][k]:.2f}" for s in seeds) + " |" for k in DIST]
    rows += ["| score total (frozen gen/score.py, lower = closer) | " + " | ".join(f"{rep[s]['score']['total']:.2f}" for s in seeds) + " |",
             *[f"| gate part {p} rows passing | " + " | ".join(
                 (f"{sum(ok for _, ok in rep[s]['gate'][p].values())}/{len(rep[s]['gate'][p])}" if rep[s]["gate"] else "-") for s in seeds) + " |"
               for p in ("A", "B")],
             "| texture vs C3 / mean of held-out C2, C4, C5, C6 (X5) | " + " | ".join(_tv(rep[s]) for s in seeds) + " |",
             "| fine_relief raw, 20/40/80 m (unclipped) | " + " | ".join(str(rep[s]["fine_relief_raw"]) for s in seeds) + " |",
             "| check_field rows passing | " + " | ".join(rep[s]["check_pass"] for s in seeds) + " |"]
    path.write_text("# Grampians generator: 4-Seed validation\n\nNo pixel RMS against C3. Distributions: about 1.0 = as far from C3 as a "
                    "typical real window (C2-C6). Fields go to 20 m by block mean.\n\n![sheet](validation_sheet.png)\n\n" + head + "\n".join(rows) + "\n")


def _fmt(row):
    v = row["value"]
    return ("-" if v is None else f"{v:.1f}") + (" ok" if row["pass"] else " FAIL")


def sheet(r0, c3, north, rep, path, ds, cm):
    cols = 1 + len(north)
    fig = plt.figure(figsize=(3.2 * cols, 6.4), dpi=120)
    gs = fig.add_gridspec(2, cols, height_ratios=[1.15, 0.85], hspace=0.28, wspace=0.08)
    maps = [("C3 (real, Vicmap 10 m DEM, CC BY 4.0)", c3, 10.0)] + [
        (f"Seed {s}  score {rep[s]['score']['total']:.2f}  check {rep[s]['check_pass']}", z[::2, ::2], 2 * r0.cell_m) for s, z in north.items()]
    lo = min(float(m[1].min()) for m in maps); hi = max(float(m[1].max()) for m in maps)
    for i, (title, z, cell) in enumerate(maps):
        ax = fig.add_subplot(gs[0, i])
        ax.imshow(cm.hillshade(z, cell), cmap="gray", vmin=0, vmax=1, extent=[0, 4000, 0, 4000])
        yy = np.linspace(4000, 0, z.shape[0]); xx = np.linspace(0, 4000, z.shape[1])
        ax.contour(xx, yy, z, levels=np.arange(250, 1000, 25), colors="#b5651d", linewidths=0.25)
        ax.contour(xx, yy, z, levels=np.arange(300, 1000, 100), colors="#7a3b0a", linewidths=0.6)
        ax.set_ylim(0, 4000); ax.set_title(title, fontsize=6.5, pad=2); ax.set_xticks([]); ax.set_yticks([])
    a1, a2, a3 = (fig.add_subplot(gs[1, k]) for k in (0, 1, 2)) if cols >= 3 else (None, None, None)
    for k, (name, z) in enumerate([("C3", c3)] + [(f"Seed {s}", z) for s, z in north.items()]):
        z20 = to200(z, cm)
        style = dict(color="k", lw=1.6) if k == 0 else dict(lw=0.9)
        a1.hist(z20.ravel(), bins=np.linspace(lo, hi, 40), histtype="step", density=True, label=name, **style)
        sd = np.degrees(np.arctan(ds.horn_slope_percent(z20, 20.0) / 100))
        a2.hist(sd.ravel(), bins=np.arange(0, 61, 2), histtype="step", density=True, **style)
        wl, p = ds.psd_radial(z20, 20.0)
        a3.loglog(wl, p / np.nansum(p), **style)
    a1.set_title("Elevation (m), 20 m grid", fontsize=7); a2.set_title("Slope (deg), 20 m grid", fontsize=7)
    a3.set_title("Radial power spectrum (wavelength m)", fontsize=7)
    a1.legend(fontsize=5.5, frameon=False)
    for a in (a1, a2, a3):
        a.tick_params(labelsize=5.5)
    fig.text(0.5, 0.005, "North up, 4 x 4 km. Contours 25 m (bold 100 m). Score: frozen calibration score vs C3 (lower = closer; real windows C2-C6 sit "
             "about 1 per texture term). check = landforms check_field rows passing.", ha="center", fontsize=6)
    fig.savefig(path, bbox_inches="tight"); plt.close(fig)
    return path
