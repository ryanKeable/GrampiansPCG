"""Visual audit (M03 Phase 2 Step 0, Resources/Docs/Handoff/m03-visual-audit-review.md §2 and §4): one deterministic number per visible
fault, compared with the real C3 window. Every field is north-up at 20 m (Seeds: 1001^2 at 4 m, row 0 = south, flipped and 5 x 5 block-meaned;
C-windows: 2 x 2 block mean of the 10 m DEM). Checks 1-4 run in gate.strike_frame (2.8 km crop) turned so the steep side of the main crest
faces east. Check 5 and 7 run in the compass frame on the whole 4 km; check 6 compares masks at 10 m (Seeds resampled 4 -> 10 m).

  1 scarp profile        median across-strike slope 0-400 m east of the crest, mean abs error vs C3's curve; plus the bench guard
  2 contour tortuosity   contours at 30/50/70 % of local scarp height on the sigma-60 m field, contour length / chord
  3 rib periodicity      5 along-strike lines over the face (sigma 60 m), whitened spectrum max / median over 300-1500 m wavelengths
  4 cuesta asymmetry     DoG (sigma 60 - sigma 250 m) RMS, west dip slope 150-900 m / east scarp 0-250 m
  5 crest strike and bow crest-line bearing (deg east of north) and max distance of the smoothed crest line from its chord (whole 4 km)
  6 masks                cliff cover (splat R > 0.5) and rim continuity along the crest (flow G > 0.3 within 40 m)
  7 east outliers/apron  hills east of the thalweg (count with prominence >= half C3's highest, and the highest); toe-to-thalweg widths

Bands (logged in visual_audit.json): C3's measured value with a tolerance (author's where given, else +-25 %), widened to 1.25 x the largest
distance of a real window that has the scarp. No hard-coded author numbers (author 2026-11-24). Checks 2, 3 and the apron are info_only. `python -m relief.visual_audit --build` rebuilds the JSON; `python -m relief.visual_audit [folder]` audits Seeds.
"""
import hashlib
import json
import sys
from pathlib import Path

import contourpy
import numpy as np
from scipy import ndimage

from relief import generator as g

sys.path.insert(0, str(g.TOOLS / "landforms"))
import gate as G  # noqa: E402
import measure as M  # noqa: E402

AUDIT = g.TOOLS.parent / "Resources" / "Schemas" / "landforms" / "visual_audit.json"
DEFAULT_FOLDER = g.TOOLS / "data" / "relief_out" / "grampians"
SEEDS = (42, 101, 202, 303)
CELL = 20.0
HELD = ("C2", "C4", "C5", "C6")
NAN = float("nan")

PROFILE_CELLS = 20      # check 1: 0-400 m east of the crest
LIP_SEARCH = 10         # bench guard: the lip zone ends at the steepest point of the median curve within 200 m
SCARP_DEG = G.CLIFF_DEG  # a real window has the audited scarp only if its median profile reaches the gate's 30 deg cliff threshold
SIG60, SIG250 = 3.0, 12.5   # cells: 60 m and 250 m
TOE_DEG = 10.0          # toe: first point below this across-strike slope (sigma-60 field) after the face, within TOE_SEARCH
TOE_SEARCH = 50         # 1 km
LEVELS = (0.3, 0.5, 0.7)
LINE_FRACS = (0.1, 0.3, 0.5, 0.7, 0.9)
RIB_BAND_M = (300.0, 1500.0)
WEST_M, EAST_M = (150.0, 900.0), (0.0, 250.0)
WEST_NEAR_M = (0.0, 250.0)   # check 4 judged at equal distances (orchestrator 2026-11-24); WEST_M kept as info
SMOOTH_LINES = 11       # along-strike median filter (220 m) for crest and toe columns used as zone edges and for the bow
TRACK = 3               # main crest tracked line to line within +-3 cells (60 m), so it cannot jump to a parallel ridge or the east upland
FIT_MIN_M = 200.0       # check 3: power law fitted over wavelengths >= 200 m (the sigma-60 blur removes power below that)
RIM_G, RIM_REACH, CLIFF_R = 0.3, 2, 0.5   # check 6: G > 0.3 within 2 cells (40 m) of the crest; cliff = R > 0.5
HILL_FLOOR_M = 5.0      # check 7: peaks under 5 m prominence are not listed (the count threshold is half C3's highest east hill)


# ---------- frames ----------

def to20(z_south_4m):
    """Seed export (1001^2 at 4 m, row 0 = south) to north-up 200^2 at 20 m by 5 x 5 block mean, as grampians_check.to200."""
    zn = np.flipud(np.asarray(z_south_4m, float))
    k = (zn.shape[0] - 1) // 200
    return zn[:-1, :-1].reshape(200, k, 200, k).mean(axis=(1, 3))


def windows20(names=("C2", "C3", "C4", "C5", "C6")):
    from gen import common as cm
    return {n: w.reshape(200, 2, 200, 2).mean(axis=(1, 3)) for n, w in cm.load_windows(names).items()}


