"""Step 2 of ticket 15: invert C3 into a U/K map (steady-state stream-power law, n = 1) and run
stream power forward from a nearly flat start. Own code; numba only for speed.

Run:  ext\\venv\\Scripts\\python.exe -I scripts\\forward.py <tag> [m] [dt_yr] [t_end_yr] [start_from_dem 0/1]
Domain: DEM rows 3400-4200, cols 2500-3300 (10 m cells), C3 sits inside it, away from the edges.
Boundary: edge cells fixed at the real DEM elevations (base level). Start: interior at the lowest
edge elevation plus 0-1 cm of Seed-42 noise. Uplift U uniform; K = U / (U/K map).
"""
import json
import sys
import time

sys.path.insert(0, __file__.rsplit("\\", 1)[0])
import numpy as np
from numba import njit
from PIL import Image

DEM = r"D:\Unreal\Projects\PGenAusLandscape\Tools\data\grampians_clip_dem10m.tif"
OUT = r"D:\Unreal\Projects\PGenAusLandscape\.scratch\comparison-step\15-uplift\out"
R0, R1, C0, C1 = 3400, 4200, 2500, 3300
CELL = 10.0
DR = np.array([-1, -1, -1, 0, 0, 1, 1, 1])
DC = np.array([-1, 0, 1, -1, 1, -1, 0, 1])
DD = np.sqrt(DR.astype(np.float64) ** 2 + DC ** 2) * CELL


@njit(cache=True)
def heap_push(hv, hi, n, v, i):
    k = n
    hv[k] = v; hi[k] = i
    while k > 0:
        p = (k - 1) // 2
        if hv[p] <= hv[k]:
            break
        hv[p], hv[k] = hv[k], hv[p]; hi[p], hi[k] = hi[k], hi[p]
        k = p
    return n + 1


@njit(cache=True)
def heap_pop(hv, hi, n):
    v = hv[0]; i = hi[0]
    n -= 1
    hv[0] = hv[n]; hi[0] = hi[n]
    k = 0
    while True:
        l = 2 * k + 1; r = l + 1; s = k
        if l < n and hv[l] < hv[s]:
            s = l
        if r < n and hv[r] < hv[s]:
            s = r
        if s == k:
            break
        hv[s], hv[k] = hv[k], hv[s]; hi[s], hi[k] = hi[k], hi[s]
        k = s
    return v, i, n


@njit(cache=True)
def route(z, h, w, DR, DC, DD, eps):
    """Priority-flood fill (+eps), then steepest-descent receivers on the filled surface.
    Returns receivers, receiver distance, cells in ascending filled order."""
    N = h * w
    f = z.copy()
    done = np.zeros(N, np.bool_)
    hv = np.empty(N); hi = np.empty(N, np.int64); n = 0
    order = np.empty(N, np.int64); no = 0
    for r in range(h):
        for c in range(w):
            if r == 0 or c == 0 or r == h - 1 or c == w - 1:
                i = r * w + c
                done[i] = True
                n = heap_push(hv, hi, n, f[i], i)
    while n > 0:
        v, i, n = heap_pop(hv, hi, n)
        order[no] = i; no += 1
        r = i // w; c = i % w
        for k in range(8):
            rr = r + DR[k]; cc = c + DC[k]
            if rr < 0 or cc < 0 or rr >= h or cc >= w:
                continue
            j = rr * w + cc
            if done[j]:
                continue
            done[j] = True
            if f[j] <= v + eps:
                f[j] = v + eps
            n = heap_push(hv, hi, n, f[j], j)
    rec = np.arange(N)
    dist = np.full(N, CELL)
    for r in range(1, h - 1):
        for c in range(1, w - 1):
            i = r * w + c
            best = 0.0
            for k in range(8):
                j = (r + DR[k]) * w + c + DC[k]
                s = (f[i] - f[j]) / DD[k]
                if s > best:
                    best = s; rec[i] = j; dist[i] = DD[k]
    return f, rec, dist, order


