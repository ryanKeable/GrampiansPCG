"""Round 2, traced ridges: follow C3's ridge lines, smooth them to their big bends, draw cuestas along them, add Seed wobble.
Card: m03-terrain-modelling-2026-11-11--direct-ridges. Brief: Resources/Docs/Handoff/m03-traced-ridges.md.
C3 rule (measured 2026-11-19, log.md round 2): a traced crest's end is where it stops passing the 20 m prominence test, not
where the ridge stops; 500 m past the end the ridge axis is still within about 100 m of the end height. So each line follows
its ridge axis across the window and ends only where it merges into a bigger line or leaves the window.
C3 and all measures are north-up (row 0 = north, 200 x 200 cells); the drawn field is row 0 = south, as in model.py.
C3 row r, column c sits at x = c * 20 m east, y = (199 - r) * 20 m north of the Patch's south-west corner.
Each line's cross-section is measured from C3 per row, like its height: distance and height of the foot on each side
(the first low point walking away from the crest: a valley floor, or the notch against the next ridge), so small crests
sit on the raised ground C3 has around them.
Seed draws, in order: per line, sideways wiggle then height wobble; then ground noise.
"""
from dataclasses import dataclass

import numpy as np
from scipy import ndimage
from scipy.interpolate import make_lsq_spline

from .c3ref import load_c3  # noqa: F401  (also puts Tools/landforms on sys.path)
from .model import CELL, _smooth_noise, crop, padded_nodes
import measure as m  # noqa: E402

N = 200            # C3 cells per side
SAME = 3           # PLACEHOLDER: two axes within 3 cells (60 m) on a row are the same line on that row
SAME_SHARE = 0.9   # PLACEHOLDER: fragments whose axes are the same on 90 % of rows belong to one line
EDGE = 3           # an axis within 3 cells of the east or west edge: the crest is at or past the edge there
END = 3            # a line within 3 rows of the north or south edge carries on into the margin
FOOT_RISE_M = 40.0 # PLACEHOLDER: walking away from a crest, the foot is the lowest point before the ground rises 40 m again
                   # (10 m stopped the main ridge at the bench's 33 m notch on some rows and not others)
FOOT_SMOOTH = 3    # PLACEHOLDER: east-west profiles smoothed over 3 cells (60 m) before finding feet
JOIN = 10          # PLACEHOLDER: two line pieces whose ends are within 10 rows and 10 columns are one line
BRIDGE = 5         # PLACEHOLDER: rows off a high for up to 2 x 5 rows (200 m), as on the broad north summit, stay in the line
WIGGLE_REACH_M = 200.0    # PLACEHOLDER: the Seed's sideways wiggle moves the ground near the crest, fading out over about this
MEASURE_KNOT_M = 1000.0   # the small-wander measure smooths at one control point per km on C3 and the Patch alike


@dataclass(frozen=True)
class TracedParams:
    seed: int = 42
    cells: int = 200
    pad_m: float = 1000.0
    knot_m: float = 1000.0       # smoothing of crest position and height: one control point per km (brief placeholder)
    foot_knot_m: float = 1000.0  # smoothing of the measured feet (PLACEHOLDER)
    taper_m: float = 200.0       # PLACEHOLDER: a line ending inside the Patch loses its height over this length, into what lies under it
    # Cross-section: feet (distance, height) measured from C3 per line; face shapes from iteration 10 (round 1)
    scarp_shape: float = 1.0     # multiplier on the east-face shape measured from C3 (shape >1: concave, <1: convex)
    dip_shape: float = 1.0       # multiplier on the west-face shape measured from C3
    foot_decay_m: float = 300.0  # PLACEHOLDER: beyond a foot that sits above the floor, the ground falls to the floor over about this
    floor_m: float = 340.0
    floor_fall_m_per_km: float = 18.0
    # Seed, along each line
    wiggle_m: float = 40.0
    wiggle_len_m: float = 300.0
    wobble_m: float = 15.0
    wobble_len_m: float = 400.0
    # Iteration 7 on (author, 2026-11-19): one line on C3's cliff top; across it, C3's measured profile smoothed along the
    # ridge (shoulders, bench, plateau and east ridge come from it); the Seed bends the ground with a smooth 2-D warp
    profile: bool = False
    profile_step_m: float = 100.0   # profile sampled every 100 m out from the line (author's choice)
    cliff_frac: float = 0.5         # PLACEHOLDER: the cliff top is where the east-facing slope first reaches half the cliff's steepest
    across_m: float = 0.0           # PLACEHOLDER: profile also smoothed across neighbouring offsets (Gaussian, metres)...
    across_from_m: float = 0.0      # PLACEHOLDER: ...rising from none at the cliff top to full at this distance from it (0: full everywhere)
    warp_m: float = 30.0            # Seed: 2-D warp amplitude
    warp_len_m: float = 300.0       # Seed: 2-D warp length
    noise_m: float = 12.0        # ground roughness, iteration 10's (author, 2026-11-19)
    noise_len_m: float = 150.0


