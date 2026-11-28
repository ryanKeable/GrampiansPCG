"""Smooth macro skeleton of the Grampians Patch (author 2026-11-23, hybrid pivot): wavelengths over about 250 m only, from GrampiansRecipe dials.
Never reads a DEM. No micro-noise, joint grids, rock facets or erosion: everything under about 250 m comes from relief/quilt.py.

Shape (taken from the round-3 relief/generator.py structure, detail stripped):
1. (x, y) is domain-warped first, so strata, crest, lobes and outliers bend together.
2. Strata from Tools/forces (forces.lookup) after a south plunge and a low fold field give each cell a stratigraphic height; beds repeat every
   ridge_spacing_m across strike, one cuesta per cycle. The main cycle sits on the Mount Difficult base; other hard cycles are Seed-drawn low
   remnants (CYCLE_LO..CYCLE_HI) broken along strike by outlier_remnant_strength.
3. Per cycle: dip slope falling west (dip_slope_power) and a scarp falling east: a crisp upper cliff (scarp_steepness_deg), a bench tread
   (bench_*), a gentler talus riser (scarp_lower_deg). The main crest follows the lobe envelope (ridge_pinch_strength, saddle_spacing_m); cliff-top
   bays cut back at the saddles (cliff_bay_depth_m). East of the toe, in real metres (distance transform, not strata metres), a concave apron
   wedges from apron_width_north_m to apron_width_south_m down to a meandering thalweg (valley_*); beyond it the floor rises to the east
   upland (east_upland_*), carrying 1-2 outlier cuestas. (author 2026-11-24)
4. The field is Gaussian-blurred at MACRO_SIGMA_M (the same sigma quilt.py uses to split real DEMs), except the scarp and outlier cuestas,
   blurred at SCARP_SIGMA_M so the cliff lip stays crisp. Then forms below the macro sigma are added at POST_SIGMA_M: the thalweg ravine
   (ravine_*), west dip-slope gullies (west_*), southern apron bed steps (apron_step_ripple_m) and SE NW-trending spurs (se_ridge_relief_m).
   Rills (valley_rill_depth_m) are cut later, on the quilted surface, in generator.hybrid. (author 2026-11-24)
Grid: row 0 = SOUTH, column 0 = WEST; nodes 0..size/cell. Seed streams: (seed, 1) warp, (seed, 2) fold, (seed, 3) crest place and cycle
strengths, (seed, 6) remnant breaks, (seed, 7) lobes, (seed, 8) thalweg meander, (seed, 9) east outliers,
(seed, 10) SE spurs, (seed, 13-14) gully warps; (seed, 15) unused since Form 2 (west gullies follow the saddles).
"""
import sys
from dataclasses import dataclass, replace
from pathlib import Path

import numpy as np
from scipy import ndimage

TOOLS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(TOOLS))
from forces.model import CENTRE, EDGES, Dials, lookup  # noqa: E402  strata only (Cameron 2013 thicknesses, placeholders)

from . import noise  # noqa: E402


