"""C3 feature schema: rows that tell C3 from iteration 10 of direct ridges, from a smooth field and from plain noise.

Interface: check(z, cell=20.0) -> {row: {"value", "lo", "hi", "pass"}} and print_table(result).
Ranges live in Resources/Schemas/landforms/relief/ranges.json. Rebuild them from C3 with:
  Tools/.venv/Scripts/python.exe -m relief.schema build        (run with Tools/ as the working directory)
Reused by import, not copied: Tools/landforms/measure.py (the existing gated numbers, crest tracing, D8 routing),
Tools/dem_stats.py (texture bands), Tools/ridges/spacing_check.py (Strahler channel orders), Tools/ridges/c3ref.py (C3).
Row values follow the existing checker: the median over the five 3 x 3 km sub-windows, range = min to max of C3's five.
Every constant marked PLACEHOLDER is a rough method setting, not tuned to any result.
"""
import json
import sys
from pathlib import Path

import numpy as np
from scipy import ndimage
from scipy.signal import find_peaks

TOOLS = Path(__file__).resolve().parents[1]
ROOT = TOOLS.parent
RANGES = ROOT / "Resources" / "Schemas" / "landforms" / "relief" / "ranges.json"
C3_SCHEMA = ROOT / "Resources" / "Schemas" / "landforms" / "c3-ranges.schema.json"
sys.path[:0] = [str(TOOLS), str(TOOLS / "landforms")]
import dem_stats as ds  # noqa: E402
import measure as m  # noqa: E402

CELL = 20.0
FLAT_DEG = 1.0            # PLACEHOLDER: GRASS manual default flatness threshold (1 degree); geomorphon line-of-sight idea
GEOM_RADII = (10, 15)     # cells (200 m, 300 m): the research doc asks for both
GEOM_NAMES = ("flat", "peak", "ridge", "shoulder", "spur", "slope", "hollow", "footslope", "valley", "pit")
NOTCH_PROM_M = 10.0       # PLACEHOLDER: a notch or knob on a crest is a dip or bump of at least 10 m
CHANNEL_MIN_CELLS = 5     # PLACEHOLDER: ignore streams shorter than 5 cells when counting junctions
STEEP_DEG = 30.0          # PLACEHOLDER: "cliff-band" slope threshold
LOWLAND_PCT = 40          # PLACEHOLDER: lowland = cells below this height percentile of the window
LOWLAND_WIN = 15          # PLACEHOLDER: cells (300 m) for local lowland relief


# ---- geomorphons (own implementation of the line-of-sight idea, Jasiewicz and Stepinski 2013) ----
def _class_table():
    """10-class lookup T[n_higher][n_lower] from counts of the 8 directions that look up or down. PLACEHOLDER reduction
    of the paper's 498 patterns to its 10 forms (the paper's own table is not copied)."""
    t = np.zeros((9, 9), int)
    for up in range(9):
        for dn in range(9 - up):
            s = dn - up
            if up == 0 and dn >= 7:
                c = 1
            elif dn == 0 and up >= 7:
                c = 9
            elif up + dn <= 2:
                c = 0
            elif s >= 4:
                c = 2
            elif s >= 2:
                c = 3 if up <= 1 else 4
            elif s >= -1:
                c = 5
            elif s >= -3:
                c = 6 if dn <= 1 else 7
            else:
                c = 8
            t[up, dn] = c
    return t


_TABLE = _class_table()
_DIRS = [(-1, 0), (-1, 1), (0, 1), (1, 1), (1, 0), (1, -1), (0, -1), (-1, -1)]


