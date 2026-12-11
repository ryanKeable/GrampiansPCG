"""Landform checker, first slice: measure E1, E2, E3, E8, E9 on any heightfield at 20 m.

Methods are in Resources/Schemas/landforms/elements.md. Reused from Tools/dem_stats.py: Horn slope, ridge spacing,
drainage density, relief, hypsometry, the over-45-degree share, coarsen. New here: crest tracing, face finding,
crest sharpness, stream bearing, headwater share, high-ground mask.
Every constant marked PLACEHOLDER is a rough method setting, not tuned to any result.
"""
import sys
from pathlib import Path

import numpy as np
import rasterio
from scipy import ndimage

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import dem_stats as ds  # noqa: E402

CELL = ds.SIM_CELL_M
SUB_M = 3000            # whole-window attributes: five 3 x 3 km sub-windows (four corners plus centre)
HALF_PROFILE = 5        # PLACEHOLDER: crest = highest cell within +-5 cells (100 m) across the ridge
MIN_PROMINENCE_M = 20   # PLACEHOLDER: and at least 20 m above both profile ends
MIN_CREST_CELLS = 5     # PLACEHOLDER: shortest crest line kept
FACE_OFFSETS = (2, 3, 4)  # cells from the crest where face slope is read (40 to 80 m)
SHARP_DROP_M = 20       # elements.md: width of the zone within 20 m of crest height
HIGH_PCT = 75           # PLACEHOLDER: high ground is above this height percentile of the window
HIGH_MAX_SLOPE_PCT = 15  # PLACEHOLDER: and flatter than this (Horn percent)
HIGH_MIN_CELLS = 100    # PLACEHOLDER: and in a connected patch of at least 4 ha
MIN_CRESTS_FOR_SPREAD = 3

PAD = 4                 # PLACEHOLDER: zero-pad the spectrum to 4 x the window width before taking the peak
FACE_HALF_ANGLE = 45    # PLACEHOLDER: a cell faces the dip (or against it) if its downslope is within 45 deg of that axis

WHOLE = {  # attribute -> (element, unit)
    "strike_deg": ("E1", "deg from north, -90 to 90"),
    "against_dip_median_slope_deg": ("E1", "deg, median Horn slope of cells facing against the dip (east in C3)"),
    "against_dip_area_percent": ("E1", "% of window cells facing against the dip"),
    "with_dip_median_slope_deg": ("E1", "deg, median Horn slope of cells facing with the dip (west in C3)"),
    "with_dip_area_percent": ("E1", "% of window cells facing with the dip"),
    "asymmetry": ("E1", "against-dip median slope / with-dip median slope"),
    "crest_height_min_m": ("E1", "m"), "crest_height_median_m": ("E1", "m"), "crest_height_max_m": ("E1", "m"),
    "band_spacing_m": ("E2", "m"), "local_relief_m": ("E2", "m"),
    "valley_floor_slope_deg": ("E2", "deg"), "hypsometric_integral": ("E2", "0 to 1"),
    "hogback_share_percent": ("E3", "% of cells"), "block_tilt_contrast_deg": ("E3", "deg, p90 minus p10"),
    "drainage_density_km_per_km2": ("E8", "km/km2"), "stream_bearing_vs_strike_deg": ("E8", "deg, 0 to 90"),
    "headwater_above_median_share": ("E8", "0 to 1"),
    "top_slope_deg": ("E9", "deg"), "high_ground_share_percent": ("E9", "% of cells"),
}
INSTANCE = {  # one value per traced crest; the field's value is the median
    "crest_sharpness_m": ("E3", "m"),
}


def load_tif(path):
    """Heightfield at 20 m from a GeoTIFF. A 10 m file is averaged 2 x 2; other cell sizes are refused."""
    with rasterio.open(path) as src:
        cell, z = src.res[0], src.read(1, masked=True)
    assert not np.ma.is_masked(z), "nodata in heightfield"
    return to_20m(np.asarray(z.filled(np.nan), dtype="float64"), cell)


