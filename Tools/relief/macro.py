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
(seed, 10) SE spurs, (seed, 13-14) gully warps, (seed, 17) E1 east range spurs; (seed, 15) Form 3 dip valleys (unused Form 2 to Form 3).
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
    #   (dip_valleys False only)
    dip_valleys: bool = True             # Form 3 (2026-11-30): 5-7 discrete seeded valleys (_dip_valleys, stream 15) replace the periodic
    #   gully field; False = the old macro bit for bit. On since form 3 try 6 passed (ruling 29, 2026-12-02)
    # Apron and central valley (author 2026-11-24)
    apron_width_north_m: float = 900.0   # scarp toe to thalweg, north edge (author: 800-1000 m)
    apron_width_south_m: float = 250.0   # south edge (author: 200-300 m)
    apron_step_ripple_m: float = 6.0     # tilted bedrock steps across the southern apron (author: 5-8 m)
    valley_converge_slope_deg: float = 2.5   # both sides fall into the thalweg at least this steeply (real metres)
    apron_reach_south_share: float = 0.55   # F2: the apron reaches the floor at this share of toe-to-thalweg width in the south (1.0 in
    #   the north), same toe height, so steeper at the toe then a flat strip to the trunk [fitted by eye to C3's south section]
    face_width_smooth_m: float = 600.0   # F3: face widths use the lobe smoothed this much, so tall lobes get steeper, not wider, and the
    #   apron top runs parallel to the crest (author 2026-11-28 "42 moves in and out, especially at the top of the apron"); 0 = old
    east_floor_slope_deg: float = 0.3    # F1: the floor east of the thalweg, before the east upland rise [fitted to C3 middle-third
    #   section, ~1 deg; author 2026-11-28 "more to match on the apron and ravine"]; was valley_converge_slope_deg
    valley_grade_m_per_km: float = 15.0  # thalweg falls this much per km southward
    ravine_depth_m: float = 3.0          # P1 (author 2026-11-28 "ravine floors are largely different"): was 18, a cut trough; C3 is a plain
    ravine_noise_m: float = 3.0          # P1: short noisy wiggle on the creek line (~THALWEG_NOISE_LEN_M); C1: 10 -> 3 (author "looks like seismograph")
           # round 4: depth of the broad asymmetric trough on the thalweg (x 0.7-1.3 along strike)
    ravine_width_m: float = 80.0         # round 4: mean width of the creek in the trough floor (x 0.5-1.5 along strike)
    creek_depth_m: float = 1.2           # creek channel in the trough floor, x0.75-1.25 along strike; C1: 5.5 -> 1.2 [fitted to C3's ~1 m,
    #   fork session's creek trace; author 2026-11-28 "The amplitude is too big"]
    # R1 ravine (author 2026-11-28: "too straight in bearing and not squigly enough"); set by eye, 0 = the old line bit for bit
    east_turn_deg: float = 13.0         # T1 (author 2026-11-28 "Turn the whole side"): turns every strike-parallel line clockwise
    #   about the Patch centre [fitted to C3: crest +5 deg vs Seed 42's -8 deg]; 0 = the old macro bit for bit
    thalweg_squiggle_m: float = 15.0     # C1 staircase: corner offsets x U(0.4, 2.4), x1.4 south, x0.7 north; 35 -> 15 (author 2026-11-28 "Try. 2")
    valley_rill_depth_m: float = 3.5     # post-quilt MFD rills, 0.4-1 x this deep (author: 1.5-4 m); applied in generator.hybrid
    west_base_offset_m: float = -30.0    # west lowland (author D2 2026-11-27): west base level, metres above the thalweg at the same
    #   latitude [fitted to C3, Seed 42 macro: lowest ground west minus east -1 / -18 / -11 m, N / M / S; the east figure includes the
    #   trough and creek cut, so the offset sits below -10 m]
    west_ease_m: float = 1100.0          # west lowland: width west of the main crest over which the floor reaches the west base level
    #   [fitted to C3: base reached 1.30 / 1.10 / 0.96 km west of the crest, N / M / S]
    west_dip_deg: float = 14.0           # Form 4 (2026-11-30): mean dip-slope angle from the main crest down to the west base level; the
    #   slope reaches (crest height - base) / tan(this) real metres west of the crest, so a high crest runs off the west edge and a low one
    #   leaves a lowland strip (base-level clamp). [fitted to C3 south by dip_slope_width.py: crest 554 m, lowland 326 m, width 960 m ->
    #   atan(228 / 960) = 13.4 deg; C3 reading 7: typical 10-20 deg; f4_a1 at 13.5 met all width targets; try 3 (lobe_w reach, gully fade) moved it to 14.0: 13.5 left Seed 42's N west edge at 418 m, over the 414 band.] 0 = the fixed west_ease_m,
    #   the old macro bit for bit
    # Outliers and east upland
    outlier_remnant_strength: float = 0.45   # western low remnants' strength, and the height of the 1-2 east outlier cuestas
    se_ridge_relief_m: float = 65.0          # SE upland NW-trending spur relief, crest to gully (author: 50-80 m)
    east_upland_rise_m: float = 95.0
    east_upland_len_m: float = 1200.0    # rise reached over this distance, starting VALLEY_HALF_M east of the thalweg
    east_range: bool = True              # E1 (2026-11-30): the SE is the spur tips of a range east of the Patch (C3's neighbours), replacing the
    #   east upland ramp and the SE stripes; False = the old macro bit for bit
    east_range_edge_m: float = 1250.0    # E1: the range's foot behind the spur tips, metres east of the thalweg [fitted to C3 + ring: 40 m-up edge 700-1300 m east of the floor]
    east_range_rise_m: float = 600.0     # E1: height the range would reach far east, with east_range_len_m [fitted: +170 m at 1 km, +380 m at 3 km]
    east_range_len_m: float = 3000.0
    east_range_spur_bearing_deg: tuple = (240.0, 260.0)   # E1 m2: each tongue's own true bearing [reading #13: 240-260]
    east_hill: bool = True               # Form 5 (2026-12-01): one Seed-placed rounded hill on the floor's east margin (_east_hill, stream 9),
    #   replacing the outlier cuestas (they scaled to 0 m on 42/101/202: no room east of the thalweg); False = the old macro bit for bit
    summit_crest: bool = False           # Form 6 (2026-12-02): the crest height along strike gets one Seed-drawn summit block in the north
    #   third and falls to the N edge with no climb back (_summit, stream 18); method 2: the lip stays, a summit plateau
    #   sits west of it, its high line bends back NNW (_plateau), the face gorges cut into the summit (_summit_gullies, stream 19); False = the old macro
    #   bit for bit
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
EAST_RANGE_BODY_M = 446.0       # E1 m2: the range body's mean lift in range metres, = tongue_m 700 x mean(sqrt(0.5 + 0.5 cos)) of
#   base_1130's periodic spurs, so removing that comb keeps the body's mean height outside the SE box
EAST_SPUR_N = (2, 2)            # E1 method 2: tongues per Seed (C3: 1-2 per km of strike). Try 2: 2, not 2-3: three in 1600 m at >= 700 m
#   are nearly evenly spaced (a3: Seed 42 D5 0.211 at 680 m; macro sweep: (2, 2) gives D5 <= 0.015 on 42/101/202)
EAST_SPUR_Y_M = (100.0, 1700.0) # roots along y, at least EAST_SPUR_GAP_M apart (C3's tongues sit in the SE box)
EAST_SPUR_GAP_M = 700.0  # m2 try 2 (try 1: 500): wider flanks need room for a V between neighbours
EAST_SPUR_ROOT_X_M = (4000.0, 4150.0)   # roots on the range side, at the Patch's east edge
EAST_SPUR_LIFT_M = (80.0, 110.0)  # m2 try 3 (try 2: 120-150; the cut below adds the depth back): crest height above the range slope at the root, tapering to 0 at the tip (reviewer e1-try5: C3 ~130 m)
EAST_SPUR_LEN_M = (700.0, 1100.0)  # root to tip, cut so the tip stays east of EAST_SPUR_TIP_X_M
EAST_SPUR_FALL = 0.6             # m2 try 2: the crest holds its height, then falls to 0 over this share of the length at the tip (try 1's
#   smoothstep(1 - t/L) ** 0.5 kept 90 m only east of x~3600, so the tongues were stubs at the Patch edge)
EAST_SPUR_SHARP = (0.3, 0.8)    # m2 try 3: 0.3 on 0.8 x flanks (try 2 0.4 on 0.6: darker than C3, 101 over 40 deg). m2 try 2: this share of each tongue's height goes on after the blur, on flanks this x as wide (a3 0.5/0.4:
#   D4 20 m over band on 42/101; a1-a2: whole
#   tongues under the 120 m blur lost half their shallow side and did not read in the final hillshade; C3's crests are sharp)
EAST_SPUR_TIP_X_M = 3200.0      # hard limit: tips end east of this (C3's tongues end by x~3300; the range foot stays clean)
EAST_SPUR_FLANK_N_M = (500.0, 800.0)   # half-width of the gentle north flank (keeps the with-dip row)
EAST_SPUR_FLANK_S_M = (350.0, 450.0)   # half-width of the steep south flank (m2 try 3, try 2 250-350: 101 50 deg; m2 try 2: try 1's 100-180 m and 350-500 m north
#   lost half the shallow-side height to the 120 m blur: 73-105 m before it, 35-58 m after; the quilt kept what was left)
EAST_SPUR_BOX_M = (3000.0, 1900.0, 100.0)   # no change west of x0 or north of y1, beyond a fade this wide (reviewer e1-try5: try 3 moved heights out to y~3900)
EAST_SPUR_CUT_M = 65.0         # m2 try 3: ground beside and between tongues sinks this far below the range slope (tongue crests stay),
#   so crests sit ~525 m and valleys ~120 m below them at x 3800 as in C3 (try 2: crests 612-709 m, valleys half as deep)
EAST_SPUR_CUT_W = 1.6           # the cut's flank is this x the tongue's: wider, gentler valley walls
EAST_SPUR_CUT_FADE_M = (3300.0, 500.0, 500.0)   # the cut grows from 0 at x0 over this many m east, and fades to 0 at the box's north
#   fade edge over this many m south (no step at the fade; x 3400's range foot nearly unchanged)
EAST_SPUR_ROOT_LEVEL_M = (445.0, 0.9)   # m2 try 3: in the cut's area ground above this absolute height (m) is pressed down by this
#   share, so roots sit near C3's whatever the foot's wobble (try 2 x 3800: body 383-597 m by Seed and y)
EAST_SPUR_WOBBLE_M = 60.0       # spur axes bend this much, on a 900 m field (over 250 m: allowed in macro)
# Form 5 (2026-12-01): one rounded hill on the floor's east margin [C3 reading shape 11: top 498 m, ~135 m above the floor, ~420 x 480 m
#   above its col, prominence ~53 m over a col at ~446 m to the SE spur block south of it; NE-elongated; steeper east by eye]. A triweight
#   (1 - rho^2)^3 stamp: rounded top, no ridge line, zero slope and curvature at the foot (try 1's biweight drew a ring at the foot on 202).
#   Added after _post (it needs the blurred surface for its height, and dial off stays the old macro exactly), but itself blurred at
#   MACRO_SIGMA_M, as if before the blur: the quilt adds the real residual under 120 m, so an unblurred stamp was sharpened twice (try 2,
#   Seed 202: quilt detail +21 m on the top, -4 m mean in a ring at the foot; a 7.7 m closed pit at 101's east foot).
HILL_DX_SHARE = (0.5, 0.75)      # centre this share of east_range_edge_m east of the thalweg (C3: ~850 m east of the floor's low line)
HILL_X_BAND_M = (200.0, 600.0)   # try 2 (ruling 33): ... clamped to this far east of the spur tips' limit EAST_SPUR_TIP_X_M (C3 box 3300-3950)
HILL_Y_BAND_M = (-200.0, 250.0)  # try 2: centre drawn in this band about the spur block's north edge (EAST_SPUR_BOX_M y1; C3 box 1600-2400) ...
HILL_SPUR_GAP_M = 600.0          # ... but at least this far north of the northernmost spur tongue's axis at the hill's x (never on the
#   spur roots: the south foot meets that tongue's north flank in a col), up to HILL_Y_MAX_M north of y1. Try 1 followed the spur axes
#   alone: 42's low spurs put the hill 500 m SW of C3's, on the spur roots
HILL_Y_MAX_M = 400.0
HILL_BEARING_DEG = (25.0, 45.0)  # long-axis bearing, deg east of north (C3: 38)
HILL_LONG_M = (450.0, 520.0)     # f5_try6 (try5 400-480). Foot half-length from the centre to the NE end
HILL_TAIL = (1.7, 2.1)           # f5_try6 (try5 1.5-1.9). the SW half is this x longer: C3's hill is a teardrop, high NE end, a tail running SW into the floor
HILL_WEST_M = (290.0, 330.0)     # f5_try7 (try6 270-310: flanks 17-28 deg vs C3 14-18). f5_try6 (try5 320-380: soft round blobs by eye). try 2 (was 460-560: wider than long, try 1's hills read round, 42's axis ESE): foot half-width on the WNW side
HILL_EAST_RATIO = (1.15, 1.35)   # the east flank's mean slope over the west's, after the ramp the hill sits on: the ramp rises east, so it
#   eases the east flank and steepens the west. The east half-width is solved from the local ramp, within HILL_EAST_CLAMP x the west
HILL_EAST_CLAMP = (0.5, 0.9)
HILL_FLANK_C = 1.2               # a triweight's mean flank slope over its half-height footprint ~ this x height / half-width
HILL_PROM_M = (40.0, 52.0)       # f5_try7 (try6 45-60: the quilt added up to 17 m, 202 76 m on the export). try 2 (ruling 33; try 1 drew height above the floor, which gave prominence 31-97 m by Seed): the stamp's
#   height is solved so the macro hill stands this far above its col to higher ground (C3 53 m over the col to the east rise / spur block)
HILL_CALM = 0.5                  # f5_try6 (try5 0.7 with the 120 m stamp blur: a mushy blob, no crisp flank). try 2: generator scales the quilt detail by 1 - this x the hill's calm share (smooth shoulders as C3; try 1
#   read ribbed, radial gullies on 42's NW face, a blotchy knob on 202), as DIP_FLOOR_CALM on the valley floors
HILL_CALM_FOOT = 0.02            # f5_try7 (try6 0.15: 8.7-9.7 m pits at 101 and 202's SE foot, where the hill was 2-6 m and the calm 0.2-0.3). ... full calm down to this share of the height, so the foot is calmed too (202's 8.4 m pit at the east foot)
HILL_SIGMA_M = 80.0              # f5_try7 (try6 60: flanks steeper than C3). f5_try6: the stamp is blurred this much (try 1-5: MACRO_SIGMA_M, against the quilt sharpening it twice;
#   with the calm that mostly goes, and 120 m left no crisp flank)
HILL_WEST_FADE_M = 300.0         # the blurred stamp fades to 0 over this many m east of the thalweg (dx), and is 0 west of it
HILL_MIN_ADD_M = 40.0            # never a stamp lower than this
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
# Form 3 (2026-11-30): discrete dip valleys on stream (seed, 15) [C3 reading shape 8: 6 valleys, gaps 520-900 m, 300-1300 m long, ~240 deg
#   north to ~270-280 deg south, the northern two longest, cut back to the crest]
DIP_VALLEY_N = (5, 7)            # valleys in DIP_VALLEY_Y_M
DIP_VALLEY_GAP_SPREAD_M = (250.0, 150.0)  # m2 try 3: a gap set is redrawn unless it spans at least the first and neighbouring gaps differ by at
#   least the second (try 2's plain uniform draw gave 101 549-793 m and a held-out Seed 536-600 m: evenly spaced troughs)
DIP_VALLEY_BRG_JITTER_DEG = 7.0  # m2 try 3: each bearing is the splay +- this, redrawn until neighbours differ by DIP_VALLEY_BRG_DIFF_DEG
DIP_VALLEY_SEP_MIN_M = 330.0     # try 4: ... and until neighbouring axes stay this far apart (along y) over their shared slope, DIP_VALLEY_SEP_X_M
#   of the reference line: try 3's 202 north pair (gap 521 m, 240 / 251 deg) converged to 150 m at the foot, a twin with a thin ruled rib
DIP_VALLEY_SEP_X_M = (-900.0, 400.0)
DIP_VALLEY_BRG_DIFF_DEG = 6.0    #   (try 2: the splay alone, 4-8 deg between neighbours: near-parallel troughs). +-7 keeps neighbours from
#   crossing: over 1100 m they close at most ~400 m of a >= 520 m gap
DIP_VALLEY_Y_M = (0.0, 3700.0)   # along y, at DIP_VALLEY_REF_M west of the crest (C3's dip-slope box)
DIP_VALLEY_GAP_M = (520.0, 900.0)
DIP_VALLEY_REF_M = 400.0         # gaps are drawn on the line this far west of the crest (mid-slope); they narrow/widen a little off it
DIP_VALLEY_BEARING_DEG = (275.0, 240.0)   # true bearing down-valley at y = 0 and at y = 4000, linear between (the splay)
DIP_VALLEY_LEN_M = (300.0, 1300.0)        # mouth (dip-slope foot) to head; longest go to the highest crest
DIP_VALLEY_SLOPE_M = 1100.0      # nominal dip-slope width (= west_ease_m default): a valley spans L / this of the local slope; L >= this reaches the crest
DIP_VALLEY_CREST_N = 2           # this many valleys (under the highest crest) always reach the crest
DIP_VALLEY_MIN_M = 400.0         # m2 try 3: a valley whose slope span along its axis is shorter than this is not drawn (fewer valleys on a
#   narrow slope, not bowls: try 2's 300 m valleys on 101's narrow south slope, as wide as long, read as round bowls)
DIP_VALLEY_HEAD_SHARE = (0.45, 1.0)   # try 5: per valley, drawn (try 4: 1.0 for all read as a ruled set of grooves to the crest; the
#   DIP_VALLEY_CREST_N under the highest crest keep 1.0). try 4: every valley runs back to the crest (C3: the southern valleys too; try 3's 0.55 left 202's y 777 valley
#   starting mid-slope). Lengths still follow the slope's width, so the north's stay longest. m2 try 3 (0.55): a valley runs at least this share of its slope span up from the foot (its head at most 0.45 of
#   the way down, as try 2's head t): a short valley drawn only at the foot sat where the slope is a few m above the lowland, cut 0-5 m
DIP_VALLEY_HEAD_MAX_M = 1400.0   # try 4: ... but no more than this from the mouth (an axis running near-parallel to a NE-trending crest
#   found the crest 2700 m up: 202 north). Tuning run 2 (run 1: 1800): 202's north heads cut the crest edge (crest_sharpness 115, a 11 m hollow)
DIP_VALLEY_HEAD_M = (40.0, 350.0)  # m2 try 3: the V's half-width at the head (m), and its depth rises from 0 over this many m below the head
#   (try 6, was 80: a 50 m cut over 80 m made 42's y 1054 head wall, 76 m in 100 m; over 350 m the floor climbs steadily to the head)
DIP_VALLEY_FUNNEL = 0.7          # m2 try 3: the V's half-width grows this many m per m down from the head, up to DIP_VALLEY_HW x gap, and its
#   depth with sqrt(width share): each valley is a V from a point at its head, opening downslope (try 2: full width at the head, a
#   150 m depth ramp across it: a rim arc, round bowls on short valleys; heads were placed on t, not in metres from the foot)
DIP_VALLEY_HW = 0.45             # m3 a3 (a2 0.38: the (1 - q)^2 (1 + q) section holds 0.42 of a V's volume, not 0.5; valleys read fainter than try 2). V half-width, share of the gap to the nearer neighbour (m2 try 2 a3; try 1 0.45 with power 1.2; a3, a2 0.35, a1 0.3: the valleys need 120-240 m
#   scale energy to read through the quilt; m2 a2 0.55 with power 1.0: no visible gain, D4 lower; try 0: 0.6 with power 2 gave broad faint
#   swales, D4 at 60 m below the old field)
# DIP_VALLEY_POW (try 2: 1.0, a straight V) went in m2 try 3: its kink at the V's edge and the funnel's at full width were slope breaks the
#   quilt matched with straight creek stamps (202's beaded crease). The cross-section is now (1 - q)^2 (1 + q), q = |s| / hw: a V at the
#   axis, no break at the edge
DIP_VALLEY_CREST_DEPTH = 0.2     # depth share at the crest for valleys that reach it (0 would leave the crest uncut). try 5 (was 0.4):
#   the narrower try 5 Vs left a 10 m head hollow at 101's crest (1611, 3451)
DIP_VALLEY_FULL_SHARE = 0.25     # full depth this far down the dip slope (a3; a2 0.35; a1 used GULLY_FULL_SHARE 0.6: valleys lost under the quilt)
DIP_VALLEY_DEPTH = (0.95, 1.05)  # m2 try 2 (was 1.0-1.165: with ak up to 1.1 and the new cap the cut reached 72 m) x west_gully_depth_m for the shortest and the longest valley: 57-63 m at 60, under 70 m with ak
#   (a3; a2 0.85-1.15, a1 0.6-1.0; C3's main valleys are 70-110 m deep at x 800). Not the dial itself: it also sets the old gullies kept east of the crest, which must not move
DIP_VALLEY_DEPTH_VAR = (0.7, 1.2)  # try 5: per-valley depth factor, drawn (try 4: even depths read as a comb; 101 D5 0.255 at 680 m)
DIP_VALLEY_HW_VAR = (0.75, 1.0)    # try 6 run 3 (0.6: 202 y 3120 at 0.64 read as a dark slash); try 5: per-valley half-width factor on DIP_VALLEY_HW (narrower ones read; 42's y 205 valley at 313 m
#   half-width was a 20 m swell nobody could see)
DIP_VALLEY_EDGE = (0.3, 180.0)     # try 6: a second, shorter width field (+- share, length m): scalloped, blotchy edges that blend into the
#   spurs (try 5: clean-edged slashes and a ruled ribbon wall at 42 y 2330). Width only, so the floor line is untouched
DIP_VALLEY_SOUTH_M = 450.0        # try 6: the first valley sits at least this far north, when the gap to the second allows (42's y 205
#   valley lay on the low southern toe: south below y 900 read blank on tries 4-5)
DIP_VALLEY_ALONG = (0.35, 450.0)   # try 5: the V's width varies +- this share down each valley on a field this long (try 4: even, clean
#   grooves). Width only: the floor line keeps its depth (varying the depth dammed the floors: new 10-17 m basins at 4 m)
DIP_FLOOR_CALM = 0.45            # try 6 run 2 (kept: ruling 28 drops it only if a valley-keyed pick works, and it did not): generator
#   scales the quilt detail by 1 - this x the floor share, so its bumps do not dam the new floors (run 1: 202 7-8 m floor pits, none in the macro)
DIP_VALLEY_WOBBLE_M = (60.0, 1200.0)  # axes bend this much on a field this long (m2 try 3, was 25 m on 700 m: straight troughs; over 250 m: allowed in macro)
DIP_VALLEY_MAX_SHARE = 0.5       # cap, share of the height above the west base level (try 4 run 2; run 1 0.6 put 42's block tilt over band; was 0.75; try 3: above the lowered floor), so each valley
#   runs out onto it. Where the cap holds, the floor keeps 1 - this of the ground's fall: 0.75 left the floors at a quarter of the slope, and
#   the quilt's bumps dammed them (101: basins of 14-15 m at 4 m)
#   m2 try 3: the cap scales the whole V (depth x min(dial x ak, cap)), not min(V, cap): clipping the V's tip left flat floors (troughs)
#   and, where the cap met the V's edge, rim arcs. (try 2: above the LOWERED floor; try 1 capped above the unlowered floor, 0 halfway down
#   the slope: blotches, review fault B)
DIP_VALLEY_FOOT_SHARE = 0.25     # depth tapers to 0 over this last share of the dip slope: the blurred lowland is still ~5 m under the slope at
#   w = wd, so without it the cut stopped in a 5 m step along the foot (m3 a1-a2: a straight line on 202; try 2 had 0.4 with the clipped cap)
DIP_VALLEY_CUT_M = (56.0, 67.0)  # m2 try 3: generator.hybrid_parts eases the final cut (macro and quilt) above the first so it never passes
#   the second (author 45-70 m; try 2's export reached 75-81 m on 42 north with the quilt's new pick)
WEST_GULLY_FADE = 1.0     # Form 4: the old gullies fade out over this last share of their old (west_dip_deg = 0) reach. Try 3's 0.25 left each
#   gully floor climbing out at its end: closed macro pits up to 28 m (42), 16 m (101), 11 m (202) at 20 m; 1.0 leaves none over 2.2 m
WEST_STRETCH_M = 100.0    # Form 4: _west_reach's stretch blends from ga at the crest to the mean over this many real metres
SOUTH_TAPER_M = 1200.0    # the southern third (author round 4: y = 0-1200 m)
THALWEG_EDGE_M = 400.0    # the thalweg stays at least this far inside the Patch's east edge
THALWEG_NOISE_LEN_M = 90.0      # P1: wavelength of the creek's short noise
STAIR_LEG_DEG = 20.0      # C1: creek legs run at the trend +-this (C3: ~5 and ~45 deg legs about a ~25 deg trend; author "the directlion it's zig zags in")
PERLIN_STD = 0.305
# Form 6 (summit block and crest, C3 reading shapes 1-2: 913 m at (1330, 3450), ~700 x 700 m above 750 m, ~750 m at the N edge)
SUMMIT_B_M = (1250.0, 1550.0)    # f6_try3 (try2 1100-1500: 101 snapped to y 3110). Summit centre, along-strike metres north of the Patch centre (y ~3200-3500), Seed-drawn ...
SUMMIT_SNAP_M = 250.0            # ... then moved to the highest lobe envelope within this, so the block sits on a lobe peak, not a saddle
SUMMIT_H_M = (60.0, 100.0)       # block height over the crest ramp (C3: ~110 m over the y 3000 crest)
SUMMIT_HALF_M = (300.0, 400.0)   # block half-length along strike to its foot; full height within SUMMIT_HALF - SUMMIT_TAPER_M
SUMMIT_TAPER_M = 250.0
SUMMIT_FALL_M_PER_KM = (80.0, 160.0)   # north of the summit the crest ramp turns and falls this steeply (C3: 899 -> 734 m over ~500 m)
PLATEAU_HIGH_X_M = 1000.0        # method 2: the summit plateau's high line reaches this x at the N edge (C3: ~1000-1020 m at y 3900, 753 m)
PLATEAU_SOUTH_M = 600.0          # the plateau starts this far south of the summit and is full from the summit north (C3: the summit
#   at y 3450 sits ~450 m west of the face, the plateau is ~1 km wide at y 3900)
PLATEAU_WEST_M = 600.0           # the plateau's west flank lift fades out over this many m west of the high line (C3 y 3900: 753 m at
#   x 1000 to 396 m at the W edge, steepest near the edge)
SUMMIT_LIP_SHARE = 1.0           # try 3: the whole block on the lip (ruling 38: the summit grows out of the face top); widths stay without it
SUMMIT_GULLY_N = (3, 5)          # try 3: gullies cut back into the summit from the face (C3: 3-4 gullies into the summit block, by eye)
SUMMIT_GULLY_GAP_M = 150.0       # their axes at least this far apart along strike (C3: gullies ~100-200 m apart on the summit's E face)
SUMMIT_GULLY_SHARE = (0.6, 1.0)  # each as deep as this share of the summit's added height, Seed-drawn per gully (uneven: not a ladder)
SUMMIT_GULLY_WALL_DEG = 50.0     # their side walls (f6_try13: the gorges' 32 deg made 100 m deep Vs 320 m wide that merged into one smooth
#   lowering; C3's summit gullies are ~100-150 m wide, by eye)
SUMMIT_GULLY_BACK_M = 250.0      # and reaches this far back into the plateau from the lip (C3: gullies cut ~200-300 m back, by eye)
PLATEAU_SUMMIT_DROP_M = 60.0     # the plateau's high line stays this far below the summit (C3: 913 m summit, the plateau west of it ~850 m)
PLATEAU_N_EDGE_M = 740.0         # and falls north of the summit to this at the N edge (C3: 734 m crest, 753 m high line at y 3900)
PLATEAU_RISE_M = 40.0            # the high line stands this much above the lip at full ease (C3 y 3900: 753 m high line, ~700 m lip)
SUMMIT_EAST_FADE_M = 300.0       # the summit's relief fades out over this many m east of the valley frame's toe
NO_CLIMB_KNOB_M = 10.0           # north of the summit the crest may climb this much above its lowest point so far (a knob; C3's profile
#   falls 899 -> 810 m to the N edge with no climb)
NO_CLIMB_SMOOTH_M = 200.0        # the per-row relief scale that holds it is smoothed this much along y (no steps)
PLATEAU_SMOOTH_M = 400.0         # the lip line is smoothed this much along y for the high line's x (no jogs)
PLATEAU_H_SMOOTH_M = 150.0       # ... and the lip height this much for the high line's height (keeps saddles and knobs, softer west)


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


