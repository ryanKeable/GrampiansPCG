"""Seeds of west-face ground (M05 card 2, method A): quilted from real face strips, then dialled.

Plan: .claude/go-ahead/2026-12-15-m05-face-quilt-2.md (round 2; round 1:
.claude/go-ahead/2026-12-15-m05-face-quilt.md); detail and log on
Resources/Docs/Kanban/done/m05-patch-1km-2026-12-14--condense-seeds.md. Method C (uplift and
erosion, .claude/go-ahead/2026-12-15-m05-face-seeds.md) failed and was replaced.

A Seed stacks runs of real west-east rows from the west face (image quilting, Efros and Freeman
2001), each shifted so its west-east mean profile fits a real window's (the Seed's guide, their
correspondence map, in height and slope), joined on the least-mismatch cut and levelled by a
gradient-domain blend with both strips' slopes mixed across the overlap, as c3patch.py does at
4 km (there mixed only on the cut). Dials then run: gully depth (gully_dial.py, as walked in
L_WalkFace1Dial), relief, creek beds, valley; the gully-depth and relief defaults are the ones
the author walked and passed on Seed 42 (L_WalkFaceSeed).

Grading: every face-like 1 km window in the face area is the reference, dialled the same way when
dialled ground is graded. A window is face-like if it rises east (over 0.9) with 3-20% floor; those
two limits are the definition, so they grade a Seed directly rather than by percentile band. Each
other measure's band is the reference's 10th-90th percentile; a Seed passes if it is outside on no
more measures than the median reference window graded against the others. The same rule grades
the joins, on base and on dialled ground.

Data: Vicmap Elevation 10 m DEM, CC BY 4.0 (Resources/Docs/Plan.md).

Run from Tools/c3patch with ../.venv/Scripts/python.exe:
  face_seed.py real              measures of the real windows and the fitted creek threshold
  face_seed.py seeds             the four Seeds: maps, grading, compare, joins and lineup pictures
  face_seed.py walk <seed> <obj> the walk mesh of one Seed
"""

from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any

import numpy as np
from c3patch import min_cut_rows, poisson
from dem import Arr, hillshade, load_dem, shaded_relief
from gully_dial import dial as gully_dial
from gully_dial import fill_pits, write_obj
from scipy import ndimage  # type: ignore[import-untyped]

N, PAD, CELL = 100, 30, 10.0
M = N + 2 * PAD  # a padded Patch side
OUT = Path(__file__).parent / "out" / "face"
REAL = {  # scan_face picks (DEM row, col of the north-west corner)
    "pick 1": (2875, 2745),
    "pick 2": (2735, 2615),
    "pick 3": (3025, 2795),
    "pick 4": (3145, 2825),
}
SEEDS = (42, 101, 202, 303)

# Quilting. Source: the author's second picture of the face (DEM rows 2635-3380, cols 2605-3165).
SRC = (2635, 3380, 2605, 3165)
STRIP, OVERLAP = (50, 80), 30  # rows per strip; rows two strips share, where slopes are mixed
GAP, NEXT, REGION = 20, 40, 15  # source rows between strips; own-continuation and pick-region spans
GUIDE_DEG = 3.0  # rms slope misfit (deg) that costs as much as GUIDE_M of height misfit
GUIDE_M = 20.0  # rms misfit to the guide profile that costs as much as 10 m rms in the overlap

# Dials, defaults.
RELIEF = 1.5  # x height above the floor
# depth and cap fitted to the walked L_WalkFace1Dial (median and main-creek depth, card 2 log)
CREEK_DEPTH_M, CREEK_EXP, CREEK_MAX_M, CREEK_SIDE_DEG = 0.5, 0.4, 1.5, 30.0
VALLEY_FILL_M = 3.0
ROCK_DEG = 35.0

TAG = "walked"  # output names: the dial defaults the author walked

# Grading: every face-like window in SRC, stepped 250 m; each measure's 10th-90th percentile band.
REF_STEP, NEAR = 25, 50  # cells; windows closer than NEAR in both directions overlap by half
FACE = {"rises east": (0.9, 1.0), "floor %": (3.0, 20.0)}  # the face-like definition
LOW_ONLY = ("rises east", "rows rising %")  # only too low is a fault
HIGH_ONLY = ("join bend", "join clash %")