@dataclass(frozen=True)
class GrampiansRecipe:
    # Grid and Seed
    seed: int = 42
    size_m: float = 4000.0
    cell_m: float = 4.0                  # export grid: 4 m = 1001 x 1001
    # Regional strike and cuesta profile
    strike_bearing_deg: float = 7.8      # deg east of north [C3 line fit]
    crest_elevation_m: float = 650.0     # main crest at the Patch centre [C3]
    floor_elevation_m: float = 340.0     # thalweg height at the Patch centre [C3]
    south_plunge_m_per_km: float = 120.0
    dip_slope_power: float = 1.3         # dip slope (1 - t)^p: >1 steepest under the crest
    dip_deg: float = 25.0                # bed dip (kept from round 3: sets how wide each unit outcrops)
    ridge_spacing_m: float = 2300.0      # across-strike distance between cuesta crests (kept from round 3)
    # Main scarp (author 2026-11-24)
    scarp_steepness_deg: float = 35.0    # the one broad scarp face (A2, author signed off a3_s35_l32_h50 2026-11-28: east drop at 300 m fitted to
    #   C3 per third; was 30 from the visual audit 2026-11-24, C3 ~250 m of > 20 deg at 26-33 deg)
    scarp_lower_deg: float = 32.0        # A2 2026-11-28 (was 26). Concave talus below the bench: this steep at the bench edge, easing to APRON_TOE_DEG at the toe (26: at 30 it shaded as a second cliff wall, reviewer round 4)
    #   (author round 4: 20-32 deg; was a straight 34 deg riser)
    bench_strength: float = 0.0          # mid-scarp bench: 0 none (visual audit 2026-11-24: ~80 % of C3's crest lines have no bench; was 0.8)
    bench_height_share: float = 0.50     # where the face meets the concave lower slope (0 toe, 1 lip): face = top 50 % (visual audit; was 0.70)
    bench_width_m: float = 0.0           # tread width: 0, no bench (visual audit 2026-11-24; was 100)
    # Valley frame (author 2026-11-28, "Decouple outliers first"): a reference face whose toe places the thalweg line and the east
    #   outliers, so face dials change the face and apron only [fitted to the signed-off L1 face, l1_try3]
    valley_frame_scarp_deg: float = 30.0
    valley_frame_lower_deg: float = 26.0
    valley_frame_bench_share: float = 0.50
    cliff_bay_depth_m: float = 120.0     # round 4: how far the V-notch gorges at the lobe saddles reach back into the plateau from the lip
    #   (was the depth of broad lip-shifting bays, which left thin antler fingers and +0.012 of > 40 deg ground)
    # Macro layout and lobes
    macro_warp_m: float = 175.0
    macro_warp_len_m: float = 1800.0
    ridge_pinch_strength: float = 0.40   # saddles lower the main crest by up to this share of its relief (Form 2: fitted to C3's 42 m
    #   crest rise-and-fall std; was 0.35)
    saddle_spacing_m: tuple = (280.0, 920.0)   # Form 2: along-strike saddle gaps, each Seed-drawn in this range (C3 peak spacings 280-920 m;
    #   was a fixed 650 m lobe_spacing_m)
    # Western dip slope (author 2026-11-24): finger spurs and V gullies running down-dip, deepening westward
    west_gully_depth_m: float = 60.0     # author: 45-70 m
    west_spur_wavelength_m: float = 550.0   # Form 2: gullies head at the saddles; a gap wider than 2x this gets a second, mid-gap gully
    # Apron and central valley (author 2026-11-24)
    apron_width_north_m: float = 900.0   # scarp toe to thalweg, north edge (author: 800-1000 m)
    apron_width_south_m: float = 250.0   # south edge (author: 200-300 m)
    apron_step_ripple_m: float = 6.0     # tilted bedrock steps across the southern apron (author: 5-8 m)
    valley_converge_slope_deg: float = 2.5   # both sides fall into the thalweg at least this steeply (real metres)
    valley_grade_m_per_km: float = 15.0  # thalweg falls this much per km southward
    ravine_depth_m: float = 18.0         # round 4: depth of the broad asymmetric trough on the thalweg (x 0.7-1.3 along strike)
    ravine_width_m: float = 80.0         # round 4: mean width of the creek in the trough floor (x 0.5-1.5 along strike)
    creek_depth_m: float = 5.5           # creek channel in the trough floor (author round 4: 4-7 m, varies along strike)
    valley_rill_depth_m: float = 3.5     # post-quilt MFD rills, 0.4-1 x this deep (author: 1.5-4 m); applied in generator.hybrid
    west_base_offset_m: float = -30.0    # west lowland (author D2 2026-11-27): west base level, metres above the thalweg at the same
    #   latitude [fitted to C3, Seed 42 macro: lowest ground west minus east -1 / -18 / -11 m, N / M / S; the east figure includes the
    #   trough and creek cut, so the offset sits below -10 m]
    west_ease_m: float = 1100.0          # west lowland: width west of the main crest over which the floor reaches the west base level
    #   [fitted to C3: base reached 1.30 / 1.10 / 0.96 km west of the crest, N / M / S]
    # Outliers and east upland
    outlier_remnant_strength: float = 0.45   # western low remnants' strength, and the height of the 1-2 east outlier cuestas
    se_ridge_relief_m: float = 65.0          # SE upland NW-trending spur relief, crest to gully (author: 50-80 m)
    east_upland_rise_m: float = 95.0
    east_upland_len_m: float = 1200.0    # rise reached over this distance, starting VALLEY_HALF_M east of the thalweg
    south_taper_share: float = 0.35      # relief lost at the south edge, eased in over SOUTH_TAPER_M (author round 4: high north, open south)


