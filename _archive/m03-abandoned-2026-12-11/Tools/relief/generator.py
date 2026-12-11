"""Hybrid Grampians (Gariwerd) pipeline for the 4 x 4 km Patch, with Unreal Mesh Terrain + PCG exports (author 2026-11-23).
main() runs relief/macro.py (smooth skeleton) + relief/quilt.py (real Vicmap detail), then hybrid_parts upsamples to cell_m, cuts
valley-floor rills and breaches 4-6 m pits, and export() writes the heightfield and PCG masks.
The round-3 pure-seed erosion generator that used to live here was deleted (ponytail audit item 6, 2026-11-28); git history has it.
Grid: row 0 = SOUTH, column 0 = WEST; Patch nodes 0..size/cell (1001 x 1001 at 4 m).
Run: Tools/.venv/Scripts/python.exe -m relief.generator [seed ...]   (from Tools/; writes Tools/data/relief_out/grampians/)
"""
import json
import sys
import time
from dataclasses import asdict, replace
from pathlib import Path

import numpy as np
import heapq

from numba import njit
from scipy import ndimage

TOOLS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(TOOLS))
OUT = TOOLS / "data" / "relief_out" / "grampians"


def nodes(r):
    return round(r.size_m / r.cell_m) + 1


# ---- drainage (priority flood, MFD area) ------------------------------------------------------------------------
MFD_P = 1.1               # Freeman 1991 slope exponent for the area split (D8 area combed planes into parallel rills)
DI = np.array([-1, -1, -1, 0, 0, 1, 1, 1])
DJ = np.array([-1, 0, 1, -1, 1, -1, 0, 1])


@njit(cache=True)
def _flood(z, cell):
    """Priority flood (Barnes 2014, epsilon) from the edges. Returns pop order (a valid downstream-first stack), D8 receivers on the
    filled surface (self at an edge outlet) and the distance to each receiver."""
    ny, nx = z.shape
    zf = z.copy()
    done = np.zeros((ny, nx), np.bool_)
    order = np.empty(ny * nx, np.int64)
    heap = [(0.0, np.int64(0))]
    heap.pop()
    for i in range(ny):
        for j in range(nx):
            if i == 0 or j == 0 or i == ny - 1 or j == nx - 1:
                done[i, j] = True
                heapq.heappush(heap, (zf[i, j], np.int64(i * nx + j)))
    n = 0
    while len(heap) > 0:
        hz, c = heapq.heappop(heap)
        order[n] = c
        n += 1
        i, j = c // nx, c % nx
        for k in range(8):
            a, b = i + DI[k], j + DJ[k]
            if 0 <= a < ny and 0 <= b < nx and not done[a, b]:
                done[a, b] = True
                if zf[a, b] <= hz:
                    zf[a, b] = hz + 1e-4
                heapq.heappush(heap, (zf[a, b], np.int64(a * nx + b)))
    rec = np.empty(ny * nx, np.int64)
    dist = np.full(ny * nx, cell)
    for i in range(ny):
        for j in range(nx):
            c = i * nx + j
            rec[c] = c
            if i == 0 or j == 0 or i == ny - 1 or j == nx - 1:
                continue
            best = 0.0
            for k in range(8):
                a, b = i + DI[k], j + DJ[k]
                dd = cell * (1.4142135623730951 if DI[k] != 0 and DJ[k] != 0 else 1.0)
                s = (zf[i, j] - zf[a, b]) / dd
                if s > best:
                    best, rec[c], dist[c] = s, a * nx + b, dd
    return order, rec, dist, zf


@njit(cache=True)
def _area_mfd(order, zf, cell, p):
    """Drainage area by multiple flow directions (Freeman 1991): each cell's area split over all lower neighbours by slope^p.
    Pop order is ascending filled height, so reversed it is upstream first. Edge cells keep theirs (outlets)."""
    ny, nx = zf.shape
    A = np.full(order.size, cell * cell)
    w = np.zeros(8)
    for n in range(order.size - 1, -1, -1):
        c = order[n]
        i, j = c // nx, c % nx
        if i == 0 or j == 0 or i == ny - 1 or j == nx - 1:
            continue
        tot = 0.0
        for k in range(8):
            dd = cell * (1.4142135623730951 if DI[k] != 0 and DJ[k] != 0 else 1.0)
            s = (zf[i, j] - zf[i + DI[k], j + DJ[k]]) / dd
            w[k] = s ** p if s > 0 else 0.0
            tot += w[k]
        if tot > 0:
            for k in range(8):
                if w[k] > 0:
                    A[(i + DI[k]) * nx + j + DJ[k]] += A[c] * w[k] / tot
    return A


