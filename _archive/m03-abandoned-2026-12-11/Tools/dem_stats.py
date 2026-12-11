"""Measure the real terrain of window A (Mount William ridge) from the Vicmap 10 m DEM.

Run: Tools/.venv/Scripts/python.exe Tools/dem_stats.py
Also holds texture_bands(), shared with the calibrate scripts.
Writes: Tools/data/window_a_stats.json, Resources/Docs/Visuals/window-a-hypsometry-slope.svg,
        Tools/data/window_c3_stats.json (every statistic, tuning window C3), Tools/data/tuning.json (C3, tuning
        statistics only), Tools/data/check.json (check statistics, A and the candidates except C3) and Tools/data/windows_candidates.json (every statistic, candidates).
Output is deterministic: running twice gives identical files.
Tuning window (author, 2026-11-18): C3, not A. A joins the check band; C3 leaves it. A stays measured (window_a_stats.json is unchanged).
This script only measures. Which statistics tune the simulation is decided in the calibration-method card.
"""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import rasterio
from rasterio.warp import transform as warp_transform

ROOT = Path(__file__).resolve().parent.parent
DEM = ROOT / "Tools" / "data" / "grampians_clip_dem10m.tif"
OUT_JSON = ROOT / "Tools" / "data" / "window_a_stats.json"
OUT_TUNING = ROOT / "Tools" / "data" / "tuning.json"
OUT_CHECK = ROOT / "Tools" / "data" / "check.json"
OUT_TUNING_FULL = ROOT / "Tools" / "data" / "window_c3_stats.json"
OUT_CANDIDATES = ROOT / "Tools" / "data" / "windows_candidates.json"
OUT_SVG = ROOT / "Resources" / "Docs" / "Visuals" / "window-a-hypsometry-slope.svg"

# Window A: centre from the M02 topography doc (37.300 S, 142.580 E), 4 x 4 km.
CENTRE_LAT, CENTRE_LON = -37.300, 142.580
HALF_SIZE_M = 2000
# Method choices. Both are starting values, `unverified`; calibration-method may change them.
CHANNEL_AREA_M2 = 100_000  # a cell is a "stream" if 0.1 km2 or more drains through it
RIDGE_WAVELENGTH_RANGE_M = (100, 2000)
HYPSO_BIN_M = 50
TILE_CELLS = 400  # 4 km at 10 m
# Candidate rule (calibration-windows doc): non-overlapping 4 km tiles of the clip, none touching nodata or A,
# relief (p95 minus p5) at least half of A's, then 5 picked at slope-rank quantiles 0, .25, .5, .75, 1.
MIN_RELIEF_FRACTION_OF_A = 0.5
N_CANDIDATES = 5
# Ridge-country floor (author, 2026-11-18): quantile picks below this median slope are dropped, and the steepest
# unused eligible tile is added as C6, so the band leans dramatic.
MIN_MEDIAN_SLOPE_PERCENT = 10

TUNING_WINDOW = "C3"  # valley floor plus cliffs: wider height range than A (author, 2026-11-18)

ATTRIBUTION = ("Vicmap Elevation 10 m DEM, State of Victoria, licensed CC BY 4.0 "
               "(https://creativecommons.org/licenses/by/4.0/). Attribution wording unverified.")


def r(x, n=3):
    return round(float(x), n)


def horn_slope_percent(z, cell):
    """Slope (rise/run x 100) by the Horn 3x3 method, as GDAL and QGIS do. Edge ring dropped."""
    a, b, c = z[:-2, :-2], z[:-2, 1:-1], z[:-2, 2:]
    d, f = z[1:-1, :-2], z[1:-1, 2:]
    g, h, i = z[2:, :-2], z[2:, 1:-1], z[2:, 2:]
    dzdx = ((c + 2 * f + i) - (a + 2 * d + g)) / (8 * cell)
    dzdy = ((g + 2 * h + i) - (a + 2 * b + c)) / (8 * cell)
    return np.hypot(dzdx, dzdy) * 100


