"""Rock that slumps to a resting angle set by its layer (strata-controlled slopes).

Method: the slope a cell can hold depends on the rock it is cut in. A hard cap holds a free
face; soft rock below holds a lower angle that eases toward the base level (a waning debris
apron); alluvium at the base is nearly flat. The surface is the highest one at or below the
start surface whose every step to a lower neighbour is within that cell's angle: the steady
state of talus slumping (World Machine Thermal Erosion "repose angle"; Houdini HeightField
Erode "Strata Erodability" ramp, hardness by depth; Jako and Toth 2011 "local hardness factor"
on the talus angle). Solved as a shortest-path from the lowest cells (priority queue), so it is
exact for the steady state and needs no time steps.

Layer rule (one call per cell, from the neighbour it is reached from at height zq):
- depth = top[p] - zq below the bedding surface; depth < cap[p]: hard cap, slope tan_face;
- else hb = zq - base[p] above the base level; hb < h_alluv: alluvium, slope s_floor;
- else soft rock: s_lo + (s_hi - s_lo) * min(1, (hb - h_alluv) / h_apron) ** p_apron.
"""

from __future__ import annotations

import numpy as np
from common import Arr
from numba import njit  # type: ignore[import-not-found]


@njit(cache=True)  # type: ignore[untyped-decorator]
def _layer_slope(
    top: float,
    cap: float,
    base: float,
    zq: float,
    tan_face: float,
    s_floor: float,
    h_alluv: float,
    s_lo: float,
    s_hi: float,
    h_apron: float,
    p_apron: float,
) -> float:
    if top - zq < cap:
        return tan_face
    hb = zq - base
    if hb < h_alluv:
        return s_floor
    t = (hb - h_alluv) / h_apron
    t = min(max(t, 0.0), 1.0)
    return float(s_lo + (s_hi - s_lo) * t**p_apron)


@njit(cache=True)  # type: ignore[untyped-decorator]
def _repose(
    start: Arr,
    top: Arr,
    cap: Arr,
    base: Arr,
    tan_face: Arr,
    s_floor: float,
    h_alluv: Arr,
    s_lo: float,
    s_hi: float,
    h_apron: Arr,
    p_apron: float,
    cell: float,
) -> Arr:
    h, w = start.shape
    z = start.copy()
    cap_n = h * w * 9 + 1
    hv = np.empty(cap_n)
    hi = np.empty(cap_n, np.int64)
    n = 0
    dr = (-1, -1, -1, 0, 0, 1, 1, 1)
    dc = (-1, 0, 1, -1, 1, -1, 0, 1)
    dd = (1.4142135, 1.0, 1.4142135, 1.0, 1.0, 1.4142135, 1.0, 1.4142135)
    for i in range(h * w):
        k = n
        n += 1
        hv[k] = z.flat[i]
        hi[k] = i
        while k > 0:
            p = (k - 1) // 2
            if hv[p] <= hv[k]:
                break
            hv[p], hv[k] = hv[k], hv[p]
            hi[p], hi[k] = hi[k], hi[p]
            k = p
    while n > 0:
        v = hv[0]
        i = hi[0]
        n -= 1
        hv[0] = hv[n]
        hi[0] = hi[n]
        k = 0
        while True:
            a = 2 * k + 1
            if a >= n:
                break
            b = a + 1
            m = b if b < n and hv[b] < hv[a] else a
            if hv[k] <= hv[m]:
                break
            hv[m], hv[k] = hv[k], hv[m]
            hi[m], hi[k] = hi[k], hi[m]
            k = m
        if v > z.flat[i]:
            continue  # stale entry
        r = i // w
        c = i % w
        for q in range(8):
            rr = r + dr[q]
            cc = c + dc[q]
            if rr < 0 or rr >= h or cc < 0 or cc >= w:
                continue
            s = _layer_slope(
                top[rr, cc],
                cap[rr, cc],
                base[rr, cc],
                v,
                tan_face[rr, cc],
                s_floor,
                h_alluv[rr, cc],
                s_lo,
                s_hi,
                h_apron[rr, cc],
                p_apron,
            )
            cand = v + s * dd[q] * cell
            if cand < z[rr, cc]:
                z[rr, cc] = cand
                k = n
                n += 1
                hv[k] = cand
                hi[k] = rr * w + cc
                while k > 0:
                    p = (k - 1) // 2
                    if hv[p] <= hv[k]:
                        break
                    hv[p], hv[k] = hv[k], hv[p]
                    hi[p], hi[k] = hi[k], hi[p]
                    k = p
    return z


def repose(
    start: Arr,
    top: Arr,
    cap: Arr,
    base: Arr,
    tan_face: Arr,
    s_floor: float,
    h_alluv: Arr,
    s_lo: float,
    s_hi: float,
    h_apron: Arr,
    p_apron: float,
    cell: float,
) -> Arr:
    """Steady-state slumped surface (see module notes). Arrays share one shape."""
    f = [np.ascontiguousarray(a, dtype=np.float64) for a in (start, top, cap, base, tan_face)]
    return np.asarray(
        _repose(
            *f,
            float(s_floor),
            np.ascontiguousarray(h_alluv, dtype=np.float64),
            float(s_lo),
            float(s_hi),
            np.ascontiguousarray(h_apron, dtype=np.float64),
            float(p_apron),
            float(cell),
        ),
        dtype=np.float64,
    )


def climb_width(
    crest_z: Arr,
    dip_g: float,
    cap: Arr,
    base: Arr,
    tan_face: Arr,
    s_floor: float,
    h_alluv: Arr,
    s_lo: float,
    s_hi: float,
    h_apron: Arr,
    p_apron: float,
    step_m: float = 2.0,
) -> Arr:
    """Per row: how far east of the crest the same layer rule reaches the base level (m).
    The bedding surface rises east of the crest at the dip gradient, so depth grows as the
    ground falls."""
    z = crest_z.astype(np.float64).copy()
    x = np.zeros_like(z)
    going = z > base
    for _ in range(int(6000 / step_m)):
        if not going.any():
            break
        depth = crest_z + dip_g * x - z
        hb = z - base
        t = np.clip((hb - h_alluv) / h_apron, 0, 1)
        s = np.where(
            depth < cap,
            tan_face,
            np.where(hb < h_alluv, s_floor, s_lo + (s_hi - s_lo) * t**p_apron),
        )
        z = np.where(going, z - s * step_m, z)
        x = np.where(going, x + step_m, x)
        going = going & (z > base)
    return x


def slope_map(
    z: Arr,
    top: Arr,
    cap: Arr,
    base: Arr,
    tan_face: Arr,
    s_floor: float,
    h_alluv: Arr,
    s_lo: float,
    s_hi: float,
    h_apron: Arr,
    p_apron: float,
) -> Arr:
    """The layer rule evaluated once on a solved surface: each place's resting slope, fixed
    by where it sits in the layers. Later passes (after gullies cut in) use this map, so a
    gully floor does not flatten the slope around it."""
    hb = z - base
    t = np.clip((hb - h_alluv) / h_apron, 0, 1)
    soft = np.where(hb < h_alluv, s_floor, s_lo + (s_hi - s_lo) * t**p_apron)
    return np.asarray(np.where(top - z < cap + 0.5, tan_face, soft), dtype=np.float64)
