"""Throwaway assessment (2026-11-23): does a brief-style distance score put real windows C2-C6 near C3
and the old failed heightmaps far from it? Global stats only vs global + directional stats.
Run: Tools/.venv/Scripts/python.exe -I assess_score.py <repo root>"""
import json, sys, time
from pathlib import Path
import numpy as np
import rasterio
from rasterio.windows import from_bounds
from scipy import ndimage

ROOT = Path(sys.argv[1])
sys.path.insert(0, str(ROOT / "Tools"))
import dem_stats as ds  # frozen reference code, read-only use

DATA = ROOT / "Tools/data"
CELL = 10.0
N = 400


def load_windows():
    meta = json.load(open(DATA / "windows_candidates.json"))["windows"]
    out = {}
    with rasterio.open(DATA / "grampians_clip_dem10m.tif") as src:
        for name in ("C2", "C3", "C4", "C5", "C6"):
            b = meta[name]["window"]["bounds_xmin_ymin_xmax_ymax"]
            out[name] = src.read(1, window=from_bounds(*b, src.transform)).astype(float)[:N, :N]
    return out


def to_grid(z, cell):
    z = z.astype(float)
    if abs(cell - CELL) > 1e-6 or z.shape != (N, N):
        z = ndimage.zoom(z, (N / z.shape[0], N / z.shape[1]), order=1)
    return z


def load_bad():
    bad = {}
    for label, rel in [("ridges iter10 (12/12 numbers passed)", "ridges_out/iter_10/heightfield.tif"),
                       ("ridges best", "ridges_out/best/heightfield.tif"),
                       ("calibration sim n400 (7/11 stats)", "sim_out/converge/n400/heightfield.tif"),
                       ("forces+erosion flat top", "erosion_out/final_seed42/heightfield.tif")]:
        p = DATA / rel
        if p.exists():
            with rasterio.open(p) as s:
                bad[label] = (to_grid(s.read(1), abs(s.transform.a)), s.shape, abs(s.transform.a))
    p = DATA / "relief_out/erosion/seed_42/z_eroded.npy"
    if p.exists():
        z = np.load(p)
        bad["procgen relief eroded (part 10)"] = (to_grid(z, 4000 / z.shape[0]), z.shape, 4000 / z.shape[0])
    return bad


def fbm(c3, seed=42):
    """Negative control: classic game fBm noise, scaled to C3's height range and mean."""
    rng = np.random.default_rng(seed)
    f = np.fft.fftfreq(N)
    k = np.hypot(*np.meshgrid(f, f)); k[0, 0] = 1
    z = np.real(np.fft.ifft2(np.fft.fft2(rng.standard_normal((N, N))) * k ** -1.1))
    z = (z - z.mean()) / z.std()
    return z * c3.std() + c3.mean()


# ---- statistics -------------------------------------------------------------
GEO = ["FL", "PK", "RI", "SH", "SP", "SL", "HL", "FS", "VL", "PT"]
_T = [["FL", "FL", "FL", "FS", "FS", "VL", "VL", "VL", "PT"],
      ["FL", "FL", "FS", "FS", "FS", "VL", "VL", "VL", None],
      ["FL", "SH", "SL", "SL", "HL", "HL", "VL", None, None],
      ["SH", "SH", "SL", "SL", "SL", "HL", None, None, None],
      ["SH", "SH", "SP", "SL", "SL", None, None, None, None],
      ["RI", "RI", "SP", "SP", None, None, None, None, None],
      ["RI", "RI", "RI", None, None, None, None, None, None],
      ["RI", "RI", None, None, None, None, None, None, None],
      ["PK", None, None, None, None, None, None, None, None]]  # rows: # lower dirs, cols: # higher dirs


def geomorphon_hist(z, L=20, t_deg=1.0):
    """Simplified geomorphons (Jasiewicz & Stepinski 2013): 8 rays of L cells, steepest up vs down angle."""
    t = np.radians(t_deg)
    lo = np.zeros(z.shape, int); hi = np.zeros(z.shape, int)
    zp = np.pad(z, L, mode="edge")
    for dy, dx in [(-1, 0), (-1, 1), (0, 1), (1, 1), (1, 0), (1, -1), (0, -1), (-1, -1)]:
        up = np.full(z.shape, -np.inf); dn = np.full(z.shape, np.inf)
        for s in range(1, L + 1):
            nb = zp[L + dy * s:L + dy * s + N, L + dx * s:L + dx * s + N]
            a = np.arctan((nb - z) / (s * CELL * np.hypot(dx, dy)))
            up = np.maximum(up, a); dn = np.minimum(dn, a)
        h = (up > t) & (up >= -dn); l = (dn < -t) & (-dn > up)
        hi += h; lo += l
    lab = np.array([[GEO.index(c) if c else GEO.index("SL") for c in row] for row in _T])
    cls = lab[lo, hi][L:-L, L:-L]
    return np.bincount(cls.ravel(), minlength=10) / cls.size


def flow(z):
    from landlab import RasterModelGrid
    from landlab.components import DepressionFinderAndRouter, FlowAccumulator
    g = RasterModelGrid(z.shape, xy_spacing=CELL)
    g.add_field("topographic__elevation", np.flipud(z).ravel().copy(), at="node")
    FlowAccumulator(g, flow_director="D8", depression_finder=DepressionFinderAndRouter).run_one_step()
    return g.at_node["drainage_area"], g.at_node["topographic__steepest_slope"]