def geomorphons(z, radius, cell=CELL):
    """Class 0 to 9 per cell (see GEOM_NAMES), -1 for the border ring of width radius. For each of 8 directions the
    highest and lowest elevation angle along a line of sight out to radius cells; a direction counts as 'higher' if the
    highest angle beats the flatness threshold and the lowest angle's size, 'lower' in the mirror case."""
    n0, n1 = z.shape
    t = np.tan(np.radians(FLAT_DEG))
    up = np.zeros(z.shape, int)
    dn = np.zeros(z.shape, int)
    pad = np.pad(z, radius, constant_values=np.nan)
    for dr, dc in _DIRS:
        step = cell * np.hypot(dr, dc)
        hi = np.full(z.shape, -np.inf)
        lo = np.full(z.shape, np.inf)
        for k in range(1, radius + 1):
            zk = pad[radius + dr * k:radius + dr * k + n0, radius + dc * k:radius + dc * k + n1]
            a = (zk - z) / (k * step)
            hi, lo = np.fmax(hi, a), np.fmin(lo, a)
        up += (hi > t) & (hi >= -lo)
        dn += (lo < -t) & (-lo > hi)
    out = _TABLE[up, dn]
    out[:radius] = out[-radius:] = -1
    out[:, :radius] = out[:, -radius:] = -1
    return out


def geom_hist(g):
    g = g[g >= 0]
    return np.bincount(g, minlength=10) / g.size


def tv(p, q):
    """Total variation distance between two histograms: half the sum of absolute differences, 0 (same) to 1."""
    return float(0.5 * np.abs(p - q).sum())


# ---- other measures ----
def band_ratios(z, cell=CELL):
    """log10 detail-power ratios by feature size. 20-50 m cannot be seen at 20 m cells (Nyquist 40 m), so the fine band
    is 40-100 m; the others are dem_stats.texture_bands (50-200, 200-1000 m)."""
    tb = ds.texture_bands(z, cell)
    wl, p = ds.psd_radial(z, cell)
    fine = ds.band_power(wl, p, 40, 100)
    coarse = tb["200-1000 m"]
    return {"band_40_100_vs_200_1000_log10": float(np.log10(fine / coarse)),
            "band_50_200_vs_200_1000_log10": float(np.log10(tb["50-200 m"] / coarse))}


def crest_marks(z):
    """Notches (dips) and knobs (bumps) on traced crests, per km of crest, and median notch depth (m)."""
    crests, _ = m.trace_crests(z, m.across_bearing(z))
    length = notch = knob = 0
    depth = []
    for c in crests:
        h = np.asarray(c["heights"], float)
        length += h.size * CELL / 1000
        dips, pr = find_peaks(-h, prominence=NOTCH_PROM_M)
        notch += dips.size
        depth += list(pr["prominences"])
        knob += find_peaks(h, prominence=NOTCH_PROM_M)[0].size
    nan = float("nan")
    return {"crest_notches_per_km": notch / length if length else nan, "crest_knobs_per_km": knob / length if length else nan,
            "crest_notch_depth_m": float(np.median(depth)) if depth else nan}


def channels(z):
    """Channel pattern from spacing_check's Strahler orders (imported). Returns straight share, junctions per channel km,
    and the share of channel cells that are order 2 or more. spacing_check.N is its fixed window size, set per call."""
    from ridges import spacing_check as sc
    old, sc.N = sc.N, z.shape[0]
    try:
        order, streams, density, persist = sc.strahler(z)
    finally:
        sc.N = old
    ch = order > 0
    chan_km = ch.sum() * CELL / 1000
    n_first = streams.get(1, 0)
    junctions = n_first - 1 if n_first else 0   # a tree with k sources has about k - 1 confluences
    return {"channel_straight_share": persist,
            "channel_junctions_per_km": junctions / chan_km if chan_km else float("nan"),
            "channel_order2plus_share": float((order >= 2).sum() / max(ch.sum(), 1))}


def slope_deg(z):
    return np.degrees(np.arctan(ds.horn_slope_percent(z, CELL) / 100))


def cliff_and_lowland(z):
    s = slope_deg(z)
    steep = s >= STEEP_DEG
    zin = z[1:-1, 1:-1]
    low = zin < np.percentile(z, LOWLAND_PCT)
    rng = ndimage.maximum_filter(z, LOWLAND_WIN) - ndimage.minimum_filter(z, LOWLAND_WIN)
    return {"steep_share_percent": float(steep.mean() * 100),
            "lowland_local_relief_m": float(np.median(rng[1:-1, 1:-1][low])),
            "lowland_slope_p90_deg": float(np.percentile(s[low], 90))}


