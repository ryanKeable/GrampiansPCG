"""Shared helpers for the crest-line test. Read-only on the DEM.

Helpers bm, blur, running_mean, hillshade and strip_crest are copied from
.scratch/clean-harness/assets/04-dem (signatures.py, render_20m.py), so this folder
stands alone. The crest-height measure is 04's step 4c, unchanged.
"""
from pathlib import Path

import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parents[3]
DEM = ROOT / "Tools" / "data" / "grampians_clip_dem10m.tif"
OUT = Path(__file__).resolve().parents[1] / "out"

# The 16 km strip (04): DEM rows 2800-4400, cols 2400-3800 at 10 m -> 800 x 700 at 20 m.
STRIP_R0, STRIP_C0 = 2800, 2400
# 20 m strip rows/cols of the two reference cells (rows from the strip's north edge).
CELLS = {"C3": (400, 200), "C5": (0, 200)}
# The ridge gap (04, steps4_along_strike.png): metres north of the strip's south edge.
GAP_M = (9200.0, 11000.0)
CELL = 20.0


def load_dem():
    return np.array(Image.open(DEM), dtype=np.float64)


def bm(a, k=2):
    h, w = a.shape
    return a[: h // k * k, : w // k * k].reshape(h // k, k, w // k, k).mean(axis=(1, 3))


def blur(a, sigma_px):
    r = int(np.ceil(3 * sigma_px))
    x = np.arange(-r, r + 1)
    k = np.exp(-0.5 * (x / sigma_px) ** 2)
    k /= k.sum()
    p = np.pad(a, r, mode="reflect")
    p = np.apply_along_axis(lambda v: np.convolve(v, k, mode="valid"), 0, p)
    return np.apply_along_axis(lambda v: np.convolve(v, k, mode="valid"), 1, p)


def running_mean(v, n):
    h = n // 2
    c = np.cumsum(np.pad(v, (h, h), mode="edge"))
    c = np.concatenate([[0], c])
    return (c[n:] - c[:-n]) / n


def hillshade(z, cell, az=315.0, alt=45.0):
    gy, gx = np.gradient(z, cell)          # rows run south, so gy is -dz/dnorth
    dzdx, dzdy = gx, -gy
    slope = np.arctan(np.hypot(dzdx, dzdy))
    aspect = np.arctan2(-dzdx, -dzdy)
    a, e = np.radians(az), np.radians(alt)
    hs = np.sin(e) * np.cos(slope) + np.cos(e) * np.sin(slope) * np.cos(a - aspect)
    return np.clip(hs, 0, 1)


def strip_z():
    return bm(load_dem()[2800:4400, 2400:3800])


def track_crest(z, start_rc):
    """04's crest tracker: ridge of the sigma-120 m surface, smoothed. Returns float cols."""
    L = blur(z, 6.0)
    nr, nc = L.shape
    sr, sc = start_rc
    crest = np.zeros(nr, int)
    crest[sr] = sc
    for step in (-1, 1):
        r, c = sr + step, sc
        while 0 <= r < nr:
            lo, hi = max(0, c - 15), min(nc, c + 16)
            c = lo + int(np.argmax(L[r, lo:hi]))
            crest[r] = c
            r += step
    return running_mean(np.array([np.median(crest[max(0, i - 7):i + 8]) for i in range(nr)]), 15)


def strip_crest(z):
    return track_crest(z, ((3655 - STRIP_R0) // 2, (2933 - STRIP_C0) // 2))


def crest_extremes(z, cf, trend_n=101):
    """04 step 4c: crest height = max within +-100 m of the crest line, per row; detrended by a
    2 km running mean; extremes within +-200 m kept if they differ from a neighbouring extreme
    by >= 20 m. Returns (crest height, kept rows, detrended)."""
    nr = z.shape[0]
    ch = np.array([z[r, max(0, int(cf[r]) - 5):int(cf[r]) + 6].max() for r in range(nr)])
    det = ch - running_mean(ch, min(trend_n, nr - (1 - nr % 2)))
    ext = []
    for r in range(10, nr - 10):
        seg = det[r - 10:r + 11]
        if det[r] == seg.max() or det[r] == seg.min():
            ext.append(r)
    keep = []
    for i, r in enumerate(ext):
        nb = [det[q] for q in ext[max(0, i - 1):i + 2] if q != r]
        if nb and min(abs(det[r] - v) for v in nb) >= 20:
            keep.append(r)
    return ch, keep, det