# ---- exports -------------------------------------------------------------------------------------------------------------
HMAX_M = 1000.0
from relief.contract import CONTRACT  # noqa: E402  (export contract, audit rank 5)


def slope_deg(z, cell):
    gy, gx = np.gradient(z, cell)
    return np.degrees(np.arctan(np.hypot(gx, gy)))


def masks(z, cell, wet=None):
    """PCG masks on the Patch crop (row 0 = south). splat RGB: R cliff rock > 40 deg, G scree 12-40, B floor < 12 (2 deg soft edges, sum 1).
    flow RGB: R log flow accumulation (MFD), G convex rim just above a > 40 deg face, B wet valley floor (macro.valley; 0 when wet is None)."""
    s = slope_deg(z, cell)
    R = np.clip((s - 38) / 4, 0, 1)
    B = np.clip((14 - s) / 4, 0, 1)
    G = np.clip(1 - R - B, 0, 1)
    order, rec, _, zf = _flood(np.ascontiguousarray(z, dtype=np.float64), cell)
    A = _area_mfd(order, zf, cell, MFD_P).reshape(z.shape)
    fl = np.log(A / cell ** 2) / np.log(A.size)
    convex = -ndimage.laplace(ndimage.gaussian_filter(z, 1.0)) / cell ** 2      # 1/m: positive on convex ground
    near_face = ndimage.maximum_filter(R, size=7)
    rim = np.clip(convex / 0.02, 0, 1) * near_face * (1 - R)
    return np.dstack([R, G, B]), np.dstack([fl, rim, np.zeros_like(fl) if wet is None else wet])


def provenance():
    """Every upper-case scalar or tuple constant of macro, quilt and generator, plus the git commit and a sha256 of the uncommitted diff
    under Tools/: the recipe alone cannot tell two code variants apart (structure audit rank 2: Form 2 try 1 vs try 2)."""
    import hashlib
    import subprocess
    from relief import macro, quilt
    consts = {m.__name__.split(".")[-1]: {k: v for k, v in vars(m).items() if k.isupper() and isinstance(v, (bool, int, float, str, tuple))}
              for m in (macro, quilt, sys.modules[__name__])}

    def git(*a):
        try:
            return subprocess.run(["git", *a], cwd=TOOLS, capture_output=True, check=True).stdout
        except (OSError, subprocess.CalledProcessError):
            return None
    head, diff = git("rev-parse", "HEAD"), git("diff", "HEAD", "--", ".")
    new = git("ls-files", "--others", "--exclude-standard", "--", ".")     # untracked code (run.py, measures.py) counts too (review F3)
    if diff is not None and new:
        for f in sorted(new.decode().split()):
            diff += f.encode() + b"\0" + (TOOLS / f).read_bytes()
    return {"constants": consts, "git": {"commit": head.decode().strip() if head else None,
                                         "diff_sha256": hashlib.sha256(diff).hexdigest() if diff is not None else None,
                                         "dirty": bool(diff)}}


