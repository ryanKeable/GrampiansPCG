"""Shared loaders for the M03 fresh-start generator (2026-11-23). Every field here is north-up: row 0 = north edge, column 0 = west.
Frozen reference code (Tools/dem_stats.py, Tools/relief) is imported read-only, never edited."""
import json
import sys
from pathlib import Path

import numpy as np
from scipy import ndimage as ndi

GEN = Path(__file__).resolve().parent
TOOLS = GEN.parent
ROOT = TOOLS.parent
DATA = TOOLS / "data"
sys.path[:0] = [str(TOOLS)]

N10, CELL10 = 400, 10.0          # generator grid: 400 x 400 at 10 m (brief diagnosis 8)
N20, CELL20 = 200, 20.0          # scoring grid: the frozen form tracers and the old failures are 20 m (decision logged in the card)
WINDOWS = ("C2", "C3", "C4", "C5", "C6")


def to20(z):
    """Any square 4 km field to 200 x 200 at 20 m: block mean for 400 x 400, linear resample otherwise."""
    z = np.asarray(z, float)
    if z.shape == (N10, N10):
        return z.reshape(N20, 2, N20, 2).mean(axis=(1, 3))
    if z.shape == (N20, N20):
        return z
    return ndi.zoom(z, (N20 / z.shape[0], N20 / z.shape[1]), order=1, mode="nearest")  # constant mode wrote 0 m into the last row and column


def load_windows(names=WINDOWS):
    """Real DEM windows, 400 x 400 at 10 m."""
    import rasterio
    from rasterio.windows import from_bounds
    meta = json.load(open(DATA / "windows_candidates.json"))["windows"]
    out = {}
    with rasterio.open(DATA / "grampians_clip_dem10m.tif") as src:
        for n in names:
            w = from_bounds(*meta[n]["window"]["bounds_xmin_ymin_xmax_ymax"], transform=src.transform).round_offsets().round_lengths()
            out[n] = src.read(1, window=w).astype(float)[:N10, :N10]
    return out


# The old failed heightmaps named in the brief (all 20 m, north-up as the review read them).
FAILURES = {
    "ridges iter 10": "ridges_out/iter_10/heightfield.tif",
    "calibration n400": "sim_out/converge/n400/heightfield.tif",
    "erosion flat top": "erosion_out/final_seed42/heightfield.tif",
    "procgen part 10": "relief_out/erosion/seed_42/z_eroded.npy",
}
# Held out of every score design choice; chosen before any score was computed (the two the whole-window stats let through).
HELD_OUT = ("ridges iter 10", "procgen part 10")


def load_failures():
    import rasterio
    out = {}
    for k, rel in FAILURES.items():
        p = DATA / rel
        if p.suffix == ".npy":
            out[k] = np.load(p).astype(float)
        else:
            with rasterio.open(p) as s:
                out[k] = s.read(1).astype(float)
    return out


def controls(c3):
    """Negative controls: game-default fBm noise and a plain tilted plane, both at C3's height range (review, 2026-11-23)."""
    rng = np.random.default_rng(42)
    f = np.fft.fftfreq(N10)
    k = np.hypot(*np.meshgrid(f, f)); k[0, 0] = 1
    z = np.real(np.fft.ifft2(np.fft.fft2(rng.standard_normal((N10, N10))) * k ** -1.1))
    fbm = (z - z.mean()) / z.std() * c3.std() + c3.mean()
    plane = np.tile(np.linspace(c3.max(), c3.min(), N10), (N10, 1))   # high in the west, like a dip slope with no scarp
    return {"fBm noise": fbm, "tilted plane": plane}


def hillshade(z, cell):
    """North-up field, sun from the north-west at 45 deg."""
    gy, gx = np.gradient(z, cell)          # gy: change going south (row index grows southward)
    gn = -gy
    az, alt = np.radians(315), np.radians(45)
    return np.clip((-gx * np.sin(az) * np.cos(alt) - gn * np.cos(az) * np.cos(alt) + np.sin(alt)) / np.sqrt(gx**2 + gn**2 + 1), 0, 1)
