"""The crest layer: a Seeded crest line with peaks and saddles, and a cuesta cross-section swept
along it. Moved unchanged from the crest test's try 4 (.scratch/crest-line/scripts/crest.py,
accepted by the author 2026-12-11; card done/backlog-crest-line-layer-2026-12-11.md).

The height trend along the crest (summit, fall north of it) shapes the crest and the ground
within a few hundred metres of it; the far dip slope and the ground east of the cliff follow a
slow level (the relief smoothed along y), so the summit can't tilt whole rows.

Patch frame: x east, y north, metres from the SW corner; array row 0 is the north edge.
Values fitted to C3 or C5 are marked "fit:".
"""

from collections.abc import Callable
from dataclasses import dataclass
from typing import Any, NamedTuple

import numpy as np
from numpy.typing import NDArray

from .streams import stream

F = NDArray[np.floating[Any]]
N, CELL, SIZE = 400, 10.0, 4000.0

# Measured on the real 16 km strip (crest test, .scratch/crest-line/out/measure.json, 04's
# step 4c detector): spacings between neighbouring peaks, and drops from a peak to its saddle.
PEAK_SPACING_M = [
    120.0, 140.0, 140.0, 160.0, 200.0, 240.0, 280.0, 380.0, 380.0, 400.0,
    440.0, 600.0, 640.0, 740.0, 780.0, 1060.0, 1080.0, 1080.0, 1200.0, 1340.0,
]  # fmt: skip
PEAK_SADDLE_DROP_M = [
    8.1, 11.8, 12.4, 21.7, 33.5, 45.8, 48.5, 48.5, 53.0, 54.4, 54.7, 71.5,
    109.8, 118.3, 119.4, 121.5, 136.0, 137.6, 149.9, 162.2, 185.4, 188.1, 201.1, 204.4,
]  # fmt: skip
SPACINGS = np.array([s for s in PEAK_SPACING_M if s >= 200.0])  # minimum gap 200 m
DROPS = np.array([d for d in PEAK_SADDLE_DROP_M if d >= 20.0])  # the detector's floor


@dataclass(frozen=True)
class Dials:
    """Author-set, not random."""

    base_south: float = 372.0  # objective: the valley low line, m, at the south edge
    base_north: float = 318.0  # and at the north edge


class Crest(NamedTuple):
    z: F  # heights, m, N x N
    xc: F  # the crest's x per row, m
    h: F  # the trend along the crest per row, m
    info: dict[str, Any]  # every drawn value


def softplus(v: F, w: float) -> F:
    """max(v, 0) with the corner rounded over about w metres."""
    out: F = w * np.logaddexp(0, v / w)
    return out


def slow(f: Callable[[F], F], sigma: float = 500.0) -> F:
    """f(y) smoothed along y with a Gaussian (sigma in metres), at the Patch rows. f is evaluated
    past both edges first, so the edges are not bent by padding."""
    pad = int(np.ceil(3 * sigma / CELL))
    ye = SIZE - (np.arange(-pad, N + pad) + 0.5) * CELL
    g = np.exp(-0.5 * (np.arange(-pad, pad + 1) * CELL / sigma) ** 2)
    return np.convolve(f(ye), g / g.sum(), mode="valid")


def crest_line(seed: int, y: F) -> tuple[F, dict[str, float]]:
    r = stream(seed, "crest.line")
    x0 = r.uniform(900, 1500)  # fit: C3 1031 m; C5 1760-2500 m
    bearing = np.radians(r.uniform(0, 15))  # objective: N to NNE (C3 +5 deg)
    bend = np.zeros_like(y)
    for _ in range(2):
        lam, ph = r.uniform(1500, 5000), r.uniform(0, 2 * np.pi)
        bend += np.sin(2 * np.pi * y / lam + ph)
    bend *= r.uniform(65, 110) / max(bend.std(), 1e-6)  # C3 68 m, C5 105 m (std about a line)
    return x0 + np.tan(bearing) * y + bend, {"x0": x0, "bearing_deg": np.degrees(bearing)}


def crest_height(seed: int) -> tuple[Callable[[F], F], F, F, dict[str, Any]]:
    """Trend rising to a summit in the north third, and the peaks along it (peaks are placed as
    single soft shapes in build(); saddles are the low ground between them)."""
    r = stream(seed, "crest.height")
    ys = r.uniform(2600, 3700)  # objective: summit near the north
    H = r.uniform(860, 990)  # C3 913 m, C5 989 m
    hS = r.uniform(500, 620)  # crest at the south edge (C3 ~550)
    fallN = r.uniform(100, 250)  # C3: about 200 m in 500 m north of the summit
    wN = r.uniform(500, 1200)
    q = r.uniform(0.7, 1.5)
    # peaks: spacings drawn from the strip, jittered
    pks = [-r.uniform(0, SPACINGS.max())]
    while pks[-1] < SIZE + 1500:
        pks.append(pks[-1] + r.choice(SPACINGS) * r.uniform(0.8, 1.2))
    pk = np.array(pks)
    i_s = int(np.argmin(abs(pk - ys)))
    pk[i_s] = ys  # a peak sits on the summit
    a = r.choice(DROPS, len(pk)) / 2
    a[i_s] = max(a[i_s], np.percentile(DROPS, 75) / 2)
    Ht = H - a[i_s]

    def trend(v: F) -> F:
        v = np.asarray(v, float)
        south = hS + (Ht - hS) * (1 - np.cos(np.pi * np.clip(v / ys, 0, 1) ** q)) / 2
        north = Ht - fallN * (1 - np.cos(np.pi * np.clip((v - ys) / wN, 0, 1))) / 2
        out: F = np.where(v <= ys, south, north)
        return out

    # the summit stays highest
    a = np.where(np.arange(len(pk)) == i_s, a, np.minimum(a, H - 15 - trend(pk)))
    info = {
        "summit_y": ys,
        "summit_z": H,
        "south_z": hS,
        "north_fall": fallN,
        "peaks_y": pk[(pk > 0) & (pk < SIZE)].round().tolist(),
    }
    return trend, pk, a, info


