"""LEGACY (frozen 2026-11-23, coordinate-pinned fixes 7-14). Replaced by relief/generator.py (GrampiansRecipe). Pre-erosion generator, research pipeline steps 1 and 2 (no erosion). Card: m03-terrain-modelling-2026-11-11--procgen-relief--generator.
Step 1, base (option A, author 2026-11-19): ONE cuesta ridge. Its crest sits at crest_x_m [C3] (row 18, author 2026-11-20); the rock is moved so the
one hard layer's edge in Tools/forces (no thrust, crest_positions) sits under it. Swept along a straight line at crest_bearing_deg plus the
Seed's wander. Gentle dip slope west to a plain, steeper face east, then a gentle rise to the east upland. The crest falls south. No flat floor, no
cliff band, no bench: those must come from erosion and hardness. Step 2, detail: ridged fractal noise plus domain warp (noise.py, after FastNoiseLite, MIT).
Hardness: hardness(recipe, height) reads Tools/forces lookup at the ground height it is given, so erosion can call it again as the ground lowers.
The rock is swept along the same line as the crest (crest_line) and plunges south with it (section): the crest stays on the hard edge.
Grid: 20 m nodes, row 0 = SOUTH, column 0 = WEST. The Patch is nodes 0..200 (201 x 201, as ridges_out/best/heightfield.png), with a margin of
margin_m on every side; node (j, i) is at x = (i - margin) * 20 m east, y = (j - margin) * 20 m north of the Patch's south-west corner.
Seed draws, in order: crest wander, (a spent draw, was the row wobble), warp, detail; zone rules use stream (seed, 7), weak zones (seed, 8),
cliff-share drift (seed, 9), crest-height drift (seed, 10), cliff bays (seed, 11). Nothing else is random.
Run: Tools/.venv/Scripts/python.exe -m relief.generator   (from Tools/; writes Tools/data/relief_out/generator/)
Dial source tags: [C3] rough value read off C3 (the goal window), not tuned; [PH] placeholder, no source yet.
"""
import functools
import json
import sys
from dataclasses import dataclass, replace
from pathlib import Path

import numpy as np
from scipy import ndimage, special
from scipy.spatial import cKDTree

TOOLS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(TOOLS))
from forces.model import PACKAGES, Dials, lookup  # noqa: E402  hardness source, decided by the author

from . import noise  # noqa: E402
CELL = 20.0
CORE = 201  # nodes across the 4 km Patch