# Internal constants, decided and logged (author may overrule): not dials.
MARGIN_M = 400.0          # built on a padded grid, blurred, then cropped (no blur edge)
MACRO_SIGMA_M = 120.0     # Gaussian sigma of the macro surface; quilt.py splits the DEMs with the same sigma
POST_SIGMA_M = 10.0       # forms added after the macro blur (ravine, gullies, ripples, SE spurs) are smoothed only this much
CAP_SHARE = 0.40
DIP_SLOPE_SHARE = 0.65
REMNANT_LEN_M = 1200.0
CYCLE_LO, CYCLE_HI = 0.15, 0.45
SADDLE_POWER = 1.0        # Form 2: saddle profile cos(pi/2 x distance to saddle / half-gap)^(2x this); 1 = a full rise and fall
#   between saddles (was sin^8 on a fixed period: narrow notches the macro blur flattened)
SADDLE_DEPTH = (0.6, 1.0)  # Form 2: each saddle's depth, share of ridge_pinch_strength, Seed-drawn per saddle (peaks of unequal height)
FLANK_EASE_MIN = 1.0      # Form 2: the riser's across-strike slope eases at most to this share of scarp_steepness_deg on saddle flanks;
#   1.0 = ease off (review 2026-11-25: 0.75 cost the face 30 -> 24 deg; author D1 2026-11-27)
SADDLE_LIFT = 0.25        # Form 2: peaks rise this share of ridge_pinch_strength (the saddle term's mean), so the crest's median height
#   stays where it was while saddles deepen (try 1 without it: median crest -60 m, Part B crest-height rows
#   failed; 0.4 overshot the crest minimum in a macro-only check)
MAIN_ACROSS = (0.35, 0.50)  # author 2026-11-23: the main crest's across-strike place (share of Patch width), Seed-drawn; full dip slope inside
MIN_RELIEF_SHARE = 0.35
SCARP_SIGMA_M = 25.0      # the cliff band is blurred at this sigma, not MACRO_SIGMA_M, so the lip stays crisp
CLIFF_PAD_M = 80.0        # the crisp band reaches this far past the face, then fades over CLIFF_FADE_M
CLIFF_FADE_M = 40.0
APRON_TOE_DEG = 8.0       # concave apron: this steep at the scarp toe, easing to the valley slope at the thalweg
STEP_SPACING_M = 45.0     # bedrock step spacing across the southern apron (strata metres)
GULLY_FULL_SHARE = 0.6    # gullies reach full depth this far down the dip slope (0 crest, 1 foot)
GULLY_MAX_SHARE = 0.6     # never deeper than this share of the slope's height above the floor (no pits at the foot)
VALLEY_MEANDER_M = 150.0
VALLEY_MEANDER_LEN_M = 1500.0
VALLEY_HALF_M = 600.0     # the east upland rise starts this far east of the thalweg
VALLEY_WET_M = 250.0      # PCG wet mask: full on the thalweg, 0 this far off it or VALLEY_WET_HAB_M above it
VALLEY_WET_HAB_M = 15.0
OUTLIER_N = (1, 2)        # east outlier cuestas per Seed (author 2026-11-24: 1-2 guaranteed)
OUTLIER_GAP_M = 300.0     # back foot at least this far east of the thalweg
OUTLIER_LEN_M = (1000.0, 1400.0)
OUTLIER_H_SHARE = (0.4, 0.8)    # x outlier_remnant_strength x main relief: about 55-110 m at the defaults
OUTLIER_DIP_DEG, OUTLIER_SCARP_DEG = 14.0, 35.0   # gentle west back, steep east face; about 3:1 long at these
SE_SPUR_LEN_M = 500.0     # across-spur wavelength; spurs run NW-SE, 3x longer than wide
ER_SMOOTH_M = 150.0       # the distance transform creases (medial axis) and rings round bastions showed as lines in the hillshade
THALWEG_SMOOTH_M = 300.0  # the combined thalweg line is smoothed again this much
TOE_SMOOTH_M = 1200.0      # the thalweg follows the scarp toe line smoothed this much along y, so a swinging scarp cannot bend it into a loop
VALLEY_MEANDER2_LEN_M = 2600.0
GORGE_DEPTH_SHARE = 0.30  # gorge depth at the lip, share of relief: decoupled from bench_height_share (Run 2 reviewer: gorges grew x2.5)
GORGE_WALL_DEG = 32.0     # V-notch gorge side walls (author round 4: bay side walls 28-36 deg)
TROUGH_HW_M = (80.0, 300.0)   # trough west half-width: 0.4 x local toe-to-thalweg width, within these
TROUGH_EAST_HW_M = 250.0  # trough east half-width, +-100 m along strike
STEP_WARP_LEN_M = 150.0   # apron steps and west gullies: phase domain-warped by 2D noise of this wavelength (author round 4: 120-180 m)
GULLY_WARP_M = 80.0
SOUTH_TAPER_M = 1200.0    # the southern third (author round 4: y = 0-1200 m)
THALWEG_EDGE_M = 400.0    # the thalweg stays at least this far inside the Patch's east edge
PERLIN_STD = 0.305


@dataclass(frozen=True)
class Skeleton:
    """Tier 1 hand-off (structure audit rank 3): where the main range is and the low ground on each side. Cropped to the Patch, row 0 =
    south, column 0 = west, at cell_m. Per-row arrays have one value per row; the rest are per cell."""
    cell_m: float
    crest_line: np.ndarray    # per row: x (m) of the main crest (the k = 0 / k = -1 strata boundary)
    crest_height: np.ndarray  # per row: pre-blur height (m) on that crest
    saddles: np.ndarray       # per cell: metres along strike to the nearest saddle (the gorge axes)
    base_east: np.ndarray     # per cell: thalweg height (m), the east base level
    base_west: np.ndarray     # per cell: the west base level (m): thal + west_base_offset_m (west lowland), capped by the old plinth
    dx: np.ndarray            # per cell: metres east of the thalweg
    er: np.ndarray            # per cell: metres east of the main scarp toe


def nodes(r):
    return round(r.size_m / r.cell_m) + 1


def _margin(r):
    return round(MARGIN_M / r.cell_m)


def _smooth_field(rng, a, b, wavelength_m, stretch=1.0):
    """Low-frequency Perlin (2 octaves), about unit std, stretched along strike (b)."""
    g = noise._gradients(rng)
    n = noise.perlin(a / wavelength_m, b / (wavelength_m * stretch), g) + 0.5 * noise.perlin(2 * a / wavelength_m + 17.3, 2 * b / (wavelength_m * stretch) + 5.1, g)
    return n / (PERLIN_STD * np.hypot(1, 0.5))


def _smoothstep(u):
    return u * u * (3 - 2 * u)