def slope_area(z):
    """Median channel slope in log-area bins (channel = area >= 0.05 km2)."""
    a, s = flow(z)
    m = (a >= 5e4) & (s > 0)
    edges = np.logspace(np.log10(5e4), np.log10(1.6e7), 9)
    idx = np.digitize(a[m], edges)
    return np.array([np.median(s[m][idx == i]) if (idx == i).sum() > 20 else np.nan for i in range(1, len(edges))])


def measure(z):
    sp = ds.horn_slope_percent(z, CELL)
    sd = np.degrees(np.arctan(sp / 100))
    zi = z[1:-1, 1:-1]
    rel = (z - z.min()) / max(z.max() - z.min(), 1e-6)
    cliff = sd > 30
    labs, n = ndimage.label(cliff)
    heights = np.array([np.ptp(zi[labs == i]) for i in range(1, n + 1)]) if n else np.zeros(0)
    wl, p = ds.psd_radial(z, CELL)
    pn = np.log10(p / np.nansum(p))
    # aspect: dz/dx > 0 means ground rises to the east, i.e. the slope faces west
    dzdx = np.gradient(z, CELL, axis=1)[1:-1, 1:-1]
    east = dzdx < -0.05; west = dzdx > 0.05
    thirds = np.array_split(np.arange(N - 2), 3)
    g = {
        "slope_hist": np.histogram(sd, bins=[0, 3, 6, 10, 15, 20, 25, 30, 40, 90])[0] / sd.size,
        "hypsometry": np.histogram(rel, bins=10, range=(0, 1))[0] / rel.size,
        "cliff_heights": np.histogram(heights, bins=[0, 10, 25, 50, 100, 1e4])[0] / max(n, 1),
        "cliff_share": cliff.mean(),
        "drainage_density": ds.drainage_density(z, CELL),
        "psd": pn,
        "geomorphons": geomorphon_hist(z),
        "valley_spacing": ds.ridge_spacing(z, CELL)[0],
        "slope_area": slope_area(z),
    }
    d = {
        "east_vs_west_slope": np.median(sd[east]) / max(np.median(sd[west]), 0.1) if east.any() and west.any() else 1.0,
        "relief_by_third_ns": np.array([np.ptp(np.percentile(zi[r], [5, 95])) for r in thirds]),
        "cliff_north_vs_south": (cliff[: (N - 2) // 2].mean() + 1e-4) / (cliff[(N - 2) // 2:].mean() + 1e-4),
        "slope_by_third_we": np.array([np.median(sd[:, c]) for c in thirds]),
    }
    return g, d


def dist(a, b):
    a = np.atleast_1d(np.asarray(a, float)); b = np.atleast_1d(np.asarray(b, float))
    m = ~(np.isnan(a) | np.isnan(b))
    if a.size == 1:  # scalar: log ratio
        return abs(np.log((abs(a[0]) + 1e-6) / (abs(b[0]) + 1e-6)))
    if not m.any():
        return 5.0
    if np.allclose(a[m].sum(), 1, atol=0.05) and np.allclose(b[m].sum(), 1, atol=0.05):
        return np.abs(a[m] - b[m]).sum()  # histogram L1
    return np.mean(np.abs(np.log(np.abs(a[m]) + 1e-6) - np.log(np.abs(b[m]) + 1e-6))) if a.min() > 0 or b.min() > 0 else np.mean(np.abs(a[m] - b[m]))


def main():
    t0 = time.time()
    fields = load_windows()
    c3 = fields["C3"]
    bad = load_bad()
    info = {k: (v[1], v[2]) for k, v in bad.items()}
    fields.update({k: v[0] for k, v in bad.items()})
    fields["fBm noise (game default)"] = fbm(c3)
    fields["C3 tilted plane"] = np.tile(np.linspace(c3.min(), c3.max(), N), (N, 1))
    m = {k: measure(z) for k, z in fields.items()}
    ref_g, ref_d = m["C3"]
    real = ["C2", "C4", "C5", "C6"]
    out = {}
    for setname, idx in (("global", 0), ("directional", 1)):
        keys = list(m["C3"][idx])
        raw = {k: {s: dist(m[k][idx][s], m["C3"][idx][s]) for s in keys} for k in fields}
        norm = {s: max(np.median([raw[k][s] for k in real]), 1e-3) for s in keys}
        out[setname] = {k: {"total": float(np.mean([raw[k][s] / norm[s] for s in keys])),
                            **{s: round(float(raw[k][s] / norm[s]), 2) for s in keys}} for k in fields}
    res = {"info_original_shape_cell": {k: [list(v[0]), v[1]] for k, v in info.items()},
           "scores": out, "seconds": round(time.time() - t0, 1)}
    json.dump(res, open(Path(__file__).with_name("assess_score.json"), "w"), indent=1, default=float)
    for setname in out:
        print(f"\n== {setname} (1.0 = typical real-window distance from C3)")
        for k, v in sorted(out[setname].items(), key=lambda kv: kv[1]["total"]):
            print(f"{v['total']:6.2f}  {k}")
    if "global" in out:
        g = out["global"]; d = out["directional"]
        both = {k: (g[k]["total"] + d[k]["total"] * len(ref_d) / len(ref_g)) for k in g}
    print("\nshapes:", res["info_original_shape_cell"], "\nseconds", res["seconds"])


if __name__ == "__main__":
    main()
