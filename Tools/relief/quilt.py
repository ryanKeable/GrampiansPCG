"""Example-based detail for any smooth macro heightmap (author 2026-11-23, hybrid pivot): real Vicmap 10 m DEM detail under about 250 m,
quilted onto the macro surface (Efros and Freeman 2001 image quilting; Zhou et al. 2007 terrain synthesis from DEMs).

Library: C3 plus its 8 neighbour tiles (a 12 x 12 km block of Tools/data/grampians_clip_dem10m.tif, Vicmap Elevation, CC BY 4.0, State of
Victoria). Each is split into macro (Gaussian, MACRO_SIGMA_M, as relief/macro.py) and detail = dem - macro, then cut into overlapping 320 m
stamps in two strike-keeping variants (as read, 180 deg). A stamp keeps no position: only a descriptor of its macro
surface (mean slope; facing across and along strike, from -1 to 1; height between the local floor and top, 0 to 1). Its source footprint is
kept only to stop the same ground being used twice.
Quilting: 320 m blocks with 80 m overlap (+-30 m Seed jitter per block line), south-west to north-east. Each block takes the TOP_K stamps nearest in descriptor space, keeps those
whose overlap error is within TOLERANCE of the best, and the Seed picks one (stream (seed, 11)). The block is joined along minimum-error cuts
through the overlap (dynamic programming) for the fine band (detail minus its FINE_SIGMA_M blur), feathered over about 1.5
cells. The coarse band (that blur: 150-600 m, too long to join across an 80 m overlap without creases) is quilted separately from the same
library on a half-overlapping lattice, each stamp picked (Efros-Freeman) to agree with what is laid down: sin^2 windows over the whole stamp, summed and divided by the sum of weights (1 inside;
plain overlap-add), stream (seed, 12). The finished detail is high-passed again at MACRO_SIGMA_M so no long wavelength leaks into the macro. Detail is scaled by macro slope (AMP_FLOOR on flat ground, 1 at
AMP_FULL_DEG and over) so flat floors stay clean.
Grids: row 0 = SOUTH, column 0 = WEST, 10 m (the DEM's own spacing); the caller resamples to the export grid.
"""
import json

import numpy as np
from scipy import ndimage

from gen import common as cm

CELL_M = 10.0
MACRO_SIGMA_M = 120.0      # author 2026-11-23
STAMP_M = 320.0            # author 2026-11-23
OVERLAP_M = 80.0           # author 2026-11-23
STRIDE = 4                 # stamp top-left every 4 cells (40 m) in the library
STRIKE_LIB_DEG = 7.8       # author 2026-11-23: library facing measured against the C3 strike
FLOOR_WIN_M = 2000.0       # local floor / top: min / max over this window, then blurred
FLOOR_SIGMA_M = 500.0
MIN_LOCAL_RELIEF_M = 30.0
DESC_SCALE = np.array([5.0, 0.35, 0.35, 0.15])   # one unit of descriptor distance: 5 deg slope, 0.35 facing, 0.15 height share
TOP_K = 24
TOLERANCE = 1.15           # Efros-Freeman: candidates within 15 % of the best overlap error
AMP_FLOOR, AMP_FULL_DEG = 0.55, 15.0
FEATHER_CELLS = 1.5
FINE_SIGMA_M = 30.0       # detail splits again: fine (under about 150 m) joins by the cut, coarse (150-600 m) by a cosine feather
CUT_EDGE = 2              # cells kept clear between the cut and each side of the overlap
JITTER_CELLS = 3           # each fine block corner moves -3..+3 cells off the regular step (Seed), so seams have no fixed period
SOFT_HAVE_CELLS = 2.0      # the laid side's weight ramps to 0 over 2 cells before unlaid ground
REUSE_GAP = 0.75           # a stamp whose source centre is within 0.75 stamp of a used one is banned (at most ~25 % shared ground)
LIB_MARGIN_M = 600.0       # read this much more DEM around the block so the macro blur has no edge

_LIB = {}


