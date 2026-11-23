"""Form 9, dip-slope valleys, method A (author's pick 2026-11-22): a Dendry-style valley tree, written fresh from the idea in Gaillard et al.
2019, "Dendry" (paper read only; its code is GPL-3.0 and is not used). Coarse to fine: level 0 points on a jittered grid each drain to the lowest of
their 8 neighbours, where "low" is distance down the dip (across the crest) plus a random lift per point, so neighbours sometimes drain into the
same point: that is the merging. Finer levels join the nearest downhill point of the coarser valleys, which makes the side branches. Segments are
bent by midpoint displacement. A hollow is cut round each level, broad and deep for the trunks, narrow and shallow for the twigs. Works in x, y with
"down" measured across the local crest, so the tree turns with a moved ridge. Stream (seed, 21). Chained on forms 1, 3, 4, 10, 11."""
from dataclasses import replace

import numpy as np
from scipy import ndimage as ndi

from .. import generator as g
from .common import sheet
from .s3_cliff import MOV2, PRE2, zones_cap
from .s11_upland import hill_place_frame, upland_edge_frame, zone_detail_upland

LEVELS = ((900.0, 300.0, 1.0), (450.0, 180.0, 0.7), (225.0, 100.0, 0.45))   # [PH] spacing, hollow half-width, depth share per level
JIT = 0.8           # [PH] grid jitter, share of spacing
LIFT = 0.45         # [PH] random lift per level-0 point, share of spacing; 0 gives a comb, larger gives more sideways drains
BEND = 0.18         # [PH] midpoint displacement, share of segment length
JOIN_MAX = 1.6      # [PH] a finer point joins a coarser valley only within this many spacings, else drains to its own lowest neighbour
HEAD_M = 120.0      # [PH] hollows start this far west of the crest


def _bend(rng, p, q, n=2):
    pts = [p, q]
    for _ in range(n):
        out = [pts[0]]
        for a, b in zip(pts[:-1], pts[1:]):
            d = b - a
            m = (a + b) / 2 + np.array([-d[1], d[0]]) * rng.normal(0, BEND)
            out += [m, b]
        pts = out
    return np.array(pts)


def tree(r, x, y, Z):
    """Polylines per level, in x, y metres."""
    xs, ys = x[0], y[:, 0]
    cl = Z["cl"][:, 0]
    cs = np.cos(np.arctan(ndi.gaussian_filter1d(np.gradient(cl, g.CELL), 10.0, mode="nearest")))
    down = lambda p: (p[..., 0] - np.interp(p[..., 1], ys, cl)) * np.interp(p[..., 1], ys, cs)   # m across the crest, negative west
    rng = np.random.default_rng((r.seed, 21))
    west = -1.3 * r.joint_west_m
    levels, coarse = [], None
    for L, _, _ in LEVELS:
        gx, gy = np.arange(xs[0], xs[-1], L), np.arange(ys[0], ys[-1], L)
        P = np.stack(np.meshgrid(gx, gy), -1) + rng.uniform(-JIT / 2, JIT / 2, (len(gy), len(gx), 2)) * L
        a = down(P)
        keep = (a < -0.3 * L) & (a > west)
        c = a + rng.normal(0, LIFT * L, a.shape)
        lines = []
        for j, i in zip(*np.nonzero(keep)):
            p = P[j, i]
            tgt = None
            if coarse is not None:
                below = coarse[down(coarse) < a[j, i]]
                if len(below):
                    k = np.argmin(np.hypot(*(below - p).T))
                    if np.hypot(*(below[k] - p)) < JOIN_MAX * L:
                        tgt = below[k]
            if tgt is None:
                nb = [(c[jj, ii], jj, ii) for jj in range(j - 1, j + 2) for ii in range(i - 1, i + 2)
                      if (jj, ii) != (j, i) and 0 <= jj < len(gy) and 0 <= ii < len(gx) and c[jj, ii] < c[j, i]]
                if nb:
                    _, jj, ii = min(nb)
                    tgt = P[jj, ii]
                else:
                    tgt = p + np.array([-L, 0.0])        # a sink: run on west
            lines.append(_bend(rng, p, tgt))
        levels.append(lines)
        pts = np.concatenate([np.concatenate([np.linspace(s0, s1, 10) for s0, s1 in zip(l[:-1], l[1:])]) for l in lines])
        coarse = pts if coarse is None else np.concatenate([coarse, pts])
    return levels