def crest_mask(z):
    """The checker's crest rule (measure.trace_crests): highest cell within +-100 m across the ridge, 20 m above both profile
    ends, in a run of at least 5 cells. trace_crests returns no cell positions, so the rule is repeated with its constants.
    Returns (mask, prominence, fragment labels)."""
    b = m.across_bearing(z)
    ux, uy = np.sin(np.radians(b)), np.cos(np.radians(b))
    rr, cc = np.mgrid[:z.shape[0], :z.shape[1]].astype(float)
    H = m.HALF_PROFILE
    prof = np.stack([m._sample(z, rr - uy * o, cc + ux * o) for o in range(-H, H + 1)])
    prom = prof[H] - np.maximum(prof[0], prof[-1])
    mask = (prof[H] >= prof.max(0)) & (prom >= m.MIN_PROMINENCE_M)
    mask[:H] = mask[-H:] = False
    mask[:, :H] = mask[:, -H:] = False
    lab, n = ndimage.label(mask, structure=np.ones((3, 3)))
    sizes = ndimage.sum(mask, lab, range(1, n + 1))
    keep = np.isin(lab, 1 + np.nonzero(sizes >= m.MIN_CREST_CELLS)[0])
    return keep, prom, np.where(keep, lab, 0)


def _follow(z, r0, c0):
    """The ridge axis through (r0, c0): row by row, the highest cell within 2 cells of the last one."""
    col = np.empty(z.shape[0], int)
    col[r0] = c0
    for step in (-1, 1):
        cur, r = c0, r0 + step
        while 0 <= r < z.shape[0]:
            lo = max(0, cur - 2)
            cur = lo + int(np.argmax(z[r, lo:cur + 3]))
            col[r] = cur
            r += step
    return col


def trace_lines(z):
    """Ridge lines of a north-up field: each traced fragment's axis followed across the window; fragments on one axis
    grouped; each group keeps the rows where it is not already a bigger line and is on a high (prominence 0 or more) or at
    the edge. Returns a list (biggest first) of dicts: rows, cols, heights, traced (cell count)."""
    mask, prom, lab = crest_mask(z)
    frags = []
    for i in np.unique(lab[mask]):
        r, c = np.nonzero(lab == i)
        mid = int(np.median(r))
        frags.append([r.size, _follow(z, mid, int(round(c[r == mid].mean())))])
    groups = []
    for size, ax in sorted(frags, key=lambda f: -f[0]):
        for g in groups:
            if np.mean(abs(g[1] - ax) <= SAME) >= SAME_SHARE:
                g[0] += size
                break
        else:
            groups.append([size, ax])
    rows = np.arange(z.shape[0])
    lines, taken = [], []
    for size, ax in sorted(groups, key=lambda g: -g[0]):
        own = np.ones(rows.size, bool)
        for t in taken:
            own &= abs(ax - t) > SAME
        edge = (ax < EDGE) | (ax >= z.shape[1] - EDGE)
        own &= ndimage.binary_closing(np.pad((prom[rows, ax] >= 0) | edge, BRIDGE), iterations=BRIDGE)[BRIDGE:-BRIDGE]
        taken.append(ax)
        lab_runs, n = ndimage.label(own)
        for j in range(1, n + 1):
            rr = rows[lab_runs == j]
            if rr.size >= m.MIN_CREST_CELLS:
                lines.append({"rows": rr, "cols": ax[rr], "traced": int(size)})
    lines = _join(lines)
    q = ndimage.gaussian_filter1d(z, FOOT_SMOOTH, axis=1)
    for L in lines:
        L["heights"] = z[L["rows"], L["cols"]]
        feet = np.array([[*_foot(q[r], c, -1), *_foot(q[r], c, +1)] for r, c in zip(L["rows"], L["cols"])])
        L["west_w"], L["west_z"], L["east_w"], L["east_z"] = feet.T
        for side, sgn in (("west", -1), ("east", +1)):   # face shape: the exponent that puts the face's midpoint at C3's height
            mid = np.array([q[r, int(np.clip(c + sgn * round(wd / CELL / 2), 0, z.shape[1] - 1))]
                            for r, c, wd in zip(L["rows"], L["cols"], L[side + "_w"])])
            frac = np.clip((mid - L[side + "_z"]) / np.maximum(L["heights"] - L[side + "_z"], 1), 0.05, 0.95)
            L[side + "_s"] = np.log(frac) / np.log(0.5)
    return lines