def _staircase(rng, yr, s0, amp):
    """C1: the creek's offset from its trend line as straight legs at the trend +-STAIR_LEG_DEG with sharp corners (C3's reaches).
    s0: the trend's slope dx/dy per row; amp: corner offset scale per row. Each leg runs until it reaches a corner drawn on the far side."""
    th, d = np.arctan(s0), np.radians(STAIR_LEG_DEG)
    rise, fall = np.tan(th + d) - s0, np.tan(th - d) - s0                   # offset change per metre north on each kind of leg
    u = rng.uniform(0.4, 2.4, yr.size)
    sgn = 1.0 if rng.uniform() < 0.5 else -1.0
    off = np.zeros(yr.size); o, c = 0.0, sgn * amp[0] * u[0]
    for i in range(1, yr.size):
        o += (rise[i] if sgn > 0 else fall[i]) * (yr[i] - yr[i - 1])
        if sgn * (o - c) >= 0:                                                # corner reached: turn, aim at the far side
            sgn = -sgn; c = sgn * amp[i] * u[i]
        off[i] = o
    return off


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


def _summit(r, a, b):
    """Form 6: added to the crest height in the relief only (not in the strata lookup, so the plan line does not move): one block of
    height H centred at bs along strike, and north of bs the crest ramp turns from rising south_plunge to falling SUMMIT_FALL (stream 18)."""
    rng = np.random.default_rng((r.seed, 18))
    bs, H, half, fall = (rng.uniform(*v) for v in (SUMMIT_B_M, SUMMIT_H_M, SUMMIT_HALF_M, SUMMIT_FALL_M_PER_KM))
    a_main = (np.random.default_rng((r.seed, 3)).uniform(*MAIN_ACROSS) - 0.5) * r.size_m    # the first draw on stream 3, as _structure
    near = np.abs(a - a_main) < 100.0                                         # cells near the main crest (fold aside)
    bins = np.arange(bs - SUMMIT_SNAP_M, bs + SUMMIT_SNAP_M + 1, 20.0)
    lobe = _lobes(r, a, b)[0]
    env = [lobe[near & (np.abs(b - c) < 10.0)].mean() if (near & (np.abs(b - c) < 10.0)).any() else 0.0 for c in bins]
    bs = bins[int(np.argmax(env))]
    block = _smoothstep(np.clip((half - np.abs(b - bs)) / SUMMIT_TAPER_M, 0, 1))
    return SUMMIT_LIP_SHARE * H * block - (r.south_plunge_m_per_km + fall) / 1000 * np.maximum(b - bs, 0)


