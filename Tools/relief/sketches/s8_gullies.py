"""Form 8, apron gullies. No method today. Common route (research gaps Q2): a gully filter on the base surface, not a simulation:
runevision's erosion filter / phacelle noise (MPL-2.0; idea only, written fresh here, no code copied): stripes that run down the local slope,
from a jittered grid of pivots, each pivot's stripes turned to the slope at that pivot, neighbours blended. Gullies follow the smoothed slope,
so where the apron flattens into a floor that falls along the ridge, they turn downstream: the bend comes from the base surface, not a rule.
Mask: the apron (cliff foot to floor edge) as the field's own marks find it. Applied after step 5 (chained on forms 1, 3, 4, 10, 11)."""
import numpy as np
from scipy import ndimage as ndi

from .. import forms as f
from .common import C, sheet
from .s3_cliff import MOV2, PRE2, zones_cap
from .s11_upland import hill_place_frame, upland_edge_frame, zone_detail_upland

SPACING_M = 160.0    # [PH] gully spacing on the apron (C3 gullies about 150-250 m apart, read off the gullies picture, unverified)
DEPTH_M = 8.0        # [PH]
PIVOT_M = 240.0      # [PH] pivot grid; stripes are turned per pivot (runevision: too big distorts, too small is grainy)
SMOOTH_M = 120.0     # [PH] the slope the stripes follow is read on the ground smoothed this much
TOE_EASE_M = 250.0   # [PH] the apron's lower part eases into the floor over this width (a concave toe), so the slope turns downstream


def stripes(z, seed):
    zs = ndi.gaussian_filter(z, SMOOTH_M / C)
    gy, gx = np.gradient(zs, C)
    n = len(z)
    yy, xx = np.mgrid[0:n, 0:n] * C
    rng = np.random.default_rng((seed, 20))
    k = int(n * C / PIVOT_M) + 3
    jit = rng.uniform(0, 1, (2, k, k))
    num, den = np.zeros_like(z), np.zeros_like(z)
    for j in range(k):
        for i in range(k):
            cx, cy = (i - 1 + jit[0, j, i]) * PIVOT_M, (j - 1 + jit[1, j, i]) * PIVOT_M
            ci, cj = int(np.clip(cx / C, 0, n - 1)), int(np.clip(cy / C, 0, n - 1))
            g = np.array([gx[cj, ci], gy[cj, ci]]); g = g / (np.hypot(*g) + 1e-9)
            w = np.clip(1 - np.hypot(xx - cx, yy - cy) / (1.5 * PIVOT_M), 0, 1) ** 2
            across = (xx - cx) * -g[1] + (yy - cy) * g[0]               # distance across the slope
            num += w * np.cos(2 * np.pi * across / SPACING_M + rng.uniform(0, 2 * np.pi))
            den += w
    return num / np.maximum(den, 1e-9)


def gullies(z, r):
    m = f.marks(z)
    cols = np.arange(len(z))[None, :]
    apron = ((cols > m["cliff_foot"][:, None]) & (cols < m["floor_edge"][:, None])).astype(float)
    # concave toe: lower the apron's last TOE_EASE_M toward the floor so its slope turns along the floor's fall
    d_to_edge = (m["floor_edge"][:, None] - cols) * C
    floor_h = z[np.arange(len(z)), np.clip(m["floor_edge"], 0, len(z) - 1)][:, None]
    t = np.clip(1 - d_to_edge / TOE_EASE_M, 0, 1) * apron
    z = z - (z - floor_h) * 0.5 * t ** 2
    mask = ndi.gaussian_filter(apron, 2)
    st = stripes(z, r.seed)
    return z - DEPTH_M * ((0.5 + 0.5 * st) ** 3) * mask


if __name__ == "__main__":
    fns = {"zones": zones_cap, "zone_detail": zone_detail_upland, "upland_edge": upland_edge_frame, "hill_place": hill_place_frame}
    z3, zn, zp, zm = sheet("s8_gullies", (1400, 3400, 1200, 4000), {"chan", "trunk", "edge"},
                           "Form 8 apron gullies: stripes that follow the smoothed slope (channels cyan, trunk blue, floor edge light blue)",
                           fns, extra=gullies, preset=PRE2, moved=MOV2)
    for lab, z in (("C3", z3), ("now", zn), ("sketch", zp), ("moved", zm)):
        print(f"{lab:7s} tributary bend toward strike near the trunk: {f.numbers(z, f.marks(z))['tributary_bend_deg']:.1f} deg")


def round2():
    global TOE_EASE_M
    TOE_EASE_M = 450.0
    import relief.sketches.s8_gullies as me
    src = me.gullies

    def g2(z, r):     # full ease: the toe meets the floor flat, so the floor's along-ridge fall steers the lowest gullies
        m = f.marks(z)
        cols = np.arange(len(z))[None, :]
        apron = ((cols > m["cliff_foot"][:, None]) & (cols < m["floor_edge"][:, None])).astype(float)
        d = (m["floor_edge"][:, None] - cols) * C
        fh = z[np.arange(len(z)), np.clip(m["floor_edge"], 0, len(z) - 1)][:, None]
        t = np.clip(1 - d / TOE_EASE_M, 0, 1) * apron
        z = z - (z - fh) * t ** 1.5
        return z - DEPTH_M * ((0.5 + 0.5 * stripes(z, r.seed)) ** 3) * ndi.gaussian_filter(apron, 2)
    fns = {"zones": zones_cap, "zone_detail": zone_detail_upland, "upland_edge": upland_edge_frame, "hill_place": hill_place_frame}
    z3, zn, zp, zm = sheet("s8_gullies_r2", (1400, 3400, 1200, 4000), {"chan", "trunk", "edge"},
                           "Form 8 apron gullies, round 2: apron toe eased flat over 450 m so the lowest gullies turn downstream",
                           fns, extra=g2, preset=PRE2, moved=MOV2)
    for lab, z in (("C3", z3), ("now", zn), ("sketch", zp), ("moved", zm)):
        print(f"{lab:7s} tributary bend: {f.numbers(z, f.marks(z))['tributary_bend_deg']:.1f} deg")
