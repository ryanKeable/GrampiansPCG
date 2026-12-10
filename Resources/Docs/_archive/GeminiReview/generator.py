"""Pure-seed Grampians (Gariwerd) generator for the 4 x 4 km Patch, with Unreal Mesh Terrain + PCG exports (author 2026-11-23).
Replaces the coordinate-pinned generator (fixes 7-14, C3_PRESET, *_pins, knolls), kept read-only as relief/legacy_generator.py.

How the shape is made (no (x, y) is written anywhere; positions come from the Seed and the strata):
1. Macro warp first: (x, y) is domain-warped (3 octaves) before anything is evaluated, so strata, cliffs, spurs and bays all bend together.
2. Strata: the warped point is turned into the strike frame and read in the Tools/forces section (forces.lookup: hard Red Man Bluff, soft
   Silverband, hard Mount Difficult) after a structural uplift: the south plunge plus a low dome/fold field. That gives every cell a
   stratigraphic height h. Inside the hard formations beds repeat every ridge_spacing_m across strike (one cuesta per cycle); each cycle has a
   hard cap at its top. The cycle whose cap sits on the Mount Difficult base (over soft Silverband) is the main cuesta; others get a Seed-drawn
   strength, 0 in soft rock. The fold field bends the cycles, so caps also outcrop as isolated remnants (outliers) where it dips.
3. Cuesta profile per cycle: a dip slope falling west from the crest over DIP_SLOPE_SHARE of the spacing (shaped by dip_slope_power) and a scarp at
   scarp_steepness_deg falling east. Crisp crest: no smoothing over the lip.
4. Joints (two sets, across and along strike) lower and soften the rock; ridged bedrock detail on rock, debris_smooth_share of it on soft low ground.
5. Erosion (Numba): implicit stream power (Braun and Willett 2013 idea, D8 on a priority-flood filled surface, Barnes 2014) with erodibility from
   hardness(), and thermal talus whose angle comes from hardness() at each cell's CURRENT height: soft Silverband and joints fall to
   talus_angle_deg, hard caps hold. Rounds alternate the two.
Grid: row 0 = SOUTH, column 0 = WEST; Patch nodes 0..size/cell (1001 x 1001 at 4 m); a MARGIN_M margin is eroded and cropped off.
Internal constants (decided, logged, not dials): see the block under the Recipe. hardness re-reads the strata at any height (erosion uses it).
Run: Tools/.venv/Scripts/python.exe -m relief.generator [seed ...]   (from Tools/; writes Tools/data/relief_out/grampians/)
"""
import json
import sys
import time
from dataclasses import asdict, dataclass, replace
from pathlib import Path

import numpy as np
import heapq

from numba import njit
from scipy import ndimage

TOOLS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(TOOLS))
from forces.model import CENTRE, EDGES, Dials, lookup  # noqa: E402  the strata (Cameron 2013 thicknesses, placeholders)

from . import noise  # noqa: E402

OUT = TOOLS / "data" / "relief_out" / "grampians"


@dataclass(frozen=True)
class GrampiansRecipe:
    # Grid and Seed
    seed: int = 42
    size_m: float = 4000.0
    cell_m: float = 4.0                  # 4 m = 1001 x 1001 nodes; 2 m = 2001 x 2001 (about 4x slower)
    # Regional strike and cuesta asymmetry
    strike_bearing_deg: float = 7.8      # strike, deg east of north [C3 line fit]
    dip_deg: float = 25.0                # bed dip to the west; sets the dip slope and how wide each unit outcrops
    ridge_spacing_m: float = 2300.0      # across-strike distance between cuesta crests (one bed cycle) [C3, rough: crest to east upland]
    dip_slope_power: float = 1.3         # dip slope (1 - t)^p: 1 straight, >1 steepest under the crest, <1 broad rounded top
    scarp_steepness_deg: float = 40.0    # pre-erosion scarp; the hard cap keeps it, the soft rock under it relaxes to talus_angle_deg
    # Macro uplift and outlier remnants
    crest_elevation_m: float = 650.0     # main crest at the Patch centre [C3]
    floor_elevation_m: float = 340.0     # valley floor at the Patch centre [C3]
    south_plunge_m_per_km: float = 120.0  # strata and crest fall to the south [C3 ridges log]
    macro_warp_m: float = 350.0
    macro_warp_len_m: float = 1400.0
    outlier_remnant_strength: float = 0.5  # fold/dome field, as a share of the relief: bends the cycles and isolates cap remnants (0 = straight bands)
    # Strata ledges and fracture joints
    strata_ledge_strength: float = 0.75  # hard/soft contrast: soft rock hardness = 1 - this (Silverband, cover, joints); also the ledge contrast in hard beds
    joint_spacing_m: float = 500.0       # across-strike joint lines this far apart along strike [C3 spurs 460-580 m]
    joint_depth_m: float = 35.0          # joints start this much lower on rock, so erosion finds them [C3 saddles ~30 m]
    spur_frequency: float = 4.0          # hard ledges per bed cycle: secondary cuesta steps / spur lines down the dip slope
    # Micro rock detail and erosion
    bedrock_detail_m: float = 60.0       # ridged-noise peak-to-valley on bare rock
    debris_smooth_share: float = 0.2     # detail kept on soft low ground (debris buries roughness)
    hydraulic_erosion_iters: int = 40
    thermal_talus_iters: int = 120
    talus_angle_deg: float = 32.0        # repose angle of soft rock and scree (World Machine 30-40 deg)