def to_20m(z, cell):
    if cell == CELL:
        return z
    if CELL % cell == 0:
        f = round(CELL / cell)
        n = z.shape[0] // f * f, z.shape[1] // f * f
        return ds.coarsen(z[:n[0], :n[1]], f)
    raise ValueError(f"cell size {cell} m cannot be brought to {CELL} m")


def horn_gradient(z):
    """(east, north) gradient (rise per m) by the Horn 3x3 kernel as in dem_stats.horn_slope_percent. Edge ring dropped."""
    a, b, c = z[:-2, :-2], z[:-2, 1:-1], z[:-2, 2:]
    d, f = z[1:-1, :-2], z[1:-1, 2:]
    g, h, i = z[2:, :-2], z[2:, 1:-1], z[2:, 2:]
    east = ((c + 2 * f + i) - (a + 2 * d + g)) / (8 * CELL)
    south = ((g + 2 * h + i) - (a + 2 * b + c)) / (8 * CELL)
    return east, -south


def across_bearing(z):
    """Across-ridge bearing (deg from north, 0 to 180) from the gradient structure tensor: the dominant gradient axis."""
    ge, gn = horn_gradient(z)
    theta = 0.5 * np.degrees(np.arctan2(2 * (ge * gn).mean(), (ge * ge).mean() - (gn * gn).mean()))
    return float((90 - theta) % 180)


def band_spacing(z):
    """Dominant wavelength (m) of the plane-removed, Hann-windowed spectrum, zero-padded PAD x, peak within dem_stats' range."""
    n = z.shape[0]
    yy, xx = np.mgrid[0:n, 0:n]
    A = np.c_[xx.ravel(), yy.ravel(), np.ones(n * n)]
    zd = (z - (A @ np.linalg.lstsq(A, z.ravel(), rcond=None)[0]).reshape(n, n)) * np.outer(np.hanning(n), np.hanning(n))
    power = np.abs(np.fft.fftshift(np.fft.fft2(zd, s=(PAD * n, PAD * n)))) ** 2
    f = np.fft.fftshift(np.fft.fftfreq(PAD * n, d=CELL))
    k = np.hypot(*np.meshgrid(f, f))
    with np.errstate(divide="ignore"):
        wl = 1 / k
    lo, hi = ds.RIDGE_WAVELENGTH_RANGE_M
    return float(wl.ravel()[np.argmax(np.where((wl >= lo) & (wl <= hi), power, 0))])


def facing_stats(z, across):
    """Slope by facing direction. Dip direction = the across-ridge direction pointing west; with-dip cells face within
    FACE_HALF_ANGLE of it, against-dip cells face within that angle of the opposite. Shares are of all window cells."""
    ge, gn = horn_gradient(z)
    mag = np.hypot(ge, gn)
    cos = (ge * np.sin(np.radians(across)) + gn * np.cos(np.radians(across))) / np.where(mag > 0, mag, np.inf)
    slope = np.degrees(np.arctan(mag))
    lim = np.cos(np.radians(FACE_HALF_ANGLE))
    out = {}
    for name, mask in (("with_dip", cos >= lim), ("against_dip", cos <= -lim)):
        out[f"{name}_median_slope_deg"] = float(np.median(slope[mask])) if mask.any() else float("nan")
        out[f"{name}_area_percent"] = float(mask.mean() * 100)
    w, a = out["with_dip_median_slope_deg"], out["against_dip_median_slope_deg"]
    out["asymmetry"] = a / w if np.isfinite(a) and np.isfinite(w) and w > 0 else float("nan")
    return out


def _sample(z, rows, cols):
    return ndimage.map_coordinates(z, [rows, cols], order=1, mode="nearest")