def _no_climb(h, knob=None):
    """A crest height profile (south to north) held so that north of its highest point it never climbs more than NO_CLIMB_KNOB_M above the
    lowest point passed so far: knobs stay, a climb back up to the N edge does not."""
    knob = NO_CLIMB_KNOB_M if knob is None else knob
    out, i0 = h.copy(), int(np.argmax(h))
    lo = h[i0]
    for i in range(i0 + 1, h.size):
        out[i] = min(h[i], lo + knob)
        lo = min(lo, out[i])
    return out


def _plateau(r, S, full):
    """Form 6 method 2 (ruling 36): a summit plateau set back west of the face's lip, which stays where it is. It starts PLATEAU_SOUTH_M
    south of the summit (the lip's highest point in the north half) and runs to the N edge. Per row, a high line at xh bends back from the
    lip to PLATEAU_HIGH_X_M at the N edge; its height is the lip's crest height (summit and fall included) plus PLATEAU_RISE_M, held with no
    climb north of the summit. East of xh the ground falls linearly to the lip's height at the lip; west of it, at west_dip_deg (form 4's
    slope). Only raises ground west of the lip. Try 3: the high line stays PLATEAU_SUMMIT_DROP_M below the summit (which sits on the lip)
    and falls north of it to PLATEAU_N_EDGE_M; distances west of the lip come from the strata, not the per-row lip x. Returns (full, lift)."""
    sk, m = S["skeleton"], _margin(r)
    lip = np.pad(sk.crest_line, m, mode="edge")[:, None]
    y, x = S["y"][:, :1], S["x"]
    yp = np.arange(sk.crest_height.size) * r.cell_m
    ys = yp[np.argmax(np.where(yp > r.size_m / 2, sk.crest_height, -np.inf))]   # the summit's y
    y0 = ys - PLATEAU_SOUTH_M
    ramp = _smoothstep(np.clip((y - y0) / (r.size_m - y0), 0, 1))             # the high line's bend and rise
    ci = np.clip(np.round((lip[:, 0] - x[0, 0]) / r.cell_m).astype(int), 0, x.shape[1] - 1)
    wgt = _along_strike(S["b"], S["b"][np.arange(x.shape[0]), ci], _smoothstep(np.clip((y[:, 0] - y0) / PLATEAU_SOUTH_M, 0, 1)))
    #   the lift: full from the summit north, eased in along strike (f6_try7: a y-only start gave a 150 m E-W wall at y ~3000)
    xs = np.pad(ndimage.gaussian_filter1d(sk.crest_line, PLATEAU_SMOOTH_M / r.cell_m, mode="nearest"), m, mode="edge")[:, None]
    xh = xs - ramp * np.maximum(xs - PLATEAU_HIGH_X_M, 0)
    zr = ndimage.gaussian_filter1d(sk.crest_height, PLATEAU_H_SMOOTH_M / r.cell_m, mode="nearest") + PLATEAU_RISE_M * ramp[m:-m, 0]
    zs = zr[int(round(ys / r.cell_m))] - PLATEAU_SUMMIT_DROP_M               # try 3: the high line stays below the summit on the lip ...
    zr = np.minimum(zr, zs)
    n_ = yp > ys                                                              # ... and north of it falls smoothly to C3's N-edge height
    zr[n_] = PLATEAU_N_EDGE_M + (zs - PLATEAU_N_EDGE_M) * (1 - _smoothstep((yp[n_] - ys) / (r.size_m - ys)))   # (f6_try12: a ~680 m shelf)
    zh = np.pad(_no_climb(zr), m, mode="edge")[:, None]
    k, w, ga = S["k"], S["w"], S["ga"]
    dl = np.where(k > 0, 1e4, np.where(k == 0, w / ga, -1.0))                  # real metres west of the lip, from the strata (try 3: the per-row
    #   lip x stepped one cell every 2-3 rows, and masks cut on it made the 4 m ladder of even stripes)
    zl = np.pad(ndimage.gaussian_filter1d(sk.crest_height, PLATEAU_H_SMOOTH_M / r.cell_m, mode="nearest"), m, mode="edge")[:, None]
    wd = np.maximum(lip - xh, r.cell_m)
    p = np.where(dl <= wd, zh + (zl - zh) * (1 - dl / wd), zh - np.tan(np.radians(r.west_dip_deg)) * (dl - wd))
    west = _smoothstep(np.clip(1 - (dl - wd) / PLATEAU_WEST_M, 0, 1))         # the west flank's lift ends PLATEAU_WEST_M west of xh (f6_try8:
    #   it reached the W edge, so the plateau's south end was a 150 m E-W slope across the whole west on 101)
    lift = wgt * np.maximum(p - full, 0) * west * _smoothstep(np.clip(dl / 60.0, 0, 1))
    return full + lift, lift