def _lobes(r, a, b):
    """Along-strike pattern of the main cuesta (Form 2): saddles at Seed-drawn positions along the warped along-strike coordinate bb, gaps
    drawn in saddle_spacing_m. Returns the envelope (1 + pinch x SADDLE_LIFT on peaks, 1 - pinch x (1 - SADDLE_LIFT) at the deepest saddle) and a dict:
    db (metres from the nearest saddle: the gorge axes), u (0..1 across the gap from its south saddle) and g (the gap's length)."""
    rng = np.random.default_rng((r.seed, 7))
    lo, hi = r.saddle_spacing_m
    L = 0.5 * (lo + hi)
    bb = b + 0.15 * L * _smooth_field(rng, a, b, 2 * L, 3.0)                 # saddle lines bend across strike, little along it (gaps kept)
    span = float(np.abs(bb).max()) + hi
    s = -span - rng.uniform(0, hi) + np.concatenate([[0.0], np.cumsum(rng.uniform(lo, hi, int(2 * span / lo) + 3))])
    dep = rng.uniform(*SADDLE_DEPTH, s.size)
    i = np.clip(np.searchsorted(s, bb), 1, s.size - 1)
    g = s[i] - s[i - 1]
    d0, d1 = bb - s[i - 1], s[i] - bb
    db = np.minimum(d0, d1)
    saddle = np.where(d0 < d1, dep[i - 1], dep[i]) * np.cos(np.pi * db / g) ** (2 * SADDLE_POWER)   # cos(pi/2 * db / (g/2))
    return 1 + r.ridge_pinch_strength * (SADDLE_LIFT - saddle), dict(db=db, u=d0 / g, g=g)


def _scarp_widths(r, ga, s, rel, gl=0.0):
    """Upper riser, tread and lower riser widths (strata metres) and the tread's drop (height share) for a scarp of strength s. gl: the
    lip's along-strike slope (tan); Form 2 eases the riser's across-strike slope so the face stays near scarp_steepness_deg overall."""
    hb = r.bench_height_share
    tu = np.tan(np.radians(r.scarp_steepness_deg))
    drop = min((1 - r.bench_strength) * tu * r.bench_width_m / max(r.crest_elevation_m - r.floor_elevation_m, 1.0), 0.5 * hb)
    tq = np.sqrt(np.maximum(tu ** 2 - np.asarray(gl) ** 2, (FLANK_EASE_MIN * tu) ** 2))   # deep saddles' flanks: total slope ~ tu
    wu = np.maximum(ga * s * rel * (1 - hb) / tq, r.cell_m)
    tr = ga * s * r.bench_width_m
    wl = np.maximum(ga * s * rel * (hb - drop) * 2 / (np.tan(np.radians(r.scarp_lower_deg)) + np.tan(np.radians(APRON_TOE_DEG))), r.cell_m)
    return wu, tr, wl, drop


def _scarp(r, dist, wu, tr, wl, drop):
    """Scarp height share (1 lip, 0 toe) at dist strata metres east of the lip: upper cliff riser to bench_height_share, the tread (always
    falling east, so no trough behind its lip), then a concave talus slope from scarp_lower_deg easing to APRON_TOE_DEG at the toe."""
    hb = r.bench_height_share
    t0, t1 = np.tan(np.radians(r.scarp_lower_deg)), np.tan(np.radians(APRON_TOE_DEG))
    c0 = 2 * t0 / (t0 + t1)                                                    # slope linear in distance: c0 at the bench edge, 2 - c0 at the toe
    sl = np.clip((dist - wu - tr) / wl, 0, 1)
    u = np.where(dist < wu, 1 - (1 - hb) * dist / wu,
                 np.where(dist < wu + tr, hb - drop * (dist - wu) / np.maximum(tr, 1e-9), (hb - drop) * (1 - c0 * sl - (1 - c0) * sl * sl)))
    return np.clip(u, 0, 1)


def _signed_dist(east_pos, cell):
    """Real metres from the line east_pos == 0 (the main scarp toe), east +. Distance-transform based, so its gradient is 1 everywhere:
    the strata coordinate is stretched 0.4-1.8x by warp and fold (reviewer round 2b: flats, valley drift, an inverted outlier)."""
    return (ndimage.distance_transform_edt(east_pos) - ndimage.distance_transform_edt(~east_pos)) * cell