def _join(lines):
    """Join pieces that meet end to end (the east ridge runs along the edge in several pieces)."""
    lines = sorted(lines, key=lambda L: L["rows"][0])
    out = []
    for L in lines:
        for P in out:
            gap = L["rows"][0] - P["rows"][-1]
            if 0 < gap <= JOIN and abs(int(L["cols"][0]) - int(P["cols"][-1])) <= JOIN:
                P["rows"] = np.r_[P["rows"], L["rows"]]
                P["cols"] = np.r_[P["cols"], L["cols"]]
                P["traced"] += L["traced"]
                break
        else:
            out.append(dict(L))
    return sorted(out, key=lambda L: -L["traced"])


def _foot(q, a, step):
    """(distance m, height) of the foot walking from column a in direction step along profile q."""
    lo, best, c = q[a], a, a
    while 0 <= c + step < q.size:
        c += step
        if q[c] < lo:
            lo, best = q[c], c
        elif q[c] > lo + FOOT_RISE_M:
            break
    return max(abs(best - a), 1) * CELL, lo


def _lsq(y, v, knot_m):
    a, b = y[0], y[-1]
    k = min(3, len(y) - 1)
    inner = np.arange(a + knot_m, b - knot_m / 2, knot_m)
    return make_lsq_spline(y, v, np.r_[[a] * (k + 1), inner, [b] * (k + 1)], k=k)


def smooth_lines(lines, knot_m, foot_knot_m=None):
    """Each line's position and height fitted against distance along it with control points every knot_m; its feet every
    foot_knot_m (default knot_m)."""
    out = []
    for L in lines:
        o = np.argsort(-L["rows"])                        # increasing y
        y = (N - 1 - L["rows"][o]) * CELL
        out.append({"y0": float(y[0]), "y1": float(y[-1]), "x": _lsq(y, L["cols"][o] * CELL, knot_m),
                    **{k: _lsq(y, L[k][o].astype(float), foot_knot_m or knot_m) for k in ("west_w", "west_z", "east_w", "east_z", "west_s", "east_s")},
                    "h": _lsq(y, L["heights"][o].astype(float), knot_m),
                    "open_s": bool(L["rows"].max() >= N - 1 - END), "open_n": bool(L["rows"].min() <= END),
                    "traced": L["traced"]})
    return out


def c3_lines(knot_m, foot_knot_m=None):
    return smooth_lines(trace_lines(load_c3()), knot_m, foot_knot_m)


def _line_noise(rng, n, length_m):
    a = ndimage.gaussian_filter1d(rng.standard_normal(n), length_m / CELL, mode="nearest")
    return a / a.std()