def export(r, z, folder, wet=None):
    """Unreal Mesh Terrain + PCG bundle for one Seed at full cell_m resolution. Images: row 0 = south (y = 0), as the verified Texture Patch spike."""
    from PIL import Image
    folder = Path(folder)
    folder.mkdir(parents=True, exist_ok=True)
    assert 0 <= z.min() and z.max() <= HMAX_M, (z.min(), z.max())
    n = z.shape[0]
    Image.fromarray(np.round(z / HMAX_M * 65535).astype(np.uint16)).save(folder / "heightfield_16bit.png")
    splat, flow = masks(z, r.cell_m, wet)
    Image.fromarray(np.round(splat * 255).astype(np.uint8)).save(folder / "pcg_splat_rgb.png")
    Image.fromarray(np.round(flow * 255).astype(np.uint8)).save(folder / "pcg_flow_and_rims.png")
    meta = {
        "seed": r.seed, "recipe": asdict(r), "samples": n, "cell_m": r.cell_m, "size_m": r.size_m, "hmax_m": HMAX_M,
        "height_min_m": round(float(z.min()), 3), "height_max_m": round(float(z.max()), 3),
        "unreal": {
            "xy_scale_cm_per_sample": r.cell_m * 100,
            "landscape_import_scale_xyz": [r.cell_m * 100, r.cell_m * 100, HMAX_M * 100 / 512],
            "landscape_z_location_cm": HMAX_M * 100 / 2,
            "landscape_note": "Landscape maps 0..65535 over 512 * Zscale / 100 m centred on 32768, so Z offset = hmax / 2",
            "texture_patch_coverage_cm": [n * r.cell_m * 100, n * r.cell_m * 100],
            "texture_patch_encoding_scale_cm": HMAX_M * 100, "texture_patch_zero_in_encoding": 0,
            "texture_patch_note": "coverage = edge to edge (samples x cell), pixel registration, see contract; verified at 201 px only (heightfield-to-meshterrain card)",
        },
        "contract": {**CONTRACT, "cell_m": r.cell_m, "samples": n},
        **provenance(),
    }
    (folder / "heightfield.json").write_text(json.dumps(meta, indent=1) + "\n")
    return folder


def to201(r, z):
    """Patch crop to 201 x 201 at 20 m for check.check_field: every k-th node when 20 / cell_m is a whole number, else linear resample."""
    k = 20.0 / r.cell_m
    if abs(k - round(k)) < 1e-9 and (z.shape[0] - 1) % round(k) == 0:
        return z[::round(k), ::round(k)]
    return ndimage.zoom(z, 201 / z.shape[0], order=1, mode="nearest")  # constant mode would zero the far edge


SEEDS = (42, 101, 202, 303)


RILL_A0_M2 = 2e4     # (5e3 cut 17 % of cells into combed parallel rills) drainage area below which no rill is cut (m^2)
RILL_A1_M2 = 2e5     # area at which the rill reaches full depth (m^2)
RILL_MAX_DEG = 9.0   # rills only on gentle valley-floor ground (author 2026-11-24, Phase 2 Run 1)
RILL_EDGE_CELLS = 3  # rill depth ramps 0 -> full over this many cells inside the floor/9 deg mask
RILL_BAND_CELLS = 5   # form 2a: rills kept within this many cells of the floor's trunk (full to 3 cells, gone by 5); parallel lines go
BREACH_MIN_M = 4.0   # closed pits deeper than this get a least-cost outlet; shallower ones stay (ARCHITECTURE.md guardrail 2)
BREACH_MAX_M = 6.0   # deeper pits are structural basins: left closed, not slotted through ridges (author 2026-11-24, Run 1b)
BREACH_PASSES = 8    # nested pits: a breach can expose a second closed basin behind the first


@njit(cache=True)
def _trunk(A, zf, ok, nx, a0):
    """Main stem (Hack) on MFD area: from the ok cell of largest area, walk upstream to the ok neighbour (higher on the filled surface)
    of largest area while it still drains >= a0. ok = rill-allowed cells (floor, gentle). Returns a bool mask of the stem."""
    ny = A.size // nx
    stem = np.zeros(A.size, np.bool_)
    c, best = -1, 0.0
    for k in range(A.size):
        if ok[k] and A[k] > best:
            c, best = k, A[k]
    while c >= 0 and A[c] >= a0 and not stem[c]:
        stem[c] = True
        i, j = c // nx, c % nx
        nxt, best = -1, 0.0
        for k in range(8):
            a, b = i + DI[k], j + DJ[k]
            if 0 <= a < ny and 0 <= b < nx:
                d = a * nx + b
                if ok[d] and zf[d] > zf[c] and A[d] > best:
                    nxt, best = d, A[d]
        c = nxt
    return stem


