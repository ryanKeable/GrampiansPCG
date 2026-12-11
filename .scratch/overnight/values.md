# Overnight composition: the cause values and where each comes from

Card: `Resources/Docs/Kanban/m03r-overnight-composition-2026-12-11.md`. Method: the research's "Recommended pipeline" (`Resources/Docs/Research/m03-terrain-modelling-2026-11-11--procgen-relief-methods.md`): layered rock base with hardness, detail noise, stream-power valley cutting with K from the rock, slumping with the rest angle set by hardness.

The Seed draws only the causes below (rock layers, hardness, tilt, weak zones, where the ground stood before erosion), inside the ranges given. Shapes (cliff, apron, dip valleys, saddles, creek) are not drawn: they come out of the erosion run.

Measures: `.scratch/overnight/measure.py` → `out/causes_measured.json`, on 04's 16 km strip (20 m; C5 = strip rows 0-200, C3 = rows 400-600). Windows of 4 km; windows 100-300 and 200-400 cross the ridge gap (crest row jumps of 132 m) and are not used. "Valid windows" below = rows 0-200 (C5), 300-500, 400-600 (C3), 500-700, 600-800.

| # | Cause | Value or range the Seed draws in | Source |
|---|---|---|---|
| 1 | Rock column (top down) | hard quartz sandstone cap (Mt Difficult Subgroup) over soft mudstone (Silverband Formation) | `m02-...--grampians-geology.md` [B]: the three packages, Silverband soft and forming valleys, Mt Difficult hard and forming the cliffs; the cuesta = "tilted hard and soft layers, then differential erosion" |
| 2 | Strike bearing of the cap's outcrop | -13 to +13 deg (C3 +5.0) | measured: valid windows' crest bearing -12.9, -11.5, +5.0, +5.7, +13.4 |
| 3 | Cap top height at the outcrop, Patch middle | 531-869 m (C3 659) | measured: valid windows' crest means 869 (C5), 711, 659 (C3), 550, 531. C3's own crest runs 462-913 m along its length; that spread comes from row 4's plunge, not from this row |
| 4 | Plunge (rise of the cap top northward along strike) | +12 to +99 m/km | measured: valid windows +11.8, +14.9, +98.9 (C3); C5 -25.6 and 300-500 -37.0 left out because 02's "keeps" list (what every Seed keeps) has "the summit near the north end". The author might rule a south summit an accepted drift (C5 shows it) |
| 5 | Dip of the cap's top surface (the dip slope) | 9-16 deg, but never so gentle that the cap top stays more than ~20 m above the valley level at the west edge | measured: valid windows' median interfluve gradient 8.7, 10.1, 13.3 (C3; p25-p75 11.3-17.4), 15.9, 16.0. 02: "falling west to about the valley's level at or past the west edge"; C3 west edge 305-395 m (measured), within ~20 m of the creek's height (02) |
| 6 | Cap thickness | 62-286 m (C3 cliff height p10-p90), centred on 143 m | measured: 04 `sig_numbers.json` `d_cliff_apron.cliff_height_m_p10_median_p90` 61.6 / 143.2 / 285.6. Field note [E] "hard sandstone beds about 150 m thick" (`unverified`) agrees. Cliff height is a shape; it is used as the cap's thickness because the cliff is the cap's exposed edge (fit: C3) |
| 7 | Hard-to-soft erodibility ratio | 10-200, drawn on a log scale, centred near 30 | `m03-...--sandstone-erodibility-k.md` summary: "ratio 30 (10 to 200)". The Utah 2.1-2.8 is a weak-versus-strong mudstone pair, not sandstone over mudstone, so it is left out |
| 8 | Soft K (m 0.5, n 1) | 3e-7 m^0 /yr (research "base K") with run time fitted (row 13); **built at 3e-6, see "As built"** | same note: base K 3e-7 (5e-8 to 3e-6), low confidence on absolute K, so only K x time matters and it is fitted |
| 9 | Weak zones (joints / small faults) across the cap, eroding like the soft rock | Poisson placement along strike, mean spacing 150-300 m; bearing within +-30 deg of the dip direction; width 40-100 m | **`unverified`: no Grampians joint measure was found.** Research names the cause only ([B] "cracks along joints", "ranges cut by valleys along faults"). Not taken from the dip valleys: the measured valley spacing (04 `sig_numbers.json` c: median 560-640 m, CV 0.28-0.51) and splay (`valleys.json`) are used as checks on the result, not as inputs. "Erodes like mudstone" is `unverified` (crushed rock) |
| 10 | Threshold slope, hard cap | 34-47 deg | fit: C3 and the valid windows' cliff faces (90th percentile slope, 10 m DEM, 0-400 m east of the crest: 47.3 C5, 43.2, 36.6 C3, 34.9, 34.1). A finished slope used as the threshold the slumping step keeps rock at; no rock-mechanics source |
| 11 | Threshold slope, soft rock and debris | 9.0-15.2 deg | fit: C3 (apron slope p10 / median / p90 9.0 / 10.5 / 15.2, 04 `sig_numbers.json` d). 04 ruled out dry loose talus at its 30-35 deg resting angle as the apron (`angle_of_repose_talus_ruled_out`); this row is a soft-rock threshold slope, not that, and is `unverified` as a cause. The geology note's outwash "up to about 5%" (~3 deg) is the far fan foot, which the stream-power step makes, not this threshold |
| 12 | Ground east of the cuesta before erosion | rises east at 2.0-7.2 deg; falls south at about 15 m/km | measured: valid windows' east rise 7.2 (C5), 2.0, 2.3 (C3), 4.1, 5.3 (02: "2-3 deg" for C3); fall from 02's low line, 372 → 318 m |
| 13 | Erosion run length (K x time) | one value for all Seeds, fitted to C3: dip valleys about 36 m deep (C3: 24-52, `valleys.json`) | fit: C3 |
| 14 | Detail before erosion | random field, std 5.5-7.2 m under 60 m, 12.3-15.4 m under 120 m | measured: `causes_measured.json` `C3_detail_std_m_blur60_120_240` 5.5 / 12.3 / 25.3, `C5_...` 7.2 / 15.4 / 30.6. Today's detail used as the size of the pre-erosion roughness: `unverified` |
| 15 | Hard lens in the soft rock (the knob ridge) | one NE-trending lens, 800 m long, on the valley's east side | **`unverified` as a cause.** Its size is 02's knob (fit: C3). Geology [B][C] only says dykes and sills weather into ledges; nothing maps a lens here |
| 16 | Base level | west edge open at 305-395 m; south edge open at ~318 m where the creek leaves | measured `C3_west_edge_m_min_med_max` 305 / 327 / 395 (02 rounds it to 306-391); 02's low line ends at 318 m in the south |