@njit(cache=True)
def area(rec, order, cell):
    N = rec.size
    A = np.full(N, cell * cell)
    for q in range(N - 1, -1, -1):
        i = order[q]
        j = rec[i]
        if j != i:
            A[j] += A[i]
    return A


@njit(cache=True)
def erode(z, rec, dist, order, A, K, U, m, dt, fixed):
    """Implicit stream power, n = 1 (Braun & Willett 2013), uplift U everywhere but the edge."""
    N = z.size
    for q in range(N):
        i = order[q]
        if fixed[i]:
            continue
        zi = z[i] + U * dt
        j = rec[i]
        if j == i:
            z[i] = zi
            continue
        F = K[i] * dt * A[i] ** m / dist[i]
        zn = (zi + F * z[j]) / (1.0 + F)
        if zn < z[j]:          # cell is in a closed hollow: it just rises
            zn = zi
        z[i] = zn


def invert(dem, m):
    h, w = dem.shape
    f, rec, dist, order = route(dem.ravel().copy(), h, w, DR, DC, DD, 1e-3)
    A = area(rec, order, CELL)
    S = (f - f[rec]) / dist
    kinv = S * A ** m                      # U/K at steady state, n = 1
    kinv[rec == np.arange(h * w)] = np.nan  # edges
    return kinv, A, S


def main(tag, m=0.45, dt=1000.0, t_end=3.0e6, start_from_dem=0.0, U=1e-3, seed=42):
    dem = np.array(Image.open(DEM), dtype=np.float64)[R0:R1, C0:C1]
    h, w = dem.shape
    kinv, A0, S0 = invert(dem, m)
    floor = np.nanpercentile(kinv, 1)
    kinv_f = np.where(np.isnan(kinv), np.nanmedian(kinv), np.maximum(kinv, floor))
    K = U / kinv_f
    fixed = np.zeros(h * w, np.bool_)
    fixed.reshape(h, w)[[0, -1], :] = True
    fixed.reshape(h, w)[:, [0, -1]] = True
    rng = np.random.default_rng(seed)
    z = np.full(h * w, dem[fixed.reshape(h, w)].min()) + rng.random(h * w) * 0.01
    z[fixed] = dem.ravel()[fixed]
    if start_from_dem:          # try 2: fixed-point check, start at C3 itself
        z = dem.ravel().copy()
    log = []
    t = 0.0; step = 0; t0 = time.time()
    snaps = {}
    while t < t_end - 1e-6:
        zprev = z.copy()
        f, rec, dist, order = route(z, h, w, DR, DC, DD, 1e-6)
        A = area(rec, order, CELL)
        erode(z, rec, dist, order, A, K, U, m, dt, fixed)
        t += dt; step += 1
        if step % 100 == 0 or t >= t_end - 1e-6:
            rate = (z - zprev)[~fixed] / dt
            c3 = z.reshape(h, w)[200:600, 300:700]
            log.append(dict(t_kyr=t / 1e3, mean_rate_over_U=float(np.mean(rate) / U),
                            max_abs_rate_over_U=float(np.max(np.abs(rate)) / U),
                            c3_min=float(c3.min()), c3_max=float(c3.max()), wall_s=round(time.time() - t0, 1)))
            print(log[-1], flush=True)
        if step in (500, 1000, 2000):
            snaps[f"z_{step}"] = z.reshape(h, w).copy()
    np.savez_compressed(f"{OUT}/fwd_{tag}.npz", z=z.reshape(h, w), kinv=kinv.reshape(h, w), dem=dem, **snaps)
    json.dump(dict(tag=tag, m=m, n=1, start_from_dem=bool(start_from_dem), dt_yr=dt, t_end_yr=t_end, U_m_per_yr=U, seed=seed,
                   kinv_floor=float(floor), log=log), open(f"{OUT}/fwd_{tag}.json", "w"), indent=1)


if __name__ == "__main__":
    a = sys.argv[1:]
    main(a[0], *(float(x) for x in a[1:]))
