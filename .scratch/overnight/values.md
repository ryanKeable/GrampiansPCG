# Overnight composition: the cause values and where each comes from

Card: `Resources/Docs/Kanban/m03r-overnight-composition-2026-12-11.md`. Method: the research's "Recommended pipeline" (`Resources/Docs/Research/m03-terrain-modelling-2026-11-11--procgen-relief-methods.md`): layered rock base with hardness, detail noise, stream-power valley cutting with K from the rock, slumping with the rest angle set by hardness.

The Seed draws only the causes below (rock layers, hardness, tilt, weak zones, where the ground stood before erosion), inside the ranges given. Shapes (cliff, apron, dip valleys, saddles, creek) are not drawn: they come out of the erosion run.

Measures: `.scratch/overnight/measure.py` → `out/causes_measured.json`, on 04's 16 km strip (20 m; C5 = strip rows 0-200, C3 = rows 400-600). Windows of 4 km; windows 100-300 and 200-400 cross the ridge gap (crest row jumps of 132 m) and are not used. "Valid windows" below = rows 0-200 (C5), 300-500, 400-600 (C3), 500-700, 600-800.

| # | Cause | Value or range the Seed draws in | Source |
|---|---|---|---|
| 1 | Rock column (top down) | hard quartz sandstone cap (Mt Difficult Subgroup) over soft mudstone (Silverband Formation) | `m02-...--grampians-geology.md` [B]: the three packages, Silverband soft and forming valleys, Mt Difficult hard and forming the cliffs; the cuesta = "tilted hard and soft layers, then differential erosion" |
| 2 | Strike bearing of the cap's outcrop | -13 to +13 deg (C3 +5.0) | measured: valid windows' crest bearing -12.9, -11.5, +5.0, +5.7, +13.4 |
| 3 | Cap top height at the outcrop, Patch middle | 557-761 m (C3 south half mean to north half mean); C3 mean 659 | measured: `C3_south`, `C3_north` crest means |
| 4 | Plunge (rise of the cap top northward along strike) | +12 to +99 m/km | measured: valid windows with the summit north: +11.8, +14.9, +98.9 (C3). Windows with the summit south (C5 -25.6, 300-500 -37.0) are left out: 02 keeps "the summit near the north end" |
| 5 | Dip of the cap's top surface (the dip slope) | 9-16 deg, but never so gentle that the cap top stays more than ~20 m above the valley level at the west edge | measured: valid windows' median interfluve gradient 8.7, 10.1, 13.3 (C3; p25-p75 11.3-17.4), 15.9, 16.0. 02: "falling west to about the valley's level at or past the west edge"; C3 west edge 305-395 m (measured), within ~20 m of the creek's height (02) |
| 6 | Cap thickness | 61-285 m (C3 cliff height p10-p90), centred on 143 m | measured: 04 `sig_numbers.json` d (cliff height p10/median/p90 62/143/286). Field note [E] "hard sandstone beds about 150 m thick" (`unverified`) agrees |
| 7 | Hard-to-soft erodibility ratio | 15-37 | `m03-...--sandstone-erodibility-k.md`: strength route ratio 15-37 (summary "ratio 30, 10 to 200") |
| 8 | Soft K (m 0.5, n 1) | 3e-7 m^0 /yr (research "base K") with run time fitted (row 13) | same note: base K 3e-7 (5e-8 to 3e-6), low confidence on absolute K, so only K x time matters and it is fitted |
| 9 | Weak zones (joints / small faults) across the cap, eroding like the soft rock | spacing: min gap 220-280 m, median 560-640 m, CV 0.28-0.51; each zone's bearing within +-11 deg of the dip direction (splay 200 m/km) | measured (04 `sig_numbers.json` c, dip-valley spacing 400-600 m west of the crest, 16 km strip); splay 200 m/km from `.scratch/dip-valleys/out/valleys.json` (C3). Research: [B] "cracks along joints", "ranges cut by valleys along faults". Erodes like mudstone: `unverified` (crushed rock), chosen so it adds no new number. Zone width: no source (40-100 m), `unverified`, checked by changing it |
| 10 | Rest angle, hard cap | 35-47 deg | measured: 90th percentile slope, 10 m DEM, 0-400 m east of the crest: C3 36.6, neighbours 34.1-49.1 |
| 11 | Rest angle, soft rock and debris | 10.5-15.2 deg | measured: C3 apron slope median 10.5, p90 15.2 (04 `sig_numbers.json` d) |
| 12 | Ground east of the cuesta before erosion | rises east at 2-3 deg (C3 2.3; 02 "2-3 deg"); falls south at about 15 m/km (02's low line, 372 → 318 m) | 02 and measured (`east_rise_deg_median`, C3 window 2.3) |
| 13 | Erosion run length (K x time) | one value for all Seeds, fitted to C3: dip valleys about 36 m deep (C3: 24-52, `valleys.json`) | fit: C3 |
| 14 | Detail before erosion | random field, std 5.5 m at under 60 m, 12 m under 120 m (C3's std of height minus its 60 / 120 m blur) | measured on C3 (C5: 7.2 / 15.4) |
| 15 | Hard lens in the soft rock (the knob ridge) | one NE-trending lens, 800 m long; standing ~120 m above the valley after erosion | 02: "an 8 deg tail climbing 375 → 492 m over about 800 m". Geology [B][C]: dykes and sills weather into ledges. Its position is drawn on the valley's east side |
| 16 | Base level | west edge and south edge open at the valley's height (306-391 m west, ~318 m at the creek's south end) | 02 and measured `C3_west_edge` 305/327/395 |

Known gaps: row 9's zone width and "erodes like mudstone"; row 8's absolute K (fitted away by row 13); row 15's position.