def _rills(z, cell, depth_m, floor):
    """Floor trunk rill (form 2a, 2026-11-30): one channel per floor, on the main stem of the rill-allowed ground (floor > 0.5, slope
    < RILL_MAX_DEG). Cutting every MFD line past RILL_A0_M2 gave a comb of parallel NNE rills where the quilt's swales split a 0.3 deg floor.
    Depth depth_m * (0.4 + 0.6 f), f a log ramp over RILL_A0_M2 .. RILL_A1_M2 of MFD area (m^2), kept within RILL_BAND_CELLS of the stem
    and softened by a 1-cell gaussian so the rill is no 1-cell crack. Side and parallel channels fade out. Returns z minus the incision."""
    order, _, _, zf = _flood(z, cell)
    A = _area_mfd(order, zf, cell, MFD_P)
    gy, gx = np.gradient(z, cell)
    off = (np.hypot(gx, gy) >= np.tan(np.radians(RILL_MAX_DEG))) | (floor <= 0.5)
    stem = _trunk(A, zf.ravel(), ~off.ravel(), z.shape[1], RILL_A0_M2).reshape(z.shape)
    A = A.reshape(z.shape)
    f = np.clip(np.log(np.maximum(A, 1.0) / RILL_A0_M2) / np.log(RILL_A1_M2 / RILL_A0_M2), 0.0, 1.0)
    depth = np.where(A < RILL_A0_M2, 0.0, depth_m * (0.4 + 0.6 * f))
    near = ndimage.distance_transform_edt(~stem) if stem.any() else np.full(z.shape, np.inf)
    depth *= np.clip((RILL_BAND_CELLS - near) / 2.0, 0.0, 1.0)
    depth[off] = 0.0
    # mask again after the blur so no rill spills onto >= 9 deg ground (author 2026-11-24, Run 1b); the taper over RILL_EDGE_CELLS inside
    # the mask stops the re-mask leaving a 2-3 m lip where a rill meets the 9 deg line
    taper = np.clip(ndimage.distance_transform_edt(~off) / RILL_EDGE_CELLS, 0.0, 1.0)
    return z - ndimage.gaussian_filter(depth, 1.0) * taper


@njit(cache=True)
def _breach_path(z, start, zb):
    """Dijkstra from cell `start` (a pit bottom at height zb) to the first cell lower than zb or on the edge. Cost of entering a cell is the
    metres it must be cut to zb (plus 1e-3 per step, so ties take the shorter path). Returns the path, start first."""
    ny, nx = z.shape
    cost = np.full(ny * nx, np.inf)
    prev = np.full(ny * nx, -1, np.int64)
    cost[start] = 0.0
    heap = [(0.0, np.int64(start))]
    end = -1
    while len(heap) > 0:
        cc, c = heapq.heappop(heap)
        if cc > cost[c]:
            continue
        i, j = c // nx, c % nx
        if c != start and (z[i, j] < zb or i == 0 or j == 0 or i == ny - 1 or j == nx - 1):
            end = c
            break
        for k in range(8):
            a, b = i + DI[k], j + DJ[k]
            if 0 <= a < ny and 0 <= b < nx:
                n = a * nx + b
                nc = cc + max(z[a, b] - zb, 0.0) + 1e-3
                if nc < cost[n]:
                    cost[n], prev[n] = nc, c
                    heapq.heappush(heap, (nc, n))
    path = []
    c = end
    while c != -1:
        path.append(c)
        c = prev[c]
    return np.array(path[::-1], np.int64)


def _pits(z, cell, min_m=None, max_m=np.inf):
    """Closed depressions (priority-flood depth > 1 cm, 8-connected) with min_m < depth <= max_m: (labels, their label ids, depth of each)."""
    min_m = BREACH_MIN_M if min_m is None else min_m   # read at call time, so a relief.run override reaches it (tooling review F1)
    _, _, _, zf = _flood(np.ascontiguousarray(z, dtype=np.float64), cell)
    dep = zf.reshape(z.shape) - z
    lab, n = ndimage.label(dep > 1e-2, np.ones((3, 3)))
    if n == 0:
        return lab, np.zeros(0, int), np.zeros(0)
    mx = np.asarray(ndimage.maximum(dep, lab, np.arange(1, n + 1)))
    ids = np.flatnonzero((mx > min_m) & (mx <= max_m)) + 1
    return lab, ids, mx[ids - 1]


