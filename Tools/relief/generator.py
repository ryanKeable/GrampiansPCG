"""main() now runs the hybrid pipeline: relief/macro.py (smooth skeleton) + relief/quilt.py (real Vicmap detail), author 2026-11-23.
The rest of this module is the round-3 pure-seed erosion generator, kept for its exports, masks and tests.

Pure-seed Grampians (Gariwerd) generator for the 4 x 4 km Patch, with Unreal Mesh Terrain + PCG exports (author 2026-11-23).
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
    macro_warp_m: float = 175.0          # author 2026-11-23: halved so the strike stays near 6-10 deg NNE on every Seed
    macro_warp_len_m: float = 1800.0
    outlier_remnant_strength: float = 0.5  # fold/dome field, as a share of the relief: bends the cycles and isolates cap remnants (0 = straight bands)
    east_upland_rise_m: float = 90.0     # gentle rise east of the main scarp toe [author: C3's 360-460 m eastern shoulder]
    east_upland_len_m: float = 1500.0    # ... reached over this distance (smoothstep: about 3.4 deg mean, 5 deg steepest)
    # Lobes and benches along the main cuesta
    ridge_pinch_strength: float = 0.35   # saddles lower the main cuesta by up to this share of its relief (0 = an even wall)
    lobe_spacing_m: float = 1000.0       # along-strike distance between saddles; each saddle sits on a cross-strike fracture
    bench_step_strength: float = 0.5     # 0 smooth dip slope, 1 fully stepped: flat sandstone treads under hard-capped risers (upper slope most)
    # Strata ledges and fracture joints
    strata_ledge_strength: float = 0.75  # hard/soft contrast: soft rock hardness = 1 - this (Silverband, cover, joints); also the ledge contrast in hard beds
    joint_spacing_m: float = 500.0       # joint lines this far apart, in both sets (across and along strike) [C3 spurs 460-580 m]
    joint_depth_m: float = 35.0          # broad joint zones start this much lower on rock, so erosion finds them [C3 saddles ~30 m]
    fissure_depth_m: float = 8.0         # narrow V fissure cut along each joint line, on rock
    fissure_sharpness: float = 3.0       # 1 = as wide as the joint zone; higher = narrower, sharper V
    spur_frequency: float = 4.0          # hard ledges per bed cycle: secondary cuesta steps, spur lines and bench count down the dip slope
    # Micro rock detail and erosion
    bedrock_detail_m: float = 60.0       # ridged-noise peak-to-valley on bare rock; also scales the post-erosion facets and roughness
    debris_smooth_share: float = 0.02    # detail kept on soft low ground (author 2026-11-23: no noise veins on the floor)
    hydraulic_erosion_iters: int = 40
    thermal_talus_iters: int = 120
    talus_angle_deg: float = 32.0        # repose angle of soft rock and scree (World Machine 30-40 deg)
    deposition_lobe_strength: float = 1.0  # sediment transport: higher = lower carrying capacity = more deposits (fans, lobes); 0.01 ~ detachment only
    debris_slump_iters: int = 24         # deposited sediment creeps downhill above SLUMP_DEG into lobes (sediment only, mass kept)


# Internal constants, decided and logged (author may overrule): not dials.
MARGIN_M = 400.0          # eroded margin, cropped off
CAP_SHARE = 0.40          # cap (cliff) thickness as a share of the cycle's relief [C3 cliff-share median 0.40]
DIP_SLOPE_SHARE = 0.65    # dip slope width as a share of ridge_spacing_m [C3: about 1500 of 2300 m]; it cuts across beds, so dip_deg sets the strata only
REMNANT_LEN_M = 1200.0    # along-strike size of the pieces secondary cuestas break into (outlier_remnant_strength)
CYCLE_LO, CYCLE_HI = 0.15, 0.45  # Seed-drawn strength of cycles other than the main one (author 2026-11-23: low remnants, not a second wall)
SADDLE_POWER = 4.0        # saddle profile sin^2(pi b / lobe_spacing)^this: narrow saddles, broad bastions
BENCH_RISER = 0.3         # share of each bench step taken by its riser (the rest is the flat tread)
FACET_SPACING_M = 40.0    # Voronoi rock facet size (post-erosion, steep ground only)
FACET_SHARE = 0.15        # block relief (crack floor to block top) as a share of bedrock_detail_m (60 -> 9 m)
ROUGH_SHARE = 0.12        # fBm roughness (80 m down to 20 m, 3 octaves) as a share of bedrock_detail_m
ROCK_SLOPE_DEG = (25.0, 40.0)  # blocks and roughness ramp in over this slope range: faces only, none on dip slope, floor or fans
SLUMP_DEG = 16.0          # deposits creep while steeper than this (debris/slurry lobes stop on gentler ground)
DEP_STEP_M = 0.5          # deposit at most this much above the filled surface per iteration (keeps explicit transport stable)
MAIN_ACROSS = (0.3, 0.5)  # the main crest's across-strike place, as a share of the Patch width, drawn by the Seed (a range, not a pin)
MIN_RELIEF_SHARE = 0.35   # the plunging crest keeps at least this share of the centre relief (ridge does not fade out south)
FLOOR_PLUNGE_SHARE = 0.125  # the floor falls south at this share of the strata plunge [C3: 15 against 120 m/km]
JOINT_STRETCH = 4.0       # joint lines run this many times longer than their spacing direction: straighter fractures (2 gave curving worm tracks)
JOINT_LATTICE = 1.36      # noise lattice / line spacing (legacy: 680 m lattice gave about 500 m lines)
JOINT_CUT = 0.8           # ridged value where a joint starts (1 = its centre line)
BASE_CUT_M = 6.0          # streams cut at most this far under the valley floor: the floor is base level (alluvium), not badlands
HARD_TALUS_DEG = 78.0     # hard cap holds near vertical
K_HARD = 1.6e-3           # stream power K*dt per iteration on hard rock (m^0 units with m = 0.5); soft is (1/hardness)^K_EXP faster
K_EXP = 2.45              # 0.25 hardness -> 30x erodibility (fresh-start brief: hard/soft ratio about 30)
M_AREA = 0.5              # Whipple and Tucker 1999 m/n
A_CRIT_M2 = 1.0e3         # channel head: stream power only above this upslope area (author 2026-11-23: gullies high on the flanks; M&D 1988 range 1e3-1e5)
MFD_P = 1.1               # Freeman 1991 slope exponent for the area split (D8 area combed planes into parallel rills)
THERMAL_RATE = 0.25
ROUNDS = 4                # alternate hydraulic and thermal rounds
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
    lobe, saddle = lobes(r, a, b)
    jl, fis = joints(r, a, b, saddle)
    S = dict(remnant=remnant, x=x, y=y, xw=xw, yw=yw, a=a, b=b, crest=crest, floor=floor, relief=relief, h=h, h0=h0, P=P, capT=capT, amp=amp,
             joint=jl, fissure=fis, lobe=lobe, d=d)
    # East upland: a gentle smoothstep rise east of the main scarp's toe (distance measured in the cycle frame, so it follows the warp)
    k, w = _cycle(r, S)
    east = -(k * r.ridge_spacing_m + w) - lobe * relief / np.tan(np.radians(r.scarp_steepness_deg))
    S["floor"] = floor + r.east_upland_rise_m * _smoothstep(np.clip(east / r.east_upland_len_m, 0, 1))
    return S


def _smoothstep(u):
    return u * u * (3 - 2 * u)


def lobes(r, a, b):
    """Along-strike envelope of the main cuesta: 1 on bastions, 1 - ridge_pinch_strength at the deepest saddle. Saddles are lines of constant
    (warped) along-strike position, so they run across strike like the fractures they sit on; each saddle's depth varies. Seed stream (seed, 7)."""
    rng = np.random.default_rng((r.seed, 7))
    L = r.lobe_spacing_m
    bb = b + 0.3 * L * _smooth_field(rng, a, b, 2 * L) + rng.uniform(0, L)
    saddle = np.sin(np.pi * bb / L) ** (2 * SADDLE_POWER)
    depth = np.clip(0.7 + 0.3 * _smooth_field(rng, a, b, 3 * L, 2.0), 0.3, 1.0)
    return 1 - r.ridge_pinch_strength * saddle * depth, saddle


