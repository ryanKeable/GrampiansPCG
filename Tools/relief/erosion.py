"""Erosion pass, research pipeline steps 3 to 5 (valley cutting, slumping, gullies). Card: m03-terrain-modelling-2026-11-11--procgen-relief--erosion.
Input: the generator's padded height (relief.generator.generate, row 0 = SOUTH). Output: same grid, cropped by the caller. Pure numpy and scipy; no Landlab, no GPL code.
Seed is the only randomness (it is spent in the generator); everything here is deterministic and single-threaded.
Step 1, stream power: dz/dt = -K A^m S  (n = 1, Whipple and Tucker 1999), A from multiple-flow-direction routing (Freeman 1991: flow split to all lower
  neighbours in proportion to slope^p; Quinn 1991 is the same idea; ESurf 2019 on why splitting steadies valley spacing). Solved implicitly (Braun and Willett
  2013 idea: receivers first, so any time step is stable): the system is triangular once cells are sorted by height. Pits are filled once per round
  (Barnes 2014 priority flood with a tiny slope so flats drain). K comes from hardness: erodibility = K / hardness, hardness read at the CURRENT ground height.
Step 2, slumping (thermal): material above the talus angle moves to lower neighbours; the angle is steeper for hard rock (Jako and Toth 2011 hardness
  factor; World Machine repose angle about 30 to 40 degrees).
Step 3, gullies: virtual-pipe water model (Mei 2007 via Jako and Toth 2011), slopes seen at 3 cells or coarser (Houdini: smallest feature 3 cells).
Rounds alternate 1 and 2 (Gaea: several short runs keep shape); step 3 runs once at the end.
Edge inflow (author 2026-11-20): water from outside the grid enters at the north and east edges (C3 ring survey, D8 routing on the 10 m DEM). It is
  added as extra drainage area at the entry cells in step 1 and as matching extra rain there in step 3. North: at the strike-valley foot east of the
  crest. East: spread over the edge's lowest cells. South (0.46 km2) left out as negligible. Entry cells are picked once, from the starting ground.
Dial tags: [cite] value or method from a source; [PH] placeholder, no source, NOT fitted to the schema (that is the tune card's job).
Run: Tools/.venv/Scripts/python.exe -m relief.erosion   (from Tools/; writes Tools/data/relief_out/erosion/)
"""
import heapq
import json
import sys
import time
from dataclasses import dataclass, replace
from pathlib import Path

import numpy as np
import scipy.sparse as sp
from scipy import ndimage
from scipy.sparse.linalg import spsolve_triangular

TOOLS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(TOOLS))
from . import legacy_generator as gen  # noqa: E402

CELL = gen.CELL
DIRS = [(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1)]
DIST = np.array([CELL * np.hypot(a, b) for a, b in DIRS])