def _along_strike(b, b_line, v):
    """A per-row profile v, read at the crest's along-strike coordinate b_line, spread over the field by each cell's own b: gates that
    follow strike, not rows (ruling 37: y-only gates made straight E-W lines)."""
    o = np.argsort(b_line)
    return np.interp(b, b_line[o], v[o])


def _summit_gullies(r, S, rel, back, front):
    """Form 6 method 2 try 3 (ruling 38): the face's own gorges cut back up into the summit. SUMMIT_GULLY_N V gullies on Seed-drawn
    along-strike axes (stream 19, at least SUMMIT_GULLY_GAP_M apart) across the summit's length, each as deep as a Seed-drawn share
    (SUMMIT_GULLY_SHARE) of the summit's added height at the cell, full at the lip, 0 SUMMIT_GULLY_BACK_M back into the plateau and at the
    foot of the upper riser (the gorges' back and front), walls SUMMIT_GULLY_WALL_DEG. In strata coordinates, so they follow the lip (no per-row
    steps)."""
    k, b, ga, w = S["k"], S["b"], S["ga"], S["w"]
    dz = np.maximum((rel - S["relief_g"]) * S["lobe"], 0)                     # the summit's added height (m)
    sk, m = S["skeleton"], _margin(r)
    ci = np.clip(np.round((sk.crest_line - S["x"][0, 0]) / r.cell_m).astype(int), 0, k.shape[1] - 1)
    rows = np.arange(m, m + ci.size)
    bl, dl = b[rows, ci], dz[rows, ci]
    on = bl[dl > 0.3 * dl.max()] if dl.max() > 1 else bl[:0]
    if not on.size:
        return 0 * dz
    rng = np.random.default_rng((r.seed, 19))
    n, axes = int(rng.integers(SUMMIT_GULLY_N[0], SUMMIT_GULLY_N[1] + 1)), []
    for _ in range(200):
        if len(axes) == n:
            break
        c = rng.uniform(on.min(), on.max())
        if all(abs(c - a) >= SUMMIT_GULLY_GAP_M for a, _ in axes):
            axes.append((c, rng.uniform(*SUMMIT_GULLY_SHARE)))
    bk = np.where(k == 0, np.clip(1 - w / ga / SUMMIT_GULLY_BACK_M, 0, 1), 0.0)
    cut = 0 * dz
    for c, sh in axes:
        cut = np.maximum(cut, np.maximum(sh * dz * np.maximum(bk, front) - np.abs(b - c) * np.tan(np.radians(SUMMIT_GULLY_WALL_DEG)), 0))
    return cut


def _signed_dist(east_pos, cell):
    """Real metres from the line east_pos == 0 (the main scarp toe), east +. Distance-transform based, so its gradient is 1 everywhere:
    the strata coordinate is stretched 0.4-1.8x by warp and fold (reviewer round 2b: flats, valley drift, an inverted outlier)."""
    return (ndimage.distance_transform_edt(east_pos) - ndimage.distance_transform_edt(~east_pos)) * cell


