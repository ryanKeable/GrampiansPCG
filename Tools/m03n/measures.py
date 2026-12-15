"""Form measures on any 4x4 km height field at 10 m (the reference windows or a generated Patch).

One function per form. Each returns plain numbers (they diagnose; pictures judge) and the
cells or lines it found, so the pictures show exactly what was measured.
Orientation: rows run north to south, columns west to east; the cuesta's scarp faces east.
"""

from __future__ import annotations

from typing import Any

import numpy as np
from common import CELL_M, Arr, slope_deg
from hydro import flow
from scipy.ndimage import gaussian_filter, uniform_filter1d  # type: ignore[import-untyped]
from scipy.signal import find_peaks  # type: ignore[import-untyped]

OFF = np.arange(-2000, 2001, 10)  # cross-profile offsets from the crest, metres (west negative)


def crest(z: Arr, track: int = 15) -> Arr:
    """Crest column per row: start at the highest point, follow the ridge row by row."""
    zs = gaussian_filter(z, 2)
    h, w = z.shape
    r0, c0 = (int(v) for v in np.unravel_index(np.nanargmax(zs), z.shape))
    cx = np.zeros(h, int)
    cx[r0] = c0
    for rng in (range(r0 + 1, h), range(r0 - 1, -1, -1)):
        prev = c0
        for r in rng:
            lo, hi = max(prev - track, 0), min(prev + track + 1, w)
            prev = lo + int(np.argmax(zs[r, lo:hi]))
            cx[r] = prev
    return cx


def cross_profiles(z: Arr, cx: Arr) -> Arr:
    """Height minus crest height at each offset across strike, one row per DEM row."""
    h, w = z.shape
    out = np.full((h, OFF.size), np.nan)
    idx = (OFF / CELL_M).astype(int)
    for r in range(h):
        cols = cx[r] + idx
        ok = (cols >= 0) & (cols < w)
        out[r, ok] = z[r, cols[ok]] - z[r, cx[r]]
    return out


def _side(drop: Arr, frac: float = 0.9) -> tuple[int, float]:
    """Distance (cells) and height at which a one-sided drop first reaches frac of its max."""
    d = np.nan_to_num(drop, nan=-1e9)
    m = d.max()
    if m <= 0:
        return 0, 0.0
    k = int(np.argmax(d >= frac * m))
    return k, float(d[k])


def cuesta(z: Arr) -> dict[str, Any]:
    """Crest line, scarp (east face) and dip slope (west face)."""
    cx = crest(z)
    prof = cross_profiles(z, cx)
    mid = OFF.size // 2
    east = -prof[:, mid : mid + 101]  # 0..1000 m east, as drop below crest
    west = -prof[:, mid - 200 : mid + 1][:, ::-1]  # 0..2000 m west
    sc = np.array([_side(e) for e in east])
    dp = np.array([_side(wv) for wv in west])
    crest_z = z[np.arange(z.shape[0]), cx]
    zs = gaussian_filter(crest_z, 3)
    notches, props = find_peaks(-zs, prominence=25)
    scarp_grad = np.nanmedian(sc[:, 1] / np.maximum(sc[:, 0] * CELL_M, 10))
    dip_grad = np.nanmedian(dp[:, 1] / np.maximum(dp[:, 0] * CELL_M, 10))
    return {
        "crest_col": cx,
        "scarp_foot_col": cx + sc[:, 0].astype(int),
        "dip_foot_col": cx - dp[:, 0].astype(int),
        "profile": prof,
        "crest_z": crest_z,
        "notch_rows": notches,
        "m": {
            "crest_height_m_min_med_max": [
                round(float(v)) for v in np.percentile(crest_z, [0, 50, 100])
            ],
            "crest_x_km_median": round(float(np.median(cx)) * CELL_M / 1000, 2),
            "crest_wander_m_sd": round(
                float(np.std(cx - uniform_filter1d(cx.astype(float), 200))) * CELL_M
            ),
            "crest_bearing_deg": round(
                float(np.degrees(np.arctan2(np.polyfit(np.arange(cx.size), cx, 1)[0], 1))), 1
            ),
            "crest_notches_25m": int(notches.size),
            "scarp_height_m_med": round(float(np.median(sc[:, 1]))),
            "scarp_width_m_med": round(float(np.median(sc[:, 0])) * CELL_M),
            "scarp_gradient_med": round(float(scarp_grad), 2),
            "dip_slope_height_m_med": round(float(np.median(dp[:, 1]))),
            "dip_slope_width_m_med": round(float(np.median(dp[:, 0])) * CELL_M),
            "dip_slope_gradient_med": round(float(dip_grad), 2),
            "asymmetry_scarp_over_dip": round(float(scarp_grad / max(dip_grad, 1e-3)), 1),
        },
    }