def _structure(r):
    t = (np.arange(nodes(r) + 2 * _margin(r)) - _margin(r)) * r.cell_m
    x, y = np.meshgrid(t, t)
    c = r.size_m / 2
    xw, yw = noise.warp(np.random.default_rng((r.seed, 1)), x, y, r.macro_warp_m, r.macro_warp_len_m, octaves=3)
    th = np.radians(r.strike_bearing_deg)
    a = (xw - c) * np.cos(th) - (yw - c) * np.sin(th)            # across strike, east +
    b = (xw - c) * np.sin(th) + (yw - c) * np.cos(th)            # along strike, north +
    relief0 = r.crest_elevation_m - r.floor_elevation_m
    d = np.radians(r.dip_deg)
    crest = r.crest_elevation_m + r.south_plunge_m_per_km * b / 1000
    thal = r.floor_elevation_m + r.valley_grade_m_per_km * b / 1000           # the thalweg's height
    # apron: toe-to-thalweg width wedges from north to south; the toe sits `lift` above the thalweg, the crest keeps its height
    north = _smoothstep(np.clip((b + c) / r.size_m, 0, 1))
    e_t = r.apron_width_south_m + (r.apron_width_north_m - r.apron_width_south_m) * north      # wedge only; the meander is on the thalweg line
    tv = np.tan(np.radians(r.valley_converge_slope_deg))
    ta = np.tan(np.radians(APRON_TOE_DEG))
    lift = (ta / 2 + tv) * e_t
    relief = np.maximum(crest - thal - lift, 0.0)
    lo = MIN_RELIEF_SHARE * relief0
    relief = np.where(relief > 2 * lo, relief, lo + relief ** 2 / (4 * lo))
    relief = relief * (1 - r.south_taper_share * (1 - _smoothstep(np.clip(y / SOUTH_TAPER_M, 0, 1))))   # high north, open south (round 4)
    fold = r.outlier_remnant_strength * relief0 * _smooth_field(np.random.default_rng((r.seed, 2)), a, b, 2.0 * r.macro_warp_len_m, 2.0)
    uplift = r.south_plunge_m_per_km * b / 1000 + fold
    lobe, sad = _lobes(r, a, b)
    rng = np.random.default_rng((r.seed, 3))
    a_main = (rng.uniform(*MAIN_ACROSS) - 0.5) * r.size_m
    P = r.ridge_spacing_m * np.sin(d)
    capT = CAP_SHARE * relief0 * np.cos(d)
    h0 = EDGES[2] + capT
    xoff = CENTRE[0] - a_main + (CENTRE[1] - h0 + (r.crest_elevation_m - CENTRE[1]) * np.cos(d)) / np.sin(d)
    _, h = lookup(Dials(dip_deg=r.dip_deg, n_thrusts=0), a + xoff, crest - uplift)
    kk = np.arange(-8, 9)
    hc = h0 + kk * P - 0.5 * capT
    hard_cap = ((hc >= EDGES[0]) & (hc < EDGES[1])) | ((hc >= EDGES[2]) & (hc < EDGES[3]))
    amp = np.where(hard_cap, rng.uniform(CYCLE_LO, CYCLE_HI, kk.size), 0.0)
    amp[8] = 1.0                                                              # k = 0, the main cuesta
    seg = np.clip(0.5 + 1.5 * _smooth_field(np.random.default_rng((r.seed, 6)), a, b, REMNANT_LEN_M, 0.5), 0, 1)
    remnant = 1 - min(r.outlier_remnant_strength, 1.0) * (1 - seg)
    q = (h - h0) / P
    k = np.floor(q).astype(int)
    w = (q - k) * r.ridge_spacing_m                                           # distance west of cycle k's crest
    ga = np.maximum(np.hypot(*np.gradient(q * r.ridge_spacing_m, r.cell_m)), 0.2)   # strata metres per real metre (warp + fold stretch)
    gl = np.hypot(*np.gradient(relief * lobe, r.cell_m))                     # the main lip's along-strike slope (lobe varies along strike)
    wu, tr, wl, drop = _scarp_widths(r, ga, lobe, relief, gl)
    er = ndimage.gaussian_filter(_signed_dist(-(q * r.ridge_spacing_m) - (wu + tr + wl) > 0, r.cell_m), ER_SMOOTH_M / r.cell_m,
                                 mode="nearest")                              # real metres east of the main scarp toe, creases rounded
    rf = replace(r, scarp_steepness_deg=r.valley_frame_scarp_deg, scarp_lower_deg=r.valley_frame_lower_deg,
                 bench_height_share=r.valley_frame_bench_share)
    ef = ndimage.gaussian_filter(_signed_dist(-(q * r.ridge_spacing_m) - sum(_scarp_widths(rf, ga, lobe, relief, gl)[:3]) > 0, r.cell_m),
                                 ER_SMOOTH_M / r.cell_m, mode="nearest")      # the same, east of the valley frame's toe
    m = _margin(r)
    # round 4: the thalweg is its own line, one x per row (so it cannot loop): the toe line smoothed TOE_SMOOTH_M along y, plus the apron
    # wedge and a long two-sine meander, kept THALWEG_EDGE_M inside the east edge. shortcut: per row, not per strike line (7.8 deg off)
    toe = np.where((ef > 0) & (ef < 600), x - ef, np.nan)
    ok = ~np.isnan(toe).all(1)
    toe = np.nanmedian(toe[ok], 1)
    toe = np.interp(np.arange(x.shape[0]), np.flatnonzero(ok), toe)
    toe = ndimage.gaussian_filter1d(toe, TOE_SMOOTH_M / r.cell_m, mode="nearest")
    yr = y[:, 0]
    ph = np.random.default_rng((r.seed, 8)).uniform(0, 2 * np.pi, 2)
    mea = VALLEY_MEANDER_M * (0.75 * np.sin(2 * np.pi * yr / VALLEY_MEANDER_LEN_M + ph[0]) + 0.45 * np.sin(2 * np.pi * yr / VALLEY_MEANDER2_LEN_M + ph[1]))
    wr = r.apron_width_south_m + (r.apron_width_north_m - r.apron_width_south_m) * _smoothstep(np.clip(yr / r.size_m, 0, 1))
    cap = r.size_m - THALWEG_EDGE_M
    hi = cap - 1.2 * VALLEY_MEANDER_M                                         # room left for the meander's full swing
    xt = hi - 150.0 * np.logaddexp(0, (hi - (toe + wr)) / 150.0)              # round 5: soft clamp on the base line, then the meander,
    xt = np.maximum(xt + mea, toe + 150.0)                                    #   so the thalweg keeps bending at the edge (no straight run)
    xt = cap + 100.0 - 100.0 * np.logaddexp(0, (cap + 100.0 - xt) / 100.0)    # where the toe itself is near the edge (Seed 303 north): soft cap
    xt = ndimage.gaussian_filter1d(xt, THALWEG_SMOOTH_M / r.cell_m, mode="nearest")   # an average of values under the cap stays under it
    dx = x - xt[:, None]                                                      # metres east of the thalweg (along the row)
    W = np.maximum(er - dx, 60.0)                                             # local toe-to-thalweg width: bastions and fans narrow it
    apron = ta / 2 * W * (1 - np.clip(er / W, 0, 1)) ** 2                     # concave: APRON_TOE_DEG at the toe, 0 at the thalweg
    up = _smoothstep(np.clip((dx - VALLEY_HALF_M) / r.east_upland_len_m, 0, 1))
    floor = thal + apron + tv * (np.clip(-dx, 0, W) + np.maximum(dx, 0)) + r.east_upland_rise_m * up   # both sides fall to the thalweg
    hills, face = _outliers(r, ef, b, relief0, np.maximum(ef - dx, 60.0), np.percentile(ef[m:-m, -m - 1], 5))
    c = (slice(m, -m), slice(m, -m))
    ci = np.clip(np.where((k >= 0).any(1), x.shape[1] - 1 - np.argmax((k >= 0)[:, ::-1], 1), 0), 0, x.shape[1] - 1)[m:-m]   # shortcut: the
    #   easternmost k >= 0 cell per row; a fold island east of the crest would pull it east (none seen), upgrade to a tracked line if one does
    rows = np.arange(m, x.shape[0] - m)
    sk = Skeleton(cell_m=r.cell_m, crest_line=x[rows, ci], crest_height=(floor + relief * lobe)[rows, ci], saddles=sad["db"][c],
                  base_east=thal[c], base_west=np.minimum(thal + (ta / 2 + tv) * W, thal + r.west_base_offset_m)[c], dx=dx[c], er=er[c])
    return dict(k=k, w=w, q=q, amp=amp, lobe=lobe, sad=sad, gl=gl, remnant=remnant, relief=relief, floor=floor + hills, face=face, thal=thal, dx=dx,
                hills=hills, ga=ga, er=er, W=W, up=up, a=a, b=b, x=x, y=y, skeleton=sk)