def crest(z):
    """Main crest of a field whose rows are across-strike lines: gate.main_crest finds each line's highest point; the line is then tracked
    from the middle line (start column = median main_crest column over the middle 40 % of lines) outward, each line taking its highest
    point within +-TRACK cells of the previous line's. Lines whose tracked point is within gate.EDGE of an end are dropped.
    Returns (rows, cols) or None (gate.main_crest found no crest)."""
    mc = G.main_crest(z)
    if mc is None:
        return None
    n0, n1 = z.shape
    mid = (mc[0] > 0.3 * n0) & (mc[0] < 0.7 * n0)
    c0 = int(np.median(mc[1][mid] if mid.any() else mc[1]))
    cols = np.zeros(n0, int)

    def step(r, c):
        lo = max(c - TRACK, 0)
        return lo + int(np.argmax(z[r, lo:c + TRACK + 1]))
    cols[n0 // 2] = step(n0 // 2, c0)
    for r in range(n0 // 2 + 1, n0):
        cols[r] = step(r, cols[r - 1])
    for r in range(n0 // 2 - 1, -1, -1):
        cols[r] = step(r, cols[r + 1])
    keep = (cols >= G.EDGE) & (cols < n1 - G.EDGE)
    return np.flatnonzero(keep), cols[keep]


def _frame(z):
    """Strike frame of z and its blurred copies, steep side east. Returns dict or None when no main crest."""
    across = M.across_bearing(z)
    ws = G.strike_frame(z, across)
    mc = crest(ws)
    if mc is None:
        return None
    rows, cols = mc
    sl = np.degrees(np.arctan(-np.gradient(ws, CELL, axis=1)))          # across-strike slope, down-east positive
    out = [np.nanmedian([sl[r, np.clip(c + sd * np.arange(2, 11), 0, ws.shape[1] - 1)] * sd for r, c in zip(rows, cols)])
           for sd in (1, -1)]
    flip = out[1] > out[0]                                                 # steeper side west: mirror so it faces east
    f = (lambda a: a[:, ::-1]) if flip else (lambda a: a)
    b60 = ndimage.gaussian_filter(z, SIG60)
    fr = {"z": f(ws), "z60": f(G.strike_frame(b60, across)),
          "dog": f(G.strike_frame(b60 - ndimage.gaussian_filter(z, SIG250), across)),
          "hp": f(G.strike_frame(z - ndimage.gaussian_filter(z, 5.0), across)), "across": across, "flip": bool(flip)}
    fr["rows"], fr["cols"] = rows, (ws.shape[1] - 1 - cols) if flip else cols
    fr["slope"] = np.degrees(np.arctan(-np.gradient(fr["z"], CELL, axis=1)))
    fr["slope60"] = np.degrees(np.arctan(-np.gradient(fr["z60"], CELL, axis=1)))
    fr["toe"] = np.array([_toe(fr["slope60"][r], c) for r, c in zip(rows, fr["cols"])])
    return fr


def _toe(line, c):
    """First column below TOE_DEG after the face (first point >= TOE_DEG) east of c, within TOE_SEARCH cells; NaN if none."""
    seg = line[c + 1:c + 1 + TOE_SEARCH]
    on = np.flatnonzero(seg >= TOE_DEG)
    if not on.size:
        return NAN
    off = np.flatnonzero(seg[on[0]:] < TOE_DEG)
    return float(c + 1 + on[0] + off[0]) if off.size else NAN


# ---------- checks 1-5 ----------

def scarp_profile(fr, cells=PROFILE_CELLS):
    """Check 1: median over crest lines of the across-strike slope at 0..400 m east of the crest (21 values, NaN past the crop)."""
    sl, n = fr["slope"], fr["slope"].shape[1]
    prof = [[sl[r, c + d] if c + d < n else NAN for d in range(cells + 1)] for r, c in zip(fr["rows"], fr["cols"])]
    return np.nanmedian(np.array(prof), axis=0)


def resteepen(curve, cells):
    """Check 1b (reviewer fix, orchestrator 2026-11-24): on the median across-strike slope curve from the crest out to `cells`, the rise
    from a minimum after the lip (its steepest point within 200 m) to any later point, the largest such rise (deg). A bench
    followed by a riser re-steepens; a scarp that only eases does not."""
    curve = np.asarray(curve, float)
    if not np.isfinite(curve[:LIP_SEARCH + 1]).any():
        return NAN
    seg = curve[int(np.nanargmax(curve[:LIP_SEARCH + 1])):cells + 1]
    if np.isfinite(seg).sum() < 2:
        return NAN
    return float(np.nanmax(seg - np.fmin.accumulate(seg)))   # largest rise from any minimum to a later point


def _along(v, rows, n):
    """Per-line values to a full along-strike series (NaN-free): interpolate missing lines, then median-filter."""
    s = np.full(n, np.nan)
    s[rows] = v
    ok = np.isfinite(s)
    if ok.sum() < 2:
        return None
    s = np.interp(np.arange(n), np.flatnonzero(ok), s[ok])
    return ndimage.median_filter(s, SMOOTH_LINES, mode="nearest")


def tortuosity(fr):
    """Check 2: on the sigma-60 field, normalised height (toe 0, lip 1, both smoothed along strike) inside the scarp zone (crest to toe
    + 3 cells); per level the longest contour line, length / chord; mean of the three levels. NaN if a level's longest line spans < half."""
    z, n = fr["z60"], fr["z60"].shape[0]
    ok = np.isfinite(fr["toe"])
    if ok.mean() < 0.5:
        return NAN
    rows, cols, toes = fr["rows"][ok], fr["cols"][ok], fr["toe"][ok].astype(int)
    c, t = _along(cols, rows, n), _along(toes, rows, n)
    zl = ndimage.gaussian_filter1d(_along(z[rows, cols], rows, n), SIG60, mode="nearest")
    zt = ndimage.gaussian_filter1d(_along(z[rows, toes], rows, n), SIG60, mode="nearest")
    hn = (z - zt[:, None]) / np.maximum(zl - zt, 1.0)[:, None]
    jj = np.arange(z.shape[1])[None, :]
    hn = np.ma.masked_where((jj < np.round(c)[:, None]) | (jj > np.round(t)[:, None] + 3), hn)
    gen = contourpy.contour_generator(z=hn)
    vals = []
    for lv in LEVELS:
        lines = [ln for ln in gen.lines(lv) if len(ln) > 1]
        if not lines:
            return NAN
        ln = max(lines, key=lambda a: np.ptp(a[:, 1]))
        if np.ptp(ln[:, 1]) < 0.5 * n:
            return NAN
        vals.append(np.sum(np.hypot(*np.diff(ln, axis=0).T)) / np.hypot(*(ln[-1] - ln[0])))
    return float(np.mean(vals))


def rib_ratio(fr):
    """Check 3: 5 along-strike lines at LINE_FRACS of the median face width (crest to toe) on the sigma-60 field; each detrended,
    Hann-windowed, power spectrum divided by a least-squares power law over wavelengths >= FIT_MIN_M; mean of max / median over
    300-1500 m wavelengths."""
    z, n = fr["z60"], fr["z60"].shape[0]
    w = np.nanmedian(fr["toe"] - fr["cols"])
    if not np.isfinite(w):
        return NAN
    c0 = np.median(fr["cols"])
    f = np.fft.rfftfreq(n, CELL)[1:]
    band = (f >= 1 / RIB_BAND_M[1]) & (f <= 1 / RIB_BAND_M[0])
    out = []
    for fr_ in LINE_FRACS:
        s = z[:, int(min(round(c0 + fr_ * w), z.shape[1] - 1))]
        x = np.arange(n)
        s = (s - np.polyval(np.polyfit(x, s, 1), x)) * np.hanning(n)
        p = np.abs(np.fft.rfft(s))[1:] ** 2
        fm = f <= 1 / FIT_MIN_M
        fit = np.polyval(np.polyfit(np.log(f[fm]), np.log(np.maximum(p[fm], 1e-12)), 1), np.log(f))
        wp = p[band] / np.exp(fit[band])
        out.append(wp.max() / np.median(wp))
    return float(np.mean(out))


def asymmetry(fr, key="dog", west_m=None):
    """Check 4: RMS of the band-passed field west of the crest (west_m; judged: 0-250 m, equal to the east zone) over RMS on the east scarp
    (0-250 m). The brief's 150-900 m west zone is kept as info: a mirrored ridge passes it (it compares apron with scarp)."""
    west_m = west_m or WEST_NEAR_M
    a, nc = fr[key], fr[key].shape[1]
    west, east = [], []
    for r, c in zip(fr["rows"], fr["cols"]):
        west.append(a[r, max(c - int(west_m[1] / CELL), 0):max(c - int(west_m[0] / CELL) + 1, 0)])
        east.append(a[r, c:min(c + int(EAST_M[1] / CELL) + 1, nc)])
    w, e = np.concatenate(west), np.concatenate(east)
    if w.size < 10 or e.size < 10:
        return NAN
    return float(np.sqrt(np.mean(w ** 2)) / max(np.sqrt(np.mean(e ** 2)), 1e-9))


def compass_crest(z):
    """Main crest on the whole north-up field: per across-strike line (rows if the strike is within 45 deg of north, else columns).
    Returns (along, across) index arrays of the raw crest and whether lines are rows; None if no crest."""
    across = M.across_bearing(z)
    rows_are_lines = 45 <= across <= 135
    mc = crest(z if rows_are_lines else z.T)
    if mc is None:
        return None
    return mc[0], mc[1], rows_are_lines


def strike_bow(z):
    """Check 5: (bearing deg east of north in (-90, 90], bow m) of the median-filtered compass-frame crest line over the whole 4 km."""
    cc = compass_crest(z)
    if cc is None:
        return NAN, NAN
    a, b, rows_are_lines = cc
    b = ndimage.median_filter(b.astype(float), SMOOTH_LINES, mode="nearest")
    k = np.polyfit(a, b, 1)[0]
    # rows (south +) as along: a northward step moves -k columns east; columns (east +) as along: an eastward step moves k rows south
    bearing = -np.degrees(np.arctan(k)) if rows_are_lines else (90.0 + np.degrees(np.arctan(k)))
    bearing = (bearing + 90.0) % 180.0 - 90.0
    # bow (reviewer fix, orchestrator 2026-11-24): signed sagitta of a quadratic fit, east (or south) bulge negative
    q = np.polyfit(a, b, 2)
    half = (a.max() - a.min()) / 2.0
    return float(bearing), float(q[0] * half ** 2 * np.cos(np.arctan(q[1] + q[0] * (a.max() + a.min()))) * CELL)


def measure(z_north_20m):
    """All field-only values of checks 1-5 for one north-up 20 m field (200 x 200). NaN where the feature is not found."""
    z = np.asarray(z_north_20m, float)
    bearing, bow = strike_bow(z)
    fr = _frame(z)
    if fr is None:
        nanc = [NAN] * (PROFILE_CELLS + 1)
        return {"profile": nanc, "profile_long": [NAN] * (TOE_SEARCH + 1), "toe_m": NAN, "tortuosity": NAN, "rib_ratio": NAN, "asymmetry": NAN, "asymmetry_far": NAN,
                "asymmetry_unblurred": NAN, "bearing_deg": bearing, "bow_m": bow, "flip": None, "scarp": False}
    prof = scarp_profile(fr)
    toe = fr["toe"] - fr["cols"]
    return {"profile": [float(x) for x in prof], "profile_long": [float(x) for x in scarp_profile(fr, TOE_SEARCH)],
            "toe_m": float(np.nanmedian(toe) * CELL) if np.isfinite(toe).any() else NAN, "tortuosity": tortuosity(fr),
            "rib_ratio": rib_ratio(fr), "asymmetry": asymmetry(fr), "asymmetry_far": asymmetry(fr, west_m=WEST_M),
            "asymmetry_unblurred": asymmetry(fr, "hp"),
            "bearing_deg": bearing, "bow_m": bow, "flip": fr["flip"], "scarp": bool(np.nanmax(prof) >= SCARP_DEG)}


def _mae(a, b):
    a, b = np.asarray(a, float), np.asarray(b, float)
    ok = np.isfinite(a) & np.isfinite(b)
    return float(np.mean(np.abs(a[ok] - b[ok]))) if ok.sum() > PROFILE_CELLS // 2 else NAN


def values(meas, ref):
    """Check values. ref: {"c3_profile", "hill_prom_min_m"} (from visual_audit.json). Checks 6-7 only when meas has "field"."""
    v = {"1_scarp_profile_mae_deg": _mae(meas["profile"], ref["c3_profile"]), "1b_resteepen_deg": resteepen(meas["profile_long"], ref["bench_cells"]),
         "2_tortuosity": meas["tortuosity"], "3_rib_ratio": meas["rib_ratio"], "4_asymmetry": meas["asymmetry"], "4b_asymmetry_far": meas["asymmetry_far"],
         "5a_bearing_deg": meas["bearing_deg"], "5b_bow_m": meas["bow_m"]}
    f = meas.get("field")
    if f:
        p = np.array(f["east_hill_prom_m"], float)
        v.update({"6a_cliff_cover_pct": f["cliff_cover_pct"], "6b_rim_continuity": f["rim_continuity"],
                  "7a_outlier_hills": float((p >= ref["hill_prom_min_m"]).sum()) if f["has_east"] else NAN,
                  "7b_outlier_prominence_m": float(p.max()) if p.size else NAN,
                  "7c_apron_north_m": f["apron_north_m"], "7d_apron_south_m": f["apron_south_m"]})
    return v


def check(meas, bands):
    """{check: (value, ok)} against visual_audit.json; ok is None for info_only checks (reported, not judged). NaN fails."""
    out = {}
    for k, val in values(meas, bands).items():
        c = bands["checks"][k]
        out[k] = (val, None if c.get("info_only") else _in_band(val, c["band"]))
    return out


def _in_band(v, band):
    lo, hi = band
    return bool(np.isfinite(v) and (lo is None or v >= lo) and (hi is None or v <= hi))


# ---------- checks 6-7: masks and the east side ----------

def _blocks(a, k, how=np.mean):
    m = (a.shape[0] // k) * k
    return how(a[:m, :m].reshape(m // k, k, m // k, k), axis=(1, 3))


def to10(z4):
    """Seed export (1001^2 nodes at 4 m, row 0 = south) to 401^2 nodes at 10 m, linear. Masks are compared at 10 m, the real DEM's grid:
    C3 cannot be made 4 m without inventing detail, and the masks' slope thresholds depend on the cell."""
    return ndimage.zoom(ndimage.gaussian_filter(np.asarray(z4, float), 1.25), 401 / 1001, order=1)   # anti-alias (reviewer fix)


def audit_masks(z, cell, masks_fn=None):
    """Check 6 on z (row 0 = south) at `cell` m. masks_fn(z, cell) -> (splat, flow), default generator.masks (injectable: the main session
    will move its thresholds). Cliff cover = splat R > 0.5 share (%); rim continuity = share of main-crest lines (compass frame, 20 m)
    with flow G > 0.3 within 40 m of the crest."""
    masks_fn = masks_fn or g.masks
    splat, flow = masks_fn(z, cell)
    cover = float((splat[..., 0] > CLIFF_R).mean() * 100)
    k = int(round(CELL / cell))
    zn = _blocks(np.flipud(z), k)
    g20 = _blocks(np.flipud(flow[..., 1]), k, np.max)                   # a 20 m cell counts if any finer cell in it has G
    cc = compass_crest(zn)
    if cc is None:
        return {"cliff_cover_pct": cover, "rim_continuity": NAN}
    a, b, rows_are_lines = cc
    gl = g20 if rows_are_lines else g20.T
    hit = [gl[i, max(j - RIM_REACH, 0):j + RIM_REACH + 1].max() > RIM_G for i, j in zip(a, b)]
    return {"cliff_cover_pct": cover, "rim_continuity": float(np.mean(hit))}


def prominent_peaks(z, region, h_min):
    """Closed summits inside region (bool mask) with topographic prominence >= h_min whose prominence footprint (the cells above the key
    saddle connected to the peak) does not touch the window edge: an edge-touching rise is the east upland, not an outlier (orchestrator
    2026-11-24). Union-find over cells in descending height, 8-neighbours; prominence = peak height minus the saddle where it joins
    higher ground (the region's highest peak: minus the region's lowest point, footprint = the whole region)."""
    n0, n1 = z.shape
    idx = np.flatnonzero(region.ravel())
    if not idx.size:
        return []
    order = idx[np.argsort(-z.ravel()[idx], kind="stable")]
    parent, peak, prom, zr, edge, open_ = {}, {}, {}, z.ravel(), {}, {}

    def find(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i

    for i in order:
        r, c = divmod(int(i), n1)
        roots = {find(j) for dr in (-1, 0, 1) for dc in (-1, 0, 1)
                 if (dr or dc) and 0 <= r + dr < n0 and 0 <= c + dc < n1 and ((j := (r + dr) * n1 + c + dc) in parent)}
        parent[i] = i
        on_edge = r in (0, n0 - 1) or c in (0, n1 - 1)
        if not roots:
            peak[i], edge[i] = i, on_edge
            continue
        top = max(roots, key=lambda q: zr[peak[q]])
        for q in roots:
            if q != top:
                prom[peak[q]], open_[peak[q]] = zr[peak[q]] - zr[i], edge[q]
                parent[q] = top
                edge[top] = edge[top] or edge[q]
        parent[i] = top
        edge[top] = edge[top] or on_edge
    lo = zr[idx].min()
    for q in {find(i) for i in idx}:
        prom[peak[q]], open_[peak[q]] = zr[peak[q]] - lo, edge[q]
    return [(int(p) // n1, int(p) % n1, float(h)) for p, h in prom.items() if h >= h_min and not open_[p]]


def east_side(zn):
    """Check 7 on a north-up 20 m field, compass frame (Seed and C3 strikes are within ~11 deg of north; widths are along rows). Per row:
    crest = main crest, toe = first point under TOE_DEG after the face (sigma-60 field), thalweg = lowest sigma-60 point east of the toe.
    East hills: peaks east of the thalweg (raw field) with prominence >= HILL_FLOOR_M, as a list of prominences."""
    cc = compass_crest(zn)
    if cc is None or not cc[2]:
        return {"has_east": False, "east_hill_prom_m": [], "apron_north_m": NAN, "apron_south_m": NAN}
    rows, cols, _ = cc
    z60 = ndimage.gaussian_filter(zn, SIG60)
    sl = np.degrees(np.arctan(-np.gradient(z60, CELL, axis=1)))
    n = zn.shape[0]
    toe, thal = np.full(n, np.nan), np.full(n, np.nan)
    for r, c in zip(rows, cols):
        t = _toe(sl[r], c)
        if np.isfinite(t):
            toe[r] = t
            thal[r] = int(t) + int(np.argmin(z60[r, int(t):]))
    region = np.zeros(zn.shape, bool)
    for r in np.flatnonzero(np.isfinite(thal)):
        region[r, int(thal[r]) + 1:] = True
    w, third = (thal - toe) * CELL, n // 3
    return {"has_east": bool(region.any()),
            "east_hill_prom_m": sorted((h for _, _, h in prominent_peaks(zn, region, HILL_FLOOR_M)), reverse=True),
            "apron_north_m": float(np.nanmedian(w[:third])) if np.isfinite(w[:third]).any() else NAN,
            "apron_south_m": float(np.nanmedian(w[-third:])) if np.isfinite(w[-third:]).any() else NAN}


def field_measure(z10_south, masks_fn=None):
    """Checks 6-7 raw values for one 10 m field, row 0 = south."""
    return {**audit_masks(z10_south, 10.0, masks_fn), **east_side(_blocks(np.flipud(z10_south), 2))}


def measure_full(z20_north, z10_south, masks_fn=None):
    m = measure(z20_north)
    m["field"] = field_measure(z10_south, masks_fn)
    return m


# ---------- negative controls ----------

def _xy(n=200):
    y, x = np.mgrid[0:n, 0:n] * CELL          # x east, y south (row 0 = north)
    return x, y


def cuesta(scarp, bow_m=0.0, bearing=7.8, crest=650.0, floor=340.0, dip_deg=6.0):
    """North-up synthetic cuesta: dip slope rising east to a crest line through the centre at `bearing`, bowed east by a circular arc
    with sagitta bow_m over the 4 km; east of it the ground is crest - scarp(d) at d m, down to the floor."""
    x, y = _xy()
    yc = y - 2000.0
    x0 = 2000.0 - np.tan(np.radians(bearing)) * yc
    if bow_m:
        b = abs(bow_m)
        r = (2000.0 ** 2 + b ** 2) / (2 * b)
        x0 = x0 + np.sign(bow_m) * (b - (r - np.sqrt(np.maximum(r ** 2 - yc ** 2, 0))))   # negative bow_m bulges west
    d = x - x0
    return np.where(d < 0, crest + d * np.tan(np.radians(dip_deg)), np.maximum(crest - scarp(d), floor))


def wire_cliff(d):
    """34 m riser at 60 deg, then 10 deg."""
    w = 34.0 / np.tan(np.radians(60))
    return np.where(d < w, d * np.tan(np.radians(60)), 34.0 + (d - w) * np.tan(np.radians(10)))


def plain_scarp(d):
    """About 280 m at 30 deg easing to 10 deg, no bench: the shape for the bow and bearing controls."""
    return np.where(d < 280, d * np.tan(np.radians(30)), 280 * np.tan(np.radians(30)) + (d - 280) * np.tan(np.radians(10)))


def fbm(seed=7, hurst=0.8, relief=300.0, n=200):
    k = np.hypot(*np.meshgrid(np.fft.fftfreq(n), np.fft.fftfreq(n)))
    k[0, 0] = 1.0
    rng = np.random.default_rng(seed)
    spec = (rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))) * k ** (-(hurst + 1.0))
    spec[0, 0] = 0
    z = np.real(np.fft.ifft2(spec))
    return 400.0 + (z - z.min()) / np.ptp(z) * relief


def c3_ribs(c3, wl=650.0, amp=20.0):
    """C3 plus along-strike sinusoidal ribs on the scarp (0-400 m east of the compass-frame crest line, soft edges)."""
    a, b, _ = compass_crest(c3)
    k = np.polyfit(a, b, 1)
    x, y = _xy()
    d = x / CELL - np.polyval(k, y / CELL)
    mask = ndimage.gaussian_filter(((d >= 0) & (d <= 20)).astype(float), 2.0)
    br = np.radians(strike_bow(c3)[0])
    s = -y * np.cos(br) + x * np.sin(br)       # along-strike metres, north +
    return c3 + amp * np.sin(2 * np.pi * s / wl) * mask


def c3_symmetric(c3):
    """C3 with its west side replaced by the mirror of its east side about the compass-frame main crest: real relief and texture, no
    dip/scarp contrast (check 4's aimed control)."""
    z = c3.copy()
    a, b, _ = compass_crest(c3)
    n = z.shape[1]
    for r, c in zip(a, b):
        j = np.arange(1, c + 1)
        z[r, c - j] = c3[r, np.minimum(c + j, n - 1)]
    return z


def c3_terrace(c3_10):
    """Reviewer's terrace control, built as the reviewer built it on C3's 10 m north-up window: on each line, a near-flat bench
    320-420 m east of the 20 m compass-frame crest (median-filtered, scaled x2; 3 m fall), then a riser 420-500 m taking the drop to
    C3's 500 m height; C3 beyond. Returns the 10 m field."""
    z = c3_10.copy()
    a, b, _ = compass_crest(_blocks(c3_10, 2))
    bm = ndimage.median_filter(b.astype(float), SMOOTH_LINES, mode="nearest")
    crest = np.interp(np.arange(z.shape[0]) / 2, a, bm) * 2
    for r in range(z.shape[0]):
        c = int(round(crest[r]))
        i0, i1, i2 = c + 32, c + 42, c + 50
        if i2 >= z.shape[1]:
            continue
        o = z[r].copy()
        z[r, i0:i1] = o[i0] - np.linspace(0, 3, i1 - i0)
        z[r, i1:i2] = np.linspace(o[i0] - 3, o[i2], i2 - i1)
    return z


def controls(win, run2=None):
    """Negative controls: {name: (north-up 20 m, row-0-south 10 m)}. Synthetic and C3-derived fields are made at 20 m and resampled to
    10 m linearly; the Run 2 negative exports (bench riser) come from their 4 m export."""
    x, _ = _xy()
    c3 = win["C3"]
    z20 = {"flat": np.full((200, 200), 500.0), "tilted": 400.0 + x * np.tan(np.radians(5)), "fbm": fbm(),
           "wire_cliff": cuesta(wire_cliff), "c3_ribs": c3_ribs(c3), "c3_blurred": ndimage.gaussian_filter(c3, 10.0),
           "c3_symmetric": c3_symmetric(c3), "straight": cuesta(plain_scarp), "bowed_400": cuesta(plain_scarp, bow_m=400.0),
           "bowed_800": cuesta(plain_scarp, bow_m=800.0), "rotated_40deg": cuesta(plain_scarp, bearing=40.0),
           "bowed_west_250": cuesta(plain_scarp, bow_m=-250.0), "c3_mirrored": c3[:, ::-1].copy()}
    out = {k: (z, np.flipud(ndimage.zoom(z, 2, order=1))) for k, z in z20.items()}
    from gen import common as cm
    t10 = c3_terrace(cm.load_windows(("C3",))["C3"])
    out["c3_terrace"] = (_blocks(t10, 2), np.flipud(t10))
    run2 = Path(run2) if run2 else RUN2
    for s in SEEDS:
        if (run2 / f"seed_{s}" / "heightfield_16bit.png").exists():
            z4 = load_seed(run2, s)
            out[f"run2_{s}"] = (to20(z4), to10(z4))
    return out


RUN2 = g.TOOLS / "data" / "relief_out" / "run2_negative"
# check -> controls aimed at its fault; a judged check none of whose aimed controls fails is marked unsound
AIMED = {"1_scarp_profile_mae_deg": ("wire_cliff",), "1b_resteepen_deg": tuple(f"run2_{s}" for s in SEEDS) + ("c3_terrace",),
         "2_tortuosity": ("c3_blurred",), "3_rib_ratio": ("c3_ribs",), "4_asymmetry": ("c3_symmetric", "fbm"), "4b_asymmetry_far": ("c3_symmetric",),
         "5a_bearing_deg": ("rotated_40deg",), "5b_bow_m": ("straight", "bowed_800", "bowed_west_250", "c3_mirrored"),
         "6a_cliff_cover_pct": ("flat", "tilted", "wire_cliff"), "6b_rim_continuity": ("fbm", "c3_blurred"),
         "7a_outlier_hills": ("flat", "fbm", "straight"), "7b_outlier_prominence_m": ("fbm", "straight"),
         "7c_apron_north_m": ("wire_cliff",), "7d_apron_south_m": ("wire_cliff",)}


# ---------- bands ----------

DEFAULT_TOL = 0.25
APRON_NOTE = "info only: moving the toe threshold +-2 deg moves Seed widths by up to ~5x in the south (run2 Seed 202: 90-440 m with the half-face-slope toe; 10 +-2 deg: C3 north 740-1040 m)"
SPEC = {   # check: (kind, tolerance, tolerance source, info_only). kinds: upper / lower one-sided, rel (+- share of C3), abs (+- value), count
    "1_scarp_profile_mae_deg": ("upper", 4.0, "author: MAE <= 4 deg", False),
    "1b_resteepen_deg": ("rel_upper", DEFAULT_TOL, "reviewer fix (orchestrator 2026-11-24): C3 + 25 % on the failing (upper) side, "
                         "widened one-sided by C5; on 0-400 m C3 is ~0 so the relative tolerance collapses and the C5 widening alone "
                         "sets the band (author ruling: 'Be guided by c3 - don't hard code values')", False),
    "2_tortuosity": ("rel", 0.15, "author +-15 %; info only: 'Picture for lobes'", True),
    "3_rib_ratio": ("rel_upper", 0.25, "author <= 1.25 x C3; info only: 'Picture for lobes'", True),
    "4_asymmetry": ("rel", 0.25, "author +-25 %; equal distances 0-250 m each side; info only (orchestrator 2026-11-24, stall rule: two definitions failed, 'west slope judged by the author's picture with the lobes')", True),
    "4b_asymmetry_far": ("rel", 0.25, "author +-25 %; info only: the brief's 150-900 m west zone, passed by mirrored C3", True),
    "5a_bearing_deg": ("abs", 3.5, "author band 4-11 deg read as +-3.5 deg (its half-width) around C3, not hard-coded", False),
    "5b_bow_m": ("rel", DEFAULT_TOL, "author ruling: 'Be guided by c3'; default +-25 %; signed (reviewer fix, orchestrator "
                 "2026-11-24): a west bow fails", False),
    "6a_cliff_cover_pct": ("rel", DEFAULT_TOL, "C3 at 10 m, same masks_fn; default +-25 %", False),
    "6b_rim_continuity": ("rel", DEFAULT_TOL, "C3 at 10 m, same masks_fn; default +-25 %", False),
    "7a_outlier_hills": ("count", DEFAULT_TOL, "C3's count of east hills with prominence >= half C3's highest; default +-25 %, "
                         "rounded outward; lower bound >= 1 when C3 has an outlier (orchestrator 2026-11-24)", False),
    "7b_outlier_prominence_m": ("rel", DEFAULT_TOL, "C3's most prominent east hill; default +-25 %", False),
    "7c_apron_north_m": ("rel", 0.30, "C3's width, author +-30 %; " + APRON_NOTE, True),
    "7d_apron_south_m": ("rel", 0.30, "C3's width, author +-30 %; " + APRON_NOTE, True),
}
DEFS = {
    "1_scarp_profile_mae_deg": "strike frame, steep side east; median over crest lines of across-strike slope (deg) at 0..400 m east of "
                               "the main crest (21 points); value = mean abs error vs C3's curve",
    "1b_resteepen_deg": "median across-strike slope curve from the crest to bench_cells (0-400 m, check 1's span; "
                        "past ~380 m it measures the apron re-steepening, info only in 7c/7d); largest rise from a minimum after the lip (steepest point within 200 m) to any later point (deg)",
    "2_tortuosity": "sigma-60 m field; normalised height toe 0 / lip 1 (toe = first point < 10 deg after the face, lip and toe heights "
                    "smoothed along strike); contours 0.3/0.5/0.7 inside crest..toe+60 m; mean of longest-contour length / chord",
    "3_rib_ratio": "sigma-60 m field; 5 straight along-strike lines at 0.1..0.9 of the median face width; detrend, Hann, power / power "
                   "law fitted over >= 200 m wavelengths; mean over lines of max / median over 300-1500 m wavelengths (8 bins on 2.8 km)",
    "4_asymmetry": "DoG (sigma 60 - sigma 250 m) of height; RMS 0-250 m west of crest / RMS 0-250 m east",
    "4b_asymmetry_far": "DoG (sigma 60 - sigma 250 m) of height; RMS 150-900 m west of crest / RMS 0-250 m east",
    "5a_bearing_deg": "compass frame, whole 4 km; crest tracked line to line; bearing of the least-squares line of the 11-line "
                      "median-filtered crest, deg east of north",
    "5b_bow_m": "same crest line; signed sagitta of a quadratic fit over its length, perpendicular to strike (m); east bulge negative "
                "(rows as lines; south bulge negative when columns are the lines)",
    "6a_cliff_cover_pct": "masks_fn at 10 m (Seeds resampled 4 -> 10 m linearly); share of splat R > 0.5 (%)",
    "6b_rim_continuity": "masks_fn at 10 m; share of compass-frame main-crest lines with flow G > 0.3 within 40 m of the crest",
    "7a_outlier_hills": "compass frame 20 m; thalweg = per-row lowest sigma-60 point east of the toe; count of closed summits east of it "
                        "(prominence footprint not touching the window edge) with prominence >= hill_prom_min_m",
    "7b_outlier_prominence_m": "prominence of the most prominent such peak (m)",
    "7c_apron_north_m": "median toe-to-thalweg width over the north third of rows (m)",
    "7d_apron_south_m": "median toe-to-thalweg width over the south third of rows (m)",
}


def _band(kind, c3, real, tol):
    """C3's value with its tolerance, widened to 1.25 x the largest distance of a real window that has the feature; one-sided bands widen
    only by windows on their failing side (a steeper real face does not loosen the bench guard). Returns (band, widened)."""
    real = [v for v in real if np.isfinite(v)]
    if kind in ("upper", "rel_upper"):
        t = tol if kind == "upper" else tol * c3
        d = 1.25 * max([v - c3 for v in real if v > c3], default=0.0)
        return [None, c3 + max(t, d)], d > t
    if kind == "lower":
        d = 1.25 * max([c3 - v for v in real if v < c3], default=0.0)
        return [c3 - max(tol, d), None], d > tol
    # two-sided: a real window widens only the side it falls on (reviewer fix, orchestrator 2026-11-24)
    t = tol if kind == "abs" else tol * abs(c3)
    dlo = 1.25 * max([c3 - v for v in real if v < c3], default=0.0)
    dhi = 1.25 * max([v - c3 for v in real if v > c3], default=0.0)
    lo, hi = c3 - max(t, dlo), c3 + max(t, dhi)
    if kind == "count":
        lo, hi = float(np.floor(lo)), float(np.ceil(hi))
        if c3 >= 1:   # orchestrator 2026-11-24: C3 has an outlier, so a field with none fails
            lo = max(lo, 1.0)
    return [lo, hi], max(dlo, dhi) > t


def build():
    """visual_audit.json content from the real windows (10 m DEM; 20 m by 2 x 2 block mean) and the negative controls."""
    from gen import common as cm
    w10 = cm.load_windows(("C2", "C3", "C4", "C5", "C6"))
    win = {k: _blocks(w, 2) for k, w in w10.items()}
    meas = {k: measure_full(win[k], np.flipud(w10[k])) for k in win}
    c3p = meas["C3"]["profile"]
    p3 = meas["C3"]["field"]["east_hill_prom_m"]
    ref = {"c3_profile": c3p, "hill_prom_min_m": 0.5 * p3[0] if p3 else NAN,
           "bench_cells": PROFILE_CELLS}   # 0-400 m, check 1's span: past ~380 m it measures the apron (orchestrator 2026-11-24)
    has = {k: meas[k]["scarp"] for k in HELD}            # a held window without the scarp has none of the audited features
    vals = {k: values(m_, ref) for k, m_ in meas.items()}
    checks = {}
    for k, (kind, tol, src, info) in SPEC.items():
        c3 = vals["C3"][k]
        held = {w: (vals[w][k] if has[w] else NAN) for w in HELD}
        band, widened = _band(kind, c3, held.values(), tol)
        hv = [v for v in held.values() if np.isfinite(v)]
        checks[k] = {"definition": DEFS[k], "c3": c3, "real": {w: (v if np.isfinite(v) else ("fails: not found" if has[w] else "not-applicable"))
                                                         for w, v in held.items()},
                     "held_out_mean": float(np.mean(hv)) if hv else None, "band": band,
                     "rule_source": "1.25 x largest real distance" if widened else "tolerance", "tolerance": src, "info_only": info}
    bands = {**ref, "checks": checks}
    res = {n: check(measure_full(*zz), bands) for n, zz in controls(win).items()}
    for k, names in AIMED.items():
        c = checks[k]
        judged = {n: _in_band(res[n][k][0], c["band"]) for n in res}
        c["aimed_controls"] = {n: {"value": res[n][k][0], "in_band": judged[n]} for n in names if n in res}
        c["failed_by"] = sorted(n for n in res if not judged[n])
        c["unsound"] = (not c["info_only"]) and all(v["in_band"] for v in c["aimed_controls"].values())
    return {"version": 2,
            "note": "Every band is C3's measured value with a tolerance (author tolerance where given, else +-25 %), widened to 1.25 x the "
                    "largest distance from C3 of a held-out real window (C2, C4, C5, C6) that has the feature; one-sided bands widen only "
                    "by windows on their failing side (orchestrator rule; author rulings 2026-11-24: 'Be guided by c3 - don't hard code "
                    "values', 'Picture for lobes'). Orchestrator 2026-11-24: check 4 judged at equal distances (0-250 m each side), the "
                    "150-900 m west ratio kept as 4b info_only; then (stall rule, two definitions failed) 4 and 4b both info_only, the west "
                    "slope judged by the author's picture with the lobes; 7a lower bound >= 1 when C3 has an outlier; east hills count only as closed summits whose prominence footprint does "
                    "not touch the window edge. Reviewer fixes (orchestrator 2026-11-24): 1b is re-steepening (largest rise of the slope curve after the lip, 0-400 m from the crest, check 1's span: beyond ~380 m it measures the apron re-steepening toward the east valley, info only; band set by the C5 widening since C3 is ~0), band C3 + 25 % upper side; every two-sided band widens only on the side a real window falls on; 5b is the signed sagitta of a quadratic crest fit (east bulge negative); a held window that has the scarp but where a feature is not found (C5 has no east valley closed summit: 7a/7b NaN) is recorded 'fails: not found', the same as a Seed (NaN fails), not not-applicable; 7a/7b bands rest on C3 alone (no other real window has a closed east-valley summit); Seeds get a sigma 1.25-cell (5 m) Gaussian prefilter before the 4 -> 10 m resample; unsound judged checks fail the tests. A held window has the features only if its median scarp profile reaches 30 deg "
                    "(gate.CLIFF_DEG); only C5 does. Checks 2-3 (lobes) and the apron widths are info_only: reported, not judged; their "
                    "failed_by lists are for information. Fields: 20 m north-up (Seeds 5x5 block mean of 4 m, C-windows 2x2 of 10 m); "
                    "check 6 at 10 m (Seeds resampled 4 -> 10 m linearly, C3 native) with the same masks_fn. Checks 1-4 in "
                    "gate.strike_frame (2.8 km crop) mirrored so the steeper side faces east; checks 5 and 7 on the whole 4 km compass "
                    "frame.",
            **ref, "held_profiles": {w: meas[w]["profile"] for w in HELD},
            "real_scarp": {k: m_["scarp"] for k, m_ in meas.items()},
            "real_flip_to_face_east": {k: m_["flip"] for k, m_ in meas.items()},
            "asymmetry_unblurred_info": {k: m_["asymmetry_unblurred"] for k, m_ in meas.items()},
            "c3_east_hill_prom_m": p3, "checks": checks}


def load():
    return json.loads(AUDIT.read_text())


def sha256():
    return hashlib.sha256(AUDIT.read_bytes()).hexdigest()


def _clean(o):
    if isinstance(o, dict):
        return {k: _clean(v) for k, v in o.items()}
    if isinstance(o, (list, tuple)):
        return [_clean(v) for v in o]
    if isinstance(o, (float, np.floating)):
        return None if not np.isfinite(o) else round(float(o), 4)
    if isinstance(o, np.integer):
        return int(o)
    if isinstance(o, np.bool_):
        return bool(o)
    return o


def write_audit():
    AUDIT.write_text(json.dumps(_clean(build()), indent=1) + "\n")


# ---------- Seeds ----------

def load_seed(folder, s):
    from PIL import Image
    p = Path(folder) / f"seed_{s}"
    hmax = json.loads((p / "heightfield.json").read_text())["hmax_m"]
    return np.asarray(Image.open(p / "heightfield_16bit.png")).astype(float) / 65535 * hmax


def audit_seeds(folder=DEFAULT_FOLDER, seeds=SEEDS, masks_fn=None, bands=None):
    """{seed: {"checks": {check: (value, ok; None for info_only)}, "vs": value vs C3 and held-out mean, "east_hill_prom_m": [...]}}."""
    bands = bands or load()
    held_mean_profile = np.nanmean(np.array([bands["held_profiles"][w] for w in HELD], float), axis=0)
    table = {}
    for s in seeds:
        z4 = load_seed(folder, s)
        meas = measure_full(to20(z4), to10(z4), masks_fn)
        vs = {k: {"c3": c["c3"], "held_out_mean": c["held_out_mean"]} for k, c in bands["checks"].items()}
        vs["1_scarp_profile_mae_deg"]["mae_vs_held_out_mean_curve"] = _mae(meas["profile"], held_mean_profile)
        table[s] = {"checks": check(meas, bands), "vs": vs, "east_hill_prom_m": meas["field"]["east_hill_prom_m"],
                    "asymmetry_unblurred": meas["asymmetry_unblurred"]}
    return table


def _md(table):
    seeds = list(table)
    keys = list(next(iter(table.values()))["checks"])
    head = "| check | " + " | ".join(f"Seed {s}" for s in seeds) + " |\n|---|" + "---|" * len(seeds) + "\n"
    word = {True: "pass", False: "FAIL", None: "info"}
    rows = [f"| {k} | " + " | ".join(f"{_f(table[s]['checks'][k][0])} {word[table[s]['checks'][k][1]]}" for s in seeds) + " |"
            for k in keys]
    return head + "\n".join(rows) + "\n"


def _f(v):
    return "-" if v is None or (isinstance(v, float) and not np.isfinite(v)) else (f"{v:.3g}" if isinstance(v, float) else str(v))


def main(argv):
    if argv and argv[0] == "--build":
        write_audit()
        print(f"wrote {AUDIT} sha256 {sha256()}")
        return
    folder = Path(argv[0]) if argv else DEFAULT_FOLDER
    seeds = [s for s in SEEDS if (folder / f"seed_{s}" / "heightfield_16bit.png").exists()]
    table = audit_seeds(folder, seeds)
    (folder / "visual_audit_result.json").write_text(json.dumps(_clean({str(k): v for k, v in table.items()}), indent=1) + "\n")
    md = _md(table)
    (folder / "visual_audit_result.md").write_text(f"# Visual audit (visual_audit.json sha256 {sha256()[:12]})\n\n" + md)
    print(md)


if __name__ == "__main__":
    main(sys.argv[1:])