def ridge_spacing(z, cell):
    """Dominant wavelength (m) and across-ridge bearing (deg from north) from the 2D power spectrum."""
    n = z.shape[0]
    yy, xx = np.mgrid[0:n, 0:n]
    A = np.c_[xx.ravel(), yy.ravel(), np.ones(n * n)]
    plane = A @ np.linalg.lstsq(A, z.ravel(), rcond=None)[0]
    zd = (z - plane.reshape(n, n)) * np.outer(np.hanning(n), np.hanning(n))
    power = np.abs(np.fft.fftshift(np.fft.fft2(zd))) ** 2
    f = np.fft.fftshift(np.fft.fftfreq(n, d=cell))
    fx, fy = np.meshgrid(f, f)  # fy grows with row index, i.e. southward
    k = np.hypot(fx, fy)
    with np.errstate(divide="ignore"):
        wl = 1 / k
    ok = (wl >= RIDGE_WAVELENGTH_RANGE_M[0]) & (wl <= RIDGE_WAVELENGTH_RANGE_M[1])
    idx = np.argmax(np.where(ok, power, 0))
    bearing = np.degrees(np.arctan2(fx.ravel()[idx], -fy.ravel()[idx])) % 180
    return float(wl.ravel()[idx]), float(bearing)


def drainage_density(z, cell):
    """km of stream per km2, using Landlab D8 flow routing with pits filled."""
    from landlab import RasterModelGrid
    from landlab.components import DepressionFinderAndRouter, FlowAccumulator

    grid = RasterModelGrid(z.shape, xy_spacing=cell)
    grid.add_field("topographic__elevation", np.flipud(z).ravel(), at="node")  # landlab row 0 = south
    fa = FlowAccumulator(grid, flow_director="D8", depression_finder=DepressionFinderAndRouter)
    fa.run_one_step()
    area = grid.at_node["drainage_area"]
    rec = grid.at_node["flow__receiver_node"]
    nodes = np.arange(grid.number_of_nodes)
    chan = (area >= CHANNEL_AREA_M2) & (rec != nodes)
    length = np.hypot(grid.x_of_node[chan] - grid.x_of_node[rec[chan]],
                      grid.y_of_node[chan] - grid.y_of_node[rec[chan]]).sum()
    return float(length / 1000 / (z.shape[0] * z.shape[1] * cell**2 / 1e6))


TEXTURE_BANDS_M = {"50-200 m": (50, 200), "200-1000 m": (200, 1000)}  # 20-50 m dropped: 20 m cells cannot show it
SIM_CELL_M = 20  # the sim's cell (Tools/sim/consts.py CELL); tuning stats are measured on C3 averaged to it


