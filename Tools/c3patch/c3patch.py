"""Valley Patches like C3, made from real ground around C3.

Plan: .claude/go-ahead/2026-12-12-c3-valley.md.

Method: image quilting with a correspondence map (Efros and Freeman 2001), aligned on the
ridge line as in Zhou et al. 2007. The ridge near C3 runs north-south, so each Patch is a
stack of bands, each band a run of real east-west rows from the copy square, shifted east
or west so its crest continues the crest above it. Each next band is picked by how well
its first rows match the rows already laid (the overlap), joined along the least-mismatch
cut, and the joins are levelled by solving for the heights whose slopes match the real
slopes (gradient-domain blend). The Seed draws where the crest starts, the floor width
wanted, the band heights and the picks.

Data: Vicmap Elevation 10 m DEM, CC BY 4.0 (Resources/Docs/Plan.md).
"""

from __future__ import annotations

from pathlib import Path
from typing import Any

import numpy as np
import numpy.typing as npt
from dem import load_dem
from scipy.fft import dctn, idctn  # type: ignore[import-untyped]
from scipy.ndimage import gaussian_filter  # type: ignore[import-untyped]

Arr = npt.NDArray[np.float64]
IArr = npt.NDArray[np.int64]

N = 400  # cells per 4 km side at 10 m
OUT = Path(__file__).resolve().parent / "out"
SQ = (3200, 4400, 2400, 3600)  # the copy square: DEM rows 3200-4400, cols 2400-3600
C3 = (3600, 2800)  # C3's north-west corner (DEM row, col)
CREST_BAND = (350, 720)  # columns of the copy square where its main ridge runs
OVERLAP = 40  # rows shared by two bands (400 m)
# source rows (600 m) the pick pool keeps one start from, so picks choose between different ground
REGION = 60
C3_ROWS = (C3[0] - SQ[0], C3[0] - SQ[0] + N)  # C3's rows in the copy square
# C3's own ground is never laid within 1 km of its place in C3 (product rule: not a copy of C3)
NEAR = 100
THIN = 100  # no last band thinner than this: the band before it runs to the edge instead


def crest_track(z: Arr, lo: int, hi: int, smooth: float = 3.0, step: int = 3) -> IArr:
    """Main ridge column per row: the highest path moving at most `step` cells a row."""
    s = gaussian_filter(z, smooth)[:, lo:hi]
    rows, cols = s.shape
    score = s[0].copy()
    back = np.zeros((rows, cols), dtype=np.int64)
    idx = np.arange(cols)
    for r in range(1, rows):
        best = np.full(cols, -np.inf)
        arg = np.zeros(cols, dtype=np.int64)
        for j in range(-step, step + 1):
            shifted = np.full(cols, -np.inf)
            if j >= 0:
                shifted[j:] = score[: cols - j]
            else:
                shifted[:j] = score[-j:]
            better = shifted > best
            best[better] = shifted[better]
            arg[better] = (idx - j)[better]
        score = best + s[r]
        back[r] = arg
    x = np.zeros(rows, dtype=np.int64)
    x[-1] = int(np.argmax(score))
    for r in range(rows - 1, 0, -1):
        x[r - 1] = back[r, x[r]]
    return x + lo


def floor_width(z: Arr, xc: IArr, reach: int = 300, rise: float = 40.0) -> Arr:
    """Cells of low ground east of the crest per row (within `rise` m of the row's low point)."""
    w = np.zeros(z.shape[0])
    for r in range(z.shape[0]):
        seg = z[r, xc[r] : min(xc[r] + reach, z.shape[1])]
        w[r] = float(np.sum(seg < seg.min() + rise))
    return np.asarray(gaussian_filter(w, 10))