# Measures. Thresholds are this card's own choices, unverified.
FOLD_SIGMA, SPUR_M, FLOOR_DEG = 8, 2.5, 4.0
GEO_L, GEO_FLAT_DEG = 20, 1.0
# Tarboton's facets: (cardinal neighbour, diagonal neighbour), as (row, col) steps.
FACETS = (
    ((0, 1), (-1, 1)),
    ((-1, 0), (-1, 1)),
    ((-1, 0), (-1, -1)),
    ((0, -1), (-1, -1)),
    ((0, -1), (1, -1)),
    ((1, 0), (1, -1)),
    ((1, 0), (1, 1)),
    ((0, 1), (1, 1)),
)
DIRS = ((-1, 0), (-1, 1), (0, 1), (1, 1), (1, 0), (1, -1), (0, -1), (-1, -1))
# Geomorphon forms by (count lower, count higher), from GRASS r.geomorphon geom.c (GPL-2.0-or-later,
# used as a reference only).
FORMS = [
    "FL FL FL FS FS VL VL VL PT",
    "FL FL FS FS FS VL VL VL __",
    "FL SH SL SL HL HL VL __ __",
    "SH SH SL SL SL HL __ __ __",
    "SH SH SP SL SL __ __ __ __",
    "RI RI SP SP __ __ __ __ __",
    "RI RI RI __ __ __ __ __ __",
    "RI RI __ __ __ __ __ __ __",
    "PK __ __ __ __ __ __ __ __",
]
SHARES = {"ridge": ("RI", "PK"), "spur": ("SP",), "valley": ("VL", "PT"), "hollow": ("HL",)}


def inner(a: Arr) -> Arr:
    return a[PAD:-PAD, PAD:-PAD]


def slope_deg(z: Arr) -> Arr:
    gy, gx = np.gradient(z, CELL)
    return np.asarray(np.degrees(np.arctan(np.hypot(gx, gy))))


def geomorphons(z: Arr) -> Any:
    """Form code per cell (Jasiewicz and Stepinski 2013): 8 directions, 200 m lookup, 1 deg flat."""
    plus = np.zeros(z.shape, int)
    minus = np.zeros(z.shape, int)
    zp = np.pad(z, GEO_L, mode="edge")
    rows, cols = z.shape
    for dr, dc in DIRS:
        step = CELL * np.hypot(dr, dc)
        hi = np.full(z.shape, -90.0)
        lo = np.full(z.shape, 90.0)
        for k in range(1, GEO_L + 1):
            r0, c0 = GEO_L + dr * k, GEO_L + dc * k
            ang = np.degrees(np.arctan((zp[r0 : r0 + rows, c0 : c0 + cols] - z) / (k * step)))
            hi = np.maximum(hi, ang)
            lo = np.minimum(lo, ang)
        net = hi + lo  # nadir minus zenith angle
        plus += net > GEO_FLAT_DEG
        minus += net < -GEO_FLAT_DEG
    table = np.array([row.split() for row in FORMS])
    return table[minus, plus]