def _dist(lines, x, y):
    xs, ys = x[0], y[:, 0]
    mask = np.zeros(x.shape, bool)
    for l in lines:
        for s0, s1 in zip(l[:-1], l[1:]):
            n = int(np.hypot(*(s1 - s0)) / 5) + 2
            p = np.linspace(s0, s1, n)
            ix = np.round((p[:, 0] - xs[0]) / g.CELL).astype(int)
            iy = np.round((p[:, 1] - ys[0]) / g.CELL).astype(int)
            ok = (ix >= 0) & (ix < x.shape[1]) & (iy >= 0) & (iy < x.shape[0])
            mask[iy[ok], ix[ok]] = True
    return ndi.distance_transform_edt(~mask) * g.CELL


def joints_dendry(r, x, y, Z):
    a = x - Z["cl"]
    out = np.zeros(x.shape)
    for lines, (_, W, w) in zip(tree(r, x, y, Z), LEVELS):
        out = np.maximum(out, w * np.clip(1 - (_dist(lines, x, y) / W) ** 2, 0, 1))
    t = np.clip(-a / HEAD_M, 0, 1)
    env = t * t * (3 - 2 * t) * np.clip(1 + a / (1.3 * r.joint_west_m), 0, 1)
    return out * env


FNS = {"zones": zones_cap, "zone_detail": zone_detail_upland, "joints": joints_dendry,
       "upland_edge": upland_edge_frame, "hill_place": hill_place_frame}

if __name__ == "__main__":
    sheet("s9_dendry", (0, 1800, 0, 4000), {"chan", "crest"},
          "Form 9 dip valleys, method A: Dendry-style tree, coarse to fine, hollows cut round it (flow-traced channels cyan)", FNS,
          preset=replace(PRE2, joint_low_m=60.0), moved=replace(MOV2, joint_low_m=60.0))


def big(name="s9_dendry_big", r=None, title="Sketch A, C3 preset"):
    """Larger view of the dip slope, C3 beside the sketch, for judging whether valleys merge."""
    import matplotlib.pyplot as plt
    from .. import forms as f
    from .. import steps as s
    from .common import OUT, step5
    r = r or replace(PRE2, joint_low_m=60.0)
    z3, zp = s.c3(), step5(r, **FNS)
    fig, axs = plt.subplots(1, 2, figsize=(4.8, 5.4), dpi=100)
    for ax, z, t in zip(axs, (z3, zp), ("C3", title)):
        f.panel(ax, z, f.marks(z), (0, 1800, 0, 4000), {"chan", "crest"}, t)
    fig.suptitle("Form 9, method A: dip slope, 0-1.8 km E (flow-traced channels cyan)", fontsize=8)
    fig.subplots_adjust(0.01, 0.01, 0.99, 0.95, 0.04)
    fig.savefig(OUT / f"{name}.jpg", pil_kwargs={"quality": 70})
    plt.close(fig)
    return z3, zp


def round2():
    """Fewer, broader hollows: two levels only (the 225 m twigs made it busy), trunks 350 m half-width, 80 m deep."""
    global LEVELS
    LEVELS = ((800.0, 350.0, 1.0), (400.0, 200.0, 0.55))
    big("s9_dendry_r2_big", replace(PRE2, joint_low_m=80.0), "Sketch A round 2")
    sheet("s9_dendry_r2", (0, 1800, 0, 4000), {"chan", "crest"},
          "Form 9 method A, round 2: two levels, broad trunk hollows 80 m deep (flow-traced channels cyan)", FNS,
          preset=replace(PRE2, joint_low_m=80.0), moved=replace(MOV2, joint_low_m=80.0))