def _structure(r):
    t = (np.arange(nodes(r) + 2 * _margin(r)) - _margin(r)) * r.cell_m
    x, y = np.meshgrid(t, t)
    c = r.size_m / 2
    xw, yw = noise.warp(np.random.default_rng((r.seed, 1)), x, y, r.macro_warp_m, r.macro_warp_len_m, octaves=3)
    if r.summit_crest:                                # if: off must stay the old macro bit for bit (the quilt is chaotic)
        B = _structure(replace(r, summit_crest=False))   # Form 6: the base; its valley frame and floor are kept (below)
    th = np.radians(r.strike_bearing_deg)
    a = (xw - c) * np.cos(th) - (yw - c) * np.sin(th)            # across strike, east +
    b = (xw - c) * np.sin(th) + (yw - c) * np.cos(th)            # along strike, north +
    if r.east_turn_deg:                                          # if: 0 must stay the old macro bit for bit
        a = a - np.tan(np.radians(r.east_turn_deg)) * b          # T1: shear, so crest, face, toe and thalweg all turn alike
    relief0 = r.crest_elevation_m - r.floor_elevation_m
    d = np.radians(r.dip_deg)
    crest = r.crest_elevation_m + r.south_plunge_m_per_km * b / 1000
    summit = _summit(r, a, b) if r.summit_crest else 0.0   # added to relief after the valley frame (below)
    thal = r.floor_elevation_m + r.valley_grade_m_per_km * b / 1000           # the thalweg's height
    # apron: toe-to-thalweg width wedges from north to south; the toe sits `lift` above the thalweg, the crest keeps its height
    north = _smoothstep(np.clip((b + c) / r.size_m, 0, 1))
    e_t = r.apron_width_south_m + (r.apron_width_north_m - r.apron_width_south_m) * north      # wedge only; the meander is on the thalweg line
    tv = np.tan(np.radians(r.valley_converge_slope_deg))
    ta = np.tan(np.radians(APRON_TOE_DEG))
    lift = (ta / 2 + tv) * e_t
    lo = MIN_RELIEF_SHARE * relief0

    def rel(cr):
        rl = np.maximum(cr - thal - lift, 0.0)
        rl = np.where(rl > 2 * lo, rl, lo + rl ** 2 / (4 * lo))
        return rl * (1 - r.south_taper_share * (1 - _smoothstep(np.clip(y / SOUTH_TAPER_M, 0, 1))))   # high north, open south (round 4)
    relief = rel(crest)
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
    rf = replace(r, scarp_steepness_deg=r.valley_frame_scarp_deg, scarp_lower_deg=r.valley_frame_lower_deg,
                 bench_height_share=r.valley_frame_bench_share)

    def frame(rl):
        gl_ = np.hypot(*np.gradient(rl * lobe, r.cell_m))
        return ndimage.gaussian_filter(_signed_dist(-(q * r.ridge_spacing_m) - sum(_scarp_widths(rf, ga, lobe, rl, gl_)[:3]) > 0, r.cell_m),
                                       ER_SMOOTH_M / r.cell_m, mode="nearest")
    if r.summit_crest:
        ef = frame(relief)                            # Form 6: the valley frame (toe, thalweg) from the relief without the summit (f6_try1:
        #   through the 1200 m toe smoothing the summit moved the thalweg, the east range and the hill Patch-wide); the summit reaches the
        #   main crest, face and dip slope only, fading out east of the frame's toe (f6_try1 also lifted the east cycle's cuesta in the NE)
        relief_g = relief                             # gorges keep their depth without the summit (f6_try4: 42 got a 4 m macro pit)
        relief = relief + (rel(crest + summit / lobe) - relief) * np.clip(1 - ef / SUMMIT_EAST_FADE_M, 0, 1)   # / lobe: heights get the
        #   summit unscaled, so saddles beside it keep their depth (f6_try2: x lobe deepened them to 111-113 m next to the block)
        m_, rows_ = _margin(r), np.arange(x.shape[0])
        ci_ = np.round((np.pad(B["skeleton"].crest_line, m_, mode="edge") - x[0, 0]) / r.cell_m).astype(int)
        fl, ch = B["floor"][rows_, ci_], B["floor"][rows_, ci_] + (relief * lobe)[rows_, ci_]
        keep = np.ones_like(ch)
        keep[m_:-m_] = np.clip((_no_climb(ch[m_:-m_]) - fl[m_:-m_]) / np.maximum(ch[m_:-m_] - fl[m_:-m_], 1.0), 0, 1)
        n_ = round(2 * NO_CLIMB_SMOOTH_M / r.cell_m) + 1          # widen before the blur, so the full cut still lands where it is needed
        keep = ndimage.gaussian_filter1d(ndimage.minimum_filter1d(keep, n_, mode="nearest"), NO_CLIMB_SMOOTH_M / r.cell_m, mode="nearest")
        keep = _along_strike(b, b[rows_, ci_], keep)  # try 2: a field of b (strike), not a per-row gate (ruling 37: no y-only steps)
        relief = relief * (1 - (1 - keep) * np.clip(1 - ef / SUMMIT_EAST_FADE_M, 0, 1))   # method 2: north of the summit the lip falls to
        #   the N edge with no climb back (f6_try5 101: a 130 m climb to the N edge); the cross-section's relief scales along strike
    rw = np.minimum(relief, relief_g) if r.summit_crest else relief   # form 6: widths without the summit added, but with the
    #   no-climb cut (f6_try13 drafts: widths from relief_g alone left 1-5 m macro pits north of the summit, where the face is lower)
    gl = np.hypot(*np.gradient(rw * lobe, r.cell_m))                         # the main lip's along-strike slope (lobe varies along strike)
    lobe_w = ndimage.gaussian_filter(lobe, r.face_width_smooth_m / r.cell_m, mode="nearest") if r.face_width_smooth_m > 0 else lobe   # F3
    wu, tr, wl, drop = _scarp_widths(r, ga, lobe_w, rw, gl)
    er = ndimage.gaussian_filter(_signed_dist(-(q * r.ridge_spacing_m) - (wu + tr + wl) > 0, r.cell_m), ER_SMOOTH_M / r.cell_m,
                                 mode="nearest")                              # real metres east of the main scarp toe, creases rounded
    if not r.summit_crest:
        ef = frame(relief)                                                   # the same, east of the valley frame's toe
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

    def line(me):
        xt = hi - 150.0 * np.logaddexp(0, (hi - (toe + wr)) / 150.0)          # round 5: soft clamp on the base line, then the meander,
        xt = np.maximum(xt + me, toe + 150.0)                                 #   so the thalweg keeps bending at the edge (no straight run)
        xt = cap + 100.0 - 100.0 * np.logaddexp(0, (cap + 100.0 - xt) / 100.0)   # where the toe itself is near the edge (Seed 303 north): soft cap
        return ndimage.gaussian_filter1d(xt, THALWEG_SMOOTH_M / r.cell_m, mode="nearest")   # an average of values under the cap stays under it
    xt = line(mea)
    dx0 = dx = x - xt[:, None]                                                # metres east of the thalweg (along the row)
    if r.thalweg_squiggle_m > 0:                      # if: dials 0 must stay the old macro bit for bit (the quilt is chaotic)
        # R1 ravine: the valley's low line wiggles (short, stronger south), on stream (seed, 16); its bearing comes from T1's turn.
        # The shift is blended in across the valley only: full on the inner half of the apron and VALLEY_HALF_M / 2 east, 0 at the valley-frame toe
        # and at VALLEY_HALF_M east, so the ridge, the toe and the east upland keep their heights (moving the whole line shifted the Patch by
        # ~20 m, try 1). Linear blend, shift <= 0.45 of the blend width: dx stays monotonic along the row, so the low line stays single.
        rb = np.random.default_rng((r.seed, 16))
        sw = 0.7 + 0.7 * _smoothstep(np.clip(1 - yr / r.size_m, 0, 1))         # x0.7 north to x1.4 south
        sh = _staircase(rb, yr, np.gradient(xt, yr), r.thalweg_squiggle_m * sw) + r.ravine_noise_m * _smooth_field(rb, 0 * yr + 900.0, yr, THALWEG_NOISE_LEN_M)                               # after the smoothing, which would erase the wiggle
        W0 = np.maximum(xt - toe, 60.0)[:, None]                              # the row's toe width (from ef, so face dials can't move dx)
        lim = 0.45 * np.minimum(W0, VALLEY_HALF_M)                            # either sign crosses both fades: clip to the narrower (try 3 folded)
        sh = np.clip(sh[:, None], -lim, lim)
        wgt = np.where(dx0 < 0, np.clip((W0 + dx0) / (0.5 * W0), 0, 1), np.clip((VALLEY_HALF_M - dx0) / (0.5 * VALLEY_HALF_M), 0, 1))
        dx = dx0 - sh * wgt
    W = np.maximum(er - dx, 60.0)                                             # local toe-to-thalweg width: bastions and fans narrow it
    reach = (r.apron_reach_south_share + (1 - r.apron_reach_south_share) * north) * W      # F2: same toe height, reaches the floor sooner
    tf = np.tan(np.radians(r.east_floor_slope_deg))                          # F2 try 2: the floor falls at this slope on both sides; the apron
    apron = ((ta / 2 + tv - tf) * W) * (1 - np.clip(er / reach, 0, 1)) ** 2                     # concave: APRON_TOE_DEG at the toe, 0 at the thalweg
    up = _smoothstep(np.clip((dx - VALLEY_HALF_M) / r.east_upland_len_m, 0, 1))
    if r.east_range:                                  # if: dial off must stay the old macro bit for bit (the quilt is chaotic)
        # E1 method 2: a smooth range rising east (de: metres east of its wobbling foot) plus 2-3 explicit WSW tongues in metres (_east_spurs).
        # Method 1 (spur fields in range metres, tries 1-5) gave E-W bands and moved heights far outside the SE box.
        re = np.random.default_rng((r.seed, 17))
        de = dx - r.east_range_edge_m - 150.0 * _smooth_field(re, 0 * x + 300.0, y, 1500.0)
        d = -150.0 * np.logaddexp(-(de + EAST_RANGE_BODY_M) / 150.0, (VALLEY_HALF_M - dx) / 150.0)   # soft min: the body stops near
        #   VALLEY_HALF_M east of the thalweg
        rb = r.east_range_rise_m * (1 - np.exp(-np.maximum(d, 0) / r.east_range_len_m))
        zb = thal + apron + tf * (np.clip(-dx, 0, W) + np.maximum(dx, 0)) + rb   # m2 try 3: the floor without tongues, for the root level
        tongues, sharp, axes = _east_spurs(r, re, x, y, zb)                          # m2: metres, added after the cap; sharp: after the blur
        east = rb + tongues
    else:
        east, tongues, sharp, axes = r.east_upland_rise_m * up, 0 * x, 0 * x, None
    floor = thal + apron + tf * (np.clip(-dx, 0, W) + np.maximum(dx, 0)) + east   # toe height unchanged: (ta/2 + tv) W   # both sides fall to the thalweg
    if r.east_hill:                                   # Form 5: the hill replaces the outliers; stream 9 goes to _east_hill
        hills, face = 0 * x, np.zeros(x.shape, bool)
    else:
        hills, face = _outliers(r, ef, b, relief0, np.maximum(ef - dx, 60.0), np.percentile(ef[m:-m, -m - 1], 5))
    if r.summit_crest:   # Form 6: the valley frame and floor are the base's. f6_try3's crest shift moved every form on a row (the thalweg's
        #   1200 m toe smoothing and the staircase carried it 1.5 km south); method 2 moves no strata, and the summit's scarp widths stay off the floor
        er, W, up, dx, thal, xt, tongues, sharp, axes, hills, face = (B[k] for k in ("er", "W", "up", "dx", "thal", "xt", "tongues", "sharp",
                                                                                     "axes", "hills", "face"))
        floor = B["floor"] - hills
    c = (slice(m, -m), slice(m, -m))
    ci = np.clip(np.where((k >= 0).any(1), x.shape[1] - 1 - np.argmax((k >= 0)[:, ::-1], 1), 0), 0, x.shape[1] - 1)[m:-m]   # shortcut: the
    #   easternmost k >= 0 cell per row; a fold island east of the crest would pull it east (none seen), upgrade to a tracked line if one does
    rows = np.arange(m, x.shape[0] - m)
    sk = Skeleton(cell_m=r.cell_m, crest_line=x[rows, ci], crest_height=(floor + relief * lobe)[rows, ci], saddles=sad["db"][c],
                  base_east=thal[c], base_west=np.minimum(thal + (ta / 2 + tv) * W, thal + r.west_base_offset_m)[c], dx=dx[c], er=er[c])
    out = dict(base=B, relief_g=relief_g) if r.summit_crest else {}   # base: for _dip_valley_axes; relief_g: for the gorges in macro_parts
    return out | dict(k=k, w=w, q=q, amp=amp, lobe=lobe, lobe_w=lobe_w, sad=sad, gl=gl, remnant=remnant, relief=relief, floor=floor + hills, face=face, thal=thal, dx=dx,
                hills=hills, ga=ga, er=er, W=W, up=up, a=a, b=b, x=x, y=y, tongues=tongues, sharp=sharp, axes=axes, xt=xt, skeleton=sk)