def trace_crests(z, bearing):
    """Crest lines across a ridge direction. Returns (list of crests, slope_deg padded to z's shape).
    Each crest: dict(rows, cols, heights, scarp_deg, dip_deg, sharpness_m)."""
    ux, uy = np.sin(np.radians(bearing)), np.cos(np.radians(bearing))  # across-ridge, east and north
    rr, cc = np.mgrid[:z.shape[0], :z.shape[1]].astype(float)
    prof = np.stack([_sample(z, rr - uy * o, cc + ux * o) for o in range(-HALF_PROFILE, HALF_PROFILE + 1)])
    zc = prof[HALF_PROFILE]
    is_crest = (zc >= prof.max(axis=0)) & (zc - np.maximum(prof[0], prof[-1]) >= MIN_PROMINENCE_M)
    is_crest[:HALF_PROFILE] = is_crest[-HALF_PROFILE:] = False
    is_crest[:, :HALF_PROFILE] = is_crest[:, -HALF_PROFILE:] = False
    slope = np.full(z.shape, np.nan)
    slope[1:-1, 1:-1] = np.degrees(np.arctan(ds.horn_slope_percent(z, CELL) / 100))
    lab, n = ndimage.label(is_crest, structure=np.ones((3, 3)))
    crests = []
    fine = np.arange(-HALF_PROFILE, HALF_PROFILE + 0.01, 0.25)
    for i in range(1, n + 1):
        r, c = np.nonzero(lab == i)
        if r.size < MIN_CREST_CELLS:
            continue
        def face(sign):
            v = [slope[np.clip(np.round(r - uy * sign * k).astype(int), 0, z.shape[0] - 1),
                       np.clip(np.round(c + ux * sign * k).astype(int), 0, z.shape[1] - 1)] for k in FACE_OFFSETS]
            return float(np.nanmedian(np.concatenate(v)))
        widths = []
        for rj, cj in zip(r, c):  # width of the run around the crest that stays within SHARP_DROP_M of it
            p = _sample(z, rj - uy * fine, cj + ux * fine)
            mid = len(fine) // 2
            ok = p >= p[mid] - SHARP_DROP_M
            lo = mid
            while lo > 0 and ok[lo - 1]:
                lo -= 1
            hi = mid
            while hi < len(ok) - 1 and ok[hi + 1]:
                hi += 1
            widths.append((fine[hi] - fine[lo]) * CELL)
        crests.append({"rows": r, "cols": c, "heights": z[r, c], "scarp_deg": face(+1), "dip_deg": face(-1),
                       "sharpness_m": float(np.median(widths))})
    return crests, slope


def route(z):
    """Landlab D8 as in dem_stats.drainage_density. Returns (stream_mask, source_mask, bearing_of_each_stream_cell)."""
    from landlab import RasterModelGrid
    from landlab.components import DepressionFinderAndRouter, FlowAccumulator
    g = RasterModelGrid(z.shape, xy_spacing=CELL)
    g.add_field("topographic__elevation", np.flipud(z).ravel(), at="node")
    FlowAccumulator(g, flow_director="D8", depression_finder=DepressionFinderAndRouter).run_one_step()
    rec = g.at_node["flow__receiver_node"]
    nodes = np.arange(g.number_of_nodes)
    chan = (g.at_node["drainage_area"] >= ds.CHANNEL_AREA_M2) & (rec != nodes)
    has_donor = np.zeros(nodes.size, bool)
    has_donor[rec[chan]] = True
    dx = g.x_of_node[rec] - g.x_of_node
    dy = g.y_of_node[rec] - g.y_of_node
    zf = np.flipud(z).ravel()
    return chan, chan & ~has_donor, np.degrees(np.arctan2(dx, dy)), zf


def axial_diff_deg(bearings, strike):
    """Angle (0 to 90) between the mean stream axis and strike. Axes, so east and west flow count alike."""
    a = np.radians(2 * np.asarray(bearings))
    mean_axis = np.degrees(np.arctan2(np.sin(a).mean(), np.cos(a).mean())) / 2
    d = abs(mean_axis - strike) % 180
    return float(min(d, 180 - d))


def _pct(a, q):
    return float(np.percentile(a, q))