@dataclass(frozen=True)
class Recipe:
    seed: int = 42
    margin_m: float = 1000.0         # card: 1 km margin round the Patch, cropped off after erosion
    # Step 1, base
    crest_x_m: float = 1240.0        # [C3] crest x (m east) at the Patch centre row; C3 crest 1340 / 1240 / 1080 m E in its N / mid / S thirds (trace row 18, author 2026-11-20). The rock moves with it (section)
    crest_bearing_deg: float = 7.8   # [C3] crest-line bearing (deg east of north), straight; C3's line fit over 0.2 to 3.2 km N. Dial within the step-2 gate's band, about 5.7 to 10.0 (author 2026-11-20, relief part 10; replaced bend_south/north_deg, read over the whole 4 km)
    dip_w_m: float = 1500.0          # [PH] west dip slope width, broad top to plain (base_options sketch A)
    east_up_m: float = 150.0         # [PH] beyond the floor the ground rises this far, reached east_up_len_m east of the apron toe
    east_up_pins: tuple = ()         # [C3, rough] (m north of the Patch centre, m) pins replacing east_up_m (linear, smoothed over 200 m, held past the ends): C3's
                                     # ground east of the floor stands 15-30 m higher at 1600-3000 N (saddle hill-upland 440 m) but not in the south. Empty = off. Fix 12
    east_up_len_m: float = 2000.0    # [PH]
    east_up_shape: float = 1.0       # [C3, rough] shape of that rise: 1 = straight ramp (before 2026-11-23); 3 = flat floor first, then the rise (C3's rows
                                     # rise 16-39 % of the way 1.2 km east of the valley low: exponent 2-3.5). Fault-finder fix 1, 2026-11-23
    # East face (gaps 5, 7, 17 of the C3 trace): a cliff in the hard cap, then the rubble apron. C3 bands measured 2026-11-20 (Explainers/m03-relief4-gap-plan.md).
    # The face's width follows from the crest's height above the floor at these angles; it replaces the fixed scarp_w_m (700 m).
    cliff_deg: float = 38.0          # [PH] cap face as drawn. C3's band reads 32 deg drop over width (an average over the band); drawn at 32, detail noise
                                     # flipped rows under the 30 deg mark (methods plan form 3, round 2: 48 rows with no cliff, 14 at 38; C3 12)
    cap_min_share: float = 0.25      # [C3, rough] the cap never thins below this share of the relief (C3's lowest band share 0.27); methods plan form 3
    cap_ease_m: float = 15.0         # [PH] softness of that floor (m)
    min_relief_m: float = 220.0      # [C3, rough] crest relief over the floor eases to this instead of falling to the floor (C3's south 500 m: crest
                                     # about 560 m over a floor about 310-340 m). Without it the ridge fades out south and the crest tracer hooks west (plan form 1)
    relief_ease_m: float = 80.0      # [PH] the ease runs over relief min_relief_m +- this; above it the relief is exactly the straight fall
    cliff_share_lo: float = 0.27     # [C3] cliff drop as a share of the crest's height above the floor: 5 bands 0.27 to 0.61 (median 0.40);
    cliff_share_hi: float = 0.61     # [C3] the share drifts along the ridge (author 2026-11-20, not uniform); lo/hi are its 5th/95th percentiles
    cliff_share_trend_per_km: float = 0.0   # [C3, rough] the share rises this much per km north (C3's cliff is 2.9x stronger north than south;
                                            # 0.08 gives about 0.56 at 1.5 km N and 0.32 at 1.5 km S). Fault-finder fix 2, 2026-11-23
    cliff_deg_pins: tuple = ()       # [C3, rough] (m north of the Patch centre, deg) pins: the cliff is drawn at this angle instead of cliff_deg (its height and the toe stay,
                                     # so a gentler cliff is wider and the apron shorter); C3's middle face is a 25-30 deg slope 250-300 m wide; () = the old field
    cliff_share_scale: tuple = ()    # [C3, rough] (m north of the Patch centre, factor) pins: the cliff share is multiplied by this (linear between pins, smoothed over
                                     # 100 m, held past the ends; give 1.0 at both ends to leave the rest alone). C3's middle face (1000-2100 N) is 100 m wide over
                                     # 30 deg, ours was 160 (fix 9). Empty = off (old field). 2026-11-23
    cliff_share_len_m: float = 1300.0  # [C3] drift bump spacing: C3's east-face slope repeats every 1 to 1.3 km (Explainers/m03-relief6-review-map.md)
    crest_drift_m: float = 23.0      # [C3] slow crest-height drift (std), waves over 1 km; it goes into the cliff, apron top and floor stay (round 4, 2026-11-20)
    crest_drift_len_m: float = 1500.0  # [C3] C3's slow crest rise and fall, about 1.5 km
    crest_heights: tuple = ()        # (m north of the Patch centre, crest height m) pinned along the range; empty = crest_m and crest_fall plus the Seed's drift
                                     # (default). Set, it replaces both and the drift is off (the pins carry the rise and fall). Revise fix 5a, 2026-11-23
    cliff_push: tuple = ()           # [C3, rough] (m north of the Patch centre, m) pins: the whole east face (cliff, apron, rise) moves this far east of the crest,
                                     # the crest stays, and a top falling push_top_slope joins them (C3's north cliff swings NE to 2000 E while its crest stays
                                     # near 1000-1450 E). Linear between pins, smoothed over 100 m, held past the ends. Empty = off (old field). Fix 7, 2026-11-23
    push_top_slope: float = 0.1      # [C3, rough] fall (m per m) of that top towards the pushed cliff (C3 at 3800 N: 816 to 739 m over 640 m)
    bay_m: float = 45.0              # [C3, partly unverified] cliff bays: the cliff top is cut back west by this much per noise std past bay_cut; C3 has 2 bays deeper than 40 m (46, 67 m)
    bay_cut: float = 0.5             # [PH] noise dip (in std) where a bay starts
    bay_len_m: float = 600.0         # [C3, partly unverified] C3's two deep bays sit 620 m apart (round 5, 2026-11-20)
    apron_deg: float = 12.0          # [C3] apron below the cliff: band medians 9 to 17 deg; survey 10 to 15
    # no flat broad top: C3's crest is found by the checker's crest test (20 m drop within 100 m each side) in every sub-window, so its top is not flat
    tor_spacing_m: float = 150.0     # [PH] joint spacing in the cap; one tor block per joint cell; tors sit on the band this wide west of the crest edge
    tor_share: float = 0.2           # [PH] tor height as a share of the cliff height
    # Dip slope (gaps 13, 14, 15). Weak zones (joints and fracture zones, author 2026-11-20): valleys cut along cracks in the sandstone [geology doc A, B];
    # tools steer erosion along weak rock with a hardness mask (procgen-relief research). Soft, and a little low, so erosion finds them. Replace the ledges and the row wobble.
    joint_spacing_m: float = 500.0   # [C3] spurs 460 to 580 m apart along lines 200 to 400 m west of the crest (Explainers/m03-relief5-slope-build.md)
    joint_wavelength_m: float = 680.0   # noise lattice that gives about joint_spacing_m between zone lines (1000 gave 740 m on Seed 42; scaled, then checked by a test)
    joint_stretch: float = 2.0       # [C3] zones run this many times longer across the crest than along it; 2 gives the zone lines C3's valley direction spread
                                     # (p10 to p90 -32 to +35 deg off a right angle to the crest; C3 -54 to +41, 41 % of length over 30 deg; 3 gave 12 %)
    joint_cut: float = 0.8           # [PH] ridged value above which a cell is in a weak zone (1 = the zone's centre line); about a quarter of the band near the crest
    joint_low_m: float = 30.0        # [C3] weak zones start this much lower at the crest (C3's median crest saddle depth, round 4, 2026-11-20), so erosion finds them
    joint_west_m: float = 1200.0     # [C3] zones fade out this far west of the crest (spurs fade into the plain 1 to 1.2 km west)
    joint_east_m: float = 500.0      # [C3] and this far east (C3 crest bumps no longer felt 600 m east)
    west_lobe_m: float = 0.0         # [C3, rough] west-side lobes: the dip slope's profile is shifted east or west by this much per noise std, so its contours
                                     # wander into spurs and re-entrants (C3's west contours wander 123-186 m sd after a straight trend). 0 = off (the old prism). Fix 5b
    west_lobe_len_m: float = 700.0   # [C3, rough] lobe spacing along the crest (C3's spurs and re-entrants 300-800 m across)
    west_lobe_stretch: float = 3.0   # [PH] lobes run this many times longer down the slope than across it
    west_lobe_ramp_m: float = 400.0  # [PH] the shift grows from 0 at the crest to full this far west, so the crest stays put
    spur_offset_m: float = 550.0     # [C3] second spur line at about 800 E, about 550 m west of the crest (north band)
    spur_m: float = 40.0             # [PH] spur height (one thicker bed)
    spur_w_m: float = 120.0          # [PH]
    plain_fall_north_m_per_km: float = 10.0  # [C3 ring, rough] the plain west of the dip slope falls north (west river 328 to 227 m, flowing north)
    # East upland (gap 16): an older hard block east of the floor, cut by valleys, its retreating edge leaving a remnant hill
    up_edge_x_m: float = 3500.0      # [C3] upland edge at the Patch's south edge (m east)
    up_edge_bearing_deg: float = 18.0  # [C3] the edge runs to about 4000 E at 1500 N
    up_h_m: float = 115.0            # [C3] SE corner median height above the floor (461 against 345 m)
    up_relief_share: float = 0.6     # [PH] valleys and spurs vary the height by this share (C3 SE p90 is 180 m above the floor)
    up_grain_deg: float = 150.0      # [C3] bearing of the SE corner's valleys (gradient structure tensor)
    up_valley_m: float = 400.0       # [PH] valley spacing in the upland
    up_ramp_m: float = 300.0         # [PH] width of the upland's edge slope
    hill_h_m: float = 120.0          # [C3] isolated hill: 498 m top on a 380 m base
    hill_r_m: float = 340.0          # [C3] footprint radius (0.36 km2 more than 40 m above its base)
    hill_x_m: float = -1.0           # pinned hill centre, m east (-1 = drawn from the Seed)
    hill_y_m: float = -1.0           # pinned hill centre, m north of the south edge (-1 = Seed)
    hill_stretch: float = 1.0        # north-south length over east-west width (1 = round, the old hill)
    hill_relief_share: float = 0.0   # upland valleys cut into the hill by this share (0 = smooth dome, the old hill)
    hill_bearing_deg: float = 0.0    # bearing of the hill's long axis, clockwise from north (0 = north-south)
    hill_tail: float = 1.0           # [C3, rough] the long axis behind the top (against the bearing) is this share of its half-length, the axis ahead 2 - this:
                                     # over 1, the top sits towards the bearing end with a long gentle tail behind (C3's east hill: top at its NE end). 1 = symmetric (old). Fix 6
    hill_side: float = 1.0           # [C3, rough] the short axis to the right of the bearing (SE for a NE bearing) is this share of its half-width, the left side
                                     # 2 - this: over 1, a steep NW flank and a long gentle SE flank into the upland (C3's east hill). 1 = symmetric (old). Fix 10
    knolls: tuple = ()               # [C3] (m E, m N of the south edge, height m, radius m) bumps on the east ground, like the hill: C3's knolls by the east hill
                                     # at (3700, 2400) and (3900, 2800) that a single dome cannot make (fix 12 review). Empty = off. Fix 14
    hill_shape: float = 2.0          # [C3, rough] the dome is (1 - d^hill_shape)^1.5 over the hill radius: 2 = round top (old); nearer 1 = a sharper, more conical top
    debris_detail_share: float = 0.2  # [PH] detail on the apron and floor, as a share of the bedrock detail: loose debris buries the roughness (survey: "smooth planar skirt")
    dip_shape: float = 2.0           # [PH] west face: 1 = straight; 2 = steepest just under the crest (concave up, so the crest stands out)
    dip_shape_trend_per_km: float = 0.0  # [C3, rough] dip_shape changes this much per km north (C3's dip slope is concave in the south, straight to convex,
                                         # a broad top, in the north). 0 = the same shape everywhere (old). Fix 5c, 2026-11-23
    dip_shape_pins: tuple = ()       # [C3, rough] (m north of the Patch centre, dip_shape) pins; set, they replace dip_shape and its trend (linear between pins,
                                     # smoothed over 200 m, held past the ends, never under 1.0). C3's slope is concave to 3200 N and broad north of it, which a
                                     # straight trend cannot follow (fix 7c). Empty = off (old field). 2026-11-23
    plain_keep: float = None         # fix 8 review: south of this row (m north of the Patch centre) the upland and hill maxima apply only where they rise above the
                                     # floor, so they no longer lift the plain west of the ridge back to floor_m (which undid plain_drop_m and left a trough at the
                                     # dip-slope foot); north of it C3's plain is higher, so the old clamp stays. None = the old field
    dip_crest_ease: tuple = ()       # fix 8 review: (m north of the Patch centre, m) pins: over this many m under the crest the dip slope eases from its power to a
                                     # straight line, so a concave power (dip_shape > 1) no longer puts a step under the crest (slope at the crest = the straight
                                     # line's); () = the old field
    plain_drop_m: float = 0.0        # [C3, rough] the plain west of the dip slope sits this far below floor_m at the Patch centre (0 = old). Fix 5c
    crest_m: float = 650.0           # [C3] crest height at the Patch centre (m)
    crest_fall_m_per_km: float = 120.0  # [C3] crests fall to the south (ridges log: about 850 m north, 500 m south, which is 90; 120 after the first run, see Build notes)
    floor_m: float = 340.0           # [C3] valley floor height at the Patch centre (m)
    floor_fall_m_per_km: float = 15.0   # [C3] valley floors fall to the south
    swing_half_m: float = 800.0      # [C3] length of one half-wave of the crest's sideways swing (C3 half-waves 940 / 800 / 660 m, 0.2 to 3.2 km N). Author 2026-11-20, relief part 10:
                                     # the crest wanders as a sine along the bearing, each swing its own height, bumps on top (replaced the Perlin wander)
    swing_lo_m: float = 33.0         # [C3] smallest swing height (C3's swing tips 51 / 63 / 33 m off the line); each half-wave's height is drawn between lo and hi
    swing_hi_m: float = 63.0         # [C3] largest swing height
    swing_tips: tuple = ()           # (m north of the Patch centre, m east of the line) per swing tip; empty = the Seed draws the swings (default, methods plan Q3).
                                     # C3's own tips live only in C3_PRESET
    crest_bump_m: float = 10.0       # [PH] crest bumps, std. Was 30 [C3, calibrated through the crest tracer, which hid them]; 30 m bumps make a sideways kink
                                     # bigger than C3's (methods plan form 1 sketch: 10 m keeps the largest 300 m step near C3's 140 m)
    crest_bump_len_m: float = 300.0  # [C3] calibrated with crest_bump_m (140 m bumps did not survive the tracer at any size)
    # Fall lines (author 2026-11-20, relief part 11): slopes fall at right angles to the local crest, and the fall lines wander as the crest does.
    # [C3] = 30 steepest-descent lines down C3's dip slope from the crest, 0.2 to 3.2 km N, 40 m smoothing (p10 / median / p90)
    fall_bearing_deg: float = -13.8  # [C3] median bearing of a fall line off the right angle to the crest (negative = turned south; -29.5 / -13.8 / +13.2)
    fall_bearing_sd_deg: float = 16.6  # [C3] spread of that bearing: (p90 - p10) / 2.56
    fall_swing_half_m: float = 530.0   # [C3] median half-wave of a fall line's sideways swing (285 / 530 / 610)
    fall_swing_lo_m: float = 45.0    # [C3] p10 of a fall line's biggest swing; each half-wave's height is drawn between lo and hi
    fall_swing_hi_m: float = 126.0   # [C3] p90
    fall_bump_m: float = 12.0        # [C3] median bumps on a fall line, std (8 / 12 / 20)
    fall_bump_len_m: float = 300.0   # [PH] the crest's bump length
    fall_vary_len_m: float = 3000.0  # [PH] how far along the crest a fall line's bearing, phase and swing heights change. 500 (C3's spur spacing, row 13) made 11 % of cells' fall lines
                                     # cross (1500: 2 %; 3000: 0), so the shortest length tested with no crossing. C3's wider bearing spread comes from valleys merging, which a bend cannot do
    round_m: float = 40.0            # [PH] smoothing so crests are round, not a knife edge
    lip_round_m: float = 0.0         # [C3, rough] the cliff band's top and foot this many m are rounded too: kept sharp, its first cell stood above the rounded crest
                                     # (single-cell spikes, a lip twice C3's 10 m drop over 40 m; fix 11 review). 0 = the old field. Fix 13
    # Step 2, detail
    detail_m: float = 60.0           # [PH] ridged-noise relief: peak-to-valley height of the detail at its largest octave (m)
    detail_len_m: float = 600.0      # [PH] wavelength of the largest detail octave (m)
    detail_octaves: int = 4          # 600 m down to 75 m wavelength; the smallest cannot be under 3 cells = 60 m (Houdini erosion note, research doc)
    warp_m: float = 150.0            # [PH] domain warp distance (m)
    warp_len_m: float = 900.0        # [PH]
    # Hardness
    datum_m: float = 2000.0          # [PH] added to ground height to get the height in the forces section. Only says which rock outcrops at the Patch (2000 puts a crest-height surface at the Silverband top); crests then follow the rock, not this number
    soft_ratio: float = 0.25         # [PH] soft rock erodes this fraction as fast as hard rock; no cited number (research gap F)
    forces: Dials = Dials(dip_deg=25.0, n_thrusts=0)  # option A: no thrust, so one hard-layer edge (crest 1760 m east); other dials at forces defaults (Cameron 2013, placeholders)


