"""The crest line item: a Seeded crest line, the height trend along it, its peaks and saddles, and
the peaks' shape term. From the crest test's try 4 (accepted by the author 2026-12-11; card
done/backlog-crest-line-layer-2026-12-11.md), split from the sweep on 2026-12-11 (COMPOSITION.md).

Reads only the Seed (its streams crest.line, crest.height, crest.peak_shapes, crest.peak_east).
The sweep reads its planform `xc` and its trend less the saddle level `B`.
Values fitted to C3 or C5 are marked "fit:".
"""

from collections.abc import Callable
from typing import Any, NamedTuple

import numpy as np

from .shape import SIZE, F, X, Y
from .streams import stream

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


class Line(NamedTuple):
    xc: F  # the crest's x per row, m
    trend: Callable[[F], F]  # the trend along the crest, m, at any y
    B: float  # the saddle level below the trend, m
    pk: F  # the peaks' y, m (some past the Patch edges)
    a: F  # each peak's half-drop to its saddles, m
    sw: F  # each peak's width down the dip slope (west), m
    se: F  # the peaks' width down the cliff (east), m, per row
    info: dict[str, Any]  # every drawn value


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
    single soft shapes in peaks(); saddles are the low ground between them)."""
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


def gaps(pk: F, i: int) -> tuple[float, float]:
    """A peak's gaps to its south and north neighbours, m (600 m past the last one)."""
    gl = pk[i] - pk[i - 1] if i > 0 else 600.0
    gr = pk[i + 1] - pk[i] if i + 1 < len(pk) else 600.0
    return float(gl), float(gr)


def line(seed: int) -> Line:
    xc, i1 = crest_line(seed, Y)
    trend, pk, a, i2 = crest_height(seed)
    rm = stream(seed, "crest.peak_shapes")
    B = rm.uniform(0.4, 0.6) * np.median(DROPS)  # first draw: the saddle level below the trend
    sw = np.array(
        [rm.uniform(0.7, 1.0) * max(0.3 * min(gaps(pk, i)), 60.0) for i in range(len(pk))]
    )
    # The width down the cliff, south and north: the ranges try 4 gave as a third of the cliff's
    # width (450-600 m south, 300-400 m north), now drawn by the crest line itself.
    re = stream(seed, "crest.peak_east")
    se_s, se_n = re.uniform(150, 200), re.uniform(100, 400 / 3)
    se = se_s + (se_n - se_s) * Y / SIZE
    info = {**i1, **i2, "saddle_level_below_trend": B, "peak_east_s_n": [se_s, se_n]}
    return Line(xc, trend, float(B), pk, a, sw, se, info)


def peaks(ln: Line) -> F:
    """The peaks' term: each peak is one soft shape on the crest line, sized by its drop to the
    saddles (prominence) and by its gaps to its neighbours; it bulges a little down the dip slope
    and down the cliff. Added onto the ground under it, so its amplitude is its prominence."""
    Yc = Y[:, None]
    u = X[None, :] - ln.xc[:, None]  # metres east of the crest
    z: F = np.zeros_like(u)
    for i, yp in enumerate(ln.pk):
        gl, gr = gaps(ln.pk, i)
        # The side with the longer gap is at most twice the shorter, and the shape is no wider
        # across the crest than along it, so a close pair of peaks can't make an E-W bar.
        g0 = min(gl, gr)
        sy = np.where(Yc < yp, 0.3 * min(gl, 2 * g0), 0.3 * min(gr, 2 * g0))
        su = np.where(u < 0, ln.sw[i], ln.se[:, None])
        z += (ln.a[i] + ln.B) * np.exp(-0.5 * ((Yc - yp) / sy) ** 2 - 0.5 * (u / su) ** 2)
    return z