@dataclass(frozen=True)
class Dials:
    # run shape
    rounds: int = 8                  # [PH] alternate rounds of steps 1 and 2 (Gaea: several short runs); 25/50/75 % pictures are after rounds 2, 4, 6
    # step 1
    duration_yr: float = 10_000.0    # [PH] model years for the whole of step 1; real time is millions of years, so this is a compressed clock, not geology
    substeps: int = 5                # [PH] re-routed implicit steps per round
    k_hard_per_yr: float = 1e-5      # [PH] hard-rock erodibility, 1/yr when m = 0.5 (bedrock-river K spans about 1e-7 to 1e-2: Stock and Montgomery 1999, unverified)
    m_area: float = 0.5              # [cite] Whipple and Tucker 1999: m/n about 0.5 (unverified, paper not opened)
    flow_exp: float = 1.1            # [cite] Freeman 1991 MFD slope exponent
    fill_eps_m: float = 1e-3         # [PH] pit-fill slope so flats drain (Barnes 2014 epsilon fill)
    # step 2
    thermal_iters: int = 20          # [PH] slump passes per round (steps)
    thermal_rate: float = 0.5        # [PH] share of the largest excess moved per pass; below 1 keeps it stable
    talus_soft_deg: float = 32.0     # [cite] World Machine: real talus about 30 to 40 degrees (research doc); soft rock takes the low end
    talus_hard_deg: float = 50.0     # [PH] hard rock holds steeper (Jako and Toth 2011 hardness factor changes the angle; they give no number)
    # step 3
    gully_steps: int = 200           # [PH] pipe-model steps
    gully_dt_s: float = 0.25         # [cite] stable pipe step: dt < sqrt(l / (4 g)) = 0.7 s at l = 20 m (my derivation from the pipe update, unverified)
    gully_rain_m_per_s: float = 0.002  # [PH] rain depth rate
    gully_evap_per_s: float = 0.01   # [PH] evaporation, 1/s
    gully_kc: float = 0.2            # [PH] sediment capacity, metres per (m/s) at slope sine 1 (Mei 2007 form C = Kc sin(a) |v|); set so gullies are metres deep, not fitted
    gully_min_depth_m: float = 0.01  # [PH] water depth floor for velocity, and below which a cell is treated as dry
    gully_vmax_m_per_s: float = 3.0  # [PH] speed cap; the pipe model gives unbounded speed on thin water
    gully_ks: float = 0.05           # [PH] dissolve rate, 1/s (Mei 2007); divided by hardness
    gully_kd: float = 0.05           # [PH] deposit rate, 1/s (Mei 2007)
    gully_min_feature_cells: int = 3  # [cite] Houdini: smallest erodable feature is 3 cells; slopes are read from the ground smoothed to this size
    # edge inflow
    inflow_n_km2: float = 10.29      # [C3] water_entering_C3_km2_by_side N, Tools/data/relief_out/c3_features/ring_numbers.json (D8 on the 10 m DEM). shortcut: C3's number
    inflow_e_km2: float = 13.0       # [C3] same, E.     is for the 4 km window's edge; here it enters at the 1 km margin's outer edge, so the margin's own water is counted twice (rough)
    inflow_n_width_cells: int = 5    # [PH] the north entry is this many cells wide, centred on the lowest cell of the valley foot band
    inflow_e_low_share: float = 0.25  # [PH] the east inflow is spread evenly over this share of the east edge's cells (Patch rows only), the lowest ones
    inflow_n_past_toe_m: float = 500.0  # [PH] the north entry is searched from the crest line to this far past the apron toe
    # floor belt (gap 8 of the C3 trace): the trunk river planes soft ground to its own level across a belt that widens with its catchment
    floor_min_area_m2: float = 1e6   # [PH] rivers draining at least 1 km2 make a floor (the schema's trunk threshold)
    floor_w_coef: float = 0.164      # [C3] belt width = coef x area^exp (m, m2): 970 m of flat floor where 35 km2 leaves C3's south edge (survey)
    floor_w_exp: float = 0.5         # [cite] channel width grows with discharge^0.5 (Leopold and Maddock 1953, unverified, not opened); used for the belt too, my approximation
    floor_plane_max_m: float = 30.0  # [PH] the river planes only soft ground within this height above its level; lower ground in the belt is filled
    # meanders (gap 12): the trunk swings across its floor in a sine path
    meander_len_m: float = 300.0     # [PH] meander wavelength along the river
    meander_sinuosity: float = 1.408  # [C3] trunk sinuosity, C3 median of the schema's trunk_sinuosity row (same measure; was 1.12 from the ring trace); sets the swing: a = len / pi x sqrt(S - 1)
    channel_depth_m: float = 2.0     # [PH] the meander channel is cut this deep into the floor


# ---- pits ----
def fill(z, eps):
    """Priority-flood fill with a slope of eps per cell step (Barnes et al. 2014). Edge cells are the outlets. Returns a new array."""
    n0, n1 = z.shape
    zf = z.ravel().copy()
    seen = np.zeros(zf.size, bool)
    edge = np.zeros(z.shape, bool)
    edge[0] = edge[-1] = True
    edge[:, 0] = edge[:, -1] = True
    start = np.flatnonzero(edge.ravel())
    seen[start] = True
    q = [(zf[i], i) for i in start]
    heapq.heapify(q)
    while q:
        zc, i = heapq.heappop(q)
        r0, c0 = divmod(i, n1)
        for dr, dc in DIRS:
            r1, c1 = r0 + dr, c0 + dc
            if 0 <= r1 < n0 and 0 <= c1 < n1:
                j = r1 * n1 + c1
                if not seen[j]:
                    seen[j] = True
                    if zf[j] <= zc + eps:
                        zf[j] = zc + eps
                    heapq.heappush(q, (zf[j], j))
    return zf.reshape(z.shape)


