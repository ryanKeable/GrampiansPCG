"""Direct ridges: draw cuesta ridges on the Patch, then cut drainage into them. Card: m03-terrain-modelling-2026-11-11--direct-ridges.
Shape numbers are measured from C3 (Tools/data/tuning.json window), not cited from geology: the author waived the citation rule
and allowed tuning to C3 for this card only (handoff Resources/Docs/Handoff/m03-direct-ridges.md).
Grid: 201 x 201 nodes at 20 m (4 x 4 km), row 0 = south, heights in metres (same absolute range as C3, 300 to 900 m).
Seed draws, in order: crest-line wiggle, crest-height wobble, water-gap places, ground noise. Nothing else is random.
"""
from dataclasses import dataclass

import numpy as np
from scipy import ndimage

CELL = 20.0


@dataclass(frozen=True)
class Params:
    seed: int = 42
    cells: int = 200
    pad_m: float = 1000.0            # drawn and eroded margin round the Patch, cropped off after, so held edges leave no rim inside
    # Ridges (step 1), from C3
    strike_deg: float = 4.7          # C3 whole-window strike (c3_measure.json)
    spacing_m: float = 2800.0        # crest to crest, from E-W profiles of C3
    first_crest_m: float = 1300.0    # across-strike position of a crest, east of the Patch's west edge, at the Patch centre
    scarp_w_m: float = 500.0         # steep east face: crest to valley floor
    floor_w_m: float = 1000.0        # flat valley floor; the dip slope takes the rest of the spacing
    scarp_shape: float = 1.5         # >1: steepest just under the crest (cliff over a concave foot)
    dip_shape: float = 1.0           # 1: straight dip slope; <1: convex
    floor_m: float = 340.0           # valley floor height at the Patch centre (lowest line of the floor, at the dip-slope foot)
    apron_m: float = 80.0            # floor rises this much towards the scarp foot (C3's floor slopes away from the cliff)
    floor_fall_m_per_km: float = 15.0   # valley floors fall to the south (C3 row means)
    crest_m: float = 650.0           # crest height at the Patch centre
    crest_fall_m_per_km: float = 90.0   # crests fall to the south (C3: about 850 m north, 500 m south)
    wiggle_m: float = 120.0          # Seed: sideways wander of the crest line
    wiggle_len_m: float = 800.0
    crest_wobble_m: float = 40.0     # Seed: crest height wander along the ridge
    gaps: int = 1                    # water gaps per ridge
    gap_depth_frac: float = 0.6      # of crest height above the floor
    gap_w_m: float = 250.0
    noise_m: float = 8.0             # Seed: ground roughness
    noise_len_m: float = 100.0
    # Drainage erosion (step 2): one K everywhere
    k: float = 2e-6
    m: float = 0.5
    n: float = 1.0
    years: float = 1e6
    steps: int = 100
    diffusivity: float = 0.01        # m2/yr
    slope_crit: float = 1.0


def _smooth_noise(rng, shape, length_cells):
    a = ndimage.gaussian_filter(rng.standard_normal(shape), length_cells, mode="wrap")
    return a / a.std()


def padded_nodes(p):
    return p.cells + 1 + 2 * round(p.pad_m / CELL)


def crop(p, z):
    k = round(p.pad_m / CELL)
    return z[k:k + p.cells + 1, k:k + p.cells + 1]


def coords(p):
    """(u, v): across strike (east-ish) and along strike (north-ish), metres from the Patch centre, on the padded grid."""
    nn = padded_nodes(p)
    half = (nn - 1) * CELL / 2
    y, x = np.mgrid[0:nn, 0:nn] * CELL - half
    t = np.radians(p.strike_deg)
    return x * np.cos(t) - y * np.sin(t), x * np.sin(t) + y * np.cos(t)