# C3 preset (methods plan Q3, author 2026-11-22): the only place C3's own positions live. Today: C3's swing tips, read from C3's slow wave over
# 0.2 to 3.2 km N (author 2026-11-21, "place swings at C3's tips"; Seed-drawn swings matched C3's sizes but not its places, point-by-point 0.08).
# Step 5 adds the upland, hill and spur dials here.
C3_SWING_TIPS = ((-1780.0, 20.8), (-1560.0, -7.2), (-1180.0, 32.9), (-440.0, -63.4), (260.0, 51.2), (720.0, 9.4), (780.0, 9.5), (1180.0, -52.8))
C3_PRESET = Recipe(swing_tips=C3_SWING_TIPS)


def _pins(pins, v, smooth_m):
    """(v, value) pins read at v (m north of the Patch centre): linear between pins, held past the ends, smoothed over smooth_m (sd)."""
    kv, kp = np.array(sorted(pins), float).T
    vv = np.arange(-4000.0, 4000.0 + CELL, CELL)
    return np.interp(v, vv, ndimage.gaussian_filter1d(np.interp(vv, kv, kp), smooth_m / CELL, mode="nearest"))


def soft_floor(a, lo, ease):
    """a, but never below lo: equal to a above lo + ease, lo below lo - ease, a quadratic blend between (smooth, slope 0 to 1)."""
    a, lo = np.asarray(a, float), np.asarray(lo, float)
    return np.where(a >= lo + ease, a, np.where(a <= lo - ease, lo, lo + (a - lo + ease) ** 2 / (4 * ease)))


def nodes(r):
    return CORE + 2 * round(r.margin_m / CELL)