# Internal constants, decided and logged (author may overrule): not dials.
MARGIN_M = 400.0          # eroded margin, cropped off
CAP_SHARE = 0.40          # cap (cliff) thickness as a share of the cycle's relief [C3 cliff-share median 0.40]
DIP_SLOPE_SHARE = 0.65    # dip slope width as a share of ridge_spacing_m [C3: about 1500 of 2300 m]; it cuts across beds, so dip_deg sets the strata only
REMNANT_LEN_M = 1200.0    # along-strike size of the pieces secondary cuestas break into (outlier_remnant_strength)
CYCLE_LO, CYCLE_HI = 0.3, 0.85   # Seed-drawn strength of cycles other than the main one (share of its relief)
MAIN_ACROSS = (0.3, 0.5)  # the main crest's across-strike place, as a share of the Patch width, drawn by the Seed (a range, not a pin)
MIN_RELIEF_SHARE = 0.35   # the plunging crest keeps at least this share of the centre relief (ridge does not fade out south)
FLOOR_PLUNGE_SHARE = 0.125  # the floor falls south at this share of the strata plunge [C3: 15 against 120 m/km]
JOINT_STRETCH = 2.0       # joint lines run this many times longer across strike than along it (legacy weak zones, C3 valley spread)
JOINT_LATTICE = 1.36      # noise lattice / line spacing (legacy: 680 m lattice gave about 500 m lines)
JOINT_CUT = 0.8           # ridged value where a joint starts (1 = its centre line)
BASE_CUT_M = 6.0          # streams cut at most this far under the valley floor: the floor is base level (alluvium), not badlands
HARD_TALUS_DEG = 78.0     # hard cap holds near vertical
K_HARD = 1.6e-3           # stream power K*dt per iteration on hard rock (m^0 units with m = 0.5); soft is (1/hardness)^K_EXP faster
K_EXP = 2.45              # 0.25 hardness -> 30x erodibility (fresh-start brief: hard/soft ratio about 30)
M_AREA = 0.5              # Whipple and Tucker 1999 m/n
A_CRIT_M2 = 2.0e4         # channel head: stream power only above this upslope area; planes stay to thermal (Montgomery and Dietrich 1988 range 1e3-1e5)
MFD_P = 1.1               # Freeman 1991 slope exponent for the area split (D8 area combed planes into parallel rills)
THERMAL_RATE = 0.25
ROUNDS = 4                # alternate hydraulic and thermal rounds
DATUM = (CENTRE[0], CENTRE[1])
PERLIN_STD = 0.305


def soft(r):
    return 1.0 - r.strata_ledge_strength


def nodes(r):
    return round(r.size_m / r.cell_m) + 1


def margin(r):
    return round(MARGIN_M / r.cell_m)


def crop(r, z):
    m, n = margin(r), nodes(r)
    return z[m:m + n, m:m + n]


def grid(r):
    """x, y (m from the Patch's SW corner) over the padded grid, row 0 = south."""
    t = (np.arange(nodes(r) + 2 * margin(r)) - margin(r)) * r.cell_m
    return np.meshgrid(t, t)


