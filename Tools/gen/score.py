"""The calibration-loop score (fresh-start brief, step 2). One number: lower is closer to C3.

score = texture + layout + 0.5 x form
- texture: the brief's whole-window statistics, each distance from C3 divided by how far real windows C2, C4, C5, C6 sit from C3
  on that statistic (1.0 = as far as a typical real window).
- layout: C3's four layout facts from c3-features.md: east face steeper than west, crest falls south, cliff stronger in the
  north, floor share. Scored as ratios and directions, 1.0 = a factor of 2 (or a full C3 value) off.
- form: the other form measures along the ridge (forms.numbers, copied below), as north/south ratios and sizes, same units.
Every term is chosen because C3 has the form, never to catch an old failure. All measures run on the 20 m grid (common.to20).
"""
import json

import numpy as np
from scipy import ndimage as ndi

from gen import common as cm
import dem_stats as ds                      # frozen, read-only
from relief import schema as sc, tracers as tr   # 20 m tracers (relief/tracers.py, X6: no longer via legacy_generator)

N, CELL = cm.N20, cm.CELL20
REF = cm.GEN / "reference_stats.json"
CLIP = 3.0                                  # one term can add at most 3 (a missing form costs the same however badly it misses)
LN2 = np.log(2)

# ---- texture statistics (brief step 1); adapted from the review's assess_score.py ------------------------------------------
GEO = ["FL", "PK", "RI", "SH", "SP", "SL", "HL", "FS", "VL", "PT"]
_T = [["FL", "FL", "FL", "FS", "FS", "VL", "VL", "VL", "PT"], ["FL", "FL", "FS", "FS", "FS", "VL", "VL", "VL", None],
      ["FL", "SH", "SL", "SL", "HL", "HL", "VL", None, None], ["SH", "SH", "SL", "SL", "SL", "HL", None, None, None],
      ["SH", "SH", "SP", "SL", "SL", None, None, None, None], ["RI", "RI", "SP", "SP", None, None, None, None, None],
      ["RI", "RI", "RI", None, None, None, None, None, None], ["RI", "RI", None, None, None, None, None, None, None],
      ["PK", None, None, None, None, None, None, None, None]]
_LAB = np.array([[GEO.index(c) if c else GEO.index("SL") for c in row] for row in _T])


def geomorphon_hist(z, L=15, t_deg=1.0):
    """Simplified geomorphons (Jasiewicz and Stepinski 2013): 8 rays of L cells (300 m), count of up and down directions."""
    t = np.radians(t_deg)
    lo = np.zeros(z.shape, int); hi = np.zeros(z.shape, int)
    zp = np.pad(z, L, mode="edge")
    n0, n1 = z.shape
    for dy, dx in [(-1, 0), (-1, 1), (0, 1), (1, 1), (1, 0), (1, -1), (0, -1), (-1, -1)]:
        up = np.full(z.shape, -np.inf); dn = np.full(z.shape, np.inf)
        for s in range(1, L + 1):
            nb = zp[L + dy * s:L + dy * s + n0, L + dx * s:L + dx * s + n1]
            a = np.arctan((nb - z) / (s * CELL * np.hypot(dx, dy)))
            up = np.maximum(up, a); dn = np.minimum(dn, a)
        hi += (up > t) & (up >= -dn); lo += (dn < -t) & (-dn > up)
    cls = _LAB[lo, hi][L:-L, L:-L]
    return np.bincount(cls.ravel(), minlength=10) / cls.size


def flow(z):
    from landlab import RasterModelGrid
    from landlab.components import DepressionFinderAndRouter, FlowAccumulator
    g = RasterModelGrid(z.shape, xy_spacing=CELL)
    g.add_field("topographic__elevation", np.flipud(z).ravel().copy(), at="node")
    FlowAccumulator(g, flow_director="D8", depression_finder=DepressionFinderAndRouter).run_one_step()
    return g.at_node["drainage_area"], g.at_node["topographic__steepest_slope"]


def slope_area(z):
    """Median channel slope in log drainage-area bins (channel = area >= 0.05 km2)."""
    a, s = flow(z)
    m = (a >= 5e4) & (s > 0)
    edges = np.logspace(np.log10(5e4), np.log10(1.6e7), 9)
    idx = np.digitize(a[m], edges)
    return np.array([np.median(s[m][idx == i]) if (idx == i).sum() > 20 else np.nan for i in range(1, len(edges))])