def joints(r, a, b, saddle):
    """Two orthogonal fracture sets from the zero lines of Perlin noise (one ridged octave each): lines across strike about joint_spacing_m
    apart along it (seed, 4) and lines along strike (seed, 8). joint: 0..1 broad zone (hardness and joint_depth_m), the lobe saddles included.
    fissure: the same lines' sharp centre (zone ** fissure_sharpness), cut fissure_depth_m deep."""
    zone = lambda d: np.clip((d - JOINT_CUT) / (1 - JOINT_CUT), 0, 1)  # noqa: E731
    across = zone(noise.ridged(np.random.default_rng((r.seed, 4)), a / JOINT_STRETCH, b, JOINT_LATTICE * r.joint_spacing_m, 1))
    along = zone(noise.ridged(np.random.default_rng((r.seed, 8)), a, b / JOINT_STRETCH, JOINT_LATTICE * r.joint_spacing_m, 1))
    lines = np.maximum(across, along)
    return np.maximum(lines, saddle), lines ** r.fissure_sharpness


def _cycle(r, S):
    """Bed cycle k of each cell and its distance w (m) west of cycle k's crest."""
    q = (S["h"] - S["h0"]) / S["P"]
    k = np.floor(q).astype(int)
    return k, (q - k) * r.ridge_spacing_m