def _smooth_field(rng, a, b, wavelength_m, stretch=1.0):
    """Low-frequency Perlin (2 octaves), about unit std, stretched along strike (b)."""
    g = noise._gradients(rng)
    n = noise.perlin(a / wavelength_m, b / (wavelength_m * stretch), g) + 0.5 * noise.perlin(2 * a / wavelength_m + 17.3, 2 * b / (wavelength_m * stretch) + 5.1, g)
    return n / (PERLIN_STD * np.hypot(1, 0.5))


def structure(r):
    """Everything the strata and the profile need, per cell of the padded grid. Seed streams: (seed, 1) warp, (seed, 2) fold field,
    (seed, 3) main crest place and cycle strengths, (seed, 4, k) joints, (seed, 5) detail, (seed, 6) remnant breaks."""
    x, y = grid(r)
    c = r.size_m / 2
    xw, yw = noise.warp(np.random.default_rng((r.seed, 1)), x, y, r.macro_warp_m, r.macro_warp_len_m, octaves=3)
    th = np.radians(r.strike_bearing_deg)
    a = (xw - c) * np.cos(th) - (yw - c) * np.sin(th)            # across strike, east +
    b = (xw - c) * np.sin(th) + (yw - c) * np.cos(th)            # along strike, north +
    relief0 = r.crest_elevation_m - r.floor_elevation_m
    d = np.radians(r.dip_deg)
    crest = r.crest_elevation_m + r.south_plunge_m_per_km * b / 1000          # structural crest height (strata reference level)
    floor = r.floor_elevation_m + FLOOR_PLUNGE_SHARE * r.south_plunge_m_per_km * b / 1000
    relief = np.maximum(crest - floor, 0.0)
    lo = MIN_RELIEF_SHARE * relief0
    relief = np.where(relief > 2 * lo, relief, lo + relief ** 2 / (4 * lo))   # soft floor at lo (smooth, slope 0 to 1)
    fold = r.outlier_remnant_strength * relief0 * _smooth_field(np.random.default_rng((r.seed, 2)), a, b, 2.0 * r.macro_warp_len_m, 2.0)
    uplift = r.south_plunge_m_per_km * b / 1000 + fold
    rng = np.random.default_rng((r.seed, 3))
    a_main = (rng.uniform(*MAIN_ACROSS) - 0.5) * r.size_m
    P = r.ridge_spacing_m * np.sin(d)                                         # strat thickness of one cycle
    capT = CAP_SHARE * relief0 * np.cos(d)                                    # strat thickness of the cap
    h0 = EDGES[2] + capT                                                      # main crest: top of the cap on the Mount Difficult base
    # forces.lookup is a rotation about CENTRE: put the main crest's section x where h = h0 at the crest height (no fold)
    xoff = CENTRE[0] - a_main + (CENTRE[1] - h0 + (r.crest_elevation_m - CENTRE[1]) * np.cos(d)) / np.sin(d)
    _, h = lookup(Dials(dip_deg=r.dip_deg, n_thrusts=0), a + xoff, crest - uplift)   # strat height at the crest reference level
    kk = np.arange(-8, 9)
    hc = h0 + kk * P - 0.5 * capT
    hard_cap = ((hc >= EDGES[0]) & (hc < EDGES[1])) | ((hc >= EDGES[2]) & (hc < EDGES[3]))
    amp = np.where(hard_cap, rng.uniform(CYCLE_LO, CYCLE_HI, kk.size), 0.0)
    amp[8] = 1.0                                                              # k = 0, the main cuesta
    seg = np.clip(0.5 + 1.5 * _smooth_field(np.random.default_rng((r.seed, 6)), a, b, REMNANT_LEN_M, 0.5), 0, 1)
    remnant = 1 - min(r.outlier_remnant_strength, 1.0) * (1 - seg)       # secondary cuestas break into remnants along strike
    jl = joints(r, a, b)
    return dict(remnant=remnant, x=x, y=y, xw=xw, yw=yw, a=a, b=b, crest=crest, floor=floor, relief=relief, h=h, h0=h0, P=P, capT=capT, amp=amp, joint=jl, d=d)