def _breach(z, cell, min_m=None, max_m=None):
    """Least-cost breaching (Lindsay 2016, simplified, with his depth cap): each closed pit with min_m < depth <= max_m gets an outlet path
    from its lowest cell to lower ground, cut to a near-flat bed at the pit bottom (skipped if that cut would exceed max_m), then widened
    and softened (3-cell max, gaussian sigma 1, flanks clamped 1 cell out) into a ~3-cell gully notch. Only lowers cells; fills nothing; pits of min_m or less, and basins deeper than max_m, are left as they are."""
    min_m = BREACH_MIN_M if min_m is None else min_m   # read at call time (tooling review F1)
    max_m = BREACH_MAX_M if max_m is None else max_m
    z = np.array(z, dtype=np.float64)
    nx = z.shape[1]
    for _ in range(BREACH_PASSES):
        lab, ids, _ = _pits(z, cell, min_m, max_m)
        if ids.size == 0:
            break
        z0 = z.copy()
        for i, j in ndimage.minimum_position(z, lab, ids):
            zb = z[i, j]
            path = _breach_path(z, i * nx + j, zb)
            t = zb - 1e-3 * np.arange(path.size)      # near-flat bed at the pit bottom (Lindsay); the end cell is already below zb
            if (z.flat[path] - t).max() > max_m:     # outlet would cut deeper than the cap: leave this pit closed
                continue
            z.flat[path] = np.minimum(z.flat[path], t)
        cut = z0 - z
        bed = np.where(cut > 0, z, np.inf)
        # widen: a neighbour drops by the softened cut but never below the lowest bed cell next to it, so the flank grows no side pits
        soft = np.maximum(z0 - ndimage.gaussian_filter(ndimage.maximum_filter(cut, 3), 1.0), ndimage.minimum_filter(bed, 3))
        z = np.minimum(z, soft)
    return z


SUMMIT_REPICK_M = (20.0, 60.0)   # form 6: the old detail where the summit moved the macro < 20 m, new detail over 60 m, blended between