# ---- step 1: multiple-flow-direction routing and stream power ----
def routing(z, p):
    """Interior cells split their flow to every strictly lower neighbour by slope^p. Returns (donor, receiver, w, L) flat arrays."""
    n0, n1 = z.shape
    idx = np.arange(z.size).reshape(z.shape)
    zi = z[1:-1, 1:-1]
    s = np.stack([np.maximum((zi - z[1 + dr:n0 - 1 + dr, 1 + dc:n1 - 1 + dc]) / DIST[k], 0.0) for k, (dr, dc) in enumerate(DIRS)])
    wt = s ** p
    tot = wt.sum(0)
    w = wt / np.where(tot > 0, tot, 1.0)
    don, rec, ww, ll = [], [], [], []
    for k, (dr, dc) in enumerate(DIRS):
        m = w[k] > 0
        don.append(idx[1:-1, 1:-1][m])
        rec.append(idx[1 + dr:n0 - 1 + dr, 1 + dc:n1 - 1 + dc][m])
        ww.append(w[k][m])
        ll.append(np.full(m.sum(), DIST[k]))
    return np.concatenate(don), np.concatenate(rec), np.concatenate(ww), np.concatenate(ll)


def drainage_area(z, don, rec, w, src=None):
    """A (m2) per cell: its own cell, plus src (outside catchment entering there, m2), plus the share each higher neighbour sends it.
    Triangular solve, highest cell first."""
    n = z.size
    rank = np.empty(n, int)
    rank[np.argsort(-z.ravel(), kind="stable")] = np.arange(n)
    M = sp.csr_matrix((-w, (rank[rec], rank[don])), shape=(n, n)) + sp.identity(n, format="csr")
    b = np.empty(n)
    b[rank] = CELL * CELL + (0.0 if src is None else src.ravel())   # in rank order, as M
    a = spsolve_triangular(M, b, lower=True)
    return a[rank].reshape(z.shape)


def stream_step(z, k_map, dt, d, src=None):
    """One implicit stream-power step of dt years (n = 1). k_map: erodibility per cell (1/yr). src: edge inflow (m2 per cell, see inflow).
    Edge cells stay put. Returns (new z, area)."""
    don, rec, w, L = routing(z, d.flow_exp)
    area = drainage_area(z, don, rec, w, src)
    n = z.size
    c = dt * (k_map.ravel()[don] * area.ravel()[don] ** d.m_area) * w / L      # c_ij of the implicit update
    rank = np.empty(n, int)
    rank[np.argsort(z.ravel(), kind="stable")] = np.arange(n)                     # lowest first, so receivers come first
    cs = np.bincount(don, weights=c, minlength=n)
    M = sp.csr_matrix((-c, (rank[don], rank[rec])), shape=(n, n)) + sp.csr_matrix((1 + cs[np.argsort(rank)], (np.arange(n), np.arange(n))), shape=(n, n))
    x = spsolve_triangular(M, z.ravel()[np.argsort(rank)], lower=True)
    return x[rank].reshape(z.shape), area