def joints(r, a, b):
    """0..1 joint lines: the zero lines of Perlin noise (one ridged octave), stretched JOINT_STRETCH x across strike, so lines run roughly
    across strike about joint_spacing_m apart along it, wander, end and branch (as the legacy weak zones). Seed stream (seed, 4)."""
    d = noise.ridged(np.random.default_rng((r.seed, 4)), a / JOINT_STRETCH, b, JOINT_LATTICE * r.joint_spacing_m, 1)
    return np.clip((d - JOINT_CUT) / (1 - JOINT_CUT), 0, 1)


def profile(r, S):
    """Pre-erosion height from the strata: per cycle a dip slope west of its crest and the next cycle's scarp east of that one's crest."""
    q = (S["h"] - S["h0"]) / S["P"]
    k = np.floor(q).astype(int)
    w = (q - k) * r.ridge_spacing_m                                           # m west of cycle k's crest
    amp = S["amp"]
    ak = amp[np.clip(k + 8, 0, 16)] * np.where(k == 0, 1.0, S["remnant"])
    ak1 = amp[np.clip(k + 9, 0, 16)] * np.where(k + 1 == 0, 1.0, S["remnant"])
    rel = S["relief"]
    wd = np.maximum(ak * DIP_SLOPE_SHARE * r.ridge_spacing_m, 4 * r.cell_m)
    dip = ak * np.clip(1 - w / wd, 0, 1) ** r.dip_slope_power
    wsc = np.maximum(ak1 * rel / np.tan(np.radians(r.scarp_steepness_deg)), r.cell_m)
    scarp = ak1 * np.clip(1 - (r.ridge_spacing_m - w) / wsc, 0, 1)
    return S["floor"] + rel * np.maximum(dip, scarp)


# ---- hardness (Numba: erosion calls it at the current ground height) ---------------------------------------------------
@njit(cache=True)
def _hard(hs, h0, P, capT, soft_, spur_n, joint, edges):
    if hs < edges[0] or hs >= edges[3] or (hs >= edges[1] and hs < edges[2]):
        v = soft_                                                             # Silverband, or cover outside the stack
    else:
        q = (hs - h0) / P
        ph = q - np.floor(q)                                                  # 0 at a crest (cap top), cap is the top capT of the cycle
        if ph >= 1.0 - capT / P:
            v = 1.0
        else:
            mid = 0.5 * (1.0 + soft_)
            v = mid + (1.0 - mid) * (0.5 + 0.5 * np.cos(2 * np.pi * spur_n * ph)) ** 4   # spur_n hard ledges per cycle
    return v * (1.0 - (1.0 - soft_) * joint)                                 # a joint takes hard rock down to soft


@njit(cache=True)
def _hard_grid(z, href, zref, cosd, h0, P, capT, soft_, spur_n, joint, edges):
    out = np.empty_like(z)
    for i in range(z.shape[0]):
        for j in range(z.shape[1]):
            out[i, j] = _hard(href[i, j] + (z[i, j] - zref[i, j]) * cosd, h0, P, capT, soft_, spur_n, joint[i, j], edges)
    return out


def _hargs(r, S):
    return (S["h"], S["crest"], np.cos(S["d"]), S["h0"], S["P"], S["capT"], soft(r), r.spur_frequency, S["joint"], EDGES.astype(np.float64))


def hardness(r, S, z):
    """Hardness per cell (1 hard cap, 1 - strata_ledge_strength soft) of the rock AT height z (padded grid). Call again as z lowers."""
    return _hard_grid(np.ascontiguousarray(z, dtype=np.float64), *_hargs(r, S))


# ---- erosion -------------------------------------------------------------------------------------------------------------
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


@njit(cache=True)
def _area(order, rec, cell):
    A = np.full(order.size, cell * cell)
    for n in range(order.size - 1, -1, -1):
        c = order[n]
        if rec[c] != c:
            A[rec[c]] += A[c]
    return A