def skeleton(r):
    """Tier 1 of the Recipe at r.cell_m (see Skeleton)."""
    return _structure(r)["skeleton"]


def _outliers(r, er, b, relief0, e_t, er_edge):
    """1-2 Seed-placed east outlier cuestas in real metres east of the toe: strike-aligned, gentle west back, steep east face (never domes or
    inverted), back foot OUTLIER_GAP_M east of the thalweg, whole face inside the Patch. Returns height and crisp-band mask."""
    rng = np.random.default_rng((r.seed, 9))
    hills, face = np.zeros_like(er), np.zeros(er.shape, bool)
    n = rng.integers(OUTLIER_N[0], OUTLIER_N[1] + 1)
    halves = rng.permutation([(-1400.0, -150.0), (150.0, 1400.0)])
    for i in range(n):
        H = r.outlier_remnant_strength * relief0 * rng.uniform(*OUTLIER_H_SHARE)
        back, front = H / np.tan(np.radians(OUTLIER_DIP_DEG)), H / np.tan(np.radians(OUTLIER_SCARP_DEG))
        L = rng.uniform(*OUTLIER_LEN_M)
        b0 = rng.uniform(*halves[i]) if n > 1 else rng.uniform(-1000, 1000)
        near = np.abs(b - b0) < L / 2
        room = er_edge - 150.0 - float(np.percentile(e_t[near], 90)) - OUTLIER_GAP_M
        s = min(1.0, max(room, 0.0) / (back + front))                     # too little room: a lower hill, never one on the thalweg
        H, back, front = H * s, back * s, front * s
        if s <= 0:
            continue
        hi = er_edge - 150.0 - front
        e0 = rng.uniform(min(er_edge - 150.0 - max(room, back + front) + back, hi), hi)   # min: lo == hi when scaled, up to rounding
        d = er - e0
        prof = np.where(d < 0, np.clip(1 + d / back, 0, 1), np.clip(1 - d / front, 0, 1))
        env = _smoothstep(np.clip((L / 2 - np.abs(b - b0)) / (0.3 * L), 0, 1))
        hills = np.maximum(hills, H * prof * env)
        face |= (prof > 0.3) & (env > 0.3)
    return hills, face