def draw(p, lines):
    """Cuestas along the given lines on the padded grid (row 0 = south); crop(p, z) gives the Patch. Each line's
    cross-section: steep scarp east over an apron, concave dip slope west, widths scaled by its height above the floor.
    The ground is the highest of the floor and every line's cross-section."""
    rng = np.random.default_rng(p.seed)
    nn = padded_nodes(p)
    k0 = round(p.pad_m / CELL)
    ys = (np.arange(nn) - k0) * CELL                     # metres north of the Patch's south edge, per row
    xs = (np.arange(nn) - k0) * CELL
    floor = p.floor_m + p.floor_fall_m_per_km * (ys - p.cells * CELL / 2) / 1000
    z = np.repeat(floor[:, None], nn, 1)
    f = floor[:, None]
    for L in lines:
        wig = _line_noise(rng, nn, p.wiggle_len_m) * p.wiggle_m
        wob = _line_noise(rng, nn, p.wobble_len_m) * p.wobble_m
        yy = np.clip(ys, L["y0"], L["y1"])               # past an open end the line holds its end position and height
        past = np.zeros(nn) + (0 if L["open_s"] else np.maximum(L["y0"] - ys, 0)) + (0 if L["open_n"] else np.maximum(ys - L["y1"], 0))
        fade = np.clip(1 - past / p.taper_m, 0, 1)[:, None]
        h = np.maximum(L["h"](yy) + wob, floor)[:, None]
        w0 = xs[None, :] - L["x"](yy)[:, None]
        w = w0 - wig[:, None] * np.exp(-(w0 / WIGGLE_REACH_M) ** 2)   # metres east of the crest; only the crest zone wiggles
        def face(width, foot, shape, d):                  # d: metres from the crest towards this foot
            shape = np.clip(L[shape[0]](yy), 0.1, 5)[:, None] * shape[1]
            width = np.maximum(L[width](yy), CELL)[:, None]
            foot = np.clip(L[foot](yy)[:, None], f, h)
            on = foot + (h - foot) * np.clip(1 - d / width, 0, 1) ** shape
            beyond = f + (foot - f) * np.exp(-np.maximum(d - width, 0) / p.foot_decay_m)
            return np.where(d <= width, on, beyond)
        line = np.where(w >= 0, face("east_w", "east_z", ("east_s", p.scarp_shape), w), face("west_w", "west_z", ("west_s", p.dip_shape), -w))
        z = np.maximum(z, f + (line - f) * fade)
    ground = _smooth_noise(rng, (nn, nn), p.noise_len_m / CELL) * p.noise_m
    gy, gx = np.gradient(z, CELL)
    return z + ground * np.clip(np.hypot(gx, gy) / 0.2, 0.2, 1.5)   # as model.draw_ridges: rough faces, smooth floors


def north_up(p, z):
    """Padded drawn field (row 0 = south) to the Patch's 200 x 200 north-up cells, aligned with C3 rows."""
    return np.flipud(crop(p, z))[1:, :N]


def main_crest(z):
    """Per row: the main crest's x (m) and height, as the scratch diff.py did (highest cell in columns 30 to 110)."""
    sub = z[:, 30:110]
    return (sub.argmax(1) + 30) * CELL, sub.max(1)


def crest_cols(z):
    """Crests on six east-west lines (rows 20, 50 .. 170), the scratch diff.py rule: 15 m prominence within +-5 cells."""
    out = []
    for r in range(20, N, 30):
        q = ndimage.gaussian_filter1d(z[r], 1.5)
        out.append([c for c in range(5, N - 5) if q[c] == q[c - 5:c + 6].max() and q[c] - q[c - 5:c + 6].min() > 15])
    return out


def crests_per_line(z):
    return [len(c) for c in crest_cols(z)]


def measures(z):
    y = np.arange(N) * CELL
    cx, ch = main_crest(z)
    big = cx - np.polyval(np.polyfit(y, cx, 1), y)
    small = cx - _lsq(y, cx.astype(float), MEASURE_KNOT_M)(y)
    # small wander: median, not spread, so C3's row-0 jump and north-summit jog don't swamp it (author, 2026-11-19)
    return {"big_wander_m": float(big.std()), "small_wander_m": float(np.median(abs(small))),
            "crest_thirds_m": [float(ch[10:40].mean()), float(ch[85:115].mean()), float(ch[160:190].mean())],
            "crests_per_line": crests_per_line(z)}


def match(zp, c3):
    """The brief's match test, both fields north-up 200 x 200. Thresholds are the brief's placeholders."""
    mp, mc = crest_mask(zp)[0], crest_mask(c3)[0]
    to_c3 = float(np.median(ndimage.distance_transform_edt(~mc)[mp]) * CELL) if mp.any() else float("inf")
    to_p = float(np.median(ndimage.distance_transform_edt(~mp)[mc]) * CELL) if mp.any() else float("inf")
    a, b = measures(zp), measures(c3)
    ok = {"position": max(to_c3, to_p) <= 60,
          "big_wander": abs(a["big_wander_m"] - b["big_wander_m"]) <= 0.25 * b["big_wander_m"],
          "small_wander": abs(a["small_wander_m"] - b["small_wander_m"]) <= 0.25 * b["small_wander_m"],
          "crest_thirds": all(abs(u - v) <= 50 for u, v in zip(a["crest_thirds_m"], b["crest_thirds_m"])),
          "crests_per_line": sum(u == v for u, v in zip(a["crests_per_line"], b["crests_per_line"])) >= 5}
    return {"patch": {"position_to_c3_m": to_c3, "position_c3_to_patch_m": to_p, **a}, "c3": b, "ok": ok,
            "passed": sum(ok.values())}