def draw_ridges(p):
    """Step 1. Returns z on the padded grid (row 0 = south); crop(p, z) gives the Patch."""
    rng = np.random.default_rng(p.seed)
    nn = padded_nodes(p)
    u, v = coords(p)
    half = (nn - 1) * CELL / 2
    vline = np.arange(-2 * nn, 2 * nn + 1) * CELL / 2   # along-strike sample points covering the rotated Patch
    def line_noise(k_ridges, length_m):
        a = ndimage.gaussian_filter1d(rng.standard_normal((k_ridges, vline.size)), length_m / (CELL / 2), axis=1, mode="nearest")
        return a / a.std(axis=1, keepdims=True)
    K = 10                                               # ridge indices -5..4 cover the padded grid at any spacing over 1 km
    idx0 = -5
    wig = line_noise(K, p.wiggle_len_m) * p.wiggle_m
    wob = line_noise(K, p.wiggle_len_m * 2) * p.crest_wobble_m
    gap_v = rng.uniform(-half, half, (K, max(p.gaps, 1)))
    ground = _smooth_noise(rng, (nn, nn), p.noise_len_m / CELL) * p.noise_m

    def at(arr, k, vv):
        return np.interp(vv, vline, arr[k - idx0])

    u0 = p.first_crest_m - p.cells * CELL / 2                        # crest position relative to the centre
    # Crest line j sits at u = u0 + j * spacing + wiggle_j(v). k = the crest just west of each cell.
    crest_u = [u0 + j * p.spacing_m + at(wig, j, v) for j in range(idx0, idx0 + K)]
    k = np.full(u.shape, idx0)
    for j in range(idx0 + 1, idx0 + K - 1):
        k = np.where(u >= crest_u[j - idx0], j, k)
    w = u - np.choose(k - idx0, crest_u)                 # metres east of crest k
    w_next = np.choose(k + 1 - idx0, crest_u) - u        # metres west of crest k + 1

    def crest_h(kk):
        h = p.crest_m + p.crest_fall_m_per_km * v / 1000 + np.choose(kk - idx0, [at(wob, j, v) for j in range(idx0, idx0 + K)])
        floor = p.floor_m + p.floor_fall_m_per_km * v / 1000
        for g in range(p.gaps):
            gv = np.choose(kk - idx0, [np.full_like(v, gap_v[j - idx0, g]) for j in range(idx0, idx0 + K)])
            h = h - p.gap_depth_frac * (h - floor) * np.exp(-0.5 * ((v - gv) / p.gap_w_m) ** 2)
        return np.maximum(h, floor), floor

    hk, floor = crest_h(k)
    hk1, _ = crest_h(np.clip(k + 1, idx0, idx0 + K - 1))
    dip_w = p.spacing_m - p.scarp_w_m - p.floor_w_m
    assert dip_w > 0, "spacing must exceed scarp + floor width"
    # Floor: an apron falling from the scarp foot to the dip-slope foot (t = 0 to 1), the wiggle stretching or squeezing it
    t = np.clip((w - p.scarp_w_m) / np.maximum(w + w_next - p.scarp_w_m - dip_w, 1.0), 0, 1)
    apron = floor + p.apron_m * (1 - t) ** 2
    scarp = apron + (hk - apron) * np.clip(1 - w / p.scarp_w_m, 0, 1) ** p.scarp_shape
    dip = floor + (hk1 - floor) * np.clip(1 - w_next / dip_w, 0, 1) ** p.dip_shape
    z = np.where(w < p.scarp_w_m, scarp, np.maximum(apron, dip))
    gy, gx = np.gradient(z, CELL)
    return z + ground * np.clip(np.hypot(gx, gy) / 0.2, 0.2, 1.5)   # rough faces, smooth floors


def erode(p, z0, fractions=(0.25, 0.5, 0.75, 1.0), log=print):
    """Step 2. Landlab D8 + depression routing, FastscapeEroder (one K), TaylorNonLinearDiffuser.
    z0 is the padded field; its edges are held at the starting surface (fixed value). Returns {fraction: Patch z (cropped)}."""
    from landlab import RasterModelGrid
    from landlab.components import DepressionFinderAndRouter, FastscapeEroder, FlowAccumulator, TaylorNonLinearDiffuser
    nn = z0.shape[0]
    grid = RasterModelGrid((nn, nn), xy_spacing=CELL)   # edges open (fixed value); they keep z0
    z = grid.add_field("topographic__elevation", z0.ravel().copy(), at="node")
    fa = FlowAccumulator(grid, flow_director="D8", depression_finder=DepressionFinderAndRouter)
    sp = FastscapeEroder(grid, K_sp=p.k, m_sp=p.m, n_sp=p.n)
    ld = TaylorNonLinearDiffuser(grid, linear_diffusivity=p.diffusivity, slope_crit=p.slope_crit, dynamic_dt=True)
    dt = p.years / p.steps
    at_step = {max(1, round(f * p.steps)): f for f in fractions}
    out = {}
    for i in range(p.steps):
        fa.run_one_step()
        sp.run_one_step(dt)
        ld.run_one_step(dt)
        if i + 1 in at_step:
            out[at_step[i + 1]] = crop(p, z.reshape(nn, nn)).copy()
        if (i + 1) % max(1, p.steps // 4) == 0:
            log(f"  step {i + 1}/{p.steps}")
    return out