def _east_spurs(r, rng, x, y, zb):
    """E1 method 2: 2-3 explicit tapered tongues off the range (Seed stream 17). Each is a straight-ish axis on its own WSW bearing from a root
    at the Patch's east edge, standing EAST_SPUR_LIFT_M above the range slope at the root and falling smoothly to 0 at the tip, with a gentle
    north and a steep south flank. Neighbours meet by max (V valleys). Returns metres (before the blur, and the sharp share for after it), zero outside EAST_SPUR_BOX_M plus its fade."""
    n = int(rng.integers(EAST_SPUR_N[0], EAST_SPUR_N[1] + 1))
    lo, hi = EAST_SPUR_Y_M
    ys = lo + np.sort(rng.uniform(0, hi - lo - EAST_SPUR_GAP_M * (n - 1), n)) + EAST_SPUR_GAP_M * np.arange(n)   # spacing >= the gap
    xr = rng.uniform(*EAST_SPUR_ROOT_X_M, n)
    brg = np.radians(rng.uniform(*r.east_range_spur_bearing_deg, n))
    vx, vy = np.sin(brg), np.cos(brg)                                         # down-tongue direction (east, north): both < 0 at WSW
    L = np.minimum(rng.uniform(*EAST_SPUR_LEN_M, n), (xr - EAST_SPUR_TIP_X_M) / -vx)   # tip east of EAST_SPUR_TIP_X_M
    H, wn, ws = (rng.uniform(*v, n) for v in (EAST_SPUR_LIFT_M, EAST_SPUR_FLANK_N_M, EAST_SPUR_FLANK_S_M))
    wn = np.minimum(wn, EAST_SPUR_BOX_M[1] + EAST_SPUR_BOX_M[2] / 2 - ys)       # a north flank ends inside the box, not on its fade (a2: Seed 202)
    wob = EAST_SPUR_WOBBLE_M * _smooth_field(rng, x, y, 900.0)
    M, Q, E = np.zeros_like(x), np.zeros_like(x), np.zeros_like(x)
    a, k = EAST_SPUR_SHARP
    for i in range(n):
        t = (x - xr[i]) * vx[i] + (y - ys[i]) * vy[i]                          # metres down the axis from the root (< 0: back into the range)
        s = (x - xr[i]) * vy[i] - (y - ys[i]) * vx[i] + wob                    # metres off the axis, north +
        w = np.where(s > 0, wn[i], ws[i])
        tip = H[i] * _smoothstep(np.clip((L[i] - t) / (EAST_SPUR_FALL * L[i]), 0, 1))
        M = np.maximum(M, (1 - a) * tip * np.clip(1 - (s / w) ** 2, 0, 1) ** 2)   # squared: no slope break at the flank's edge
        Q = np.maximum(Q, a * tip * np.clip(1 - (s / (k * w)) ** 2, 0, 1) ** 2)
        E = np.maximum(E, tip / H[i] * np.clip(1 - (s / (EAST_SPUR_CUT_W * w)) ** 2, 0, 1) ** 2)  # 1 on a crest, 0 off the tongue: where the cut is full
    x0, y1, f = EAST_SPUR_BOX_M
    x0 = max(x0, EAST_SPUR_TIP_X_M)                                           # flanks near a tip reach west of it: hold the hard limit
    box = _smoothstep(np.clip((x - x0) / f, 0, 1)) * _smoothstep(np.clip((y1 + f - y) / f, 0, 1))
    cx, fx, fy = EAST_SPUR_CUT_FADE_M
    lv, kb = EAST_SPUR_ROOT_LEVEL_M
    cut = (EAST_SPUR_CUT_M * (1 - E) + kb * 30.0 * np.logaddexp(0, (zb - lv) / 30.0)) * _smoothstep(np.clip((x - cx) / fx, 0, 1)) * _smoothstep(np.clip((y1 + f - y) / fy, 0, 1))
    return M * box - cut, Q * box, dict(ys=ys, xr=xr, slope=vy / vx)   # axes, for _east_hill: y = ys + (x - xr) * slope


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


def _west_reach(r, S):
    """How far west of the main crest the ground reaches the west base level (strata metres): west_ease_m, or with west_dip_deg (Form 4)
    the main crest's height above the base over tan(west_dip_deg) in real metres, per cell from the local crest height (floor + relief x
    lobe), so it varies smoothly along strike. Real metres become strata metres by the mean stretch from the crest to the cell (wk / dc;
    ga at the crest): with strata metres as real, warp and fold made the slope 1.5-2x steeper on 101's south (macro sweep 2026-11-30)."""
    if not r.west_dip_deg:                            # if: 0 must stay the old macro bit for bit (the quilt is chaotic)
        return r.west_ease_m
    if "reach" not in S:                              # cached: _dip_width runs 3-4 times per macro
        hb = np.maximum(S["floor"] - (S["thal"] + r.west_base_offset_m), 0) + S["relief"] * S["lobe_w"]
        wk = S["w"] + np.maximum(S["k"], 0) * r.ridge_spacing_m                 # strata metres west of the main crest
        dc = np.maximum(ndimage.gaussian_filter(_signed_dist(S["k"] >= 0, r.cell_m), ER_SMOOTH_M / r.cell_m, mode="nearest"), 0)   # real metres
        g = (wk + WEST_STRETCH_M * S["ga"]) / (dc + WEST_STRETCH_M)              # mean strata per real metre, -> ga at the crest
        S["reach"] = np.maximum(g * hb / np.tan(np.radians(r.west_dip_deg)), 4 * r.cell_m)
    return S["reach"]


def _dip_width(r, S):
    """ak (amplitude per cell) and wd (each cycle's dip-slope width, strata metres): shared by macro_parts, _post and _dip_valley_axes."""
    k = S["k"]
    ak = S["amp"][np.clip(k + 8, 0, 16)] * np.where(k == 0, S["lobe"], S["remnant"])
    main = np.minimum(_west_reach(r, S), r.ridge_spacing_m) if r.west_dip_deg else np.minimum(ak * DIP_SLOPE_SHARE * r.ridge_spacing_m, r.west_ease_m)
    #   Form 4: the reach alone (the ak cap held 101's low-lobe north at ~1070 m), within the cycle so the slope is 0 where the next begins
    wd = np.maximum(np.where(k == 0, main, ak * DIP_SLOPE_SHARE * r.ridge_spacing_m), 4 * r.cell_m)   # west lowland try 3: the main dip slope ends within west_ease_m
    return ak, wd


def _dip_valley_axes(r, S):
    """Form 3: the valley axes on stream (seed, 15). Returns a dict of per-valley arrays: ys (y at the reference line), xr (x there), brg
    (true bearing, deg), L (drawn length, m), gap (to the nearer neighbour, m), head and foot (metres down-valley from (xr, ys) along the
    bearing; foot is the mouth, half way through the foot fade; the head sits L, at least DIP_VALLEY_HEAD_SHARE of the span, above it), keep (False: the slope span is under DIP_VALLEY_MIN_M, not drawn),
    plus cx (per padded row: the main crest's x, m) and wob (the axes' bend field, m)."""
    rng = np.random.default_rng((r.seed, 15))
    P = S.get("base", S)                              # Form 6: ranked on the base crest height, so the summit does not redraw the set
    k, x, y = P["k"], S["x"], S["y"]
    ci = np.clip(x.shape[1] - 1 - np.argmax((k >= 0)[:, ::-1], 1), 0, x.shape[1] - 1)   # easternmost k >= 0 cell per row, as in _structure
    rows = np.arange(x.shape[0])
    yr, cx, ch = y[:, 0], x[rows, ci], (P["floor"] + P["relief"] * P["lobe"])[rows, ci]
    k = S["k"]
    lo, hi = DIP_VALLEY_Y_M
    g0, g1 = DIP_VALLEY_GAP_M
    for _ in range(200):                              # redraw until the count and the gaps' spread fit (deterministic: same stream)
        ys = [lo + rng.uniform(0, g0 / 2)]
        while True:
            g = rng.uniform(g0, g1)
            if ys[-1] + g > hi:
                break
            ys.append(ys[-1] + g)
        gs = np.diff(ys)
        if DIP_VALLEY_N[0] <= len(ys) <= DIP_VALLEY_N[1] and np.ptp(gs) >= DIP_VALLEY_GAP_SPREAD_M[0] and (np.abs(np.diff(gs)) >= DIP_VALLEY_GAP_SPREAD_M[1]).all():
            break
    ys = np.array(ys)
    ys[0] = max(ys[0], min(DIP_VALLEY_SOUTH_M, ys[1] - g0, 2 * ys[1] - ys[2] - DIP_VALLEY_GAP_SPREAD_M[1]))   # try 6, keeping the gap rules
    n = ys.size
    d = np.diff(ys)
    gap = np.minimum(np.r_[np.inf, d], np.r_[d, np.inf])
    b0, b1 = DIP_VALLEY_BEARING_DEG
    splay = b0 + (b1 - b0) * np.clip(ys / r.size_m, 0, 1)
    xr = np.interp(ys, yr, cx) - DIP_VALLEY_REF_M
    xs = np.stack([np.maximum(np.maximum(xr[:-1], xr[1:]) + DIP_VALLEY_SEP_X_M[0], 0), np.minimum(xr[:-1], xr[1:]) + DIP_VALLEY_SEP_X_M[1]], 1)   # each pair's shared slope, on the Patch
    for _ in range(2000):                              # try 4: the whole set is redrawn (try 3 redrew one valley at a time, which cannot
        brg = splay + rng.uniform(-DIP_VALLEY_BRG_JITTER_DEG, DIP_VALLEY_BRG_JITTER_DEG, n)   # move its southern neighbour out of a twin)
        ay = lambda v: ys[v, None] + (xs - xr[v, None]) / np.tan(np.radians(brg[v]))[:, None]   # axes' y at each pair's two x ends
        sep = (ay(np.arange(1, n)) - ay(np.arange(n - 1))).min(1)
        if (np.abs(np.diff(brg)) >= DIP_VALLEY_BRG_DIFF_DEG).all() and sep.min() >= DIP_VALLEY_SEP_MIN_M:
            break
    gap = np.minimum(gap, np.minimum(np.r_[np.inf, sep], np.r_[sep, np.inf]))   # the V's width follows the closest approach, not the gap at the reference line
    rank = np.argsort(-np.interp(ys, yr, ch))          # highest crest first
    L = np.empty(n)
    L[rank] = np.sort(rng.uniform(*DIP_VALLEY_LEN_M, n))[::-1]
    L[rank[:DIP_VALLEY_CREST_N]] = np.maximum(L[rank[:DIP_VALLEY_CREST_N]], DIP_VALLEY_SLOPE_M)
    wob = DIP_VALLEY_WOBBLE_M[0] * _smooth_field(rng, x, y, DIP_VALLEY_WOBBLE_M[1])
    hs = rng.uniform(*DIP_VALLEY_HEAD_SHARE, n)       # try 5: drawn after try 4's draws, so ys, brg, L and wob are unchanged
    hs[rank[:DIP_VALLEY_CREST_N]] = 1.0
    dm, wm = rng.uniform(*DIP_VALLEY_DEPTH_VAR, n), rng.uniform(*DIP_VALLEY_HW_VAR, n)
    along = np.clip(1 + DIP_VALLEY_ALONG[0] * _smooth_field(rng, x, y, DIP_VALLEY_ALONG[1])
                    + DIP_VALLEY_EDGE[0] * _smooth_field(rng, x, y, DIP_VALLEY_EDGE[1]), 0.8, 1.7)   # try 6 run 2: floor 0.8 (0.4 cut a
    #   full-depth slot with a hooked end at 202 y 3480, where 0.5 met a narrow valley)
    # the slope span along each axis: t (0 crest, 1 foot) sampled on the straight axis; east of the crest counts as 0, west remnants as 1
    _, wd = _dip_width(r, S)
    t = np.where(k == 0, S["w"] / wd, (k > 0).astype(float))
    cell = x[0, 1] - x[0, 0]
    dd = np.arange(-3000.0, 3000.0 + cell, cell)
    head, foot = np.empty(n), np.empty(n)
    for v, (y0, x0, b) in enumerate(zip(ys, xr, np.radians(brg))):
        i = np.clip(np.round((y0 + dd * np.cos(b) - y[0, 0]) / cell).astype(int), 0, x.shape[0] - 1)
        j = np.clip(np.round((x0 + dd * np.sin(b) - x[0, 0]) / cell).astype(int), 0, x.shape[1] - 1)
        tt = t[i, j]
        down, up = (dd >= 0) & (tt >= 1 - DIP_VALLEY_FOOT_SHARE / 2), (dd <= 0) & (tt <= 0)   # the mouth: half way through the foot fade
        foot[v] = dd[down].min() if down.any() else dd[-1]
        top = dd[up].max() if up.any() else dd[0]
        head[v] = foot[v] - min(max(L[v], hs[v] * (foot[v] - top)), foot[v] - top, DIP_VALLEY_HEAD_MAX_M)
    keep = foot - head >= DIP_VALLEY_MIN_M
    return dict(ys=ys, xr=xr, brg=brg, L=L, gap=gap, head=head, foot=foot, keep=keep, cx=cx, wob=wob, dm=dm, wm=wm, along=along)