PROFILE_RANGE_M = (-2600.0, 4000.0)   # offsets from the line covering the window (line at 1.0 to 1.6 km east); held beyond


def cliff_top(z, frac):
    """Per row of a north-up field: column of the top of the steep east face (C3's main scarp, columns 30 to 120). The
    steepest east-facing cell, then west while the east-facing slope stays at least frac of that."""
    q = ndimage.gaussian_filter1d(z, FOOT_SMOOTH, axis=1)
    e = (q[:, :-1] - q[:, 1:]) / CELL                        # east-facing slope, rise per m
    cols = []
    for r in range(z.shape[0]):
        c = 30 + int(np.argmax(e[r, 30:120]))
        lim = frac * e[r, c]
        while c > 30 and e[r, c - 1] >= lim:
            c -= 1
        cols.append(c)
    return np.array(cols)


def profile_line(z, p):
    """The cliff-top line (x and height against y, control points every knot_m) and C3's across-line profile: heights at
    offsets every profile_step_m, each offset smoothed along the line at knot_m."""
    rows = np.arange(N)
    cols = cliff_top(z, p.cliff_frac)
    y = (N - 1 - rows[::-1]) * CELL                          # increasing y
    xs = cols[::-1] * CELL
    xl = _lsq(y, xs.astype(float), p.knot_m)
    offs = np.arange(PROFILE_RANGE_M[0], PROFILE_RANGE_M[1] + 1, p.profile_step_m)
    rr = np.repeat(rows[::-1, None], offs.size, 1).astype(float)
    cc = (xl(y)[:, None] + offs[None, :]) / CELL
    prof = ndimage.map_coordinates(z, [rr, cc], order=1, mode="nearest")
    if p.across_m > 0:   # bumps at one offset otherwise become stripes running the length of the ridge
        smooth = ndimage.gaussian_filter1d(prof, p.across_m / p.profile_step_m, axis=1, mode="nearest")
        wt = np.clip(abs(offs) / p.across_from_m, 0, 1) if p.across_from_m > 0 else 1.0
        prof = prof + (smooth - prof) * wt
    return {"y0": 0.0, "y1": float(y[-1]), "x": xl, "h": _lsq(y, z[rows[::-1], cols[::-1]].astype(float), p.knot_m),
            "offs": offs, "prof": [_lsq(y, prof[:, k], p.knot_m) for k in range(offs.size)], "raw_cols": cols}


def draw_profile(p, L, with_offset=False):
    """Ground from the smoothed profile around the line, bent by the Seed's 2-D warp, plus iteration 10's roughness.
    Padded grid, row 0 = south. Seed draws, in order: warp east, warp north, ground noise.
    with_offset: also return each node's distance east of the cliff-top line (m), bent by the same warp."""
    rng = np.random.default_rng(p.seed)
    nn = padded_nodes(p)
    k0 = round(p.pad_m / CELL)
    ys = (np.arange(nn) - k0) * CELL
    xs = (np.arange(nn) - k0) * CELL
    yy = np.clip(ys, L["y0"], L["y1"])                       # past the Patch's north and south edges the profile is held
    P = np.stack([s(yy) for s in L["prof"]], 1)
    xl = L["x"](yy)
    z = np.stack([np.interp(xs - xl[j], L["offs"], P[j]) for j in range(nn)])
    wx = _smooth_noise(rng, (nn, nn), p.warp_len_m / CELL) * p.warp_m / CELL
    wy = _smooth_noise(rng, (nn, nn), p.warp_len_m / CELL) * p.warp_m / CELL
    r, c = np.mgrid[0:nn, 0:nn].astype(float)
    z = ndimage.map_coordinates(z, [r + wy, c + wx], order=1, mode="nearest")
    off = ndimage.map_coordinates(xs[None, :] - xl[:, None], [r + wy, c + wx], order=1, mode="nearest")
    ground = _smooth_noise(rng, (nn, nn), p.noise_len_m / CELL) * p.noise_m
    gy, gx = np.gradient(z, CELL)
    z = z + ground * np.clip(np.hypot(gx, gy) / 0.2, 0.2, 1.5)
    return (z, off) if with_offset else z