def draining_area(z: Arr) -> tuple[Arr, Arr]:
    """Pit-filled ground and D-infinity draining area in m^2 (Tarboton 1997): each cell's flow goes
    down the steepest of its eight triangular facets, split between the facet's two neighbours by
    the flow angle. Flow off the grid edge leaves."""
    f = fill_pits(z)
    rows, cols = f.shape
    fp = np.pad(f, 1, mode="constant", constant_values=np.nan)
    best = np.zeros(f.shape)
    to1 = np.full(f.shape, -1, dtype=np.int64)
    to2 = np.full(f.shape, -1, dtype=np.int64)
    share2 = np.zeros(f.shape)
    r, c = np.indices(f.shape)
    for (dr1, dc1), (dr2, dc2) in FACETS:
        e1 = fp[1 + dr1 : 1 + dr1 + rows, 1 + dc1 : 1 + dc1 + cols]
        e2 = fp[1 + dr2 : 1 + dr2 + rows, 1 + dc2 : 1 + dc2 + cols]
        s1 = (f - e1) / CELL
        s2 = (e1 - e2) / CELL
        ang = np.arctan2(s2, s1)
        s = np.hypot(s1, s2)
        low = ang < 0
        high = ang > np.pi / 4
        s = np.where(low, s1, np.where(high, (f - e2) / (CELL * np.sqrt(2)), s))
        ang = np.clip(ang, 0, np.pi / 4)
        take = np.nan_to_num(s, nan=-1.0) > best
        best = np.where(take, s, best)
        to1 = np.where(take, (r + dr1) * cols + c + dc1, to1)
        to2 = np.where(take, (r + dr2) * cols + c + dc2, to2)
        share2 = np.where(take, ang / (np.pi / 4), share2)
    acc = np.full(f.size, CELL * CELL)
    t1, t2, w2 = to1.ravel(), to2.ravel(), share2.ravel()
    for i in np.argsort(f, axis=None)[::-1]:
        if t1[i] >= 0:
            acc[t1[i]] += acc[i] * (1 - w2[i])
            acc[t2[i]] += acc[i] * w2[i]
    return f, acc.reshape(f.shape)


def floor_mask(z: Arr) -> Any:
    """The main floor: flat (under 4 deg at 40 m smoothing) and in the lowest quarter of relief."""
    s = slope_deg(ndimage.gaussian_filter(z, 4))
    low = z < z.min() + 0.25 * (z.max() - z.min())
    lab, _ = ndimage.label((s < FLOOR_DEG) & low)
    keep = lab[np.unravel_index(np.argmin(z), z.shape)]
    return lab == keep if keep else (s < FLOOR_DEG) & low


def comb(fold: Arr) -> float:
    """How strongly the folds repeat north-south: the highest autocorrelation at 100-500 m lags."""
    f = fold - fold.mean(axis=0)
    ac = [float(np.mean(f[:-k] * f[k:]) / np.mean(f * f)) for k in range(10, 51)]
    return max(ac)


def measures(zp: Arr) -> dict[str, float]:
    """The measures quilting gets for free, on a padded window; the floor is left out."""
    z = inner(zp)
    base = inner(ndimage.gaussian_filter(zp, FOLD_SIGMA))
    off = ~floor_mask(z)
    fold = z - base
    s = slope_deg(z)[off]
    top = float(np.percentile(z[~off], 90)) if (~off).any() else float(z.min())
    band = (z > top + 30) & (z < top + 150)
    lab, n = ndimage.label((fold > SPUR_M) & band & off, structure=np.ones((3, 3)))
    sizes = ndimage.sum(np.ones_like(z), lab, range(1, n + 1))
    spurs = [i + 1 for i, sz in enumerate(sizes) if sz >= 10]
    north = sorted(float(ndimage.center_of_mass(lab == i)[0]) * CELL for i in spurs)
    gaps = np.diff(north)
    form = inner(geomorphons(zp))[off]
    m = {
        "relief m": float(z.max() - z.min()),
        "rises east": float(np.corrcoef(np.arange(N), z.mean(axis=0))[0, 1]),
        "rows rising %": 100
        * float(np.mean([np.corrcoef(np.arange(N), r)[0, 1] > 0.8 for r in z])),
        "floor %": 100 * float((~off).mean()),
        "spurs": float(len(spurs)),
        "spur gap m": float(gaps.mean()) if len(gaps) else float("nan"),
        "gap spread": float(gaps.std() / gaps.mean()) if len(gaps) > 1 else float("nan"),
        "comb": comb(fold),
        "gully depth m": float(np.clip(-fold[off], 0, None).mean()),
        "slope p10": float(np.percentile(s, 10)),
        "slope p50": float(np.percentile(s, 50)),
        "slope p90": float(np.percentile(s, 90)),
    }
    for k, codes in SHARES.items():
        m[f"{k} %"] = 100 * float(np.isin(form, codes).mean())
    return m


def real_windows() -> dict[str, Arr]:
    z = load_dem()
    return {
        k: z[r - PAD : r + N + PAD, c - PAD : c + N + PAD].astype(np.float64)
        for k, (r, c) in REAL.items()
    }