def split(z, cell=CELL_M):
    """macro (Gaussian, MACRO_SIGMA_M) and detail = z - macro."""
    m = ndimage.gaussian_filter(z, MACRO_SIGMA_M / cell, mode="nearest")
    return m, z - m


def _maps(macro, strike_deg, cell=CELL_M):
    """Per-cell slope (deg), downslope components across (east +) and along (north +) strike, slope magnitude, height share. Row 0 = south."""
    gy, gx = np.gradient(macro, cell)
    th = np.radians(strike_deg)
    ga, gb = gx * np.cos(th) - gy * np.sin(th), gx * np.sin(th) + gy * np.cos(th)
    s = np.hypot(gx, gy)
    w, sg = round(FLOOR_WIN_M / cell), FLOOR_SIGMA_M / cell
    lo = ndimage.gaussian_filter(ndimage.minimum_filter(macro, w, mode="nearest"), sg, mode="nearest")
    hi = ndimage.gaussian_filter(ndimage.maximum_filter(macro, w, mode="nearest"), sg, mode="nearest")
    hn = np.clip((macro - lo) / np.maximum(hi - lo, MIN_LOCAL_RELIEF_M), 0, 1)
    return np.degrees(np.arctan(s)), -ga, -gb, s, hn


def _box(a, P):
    """Mean of every P x P block, indexed by its lower-left (row, col) corner."""
    c = np.pad(a, ((1, 0), (1, 0))).cumsum(0).cumsum(1)
    return (c[P:, P:] - c[:-P, P:] - c[P:, :-P] + c[:-P, :-P]) / (P * P)


def _desc(macro, strike_deg, P):
    """Descriptor of every P x P block: mean slope, facing across, facing along, mean height share."""
    sd, da, db, s, hn = _maps(macro, strike_deg)
    ms = _box(s, P) + 1e-6
    return np.stack([_box(sd, P), _box(da, P) / ms, _box(db, P) / ms, _box(hn, P)], -1)