def min_cut_rows(err: Arr) -> IArr:
    """Least-error path across the overlap, west to east: the row where each column changes band."""
    o, cols = err.shape
    cost = err[:, 0].copy()
    back = np.zeros((o, cols), dtype=np.int64)
    rows = np.arange(o)
    for c in range(1, cols):
        prev = np.stack([np.r_[np.inf, cost[:-1]], cost, np.r_[cost[1:], np.inf]])
        k = np.argmin(prev, axis=0)
        back[:, c] = rows + k - 1
        cost = prev[k, rows] + err[:, c]
    cut = np.zeros(cols, dtype=np.int64)
    cut[-1] = int(np.argmin(cost))
    for c in range(cols - 1, 0, -1):
        cut[c - 1] = back[cut[c], c]
    return cut


def poisson(gx: Arr, gy: Arr) -> Arr:
    """Heights whose slopes best match gx (east) and gy (south), Neumann edges (DCT solve)."""
    h, w = gx.shape[0], gy.shape[1]
    div = np.zeros((h, w))
    div[:, :-1] += gx
    div[:, 1:] -= gx
    div[:-1, :] += gy
    div[1:, :] -= gy
    f = dctn(div, type=2, norm="ortho")
    ky = 2 * np.cos(np.pi * np.arange(h) / h) - 2
    kx = 2 * np.cos(np.pi * np.arange(w) / w) - 2
    lam = ky[:, None] + kx[None, :]
    lam[0, 0] = 1.0
    u = f / lam
    u[0, 0] = 0.0
    return np.asarray(idctn(u, type=2, norm="ortho"))


class Source:
    """The copy square with its crest line and floor width per row, and C3's crest range."""

    def __init__(self) -> None:
        dem = load_dem()
        r0, r1, c0, c1 = SQ
        self.dem = dem
        self.z = dem[r0:r1, c0:c1]
        self.xc = crest_track(self.z, *CREST_BAND)
        self.fw = floor_width(self.z, self.xc)
        c3 = dem[C3[0] : C3[0] + N, C3[1] : C3[1] + N]
        self.c3_crest = crest_track(c3, 50, 300)