def build(seed: int, dials: Dials) -> Crest:
    y = SIZE - (np.arange(N) + 0.5) * CELL  # row 0 = north edge
    x = (np.arange(N) + 0.5) * CELL
    xc, i1 = crest_line(seed, y)
    trend, pk, a, i2 = crest_height(seed)
    rm = stream(seed, "crest.peak_shapes")
    B = rm.uniform(0.4, 0.6) * np.median(DROPS)  # saddle level below the trend
    r = stream(seed, "crest.section")
    fall = dials.base_south - dials.base_north

    def base_at(v: F) -> F:
        return dials.base_south - fall * v / SIZE

    base = base_at(y)
    k = r.uniform(0.3, 2.5)  # dip slope: 0.3 ~ plane (C5), 2.5 concave (C3)
    past = r.uniform(0, 300)  # dip slope meets base level at or past the west edge
    wc_s, wc_n = r.uniform(450, 600), r.uniform(300, 400)  # cliff width, south/north (fit: C3)
    ap_s, ap_n = r.uniform(5, 9), r.uniform(11, 15)  # apron slope, deg (objective 7 / 13)
    fl_s, fl_n = r.uniform(300, 600), r.uniform(50, 150)  # valley floor width
    rise = np.tan(np.radians(r.uniform(2, 3)))  # east rise
    f = y / SIZE
    Wc = wc_s + (wc_n - wc_s) * f
    tap = np.tan(np.radians(ap_s + (ap_n - ap_s) * f))
    Fl = fl_s + (fl_n - fl_s) * f

    def relief_at(v: F) -> F:
        out: F = np.maximum(trend(v) - B - base_at(v), 20)  # the swept ridge runs at saddle level
        return out

    relief = relief_at(y)
    # The trend (the summit and the fall north of it) shapes only the crest and the ground near
    # it. The far dip slope, the apron and everything east of it follow a slow level: the relief
    # smoothed along y (Gaussian, sigma 500 m). With each row's whole relief (try 3), the fall
    # north of the summit tilted the whole slope at once and drew E-W seams.
    rel_s = slow(relief_at)
    north_part = np.clip((rel_s + base - 550) / 350, 0, 1)
    apron_h = np.minimum(rel_s * 0.5 * north_part, rel_s - 20)  # fit: C3 S/N
    cliff = relief - apron_h

    X = x[None, :]
    u = X - xc[:, None]  # metres east of the crest
    uc = np.sqrt(u**2 + 30.0**2) - 30.0  # rounds the crest over ~30 m
    Dw = (xc + past)[:, None]
    tw = np.clip(uc / Dw, 0, 1)
    gw = (np.exp(-k * tw) - np.exp(-k)) / (1 - np.exp(-k))
    near = np.exp(-((uc / 400.0) ** 2))  # the trend's own shape fades over ~400 m
    zw = base[:, None] + (rel_s[:, None] + (relief - rel_s)[:, None] * near) * gw
    tc = np.clip(uc / Wc[:, None], 0, 1)
    s = tc * tc * (3 - 2 * tc)
    apron = apron_h[:, None]
    ua = np.maximum(uc - Wc[:, None], 0)
    # Scaled so it starts at exactly the apron height: unscaled, softplus added 15*ln2 = 10 m
    # where the apron is low (the south), a step that drew a thin lit N-S line along the crest.
    za = softplus(apron - tap[:, None] * ua, 15) * apron / softplus(apron, 15)
    lenA = apron / tap[:, None]
    ue = softplus(ua - lenA - Fl[:, None], 60)
    ze = base[:, None] + cliff[:, None] * (1 - s) + za + rise * ue
    z = np.where(u < 0, zw, ze)
    # Each peak is one soft shape on the crest line, sized by its drop to the saddles
    # (prominence) and by its gaps to its neighbours; it bulges a little down the dip slope.
    Y = y[:, None]
    for i, yp in enumerate(pk):
        gl = yp - pk[i - 1] if i > 0 else 600.0
        gr = pk[i + 1] - yp if i + 1 < len(pk) else 600.0
        # The side with the longer gap is at most twice the shorter, and the shape is no wider
        # across the crest than along it, so a close pair of peaks can't make an E-W bar.
        g0 = min(gl, gr)
        sy = np.where(Y < yp, 0.3 * min(gl, 2 * g0), 0.3 * min(gr, 2 * g0))
        sw = rm.uniform(0.7, 1.0) * max(0.3 * g0, 60.0)
        se = Wc[:, None] / 3
        su = np.where(u < 0, sw, se)
        z += (a[i] + B) * np.exp(-0.5 * ((Y - yp) / sy) ** 2 - 0.5 * (u / su) ** 2)
    info = {
        "seed": seed,
        **i1,
        **i2,
        "saddle_level_below_trend": B,
        "dip_k": k,
        "dip_past_west_edge": past,
        "cliff_width_s_n": [wc_s, wc_n],
        "apron_deg_s_n": [ap_s, ap_n],
    }
    return Crest(z, xc, trend(y), info)