def _grid(r):
    """x, y in metres from the Patch's south-west corner, over the padded grid."""
    n, m = nodes(r), round(r.margin_m / CELL)
    return np.meshgrid((np.arange(n) - m) * CELL, (np.arange(n) - m) * CELL)


def crop(r, z, nodes_=CORE):
    m = round(r.margin_m / CELL)
    return z[m:m + nodes_, m:m + nodes_]


def crest_positions(r):
    """Section x (m east of the Patch's SW corner) of every crest: where hard rock gives way to soft going east at the reference crest height
    (crest_m + datum_m), in Tools/forces. That is the cuesta edge: the hard cap on its west, its scarp over the soft rock to the east. Same for every Seed."""
    x = np.arange(-3000.0, 7000.0, 5.0)
    hard = np.array([kind == "hard" for _, _, kind in PACKAGES])
    pkg = lookup(r.forces, x, np.full_like(x, r.crest_m + r.datum_m))[0]
    h = np.where(pkg < 0, False, hard[np.clip(pkg, 0, None)])
    return x[:-1][h[:-1] & ~h[1:]]


def bend(r, v):
    """East offset (m) of the crest line at v m north of the Patch centre: one straight bearing; the Seed's wander adds the slow wave."""
    return v * np.tan(np.radians(r.crest_bearing_deg))


def crest_line(r, v, rng=None):
    """Crest x (m east of the Patch's SW corner) at v m north of the Patch centre: the hard edge swept along the bend, plus the Seed's wander.
    The swings come from the Seed's own stream (_swings); rng only spends the old wander draw, so generate's later draws stay as they were."""
    rng = np.random.default_rng(r.seed) if rng is None else rng
    _wobble(rng, v, 1000.0)    # spent draw: was the Perlin wander, kept so warp and detail keep their draws
    return r.crest_x_m + bend(r, v) + _wave(r, v)


def _wave(r, v):
    """Swings plus bumps, less their own straight-line fit over C3's window (0.2 to 3.2 km N, v -1800 to 1200), so crest_x_m and crest_bearing_deg
    stay the line fit's place and bearing whatever the Seed draws."""
    f = lambda u: _swings(r, u) + r.crest_bump_m * _drift(r, 13, u, r.crest_bump_len_m)
    u = np.arange(-1800.0, 1200.0 + CELL, CELL)
    return f(v) - np.polyval(np.polyfit(u, f(u), 1), v)


def _swings(r, v):
    """The crest's sideways swing at v m north of the Patch centre: a sine along the bearing, half-waves swing_half_m long, alternating east and west,
    each with its own height drawn between swing_lo_m and swing_hi_m. The Seed's own stream (seed, 12) draws where the swings fall and their heights.
    With swing_tips set, a half-cosine runs from tip to tip instead (a sine between a crest and a trough), held flat past the end tips."""
    if r.swing_tips:
        kv, kx = np.array(r.swing_tips).T
        v = np.asarray(v, float)
        i = np.clip(np.searchsorted(kv, v) - 1, 0, len(kv) - 2)
        s = np.clip((v - kv[i]) / (kv[i + 1] - kv[i]), 0.0, 1.0)
        return kx[i] + (kx[i + 1] - kx[i]) * (1.0 - np.cos(np.pi * s)) / 2.0
    rng = np.random.default_rng((r.seed, 12))
    phase = rng.uniform(0.0, 2.0 * r.swing_half_m)
    h = rng.uniform(r.swing_lo_m, r.swing_hi_m, 256)
    t = (np.asarray(v, float) + 20000.0 + phase) / r.swing_half_m       # +20 km keeps t positive across Patch and margin
    k = np.floor(t).astype(int)
    return np.where(k % 2, -1.0, 1.0) * h[k % 256] * np.sin(np.pi * (t - k))


SMOOTH1D_STD = 0.264   # noise.smooth1d's long-run std (20 draws over 200 km at a 500 m wavelength)
PERLIN_STD = 0.305     # noise.perlin's std


def _fall_wander(r, t, n):
    """Sideways offset (m, along the crest, + north) n m down the dip slope of the fall line that leaves the crest at t (m along the bearing),
    built as the crest's own wander (author 2026-11-20, part 11): a bearing off the right angle, a sine swing (half-waves fall_swing_half_m long,
    alternating, each its own height between lo and hi) and bumps. Bearing, phase and heights change smoothly along the crest over fall_vary_len_m,
    so neighbouring fall lines stay alike. 0 at the crest. Own streams (seed, 14) and (seed, 15)."""
    rng = np.random.default_rng((r.seed, 14))
    unit = lambda: noise.smooth1d(rng, t, r.fall_vary_len_m) / SMOOTH1D_STD
    bearing = np.radians(r.fall_bearing_deg + r.fall_bearing_sd_deg * unit())
    phase = 2.0 * r.fall_swing_half_m * special.ndtr(unit())
    h = np.stack([r.fall_swing_lo_m + (r.fall_swing_hi_m - r.fall_swing_lo_m) * special.ndtr(unit()) for _ in range(8)])

    def swing(m):
        s = (m + phase) / r.fall_swing_half_m
        k = np.floor(s).astype(int)
        return np.where(k % 2, -1.0, 1.0) * np.take_along_axis(h, (k % 8)[None], 0)[0] * np.sin(np.pi * (s - k))

    grads = noise._gradients(np.random.default_rng((r.seed, 15)))
    bump = lambda m: noise.perlin(t / r.fall_bump_len_m, m / r.fall_bump_len_m, grads) / PERLIN_STD
    return n * np.tan(bearing) + swing(n) - swing(0.0) + r.fall_bump_m * (bump(n) - bump(0.0))


def frame(r, x, y, cl):
    """Per cell (padded grid): u, m from the crest at right angles to it (east +), and vz, the row (m north of the Patch centre) of the crest point
    its fall line leaves from (author 2026-11-20, part 11: slopes fall at right angles to the local crest, not along rows; an east-west u copied
    each crest bump straight down the whole dip slope as bars). On the west (dip) side the cell is first moved along the crest by the fall-line
    wander, so what runs down the slope bends as C3's spurs and valleys do; the east side stays straight (C3's apron gullies, c3-features row 11).
    vz is read on the straight bearing line, so neighbouring cells never take their section from far-apart crest points (no seams)."""
    s = np.linspace(0, len(cl) - 1, (len(cl) - 1) * 10 + 1)
    line = np.c_[np.interp(s, np.arange(len(cl)), cl), np.interp(s, np.arange(len(cl)), y[:, 0])]   # the crest every 2 m
    tree = cKDTree(line)
    dist = lambda px, py: tree.query(np.c_[px.ravel(), py.ravel()], workers=-1)[0].reshape(px.shape)   # all cores: 400-draw gate bands call this 800 times
    side = lambda px, py: np.sign(px - np.interp(py, line[:, 1], line[:, 0]))
    th = np.radians(r.crest_bearing_deg)
    t = (x - r.crest_x_m) * np.sin(th) + (y - 2000.0) * np.cos(th)
    w = _fall_wander(r, t, np.maximum(-side(x, y) * dist(x, y), 0.0))
    px, py = x - w * np.sin(th), y - w * np.cos(th)
    return side(px, py) * dist(px, py), (t - w) * np.cos(th)


