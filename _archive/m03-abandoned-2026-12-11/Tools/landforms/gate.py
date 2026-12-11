"""Two-part gate (Phase 1, Tools/relief/ARCHITECTURE.md §4; design on the phase1-measures card). All fields north-up at 20 m.

Part A, real-terrain rows: each field is rotated into its strike frame (strike north-south) and cropped to the centred 2.8 km
square, then measured on five 2 km sub-windows. Sides are "steep" and "gentle", not east and west, so no row depends on
orientation. Bands: min to max of the real windows' sub-window values, widened by 25 % of the span each side. Phase 1 checks
each real window against the band of the other four (leave-one-out).
Part B, C3 framing rows: compass frame, bands from C3's five 3 km sub-windows. A flat grid, a tilted plane and fBm noise
must each fail at least 2 rows.
"""
import json
import sys
from pathlib import Path

import numpy as np
from scipy import ndimage

import measure as m

GATE = Path(__file__).resolve().parents[2] / "Resources" / "Schemas" / "landforms" / "gate.json"
CROP = 140          # 2.8 km: the centred square that stays inside a rotated 4 km window at any angle
SUB_A = 100         # Part A sub-windows: 2 km, four corners plus centre of the crop
SUB_B_CROP = 105    # Part B crest and cliff band: a 3 km sub-window in the strike frame, centred 2.1 km kept. Fixed by geometry, not tuned:
                    # the largest square inside a 150-cell window turned 45 deg (150 / sqrt 2 = 106). Another crop measures other ground.
WIDEN = 0.25        # Part A band widening, share of the span on each side (card)
CLIFF_DEG = 30.0    # cliff band: ground steeper than this (ARCHITECTURE §4)
CLIFF_REACH = 30    # and starting within 600 m of the main crest
EDGE = 5            # main crest: a line's highest point counts only if at least 5 cells (100 m) from both ends of the line
MIN_LINES = 0.5     # and on at least half the lines, else NaN (a tilted plane peaks at its edge on every line)
FINE_SIGMAS = (1, 2, 4)

# Leave-one-out audit 2026-11-24 (card): asymmetry failed on C3 and crest sharpness on C2, so both moved to Part B; the steep-side
# median slope failed on C5 and was dropped (Part B's against-dip slope covers it).
A_ROWS = ("gentle_median_slope_deg", "band_spacing_m",
          "local_relief_m", "valley_floor_slope_deg", "hogback_share_percent", "block_tilt_contrast_deg",
          "drainage_density_km_per_km2", "stream_bearing_vs_strike_deg", "headwater_above_median_share",
          "fine_relief_20m", "fine_relief_40m", "fine_relief_80m")
B_ROWS = ("strike_deg", "main_crest_height_min_m", "main_crest_height_median_m", "main_crest_height_max_m",
          "floor_elevation_p5_m", "plunge_south_m_per_km", "hypsometric_integral",
          "against_dip_median_slope_deg", "against_dip_area_percent", "with_dip_median_slope_deg", "with_dip_area_percent",
          "asymmetry", "crest_sharpness_m", "cliff_band_width_m")
NAN = float("nan")
# Physical range per row; Part A bands are clamped to it (reviewer 2026-11-24: widened bands went below 0).
RANGE = {"stream_bearing_vs_strike_deg": (0.0, 90.0), "headwater_above_median_share": (0.0, 1.0)}


def strike_frame(z, across=None, crop=CROP):
    """Rotate so the across-ridge direction points east (strike north-south), keep the centred crop square.
    ndimage.rotate by (across - 90) does this; checked on sine ridges at 60, 120 and 150 deg (builder, 2026-11-24)."""
    across = m.across_bearing(z) if across is None else across
    zr = ndimage.rotate(z, across - 90.0, reshape=False, order=3, mode="nearest")
    o0, o1 = (zr.shape[0] - crop) // 2, (zr.shape[1] - crop) // 2
    return zr[o0:o0 + crop, o1:o1 + crop]