def slope_deg(z):
    return np.degrees(np.arctan(ds.horn_slope_percent(z, CELL) / 100))


def spectral_wavelength(wl, p, lo=100.0, hi=1000.0):
    """Power-weighted mean log wavelength (m) over 100-1000 m. Replaces ridge_spacing's peak, which took only two values
    across C2-C6 at 20 m (0 or 1.33 in the first score test), so it carried no information."""
    m = (wl >= lo) & (wl <= hi) & np.isfinite(p)
    return float(np.exp(np.sum(p[m] * np.log(wl[m])) / np.sum(p[m])))


def fine_relief(z):
    """Relief left after smoothing at 1, 2 and 4 cells (20-80 m), over that left at 8 cells. C3's cliff band and tors put
    relief at these scales that a smooth or over-eroded surface lacks."""
    r = [np.std(z - ndi.gaussian_filter(z, s)) for s in (1, 2, 4, 8)]
    return np.array(r[:3]) / max(r[3], 1e-6)


def texture(z):
    sd = slope_deg(z)
    zi = z[1:-1, 1:-1]
    rel = (z - z.min()) / max(np.ptp(z), 1e-6)
    cliff = sd > 30
    labs, n = ndi.label(cliff)
    heights = np.array(ndi.maximum(zi, labs, range(1, n + 1))) - np.array(ndi.minimum(zi, labs, range(1, n + 1))) if n else np.zeros(0)
    wl, p = ds.psd_radial(z, CELL)
    return {
        "slope_hist": np.histogram(sd, bins=[0, 3, 6, 10, 15, 20, 25, 30, 40, 90])[0] / sd.size,
        "hypsometry": np.histogram(rel, bins=10, range=(0, 1))[0] / rel.size,
        "cliff_heights": np.histogram(heights, bins=[0, 10, 25, 50, 100, 1e4])[0] / max(n, 1),
        "drainage_density": ds.drainage_density(z, CELL),
        "psd": np.log10(p / np.nansum(p)),
        "geomorphons": geomorphon_hist(z),
        "valley_spacing": spectral_wavelength(wl, p),
        "fine_relief": fine_relief(z),
        "slope_area": slope_area(z),
    }