def benches(r, t):
    """Step the dip-slope coordinate t (1 at the crest) into spur_frequency flat treads, each under a riser (the hard cap of the bench below
    the crest); bench_step_strength blends from smooth to stepped, weighted to the upper slope."""
    n = max(r.spur_frequency, 1.0)
    u = t * n
    i = np.floor(u)
    ts = (i + _smoothstep(np.clip((u - i - (1 - BENCH_RISER)) / BENCH_RISER, 0, 1))) / n
    return t + r.bench_step_strength * _smoothstep(t) * (ts - t)


def profile(r, S):
    """Pre-erosion height from the strata: per cycle a dip slope west of its crest and the next cycle's scarp east of that one's crest.
    The main cycle's height and width follow the lobe envelope; its dip slope is benched."""
    k, w = _cycle(r, S)
    amp = S["amp"]
    ak = amp[np.clip(k + 8, 0, 16)] * np.where(k == 0, S["lobe"], S["remnant"])
    ak1 = amp[np.clip(k + 9, 0, 16)] * np.where(k + 1 == 0, S["lobe"], S["remnant"])
    rel = S["relief"]
    wd = np.maximum(ak * DIP_SLOPE_SHARE * r.ridge_spacing_m, 4 * r.cell_m)
    dip = ak * benches(r, np.clip(1 - w / wd, 0, 1)) ** r.dip_slope_power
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
def _transport(z, sed, iters, cell, kh, kexp, m, kt, base, href, zref, cosd, h0, P, capT, soft_, spur_n, joint, edges):
    """Stream power with sediment kept (erosion-deposition, after Davy and Lague 2009): cells are visited upstream first; each carries the
    sediment arriving from above (m^3), erodes rock (or its own deposits, which are soft) only while the load is under the carrying capacity
    kt * A^m * S * cell^2, and drops the excess where the slope flattens, filling depressions first. The load is passed on by MFD weights.
    Returns the volume that left through the grid edge (mass balance: sum dz * cell^2 = -outflow)."""
    ny, nx = z.shape
    zz = z.reshape(-1)
    ss = sed.reshape(-1)
    jj = joint.reshape(-1)
    hr = href.reshape(-1)
    zr = zref.reshape(-1)
    bb = base.reshape(-1)
    c2 = cell * cell
    qs = np.zeros(zz.size)
    w = np.zeros(8)
    out = 0.0
    for _ in range(iters):
        order, rec, dist, zf = _flood(z, cell)
        A = _area_mfd(order, zf, cell, MFD_P)
        zfl = zf.reshape(-1)
        qs[:] = 0.0
        for n in range(order.size - 1, -1, -1):
            c = order[n]
            i, j = c // nx, c % nx
            if i == 0 or j == 0 or i == ny - 1 or j == nx - 1:
                out += qs[c]
                continue
            r_ = rec[c]
            S_ = max((zfl[c] - zfl[r_]) / dist[c], 0.0)
            cap = kt * A[c] ** m * S_ * c2
            q = qs[c]
            if q > cap:                                                        # deposit the excess: pits fill first, then DEP_STEP_M a step
                dh = min((q - cap) / c2, max(zfl[c] - zz[c], 0.0) + DEP_STEP_M)
                zz[c] += dh
                ss[c] += dh
                q -= dh * c2
            elif A[c] >= A_CRIT_M2:
                hd = soft_ if ss[c] > 0.1 else _hard(hr[c] + (zz[c] - zr[c]) * cosd, h0, P, capT, soft_, spur_n, jj[c], edges)
                e = kh * max(hd, soft_) ** (-kexp) * A[c] ** m * S_
                e = min(e, (cap - q) / c2, 0.5 * max(zz[c] - zfl[r_], 0.0), max(zz[c] - bb[c], 0.0))
                zz[c] -= e
                ss[c] = max(ss[c] - e, 0.0)
                q += e * c2
            tot = 0.0
            for k in range(8):
                dd = cell * (1.4142135623730951 if DI[k] != 0 and DJ[k] != 0 else 1.0)
                s = (zfl[c] - zfl[(i + DI[k]) * nx + j + DJ[k]]) / dd
                w[k] = s ** MFD_P if s > 0 else 0.0
                tot += w[k]
            if tot > 0:
                for k in range(8):
                    if w[k] > 0:
                        qs[(i + DI[k]) * nx + j + DJ[k]] += q * w[k] / tot
            else:
                qs[r_] += q
    return out