def _dip_valleys(r, S, t):
    """Form 3: 0..~1 cut share on the main dip slope from discrete V valleys (replaces the periodic gully field). Each kept valley is a
    near-straight axis on its own bearing, V across ((1 - q)^2 (1 + q), q = |s| / hw: a V at the axis, smooth at the edge; spurs are the uncut ground between). From a point at its
    head (_dip_valley_axes) the V widens DIP_VALLEY_FUNNEL m per m down-valley to its full half-width and deepens with sqrt(width share), so
    it opens downslope; it fades out onto the lowland over the last DIP_VALLEY_FOOT_SHARE of the slope."""
    A = _dip_valley_axes(r, S)
    x, y = S["x"], S["y"]
    wob = A["wob"]
    V = np.zeros_like(x)
    for ys, xr, b, L, g, h, kp, dm, wm in zip(A["ys"], A["xr"], np.radians(A["brg"]), A["L"], A["gap"], A["head"], A["keep"], A["dm"], A["wm"]):
        if not kp:
            continue
        s = (x - xr) * np.cos(b) - (y - ys) * np.sin(b) + wob                 # metres off the axis
        u = (x - xr) * np.sin(b) + (y - ys) * np.cos(b) - h                   # metres down-valley from the head
        hwm = DIP_VALLEY_HW * wm * min(g, DIP_VALLEY_GAP_M[1])
        hw = hwm * np.tanh((DIP_VALLEY_HEAD_M[0] + DIP_VALLEY_FUNNEL * np.maximum(u, 0)) / hwm)   # tanh: no break where it reaches hwm
        dep = dm * np.interp(L, DIP_VALLEY_LEN_M, DIP_VALLEY_DEPTH)            # longer valleys deeper
        head = _smoothstep(np.clip(u / DIP_VALLEY_HEAD_M[1], 0, 1))
        q = np.clip(np.abs(s) / (hw * A["along"]), 0, 1)
        V = np.maximum(V, dep * head * np.sqrt(hw / hwm) * (1 - q) ** 2 * (1 + 2 * q))   # try 6: rounded floor and shoulders (was (1 + q): a V tip)
    c = DIP_VALLEY_CREST_DEPTH
    return V * (c + (1 - c) * np.clip(t / DIP_VALLEY_FULL_SHARE, 0, 1)) * _smoothstep(np.clip((1 - t) / DIP_VALLEY_FOOT_SHARE, 0, 1))


def _prominence(z, i, j):
    """Prominence (m) of the summit at cell (i, j): its height minus the highest level at which its connected ground above that level
    first holds a higher cell (bisection, 0.25 m). 0 if (i, j) is not a summit."""
    top, lo, hi = z[i, j], float(z.min()), float(z[i, j])
    while hi - lo > 0.25:
        mid = 0.5 * (lo + hi)
        lab, _ = ndimage.label(z >= mid, np.ones((3, 3)))
        if z[lab == lab[i, j]].max() > top:
            lo = mid                                                          # joined to higher ground: the col is above mid
        else:
            hi = mid
    return top - hi


def _east_hill(r, S, z):
    """Form 5: one rounded teardrop hill (metres to add to the blurred macro z), placed by the Seed (stream 9) relative to features, never map
    coordinates: HILL_DX_SHARE of the range foot's distance east of the thalweg (within HILL_X_BAND_M of the spur tips' limit), in
    HILL_Y_BAND_M about the spur block's north edge but at least HILL_SPUR_GAP_M north of the northernmost spur tongue's axis, so its
    south foot meets that tongue's north flank in a col. Triweight, long axis on HILL_BEARING_DEG, the SW half HILL_TAIL x longer, narrower on the ESE side; its
    height solved so the macro hill's prominence is HILL_PROM_M. Returns (metres, calm share 0..1 for the generator)."""
    rng = np.random.default_rng((r.seed, 9))
    fdx, yb, brg, L, Ww, k, P, tail = (rng.uniform(*v) for v in (HILL_DX_SHARE, HILL_Y_BAND_M, HILL_BEARING_DEG, HILL_LONG_M, HILL_WEST_M,
                                                                  HILL_EAST_RATIO, HILL_PROM_M, HILL_TAIL))
    x, y, ax = S["x"], S["y"], S["axes"]
    t0 = x[0]                                                                 # padded grid: same coordinates along rows and columns
    y1 = EAST_SPUR_BOX_M[1]
    xh = EAST_SPUR_TIP_X_M + HILL_X_BAND_M[1]                                 # first guess: then fixed-point steps (x and y depend on each other)
    for _ in range(3):
        yh = min(max(y1 + yb, float(np.max(ax["ys"] + (xh - ax["xr"]) * ax["slope"])) + HILL_SPUR_GAP_M), y1 + HILL_Y_MAX_M)
        i = int(np.argmin(np.abs(t0 - yh)))
        xt = float(S["xt"][i])                                                # the thalweg on that row, before R1's squiggle (so it moves nothing)
        xh = float(np.clip(xt + fdx * r.east_range_edge_m, *(EAST_SPUR_TIP_X_M + np.array(HILL_X_BAND_M))))
    j = int(np.argmin(np.abs(t0 - xh)))
    dj = round(300.0 / (t0[1] - t0[0]))
    g = max((z[i, min(j + dj, z.shape[1] - 1)] - z[i, j - dj]) / (2 * dj * (t0[1] - t0[0])), 0.0)   # ramp rising east under the centre
    th = np.radians(brg)
    u = (x - xh) * np.sin(th) + (y - yh) * np.cos(th)                         # along the long axis
    s = (x - xh) * np.cos(th) - (y - yh) * np.sin(th)                         # across it, ESE +
    west = _smoothstep(np.clip(S["dx"] / HILL_WEST_FADE_M, 0, 1))          # exactly 0 west of the thalweg: the blur tail must not leak
    #   onto the valley (test_decouple, 0.29 m)

    def stamp(H):
        a = HILL_FLANK_C * H                                                  # east c H/We - g = k (c H/Ww + g)  ->  We
        We = float(np.clip(a / (k * (a / Ww + g) + g), *(np.array(HILL_EAST_CLAMP) * Ww)))
        rho2 = (u / np.where(u > 0, L, tail * L)) ** 2 + (s / np.where(s > 0, We, Ww)) ** 2   # d(rho2)/du, /ds are 0 at 0 either side: no crease
        hb = ndimage.gaussian_filter(np.clip(1 - rho2, 0, 1) ** 3, HILL_SIGMA_M / r.cell_m, mode="nearest")
        hb = hb / hb.max() * west
        zz = z + H * hb
        ti, tj = np.unravel_index(np.argmax(np.where(hb > 0.5, zz, -np.inf)), zz.shape)
        return H * hb, _prominence(zz, ti, tj), We

    lo, hi = HILL_MIN_ADD_M, 300.0                                            # prominence grows with H: bisect to P (1 m)
    while hi - lo > 1.0:
        mid = 0.5 * (lo + hi)
        lo, hi = (mid, hi) if stamp(mid)[1] < P else (lo, mid)
    hill, prom, We = stamp(hi)
    S["hill_at"] = dict(x=xh, y=yh, H=hi, prom=prom, bearing=brg, L=L, tail=tail, Ww=Ww, We=We)
    return hill, np.clip(hill / (HILL_CALM_FOOT * hi), 0, 1)