def library():
    """Stamp library (cached): detail arrays per variant, descriptors, variant id, corner and source-centre of every stamp."""
    if _LIB:
        return _LIB
    import rasterio
    from rasterio.windows import from_bounds
    x0, y0, x1, y1 = json.load(open(cm.DATA / "windows_candidates.json"))["windows"]["C3"]["window"]["bounds_xmin_ymin_xmax_ymax"]
    t, mg = x1 - x0, LIB_MARGIN_M                     # C3 and the ring of 8 tiles around it; the only place the library sees the map
    with rasterio.open(cm.DATA / "grampians_clip_dem10m.tif") as src:
        w = from_bounds(x0 - t - mg, y0 - t - mg, x1 + t + mg, y1 + t + mg, transform=src.transform).round_offsets().round_lengths()
        dem = np.flipud(src.read(1, window=w).astype(float))            # row 0 = south
    assert dem.min() > 0, "nodata in the stamp library block"
    macro, detail = split(dem)
    m = round(mg / CELL_M)
    macro, detail = macro[m:-m, m:-m], detail[m:-m, m:-m]
    n, P = macro.shape[0], round(STAMP_M / CELL_M)
    src_id = np.arange(n * n).reshape(n, n)
    flips = (lambda a: a, lambda a: a[::-1, ::-1])           # as read and 180 deg: mirrors turned the 7.8 deg grain to -7.8 (reviewer)
    corners = np.arange(0, n - P + 1, STRIDE)
    ii, jj = np.meshgrid(corners, corners, indexing="ij")
    ii, jj = ii.ravel(), jj.ravel()
    fine, coarse, D, V, I, J, SR, SC = [], [], [], [], [], [], [], []
    for v, f in enumerate(flips):
        mv = np.ascontiguousarray(f(macro))
        dv = np.ascontiguousarray(f(detail))
        cv = ndimage.gaussian_filter(dv, FINE_SIGMA_M / CELL_M, mode="nearest")
        fine.append(dv - cv); coarse.append(cv)
        D.append(_desc(mv, STRIKE_LIB_DEG, P)[ii, jj])
        sc = f(src_id)[ii + P // 2, jj + P // 2]                           # stamp centre, in the unflipped block, for the no-reuse rule
        SR.append(sc // n); SC.append(sc % n)
        V.append(np.full(ii.size, v)); I.append(ii); J.append(jj)
    _LIB.update(fine=fine, coarse=coarse, desc=np.concatenate(D), v=np.concatenate(V), i=np.concatenate(I), j=np.concatenate(J),
                sr=np.concatenate(SR), sc=np.concatenate(SC), P=P)
    return _LIB


def _edge_pen(E):
    """Keep the cut CUT_EDGE cells inside the overlap, so the feather never reaches its edges."""
    E = E.copy()
    E[:, :CUT_EDGE] += 1e9
    E[:, -CUT_EDGE:] += 1e9
    return E


def _cut(E):
    """Minimum-error path down the rows of E (rows x overlap width), one column per row, moving at most one column per row."""
    L, O = E.shape
    C, B = E.copy(), np.zeros((L, O), int)
    ar = np.arange(O)
    for i in range(1, L):
        p = C[i - 1]
        st = np.stack([np.r_[np.inf, p[:-1]], p, np.r_[p[1:], np.inf]])
        k = st.argmin(0)
        C[i] += st[k, ar]
        B[i] = ar + k - 1
    path = np.empty(L, int)
    path[-1] = C[-1].argmin()
    for i in range(L - 1, 0, -1):
        path[i - 1] = B[i, path[i]]
    return path


def _nearest(L, t, banned):
    """TOP_K unbanned stamps nearest to descriptor t."""
    d = (((L["desc"] - t) / DESC_SCALE) ** 2).sum(1)
    d[banned] = np.inf
    return np.argpartition(d, TOP_K)[:TOP_K]


def _stamp(L, band, c):
    return L[band][L["v"][c]][L["i"][c]:L["i"][c] + L["P"], L["j"][c]:L["j"][c] + L["P"]]


def _ban(L, banned, c):
    """No stamp used twice: ban every stamp whose source centre is within REUSE_GAP stamps of this one's (any variant)."""
    g = REUSE_GAP * L["P"]
    banned |= (np.abs(L["sr"] - L["sr"][c]) < g) & (np.abs(L["sc"] - L["sc"][c]) < g)


def _origins(rng, n, P, O):
    """Block corners along one axis: each step is P - O plus a Seed-drawn JITTER_CELLS, so seams fall off any fixed period
    (overlaps stay O - JITTER_CELLS .. O + JITTER_CELLS cells)."""
    out = [0]
    while out[-1] + P < n:
        out.append(out[-1] + P - O + int(rng.integers(-JITTER_CELLS, JITTER_CELLS + 1)))
    return out


def _join(old, new, mask, have):
    """Feathered cut, weights normalised over laid ground only. The old side's weight also fades to 0 over SOFT_HAVE_CELLS before the
    unlaid edge, so nothing ever blends toward the unlaid zeros and there is no step where the feather meets them (reviewer, 2026-11-23)."""
    m = ndimage.gaussian_filter(mask, FEATHER_CELLS, mode="nearest")
    soft = np.clip((ndimage.distance_transform_edt(have) - 1) / SOFT_HAVE_CELLS, 0, 1)
    wo, wn = (1 - m) * soft, np.where(have, m, 1.0)
    return (old * wo + new * wn) / np.maximum(wo + wn, 1e-12)


def quilt(z_macro, seed, strike_deg=STRIKE_LIB_DEG, log=None):
    """Macro (10 m grid, row 0 = south) plus quilted real detail. Same inputs, same array. log (list) gets (variant, row, col, source centre)."""
    L = library()
    P, O = L["P"], round(OVERLAP_M / CELL_M)
    n = z_macro.shape[0]
    assert z_macro.shape == (n, n)
    rng = np.random.default_rng((seed, 11))
    o0 = _origins(rng, n, P, O)                               # fine block corners along rows, then columns: jittered, not periodic
    o1 = _origins(rng, n, P, O)
    N = max(o0[-1], o1[-1]) + P
    zp = np.pad(z_macro, ((0, N - n), (0, N - n)), mode="reflect")
    td = _desc(zp, strike_deg, P)
    fine, filled = np.zeros((N, N)), np.zeros((N, N), bool)
    banned = np.zeros(L["desc"].shape[0], bool)
    for bi, i0 in enumerate(o0):                             # fine band: about 80 m overlaps, minimum-error cuts
        for bj, j0 in enumerate(o1):
            cand = _nearest(L, td[i0, j0], banned)
            sl = np.s_[i0:i0 + P, j0:j0 + P]
            of, have = fine[sl], filled[sl]
            pf = [_stamp(L, "fine", c) for c in cand]
            err = np.array([((f - of) ** 2)[have].mean() for f in pf]) if have.any() else np.zeros(len(cand))
            ok = np.flatnonzero(err <= err.min() * TOLERANCE + 1e-12)
            k = ok[rng.integers(ok.size)]
            f, c = pf[k], cand[k]
            mask = np.ones((P, P))
            if bj > 0:
                ow = o1[bj - 1] + P - j0
                for r, e in enumerate(_cut(_edge_pen((f - of)[:, :ow] ** 2))):
                    mask[r, :e] = 0
            if bi > 0:
                ow = o0[bi - 1] + P - i0
                for col, e in enumerate(_cut(_edge_pen(((f - of)[:ow, :] ** 2).T))):
                    mask[:e, col] = 0
            fine[sl] = _join(of, f, mask, have)
            filled[sl] = True
            _ban(L, banned, c)
            if log is not None:
                log.append((int(L["v"][c]), int(L["i"][c]), int(L["j"][c]), int(L["sr"][c]), int(L["sc"][c])))
    h = np.sin(np.pi * (np.arange(P) + 0.5) / P) ** 2
    W = np.outer(h, h)
    num, den = np.zeros((N, N)), np.zeros((N, N))
    rng2 = np.random.default_rng((seed, 12))
    banned2 = np.zeros_like(banned)
    for i0 in range(-(P // 2), N - P // 2, P // 2):          # coarse band: half-overlapping sin^2 windows, plain overlap-add
        for j0 in range(-(P // 2), N - P // 2, P // 2):
            ci, cj = min(max(i0, 0), N - P), min(max(j0, 0), N - P)   # descriptor of the nearest in-grid block
            cand = _nearest(L, td[ci, cj], banned2)
            a0, b0 = max(i0, 0), max(j0, 0)
            a1, b1 = min(i0 + P, N), min(j0 + P, N)
            win = np.s_[a0 - i0:a1 - i0, b0 - j0:b1 - j0]
            dn = den[a0:a1, b0:b1]
            if dn.max() > 0:                                     # agree with what is laid down already, weighted by its weight and ours
                cur = num[a0:a1, b0:b1] / np.maximum(dn, 1e-12)
                wt = dn * W[win]
                qs = [_stamp(L, "coarse", c) for c in cand]
                err = np.array([(wt * (q[win] - cur) ** 2).sum() for q in qs]) / wt.sum()
                ok = np.flatnonzero(err <= err.min() * TOLERANCE + 1e-12)
            else:
                ok = np.arange(cand.size)
            c = cand[ok[rng2.integers(ok.size)]]
            q = _stamp(L, "coarse", c)
            num[a0:a1, b0:b1] += (W * q)[a0 - i0:a1 - i0, b0 - j0:b1 - j0]
            den[a0:a1, b0:b1] += W[a0 - i0:a1 - i0, b0 - j0:b1 - j0]
            _ban(L, banned2, c)
    coarse = num / den                                       # sin^2 at half overlap sums to 1; sqrt(sum W^2) lifted the midlines (reviewer)
    canvas = fine + coarse
    canvas = canvas - ndimage.gaussian_filter(canvas, MACRO_SIGMA_M / CELL_M, mode="reflect")   # detail only: nothing over MACRO_SIGMA_M leaks in
    sd = _maps(z_macro, strike_deg)[0]
    amp = AMP_FLOOR + (1 - AMP_FLOOR) * np.clip(sd / AMP_FULL_DEG, 0, 1)
    return z_macro + amp * canvas[:n, :n]