def generate(seed: int, src: Source) -> dict[str, Any]:
    """One Patch (400x400 heights in metres, row 0 north) and the bands it was built from."""
    rng = np.random.default_rng(seed)
    z, xc, fw = src.z, src.xc, src.fw
    rows, cols = z.shape
    lo, hi = int(src.c3_crest.min()) - 20, int(src.c3_crest.max()) + 20  # crest stays in C3's range
    x0 = float(rng.uniform(lo + 15, hi - 15))  # where the crest starts at the north edge
    fw_want = float(rng.uniform(np.percentile(fw, 10), np.percentile(fw, 90)))
    used: list[tuple[int, int]] = []  # source rows taken (copy-square rows)
    bands: list[dict[str, int]] = []
    layers: list[tuple[int, Arr]] = []  # (top Patch row, band heights)
    label = np.full((N, N), -1, dtype=np.int64)
    canvas = np.full((N, N), np.nan)
    xt = np.zeros(N)  # Patch crest column per row
    y = 0

    def fits(hh: int, gap: int) -> list[tuple[float, int, int]]:
        """Each source start that can take the next band, with its best shift and cost."""
        cands: list[tuple[float, int, int]] = []
        for s in range(0, rows - hh, 3):
            if any(s < u1 + gap and s + hh + gap > u0 for u0, u1 in used):
                continue  # no source row twice in one Patch, with a gap
            if used and abs(s - (used[-1][1] - OVERLAP)) < 150:
                continue  # never the source's own continuation (real ground as it lies)
            if min(s + hh, C3_ROWS[1]) > max(s, C3_ROWS[0]) and abs(s - C3_ROWS[0] - y) < NEAR:
                continue  # C3's own ground near its place in C3
            ref = x0 if not layers else float(np.mean(xt[y : y + OVERLAP]))
            d0 = int(round(float(np.mean(xc[s : s + OVERLAP])) - ref))
            best: tuple[float, int, int] | None = None
            for d in range(d0 - 10, d0 + 11, 2):
                if d < 0 or d + N > cols:
                    continue
                bc = xc[s : s + hh] - d
                if bc.min() < lo or bc.max() > hi:
                    continue
                cost = ((float(np.mean(fw[s : s + hh])) - fw_want) / 50.0) ** 2
                if layers:
                    diff = z[s : s + OVERLAP, d : d + N] - canvas[y : y + OVERLAP]
                    off = float(diff.mean())
                    cost += float(np.mean((diff - off) ** 2)) / 100.0 + (off / 30.0) ** 2
                if best is None or cost < best[0]:
                    best = (cost, s, d)
            if best is not None:
                cands.append(best)
        return cands

    while not layers or y < N - OVERLAP:
        want = min(int(rng.integers(120, 181)), N - y)
        if OVERLAP < N - (y + want - OVERLAP) < THIN:
            want = (
                N - y
            )  # the next band would be a thin strip along the edge: run this one to the edge
        cands: list[tuple[float, int, int]] = []
        hs = [want] + list(range(want - 20, OVERLAP + 20, -20))
        for hh, gap in [
            (h, g) for g in (60, 0) for h in hs
        ]:  # shorter bands, then no gap, before giving up
            cands = fits(hh, gap)
            if cands:
                break
        if not cands:
            raise RuntimeError(f"seed {seed}: no band fits at Patch row {y}")
        cands.sort()
        if not layers:  # the first band: any that fits, so Seeds don't all open the same way
            pool = cands
        else:
            per_region: dict[int, tuple[float, int, int]] = {}
            for cand in cands:  # sorted by cost, so the first start seen in a region is its best
                per_region.setdefault(cand[1] // REGION, cand)
            regions = sorted(per_region.values())
            # the next-best region costs 1.4-2x
            pool = [c for c in regions if c[0] <= regions[0][0] * 2.0 + 0.2][:6]
        _, s, d = pool[int(rng.integers(len(pool)))]
        band = z[s : s + hh, d : d + N].copy()
        k = len(layers)
        if k == 0:
            canvas[:hh] = band
            label[:hh] = 0
        else:
            diff = band[:OVERLAP] - canvas[y : y + OVERLAP]
            cut = min_cut_rows((diff - diff.mean()) ** 2)
            for c in range(N):
                canvas[y + cut[c] : y + hh, c] = band[cut[c] :, c]
                label[y + cut[c] : y + hh, c] = k
        xt[y : y + hh] = xc[s : s + hh] - d
        used.append((s, s + hh))
        layers.append((y, band))
        bands.append({"dem_row": s + SQ[0], "rows": hh, "dem_col": d + SQ[2], "patch_row": y})
        y += hh - OVERLAP
    return {
        "z": blend(layers, label),
        "raw": canvas,
        "label": label,
        "bands": bands,
        "crest": xt,
        "x0": x0,
        "fw_want": fw_want,
    }


def blend(layers: list[tuple[int, Arr]], label: IArr) -> Arr:
    """Gradient-domain join: each band's own slopes; across a join, the mean of both bands'."""
    k_n = len(layers)
    gy_k = np.full((k_n, N - 1, N), np.nan)
    gx_k = np.full((k_n, N, N - 1), np.nan)
    for k, (y, b) in enumerate(layers):
        gy_k[k, y : y + b.shape[0] - 1] = np.diff(b, axis=0)
        gx_k[k, y : y + b.shape[0]] = np.diff(b, axis=1)

    def pick(g: Arr, a: IArr, b: IArr) -> Arr:
        i, j = np.indices(a.shape)
        ga, gb = g[a, i, j], g[b, i, j]
        both = np.where(np.isnan(gb), ga, np.where(np.isnan(ga), gb, 0.5 * (ga + gb)))
        return np.asarray(np.where(a == b, ga, both))

    gy = pick(gy_k, label[:-1, :], label[1:, :])
    gx = pick(gx_k, label[:, :-1], label[:, 1:])
    u = poisson(gx, gy)
    y0, first = layers[0]
    return np.asarray(u - u[: first.shape[0]].mean() + first.mean())