def fit_creek_start(zp: Arr) -> float:
    """Draining area (m^2) where creeks start: the network best overlaying the valley forms."""
    _, area = draining_area(zp)
    valley = np.isin(inner(geomorphons(zp)), SHARES["valley"])
    best, best_a = -1.0, 0.0
    for a in np.geomspace(500, 200_000, 40):
        net = ndimage.binary_dilation(inner(area) >= a)
        score = (net & valley).sum() / (net | valley).sum()
        if score > best:
            best, best_a = float(score), float(a)
    return best_a


def profile(z: Arr) -> Arr:
    """Mean height of each column (west to east) above the lowest column mean."""
    p = z.mean(axis=0)
    return np.asarray(p - p.min())


class Source:
    """The face area, its slope, and the real windows' west-east height and slope profiles: the
    guides strips are fitted to."""

    def __init__(self) -> None:
        r0, r1, c0, c1 = SRC
        self.z = load_dem()[r0:r1, c0:c1].astype(np.float64)
        self.slope = slope_deg(self.z)
        self.guides = {
            k: (profile(w), slope_deg(w).mean(axis=0)) for k, w in real_windows().items()
        }


def quilt(seed: int, src: Source) -> dict[str, Any]:
    """One padded Patch of strips of real face rows, the strip label per cell, and the strips."""
    rng = np.random.default_rng(seed)
    z = src.z
    rows, cols = z.shape
    guide_name = list(src.guides)[int(rng.integers(len(src.guides)))]
    guide, guide_slope = src.guides[guide_name]
    used: list[tuple[int, int]] = []
    layers: list[tuple[int, Arr]] = []
    strips: list[dict[str, int]] = []
    label = np.full((M, M), -1, dtype=np.int64)
    canvas = np.full((M, M), np.nan)
    y = 0

    def fits(hh: int, gap: int) -> list[tuple[float, int, int]]:
        cands: list[tuple[float, int, int]] = []
        for s in range(0, rows - hh, 2):
            if any(s < u1 + gap and s + hh + gap > u0 for u0, u1 in used):
                continue  # no source row twice in one Patch
            if used and abs(s - (used[-1][1] - OVERLAP)) < NEXT:
                continue  # never the strip's own continuation (real ground as it lies)
            win = np.lib.stride_tricks.sliding_window_view(z[s : s + hh].mean(axis=0), M)
            fit = np.mean((win - win.min(axis=1, keepdims=True) - guide) ** 2, axis=1)
            sw = np.lib.stride_tricks.sliding_window_view(src.slope[s : s + hh].mean(axis=0), M)
            fit += np.mean((sw - guide_slope) ** 2, axis=1) * (GUIDE_M / GUIDE_DEG) ** 2
            best: tuple[float, int, int] | None = None
            for d in (int(i) for i in np.argsort(fit)[:5]):
                cost = float(fit[d]) / GUIDE_M**2
                if layers:
                    diff = z[s : s + OVERLAP, d : d + M] - canvas[y : y + OVERLAP]
                    off = float(diff.mean())
                    cost += float(np.mean((diff - off) ** 2)) / 100.0 + (off / 30.0) ** 2
                if best is None or cost < best[0]:
                    best = (cost, s, d)
            if best is not None:
                cands.append(best)
        return cands

    while not layers or y < M - OVERLAP:
        want = min(int(rng.integers(STRIP[0], STRIP[1] + 1)), M - y)
        if OVERLAP < M - (y + want - OVERLAP) < STRIP[0]:
            want = (
                M - y
            )  # the next strip would be a sliver along the edge: run this one to the edge
        cands: list[tuple[float, int, int]] = []
        for hh, gap in [(h, g) for g in (GAP, 0) for h in range(want, OVERLAP + 10, -10)]:
            cands = fits(hh, gap)
            if cands:
                break
        if not cands:
            raise RuntimeError(f"seed {seed}: no strip fits at Patch row {y}")
        cands.sort()
        if not layers:
            pool = cands
        else:
            per_region: dict[int, tuple[float, int, int]] = {}
            for cand in cands:  # sorted by cost, so the first start seen in a region is its best
                per_region.setdefault(cand[1] // REGION, cand)
            regions = sorted(per_region.values())
            pool = [c for c in regions if c[0] <= regions[0][0] * 2.0 + 0.2][:6]
        _, s, d = pool[int(rng.integers(len(pool)))]
        strip = z[s : s + hh, d : d + M].copy()
        k = len(layers)
        if k == 0:
            canvas[:hh] = strip
            label[:hh] = 0
        else:
            diff = strip[:OVERLAP] - canvas[y : y + OVERLAP]
            cut = min_cut_rows((diff - diff.mean()) ** 2)
            for c in range(M):
                canvas[y + cut[c] : y + hh, c] = strip[cut[c] :, c]
                label[y + cut[c] : y + hh, c] = k
        used.append((s, s + hh))
        layers.append((y, strip))
        strips.append({"dem_row": s + SRC[0], "rows": hh, "dem_col": d + SRC[2], "patch_row": y})
        y += hh - OVERLAP
    return {"z": blend(layers, label), "label": label, "strips": strips, "guide": guide_name}


def blend(layers: list[tuple[int, Arr]], label: Any) -> Arr:
    """Gradient-domain join: each strip's own slopes; across the overlap of two strips, both
    strips' slopes mixed, the lower strip's weight rising from 0 to 1 going south."""
    gy_k = np.full((len(layers), M - 1, M), np.nan)
    gx_k = np.full((len(layers), M, M - 1), np.nan)
    for k, (y, b) in enumerate(layers):
        gy_k[k, y : y + b.shape[0] - 1] = np.diff(b, axis=0)
        gx_k[k, y : y + b.shape[0]] = np.diff(b, axis=1)

    def pick(g: Arr, a: Any, b: Any) -> Arr:
        i, j = np.indices(a.shape)
        ga, gb = g[a, i, j], g[b, i, j]
        both = np.where(np.isnan(gb), ga, np.where(np.isnan(ga), gb, 0.5 * (ga + gb)))
        return np.asarray(np.where(a == b, ga, both))

    gx = pick(gx_k, label[:, :-1], label[:, 1:])
    gy = pick(gy_k, label[:-1, :], label[1:, :])
    for k in range(1, len(layers)):
        y = layers[k][0]
        for g, g_k in ((gx, gx_k), (gy, gy_k)):
            rows = slice(y, min(y + OVERLAP, g.shape[0]))
            a, b = g_k[k - 1, rows], g_k[k, rows]
            w = ((np.arange(rows.stop - y) + 0.5) / OVERLAP)[:, None]
            both = ~(np.isnan(a) | np.isnan(b))
            g[rows] = np.where(both, (1 - w) * a + w * b, g[rows])
    u = poisson(gx, gy)
    first = layers[0][1]
    return np.asarray(u - u[: first.shape[0]].mean() + first.mean())


def joins(zp: Arr, label: Any) -> dict[str, float]:
    """How the strip joins show, on the Patch's cut cells (where the strip changes going south).

    join bend: north-south bend (second difference) on cut cells over the bend on all cells.
    join clash %: cut cells with a valley form on one side and a ridge or spur on the other.
    On a real window with a Seed's label, they give what the same lines read like on real ground.
    """
    z, lab = inner(zp), inner(label)
    cut = np.zeros(z.shape, bool)
    cut[1:-2] = lab[1:-2] != lab[2:-1]
    bend = np.abs(np.diff(z, 2, axis=0))
    on = np.maximum(bend[:-1], bend[1:])[cut[1:-2]]
    form = inner(geomorphons(zp))
    low = np.isin(form, SHARES["valley"] + SHARES["hollow"])
    high = np.isin(form, SHARES["ridge"] + SHARES["spur"])
    clash = ((low[1:-2] & high[2:-1]) | (high[1:-2] & low[2:-1]))[cut[1:-2]]
    return {"join bend": float(on.mean() / bend.mean()), "join clash %": 100 * float(clash.mean())}


def dials(zp: Arr, creek_start: float) -> dict[str, Arr]:
    """Gully depth, relief, creek beds, valley, in that order; returns the height and its maps
    (padded)."""
    zp = gully_dial(zp)[0]
    floor = floor_mask(zp)
    _, idx = ndimage.distance_transform_edt(~floor, return_indices=True)
    zf = zp[idx[0], idx[1]]
    z = zf + (zp - zf) * RELIEF
    z, area = draining_area(z)
    creek = area >= creek_start
    depth = np.clip(CREEK_DEPTH_M * (area / creek_start) ** CREEK_EXP, 0, CREEK_MAX_M)
    dist, idx = ndimage.distance_transform_edt(~creek, return_indices=True)
    # cut below the local ground: an absolute bed level planes every slope over the side angle
    side = dist * CELL * np.tan(np.radians(CREEK_SIDE_DEG))
    z = z - np.clip(depth[idx[0], idx[1]] - side, 0, None)
    rock = slope_deg(z) > ROCK_DEG
    _, idx = ndimage.distance_transform_edt(~floor, return_indices=True)
    # nearest floor height jumps where nearest-cell regions meet: smoothed, or the fill is stepped
    level = ndimage.gaussian_filter(z[idx[0], idx[1]], 3) + VALLEY_FILL_M
    fill = (z < level) & ~rock
    toe = ndimage.gaussian_filter(np.where(fill, level - z, 0.0), 3)  # no step at the fill's edge
    z = fill_pits(z + np.where(rock, 0.0, toe))
    _, area = draining_area(z)
    maps = {
        "height": z,
        "rock": slope_deg(z) > ROCK_DEG,
        "fill": fill | floor,
        "creek bed": area >= creek_start,
        "slope": slope_deg(z),
        "draining area": area,
    }
    return {k: np.asarray(v, np.float64) for k, v in maps.items()}


def write_maps(seed: int, maps: dict[str, Arr]) -> None:
    from PIL import Image  # type: ignore[import-not-found]

    d = OUT / f"seed_{seed}"
    d.mkdir(parents=True, exist_ok=True)
    h = maps["height"]
    lo, hi = float(h.min()), float(h.max())
    Image.fromarray(((h - lo) / (hi - lo) * 65535).astype(np.uint16)).save(d / "height.png")
    for k in ("rock", "fill", "creek bed"):
        Image.fromarray((maps[k] > 0).astype(np.uint8) * 255).save(d / f"{k.replace(' ', '_')}.png")
    Image.fromarray(np.clip(maps["slope"] / 90 * 255, 0, 255).astype(np.uint8)).save(
        d / "slope.png"
    )
    la = np.log10(maps["draining area"])
    Image.fromarray(((la - 2) / 4 * 255).clip(0, 255).astype(np.uint8)).save(
        d / "draining_area.png"
    )
    meta = {
        "height m": [lo, hi],
        "cell m": CELL,
        "slope": "0-90 deg",
        "draining area": "log10 2-6 m^2",
    }
    (d / "maps.json").write_text(json.dumps(meta, indent=1))


def run_real() -> dict[str, Any]:
    wins = real_windows()
    res = {k: measures(v) for k, v in wins.items()}
    res["creek start m2"] = fit_creek_start(wins["pick 1"])  # type: ignore[assignment]
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "real.json").write_text(json.dumps(res, indent=1))
    return res