def along(Z, v, vz):
    """zones() column arrays (one value per row at v) read at each cell's crest point vz."""
    return {k: (np.interp(vz, v, a[:, 0]) if np.ndim(a) == 2 and a.shape[0] == len(v) else a) for k, a in Z.items()}


@functools.lru_cache
def _window_std(wavelength_m):
    """noise.smooth1d's standard deviation as C3 was measured: over 0.2 to 3.2 km north, after a straight-line fit (mean of 200 draws).
    Less than its long-run 0.26, and less the longer the wavelength (0.21 at 600 m, 0.14 at 1500 m). Divide by it so a [C3] dial is that std."""
    t = np.arange(200.0, 3200.0, CELL)
    s = [noise.smooth1d(np.random.default_rng(k), t + 100.0 * k, wavelength_m) for k in range(200)]
    return float(np.mean([(n - np.polyval(np.polyfit(t, n, 1), t)).std() for n in s]))


def _wobble(rng, v, wavelength_m):
    """smooth1d at v, minus its straight-line fit over the Patch, over _window_std: C3's numbers were measured after a straight-line fit, and its
    straight part is already in the [C3] trend dials (crest_m, crest_fall, bend, the share band), so the noise adds only the wobble. One draw from rng."""
    v = np.asarray(v, float)
    t = np.arange(-2000.0, 2000.0 + CELL, CELL)                                   # the Patch
    n = noise.smooth1d(rng, np.concatenate([v.ravel(), t]), wavelength_m)
    a, b = np.polyfit(t, n[v.size:], 1)
    return (n[:v.size].reshape(v.shape) - (a * v + b)) / _window_std(wavelength_m)


def _drift(r, stream, v, wavelength_m):
    """Slow 2-octave wobble along the ridge (_wobble) from the Seed's own stream (seed, stream)."""
    return _wobble(np.random.default_rng((r.seed, stream)), v, wavelength_m)


def _zone_rng(r):
    """The Seed's second stream, for the zone rules only, so the original draws (wander, wobble, warp, detail) stay as they were.
    Draw order: a spent draw (was the lobe phase, lobes removed 2026-11-20), upland edge wander, hill place (2), upland valleys, tor joints."""
    return np.random.default_rng((r.seed, 7))


def zones(r, v):
    """Per row at v m north of the Patch centre (1-D): the numbers the profile is drawn from. cl crest x; crest, floor and plain heights;
    cliff height; wc cliff width and wa apron width, both from the angles; bay = how far the cliff top is cut back west (the apron widens by as much,
    its toe stays); top = broad-top width (0, kept as a seam). Same numbers for base and section.
    Not uniform along the ridge (author 2026-11-20): the cliff share drifts, and the crest-height drift goes into the cliff, so the apron top and floor stay put."""
    v = np.asarray(v, float)
    crest = r.crest_m + r.crest_fall_m_per_km * v / 1000
    if r.crest_heights:
        kv, kh = np.array(sorted(r.crest_heights), float).T
        vv = np.arange(-4000.0, 4000.0 + CELL, CELL)                             # smoothed over 200 m (sd): a kink at a pin ran down the dip slope as a straight ridge
        crest = np.interp(v, vv, ndimage.gaussian_filter1d(np.interp(vv, kv, kh), 200.0 / CELL, mode="nearest"))
    floor = r.floor_m + r.floor_fall_m_per_km * v / 1000
    relief = soft_floor(crest - floor, r.min_relief_m, r.relief_ease_m)          # the ridge carries on at its low end (plan form 1)
    share = (r.cliff_share_lo + r.cliff_share_hi) / 2 + (r.cliff_share_hi - r.cliff_share_lo) / 2 * _drift(r, 9, v, r.cliff_share_len_m) / 1.645   # lo/hi = p5/p95
    share = np.clip(share + r.cliff_share_trend_per_km * v / 1000, 0.15, 0.8)
    if r.cliff_share_scale:
        share = share * _pins(r.cliff_share_scale, v, 100.0)
    apron_top = floor + (1 - share) * relief
    cliff = np.maximum(share * relief + (0.0 if r.crest_heights else r.crest_drift_m) * _drift(r, 10, v, r.crest_drift_len_m), 1.0)
    crest = apron_top + cliff
    # The cap never thins below cap_min_share of the relief (plan form 3: the two drifts took the cliff to 1 m at 2.6 km N). The crest stays; the
    # apron top drops to meet the thicker cliff (profile reads it as crest - cliff), and the toe below stays put
    cliff = soft_floor(cliff, r.cap_min_share * relief, r.cap_ease_m)
    bay = r.bay_m * np.maximum(-_drift(r, 11, v, r.bay_len_m) - r.bay_cut, 0)
    push = np.zeros_like(v)
    if r.cliff_push:
        kv, kp = np.array(sorted(r.cliff_push), float).T
        vv = np.arange(-4000.0, 4000.0 + CELL, CELL)
        push = np.interp(v, vv, ndimage.gaussian_filter1d(np.interp(vv, kv, kp), 100.0 / CELL, mode="nearest"))
    # The toe stays on the smooth line the middle share gives; the share and height drifts only move the cliff-apron break (author 2026-11-21:
    # step 3's 500 m toe lobes came from the apron taking all of (1 - share); same rule as bays, "a bay widens the apron, its toe stays")
    sm = (r.cliff_share_lo + r.cliff_share_hi) / 2
    wc = cliff / np.tan(np.radians(_pins(r.cliff_deg_pins, v, 100.0) if r.cliff_deg_pins else r.cliff_deg))
    toe = relief * (sm / np.tan(np.radians(r.cliff_deg)) + (1 - sm) / np.tan(np.radians(r.apron_deg)))
    wa = np.maximum(toe - wc, CELL) + bay
    return {"cl": crest_line(r, v), "crest": crest, "floor": floor, "plain": r.floor_m - r.plain_drop_m - r.plain_fall_north_m_per_km * v / 1000,
            "dip_shape": np.maximum(_pins(r.dip_shape_pins, v, 200.0) if r.dip_shape_pins else r.dip_shape + r.dip_shape_trend_per_km * v / 1000, 1.0),   # under 1 the slope is endless at the toe (a wall, review 5c)
            "cliff": cliff, "wc": wc, "wa": wa, "bay": bay, "push": push, "top": np.zeros_like(cliff), "ease": _pins(r.dip_crest_ease, v, 100.0) if r.dip_crest_ease else np.zeros_like(cliff),
            "eup": _pins(r.east_up_pins, v, 200.0) if r.east_up_pins else np.full_like(cliff, r.east_up_m)}