def measure_window(z, bearing=None):
    """Whole-window attributes of one square window (values, NaN where undefined). bearing: across-ridge bearing to trace
    along; None measures it (the strike-frame gate passes 90, landforms/gate.py). Extra keys "crests" and "crest_sharpness_m"
    are for gate.py; measure_field reads only WHOLE."""
    st, _, slope_deg = ds.measure(z, CELL)
    wl = band_spacing(z)
    bearing = across_bearing(z) if bearing is None else bearing
    strike = (bearing - 90 + 90) % 180 - 90
    crests, slope_full = trace_crests(z, bearing)
    heights = np.concatenate([c["heights"] for c in crests]) if crests else np.array([np.nan])
    dips = [c["dip_deg"] for c in crests]
    zin = z[1:-1, 1:-1]
    low = zin < np.median(z)
    chan, src, bear, zf = route(z)
    high = zin >= np.percentile(z, HIGH_PCT)
    flat = np.tan(np.radians(slope_deg)) * 100 <= HIGH_MAX_SLOPE_PCT
    lab, n = ndimage.label(high & flat)
    sizes = ndimage.sum(np.ones_like(lab), lab, range(1, n + 1))
    mask = np.isin(lab, 1 + np.nonzero(sizes >= HIGH_MIN_CELLS)[0])
    nan = float("nan")
    return {
        "strike_deg": strike, **facing_stats(z, bearing),
        "crest_height_min_m": float(np.min(heights)), "crest_height_median_m": float(np.median(heights)),
        "crest_height_max_m": float(np.max(heights)),
        "band_spacing_m": wl, "local_relief_m": st["relief_m"]["p95_minus_p5"],
        "valley_floor_slope_deg": float(np.median(slope_deg[low])),
        "hypsometric_integral": st["hypsometry"]["hypsometric_integral"],
        "hogback_share_percent": st["slope"]["share_over_45_deg_percent"],
        "block_tilt_contrast_deg": _pct(dips, 90) - _pct(dips, 10) if len(dips) >= MIN_CRESTS_FOR_SPREAD else nan,
        "drainage_density_km_per_km2": st["drainage_density_km_per_km2"],
        "stream_bearing_vs_strike_deg": axial_diff_deg(bear[chan], strike) if chan.any() else nan,
        "headwater_above_median_share": float((zf[src] > np.median(z)).mean()) if src.any() else nan,
        "top_slope_deg": float(np.median(slope_deg[mask])) if mask.any() else nan,
        "high_ground_share_percent": float(mask.mean() * 100),
        "crests": crests, "crest_sharpness_m": float(np.median([c["sharpness_m"] for c in crests])) if crests else nan,
    }


def subwindows(z):
    """Five 3 x 3 km sub-windows: four corners plus centre."""
    s = SUB_M // CELL
    n0, n1 = z.shape
    assert n0 >= s and n1 >= s, "heightfield smaller than 3 km"
    rs, cs = (0, n0 - s), (0, n1 - s)
    origins = [(r, c) for r in rs for c in cs] + [((n0 - s) // 2, (n1 - s) // 2)]
    return [z[r:r + s, c:c + s] for r, c in origins]


def measure_field(z):
    """Everything for one heightfield at 20 m: whole-window values per sub-window, instance values over the field."""
    subs = [measure_window(w) for w in subwindows(z)]
    crests, _ = trace_crests(z, across_bearing(z))
    inst = {"crest_sharpness_m": [c["sharpness_m"] for c in crests]}
    return {"subwindows": {k: [s[k] for s in subs] for k in WHOLE}, "instances": inst}


def _num(x):
    return None if x is None or not np.isfinite(x) else round(float(x), 4)


def summarise(raw):
    """JSON of attribute values (the part the schema checks) plus the detail behind them."""
    attrs = {}
    for k, (el, _) in WHOLE.items():
        v = [x for x in raw["subwindows"][k] if np.isfinite(x)]
        attrs.setdefault(el, {})[k] = _num(np.median(v)) if v else None
    for k, (el, _) in INSTANCE.items():
        v = raw["instances"][k]
        attrs.setdefault(el, {})[k] = _num(np.median(v)) if v else None
    detail = {"subwindow_values": {k: [_num(x) for x in v] for k, v in raw["subwindows"].items()},
              "instance_count": {k: len(v) for k, v in raw["instances"].items()},
              "instance_p10_p90": {k: [_num(_pct(v, 10)), _num(_pct(v, 90))] if v else None
                                   for k, v in raw["instances"].items()}}
    return {"cell_m": CELL, "attributes": attrs, "detail": detail}