@njit(cache=True)
def _slump(z, sed, iters, cell, tan_thr, rate):
    """Deposits (sed > 0) creep to lower neighbours while steeper than tan_thr, moving at most their own thickness: material stops where the
    ground flattens, so it piles into lobes. Rock never moves here; mass is kept."""
    ny, nx = z.shape
    dz = np.zeros_like(z)
    for _ in range(iters):
        dz[:] = 0.0
        for i in range(1, ny - 1):
            for j in range(1, nx - 1):
                if sed[i, j] <= 0.0:
                    continue
                tot, mx = 0.0, 0.0
                for k in range(8):
                    dd = cell * (1.4142135623730951 if DI[k] != 0 and DJ[k] != 0 else 1.0)
                    e = z[i, j] - z[i + DI[k], j + DJ[k]] - tan_thr * dd
                    if e > 0:
                        tot += e
                        mx = max(mx, e)
                if tot > 0:
                    move = min(rate * mx * 0.5, sed[i, j])
                    dz[i, j] -= move
                    for k in range(8):
                        dd = cell * (1.4142135623730951 if DI[k] != 0 and DJ[k] != 0 else 1.0)
                        e = z[i, j] - z[i + DI[k], j + DJ[k]] - tan_thr * dd
                        if e > 0:
                            dz[i + DI[k], j + DJ[k]] += move * e / tot
        z += dz
        sed += dz
        for i in range(ny):
            for j in range(nx):
                sed[i, j] = max(sed[i, j], 0.0)
    return z