def cliffs(z: Arr, cu: dict[str, Any]) -> dict[str, Any]:
    s = slope_deg(z)
    steep = s > 45
    h, w = z.shape
    cols = np.arange(w)[None, :]
    band = (cols >= cu["crest_col"][:, None] - 5) & (cols <= cu["scarp_foot_col"][:, None])
    rows_with = (steep & band).any(axis=1)
    return {
        "mask": steep,
        "m": {
            "share_over_45deg": round(float(steep.mean()), 4),
            "share_of_steep_on_scarp": round(float((steep & band).sum() / max(steep.sum(), 1)), 2),
            "share_of_rows_with_cliff_on_scarp": round(float(rows_with.mean()), 2),
            "share_over_30deg": round(float((s > 30).mean()), 3),
        },
    }


def dip_valleys(z: Arr, cu: dict[str, Any]) -> dict[str, Any]:
    """Valleys crossing north-south lines on the dip slope, 400-1200 m west of the crest."""
    h, w = z.shape
    pts, counts, depths = [], [], []
    for off in (400, 800, 1200):
        cols = cu["crest_col"] - int(off / CELL_M)
        ok = cols >= 0
        if ok.sum() < 100:
            continue
        rows = np.arange(h)[ok]
        line = z[rows, cols[ok]]
        detr = line - uniform_filter1d(line, 60)
        pk, pr = find_peaks(-detr, prominence=8, distance=8)
        counts.append(pk.size * h / ok.sum())
        depths += list(pr["prominences"])
        pts += [(rows[p], cols[ok][p]) for p in pk]
    n = np.mean(counts) if counts else 0.0
    return {
        "points": np.array(pts).reshape(-1, 2),
        "m": {
            "valleys_per_4km": round(float(n), 1),
            "spacing_m": round(4000 / n) if n else None,
            "depth_m_med": round(float(np.median(depths)), 1) if depths else None,
            "depth_m_p90": round(float(np.percentile(depths, 90)), 1) if depths else None,
        },
    }


def drainage(z: Arr, cu: dict[str, Any]) -> dict[str, Any]:
    """Creek and channels from D8 flow on the filled heights."""
    zf, rec, dist, order, area = flow(z, CELL_M)
    h, w = z.shape
    A = area.reshape(h, w)
    chan = A >= 0.05e6
    cols = np.arange(w)[None, :]
    east = cols > cu["scarp_foot_col"][:, None]
    # Trunk: the biggest outlet east of the scarp foot, traced upstream by the largest donor.
    edge = np.zeros_like(chan)
    edge[[0, -1], :] = True
    edge[:, [0, -1]] = True
    cand = np.where((edge & east).ravel(), area, 0)
    trail: list[int] = []
    if cand.max() > 0:
        i = int(np.argmax(cand))
        donors: dict[int, list[int]] = {}
        for j, rj in enumerate(rec):
            if rj != j:
                donors.setdefault(rj, []).append(j)
        while True:
            trail.append(i)
            ds = donors.get(i)
            if not ds:
                break
            i = max(ds, key=lambda d: area[d])
            if area[i] < 0.2e6:
                break
    path = np.array(trail, dtype=np.int64)
    pr, pc = np.divmod(path, w) if path.size else (np.array([], int), np.array([], int))
    m: dict[str, Any] = {
        "drainage_density_km_per_km2": round(float(chan.sum() * CELL_M / 1000 / 16), 2)
    }
    if path.size > 20:
        seg = np.hypot(np.diff(pr), np.diff(pc)).sum()
        straight = np.hypot(pr[-1] - pr[0], pc[-1] - pc[0])
        side = []
        for r, c in zip(pr[::10], pc[::10], strict=True):
            lo, hi = max(c - 10, 0), min(c + 11, w)
            side.append(np.median(np.r_[z[r, lo:c], z[r, c + 1 : hi]]) - z[r, c])
        out_r, out_c = pr[0], pc[0]
        m.update(
            {
                "creek_length_km": round(float(seg) * CELL_M / 1000, 2),
                "creek_sinuosity": round(float(seg / max(straight, 1)), 2),
                "creek_flows_to": "N"
                if out_r == 0
                else "S"
                if out_r == h - 1
                else "W"
                if out_c == 0
                else "E",
                "creek_outlet_area_km2": round(float(area[path[0]]) / 1e6, 1),
                "creek_incision_m_med": round(float(np.median(side)), 1),
                "creek_x_km_med": round(float(np.median(pc)) * CELL_M / 1000, 2),
                "creek_gap_from_scarp_foot_m_med": round(
                    float(np.median(pc - cu["scarp_foot_col"][pr])) * CELL_M
                ),
            }
        )
    return {"channels": chan, "trunk": (pr, pc), "area": A, "m": m}