def inflow(r, z, d):
    """Outside catchment (m2) entering each cell of the padded grid, row 0 = south. Entry cells sit one in from the edge (edge cells are outlets).
    North: inflow_n_width_cells centred on the lowest cell between the crest line and inflow_n_past_toe_m past the apron toe (the strike-valley foot).
    East: the lowest inflow_e_low_share of the east column's Patch rows, evenly."""
    src = np.zeros_like(z)
    n0, n1 = z.shape
    k = round(r.margin_m / CELL)
    jn = n0 - 2
    Z = gen.zones(r, np.array([(jn - k) * CELL - 2000.0]))
    c = round(float(Z["cl"][0]) / CELL) + k
    lo, hi = np.clip([c, c + round(float(Z["wc"][0] + Z["wa"][0] + d.inflow_n_past_toe_m) / CELL) + 1], 1, n1 - 1)
    i0 = min(lo + int(np.argmin(z[jn, lo:hi])), n1 - 3 - d.inflow_n_width_cells // 2)   # the margin's north row has a wider face; keep the band inside the grid, clear of the east entry column
    cols = np.unique(np.clip(np.arange(i0 - d.inflow_n_width_cells // 2, i0 + d.inflow_n_width_cells // 2 + 1), 1, n1 - 2))
    src[jn, cols] += d.inflow_n_km2 * 1e6 / cols.size
    rows = k + np.argsort(z[k:k + gen.CORE, n1 - 2], kind="stable")[:max(1, round(d.inflow_e_low_share * gen.CORE))]  # C3's number crosses its own east edge: Patch rows only
    src[rows, n1 - 2] += d.inflow_e_km2 * 1e6 / rows.size
    return src


# ---- step 2: slumping ----
def thermal(z, talus_tan, iters, rate):
    """Move material above each cell's talus (tan of angle, per cell) to its lower neighbours, share by excess. Volume is kept except at the edge
    ring, which is frozen. Returns a new array."""
    z = z.copy()
    n0, n1 = z.shape
    for _ in range(iters):
        zi = z[1:-1, 1:-1]
        ex = np.stack([np.maximum(zi - z[1 + dr:n0 - 1 + dr, 1 + dc:n1 - 1 + dc] - talus_tan[1:-1, 1:-1] * DIST[k], 0.0) for k, (dr, dc) in enumerate(DIRS)])
        tot = ex.sum(0)
        move = rate * 0.5 * ex.max(0)
        out = ex * (move / np.where(tot > 0, tot, 1.0))
        new = z.copy()
        new[1:-1, 1:-1] -= out.sum(0)
        for k, (dr, dc) in enumerate(DIRS):
            new[1 + dr:n0 - 1 + dr, 1 + dc:n1 - 1 + dc] += out[k]
        new[0], new[-1], new[:, 0], new[:, -1] = z[0], z[-1], z[:, 0], z[:, -1]
        z = new
    return z


def talus_tan(h, soft_ratio, d):
    """Per-cell tan(talus angle): soft rock (hardness = soft_ratio) at talus_soft_deg, hard (1.0) at talus_hard_deg, linear between."""
    f = np.clip((h - soft_ratio) / (1.0 - soft_ratio), 0.0, 1.0)
    return np.tan(np.radians(d.talus_soft_deg)) + f * (np.tan(np.radians(d.talus_hard_deg)) - np.tan(np.radians(d.talus_soft_deg)))


# ---- step 3: virtual-pipe gullies ----
def _shift(a, dr, dc):
    """a at the neighbour (dr, dc), edge value repeated."""
    p = np.pad(a, 1, mode="edge")
    return p[1 + dr:1 + dr + a.shape[0], 1 + dc:1 + dc + a.shape[1]]


def gully(z, hardness_fn, d, g=9.81, src=None):
    """Mei 2007 pipe model: water d, four outflow pipes, velocity, capacity C = Kc sin(a) |v|, dissolve above and deposit below it, sediment carried
    along the flow (semi-Lagrangian). Edge cells drain. Slopes are read from z smoothed to gully_min_feature_cells. src (m2 per cell): edge inflow,
    which gets the rain that falls on its outside catchment. Returns (new z, max lowering m)."""
    z = z.copy()
    z0 = z.copy()
    dt, l = d.gully_dt_s, CELL
    w = np.zeros_like(z)
    s = np.zeros_like(z)
    f = np.zeros((4, *z.shape))   # outflow to W, E, S, N neighbours (column -1, +1, row -1, +1)
    nb = [(0, -1), (0, 1), (-1, 0), (1, 0)]
    sig = d.gully_min_feature_cells / 2.355
    yy, xx = np.mgrid[0:z.shape[0], 0:z.shape[1]].astype(float)
    ks = d.gully_ks / hardness_fn(z)
    rain = d.gully_rain_m_per_s * dt * (1.0 if src is None else 1.0 + src / (l * l))
    for it in range(d.gully_steps):
        if it % 20 == 0:
            ks = d.gully_ks / hardness_fn(z)
        w += rain
        zs = ndimage.gaussian_filter(z, sig, mode="nearest")
        head = zs + w
        for k, (dr, dc) in enumerate(nb):
            f[k] = np.maximum(0.0, f[k] + dt * g * l * (head - _shift(head, dr, dc)))   # pipe area l*l, so f in m3/s
        out = f.sum(0)
        scale = np.minimum(1.0, w * l * l / np.maximum(out * dt, 1e-12))
        f *= scale
        # inflow from the neighbour at (dr, dc) is that neighbour's pipe pointing back at us
        back = [1, 0, 3, 2]
        inflow = sum(_shift(f[back[k]], dr, dc) for k, (dr, dc) in enumerate(nb))
        w = np.maximum(w + dt * (inflow - f.sum(0)) / (l * l), 0.0)
        w[0] = w[-1] = 0.0
        w[:, 0] = w[:, -1] = 0.0
        wm = np.maximum(w, d.gully_min_depth_m)
        u = (_shift(f[1], 0, -1) - f[0] + f[1] - _shift(f[0], 0, 1)) / (2 * l * wm)     # east velocity from W and E pipes
        v = (_shift(f[3], -1, 0) - f[2] + f[3] - _shift(f[2], 1, 0)) / (2 * l * wm)     # north velocity from S and N pipes
        gz, gx = np.gradient(zs, l)
        sina = np.hypot(gx, gz) / np.sqrt(1 + gx ** 2 + gz ** 2)
        speed = np.minimum(np.hypot(u, v), d.gully_vmax_m_per_s)
        cap = d.gully_kc * sina * speed * np.minimum(w / d.gully_min_depth_m, 1.0)   # no capacity on near-dry cells
        dz = np.where(cap > s, -dt * ks * (cap - s), dt * d.gully_kd * (s - cap))  # negative = erode
        dz[0] = dz[-1] = 0.0
        dz[:, 0] = dz[:, -1] = 0.0
        z += dz
        s = s - dz
        s = ndimage.map_coordinates(s, [yy - v * dt / l, xx - u * dt / l], order=1, mode="nearest")
        w *= 1 - d.gully_evap_per_s * dt
    return z, float((z0 - z).max())


# ---- floor belt and meanders ----
def floor_belt(r, z, area, d):
    """Gap 8: each cell takes the nearest river cell (draining at least floor_min_area_m2); inside half the belt width of it
    (floor_w_coef x area^floor_w_exp), soft ground up to floor_plane_max_m above the river is planed to the river's level and lower ground is filled.
    Hard rock is left. Returns (new z, belt mask)."""
    river = area >= d.floor_min_area_m2
    river[0] = river[-1] = river[:, 0] = river[:, -1] = False
    if not river.any():
        return z, np.zeros(z.shape, bool)
    dist, (ii, jj) = ndimage.distance_transform_edt(~river, return_indices=True)
    level = z[ii, jj]
    belt = (dist * CELL <= 0.5 * d.floor_w_coef * area[ii, jj] ** d.floor_w_exp) & (gen.hardness(r, z) < 1.0) & (z - level < d.floor_plane_max_m)
    belt[0] = belt[-1] = belt[:, 0] = belt[:, -1] = False
    return np.where(belt, level, z), belt


def trunk_path(z, src):
    """Main river from the north entry (largest edge inflow in the top rows) downhill to the grid edge, steepest descent on the filled ground.
    Returns (rows, cols)."""
    zf = fill(z, 1e-3)
    j, i = np.unravel_index(np.argmax(np.where(np.arange(z.shape[0])[:, None] >= z.shape[0] - 3, src, -1)), z.shape)
    path = [(j, i)]
    seen = {(j, i)}
    while 0 < j < z.shape[0] - 1 and 0 < i < z.shape[1] - 1:
        cand = [(zf[j + a, i + b] - zf[j, i]) / np.hypot(a, b) for a, b in DIRS]
        a, b = DIRS[int(np.argmin(cand))]
        j, i = j + a, i + b
        if (j, i) in seen:
            break
        seen.add((j, i)); path.append((j, i))
    p = np.array(path)
    return p[:, 0], p[:, 1]


def meander(r, z, src, belt, d):
    """Gap 12: cut a sine-shaped channel along the trunk inside its floor. Swing a = meander_len_m / pi x sqrt(sinuosity - 1) (small-swing
    sine curve), capped at the floor's half-width; phase from the Seed's own stream. Returns the new z."""
    jj, ii = trunk_path(z, src)
    if jj.size < 10:
        return z
    py, px = (ndimage.gaussian_filter1d(a.astype(float), 5, mode="nearest") * CELL for a in (jj, ii))
    s = np.concatenate([[0], np.cumsum(np.hypot(np.diff(px), np.diff(py)))])
    ty, tx = np.gradient(py), np.gradient(px)
    nrm = np.hypot(tx, ty) + 1e-9
    half = np.array([ndimage.distance_transform_edt(belt)[j, i] for j, i in zip(jj, ii)]) * CELL
    a = np.minimum(d.meander_len_m / np.pi * np.sqrt(d.meander_sinuosity - 1), np.maximum(half - CELL, 0))
    off = a * np.sin(2 * np.pi * s / d.meander_len_m + np.random.default_rng((r.seed, 11)).uniform(0, 2 * np.pi))
    t = np.linspace(0, s[-1], int(s[-1] / 5) + 1)                     # sample the path every 5 m
    cy = np.interp(t, s, py + off * tx / nrm) / CELL
    cx = np.interp(t, s, px - off * ty / nrm) / CELL
    lvl = np.interp(t, s, z[jj, ii])
    cj, ci = np.clip(np.round(cy).astype(int), 0, z.shape[0] - 1), np.clip(np.round(cx).astype(int), 0, z.shape[1] - 1)
    z = z.copy()
    np.minimum.at(z, (cj, ci), lvl - d.channel_depth_m)
    return z


# ---- the pass ----
def run(r, d=None, steps="all", z=None, frames=None):
    """Erode the generator's padded height. steps: 'stream' (step 1 only) or 'all'. frames: dict, filled with {0.25, 0.5, 0.75, 1.0} and, for 'all',
    'before gullies': copies of z.
    Returns (z, info). Same Recipe and Dials, same array."""
    d = d or Dials()
    z = gen.generate(r) if z is None else z.copy()
    src = inflow(r, z, d)
    info = {"fill_volume_m3": 0.0, "inflow_km2": float(src.sum() / 1e6)}
    dt = d.duration_yr / d.rounds / d.substeps
    for rd in range(d.rounds):
        zf = fill(z, d.fill_eps_m)
        info["fill_volume_m3"] += float((zf - z).sum() * CELL * CELL)
        z = zf
        for _ in range(d.substeps):
            k_map = d.k_hard_per_yr / gen.hardness(r, z)           # soft rock: K / soft_ratio, faster
            z, area = stream_step(z, k_map, dt, d, src)
        if steps == "all":
            z = thermal(z, talus_tan(gen.hardness(r, z), r.soft_ratio, d), d.thermal_iters, d.thermal_rate)
            z, belt = floor_belt(r, z, area, d)
        if frames is not None and (rd + 1) * 4 % d.rounds == 0 and rd + 1 < d.rounds:
            frames[(rd + 1) * 4 // d.rounds / 4] = z.copy()
    info["area_max_m2"] = float(area.max())
    if steps == "all":
        z = fill(z, d.fill_eps_m)
        if frames is not None:
            frames["before gullies"] = z.copy()
        z, info["gully_max_lowering_m"] = gully(z, lambda zz: gen.hardness(r, zz), d, src=src)
        z = meander(r, z, src, belt, d)
        info["floor_belt_share"] = float(belt.mean())
    if frames is not None:
        frames[1.0] = z.copy()
    return z, info


# ---- run, pictures, tables ----
SEEDS = gen.SEEDS


def sheet_progress(frames, z0, c3, folder, label):
    """Picture: C3 beside the Patch at 25, 50, 75 and 100 % of the run (same scale, sun and grey stretch), and an E-W section of start, end and C3.
    All arrays are Patch crops, row 0 = south."""
    import matplotlib.pyplot as plt
    from ridges import pictures as pic
    fig, ax = plt.subplots(3, 2, figsize=(4.8, 6.6), gridspec_kw=dict(height_ratios=[1, 1, 0.8]))
    fig.subplots_adjust(left=0.1, right=0.97, bottom=0.06, top=0.93, wspace=0.3, hspace=0.5)
    fig.suptitle(f"Erosion pass beside C3, same scale, sun and grey stretch ({label})", fontsize=7, x=0.02, ha="left")
    pic.shade(ax[0, 0], c3, "C3 (real DEM, 20 m)")
    for a, f in zip((ax[0, 1], ax[1, 0], ax[1, 1]), (0.25, 0.5, 0.75)):
        pic.shade(a, frames[f], f"Patch at {int(f * 100)} % of the run")
    fig.delaxes(ax[2, 0]); fig.delaxes(ax[2, 1])
    a = fig.add_axes([0.1, 0.06, 0.4, 0.2]); pic.shade(a, frames[1.0], "Patch at 100 % (after gullies)")
    b = fig.add_axes([0.6, 0.08, 0.37, 0.17]); pic.section(b, [z0, frames[1.0], c3], ["before", "after", "C3"], "E-W section")
    return pic._save(fig, folder, "1_progress")


def _table(res_by_name):
    names = list(res_by_name)
    first = res_by_name[names[0]]
    lines = ["| row | C3 range | " + " | ".join(names) + " |", "|---|---|" + "---|" * len(names)]
    for row, r0 in first.items():
        rng = "none" if r0["lo"] is None else f"{r0['lo']:.4g} to {r0['hi']:.4g}"
        lines.append(f"| {row} | {rng} | " + " | ".join(f"{res_by_name[n][row]['value']:.4g} {'ok' if res_by_name[n][row]['pass'] else 'FAIL'}" for n in names) + " |")
    lines.append("| rows passing | | " + " | ".join(f"{sum(v['pass'] for v in res_by_name[n].values())} of {len(first)}" for n in names) + " |")
    return "\n".join(lines)


def main():
    """Per Seed: before erosion, step 1 alone, full pass. Writes Tools/data/relief_out/erosion/: pictures and table for Seed 42, a 16-bit PNG and json
    per Seed (full pass), table.md and table.json. Run time is printed per run."""
    import ridges.c3ref as c3ref
    from relief import schema
    out = TOOLS / "data" / "relief_out" / "erosion"
    out.mkdir(parents=True, exist_ok=True)
    d = Dials()
    tables, flat = {}, {}
    for s in SEEDS:
        r = gen.Recipe(seed=s)
        z0 = gen.generate(r)
        t = time.time(); z1, i1 = run(r, d, "stream", z=z0); t1 = time.time() - t
        frames = {}
        t = time.time(); z2, i2 = run(r, d, "all", z=z0, frames=frames); t2 = time.time() - t
        print(f"Seed {s}: step 1 alone {t1:.1f} s, full pass {t2:.1f} s, {i2}")
        res = {"before": schema.check(np.flipud(gen.crop(r, z0))), "step 1 alone": schema.check(np.flipud(gen.crop(r, z1))), "full pass": schema.check(np.flipud(gen.crop(r, z2)))}
        tables[s] = _table(res)
        flat[str(s)] = {n: {k: {"value": float(v["value"]), "pass": bool(v["pass"])} for k, v in rs.items()} for n, rs in res.items()}
        flat[str(s)]["seconds"] = {"step1": round(t1, 1), "full": round(t2, 1)}
        gen.write_png(gen.crop(r, z2), out / f"seed_{s}", r)
        np.save(out / f"seed_{s}" / "z_eroded.npy", gen.crop(r, z2).astype(np.float32))
        if s == 42:
            c3 = np.flipud(c3ref.load_c3())
            sheet_progress({k: gen.crop(r, v) for k, v in frames.items()}, gen.crop(r, z0), c3, out, f"Seed {s}")
            for k, v in frames.items():
                gen.write_png(gen.crop(r, v), out / f"seed_42_frame_{int(k * 100)}", r)
    (out / "table.md").write_text("\n\n".join(f"## Seed {s}\n\n{t}" for s, t in tables.items()) + "\n", encoding="utf-8")
    (out / "table.json").write_text(json.dumps(flat, indent=1), encoding="utf-8")
    print(tables[42])
    for s in SEEDS[1:]:
        print(f"Seed {s}:", {n: sum(v["pass"] for v in flat[str(s)][n].values()) for n in ("before", "step 1 alone", "full pass")}, "rows passing")


if __name__ == "__main__":
    main()
