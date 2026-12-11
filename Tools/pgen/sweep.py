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

from .shape import SIZE, F, X, Y, slow, softplus
from .streams import stream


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
    ap_s, ap_n = r.uniform(5, 9), r.uniform(11, 15)  # apron slope, deg (objective 7 / 13)
    fl_s, fl_n = r.uniform(300, 600), r.uniform(50, 150)  # valley floor width
    rise = np.tan(np.radians(r.uniform(2, 3)))  # east rise
    sw = np.tan(np.radians(r.uniform(0.5, 1.5)))  # low ground falling to the creek: "nearly level"
    la_s, la_n = r.uniform(450, 650), r.uniform(1100, 1600)  # apron length (objective 540 / 1360)
    f = Y / SIZE
    Wc = wc_s + (wc_n - wc_s) * f
    tap = np.tan(np.radians(ap_s + (ap_n - ap_s) * f))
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
    # The apron's height is its length times its slope (02: about 7 deg over 540 m in the south,
    # 13 deg over 1360 m in the north), at most 0.6 of the relief so a cliff stands above it. Try
    # 4's apron (half the relief, none where the crest is low) was 0-300 m long against C3's
    # 540-1360 m.
    La = la_s + (la_n - la_s) * f
    # A soft minimum (over ~20 m): a hard one drew E-W seams where it switched (try 2).
    apron_h = -softplus(-tap * La + 0.6 * rel_s, 20) + 0.6 * rel_s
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
        "apron_deg_s_n": [ap_s, ap_n],
        "low_ground_deg": np.degrees(np.arctan(sw)),
        "apron_length_s_n": [la_s, la_n],
    }
    return z, info