def floor_and_east(z: Arr, cu: dict[str, Any], dr: dict[str, Any]) -> dict[str, Any]:
    """Strike-valley floor (gentle ground east of the scarp foot) and the eastern hills.

    Hills are counted only east of the creek (the trunk channel), so the scarp's footslope
    west of the floor is not taken for hills."""
    h, w = z.shape
    s = slope_deg(gaussian_filter(z, 1.5))
    cols = np.arange(w)[None, :]
    east = cols > cu["scarp_foot_col"][:, None]
    floor = east & (s < 4)
    widths, fz = [], []
    for r in range(h):
        run, best, bstart = 0, 0, 0
        for c in range(cu["scarp_foot_col"][r] + 1, w):
            run = run + 1 if floor[r, c] else 0
            if run > best:
                best, bstart = run, c - run + 1
        widths.append(best * CELL_M)
        if best:
            fz.append(np.median(z[r, bstart : bstart + best]))
    fzm = float(np.median(fz)) if fz else float("nan")
    pr, pc = dr["trunk"]
    if len(pr) > 20:
        order = np.argsort(pr)
        creek_col = np.interp(np.arange(h), pr[order], pc[order])
    else:
        creek_col = cu["scarp_foot_col"].astype(float)
    hills = east & ~floor & (z > fzm + 20) & (cols > creek_col[:, None])
    hz = z[hills]
    first = [int(np.argmax(hills[r])) - int(cu["crest_col"][r]) for r in range(h) if hills[r].any()]
    crest_med = float(np.median(cu["crest_z"]))
    return {
        "floor": floor,
        "hills": hills,
        "m": {
            "floor_width_m_med": round(float(np.median(widths))),
            "hills_start_from_crest_m": round(float(np.median(first)) * CELL_M) if first else None,
            "floor_width_m_p10_p90": [round(float(v)) for v in np.percentile(widths, [10, 90])],
            "floor_below_crest_m": round(crest_med - fzm),
            "east_hills_share": round(float(hills.mean()), 3),
            "east_hills_relief_m": round(float(np.percentile(hz, 95) - fzm)) if hz.size else 0,
            "east_hills_rough_m_sd": round(float(np.std(hz - gaussian_filter(z, 20)[hills])))
            if hz.size
            else 0,
        },
    }


def west_lowland(z: Arr, cu: dict[str, Any]) -> dict[str, Any]:
    h, w = z.shape
    cols = np.arange(w)[None, :]
    west = cols < cu["dip_foot_col"][:, None]
    s = slope_deg(gaussian_filter(z, 1.5))
    low = west & (s < 5)
    crest_med = float(np.median(cu["crest_z"]))
    return {
        "mask": low,
        "m": {
            "lowland_share": round(float(low.mean()), 3),
            "lowland_below_crest_m": round(crest_med - float(np.median(z[low])))
            if low.any()
            else None,
            "dip_foot_x_km_med": round(float(np.median(cu["dip_foot_col"])) * CELL_M / 1000, 2),
        },
    }


def measure_all(z: Arr) -> dict[str, Any]:
    cu = cuesta(z)
    out = {"cuesta": cu, "cliffs": cliffs(z, cu), "dip_valleys": dip_valleys(z, cu)}
    out["drainage"] = drainage(z, cu)
    out["floor_east"] = floor_and_east(z, cu, out["drainage"])
    out["west"] = west_lowland(z, cu)
    return out


def numbers(res: dict[str, Any]) -> dict[str, Any]:
    return {k: v["m"] for k, v in res.items()}