def _five(z, s):
    n0, n1 = z.shape
    rs, cs = (0, n0 - s), (0, n1 - s)
    return [z[r:r + s, c:c + s] for r, c in [(r, c) for r in rs for c in cs] + [((n0 - s) // 2, (n1 - s) // 2)]]


def fine_relief(z):
    """As gen/score.fine_relief: relief left after smoothing at 1, 2, 4 cells over that left at 8 cells."""
    r = [np.std(z - ndimage.gaussian_filter(z, s)) for s in (*FINE_SIGMAS, 8)]
    return [x / max(r[3], 1e-6) for x in r[:3]]


def main_crest(ws):
    """Threshold-free main crest of a strike-frame window (across = east, rows run along strike, north end first): each row is
    one across-strike line and its crest is the line's highest point, kept if at least EDGE cells from both ends.
    Returns (rows, cols, heights) or None when fewer than MIN_LINES of the lines keep a crest."""
    cols = np.argmax(ws, axis=1)
    keep = (cols >= EDGE) & (cols < ws.shape[1] - EDGE)
    if keep.mean() < MIN_LINES:
        return None
    rows = np.nonzero(keep)[0]
    return rows, cols[keep], ws[rows, cols[keep]]


def cliff_band_width(ws, crest):
    """Median over crest lines of the contiguous run (m) of ground over CLIFF_DEG on the steeper side of the main crest, the run
    starting within CLIFF_REACH cells of the crest; 0 on a line with no such run. Steeper side: higher median slope 2-10 cells out."""
    slope = np.full(ws.shape, np.nan)
    slope[1:-1, 1:-1] = np.degrees(np.arctan(m.ds.horn_slope_percent(ws, m.CELL) / 100))
    rows, cols, _ = crest
    side_slope = {sd: np.nanmedian([slope[r, np.clip(c + sd * np.arange(2, 11), 0, ws.shape[1] - 1)] for r, c in zip(rows, cols)])
                  for sd in (1, -1)}
    side = 1 if side_slope[1] >= side_slope[-1] else -1
    out = []
    for r, c in zip(rows, cols):
        line = slope[r, c + 1:] if side > 0 else slope[r, c - 1::-1]
        steep = np.nan_to_num(line, nan=0.0) > CLIFF_DEG
        if not steep[:CLIFF_REACH].any():
            out.append(0.0)
            continue
        start = int(np.argmax(steep[:CLIFF_REACH]))
        rest = steep[start:]
        out.append(float((rest.size if rest.all() else int(np.argmin(rest))) * m.CELL))
    return float(np.median(out))


def part_a_sub(w):
    v = m.measure_window(w, bearing=90.0)
    a, g = v["against_dip_median_slope_deg"], v["with_dip_median_slope_deg"]
    steep, gentle = max(a, g), min(a, g)
    fr = fine_relief(w)
    return {"steep_median_slope_deg": steep, "gentle_median_slope_deg": gentle,
            "asymmetry_steep_over_gentle": steep / gentle if gentle > 0 else NAN,
            **{k: v[k] for k in ("band_spacing_m", "local_relief_m", "valley_floor_slope_deg", "hogback_share_percent",
                                 "block_tilt_contrast_deg", "drainage_density_km_per_km2", "stream_bearing_vs_strike_deg",
                                 "headwater_above_median_share", "crest_sharpness_m")},
            "fine_relief_20m": fr[0], "fine_relief_40m": fr[1], "fine_relief_80m": fr[2]}


def part_b_sub(w, across):
    v = m.measure_window(w)
    out = {k: v[k] for k in ("strike_deg", "hypsometric_integral", "against_dip_median_slope_deg", "against_dip_area_percent",
                             "with_dip_median_slope_deg", "with_dip_area_percent", "asymmetry", "crest_sharpness_m")}
    out["floor_elevation_p5_m"] = float(np.percentile(w, 5))
    ws = strike_frame(w, across, SUB_B_CROP)
    mc = main_crest(ws)
    if mc is None:
        out.update(main_crest_height_min_m=NAN, main_crest_height_median_m=NAN, main_crest_height_max_m=NAN,
                   plunge_south_m_per_km=NAN, cliff_band_width_m=NAN)
        return out
    rows, _, h = mc
    out.update(main_crest_height_min_m=float(h.min()), main_crest_height_median_m=float(np.median(h)),
               main_crest_height_max_m=float(h.max()),
               plunge_south_m_per_km=-float(np.polyfit(rows * m.CELL / 1000.0, h, 1)[0]),   # rows run along strike, northern end first
               cliff_band_width_m=cliff_band_width(ws, mc))
    return out


def measure(z):
    """Sub-window values of both parts for one north-up 20 m field (200 x 200 for 4 km). Flat fields give NaN rows."""
    try:
        across = m.across_bearing(z)
    except Exception:
        across = 90.0
    if not np.isfinite(across):
        across = 90.0
    a = [part_a_sub(w) for w in _five(strike_frame(z, across), SUB_A)]
    b = [part_b_sub(w, across) for w in m.subwindows(z)]
    return {"A": {k: [s[k] for s in a] for k in A_ROWS}, "B": {k: [s[k] for s in b] for k in B_ROWS}}


def finite(subs):
    return int(np.isfinite(np.asarray(subs, float)).sum())


def value(subs):
    v = [x for x in subs if np.isfinite(x)]
    return float(np.median(v)) if v else NAN


def band_a(subs_by_window, row=None):
    """Part A band [lo, hi, n]: min to max of several windows' sub-window values, widened WIDEN x span each side, clamped to the
    row's physical range (0 up unless RANGE says). n: the fewest finite sub-windows any of those windows had."""
    v = np.array([x for s in subs_by_window for x in s if np.isfinite(x)])
    lo, hi = float(v.min()), float(v.max())
    rlo, rhi = RANGE.get(row, (0.0, np.inf))
    return [max(lo - WIDEN * (hi - lo), rlo), min(hi + WIDEN * (hi - lo), rhi), min(finite(s) for s in subs_by_window)]


def band_b(subs):
    """Part B band [lo, hi, n]: C3's sub-window min to max; n: how many of C3's sub-windows were finite."""
    v = [x for x in subs if np.isfinite(x)]
    return [float(min(v)), float(max(v)), finite(subs)]


def build(meas, c3="C3"):
    """Frozen bands from measured real windows {name: measure(z)}."""
    return {"A": {k: band_a([meas[n]["A"][k] for n in meas], k) for k in A_ROWS},
            "B": {k: band_b(meas[c3]["B"][k]) for k in B_ROWS}}


def check(meas_one, bands, parts=("A", "B")):
    """{part: {row: (value, pass)}}. A row fails if NaN, outside the band, or finite on fewer sub-windows than the band's
    windows were (reviewer 2026-11-24: one finite sub-window used to be enough)."""
    out = {}
    for p in parts:
        out[p] = {}
        for k, (lo, hi, n) in bands[p].items():
            x = value(meas_one[p][k])
            out[p][k] = (x, bool(np.isfinite(x) and lo <= x <= hi and finite(meas_one[p][k]) >= n))
    return out


def load():
    return json.loads(GATE.read_text(encoding="utf-8"))


def freeze():
    """Measure C2-C6 (10 m windows, block mean to 20 m), build the bands and write gate.json. Re-running changes the gate: Phase 1 only."""
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
    from gen import common as cm
    meas = {n: measure(cm.to20(z)) for n, z in cm.load_windows().items()}
    out = {"note": "Two-part gate, frozen by landforms/gate.py freeze() (Phase 1, ARCHITECTURE.md §4). Part A bands: C2-C6 sub-window "
                   "min-max widened 25 % each side; Part B bands: C3 sub-window min-max. Held-out failures were not used.",
           **build(meas)}
    GATE.write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8")
    return out


if __name__ == "__main__":
    for p, d in freeze().items():
        if p != "note":
            for k, (lo, hi, n) in d.items():
                print(f"{p} {k:34s} {lo:10.3f} {hi:10.3f}  n>={n}")