def profile(r, u, Z):
    """Height across the ridge, u = m east of the crest edge, Z = zones() as column arrays. West to east: plain, dip slope, broad top, cliff,
    apron (to the floor), then a gentle rise. A bay starts the cliff bay m west, cutting into the dip slope (the lower of the two wins)."""
    c, f = Z["crest"], Z["floor"]
    t = np.clip(1 + (u + Z["top"]) / r.dip_w_m, 0, 1)
    w = t ** (Z["dip_shape"] if r.dip_shape_trend_per_km or r.dip_shape_pins else r.dip_shape)   # scalar power when off: bit-identical to the old field
    if r.dip_crest_ease:
        e = np.maximum(Z["ease"], 1.0)
        w = w + (t - w) * np.clip((u + Z["top"] + e) / e, 0, 1) ** 2 * (Z["ease"] >= 1.0)
    west = Z["plain"] + (c - Z["plain"]) * w
    s = u + Z["bay"] - Z["push"]                                                  # m east of the cliff top
    if r.cliff_push:                                                              # fix 7: a falling top from the crest to the pushed cliff; east of it all is lowered by its drop
        c = c - r.push_top_slope * np.clip(u, 0, Z["push"])
        s = np.maximum(s, 0)
    cliff = c - Z["cliff"] * s / Z["wc"]
    apron = c - Z["cliff"] - np.maximum(c - Z["cliff"] - f, 0) * (s - Z["wc"]) / Z["wa"]   # max 0: south of about v = -2.8 km the crest is below the floor; without it the apron climbed east to 5 km (fixed 2026-11-20)
    east = np.maximum(np.maximum(np.where(s < Z["wc"], cliff, apron), f), f + Z["eup"] * np.clip((s - Z["wc"] - Z["wa"]) / r.east_up_len_m, 0, 1) ** r.east_up_shape)
    return np.where(u < -Z["top"], np.minimum(west, east), np.where(u < 0, np.minimum(Z["crest"], east), east))


def _trend(r, n):
    """Step 1's section from the trend dials only (author 2026-11-20, Q3): crest_m at crest_x_m, the middle cliff share, no bay, no drift, no fall.
    Picture only: the returned field does not use it. n rows, as column arrays like _col."""
    share = (r.cliff_share_lo + r.cliff_share_hi) / 2
    rel = r.crest_m - r.floor_m
    Z = {"cl": r.crest_x_m, "crest": r.crest_m, "floor": r.floor_m, "plain": r.floor_m, "dip_shape": r.dip_shape, "cliff": share * rel, "bay": 0.0, "push": 0.0, "top": 0.0, "ease": 0.0, "eup": r.east_up_m,
         "wc": share * rel / np.tan(np.radians(r.cliff_deg)), "wa": (1 - share) * rel / np.tan(np.radians(r.apron_deg))}
    return {k: np.full((n, 1), val) for k, val in Z.items()}