@njit(cache=True)
def _thermal(z, sed, iters, cell, tan_soft, tan_hard, rate, href, zref, cosd, h0, P, capT, soft_, spur_n, joint, edges):
    ny, nx = z.shape
    dz = np.zeros_like(z)
    for _ in range(iters):
        dz[:] = 0.0
        for i in range(1, ny - 1):
            for j in range(1, nx - 1):
                hd = soft_ if sed[i, j] > 0.1 else _hard(href[i, j] + (z[i, j] - zref[i, j]) * cosd, h0, P, capT, soft_, spur_n, joint[i, j], edges)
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
    """Alternating rounds of sediment transport, debris slump and thermal talus; all re-read hardness at the current height, deposits are soft.
    Leaves S['sed'] (deposit thickness, m) and S['outflow_m3'] (sediment that left the padded grid)."""
    z = np.ascontiguousarray(z, dtype=np.float64).copy()
    sed = np.zeros_like(z)
    ha = _hargs(r, S)
    kt = K_HARD * soft(r) ** (-K_EXP) / max(r.deposition_lobe_strength, 1e-3)   # capacity = soft-rock erosion rate / lobe strength
    split = lambda n, k: n * (k + 1) // ROUNDS - n * k // ROUNDS  # noqa: E731
    out = 0.0
    for k in range(ROUNDS):
        if split(r.hydraulic_erosion_iters, k):
            out += _transport(z, sed, split(r.hydraulic_erosion_iters, k), r.cell_m, K_HARD, K_EXP, M_AREA, kt, S["floor"] - BASE_CUT_M, *ha)
        if split(r.debris_slump_iters, k):
            z = _slump(z, sed, split(r.debris_slump_iters, k), r.cell_m, np.tan(np.radians(SLUMP_DEG)), THERMAL_RATE)
        if split(r.thermal_talus_iters, k):
            z = _thermal(z, sed, split(r.thermal_talus_iters, k), r.cell_m, np.tan(np.radians(r.talus_angle_deg)), np.tan(np.radians(HARD_TALUS_DEG)),
                         THERMAL_RATE, *ha)
    S["sed"], S["outflow_m3"] = sed, out
    return z


def rock_texture(r, z):
    """Post-erosion crags on steep faces only (ROCK_SLOPE_DEG ramp): Worley blocks (F2 - F1 of jittered points: flat-topped blocks with V
    cracks along the cell edges, continuous, so no steps) plus 3-octave fBm from 80 m. Seed stream (seed, 9). Floor, fans and dip slope get none."""
    from scipy.spatial import cKDTree
    rng = np.random.default_rng((r.seed, 9))
    x, y = grid(r)
    sp = FACET_SPACING_M
    t = np.arange(x.min() - sp, x.max() + 2 * sp, sp)
    px, py = np.meshgrid(t, t)
    pts = np.c_[px.ravel(), py.ravel()] + rng.uniform(-0.45, 0.45, (px.size, 2)) * sp
    dd, _ = cKDTree(pts).query(np.c_[x.ravel(), y.ravel()], k=2)
    block = _smoothstep(np.clip((dd[:, 1] - dd[:, 0]) / (0.3 * sp), 0, 1)).reshape(x.shape) - 0.5
    g = noise._gradients(rng)
    fbm = sum(0.5 ** o * noise.perlin(x * 2 ** o / 80.0, y * 2 ** o / 80.0, g) for o in range(3)) / 1.75
    lo, hi = ROCK_SLOPE_DEG
    wgt = np.clip((slope_deg(z, r.cell_m) - lo) / (hi - lo), 0, 1)
    return wgt * r.bedrock_detail_m * (FACET_SHARE * block + ROUGH_SHARE * fbm)