def _post(r, S, base):
    """Forms under the macro sigma, added after the blur and smoothed only POST_SIGMA_M (author 2026-11-24): the thalweg trough and creek,
    west dip-slope gullies, southern apron bedrock steps and SE upland spurs. Round 4: steps and gullies are domain-warped at STEP_WARP_LEN_M
    and vary in strength along strike, so they read as broken ledges and branching spurs, not corduroy."""
    k, w = S["k"], S["w"]
    a, b = S["a"], S["b"]
    ak = S["amp"][np.clip(k + 8, 0, 16)] * np.where(k == 0, S["lobe"], S["remnant"])
    wd = np.maximum(np.where(k == 0, np.minimum(ak * DIP_SLOPE_SHARE * r.ridge_spacing_m, r.west_ease_m), ak * DIP_SLOPE_SHARE * r.ridge_spacing_m), 4 * r.cell_m)   # west lowland try 3: the main dip slope ends within west_ease_m
    t = np.clip(w / wd, 0, 1)                                                  # 0 crest, 1 dip-slope foot
    # Form 2: gullies head at the crest saddles and spurs run down from the peaks, on the lobes' own along-strike coordinate (was their own
    # 550 m period on (seed, 15), which drifted out of step with the saddles; (seed, 15) is now unused). A gap wider than
    # 2 x west_spur_wavelength_m gets a second gully mid-gap.
    sad = S["sad"]
    n = 1 + (sad["g"] > 2 * r.west_spur_wavelength_m)
    rw = np.random.default_rng((r.seed, 13))
    uw = sad["u"] + GULLY_WARP_M * _smooth_field(rw, a, b, STEP_WARP_LEN_M) / sad["g"]
    v = 1 - np.abs(np.sin(np.pi * n * uw))                                     # 1 on a gully axis (V), 0 on a spur crest (round)
    gmod = np.clip(0.8 + 0.4 * _smooth_field(rw, a + 911.0, b, 1500.0, 0.3), 0.4, 1.2)   # along-strike strength (across 1500 m, along 450 m)
    above = np.maximum(base - S["floor"], 0)
    gully = np.minimum(r.west_gully_depth_m * gmod * np.clip(t / GULLY_FULL_SHARE, 0, 1) * (w < wd) * ak * v, GULLY_MAX_SHARE * above)
    # trough: broad asymmetric U on the thalweg, narrowed on the west where the toe comes close; a shallow creek in its floor
    rt = np.random.default_rng((r.seed, 14))
    dx = S["dx"]
    hw = np.where(dx < 0, np.clip(0.4 * S["W"], *TROUGH_HW_M), TROUGH_EAST_HW_M + 100.0 * np.clip(_smooth_field(rt, 0 * a, b, 900.0), -1, 1))
    trough = r.ravine_depth_m * np.clip(1 + 0.3 * _smooth_field(rt, 0 * a + 37.0, b, 1100.0), 0.7, 1.3) * (1 - np.clip(np.abs(dx) / hw, 0, 1) ** 2) ** 2
    cw = r.ravine_width_m * np.clip(1 + 0.5 * _smooth_field(rt, 0 * a + 71.0, b, 600.0), 0.5, 1.5)
    cd = r.creek_depth_m * np.clip(1 + 0.27 * _smooth_field(rt, 0 * a + 113.0, b, 800.0), 4 / 5.5, 7 / 5.5)
    creek = cd * np.clip(1 - (2 * dx / cw) ** 2, 0, 1)
    south = _smoothstep(np.clip(-b / 1000, 0, 1))
    on_apron = np.clip(S["er"] / 40, 0, 1) * np.clip(-dx / 60, 0, 1)
    f = ((S["q"] * r.ridge_spacing_m + 0.6 * STEP_SPACING_M * _smooth_field(rw, a + 503.0, b + 211.0, STEP_WARP_LEN_M)) / STEP_SPACING_M) % 1
    smod = np.clip(0.65 + 0.5 * _smooth_field(rw, a + 1301.0, b, 1200.0, 0.3), 0, 1.3)
    steps = r.apron_step_ripple_m * smod * (f - 0.5) * south * on_apron        # tilted bed steps: gentle tread, sharp riser
    se = S["up"] * _smoothstep(np.clip(-b / 1500 + 0.2, 0, 1))
    nw_a, nw_b = (S["x"] + S["y"]) / np.sqrt(2), (S["y"] - S["x"]) / np.sqrt(2)   # spurs run NW-SE
    spur = 1 - np.abs(np.clip(_smooth_field(np.random.default_rng((r.seed, 10)), nw_a, nw_b, SE_SPUR_LEN_M, 3.0), -1, 1))
    spurs = r.se_ridge_relief_m * (spur - 0.5) * se
    return ndimage.gaussian_filter(steps + spurs - gully - trough - creek, POST_SIGMA_M / r.cell_m, mode="nearest")


def macro(r):
    """Macro height (m), nodes(r) x nodes(r), row 0 = south. Same Recipe, same array."""
    return macro_parts(r)[0]


