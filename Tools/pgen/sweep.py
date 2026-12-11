"""The sweep item: the cuesta cross-section (dip slope, cliff, apron, valley floor, east rise)
swept along the crest line. From the crest test's try 4, split from the crest line on 2026-12-11
(COMPOSITION.md).

Reads the crest line's planform `xc` and its trend less the saddle level (`ridge`), its own
stream crest.section and the dials. Never reads the peaks' term.

The trend (summit, fall north of it) shapes the crest and the ground within a few hundred metres
of it; the far dip slope and the ground east of the cliff follow a slow level (the relief
smoothed along y), so the summit can't tilt whole rows.
"""

from collections.abc import Callable
from dataclasses import dataclass
from typing import Any

import numpy as np

from .shape import SIZE, F, X, Y, slow, softplus
from .streams import stream


@dataclass(frozen=True)
class Dials:
    """Author-set, not random. The valley line's, used by the sweep until a valley line exists."""

    base_south: float = 372.0  # objective: the valley low line, m, at the south edge
    base_north: float = 318.0  # and at the north edge


def sweep(seed: int, dials: Dials, xc: F, ridge: Callable[[F], F]) -> tuple[F, dict[str, Any]]:
    """The base surface over the Patch. `ridge(y)` is the crest's height at saddle level."""
    r = stream(seed, "crest.section")
    fall = dials.base_south - dials.base_north

    def base_at(v: F) -> F:
        return dials.base_south - fall * v / SIZE

    base = base_at(Y)
    k = r.uniform(0.3, 2.5)  # dip slope: 0.3 ~ plane (C5), 2.5 concave (C3)
    past = r.uniform(0, 300)  # dip slope meets base level at or past the west edge
    wc_s, wc_n = r.uniform(450, 600), r.uniform(300, 400)  # cliff width, south/north (fit: C3)
    ap_s, ap_n = r.uniform(5, 9), r.uniform(11, 15)  # apron slope, deg (objective 7 / 13)
    fl_s, fl_n = r.uniform(300, 600), r.uniform(50, 150)  # valley floor width
    rise = np.tan(np.radians(r.uniform(2, 3)))  # east rise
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
    north_part = np.clip((rel_s + base - 550) / 350, 0, 1)
    apron_h = np.minimum(rel_s * 0.5 * north_part, rel_s - 20)  # fit: C3 S/N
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
    ua = np.maximum(uc - Wc[:, None], 0)
    # Scaled so it starts at exactly the apron height: unscaled, softplus added 15*ln2 = 10 m
    # where the apron is low (the south), a step that drew a thin lit N-S line along the crest.
    za = softplus(apron - tap[:, None] * ua, 15) * apron / softplus(apron, 15)
    lenA = apron / tap[:, None]
    # The valley floor sits a fixed distance east of the apron's foot: the valley tie, kept until
    # a valley line item exists (COMPOSITION.md).
    ue = softplus(ua - lenA - Fl[:, None], 60)
    ze = base[:, None] + cliff[:, None] * (1 - s) + za + rise * ue
    z: F = np.where(u < 0, zw, ze)
    info = {
        "dip_k": k,
        "dip_past_west_edge": past,
        "cliff_width_s_n": [wc_s, wc_n],
        "apron_deg_s_n": [ap_s, ap_n],
    }
    return z, info