# ---- whole pipeline ------------------------------------------------------------------------------------------------------
def generate(r, stages=None):
    """Padded height (m, row 0 = south). Same Recipe, same array. stages (dict) gets 'structure', 'detail' (pre-erosion) and the S dict."""
    S = structure(r)
    z = profile(r, S)
    if stages is not None:
        stages["structure"] = z.copy()
    rock = np.clip((z - S["floor"]) / np.maximum(0.25 * S["relief"], 1.0), 0, 1)
    z = z - (r.joint_depth_m * S["joint"] + r.fissure_depth_m * S["fissure"]) * rock
    octv = max(1, int(np.log2(480.0 / (3 * r.cell_m))) + 1)                 # 480 m down to about 3 cells
    det = noise.ridged(np.random.default_rng((r.seed, 5)), S["xw"], S["yw"], 480.0, octv)
    hd = hardness(r, S, z)
    wgt = r.debris_smooth_share + (1 - r.debris_smooth_share) * rock * np.clip((hd - soft(r)) / (1 - soft(r)), 0, 1)
    z = z + 0.5 * r.bedrock_detail_m * det * wgt
    if stages is not None:
        stages["detail"] = z.copy()
        stages["S"] = S
    z = erode(r, S, z)
    if stages is not None:
        stages["eroded"] = z.copy()
    return z + rock_texture(r, z)


# ---- exports -------------------------------------------------------------------------------------------------------------
HMAX_M = 1000.0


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
                  "pcg_flow_and_rims.png": "R log MFD flow accumulation / log(cell count), G convex rim within 3 samples of a > 40 deg face, B wet valley floor: near the central thalweg and under 15 m above it (seasonal wetland flora)"},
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
BREACH_MIN_M = 4.0   # closed pits deeper than this get a least-cost outlet; shallower ones stay (ARCHITECTURE.md guardrail 2)
BREACH_MAX_M = 6.0   # deeper pits are structural basins: left closed, not slotted through ridges (author 2026-11-24, Run 1b)
BREACH_PASSES = 8    # nested pits: a breach can expose a second closed basin behind the first


def _rills(z, cell, depth_m, floor):
    """Flow rills: incision depth_m * (0.4 + 0.6 f), f a log ramp 0 -> 1 over RILL_A0_M2 .. RILL_A1_M2 of MFD drainage area (m^2), softened
    by a 1-cell gaussian so no rill is a 1-cell crack, then kept only where floor > 0.5 (valley floor, macro_parts) and slope < RILL_MAX_DEG.
    Returns z minus the incision."""
    order, _, _, zf = _flood(z, cell)
    A = _area_mfd(order, zf, cell, MFD_P).reshape(z.shape)
    f = np.clip(np.log(np.maximum(A, 1.0) / RILL_A0_M2) / np.log(RILL_A1_M2 / RILL_A0_M2), 0.0, 1.0)
    depth = np.where(A < RILL_A0_M2, 0.0, depth_m * (0.4 + 0.6 * f))
    gy, gx = np.gradient(z, cell)
    off = (np.hypot(gx, gy) >= np.tan(np.radians(RILL_MAX_DEG))) | (floor <= 0.5)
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


def hybrid_parts(r):
    """Hybrid pipeline (author 2026-11-23): relief/macro.py skeleton at the DEM's 10 m, relief/quilt.py real detail, then a cubic resample to
    r.cell_m (401 -> 1001 nodes at 4 m; zoom maps corner to corner, so the spacing is exact), valley-floor rills, then pit breaching.
    Returns (z, parts): parts is macro_parts' dict (dx, thal, valley_floor) zoomed linearly to z's grid, for macro.valley. Patch only, row 0 = south."""
    from relief import macro, quilt
    z10, p10 = macro.macro_parts(replace(r, cell_m=quilt.CELL_M))
    z10 = quilt.quilt(z10, r.seed, r.strike_bearing_deg)
    f = nodes(r) / z10.shape[0]
    z = ndimage.zoom(z10, f, order=3, mode="nearest")   # output nodes(r); corners map to corners
    parts = {k: ndimage.zoom(v, f, order=1, mode="nearest") for k, v in p10.items()}
    return _breach(_rills(z, r.cell_m, r.valley_rill_depth_m, parts["valley_floor"]), r.cell_m), parts


def hybrid(r):
    return hybrid_parts(r)[0]


def main(seeds=SEEDS, r0=None, out=None):
    """Runs the hybrid pipeline (macro + quilt). generate() above is the round-3 erosion generator, kept for its tests and history."""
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