# Rows dropped after the separation test (see Tools/data/relief_out/schema/separation.md): lowland_local_relief_m
# (C3's range is wide because one sub-window holds the cliff; iteration 10 and a smooth field both pass it).
NEW_ROWS = {  # name -> (group, unit)
    "band_40_100_vs_200_1000_log10": ("detail by feature size", "log10 power ratio, 40-100 m over 200-1000 m"),
    "band_50_200_vs_200_1000_log10": ("detail by feature size", "log10 power ratio, 50-200 m over 200-1000 m"),
    "crest_notches_per_km": ("crest notches and knobs (E5)", "dips of at least 10 m per km of traced crest"),
    "crest_knobs_per_km": ("crest notches and knobs (E5)", "bumps of at least 10 m per km of traced crest"),
    "crest_notch_depth_m": ("crest notches and knobs (E5)", "m, median notch depth"),
    "channel_straight_share": ("branching or comb channels", "share of channel steps that carry on in the same grid direction"),
    "channel_junctions_per_km": ("branching or comb channels", "confluences per km of channel"),
    "channel_order2plus_share": ("branching or comb channels", "share of channel cells of Strahler order 2 or more"),
    "steep_share_percent": ("cliff band", "% of cells at 30 degrees or steeper"),
    "lowland_slope_p90_deg": ("lowland cut", "deg, p90 Horn slope of cells below the 40th height percentile"),
}
for _r in GEOM_RADII:
    NEW_ROWS[f"geomorphon_distance_r{_r}"] = ("geomorphon histogram", f"distance 0 to 1 to C3's 10-class histogram, search radius {_r} cells")
LOWLAND_RELIEF_DROPPED = "lowland_local_relief_m"
NEW_ROWS.update({  # directional and along-strike rows (author, 2026-11-19); constants defined below
    "anisotropy_100m": ("direction", "height change across strike over along strike, 100 m apart (1 = no direction)"),
    "anisotropy_500m": ("direction", "the same, 500 m apart"),
    "profile_repeat_2000m": ("direction", "median correlation of E-W sections 2 km apart (1 = copies)"),
    "profile_repeat_3000m": ("direction", "the same, 3 km apart; whole 4 km window"),
    "flat_floor_share": ("valley floor", "share of cells flatter than 3 degrees"),
    "flat_width_middle_m": ("valley floor", "m of flat ground per E-W row, middle third (north to south)"),
    "flat_width_south_m": ("valley floor", "m of flat ground per E-W row, south third"),
    "slope_east_deg": ("zones west to east", "deg, median slope of the east third (the floor in C3)"),
    "trunk_angle_deg": ("drainage at the floor", "deg between the trunk river (over 1 km2) and strike, 0 = along"),
    "tributary_bend_deg": ("drainage at the floor", "deg, channel angle to strike over 500 m from the trunk minus within 200 m (+ = bends toward strike)"),
    "crest_fall_m_per_km": ("crest along strike", "m per km the traced main crest falls to the south"),
    "crest_bend_deg": ("crest along strike", "deg, bearing of the crest's north half minus its south half"),
    "face_zone_slope_deg": ("face zone", "deg, median slope from crest to foot over bands of rows"),
    "cliff_drop_ns_ratio": ("face zone", "height dropped on cliff-steep (over 30 deg) cells, north third over south third"),
    "floor_widening_m": ("valley floor", "m, flat floor width of the south third minus the north third"),
    "trunk_sinuosity": ("drainage at the floor", "length of the trunk river over its straight-line distance"),
    "east_relief_m": ("zones west to east", "m, p90 minus p10 of heights in the east third"),
})


def window_rows(z):
    """New-row values for one window (geomorphon distances are added by the caller, they need the reference)."""
    r = {**band_ratios(z), **crest_marks(z), **channels(z), **cliff_and_lowland(z), **directional_rows(z)}
    r.pop(LOWLAND_RELIEF_DROPPED)
    return r


def _med(v):
    v = [x for x in v if x is not None and np.isfinite(x)]
    return float(np.median(v)) if v else float("nan")