@njit(cache=True)
def _stream_power(z, iters, cell, kh, kexp, m, base, href, zref, cosd, h0, P, capT, soft_, spur_n, joint, edges):
    ny, nx = z.shape
    zz = z.reshape(-1)
    jj = joint.reshape(-1)
    hr = href.reshape(-1)
    zr = zref.reshape(-1)
    bb = base.reshape(-1)
    for _ in range(iters):
        order, rec, dist, zf = _flood(z, cell)
        A = _area_mfd(order, zf, cell, MFD_P)
        for n in range(order.size):
            c = order[n]
            r_ = rec[c]
            if r_ == c or zz[c] <= zz[r_] or A[c] < A_CRIT_M2:
                continue
            hd = _hard(hr[c] + (zz[c] - zr[c]) * cosd, h0, P, capT, soft_, spur_n, jj[c], edges)
            F = kh * max(hd, soft_) ** (-kexp) * A[c] ** m / dist[c]
            zz[c] = max((zz[c] + F * zz[r_]) / (1.0 + F), min(zz[c], bb[c]))
    return z


@njit(cache=True)
def _thermal(z, iters, cell, tan_soft, tan_hard, rate, href, zref, cosd, h0, P, capT, soft_, spur_n, joint, edges):
    ny, nx = z.shape
    dz = np.zeros_like(z)
    for _ in range(iters):
        dz[:] = 0.0
        for i in range(1, ny - 1):
            for j in range(1, nx - 1):
                hd = _hard(href[i, j] + (z[i, j] - zref[i, j]) * cosd, h0, P, capT, soft_, spur_n, joint[i, j], edges)
                f = (hd - soft_) / (1.0 - soft_)
                thr = tan_soft + (tan_hard - tan_soft) * max(f, 0.0) ** 2
                tot, mx = 0.0, 0.0
                for k in range(8):
                    dd = cell * (1.4142135623730951 if DI[k] != 0 and DJ[k] != 0 else 1.0)
                    e = z[i, j] - z[i + DI[k], j + DJ[k]] - thr * dd
                    if e > 0:
                        tot += e
                        mx = max(mx, e)
                if tot > 0:
                    move = rate * mx * 0.5
                    dz[i, j] -= move
                    for k in range(8):
                        dd = cell * (1.4142135623730951 if DI[k] != 0 and DJ[k] != 0 else 1.0)
                        e = z[i, j] - z[i + DI[k], j + DJ[k]] - thr * dd
                        if e > 0:
                            dz[i + DI[k], j + DJ[k]] += move * e / tot
        z += dz
    return z


def erode(r, S, z):
    """Alternating rounds of stream power and thermal talus; both re-read hardness at the current height."""
    z = np.ascontiguousarray(z, dtype=np.float64).copy()
    ha = _hargs(r, S)
    for k in range(ROUNDS):
        hi = r.hydraulic_erosion_iters * (k + 1) // ROUNDS - r.hydraulic_erosion_iters * k // ROUNDS
        ti = r.thermal_talus_iters * (k + 1) // ROUNDS - r.thermal_talus_iters * k // ROUNDS
        if hi:
            z = _stream_power(z, hi, r.cell_m, K_HARD, K_EXP, M_AREA, S["floor"] - BASE_CUT_M, *ha)
        if ti:
            z = _thermal(z, ti, r.cell_m, np.tan(np.radians(r.talus_angle_deg)), np.tan(np.radians(HARD_TALUS_DEG)), THERMAL_RATE, *ha)
    return z


# ---- whole pipeline ------------------------------------------------------------------------------------------------------
def generate(r, stages=None):
    """Padded height (m, row 0 = south). Same Recipe, same array. stages (dict) gets 'structure', 'detail' (pre-erosion) and the S dict."""
    S = structure(r)
    z = profile(r, S)
    if stages is not None:
        stages["structure"] = z.copy()
    rock = np.clip((z - S["floor"]) / np.maximum(0.25 * S["relief"], 1.0), 0, 1)
    z = z - r.joint_depth_m * S["joint"] * rock
    octv = max(1, int(np.log2(480.0 / (3 * r.cell_m))) + 1)                 # 480 m down to about 3 cells
    det = noise.ridged(np.random.default_rng((r.seed, 5)), S["xw"], S["yw"], 480.0, octv)
    hd = hardness(r, S, z)
    wgt = r.debris_smooth_share + (1 - r.debris_smooth_share) * rock * np.clip((hd - soft(r)) / (1 - soft(r)), 0, 1)
    z = z + 0.5 * r.bedrock_detail_m * det * wgt
    if stages is not None:
        stages["detail"] = z.copy()
        stages["S"] = S
    return erode(r, S, z)


# ---- exports -------------------------------------------------------------------------------------------------------------
HMAX_M = 1000.0


