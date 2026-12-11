"""The sweep item: the cuesta cross-section (dip slope, cliff, apron, valley floor, east rise)
swept along the crest line. From the crest test's try 4, split from the crest line on 2026-12-11
(COMPOSITION.md); the valley floor follows the valley line from layer 2 (2026-12-11).

Reads the crest line's planform `xc` and its trend less the saddle level (`ridge`), the valley
line's creek `xv` and long profile `low`, and its own stream crest.section. Never reads the peaks'
term. Where the creek's line would run onto the apron, the sweep holds the creek at the apron's
foot: the one place the two lines meet.

The trend (summit, fall north of it) shapes the crest and the ground within a few hundred metres
of it; the far dip slope and the ground east of the cliff follow a slow level (the relief
smoothed along y), so the summit can't tilt whole rows.
"""

from collections.abc import Callable
from typing import Any

import numpy as np

from .shape import CELL, SIZE, F, X, Y, slow, softplus
from .streams import stream


def along(a: F, sigma: float) -> F:
    """A per-row value smoothed along y (Gaussian, sigma in metres): its straight-line trend is
    kept and only the bends about it are smoothed, so the edges aren't pulled."""
    b = np.polyfit(Y, a, 1)
    pad = int(np.ceil(3 * sigma / CELL))
    g = np.exp(-0.5 * (np.arange(-pad, pad + 1) * CELL / sigma) ** 2)
    res = np.pad(a - np.polyval(b, Y), pad, mode="reflect")
    out: F = np.polyval(b, Y) + np.convolve(res, g / g.sum(), mode="valid")
    return out