def face_windows() -> dict[tuple[int, int], Arr]:
    """Every face-like 1 km window in SRC (FACE), padded, by north-west corner."""
    dem = load_dem()
    out = {}
    for r in range(SRC[0], SRC[1] - N, REF_STEP):
        for c in range(SRC[2], SRC[3] - N, REF_STEP):
            w = dem[r - PAD : r + N + PAD, c - PAD : c + N + PAD].astype(np.float64)
            z = inner(w)
            floor = float(floor_mask(z).mean())
            rise = np.corrcoef(np.arange(N), z.mean(axis=0))[0, 1]
            lo, hi = FACE["floor %"]
            if rise > FACE["rises east"][0] and lo < 100 * floor < hi:
                out[(r, c)] = w
    return out


def bands(ref: list[dict[str, float]]) -> dict[str, tuple[float, float]]:
    """Each measure's 10th-90th percentile over the reference windows; FACE limits as they are."""
    out = dict(FACE)
    for k in ref[0]:
        vals = [r[k] for r in ref if not np.isnan(r[k])]
        if vals and k not in FACE:
            out[k] = (float(np.percentile(vals, 10)), float(np.percentile(vals, 90)))
    return out


def verdict(m: dict[str, float], band: dict[str, tuple[float, float]]) -> list[str]:
    """The measures where a window falls outside the real band (one side only where marked)."""
    out = []
    for k, v in m.items():
        if k == "relief m" or k not in band or np.isnan(v):
            continue
        lo, hi = band[k]
        if (v < lo and k not in HIGH_ONLY) or (v > hi and k not in LOW_ONLY):
            out.append(f"{k} {v:.1f} (real {lo:.1f}-{hi:.1f})")
    return out