def macro_parts(r):
    """macro() plus, from the same _structure call and cropped alike: dx (m east of the thalweg), thal (thalweg height, m) and valley_floor
    (1 on the valley floor: east of the main scarp toe, west of the east upland rise, off the outlier cuestas; else 0). Was "floor", which
    in _structure means a height (audit rank 3)."""
    S = _structure(r)
    k, w, amp, ga = S["k"], S["w"], S["amp"], S["ga"]
    ak = amp[np.clip(k + 8, 0, 16)] * np.where(k == 0, S["lobe"], S["remnant"])
    ak1 = amp[np.clip(k + 9, 0, 16)] * np.where(k + 1 == 0, S["lobe"], S["remnant"])
    rel = S["relief"]
    wd = np.maximum(np.where(k == 0, np.minimum(ak * DIP_SLOPE_SHARE * r.ridge_spacing_m, r.west_ease_m), ak * DIP_SLOPE_SHARE * r.ridge_spacing_m), 4 * r.cell_m)   # west lowland try 3: the main dip slope ends within west_ease_m
    dip = ak * np.clip(1 - w / wd, 0, 1) ** r.dip_slope_power
    wu, tr, wl, drop = _scarp_widths(r, ga, ak1, rel, np.where(k + 1 == 0, S["gl"], 0.0))
    u = _scarp(r, r.ridge_spacing_m - w, wu, tr, wl, drop)
    scarp = ak1 * u
    full = S["floor"] + rel * np.maximum(dip, scarp)
    # west lowland (tier 1, author D2 2026-11-27): west of the main crest (k >= 0) the floor falls from the plinth to the west base level,
    # eased in over west_ease_m west of the crest with the dip slope's shape, so the drop is 0 on the crest and the east side does not move.
    # Try 2 (L1 review): a fixed width, not the dip-slope width, which ended past the Patch edge in the middle third.
    west = k >= 0
    dw = np.where(west, np.maximum(S["floor"] - (S["thal"] + r.west_base_offset_m), 0), 0.0)
    t = np.clip((w + np.maximum(k, 0) * r.ridge_spacing_m) / r.west_ease_m, 0, 1)   # metres west of the main crest / ease width
    full = full - dw * (1 - (1 - t) ** r.dip_slope_power)
    # gullies stay capped by height above the old floor: capping by the lowered floor cut ~35 m pockets in the SW (L1 review finding 2)
    # round 4: V-notch gorges at the lobe saddles between broad bastions, side walls GORGE_WALL_DEG. Full upper-cliff depth at the lip,
    # 0 at cliff_bay_depth_m back into the plateau and 0 at the foot of the upper riser.
    db = S["sad"]["db"]                                                       # metres along strike from the nearest saddle
    back = np.where(k == 0, np.clip(1 - w / ga / r.cliff_bay_depth_m, 0, 1), 0.0)
    front = np.where(k + 1 == 0, np.clip(1 - (r.ridge_spacing_m - w) / wu, 0, 1), 0.0)   # upper riser only: over the tread too it left a
    #   closed hollow at each gorge mouth (reviewer round 4: twin walls on Seed 202)
    gorge = np.maximum(GORGE_DEPTH_SHARE * rel * S["lobe"] * np.maximum(back, front) - db * np.tan(np.radians(GORGE_WALL_DEG)), 0)
    full = full - gorge
    cliff = (((u > 0) & (u < 1) & (scarp >= dip) & (ak1 > 0.5)) | (gorge > 1) | S["face"])   # the main scarp, gorges, outlier cuestas
    pad = ndimage.distance_transform_edt(~cliff) * r.cell_m
    wc = ndimage.gaussian_filter(np.clip(1 - (pad - CLIFF_PAD_M) / CLIFF_FADE_M, 0, 1), CLIFF_FADE_M / r.cell_m, mode="nearest")
    z = ((1 - wc) * ndimage.gaussian_filter(full, MACRO_SIGMA_M / r.cell_m, mode="nearest")
         + wc * ndimage.gaussian_filter(full, SCARP_SIGMA_M / r.cell_m, mode="nearest"))
    z = z + _post(r, S, z)
    m, n = _margin(r), nodes(r)
    c = (slice(m, m + n), slice(m, m + n))
    valley_floor = ((S["er"] > 0) & (S["dx"] < VALLEY_HALF_M) & (S["hills"] < 1.0)).astype(float)
    return z[c], dict(dx=S["dx"][c], thal=S["thal"][c], valley_floor=valley_floor[c])



def valley(r, z, parts=None):
    """PCG wet mask (0..1) on z's grid: near the thalweg and low above it, for seasonal wetland / estuary flora. parts: macro_parts' dict
    on z's grid (reused, no second _structure); None rebuilds it at r.cell_m."""
    if parts is None:
        S = _structure(r)
        m, n = _margin(r), nodes(r)
        parts = dict(dx=S["dx"][m:m + n, m:m + n], thal=S["thal"][m:m + n, m:m + n])
    d, t = np.abs(parts["dx"]), parts["thal"]
    return np.clip(1 - d / VALLEY_WET_M, 0, 1) * np.clip(1 - (z - t) / VALLEY_WET_HAB_M, 0, 1)