# ---- form measures: numbers() copied from Tools/relief/forms.py (brief step 1), marks() imported from it -----------------------
def numbers(z, m):
    w = tr.W
    cr, yy = m["crest"][w], tr.Y[w]
    h = tr.crest_height(z, m["crest"])[w]
    fit = np.polyfit(yy, h, 1)
    third = np.array_split(np.arange(N), 3)
    face_w = (m["floor_edge"] - m["crest"]) * CELL
    apron_w = (m["floor_edge"] - m["cliff_foot"]) * CELL
    half = N // 2
    east = z[:, 2 * N // 3:]
    return {
        "crest_swing_m": float((cr[:15].mean() - cr[-15:].mean()) * CELL),
        "crest_fall_m_per_km": float(fit[0] * 1000),
        "crest_wobble_m": float(np.std(h - np.polyval(fit, yy))),
        "face_width_north_m": float(face_w[third[0]].mean()), "face_width_south_m": float(face_w[third[2]].mean()),
        "cliff_north_over_south": float(m["steep"][:half].sum() / max(m["steep"][half:].sum(), 1)),
        "apron_width_north_m": float(apron_w[third[0]].mean()), "apron_width_south_m": float(apron_w[third[2]].mean()),
        "floor_share": float(m["flat"].mean()),
        "east_third_relief_m": float(np.percentile(east, 90) - np.percentile(east, 10)),
    }


def east_vs_west(z, crest, d=10):
    """Median fall over 200 m east of the crest tracer, over the fall 200 m west (C3: 1.19). Measured at the ridge because
    whole-window east- vs west-facing slope is symmetric in every real window (valleys face both ways): tested 2026-11-23."""
    r = np.arange(N)[tr.W]
    c = np.clip(crest[r], d, N - 1 - d).astype(int)
    return float(np.median(z[r, c] - z[r, c + d]) / max(np.median(z[r, c] - z[r, c - d]), 1.0))


def measure(z):
    """Every statistic the score uses, for one field (any 4 km square, north-up). Returns plain lists for JSON."""
    z = cm.to20(z)
    t = texture(z)
    mk = tr.marks(z)
    f = numbers(z, mk)
    f["east_vs_west_slope"] = east_vs_west(z, mk["crest"])
    out = {"texture": {k: np.atleast_1d(v).astype(float).tolist() for k, v in t.items()}, "forms": f}
    return out


# ---- distances --------------------------------------------------------------------------------------------------------
def tdist(a, b):
    """Texture distance: histograms by L1, scalars and curves by mean absolute log ratio (as the review's assess_score)."""
    a = np.asarray(a, float); b = np.asarray(b, float)
    m = ~(np.isnan(a) | np.isnan(b))
    if not m.any():
        return 5.0
    if a.size == 1:
        return float(abs(np.log((abs(a[0]) + 1e-6) / (abs(b[0]) + 1e-6))))
    if np.isclose(a[m].sum(), 1, atol=0.05) and np.isclose(b[m].sum(), 1, atol=0.05):
        return float(np.abs(a[m] - b[m]).sum())
    if (a[m] > 0).all() and (b[m] > 0).all():
        return float(np.mean(np.abs(np.log(a[m]) - np.log(b[m]))))
    return float(np.mean(np.abs(a[m] - b[m])))


def logr(x, c, floor=1e-3):
    """Factor-of-2 units: |log2(x / c)|, with x floored so a missing (zero) form costs CLIP, not infinity."""
    return min(abs(np.log(max(x, floor) / c)) / LN2, CLIP)


def lin(x, c):
    """Whole-C3-value units: |x - c| / |c|; a value of the wrong sign costs at least 1."""
    return min(abs(x - c) / abs(c), CLIP)


def layout_terms(f, c):
    """C3's layout (c3-features.md): east face steeper, crest falls south, cliff stronger north, floor share."""
    return {
        "east_steeper_than_west": logr(f["east_vs_west_slope"], c["east_vs_west_slope"]),
        "crest_falls_south": lin(f["crest_fall_m_per_km"], c["crest_fall_m_per_km"]),
        "cliff_stronger_north": logr(f["cliff_north_over_south"], c["cliff_north_over_south"]),
        "floor_share": lin(f["floor_share"], c["floor_share"]),
    }


def form_terms(f, c):
    """The rest of the form measures, as north/south ratios and sizes (not C3's positions)."""
    ns = lambda d, k: max(d[f"{k}_north_m"], 1.0) / max(d[f"{k}_south_m"], 1.0)
    return {
        "face_wider_north": logr(ns(f, "face_width"), ns(c, "face_width")),
        "apron_wider_north": logr(ns(f, "apron_width"), ns(c, "apron_width")),
        "crest_swing": logr(abs(f["crest_swing_m"]) + 50, abs(c["crest_swing_m"]) + 50),   # +50 m: one cell of tracer jitter
        "crest_wobble": logr(f["crest_wobble_m"], c["crest_wobble_m"]),
        "east_third_relief": logr(f["east_third_relief_m"], c["east_third_relief_m"]),
    }


def score_measured(m, ref):
    c3 = ref["windows"]["C3"]
    tex = {k: min(tdist(m["texture"][k], c3["texture"][k]) / ref["spread"][k], CLIP) for k in c3["texture"]}
    lay = layout_terms(m["forms"], c3["forms"])
    frm = form_terms(m["forms"], c3["forms"])
    T, L, F = np.mean(list(tex.values())), np.mean(list(lay.values())), np.mean(list(frm.values()))
    return {"total": float(T + L + 0.5 * F), "texture": float(T), "layout": float(L), "form": float(F),
            "terms": {**{f"tex.{k}": round(v, 3) for k, v in tex.items()}, **{f"lay.{k}": round(v, 3) for k, v in lay.items()},
                      **{f"form.{k}": round(v, 3) for k, v in frm.items()}}}


def load_ref():
    return json.loads(REF.read_text())


def score(z, ref=None):
    """Score one heightfield (north-up, 4 km square, any of 400 or 200 cells). Lower is closer to C3."""
    m = measure(z)
    out = score_measured(m, ref or load_ref())
    out["forms"] = m["forms"]
    return out