def real_counts(ref: dict[tuple[int, int], dict[str, float]]) -> list[int]:
    """Each reference window's outside count against the others (half-overlapping left out)."""
    out = []
    for (r, c), m in ref.items():
        rest = [v for (rr, cc), v in ref.items() if abs(rr - r) >= NEAR or abs(cc - c) >= NEAR]
        out.append(len(verdict(m, bands(rest))))
    return out


def grade(
    ref: dict[tuple[int, int], dict[str, float]], m: dict[str, float]
) -> tuple[list[str], float, list[int]]:
    """A window's misses against the reference, the allowance, and the reference's own counts."""
    counts = real_counts(ref)
    return verdict(m, bands(list(ref.values()))), float(np.median(counts)), counts


def run_seeds() -> None:
    real = (
        json.loads((OUT / "real.json").read_text()) if (OUT / "real.json").exists() else run_real()
    )
    ref_base = face_windows()
    ref_dial = {k: dials(w, real["creek start m2"])["height"] for k, w in ref_base.items()}
    m_base = {k: measures(w) for k, w in ref_base.items()}
    m_dial = {k: measures(w) for k, w in ref_dial.items()}
    print(f"{len(ref_base)} real windows", flush=True)
    wins = real_windows()
    src = Source()
    rows: list[tuple[str, Arr, Arr | None]] = [("pick 1", wins["pick 1"], None)]
    labels: list[tuple[str, Arr, Any]] = []
    dialled_seeds: list[Arr] = []
    report: dict[str, Any] = {"real windows": len(ref_base)}
    for s in SEEDS:
        q = quilt(s, src)
        zp, lab = q["z"], q["label"]
        maps = dials(zp, real["creek start m2"])
        write_maps(s, {k: inner(v) for k, v in maps.items()})
        np.save(OUT / f"seed_{s}" / "height.npy", inner(maps["height"]))
        r: dict[str, Any] = {}
        for name, ref, mref, z in (
            ("base", ref_base, m_base, zp),
            ("dialled", ref_dial, m_dial, maps["height"]),
        ):
            out, allowed, counts = grade(mref, measures(z))
            jout, jallowed, jcounts = grade(
                {k: joins(w, lab) for k, w in ref.items()}, joins(z, lab)
            )
            r[name] = {
                "outside": out,
                "allowed": allowed,
                "real counts": counts,
                "joins": joins(z, lab),
                "joins outside": jout,
                "joins allowed": jallowed,
                "real join counts": jcounts,
                "pass": len(out) <= allowed and len(jout) <= jallowed,
            }
        r["pass"] = r["base"]["pass"] and r["dialled"]["pass"]
        r["guide"], r["strips"] = q["guide"], q["strips"]
        report[str(s)] = r
        rows.append((f"Seed {s}", zp, inner(maps["height"])))
        labels.append((f"Seed {s}", zp, lab))
        dialled_seeds.append(inner(maps["height"]))
        print(
            s,
            "pass" if r["pass"] else "fail",
            {n: r[n]["outside"] + r[n]["joins outside"] for n in ("base", "dialled")},
            flush=True,
        )
    (OUT / f"seeds_{TAG}.json").write_text(json.dumps(report, indent=1))
    picture(rows, report)
    joins_picture(labels)
    lineups(dialled_seeds, [inner(w) for w in ref_dial.values()])