def coarsen(z, f):
    """Average f x f blocks of cells."""
    return z.reshape(z.shape[0] // f, f, z.shape[1] // f, f).mean(axis=(1, 3))


def psd_radial(z, cell):
    """Radially averaged power spectrum of a plane-removed, Hann-windowed square field. Returns wavelength (m), power."""
    n = z.shape[0]
    yy, xx = np.mgrid[:n, :n]
    A = np.c_[xx.ravel(), yy.ravel(), np.ones(n * n)]
    zz = z.ravel() - A @ np.linalg.lstsq(A, z.ravel(), rcond=None)[0]
    w = np.outer(np.hanning(n), np.hanning(n))
    P = np.abs(np.fft.fftshift(np.fft.fft2(zz.reshape(n, n) * w))) ** 2
    f = np.fft.fftshift(np.fft.fftfreq(n, cell))
    fr = np.hypot(*np.meshgrid(f, f))
    edges = np.logspace(np.log10(1 / (n * cell)), np.log10(0.5 / cell), 30)
    idx = np.digitize(fr.ravel(), edges)
    p = np.array([P.ravel()[idx == i].mean() if (idx == i).any() else np.nan for i in range(1, len(edges))])
    fc = np.sqrt(edges[1:] * edges[:-1])
    return 1 / fc, p


def band_power(wl, p, lo, hi):
    m = (wl >= lo) & (wl < hi)
    return float(np.nansum(p[m]))


def texture_bands(z, cell):
    """Detail power in three feature-size bands (wavelength ranges, m). Raw power: compare as a sim/real ratio."""
    wl, p = psd_radial(z, cell)
    return {name: band_power(wl, p, lo, hi) for name, (lo, hi) in TEXTURE_BANDS_M.items()}


def self_check():
    """A plane rising 1 m per 10 m cell in x has slope 10%."""
    plane = np.tile(np.arange(20.0), (20, 1))
    s = horn_slope_percent(plane, 10)
    assert np.allclose(s, 10.0), s


def measure(z, cell):
    """Every statistic for one square window. Same methods for every window, A included."""
    slope = horn_slope_percent(z, cell)
    slope_deg = np.degrees(np.arctan(slope / 100))
    edges = np.arange(np.floor(z.min() / HYPSO_BIN_M) * HYPSO_BIN_M, z.max() + HYPSO_BIN_M, HYPSO_BIN_M)
    counts, _ = np.histogram(z, bins=edges)
    wl, bearing = ridge_spacing(z, cell)
    p = {q: np.percentile(z, q) for q in (5, 25, 50, 75, 95)}
    stats = {
        "height_m": {"min": r(z.min()), "max": r(z.max()), "mean": r(z.mean()),
                     **{f"p{q}": r(v) for q, v in p.items()}},
        "relief_m": {"max_minus_min": r(z.max() - z.min()), "p95_minus_p5": r(p[95] - p[5])},
        "hypsometry": {"bin_m": HYPSO_BIN_M,
                       "bin_lower_edges_m": [r(e, 1) for e in edges[:-1]],
                       "area_share": [r(c / counts.sum(), 5) for c in counts],
                       "hypsometric_integral": r((z.mean() - z.min()) / (z.max() - z.min()), 4)},
        "slope": {"median_percent": r(np.median(slope)), "median_degrees": r(np.median(slope_deg)),
                  "share_over_45_deg_percent": r((slope_deg > 45).mean() * 100),
                  "percentiles_deg": {f"p{q}": r(np.percentile(slope_deg, q)) for q in (10, 50, 90, 99)}},
        "ridge_spacing": {"dominant_wavelength_m": r(wl, 1), "across_ridge_bearing_deg": r(bearing, 1)},
        "drainage_density_km_per_km2": r(drainage_density(z, cell), 4),
    }
    return stats, slope.shape, slope_deg


def check_stats(st):
    """The held-back set. Ridge bearing is a dial input, not a score, so it is left out."""
    return {"ridge_spacing_m": st["ridge_spacing"]["dominant_wavelength_m"],
            "drainage_density_km_per_km2": st["drainage_density_km_per_km2"],
            "share_over_45_deg_percent": st["slope"]["share_over_45_deg_percent"]}


def tuning_stats(st):
    sl = st["slope"]
    return {"height_m": st["height_m"], "relief_m": st["relief_m"], "hypsometry": st["hypsometry"],
            "slope": {"median_percent": sl["median_percent"], "median_degrees": sl["median_degrees"],
                      "percentiles_deg": sl["percentiles_deg"]}}


def window_meta(name, bounds, crs, cell, shape, slope_shape, lat_lon):
    return {"name": name, "crs": crs, "centre_lat_lon": [r(lat_lon[0], 5), r(lat_lon[1], 5)],
            "bounds_xmin_ymin_xmax_ymax": [r(b, 1) for b in bounds], "cell_size_m": cell,
            "shape_rows_cols": list(shape), "slope_shape_rows_cols": list(slope_shape)}


def write_json(path, obj):
    path.write_text(json.dumps(obj, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def candidates(src, a_bounds):
    """Pick candidate tiles by the stated rule. Returns [(name, row, col, relief, median_slope_pct)]."""
    dem = src.read(1, masked=True)
    cell = src.res[0]
    tiles = []
    for row in range(0, dem.shape[0] - TILE_CELLS + 1, TILE_CELLS):
        for col in range(0, dem.shape[1] - TILE_CELLS + 1, TILE_CELLS):
            w = dem[row:row + TILE_CELLS, col:col + TILE_CELLS]
            if np.ma.is_masked(w):
                continue
            x0, y1 = src.transform * (col, row)
            x1, y0 = src.transform * (col + TILE_CELLS, row + TILE_CELLS)
            if not (x1 <= a_bounds[0] or x0 >= a_bounds[2] or y1 <= a_bounds[1] or y0 >= a_bounds[3]):
                continue
            w = np.asarray(w, dtype="float64")
            relief = np.percentile(w, 95) - np.percentile(w, 5)
            tiles.append((row, col, relief, float(np.median(horn_slope_percent(w, cell)))))
    return tiles


def main():
    self_check()
    with rasterio.open(DEM) as src:
        cell = src.res[0]
        assert src.crs.to_epsg() == 3111 and src.res[0] == src.res[1] == 10
        xs, ys = warp_transform("EPSG:4326", src.crs, [CENTRE_LON], [CENTRE_LAT])
        row, col = src.index(xs[0], ys[0])
        half = int(HALF_SIZE_M / cell)
        win = rasterio.windows.Window(col - half, row - half, 2 * half, 2 * half)
        z = src.read(1, window=win, masked=True)
        bounds = rasterio.windows.bounds(win, src.transform)
        crs = src.crs.to_string()
        tiles = candidates(src, bounds)
        tile_dem = src.read(1)
        tf = src.transform
    assert z.shape == (2 * half, 2 * half), z.shape
    assert not np.ma.is_masked(z), "nodata inside window"
    z = np.asarray(z.filled(np.nan), dtype="float64")

    stats, slope_shape, slope_deg = measure(z, cell)
    check_a = check_stats(measure(coarsen(z, round(SIM_CELL_M / cell)), SIM_CELL_M)[0])
    out = {
        "window": window_meta("A (Mount William ridge)", bounds, crs, cell, z.shape, slope_shape,
                              (CENTRE_LAT, CENTRE_LON)),
        "source": {"file": DEM.name, "attribution": ATTRIBUTION},
        "method": {"slope": "Horn 3x3, edge ring dropped", "channel_area_m2": CHANNEL_AREA_M2,
                   "flow": "Landlab D8 + DepressionFinderAndRouter",
                   "ridge_wavelength_range_m": list(RIDGE_WAVELENGTH_RANGE_M),
                   "ridge_method": "plane-removed, Hann-windowed 2D FFT peak"},
        "stats": stats,
    }
    write_json(OUT_JSON, out)

    # Candidate windows: eligible = relief at least half of A's; pick at slope-rank quantiles.
    min_relief = MIN_RELIEF_FRACTION_OF_A * stats["relief_m"]["p95_minus_p5"]
    eligible = sorted((t for t in tiles if t[2] >= min_relief), key=lambda t: (t[3], t[0], t[1]))
    picks = [eligible[round(q * (len(eligible) - 1))] for q in np.linspace(0, 1, N_CANDIDATES)]
    assert len(set(picks)) == N_CANDIDATES
    named = [(f"C{i}", t) for i, t in enumerate(picks, 1) if t[3] >= MIN_MEDIAN_SLOPE_PERCENT]
    dropped = [f"C{i}" for i, t in enumerate(picks, 1) if t[3] < MIN_MEDIAN_SLOPE_PERCENT]
    named.append((f"C{N_CANDIDATES + 1}", max((t for t in eligible if t not in picks), key=lambda t: (t[3], t[0], t[1]))))
    cand = {}
    check_cand = {}
    tw_rc = None
    for name, (rw, cl, _, _) in named:
        if name == TUNING_WINDOW:
            tw_rc = (rw, cl)
        zc = np.asarray(tile_dem[rw:rw + TILE_CELLS, cl:cl + TILE_CELLS], dtype="float64")
        x0, y1 = tf * (cl, rw)
        x1, y0 = tf * (cl + TILE_CELLS, rw + TILE_CELLS)
        lon, lat = warp_transform(crs, "EPSG:4326", [(x0 + x1) / 2], [(y0 + y1) / 2])
        st, sshape, _ = measure(zc, cell)
        cand[name] = {"window": window_meta(name, (x0, y0, x1, y1), crs, cell, zc.shape, sshape,
                                               (lat[0], lon[0])), "stats": st}
        if name != TUNING_WINDOW:
            check_cand[name] = check_stats(measure(coarsen(zc, round(SIM_CELL_M / cell)), SIM_CELL_M)[0])

    common = {"source": {"file": DEM.name, "attribution": ATTRIBUTION}}
    tw = cand[TUNING_WINDOW]
    write_json(OUT_TUNING_FULL, {**common, "window": tw["window"], "method": out["method"], "stats": tw["stats"]})
    # Texture is measured here, on C3 only, and kept out of measure() so no other output file changes.
    zt = np.asarray(tile_dem[tw_rc[0]:tw_rc[0] + TILE_CELLS, tw_rc[1]:tw_rc[1] + TILE_CELLS], dtype="float64")
    zt = coarsen(zt, round(SIM_CELL_M / cell))
    st_t = measure(zt, SIM_CELL_M)[0]
    write_json(OUT_TUNING, {**common, "window": tw["window"],
                            "method": {"slope": out["method"]["slope"], "hypsometry_bin_m": HYPSO_BIN_M,
                                       "texture": "radially averaged power spectrum, plane removed, Hann window; "
                                                  "power summed over wavelength bands (m)",
                                       "cell_m": SIM_CELL_M, "resample": "C3 averaged over 2 x 2 blocks of 10 m cells"},
                            "stats": {**tuning_stats(st_t), "texture_power": texture_bands(zt, SIM_CELL_M)}})
    write_json(OUT_CHECK, {**common, "method": {**{k: out["method"][k] for k in
                                                ("slope", "channel_area_m2", "flow", "ridge_wavelength_range_m",
                                                 "ridge_method")},
                                                "cell_m": SIM_CELL_M,
                                                "resample": "each window averaged over 2 x 2 blocks of 10 m cells"},
                           "windows": {"A": {"window": out["window"], "stats": check_a},
                                       **{k: {"window": cand[k]["window"], "stats": v}
                                          for k, v in check_cand.items()}}})
    write_json(OUT_CANDIDATES, {**common, "rule": {
        "tiles": "non-overlapping 4 x 4 km (400 x 400 cell) tiles of the clip, origin at the clip's top-left corner",
        "excluded": "tiles with nodata, or overlapping window A",
        "min_relief_p95_minus_p5_m": r(min_relief),
        "pick": f"{N_CANDIDATES} tiles at slope-rank quantiles 0, 0.25, 0.5, 0.75, 1 of the eligible tiles",
        "min_median_slope_percent": MIN_MEDIAN_SLOPE_PERCENT, "dropped_below_slope_floor": dropped,
        "added": "steepest eligible tile not already picked, named C6",
        "eligible_tile_count": len(eligible)}, "windows": cand})

    plt.rcParams["svg.hashsalt"] = "window-a"
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(10, 4))
    zs = np.sort(z.ravel())
    a1.plot(100 * (1 - np.arange(zs.size) / zs.size), zs, color="#444")
    a1.set(xlabel="Share of the square at or above this height (%)", ylabel="Height (m)",
           title="Hypsometry: how the height is spread")
    a2.hist(slope_deg.ravel(), bins=90, range=(0, 90), color="#888")
    a2.axvline(45, color="#c00")
    a2.text(46, a2.get_ylim()[1] * 0.9, f"over 45°: {stats['slope']['share_over_45_deg_percent']:.1f}%", color="#c00")
    a2.set(xlabel="Slope (degrees)", ylabel="Cells", title="Slope: how steep the ground is")
    fig.tight_layout()
    fig.savefig(OUT_SVG, format="svg", metadata={"Date": None})
    print(json.dumps(stats["slope"]), stats["ridge_spacing"], stats["drainage_density_km_per_km2"])


if __name__ == "__main__":
    main()