Known gaps: rows 9, 11, 14 and 15 are `unverified` as causes; rows 6, 10, 11 and 13 are fits to C3; row 8's absolute K is fitted away by row 13.

Review 1 (agent a32db5f5, 2026-12-11 21:28): send-back on rows 3, 4, 6, 7, 9, 10, 11, 12, 14, 15, 16. Fixed as above; not re-reviewed (the card allows two reviews). Row 4's exclusion is kept, with its reason; the author may rule it the other way.

## As built (the final, `engine.py` value block; 2026-12-11 21:57)

Where the build differs from the table above, or adds a value the table does not have:

| Value | Built | Source or call |
|---|---|---|
| Row 7 ratio | 10-100, log scale | narrowed from 10-200: the K note gives "medium" confidence only on "a ratio of tens"; above 100 the cap never erodes in the run (call) |
| Row 8 soft K | 3e-6 | top of the note's base-K range (5e-8 to 3e-6); with row 13 only K x time matters |
| Row 13 run | 6 Myr, steps of 20 kyr | geology note [D] "~6 Ma" since the last uplift; longer runs (12-30 Myr) wore the cuesta away (log) |
| Model cell | 20 m, written at 10 m by linear interpolation | call: at 10 m the dip valleys are weaker (dip valleys are on 02's "keeps" list) |
| Creep (diffusion) | 0.002 m2/yr on soft rock, 5 % of that on bare cap | `unverified`; 0.002 is inside the LEM note's usual 0.001-0.01; the cap share is a fit (bare sandstone weathers slowly) |
| Soft bedrock threshold | gradient 1.25 | Roering et al. 1999, `unverified` here |
| Debris armour | debris K = hard K x ratio^0.2; threshold eases over 10 m of debris | Glade et al. 2017 (blocks armour the slope), `unverified` size; the 10 m is a fit (removes on/off bands) |
| Row 9 fractures | random field (beta 3), std 0.8 on log K share, no zones wider than 200 m, twice as long down-dip | `unverified` (no Grampians joint measure); replaces the zones of row 9 (straight zones made E-W grooves; log) |
| Strike-line bends | 100 m std | fit: the strip's crest bends 75-139 m std |
| Cap start | 250 m east of and 130 m above the drawn crest | fit: the run's own scarp retreat and cap lowering (so the finished crest lands in rows 2-3) |
| Row 12 east ground | starts 40 m above the valley; the east range's strike offset drawn 3-19 deg | 40 m `unverified`, fit (120 left hills; 20 gave no gain); offset: the valley-line card's strip measure |
| Row 14 detail | 5.5 m std under 60 m, no roughness above 120 m | C3's value; the cap at 120 m is a call (longer waves made deep pits) |

Not run from the pipeline: step 4 (a separate gully pass) and step 6 (gully texture). Tried and left out: nonlinear creep (Roering 1999; rounded the cliff away), cliff-only slumping (lost the apron), uplift of 200 m over the run (raised the west plinth), deposition (Yuan et al. 2019; no visible gain), a lower angle for fractured cap (no visible gain).

Libraries: NumPy, SciPy (BSD-3), numba (BSD-2), Pillow (MIT-CMU) for the checks. No code copied; every method written from its paper.

Added after review 2 (2026-12-11 22:04; values that had no row):

| Value | Built | Source or call |
|---|---|---|
| Crest x (`x0`) | 1300-2100 m drawn | measured: C3 crest x 1197 m, C5 2285 m (04 crest tracker), less the 250 m retreat; a position, so a shape more than a cause |
| Cap past the west edge (`past`) | 0-300 m | `unverified`; row 5 says "at or past the west edge"; the code does not use row 5's ~20 m rule |
| Valley floor fall | 13.5 m/km north to south | 02's low line, 372 → 318 m over 4 km |
| Bend smoothing | 1.2 km along strike | fit, no source |
| Fracture field slope | beta 3 | `unverified` |
| Knob lens sizes | 70 m half-width, 400 m ramp, 300 m body, 60 m nose; place and bearing drawn | fits to C3's knob (row 15); a drawn shape |

Review 2 also names as drawn shapes, not causes: the crest's bends, the east range's offset angle, the knob, and RETREAT/ZLIFT (set so the crest lands where C3's does). No published method is named for the bends, the graded lens, the east offset, the RETREAT/ZLIFT shift, the stretched fracture field, or the slump rule's share (half the largest excess, split by excess). Those are my own steps.