def _post(r, S, base):
    """Forms under the macro sigma, added after the blur and smoothed only POST_SIGMA_M (author 2026-11-24): the thalweg trough and creek,
    west dip-slope gullies, southern apron bedrock steps and SE upland spurs. Round 4: steps and gullies are domain-warped at STEP_WARP_LEN_M
    and vary in strength along strike, so they read as broken ledges and branching spurs, not corduroy."""
    k, w = S["k"], S["w"]
    a, b = S["a"], S["b"]
    ak, wd = _dip_width(r, S)
    t = np.clip(w / wd, 0, 1)                                                  # 0 crest, 1 dip-slope foot
    # Form 2: gullies head at the crest saddles and spurs run down from the peaks, on the lobes' own along-strike coordinate (was their own
    # 550 m period on (seed, 15), which drifted out of step with the saddles; Form 3 reuses (seed, 15) for _dip_valleys). A gap wider than
    # 2 x west_spur_wavelength_m gets a second gully mid-gap.
    sad = S["sad"]
    n = 1 + (sad["g"] > 2 * r.west_spur_wavelength_m)
    rw = np.random.default_rng((r.seed, 13))
    uw = sad["u"] + GULLY_WARP_M * _smooth_field(rw, a, b, STEP_WARP_LEN_M) / sad["g"]
    v = 1 - np.abs(np.sin(np.pi * n * uw))                                     # 1 on a gully axis (V), 0 on a spur crest (round)
    gmod = np.clip(0.8 + 0.4 * _smooth_field(rw, a + 911.0, b, 1500.0, 0.3), 0.4, 1.2)   # along-strike strength (across 1500 m, along 450 m)
    above = np.maximum(base - S["floor"], 0)
    gully = np.minimum(r.west_gully_depth_m * gmod * np.clip(t / GULLY_FULL_SHARE, 0, 1) * (w < wd) * ak * v, GULLY_MAX_SHARE * above)
    if r.west_dip_deg:                                # if: 0 must stay the old macro bit for bit
        # Form 4 try 3: the old gully field keeps its west_dip_deg = 0 reach (f4_solo: it spread onto the new slope as even E-W swells), on
        #   its own old t, fading to 0 over the last WEST_GULLY_FADE of that reach (the old foot sat on the lowland, where the height cap ended it)
        w0 = _dip_width(replace(r, west_dip_deg=0.0), S)[1]
        t0 = np.clip(w / w0, 0, 1)
        g0 = np.minimum(r.west_gully_depth_m * gmod * np.clip(t0 / GULLY_FULL_SHARE, 0, 1) * ak * v, GULLY_MAX_SHARE * above)
        gully = np.where(k == 0, g0 * _smoothstep(np.clip((1 - w / w0) / WEST_GULLY_FADE, 0, 1)), gully)   # main dip slope only: east unmoved
    if r.dip_valleys:                                 # if: dial off must stay the old macro bit for bit (the quilt is chaotic)
        # Form 3: the main dip slope (k = 0) only; other cycles (east of the crest, west remnants) keep the old gullies, so the east is unmoved
        # try 4: height above the west base level (the lowered floor where that is lower). Above the lowered floor alone (try 3) the cap
        #   was the cuesta's own dip term, 5-45 m on the low southern slope: southern valleys 8-9 m deep (f3_on_f4 review)
        low = np.maximum(base - np.minimum(S["lowered"], S["thal"] + r.west_base_offset_m), 0)
        dv = S["dip_floor"] = _dip_valleys(r, S, t) * (w < wd)   # the floor share, for generator's floor calm
        gully = np.where(k == 0, dv * np.minimum(r.west_gully_depth_m * ak, DIP_VALLEY_MAX_SHARE * low), gully)
    if "plat" in S:                                   # Form 6: no dip valleys or gullies on the raised plateau (they would cut it E-W)
        gully = gully * (1 - np.clip(S["plat"] / 30.0, 0, 1))
    # trough: broad asymmetric U on the thalweg, narrowed on the west where the toe comes close; a shallow creek in its floor
    rt = np.random.default_rng((r.seed, 14))
    dx = S["dx"]
    hw = np.where(dx < 0, np.clip(0.4 * S["W"], *TROUGH_HW_M), TROUGH_EAST_HW_M + 100.0 * np.clip(_smooth_field(rt, 0 * a, b, 900.0), -1, 1))
    trough = r.ravine_depth_m * np.clip(1 + 0.3 * _smooth_field(rt, 0 * a + 37.0, b, 1100.0), 0.7, 1.3) * (1 - np.clip(np.abs(dx) / hw, 0, 1) ** 2) ** 2
    cw = r.ravine_width_m * np.clip(1 + 0.5 * _smooth_field(rt, 0 * a + 71.0, b, 600.0), 0.5, 1.5)
    cd = r.creek_depth_m * np.clip(1 + 0.27 * _smooth_field(rt, 0 * a + 113.0, b, 800.0), 0.75, 1.25)
    creek = cd * np.clip(1 - (2 * dx / cw) ** 2, 0, 1)
    south = _smoothstep(np.clip(-b / 1000, 0, 1))
    on_apron = np.clip(S["er"] / 40, 0, 1) * np.clip(-dx / 60, 0, 1)
    f = ((S["q"] * r.ridge_spacing_m + 0.6 * STEP_SPACING_M * _smooth_field(rw, a + 503.0, b + 211.0, STEP_WARP_LEN_M)) / STEP_SPACING_M) % 1
    smod = np.clip(0.65 + 0.5 * _smooth_field(rw, a + 1301.0, b, 1200.0, 0.3), 0, 1.3)
    steps = r.apron_step_ripple_m * smod * (f - 0.5) * south * on_apron        # tilted bed steps: gentle tread, sharp riser
    se = S["up"] * _smoothstep(np.clip(-b / 1500 + 0.2, 0, 1))
    nw_a, nw_b = (S["x"] + S["y"]) / np.sqrt(2), (S["y"] - S["x"]) / np.sqrt(2)   # spurs run NW-SE
    spur = 1 - np.abs(np.clip(_smooth_field(np.random.default_rng((r.seed, 10)), nw_a, nw_b, SE_SPUR_LEN_M, 3.0), -1, 1))
    if r.east_range:
        spurs = S["sharp"]                            # E1 m2 try 2: the tongues' sharp share, per tongue (method 1's field-wide post lift made E-W bands)
    else:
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
    ak, wd = _dip_width(r, S)
    ak1 = amp[np.clip(k + 9, 0, 16)] * np.where(k + 1 == 0, S["lobe"], S["remnant"])
    rel = S["relief"]
    dip = ak * np.clip(1 - w / wd, 0, 1) ** r.dip_slope_power
    ak1w = amp[np.clip(k + 9, 0, 16)] * np.where(k + 1 == 0, S["lobe_w"], S["remnant"])   # F3: widths from the smoothed lobe
    wu, tr, wl, drop = _scarp_widths(r, ga, ak1w, np.minimum(rel, S.get("relief_g", rel)), np.where(k + 1 == 0, S["gl"], 0.0))   # form 6: widths without
    #   the summit, so a taller summit makes a steeper face, not a wider one (ruling 37: 303's face jogged east around the block)
    u = _scarp(r, r.ridge_spacing_m - w, wu, tr, wl, drop)
    scarp = ak1 * u
    full = S["floor"] + rel * np.maximum(dip, scarp)
    # west lowland (tier 1, author D2 2026-11-27): west of the main crest (k >= 0) the floor falls from the plinth to the west base level,
    # eased in over west_ease_m west of the crest with the dip slope's shape, so the drop is 0 on the crest and the east side does not move.
    # Try 2 (L1 review): a fixed width, not the dip-slope width, which ended past the Patch edge in the middle third.
    west = k >= 0
    dw = np.where(west, np.maximum(S["floor"] - (S["thal"] + r.west_base_offset_m), 0), 0.0)
    t = np.clip((w + np.maximum(k, 0) * r.ridge_spacing_m) / _west_reach(r, S), 0, 1)   # metres west of the main crest / ease width (Form 4: the reach)
    full = full - dw * (1 - (1 - t) ** r.dip_slope_power)
    # Form 3: the dip valleys' depth cap (_post), blurred like the macro so it meets the surface at the foot (unblurred, it sat ~10 m under
    #   the blurred lowland and the capped valley floors ended in a 3 m rim along the dip-slope foot: an arc on 202)
    S["lowered"] = ndimage.gaussian_filter(S["floor"] - dw * (1 - (1 - t) ** r.dip_slope_power), MACRO_SIGMA_M / r.cell_m, mode="nearest")
    # gullies stay capped by height above the old floor: capping by the lowered floor cut ~35 m pockets in the SW (L1 review finding 2)
    # round 4: V-notch gorges at the lobe saddles between broad bastions, side walls GORGE_WALL_DEG. Full upper-cliff depth at the lip,
    # 0 at cliff_bay_depth_m back into the plateau and 0 at the foot of the upper riser.
    db = S["sad"]["db"]                                                       # metres along strike from the nearest saddle
    back = np.where(k == 0, np.clip(1 - w / ga / r.cliff_bay_depth_m, 0, 1), 0.0)
    front = np.where(k + 1 == 0, np.clip(1 - (r.ridge_spacing_m - w) / wu, 0, 1), 0.0)   # upper riser only: over the tread too it left a
    #   closed hollow at each gorge mouth (reviewer round 4: twin walls on Seed 202)
    gorge = np.maximum(GORGE_DEPTH_SHARE * S.get("relief_g", rel) * S["lobe"] * np.maximum(back, front) - db * np.tan(np.radians(GORGE_WALL_DEG)), 0)
    full = full - gorge
    if r.summit_crest:                                # Form 6 method 2: the summit plateau west of the lip (_plateau)
        full, S["plat"] = _plateau(r, S, full)
        sg = _summit_gullies(r, S, rel, back, front)  # try 3: the face's gorges cut back up into the summit (after the plateau: it fills)
        full, gorge = full - sg, np.maximum(gorge, sg)   # gorge: so the cliff mask keeps them sharp (scarp sigma)
    cliff = (((u > 0) & (u < 1) & (scarp >= dip) & (ak1 > 0.5)) | (gorge > 1) | S["face"])   # the main scarp, gorges, outlier cuestas
    pad = ndimage.distance_transform_edt(~cliff) * r.cell_m
    wc = ndimage.gaussian_filter(np.clip(1 - (pad - CLIFF_PAD_M) / CLIFF_FADE_M, 0, 1), CLIFF_FADE_M / r.cell_m, mode="nearest")
    z = ((1 - wc) * ndimage.gaussian_filter(full, MACRO_SIGMA_M / r.cell_m, mode="nearest")
         + wc * ndimage.gaussian_filter(full, SCARP_SIGMA_M / r.cell_m, mode="nearest"))
    z = z + _post(r, S, z)
    hill, calm = _east_hill(r, S, z) if r.east_hill and r.east_range else (0.0, 0.0)   # shortcut: needs the spur axes; none with east_range off
    z = z + hill
    m, n = _margin(r), nodes(r)
    c = (slice(m, m + n), slice(m, m + n))
    valley_floor = ((S["er"] > 0) & (S["dx"] < VALLEY_HALF_M) & (S["hills"] + hill < 1.0)).astype(float)
    return z[c], dict(hill=(hill + 0*z)[c], hill_calm=(calm + 0 * z)[c], dx=S["dx"][c], thal=S["thal"][c], valley_floor=valley_floor[c],
                      dip_floor=S.get("dip_floor", 0 * z)[c])


def valley(r, z, parts=None):
    """PCG wet mask (0..1) on z's grid: near the thalweg and low above it, for seasonal wetland / estuary flora. parts: macro_parts' dict
    on z's grid (reused, no second _structure); None rebuilds it at r.cell_m."""
    if parts is None:
        S = _structure(r)
        m, n = _margin(r), nodes(r)
        parts = dict(dx=S["dx"][m:m + n, m:m + n], thal=S["thal"][m:m + n, m:m + n])
    d, t = np.abs(parts["dx"]), parts["thal"]
    return np.clip(1 - d / VALLEY_WET_M, 0, 1) * np.clip(1 - (z - t) / VALLEY_WET_HAB_M, 0, 1)
