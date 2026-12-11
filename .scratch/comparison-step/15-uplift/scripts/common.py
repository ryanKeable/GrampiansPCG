"""Shared helpers for test 15. hillshade/block_mean copied from
.scratch/clean-harness/assets/04-dem/render_20m.py; blur copied from signatures.py (same folder)."""
import heapq

import numpy as np
from PIL import Image

DEM = r"D:\Unreal\Projects\PGenAusLandscape\Tools\data\grampians_clip_dem10m.tif"


def load(path=DEM):
    return np.array(Image.open(path), dtype=np.float64)


def block_mean(a, k=2):
    h, w = a.shape
    return a[: h // k * k, : w // k * k].reshape(h // k, k, w // k, k).mean(axis=(1, 3))


def hillshade(z, cell, az=315.0, alt=45.0):
    gy, gx = np.gradient(z, cell)
    dzdx, dzdy = gx, -gy
    slope = np.arctan(np.hypot(dzdx, dzdy))
    aspect = np.arctan2(-dzdx, -dzdy)
    a, e = np.radians(az), np.radians(alt)
    hs = np.sin(e) * np.cos(slope) + np.cos(e) * np.sin(slope) * np.cos(a - aspect)
    return np.clip(hs, 0, 1)


def blur(a, sigma_px):
    r = int(np.ceil(3 * sigma_px))
    x = np.arange(-r, r + 1)
    k = np.exp(-0.5 * (x / sigma_px) ** 2)
    k /= k.sum()
    p = np.pad(a, r, mode="reflect")
    p = np.apply_along_axis(lambda v: np.convolve(v, k, mode="valid"), 0, p)
    return np.apply_along_axis(lambda v: np.convolve(v, k, mode="valid"), 1, p)


# D8 neighbours: (dr, dc, distance factor)
NB = [(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1)]
DIST = np.array([np.hypot(dr, dc) for dr, dc in NB])


def priority_fill(z, eps=1e-3):
    """Priority-flood fill with a small epsilon so every cell drains to the edge."""
    h, w = z.shape
    f = z.copy()
    done = np.zeros((h, w), bool)
    pq = []
    for r in range(h):
        for c in (0, w - 1):
            heapq.heappush(pq, (f[r, c], r, c)); done[r, c] = True
    for c in range(1, w - 1):
        for r in (0, h - 1):
            heapq.heappush(pq, (f[r, c], r, c)); done[r, c] = True
    while pq:
        e, r, c = heapq.heappop(pq)
        for dr, dc in NB:
            rr, cc = r + dr, c + dc
            if 0 <= rr < h and 0 <= cc < w and not done[rr, cc]:
                done[rr, cc] = True
                if f[rr, cc] <= e:
                    f[rr, cc] = e + eps
                heapq.heappush(pq, (f[rr, cc], rr, cc))
    return f


def d8(f, cell):
    """Receiver index (flat) for each cell by steepest descent; edge/sinks receive themselves."""
    h, w = f.shape
    best = np.zeros((h, w))
    rec = np.arange(h * w).reshape(h, w)
    p = np.pad(f, 1, mode="edge")
    idx = np.arange(h * w).reshape(h, w)
    pidx = np.pad(idx, 1, mode="edge")
    for k, (dr, dc) in enumerate(NB):
        nz = p[1 + dr:1 + dr + h, 1 + dc:1 + dc + w]
        s = (f - nz) / (DIST[k] * cell)
        m = s > best
        best[m] = s[m]
        rec[m] = pidx[1 + dr:1 + dr + h, 1 + dc:1 + dc + w][m]
    # edge cells drain out
    rec[0, :] = idx[0, :]; rec[-1, :] = idx[-1, :]; rec[:, 0] = idx[:, 0]; rec[:, -1] = idx[:, -1]
    return rec.ravel()


def accumulate(f, rec, cell):
    """Drainage area (m^2) given receivers; cells processed high to low."""
    order = np.argsort(-f.ravel(), kind="stable")
    A = np.full(f.size, cell * cell)
    for i in order:
        j = rec[i]
        if j != i:
            A[j] += A[i]
    return A