def slope_deg(z, cell):
    gy, gx = np.gradient(z, cell)
    return np.degrees(np.arctan(np.hypot(gx, gy)))


def masks(z, cell):
    """PCG masks on the Patch crop (row 0 = south). splat RGB: R cliff rock > 40 deg, G scree 12-40, B floor < 12 (2 deg soft edges, sum 1).
    flow RG: R log flow accumulation (MFD), G convex rim just above a > 40 deg face."""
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
    return np.dstack([R, G, B]), np.dstack([fl, rim, np.zeros_like(fl)])


def export(r, z, folder):
    """Unreal Mesh Terrain + PCG bundle for one Seed at full cell_m resolution. Images: row 0 = south (y = 0), as the verified Texture Patch spike."""
    from PIL import Image
    folder = Path(folder)
    folder.mkdir(parents=True, exist_ok=True)
    assert 0 <= z.min() and z.max() <= HMAX_M, (z.min(), z.max())
    n = z.shape[0]
    Image.fromarray(np.round(z / HMAX_M * 65535).astype(np.uint16)).save(folder / "heightfield_16bit.png")
    splat, flow = masks(z, r.cell_m)
    Image.fromarray(np.round(splat * 255).astype(np.uint8)).save(folder / "pcg_splat_rgb.png")
    Image.fromarray(np.round(flow * 255).astype(np.uint8)).save(folder / "pcg_flow_and_rims.png")
    meta = {
        "seed": r.seed, "recipe": asdict(r), "samples": n, "cell_m": r.cell_m, "size_m": r.size_m, "hmax_m": HMAX_M,
        "png_value": "round(h / hmax_m * 65535), h in metres above the Patch datum", "row0": "south (y = 0); column 0 = west",
        "height_min_m": round(float(z.min()), 3), "height_max_m": round(float(z.max()), 3),
        "unreal": {
            "xy_scale_cm_per_sample": r.cell_m * 100,
            "landscape_import_scale_xyz": [r.cell_m * 100, r.cell_m * 100, HMAX_M * 100 / 512],
            "landscape_z_location_cm": HMAX_M * 100 / 2,
            "landscape_note": "Landscape maps 0..65535 over 512 * Zscale / 100 m centred on 32768, so Z offset = hmax / 2",
            "texture_patch_coverage_cm": [n * r.cell_m * 100, n * r.cell_m * 100],
            "texture_patch_encoding_scale_cm": HMAX_M * 100, "texture_patch_zero_in_encoding": 0,
            "texture_patch_note": "coverage = edge to edge (samples x cell), measured at 201 px only (heightfield-to-meshterrain card); unverified at this size",
        },
        "masks": {"pcg_splat_rgb.png": "R slope > 40 deg (cliff rock), G 12-40 deg (scree/talus), B < 12 deg (floor/plateau), 2 deg ramps, sum 1",
                  "pcg_flow_and_rims.png": "R log MFD flow accumulation / log(cell count), G convex rim within 3 samples of a > 40 deg face"},
    }
    (folder / "heightfield.json").write_text(json.dumps(meta, indent=1) + "\n")
    return folder


def to201(r, z):
    """Patch crop to 201 x 201 at 20 m for check.check_field: every k-th node when 20 / cell_m is a whole number, else linear resample."""
    k = 20.0 / r.cell_m
    if abs(k - round(k)) < 1e-9 and (z.shape[0] - 1) % round(k) == 0:
        return z[::round(k), ::round(k)]
    return ndimage.zoom(z, 201 / z.shape[0], order=1)


SEEDS = (42, 101, 202, 303)


def main(seeds=SEEDS, r0=GrampiansRecipe()):
    from relief import grampians_check as gc
    OUT.mkdir(parents=True, exist_ok=True)
    fields = {}
    for s in seeds:
        t = time.time()
        r = replace(r0, seed=s)
        z = crop(r, generate(r))
        export(r, z, OUT / f"seed_{s}")
        fields[s] = z
        print(f"seed {s}: {z.shape[0]}x{z.shape[1]} at {r.cell_m} m, {z.min():.0f}-{z.max():.0f} m, {time.time() - t:.0f} s", flush=True)
    gc.validate(r0, fields, OUT)


if __name__ == "__main__":
    main(tuple(int(a) for a in sys.argv[1:]) or SEEDS)