def sweep(
    seed: int, xc: F, ridge: Callable[[F], F], xv: F, low: Callable[[F], F]
) -> tuple[F, dict[str, Any]]:
    """The base surface over the Patch. `ridge(y)` is the crest's height at saddle level; `low(y)`
    the creek's height."""
    r = stream(seed, "crest.section")
    base_at = low
    base = base_at(Y)
    k = r.uniform(0.3, 2.5)  # dip slope: 0.3 ~ plane (C5), 2.5 concave (C3)
    past = r.uniform(0, 300)  # dip slope meets base level at or past the west edge
    wc_s, wc_n = r.uniform(450, 600), r.uniform(300, 400)  # cliff width, south/north (fit: C3)
    # The apron (go-ahead 2026-12-11-apron-fit; .scratch/apron-fit/out/fit2.json): it holds a share
    # of the relief and is gentler under a taller cliff. Two draws, in the place of try 3's two
    # apron-slope draws, so the draws after them keep their values.
    share = r.uniform(0.45, 0.6)  # C3: 0.41 / 0.52 / 0.72 (p10 / median / p90)
    slope_off = r.uniform(-2, 2)  # deg, inside C3's scatter about the fit (2.1 deg)
    fl_s, fl_n = r.uniform(300, 600), r.uniform(50, 150)  # valley floor width
    rise = np.tan(np.radians(r.uniform(2, 3)))  # east rise
    sw = np.tan(np.radians(r.uniform(0.5, 1.5)))  # low ground falling to the creek: "nearly level"
    f = Y / SIZE
    Wc = wc_s + (wc_n - wc_s) * f
    Fl = fl_s + (fl_n - fl_s) * f

    def relief_at(v: F) -> F:
        # The swept ridge runs at saddle level. The 20 m least relief is the sweep's own floor;
        # with today's dials it never binds on Seeds 42, 101, 202, 303 (smallest: 54 m).
        out: F = np.maximum(ridge(v) - base_at(v), 20)
        return out

    relief = relief_at(Y)
    # The trend (the summit and the fall north of it) shapes only the crest and the ground near
    # it. The far dip slope, the apron and everything east of it follow a slow level: the relief
    # smoothed along y (Gaussian, sigma 500 m). With each row's whole relief (try 3), the fall
    # north of the summit tilted the whole slope at once and drew E-W seams.
    rel_s = slow(relief_at)
    # The apron's height is its share of the slow relief; its slope falls as the cliff above it
    # grows (fit: C3, slope = 14.3 - 0.0173 x cliff height, deg and m); its width is height over
    # slope. Before the foot smoothing below, on C3's own relief this gave 479 / 1152 m south /
    # north against 440 / 1160.
    apron_h = share * rel_s
    tap0 = np.tan(np.radians(14.3 - 0.0173 * (rel_s - apron_h) + slope_off))
    # The apron's foot, smoothed along the range (sigma 500 m): neighbouring debris fans merge, so
    # the foot is smoother than the cliff above it. Unsmoothed it bent 137-215 m about a line
    # against the crest's 77-90 (apron try 1); the slope takes up the difference. fit: 500 m puts
    # the low line's bends at 76-144 m on the four Seeds, the strip's 75-139 (800 m gave 37-86).
    foot = along(xc + Wc + apron_h / tap0, 500.0)
    tap = apron_h / np.maximum(foot - xc - Wc, 50.0)
    cliff = relief - apron_h

    u = X[None, :] - xc[:, None]  # metres east of the crest
    uc = np.sqrt(u**2 + 30.0**2) - 30.0  # rounds the crest over ~30 m
    Dw = (xc + past)[:, None]
    tw = np.clip(uc / Dw, 0, 1)
    gw = (np.exp(-k * tw) - np.exp(-k)) / (1 - np.exp(-k))
    near = np.exp(-((uc / 400.0) ** 2))  # the trend's own shape fades over ~400 m
    zw = base[:, None] + (rel_s[:, None] + (relief - rel_s)[:, None] * near) * gw
    tc = np.clip(uc / Wc[:, None], 0, 1)
    s = tc * tc * (3 - 2 * tc)
    apron = apron_h[:, None]
    # Metres past the cliff's foot, rounded over ~40 m so the apron starts falling before the
    # cliff flattens out: a hard start left a flat bench that drew a bright N-S line (try 2).
    ua = softplus(uc - Wc[:, None], 40)
    # Scaled so it starts at exactly the apron height: unscaled, softplus added 15*ln2 = 10 m
    # where the apron is low (the south), a step that drew a thin lit N-S line along the crest.
    za = softplus(apron - tap[:, None] * ua, 15) * apron / softplus(apron, 15)
    lenA = apron / tap[:, None]
    d = np.maximum(ua - lenA, 0)  # metres east of the apron's foot
    # The creek, in metres east of the apron's foot; held at the foot (softly, over ~100 m) where
    # its line would run onto the apron or the cliff.
    c = softplus(np.sqrt((xv - xc) ** 2 + 30.0**2) - 30.0 - Wc - apron_h / tap, 100)[:, None]

    def valley(dd: F) -> F:
        """From the apron's foot: down to the creek at sw, up at sw for Fl past it (the nearly
        level low ground; dead level put the lowest point at its east end), then the rise."""
        e = softplus(dd - c - Fl[:, None], 60)
        out: F = -sw * dd + 2 * sw * softplus(dd - c, 60) + (rise - sw) * e
        return out

    # The apron's foot stands lift above the creek, so the low ground falls to the creek; the
    # cliff is shortened by the same, so the crest keeps its height.
    lift = sw * c
    ze = (
        base[:, None] + lift + (cliff[:, None] - lift) * (1 - s) + za
        + valley(d) - valley(np.zeros_like(d))
    )  # fmt: skip
    z: F = np.where(u < 0, zw, ze)
    info = {
        "dip_k": k,
        "dip_past_west_edge": past,
        "cliff_width_s_n": [wc_s, wc_n],
        "apron_share": share,
        "apron_deg_s_n": [
            float(np.degrees(np.arctan(tap[-1]))),
            float(np.degrees(np.arctan(tap[0]))),
        ],
        "low_ground_deg": np.degrees(np.arctan(sw)),
        "apron_width_s_n": [float(apron_h[-1] / tap[-1]), float(apron_h[0] / tap[0])],
    }
    return z, info
