"""Flow routing and stream-power incision (numba).

Methods:
- Depression filling: priority flood (Barnes, Lehman and Mulla 2014, "Priority-flood: an optimal
  depression-filling and watershed-labeling algorithm", Computers & Geosciences 62).
- Flow direction: D8, steepest descent to one of eight neighbours (O'Callaghan and Mark 1984).
- Incision: the stream power law E = K A^m S^n, solved implicitly for n = 1 in receiver order
  (Braun and Willett 2013, Geomorphology 180-181, 170-179).
"""

import heapq
from typing import Any

import numpy as np
from common import Arr
from numba import njit  # type: ignore[import-not-found]

DR = np.array([-1, -1, -1, 0, 0, 1, 1, 1])
DC = np.array([-1, 0, 1, -1, 1, -1, 0, 1])
DD = np.array([1.4142135, 1, 1.4142135, 1, 1, 1.4142135, 1, 1.4142135])


def fill(z: Arr, eps: float = 1e-4) -> Arr:
    """Priority flood from the edges; every cell drains to an edge afterwards."""
    h, w = z.shape
    out = z.copy()
    seen = np.zeros(z.shape, bool)
    pq: list[tuple[float, int, int]] = []
    for r in range(h):
        for c in (0, w - 1):
            heapq.heappush(pq, (out[r, c], r, c))
            seen[r, c] = True
    for c in range(1, w - 1):
        for r in (0, h - 1):
            heapq.heappush(pq, (out[r, c], r, c))
            seen[r, c] = True
    while pq:
        v, r, c = heapq.heappop(pq)
        for k in range(8):
            rr, cc = r + DR[k], c + DC[k]
            if 0 <= rr < h and 0 <= cc < w and not seen[rr, cc]:
                seen[rr, cc] = True
                if out[rr, cc] <= v:
                    out[rr, cc] = v + eps
                heapq.heappush(pq, (out[rr, cc], rr, cc))
    return out


@njit(cache=True)  # type: ignore[untyped-decorator]
def receivers(z: Arr, cell: float) -> tuple[Any, Any]:
    h, w = z.shape
    rec = np.arange(h * w)
    dist = np.ones(h * w) * cell
    for r in range(h):
        for c in range(w):
            best = 0.0
            for k in range(8):
                rr, cc = r + DR[k], c + DC[k]
                if 0 <= rr < h and 0 <= cc < w:
                    d = DD[k] * cell
                    s = (z[r, c] - z[rr, cc]) / d
                    if s > best:
                        best = s
                        rec[r * w + c] = rr * w + cc
                        dist[r * w + c] = d
    return rec, dist


@njit(cache=True)  # type: ignore[untyped-decorator]
def stack_order(rec: Any) -> Any:
    """Cells ordered so every receiver comes before its donors (Braun and Willett 2013)."""
    n = rec.size
    ndon = np.zeros(n, np.int64)
    for i in range(n):
        if rec[i] != i:
            ndon[rec[i]] += 1
    start = np.zeros(n + 1, np.int64)
    for i in range(n):
        start[i + 1] = start[i] + ndon[i]
    don = np.zeros(max(start[n], 1), np.int64)
    fillc = np.zeros(n, np.int64)
    for i in range(n):
        j = rec[i]
        if j != i:
            don[start[j] + fillc[j]] = i
            fillc[j] += 1
    order = np.zeros(n, np.int64)
    k = 0
    todo = np.zeros(n, np.int64)
    for b in range(n):
        if rec[b] != b:
            continue
        top = 0
        todo[0] = b
        top = 1
        while top > 0:
            top -= 1
            i = todo[top]
            order[k] = i
            k += 1
            for q in range(start[i], start[i + 1]):
                todo[top] = don[q]
                top += 1
    return order


@njit(cache=True)  # type: ignore[untyped-decorator]
def accumulate(rec: Any, order: Any, cell_area: float) -> Any:
    a = np.ones(rec.size) * cell_area
    for q in range(order.size - 1, -1, -1):
        i = order[q]
        if rec[i] != i:
            a[rec[i]] += a[i]
    return a


def flow(z: Arr, cell: float) -> tuple[Arr, Any, Any, Any, Any]:
    """Filled heights, receivers, distances, stack order and drainage area (m^2), all flat."""
    zf = fill(z)
    rec, dist = receivers(zf, cell)
    order = stack_order(rec)
    area = accumulate(rec, order, cell * cell)
    return zf, rec, dist, order, area


@njit(cache=True)  # type: ignore[untyped-decorator]
def incise(z: Arr, rec: Any, dist: Any, order: Any, area: Any, k: Any, m: float, dt: float) -> Any:
    """One implicit stream-power step, n = 1. k is per-cell erodibility (flat array)."""
    zf = z.ravel().copy()
    for q in range(order.size):
        i = order[q]
        j = rec[i]
        if j == i:
            continue
        f = k[i] * dt * area[i] ** m / dist[i]
        zn = (zf[i] + f * zf[j]) / (1.0 + f)
        if zn < zf[i]:
            zf[i] = max(zn, zf[j])
    return zf.reshape(z.shape)