def _geom_sub_distances(z, ref):
    """Per sub-window distance to the reference histogram, per radius, using one label map per radius."""
    s = m.SUB_M // m.CELL
    n0, n1 = z.shape
    rs, cs = (0, n0 - s), (0, n1 - s)
    origins = [(r, c) for r in rs for c in cs] + [((n0 - s) // 2, (n1 - s) // 2)]
    out = {}
    for rad in GEOM_RADII:
        g = geomorphons(z, rad)
        out[f"geomorphon_distance_r{rad}"] = [tv(geom_hist(g[r:r + s, c:c + s]), np.asarray(ref[str(rad)])) for r, c in origins]
    return out


def raw_rows(z, ref):
    """{row: [value per sub-window]} for the new rows, and {row: value} for the existing checker's rows (already medians)."""
    subs = [window_rows(w) for w in m.subwindows(z)]
    new = {k: [w[k] for w in subs] for k in subs[0]}
    new.update(_geom_sub_distances(z, ref))
    new[f"profile_repeat_{WHOLE_REPEAT_M}m"] = [float(np.median(repeat_instances(z, WHOLE_REPEAT_M)))]  # whole window: one value
    old = {f"{el} {k}": v for el, d in m.summarise(m.measure_field(z))["attributes"].items() for k, v in d.items()}
    return new, old


def load_ranges():
    return json.loads(RANGES.read_text(encoding="utf-8"))


def check(z, cell=CELL):
    """Row name -> {"value", "lo", "hi", "pass"}. A NaN value fails (the feature was not found); a row whose C3 range is
    "none" (lo = hi = None) passes only on NaN."""
    z = np.asarray(z, float)
    if cell != CELL:
        z = m.to_20m(z, cell)
    rg = load_ranges()
    new, old = raw_rows(z, rg["geomorphon_reference"])
    vals = {**{k: _med(v) for k, v in new.items()}, **{k: (np.nan if v is None else v) for k, v in old.items()}}
    out = {}
    for name, spec in rg["rows"].items():
        v, lo, hi = vals[name], spec["lo"], spec["hi"]
        ok = (not np.isfinite(v)) if lo is None else bool(np.isfinite(v) and lo <= v <= hi)
        out[name] = {"value": v, "lo": lo, "hi": hi, "pass": ok}
    return out


def check_directional(z):
    """Only the directional rows (about 1 s, against 4 s for check): for the 40 m preview loop. Same scoring as check."""
    z = np.asarray(z, float)
    rg = load_ranges()["rows"]
    subs = [directional_rows(w) for w in m.subwindows(z)]
    vals = {k: _med([s[k] for s in subs]) for k in subs[0]}
    vals[f"profile_repeat_{WHOLE_REPEAT_M}m"] = float(np.median(repeat_instances(z, WHOLE_REPEAT_M)))
    return {k: {"value": v, "lo": rg[k]["lo"], "hi": rg[k]["hi"], "pass": bool(np.isfinite(v) and rg[k]["lo"] <= v <= rg[k]["hi"])}
            for k, v in vals.items()}


def print_table(result):
    print(f"{'row':44s}{'value':>11s}{'C3 low':>10s}{'C3 high':>10s}  verdict")
    for name, r in result.items():
        lo = "none" if r["lo"] is None else f"{r['lo']:.4g}"
        hi = "none" if r["hi"] is None else f"{r['hi']:.4g}"
        print(f"{name:44s}{r['value']:11.4g}{lo:>10s}{hi:>10s}  {'pass' if r['pass'] else 'FAIL'}")
    print(f"{sum(r['pass'] for r in result.values())} of {len(result)} rows pass")


def build_ranges():
    """C3's ranges: min to max over its five sub-windows (existing rows come from c3-ranges.schema.json, as measured by
    Tools/landforms/c3.py). Geomorphon reference = C3's whole-field histogram, saved so check() needs no C3 load."""
    from ridges.c3ref import load_c3
    c3 = load_c3()
    ref = {str(r): geom_hist(geomorphons(c3, r)).round(5).tolist() for r in GEOM_RADII}
    new, _ = raw_rows(c3, ref)
    # Leave-one-out: sub-window i is scored against C3 cells outside i, so the range is out-of-sample.
    # The other four sub-windows overlap i, so the cells outside i are used instead of their union.
    s = int(m.SUB_M // m.CELL)
    n0, n1 = c3.shape
    origins = [(r, c) for r in (0, n0 - s) for c in (0, n1 - s)] + [((n0 - s) // 2, (n1 - s) // 2)]
    for rad in GEOM_RADII:
        g = geomorphons(c3, rad)
        d = []
        for r, c in origins:
            inside = np.zeros(g.shape, bool)
            inside[r:r + s, c:c + s] = True
            d.append(tv(geom_hist(g[inside]), geom_hist(g[~inside])))
        new[f"geomorphon_distance_r{rad}"] = d
    rep = f"profile_repeat_{WHOLE_REPEAT_M}m"
    new[rep] = list(np.percentile(repeat_instances(c3, WHOLE_REPEAT_M), [10, 90]))  # many-instance rule: p10 to p90
    rows = {}
    for k, (grp, unit) in NEW_ROWS.items():
        v = [x for x in new[k] if np.isfinite(x)]
        lo = 0.0 if k.startswith("geomorphon") else min(v)
        how = (f"p10 to p90 of C3's E-W section pairs {WHOLE_REPEAT_M} m apart, whole window" if k == rep else
               f"min to max of {len(v)} sub-windows of C3 (geomorphon: leave-one-out, distance of each sub-window to the histogram of C3 cells outside it)")
        rows[k] = {"group": grp, "unit": unit, "lo": round(float(lo), 4), "hi": round(float(max(v)), 4), "how": how}
    for el, d in json.loads(C3_SCHEMA.read_text())["properties"]["attributes"]["properties"].items():
        for k, spec in d["properties"].items():
            none = spec["type"] == "null"
            rows[f"{el} {k}"] = {"group": f"existing checker, {el}", "unit": spec["description"].split(";")[0],
                                 "lo": None if none else spec["minimum"], "hi": None if none else spec["maximum"],
                                 "how": "from Resources/Schemas/landforms/c3-ranges.schema.json" + (" (C3 has no value)" if none else "")}
    RANGES.parent.mkdir(parents=True, exist_ok=True)
    RANGES.write_text(json.dumps({"cell_m": CELL, "geomorphon_reference": ref, "geomorphon_names": GEOM_NAMES, "rows": rows}, indent=1) + "\n", encoding="utf-8")
    return rows


# ---- directional and along-strike rows (C3 feature survey, Resources/Schemas/landforms/relief/c3-features.md) ----
FLAT_FLOOR_DEG = 3.0      # PLACEHOLDER: valley-floor cell = Horn slope under 3 degrees (survey's threshold)
TRUNK_M2 = 1e6            # PLACEHOLDER: trunk river = cells draining at least 1 km2 inside the window
CHANNEL_M2 = 2e4          # PLACEHOLDER: channel = cells draining at least 0.02 km2 (survey's threshold)
NEAR_M, FAR_M = 200, 500  # PLACEHOLDER: tributary cells within 200 m of the trunk vs more than 500 m from it
CREST_STEP = 5            # PLACEHOLDER: a traced crest moves at most 5 cells (100 m) sideways per row


def _strike(z):
    return (m.across_bearing(z) - 90) % 180


def _axis_angle(bearing, strike):
    """Angle 0 (along strike) to 90 (across) between a direction and the strike axis."""
    r = (np.asarray(bearing) - strike) % 180
    return np.minimum(r, 180 - r)


def anisotropy(z, lags_m=(100, 500, 1000)):
    """Across-strike over along-strike semivariance at each lag (plane removed). 1 = no direction; large = ridges copied along strike."""
    from relief.c3_features import directional_variogram
    s = _strike(z)
    _, _, v = directional_variogram(z, CELL, lags_m=lags_m, dirs=(s, s + 90))
    return {f"anisotropy_{L}m": float(v[1, j] / v[0, j]) for j, L in enumerate(lags_m)}


def repeat_instances(z, sep_m):
    """Correlation of each pair of E-W profiles (row mean removed) that lie sep_m apart north-south: 1 = copies, 0 = unrelated."""
    zz = z - z.mean(axis=1, keepdims=True)
    k = int(sep_m / CELL)
    a, b = zz[:-k], zz[k:]
    return (a * b).sum(1) / (np.sqrt((a * a).sum(1) * (b * b).sum(1)) + 1e-9)


def profile_repeat_rows(z, seps_m=(2000,)):
    """Median profile correlation at each separation (as c3_features.profile_repeat)."""
    return {f"profile_repeat_{s}m": float(np.median(repeat_instances(z, s))) for s in seps_m}


def floor_rows(z):
    """Flat-floor share, and flat width (m) per north / middle / south third of the rows (row 0 = north)."""
    flat = slope_deg(z) < FLAT_FLOOR_DEG
    w = flat.sum(1) * CELL
    t = np.array_split(w, 3)
    return {"flat_floor_share": float(flat.mean()), "flat_width_north_m": float(t[0].mean()),
            "flat_width_middle_m": float(t[1].mean()), "flat_width_south_m": float(t[2].mean())}


def zone_slopes(z):
    """Median slope (deg) of the west, middle and east thirds of the columns: rugged dip slope, apron, flat floor in C3."""
    t = np.array_split(slope_deg(z), 3, axis=1)
    return {f"slope_{k}_deg": float(np.median(a)) for k, a in zip(("west", "middle", "east"), t)}


def drainage_rows(z):
    """Trunk river angle to strike, and the bend of tributaries near it (angle far minus angle near; + = bend toward strike)."""
    from relief.c3_features import flow, slope_aspect
    s = _strike(z)
    _, acc, _, _ = flow(z, CELL)
    _, asp = slope_aspect(ndimage.gaussian_filter(z, 2), CELL)  # downslope direction of the lightly smoothed surface
    ang = _axis_angle(asp, s)
    trunk = acc >= TRUNK_M2
    nan = float("nan")
    if not trunk.any():
        return {"trunk_angle_deg": nan, "tributary_bend_deg": nan}
    d = ndimage.distance_transform_edt(~trunk) * CELL
    ch = (acc >= CHANNEL_M2) & ~trunk
    near, far = ch & (d < NEAR_M), ch & (d > FAR_M)
    bend = float(np.median(ang[far]) - np.median(ang[near])) if near.sum() > 20 and far.sum() > 20 else nan
    return {"trunk_angle_deg": float(np.median(ang[trunk])), "tributary_bend_deg": bend}


def crest_trace(z):
    """Main crest traced from the highest cell north and south, each row moving at most CREST_STEP cells. Returns (rows, cols)."""
    r0, c0 = np.unravel_index(np.argmax(z), z.shape)
    cols = np.zeros(z.shape[0], int)
    cols[r0] = c0
    for rng in (range(r0 - 1, -1, -1), range(r0 + 1, z.shape[0])):
        c = c0
        for r in rng:
            lo = max(c - CREST_STEP, 0)
            c = lo + int(np.argmax(z[r, lo:c + CREST_STEP + 1]))
            cols[r] = c
    return np.arange(z.shape[0]), cols


def crest_rows(z):
    """Traced main crest: fall to the south (m per km, + = lower to the south) and bend (deg, bearing of its north half minus its south half)."""
    rows, cols = crest_trace(z)
    north = (z.shape[0] - 1 - rows) * CELL / 1000      # km north of the window's south edge
    east = cols * CELL / 1000
    h = z[rows, cols]
    half = z.shape[0] // 2
    bearing = lambda sl: float(np.degrees(np.arctan(np.polyfit(north[sl], east[sl], 1)[0])))
    return {"crest_fall_m_per_km": float(np.polyfit(north, h, 1)[0]),
            "crest_bend_deg": bearing(slice(0, half)) - bearing(slice(half, None))}


# Measured but dropped after the separation test (pass generator Seed 42 and iteration 10; see c3-features.md):
DIRECTIONAL_DROPPED = ("anisotropy_1000m", "flat_width_north_m", "slope_west_deg", "slope_middle_deg",
                       "face_zone_width_ns_ratio", "west_ledges_per_km")  # last two: generator Seed 42 and iteration 10 both pass
WHOLE_REPEAT_M = 3000     # a 3 km profile separation needs the whole 4 km window; its C3 range is p10-p90 of the profile pairs


BAND_ROWS = 10           # PLACEHOLDER: E-W row bands of 10 rows (200 m)
FOOT_DEG, FOOT_RUN = 5.0, 5   # PLACEHOLDER: face foot = first cell where the band slope stays under 5 deg for 5 cells
CLIFF_DEG = 30.0          # PLACEHOLDER: cliff = slope steeper than 30 degrees
LEDGE_DEG = 20.0          # PLACEHOLDER: ledge = slope peak over 20 degrees


def _thirds_ratio(v):
    t = np.array_split(np.asarray(v, float), 3)
    s = t[2].mean()
    return float(t[0].mean() / s) if s else float("nan")


def zone_rows(z):
    """Missing-zone rows: width and slope of the west-facing face, cliff drop, floor widening, trunk wiggle, west ledges, east relief."""
    from relief.c3_features import flow
    n0, n1 = z.shape
    nan = float("nan")
    # face zone per band of rows: crest in the west 3/4, foot where the band slope stays flat
    widths, slopes = [], []
    for b in range(0, n0 - BAND_ROWS + 1, BAND_ROWS):
        p = z[b:b + BAND_ROWS].mean(0)
        c = int(np.argmax(p[:n1 * 3 // 4]))
        sl = np.degrees(np.arctan(-np.diff(p) / CELL))   # + = falls to the east
        foot = next((j for j in range(c, n1 - FOOT_RUN) if np.all(np.abs(sl[j:j + FOOT_RUN]) < FOOT_DEG)), None)
        if foot is not None and foot > c:
            widths.append((foot - c) * CELL)
            slopes.append(np.degrees(np.arctan((p[c] - p[foot]) / ((foot - c) * CELL))))
        else:
            widths.append(nan); slopes.append(nan)
    wt = np.array_split(np.array(widths), 3)
    wn, ws = np.nanmean(wt[0]), np.nanmean(wt[2])
    # cliff drop per row, east of the crest to the foot
    s_row = np.degrees(np.arctan(np.abs(np.gradient(z, CELL, axis=1))))
    drop = np.zeros(n0)
    for r in range(n0):
        c = int(np.argmax(z[r, :n1 * 3 // 4]))
        sl = -np.diff(z[r]) / CELL
        foot = next((j for j in range(c, n1 - FOOT_RUN) if np.all(np.abs(np.degrees(np.arctan(sl[j:j + FOOT_RUN]))) < FOOT_DEG)), n1 - 1)
        idx = [j for j in range(c, foot) if s_row[r, j] > CLIFF_DEG]
        drop[r] = z[r, idx[0]] - z[r, idx[-1]] if len(idx) > 1 else 0.0
    # floor widening
    fw = (slope_deg(z) < FLAT_FLOOR_DEG).sum(1) * CELL
    ft = np.array_split(fw, 3)
    # trunk sinuosity: follow the D8 receiver from the north-most trunk cell
    _, acc, rec, _ = flow(z, CELL)
    tr = acc >= TRUNK_M2
    sin = nan
    if tr.any():
        nb = [(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1)]
        rr, cc = np.nonzero(tr)
        i = np.lexsort((-acc[rr, cc], rr))[0]
        r, c = int(rr[i]), int(cc[i])
        r0, c0, length = r, c, 0.0
        while rec[r, c] >= 0:
            dr, dc = nb[rec[r, c]]
            r, c = r + dr, c + dc
            length += CELL * np.hypot(dr, dc)
            if not (0 < r < n0 - 1 and 0 < c < n1 - 1):
                break
        straight = CELL * np.hypot(r - r0, c - c0)
        sin = float(length / straight) if length >= 1000 and straight > 0 else nan
    # west ledges per km of row
    sw = s_row[:, :n1 // 3]
    led = [find_peaks(row, height=LEDGE_DEG, distance=3)[0].size / (sw.shape[1] * CELL / 1000) for row in sw]
    ez = z[:, n1 * 2 // 3:]
    return {"face_zone_width_ns_ratio": float(wn / ws) if ws else nan,
            "face_zone_slope_deg": float(np.nanmedian(slopes)) if np.isfinite(slopes).any() else nan,
            "cliff_drop_ns_ratio": _thirds_ratio(drop),
            "floor_widening_m": float(ft[2].mean() - ft[0].mean()),
            "trunk_sinuosity": sin,
            "west_ledges_per_km": float(np.median(led)),
            "east_relief_m": float(np.percentile(ez, 90) - np.percentile(ez, 10))}


def directional_rows(z):
    r = {**anisotropy(z), **profile_repeat_rows(z), **floor_rows(z), **zone_slopes(z), **drainage_rows(z), **crest_rows(z), **zone_rows(z)}
    for k in DIRECTIONAL_DROPPED:
        r.pop(k)
    return r


# ---- the four fields the separation table compares ----
def smooth_field(c3):
    """C3 low-passed with a Gaussian of sigma 6 cells (120 m): C3's large shape, none of its small detail."""
    return ndimage.gaussian_filter(c3, 6)


def noise_field(c3, seed=1):
    """Plain noise: random-phase field with amplitude falling as 1/k^1.5 (smooth-ish, no structure), scaled to C3's mean and spread."""
    n = c3.shape[0]
    f = np.fft.fftfreq(n)
    k = np.hypot(*np.meshgrid(f, f))
    k[0, 0] = 1
    z = np.fft.ifft2(np.fft.fft2(np.random.default_rng(seed).standard_normal((n, n))) / k ** 1.5).real
    return (z - z.mean()) / z.std() * c3.std() + c3.mean()


GEN42_REJECTED = ROOT / "Tools" / "data" / "relief_out" / "schema" / "gen42_rejected_heightfield.png"  # frozen copy of the two-ridge generator the author rejected


def reference_fields():
    from PIL import Image
    from ridges.c3ref import load_c3
    c3 = load_c3()
    it10 = m.load_tif(ROOT / "Tools" / "data" / "ridges_out" / "best" / "heightfield.tif")[:c3.shape[0], :c3.shape[1]]  # file is 201 x 201; drop last row and column
    comb = np.flipud(np.load(ROOT / "Tools" / "data" / "ridges_out" / "traced_7_erosion" / "z_eroded.npy"))[1:c3.shape[0] + 1, :c3.shape[1]]  # round 2's Landlab comb; same crop as ridges.spacing_check
    gen = np.flipud(np.asarray(Image.open(GEN42_REJECTED)).astype(float) / 65535 * 1000.0)[:c3.shape[0], :c3.shape[1]]  # 201 x 201, row 0 south
    return {"C3": c3, "iteration 10": it10, "smooth": smooth_field(c3), "noise": noise_field(c3), "comb (round 2)": comb, "generator Seed 42": gen}


def separation(fields=None):
    """Run check on each field. Returns (results, markdown table)."""
    res = {n: check(z) for n, z in (fields or reference_fields()).items()}
    names = list(res)
    lines = ["| row | C3 range | " + " | ".join(f"{n} value" for n in names) + " | fails |", "|---|---|" + "---|" * (len(names) + 1)]
    for row in res["C3"]:
        r0 = res["C3"][row]
        rng = "none" if r0["lo"] is None else f"{r0['lo']:.4g} to {r0['hi']:.4g}"
        cells = " | ".join(f"{res[n][row]['value']:.4g}" for n in names)
        fails = ", ".join(n for n in names[1:] if not res[n][row]["pass"]) or "-"
        lines.append(f"| {row} | {rng} | {cells} | {fails} |")
    return res, "\n".join(lines)


if __name__ == "__main__":
    out = ROOT / "Tools" / "data" / "relief_out" / "schema"
    if sys.argv[1:] == ["build"]:
        build_ranges()
        print("wrote", RANGES)
    else:
        res, table = separation()
        out.mkdir(parents=True, exist_ok=True)
        (out / "separation.md").write_text(table + "\n", encoding="utf-8")
        (out / "separation.json").write_text(json.dumps(res, indent=1, default=float), encoding="utf-8")
        print(table)