def hybrid_parts(r):
    """Hybrid pipeline (author 2026-11-23): relief/macro.py skeleton at the DEM's 10 m, relief/quilt.py real detail, then a cubic resample to
    r.cell_m (401 -> 1001 nodes at 4 m; zoom maps corner to corner, so the spacing is exact), valley-floor rills, then pit breaching.
    Returns (z, parts): parts is macro_parts' dict (dx, thal, valley_floor) zoomed linearly to z's grid, for macro.valley. Patch only, row 0 = south."""
    from relief import macro, quilt
    z10, p10 = macro.macro_parts(replace(r, cell_m=quilt.CELL_M))
    # Layer plan 2026-12-02 (ruling 30): the quilt picks once, locally (quilt.LOCAL_REACH_M), so a form re-picks only the ground it changed;
    # the old-macro pick and the west, dip and hill re-picks that patched it are gone.
    pick = z10
    if r.dip_valleys:
        # Form 3 (ruling 28): the dip slope's detail is picked from the macro without the dip valleys, so the valleys re-pick nothing and the
        # export cut is the macro cut. quilt_try1 picked from the valleys: the west third 10-13 % rougher than f3_m3_try6 (42, 202) and the
        # cut up to 81 m (202). The dial-off macro differs only west of the crest (test_dip_valleys), so this is the real macro elsewhere.
        pick = macro.macro(replace(r, cell_m=quilt.CELL_M, dip_valleys=False))
    src = pick
    if r.summit_crest:
        # Form 6 (ruling 37): the detail is picked from the summit_crest=False macro, as form 3 above, so the summit and plateau re-pick
        # nothing (f6_try5/f6_try9: every bowl, scratch and breach groove in the zone traced to re-picked detail). Cost: the plateau's detail
        # was chosen for the old ground. The dip calm below still reads the dial-on pick (its cut is the dip valleys').
        src = macro.macro(replace(r, cell_m=quilt.CELL_M, dip_valleys=False, summit_crest=False)) if r.dip_valleys else             macro.macro(replace(r, cell_m=quilt.CELL_M, summit_crest=False))
    detail = quilt.quilt(src, r.seed, r.strike_bearing_deg) - src
    if r.summit_crest:
        # f6_try10: the old detail kept the old ground's slope scaling (steep face detail on the new flat plateau: rough, with 8-18 m bowls).
        # Re-scale it by the quilt's own amplitude rule (quilt.AMP_FLOOR..1 by slope), new ground over old; read only, quilt.py untouched.
        amp = lambda zz: quilt.AMP_FLOOR + (1 - quilt.AMP_FLOOR) * np.clip(quilt._maps(zz, r.strike_bearing_deg)[0] / quilt.AMP_FULL_DEG, 0, 1)
        detail = detail * amp(pick) / amp(src)
        # f6_try11: the old detail on ground the summit moved 100-200 m (the N face cut down to fall to the N edge) left 10-14 m bowls on
        #   every Seed. Where the macro moved more than SUMMIT_REPICK_M, blend to detail picked from the new macro (smooth weight: no seam)
        lo, hi = SUMMIT_REPICK_M
        w = ndimage.gaussian_filter(np.clip((np.abs(pick - src) - lo) / (hi - lo), 0, 1), 100.0 / quilt.CELL_M, mode="nearest")
        if w.max() > 0:
            detail = (1 - w) * detail + w * (quilt.quilt(pick, r.seed, r.strike_bearing_deg) - pick)
    if r.dip_valleys:
        # m2 try 3: the final cut (dial-off surface minus this one) eases above the knee so it never passes the top (author 45-70 m; try 2's
        # export reached 75-81 m). Same detail both sides, so the macros give the cut.
        knee, top = macro.DIP_VALLEY_CUT_M
        ex = np.maximum(pick - z10 - knee, 0)
        detail = detail * (1 - macro.DIP_FLOOR_CALM * p10["dip_floor"]) + ex - (top - knee) * np.tanh(ex / (top - knee))   # floor calm
    if r.east_hill:                                   # Form 5 try 2: smooth shoulders on the hill, as the floor calm above
        detail = detail * (1 - macro.HILL_CALM * p10["hill_calm"])
    z10 = z10 + detail
    f = nodes(r) / z10.shape[0]
    z = ndimage.zoom(z10, f, order=3, mode="nearest")   # output nodes(r); corners map to corners
    parts = {k: ndimage.zoom(v, f, order=1, mode="nearest") for k, v in p10.items()}
    return _breach(_rills(z, r.cell_m, r.valley_rill_depth_m, parts["valley_floor"]), r.cell_m), parts


def hybrid(r):
    return hybrid_parts(r)[0]


def main(seeds=SEEDS, r0=None, out=None):
    """Runs the hybrid pipeline (macro + quilt) on each Seed, exports it and validates it."""
    from relief import grampians_check as gc, macro
    r0 = r0 or macro.GrampiansRecipe()
    out = Path(out) if out else OUT
    out.mkdir(parents=True, exist_ok=True)
    fields = {}
    for s in seeds:
        t = time.time()
        r = replace(r0, seed=s)
        z, parts = hybrid_parts(r)
        export(r, z, out / f"seed_{s}", macro.valley(r, z, parts))
        _, ids, _ = _pits(z, r.cell_m, BREACH_MIN_M, BREACH_MAX_M)
        _, idd, dep = _pits(z, r.cell_m, BREACH_MAX_M)
        print(f"seed {s}: closed pits {BREACH_MIN_M}-{BREACH_MAX_M} m after breaching: {ids.size}; deeper basins left closed: {idd.size} "
              f"(max {dep.max() if dep.size else 0:.1f} m)", flush=True)
        fields[s] = z
        print(f"seed {s}: {z.shape[0]}x{z.shape[1]} at {r.cell_m} m, {z.min():.0f}-{z.max():.0f} m, {time.time() - t:.0f} s", flush=True)
    gc.validate(r0, fields, out)
    with open(out / "validation_summary.md", "a") as f:
        f.write("\n**Not held out:** the quilt's stamp library includes C3 (author 2026-11-23), so the distribution terms and score compare "
                "partly against C3's own detail and will read closer than an independent window would.\n")


if __name__ == "__main__":
    main(tuple(int(a) for a in sys.argv[1:]) or SEEDS)