def lineups(seeds: list[Any], ref: list[Arr]) -> None:
    """Per Seed, its dialled ground among three dialled real face windows, shuffled, each shown as
    height above its own lowest point on its own colour range; the key is written outside
    out/face."""
    import matplotlib  # type: ignore[import-not-found]

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt  # type: ignore[import-not-found]

    rng = np.random.default_rng(7)
    key = {}
    for n, h in enumerate(seeds, start=1):
        tiles = [h] + [ref[i] for i in rng.choice(len(ref), 3, replace=False)]
        tiles = [x - x.min() for x in tiles]
        order = rng.permutation(4)
        fig, ax = plt.subplots(1, 4, figsize=(16, 4.4))
        for slot, i in enumerate(order):
            shaded_relief(ax[slot], tiles[i], title=f"tile {slot + 1}")
        fig.savefig(OUT / f"lineup_{TAG}_{n}.png", dpi=70, bbox_inches="tight")
        plt.close(fig)
        key[f"lineup {n}"] = f"Seed {SEEDS[n - 1]} is tile {int(np.argmin(order)) + 1}"
    (OUT.parent / f"lineup_key_{TAG}.json").write_text(json.dumps(key, indent=1))


def picture(rows: list[tuple[str, Arr, Arr | None]], rep: Any) -> None:
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    fig, ax = plt.subplots(3, len(rows), figsize=(4.2 * len(rows), 13))
    for i, (name, zp, dialled) in enumerate(rows):
        z = inner(zp)
        shaded_relief(ax[0, i], z, title=f"{name}: base, {z.min():.0f}-{z.max():.0f} m")
        if dialled is not None:
            shaded_relief(ax[1, i], dialled, title=f"{name}: dials at defaults")
        else:
            ax[1, i].axis("off")
        x = np.arange(N) * CELL
        ax[2, i].plot(x, z[N // 2] - z.min(), "k", label="base")
        if dialled is not None:
            ax[2, i].plot(x, dialled[N // 2] - z.min(), "r", label="dialled")
        ax[2, i].set_ylim(-20, 400)
        ax[2, i].set_title(f"{name}: west-east profile, middle row", fontsize=9)
        ax[2, i].set_xlabel("m east")
        ax[2, i].legend(fontsize=8)
        if name.split()[-1] in rep:
            r = rep[name.split()[-1]]
            lines = ["pass" if r["pass"] else "fail"]
            for g in ("base", "dialled"):
                d = r[g]
                lines.append(
                    f"{g}: {len(d['outside'])} of {d['allowed']:.0f} allowed, "
                    f"joins {len(d['joins outside'])} of {d['joins allowed']:.0f}"
                )
                lines += d["outside"] + d["joins outside"]
            ax[2, i].text(
                0.02,
                0.98,
                "\n".join(lines),
                va="top",
                transform=ax[2, i].transAxes,
                fontsize=7,
            )
    fig.savefig(OUT / f"compare_{TAG}.png", dpi=70, bbox_inches="tight")


def joins_picture(labels: list[tuple[str, Arr, Any]]) -> None:
    """Each Seed's base ground with its strip joins (apart, so the compare picture is seen blind);
    below, the dialled ground lit low from the north, which shows east-west creases."""
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    fig, ax = plt.subplots(2, len(labels), figsize=(4.2 * len(labels), 9))
    for i, (name, zp, label) in enumerate(labels):
        dialled = np.load(OUT / f"seed_{name.split()[-1]}" / "height.npy")
        ax[1, i].imshow(hillshade(dialled, az=0.0, alt=20.0), cmap="gray", extent=(0, 1, 0, 1))
        ax[1, i].set_title(f"{name}: dialled, low sun from north", fontsize=9)
        shaded_relief(ax[0, i], inner(zp), title=f"{name}: strip joins")
        lab = inner(label).astype(np.float64)
        ax[0, i].contour(
            lab,
            levels=np.arange(lab.max()) + 0.5,
            colors="r",
            linewidths=1,
            extent=(0, N * CELL / 1000, N * CELL / 1000, 0),
        )
    fig.savefig(OUT / f"joins_{TAG}.png", dpi=70, bbox_inches="tight")


def main() -> None:
    cmd = sys.argv[1]
    if cmd == "real":
        print(json.dumps(run_real(), indent=1))
    elif cmd == "seeds":
        run_seeds()
    elif cmd == "walk":
        h = np.load(OUT / f"seed_{sys.argv[2]}" / "height.npy")
        write_obj(sys.argv[3], h - h.min())


if __name__ == "__main__":
    main()