def _col(Z, n=None):
    """zones() values as column arrays (one per row), or the centre row's values repeated n times."""
    return {k: (np.full(n, a[len(a) // 2]) if n else a)[:, None] for k, a in Z.items()}


def upland_edge(r, v):
    """x (m east) of the east upland's edge at v m north of the Patch centre: a straight line [C3] plus the Seed's wander (second stream, draw 2)."""
    rng = _zone_rng(r)
    rng.uniform()
    v = np.asarray(v, float)
    return r.up_edge_x_m + (v + 2000.0) * np.tan(np.radians(r.up_edge_bearing_deg)) + 120.0 * noise.smooth1d(rng, v, 1500.0)  # [PH] 120 m wander over 1.5 km


def hill_place(r):
    """(x, y) of the remnant hill: 300 to 900 m west of the upland edge, anywhere from 500 to 3500 m north (second stream, draws 3, 4) [PH]."""
    rng = _zone_rng(r)
    rng.uniform(); noise.smooth1d(rng, np.zeros(1), 1.0)
    v, off = rng.uniform(-1500.0, 1500.0), rng.uniform(300.0, 900.0)
    hx, hy = float(upland_edge(r, v)) - off, v + 2000.0
    return (r.hill_x_m if r.hill_x_m >= 0 else hx), (r.hill_y_m if r.hill_y_m >= 0 else hy)


def hill_dist(r, dx, dy):
    """Distance from the hill centre in hill radii units: the long axis (bearing hill_bearing_deg) is hill_stretch times the short one."""
    assert 0 < r.hill_tail < 2 and 0 < r.hill_side < 2, "hill_tail and hill_side must be in (0, 2): the other end or side is 2 - the dial"
    b = np.radians(r.hill_bearing_deg)
    al = dx * np.sin(b) + dy * np.cos(b)                                          # along the long axis, + towards the bearing
    ac = dx * np.cos(b) - dy * np.sin(b)                                          # across it, + to the right of the bearing
    if r.hill_side != 1.0:
        ac = ac / np.where(ac > 0, r.hill_side, 2.0 - r.hill_side)
    return np.hypot(ac, al / (r.hill_stretch * np.where(al < 0, r.hill_tail, 2.0 - r.hill_tail)))


def upland_mask(r, x, y):
    """True on the east upland block and the remnant hill: older hard rock (hardness 1)."""
    hx, hy = hill_place(r)
    return (x > upland_edge(r, y[:, 0] - 2000.0)[:, None] + 0.5 * r.up_ramp_m) | (hill_dist(r, x - hx, y - hy) < 0.7 * r.hill_r_m)


def blocks(rng, x, y, s):
    """Joint blocks: cell (Worley) noise on a jittered grid of spacing s; 0 on a joint, 1 well inside a block (F2 - F1 distance)."""
    gx, gy = np.floor(x / s).astype(int), np.floor(y / s).astype(int)
    ox, oy = gx.min() - 1, gy.min() - 1
    jit = rng.uniform(0.15, 0.85, (2, gy.max() - oy + 2, gx.max() - ox + 2))
    f1, f2 = np.full(x.shape, np.inf), np.full(x.shape, np.inf)
    for dy in (-1, 0, 1):
        for dx in (-1, 0, 1):
            cx, cy = gx + dx, gy + dy
            d = np.hypot(x - (cx + jit[0, cy - oy, cx - ox]) * s, y - (cy + jit[1, cy - oy, cx - ox]) * s)
            f2 = np.minimum(f2, np.maximum(f1, d))
            f1 = np.minimum(f1, d)
    return np.clip((f2 - f1) / (0.35 * s), 0, 1) ** 0.5


def joints(r, x, y, Z):
    """Weak zones (joints, fracture zones) per cell: 0 outside, rising to 1 on a zone's centre line at the crest, fading to 0 joint_west_m west and
    joint_east_m east of it. Drawn in the crest's own directions (a across it, s along it, turned by the local bend), stretched across the crest and
    snaking (one octave of ridged noise: its lines are the zero lines of Perlin noise), so valleys cut along them cross the crest roughly at right angles but wander. Own Seed stream (seed, 8)."""
    a = x - Z["cl"]
    th = np.arctan(ndimage.gaussian_filter1d(np.gradient(Z["cl"][:, 0], CELL), 10.0, mode="nearest"))[:, None]   # local crest bearing, smoothed over 200 m so the 300 m crest bumps don't turn the joints
    s = (y[:, :1] - 2000.0) + a * np.sin(th) * np.cos(th)                         # distance along the crest of the cell's foot point
    d = noise.ridged(np.random.default_rng((r.seed, 8)), a / r.joint_stretch, s, r.joint_wavelength_m, 1)
    env = np.clip(np.where(a < 0, 1 + a / r.joint_west_m, 1 - a / r.joint_east_m), 0, 1)
    return np.clip((d - r.joint_cut) / (1 - r.joint_cut), 0, 1) * env


def zone_detail(r, x, y, Z, z, push=None):
    """Step 1b, the zones around the ridge: weak zones (joints) and the spur, tors on the broad top, east upland and remnant hill. Returns the new z."""
    rng = _zone_rng(r)
    rng.uniform(); noise.smooth1d(rng, np.zeros(1), 1.0); rng.uniform(); rng.uniform()   # spend draws 1 to 4 (see _zone_rng)
    u = x - Z["cl"]
    z = z - r.joint_low_m * joints(r, x, y, Z)
    z = z + r.spur_m * np.exp(-((u + r.spur_offset_m) / r.spur_w_m) ** 2)
    th = np.radians(r.up_grain_deg)
    d = noise.ridged(rng, (x * np.sin(th) + y * np.cos(th)) / 3.0, x * np.cos(th) - y * np.sin(th), r.up_valley_m, 3)  # valleys stretched 3x along the grain
    ramp = np.clip((x - upland_edge(r, y[:, 0] - 2000.0)[:, None]) / r.up_ramp_m, 0, 1)
    up = r.up_h_m * (1 + r.up_relief_share * d) * ramp
    z = np.where((up > 0) | (y >= 2000.0 + r.plain_keep), np.maximum(z, Z["floor"] + up), z) if r.plain_keep is not None else np.maximum(z, Z["floor"] + up)
    hx, hy = hill_place(r)
    hill = r.hill_h_m * (1 + r.hill_relief_share * d) * np.clip(1 - (hill_dist(r, x - hx, y - hy) / r.hill_r_m) ** r.hill_shape, 0, 1) ** 1.5
    z = np.where((hill > 0) | (y >= 2000.0 + r.plain_keep), np.maximum(z, Z["floor"] + hill), z) if r.plain_keep is not None else np.maximum(z, Z["floor"] + hill)
    for kx, ky, kh, kr in r.knolls:
        z = z + kh * np.clip(1 - np.hypot(x - kx, y - ky) ** 2 / kr ** 2, 0, 1) ** 2
    s = u + Z["bay"] - (Z["push"] if push is None else push)                      # m east of the cliff top (push read at the crest point, as profile does)
    on_top = np.clip(1 + s / r.tor_spacing_m, 0, 1) * (s < 0)                     # strongest at the cliff top, gone tor_spacing_m west
    return z - r.tor_share * Z["cliff"] * (1 - blocks(rng, x, y, r.tor_spacing_m)) * on_top   # joints weather down; block tops keep the crest height


def west_lobes(r, u, vz):
    """Shift (m) of the dip slope's profile per cell, west of the crest only: low-frequency noise stretched down the slope, from its own stream (seed, 16),
    0 at the crest and full west_lobe_ramp_m west of it. Fix 5b (revise, 2026-11-23); west_lobe_m = 0 returns 0 (the old field)."""
    if r.west_lobe_m == 0:
        return 0.0
    grads = noise._gradients(np.random.default_rng((r.seed, 16)))
    n = noise.perlin(vz / r.west_lobe_len_m, u / (r.west_lobe_len_m * r.west_lobe_stretch), grads) / PERLIN_STD
    return r.west_lobe_m * n * np.clip(-u / r.west_lobe_ramp_m, 0, 1)


def base(r, rng, stages=None):
    """Step 1, option A. Returns (z, x, y) on the padded grid. stages (dict): filled with the steps for pictures: 'ramp' (straight ridge, level crest, from the trend dials only),
    'bend' (plus bend and Seed wander), 'fall' (plus crest fall south), 'round' (smoothed), 'zones' (weak zones, spur, tors,
    east upland, remnant hill: the returned z)."""
    x, y = _grid(r)
    v = y[:, 0] - 2000.0
    crest_line(r, v, rng); noise.smooth1d(rng, v, 1.0)      # draw 1 wander (zones() redraws it); draw 2 spent: was the row wobble (removed 2026-11-20), kept so warp and detail keep their draws
    Z = _col(zones(r, v))
    u, vz = frame(r, x, y, Z["cl"][:, 0])
    Zf = along(Z, v, vz)
    z = profile(r, u + west_lobes(r, u, vz), Zf)
    if stages is not None:
        Z0 = _col(zones(r, v), len(v))
        stages["ramp"] = profile(r, x - r.crest_x_m, _trend(r, len(v)))
        stages["bend"] = profile(r, u, along({**Z0, "cl": Z["cl"]}, v, vz))
        stages["fall"] = z
    zr = ndimage.gaussian_filter(z, r.round_m / CELL, mode="nearest")
    s = u + Zf["bay"] - Zf["push"]
    z = np.where((s >= r.lip_round_m) & (s <= Zf["wc"] - r.lip_round_m), z, zr)        # the cliff band keeps its edge: hard cap breaks clean, it does not round (C3 keeps a 30 deg cliff even where it is 50 m high)
    if stages is not None:
        stages["round"] = z
    z = zone_detail(r, x, y, Z, z, Zf["push"] if r.cliff_push else None)
    if stages is not None:
        stages["zones"] = z
    return z, x, y


def generate(r, stages=None):
    """Returns the padded height (m, row 0 = south). Same Recipe, same array. stages: see base; adds 'detail' (the returned array)."""
    rng = np.random.default_rng(r.seed)
    z, x, y = base(r, rng, stages)
    xw, yw = noise.warp(rng, x, y, r.warp_m, r.warp_len_m)
    d = noise.ridged(rng, xw, yw, r.detail_len_m, r.detail_octaves)
    z = z + 0.5 * r.detail_m * d * debris_weight(r, x, y)
    if stages is not None:
        stages["detail"] = z
    return z


def debris_weight(r, x, y):
    """1 on bedrock, debris_detail_share on the apron and floor (east of the cliff foot, off the upland), blended over 100 m."""
    Z = _col(zones(r, y[:, 0] - 2000.0))
    s = x - Z["cl"] + Z["bay"] - Z["push"]
    if r.cliff_push:                                                              # fix 7 review: read the pushed foot where profile puts it (frame u, push at the crest point)
        u, vz = frame(r, x, y, Z["cl"][:, 0])
        s = u + Z["bay"] - np.interp(vz, y[:, 0] - 2000.0, Z["push"][:, 0])
    deb = np.clip((s - Z["wc"]) / 100.0, 0, 1) * (1 - np.clip((x - upland_edge(r, y[:, 0] - 2000.0)[:, None]) / r.up_ramp_m, 0, 1))
    return 1 - (1 - r.debris_detail_share) * deb


def crest_cells(r, z201):
    """Crest line inside the Patch: per row, the highest cell within 250 m of crest_line (which already holds the Seed's wander).
    Returns (rows, cols) index arrays into the Patch crop z201 (row 0 = south)."""
    rows = np.arange(z201.shape[0])
    c = crest_line(r, rows * CELL - 2000.0) / CELL
    w = int(250 / CELL)
    lo = np.clip(np.round(c).astype(int) - w, 0, z201.shape[1] - 2 * w - 1)
    cols = lo + np.array([z201[i, l:l + 2 * w + 1].argmax() for i, l in zip(rows, lo)])
    return rows, cols


def crest_hard_share(r, z201):
    """Share of crest-line cells that sit on hard rock, hardness read at each cell's own height."""
    rr, cc = crest_cells(r, z201)
    return float((hardness(r, z201, margin_m=0)[rr, cc] == 1.0).mean())


def hardness(r, height, margin_m=None):
    """Hardness per cell, hard rock 1.0 and soft rock soft_ratio, from Tools/forces lookup at each cell's CURRENT height.
    height is a padded-grid array (default) or, with margin_m=0, a Patch-sized crop; row 0 = south. Call again as erosion lowers the ground.
    Cells whose section point lies outside the stack count as soft (loose or eroded cover)."""
    pkg = package(r, height, margin_m)
    hard = np.array([kind == "hard" for _, _, kind in PACKAGES])
    h = np.where(pkg < 0, r.soft_ratio, np.where(hard[np.clip(pkg, 0, None)], 1.0, r.soft_ratio))
    k = round((r.margin_m if margin_m is None else margin_m) / CELL)
    x = (np.arange(height.shape[1]) - k)[None, :] * CELL
    y = (np.arange(height.shape[0]) - k)[:, None] * CELL
    xb, yb = np.broadcast_to(x, height.shape), np.broadcast_to(y, height.shape)
    h = np.where(joints(r, xb, yb, _col(zones(r, y[:, 0] - 2000.0))) > 0, r.soft_ratio, h)   # weak zones are soft
    return np.where(upland_mask(r, xb, yb), 1.0, h)


def package(r, height, margin_m=None):
    """Package index (-1 outside the stack) per cell, for pictures."""
    xs, plunge = section(r, height.shape, margin_m)
    return lookup(r.forces, xs, height + r.datum_m + plunge)[0]


def section(r, shape, margin_m=None):
    """Where each cell sits in the forces section: (x, height offset). x: its distance east of the crest line plus the hard edge's x, so the rock
    bends and wanders with the crest. Offset: the fold plunge (author 2026-11-20; approved geometry Q3, 'gentle south plunge' of the Wartook Syncline
    in the deformation research), the layers dropping south at the crest-fall rate, so the crest stays on the hard edge."""
    k = round((r.margin_m if margin_m is None else margin_m) / CELL)
    x = (np.arange(shape[1]) - k) * CELL
    v = (np.arange(shape[0]) - k) * CELL - 2000.0
    Z = zones(r, v)
    xs = x[None, :] - (Z["cl"] - crest_positions(r)[0] + cap_shift(r, Z))[:, None]
    return xs, np.broadcast_to(-(r.crest_fall_m_per_km * v / 1000)[:, None], shape)


def cap_shift(r, Z):
    """How far (m) the rock is moved east under the crest so the hard/soft contact (dipping west at the forces dip) meets the cliff foot:
    the cliff is hard cap, the apron sits on the soft rock below it (gap 7). Per row."""
    return Z["wc"] + Z["cliff"] / np.tan(np.radians(r.forces.dip_deg))


def write_png(z201, folder, r, hmax=1000.0):
    """16-bit PNG as Tools/data/ridges_out/best/heightfield.png: 201 x 201, row 0 = south, value = h / hmax * 65535, with a json beside it."""
    from PIL import Image
    folder = Path(folder)
    folder.mkdir(parents=True, exist_ok=True)
    assert z201.min() >= 0 and z201.max() <= hmax, (z201.min(), z201.max())
    Image.fromarray(np.round(z201 / hmax * 65535).astype(np.uint16)).save(folder / "heightfield.png")
    (folder / "heightfield.json").write_text(json.dumps({
        "size_m": 4000.0, "samples": CORE, "cell_m": CELL, "hmax_m": hmax, "png_value": "h/hmax*65535",
        "heights": "metres above sea level (the Patch's own datum, not the valley floor)", "row0": "y=0 (south)", "seed": r.seed}, indent=1) + "\n")


def shape_rows(r, z):
    """Schema shape rows for the Patch crop: strike, asymmetry, crest heights (Tools/landforms check on the north-up 201 grid, as ridges did)."""
    sys.path.insert(0, str(TOOLS))
    import ridges.c3ref  # noqa: F401  puts Tools/landforms on the path
    import check
    summary, ok = check.check_field(np.flipud(z), f"relief_gen_seed{r.seed}")
    keys = ("strike_deg", "asymmetry", "against_dip_median_slope_deg", "with_dip_median_slope_deg",
            "crest_height_min_m", "crest_height_median_m", "crest_height_max_m")
    return {k: (summary["attributes"]["E1"][k], ok[k]) for k in keys}


def sheet_section(r, z201, folder, label="before erosion"):
    """Picture: east-west cross-section through the middle with the rock under the ground coloured by package (forces lookup at the ground height)."""
    import matplotlib.patches as mp
    import matplotlib.pyplot as plt
    from matplotlib.colors import ListedColormap
    from ridges import pictures as pic
    ground = z201[CORE // 2]
    xs = np.arange(CORE) * CELL
    zz = np.arange(250.0, 960.0, 5.0)
    xg, zg = np.meshgrid(xs, zz)
    pkg = package(r, zg, margin_m=0).astype(float)
    pkg = np.where(zg > ground[None, :], np.nan, pkg)
    cols = ["#7a4b2a", "#e8d9a8", "#c0562c"]  # Red Man Bluff hard, Silverband soft, Mount Difficult hard; grey outside the stack
    fig, ax = plt.subplots(figsize=(4.8, 2.6))
    fig.subplots_adjust(left=0.1, right=0.98, bottom=0.3, top=0.86)
    fig.suptitle(f"Rock under the ground, E-W through the middle (Seed {r.seed}, {label})", fontsize=7, x=0.02, ha="left")
    ax.imshow(np.ma.masked_invalid(pkg), origin="lower", extent=[0, 4000, 250, 960], aspect="auto",
              cmap=ListedColormap(["#999999"] + cols), vmin=-1, vmax=2, interpolation="nearest")
    ax.plot(xs, ground, color="k", lw=0.8)
    ax.set_xlabel("east (m)", fontsize=5.5, labelpad=1); ax.set_ylabel("height (m)", fontsize=5.5, labelpad=1)
    ax.tick_params(labelsize=5.5, length=2, pad=1)
    names = [f"{n} ({k})" for n, _, k in PACKAGES]
    ax.legend(handles=[mp.Patch(color=c, label=n) for c, n in zip(cols, names)], fontsize=5.5, frameon=False, loc="upper center",
              bbox_to_anchor=(0.5, -0.2), ncol=3)
    return pic._save(fig, folder, "1_section")


SEEDS = (42,)  # author 2026-11-20: Seed 42 only until it matches C3 (was 42, 1337, 2026)


def main():
    """Writes Tools/data/relief_out/generator/: per Seed a PNG, json and shape rows; for Seed 42 the pictures."""
    sys.path.insert(0, str(TOOLS))
    import ridges.c3ref as c3ref
    from ridges import pictures as pic
    out = TOOLS / "data" / "relief_out" / "generator"
    rows, shares = {}, {}
    for s in SEEDS:
        r = Recipe(seed=s)
        z = crop(r, generate(r))
        write_png(z, out / f"seed_{s}", r)
        rows[s] = shape_rows(r, z)
        shares[s] = crest_hard_share(r, z)
        if s == 42:
            pic.sheet_compare(z, np.flipud(c3ref.load_c3()), out, "Seed 42, before erosion")
            sheet_section(r, z, out)
    (out / "shape_rows.json").write_text(json.dumps({str(s): {k: {"value": v, "pass": bool(p)} for k, (v, p) in rows[s].items()} for s in rows}, indent=1) + "\n")
    (out / "crest_hard_share.json").write_text(json.dumps({str(s): round(v, 3) for s, v in shares.items()}, indent=1) + "\n")
    print("crest cells on hard rock:", {s: round(v, 3) for s, v in shares.items()})
    for k in rows[42]:
        print(f"{k:32s}" + "".join(f"{rows[s][k][0]!s:>10.8} {'pass' if rows[s][k][1] else 'FAIL':>5}" for s in SEEDS))


if __name__ == "__main__":
    main()
