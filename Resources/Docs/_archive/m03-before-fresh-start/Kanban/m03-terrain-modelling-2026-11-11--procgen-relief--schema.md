---
id: "m03-terrain-modelling-2026-11-11--procgen-relief--schema"
status: "verified"
priority: "high"
assignee: null
epic: "m03-terrain-modelling-2026-11-11"
dueDate: null
created: "2026-11-19T00:00:00.000Z"
modified: "2026-11-22T00:00:00.000Z"
completedAt: null
labels: ["m03", "wayfinder:task"]
order: "b12b"
---
# Schema: C3's features as measurable rows

Parent: `m03-terrain-modelling-2026-11-11--procgen-relief`. Brief: `Resources/Docs/Handoff/m03-procgen-relief.md`.

Turn C3 into a goal the generator can be checked against. Start from `Resources/Schemas/landforms/elements.md`, `c3-ranges.schema.json` and `Tools/landforms/check.py` (12 gating numbers). Iteration 10 of direct ridges passed all 12 and still looked wrong, so the schema is blind to what the author sees.

Add rows, using the research doc's validation findings, for at least:
- detail by feature size (reuse `dem_stats.texture_bands`: 20-50, 50-200, 200-1000 m);
- crest notches and knobs along the ridge (element E5);
- channel pattern: branching versus straight parallel channels (`Tools/ridges/spacing_check.py` has a first try);
- cliff band and plateau where C3 has them; how cut the lowland is.

Each row gets a C3 range (same method as the existing ranges: p10-p90 of instances, or min-max of 5 sub-windows) and a test that it tells C3 apart from `Tools/data/ridges_out/best/` or a smooth field. A row that can't is dropped or fixed.

Output: `Resources/Schemas/landforms/relief/` (row list and ranges) and `Tools/relief/schema.py` (one function: field in, pass/fail per row). The existing checker is reused, not copied.

Author decisions (2026-11-19, reopened): geomorphon range becomes leave-one-out (each C3 sub-window against the other four); add `Tools/data/ridges_out/traced_7_erosion` (round 2 Landlab comb) as a fifth test field the comb rows must fail.

## Test & pass requirements
1. C3 passes every row.
2. A row stays because C3 has the form, not because it catches an old field (autopsy fixes, 2026-11-21; the rows are reworked in `--autopsy-fixes` wave 3).
3. Row list and ranges written for the author in plain words.
4. The rows are diagnostics; the check the author judges is the form-by-form side-by-side (`c3-features.md`, "Forms"), and the author agrees with its list of forms still visibly wrong (autopsy P1, P5, P11; added 2026-11-22).

### Test (2026-11-22, at the author's request, against the post-autopsy tests above)

- **Tests changed:** removed `test_every_row_fails_somewhere`, `test_directional_rows_catch_...` and `test_zone_rows_catch_...` from `Tools/relief/tests/test_schema.py`. They enforced the retired keep rule (a row must fail an old field), and one asserted that `face_zone_width_ns_ratio` stays dropped, which RC7 names as the failure. The separation table still goes to `separation.md` as a diagnostic.
- `Tools/.venv/Scripts/python.exe -m pytest relief/tests/test_schema.py -q` (from `Tools/`): `5 passed, 3 warnings in 49.81s` (was 8 passed before the change).
1. C3 passes every row: `test_c3_passes_every_row` passes. Pass.
2. Forms section has the 12 C3 forms, each with words, model and a C3 next to Seed 42 crop; form 2 (face width north to south) is re-added. The dropped schema row is not restored: the form has its crop check, and rows no longer decide anything. Pass.
3. `rows.md` and the Forms section are in plain words. Pass.
4. `rows.md` opens by calling the rows diagnostics and points to Forms. Author's ruling, 2026-11-21, verbatim: "For the ridge crest cliff and slopes - I agree with these verdicts"; on form 11: "11 is clearly wrong but I'm not sure which pass is best to evaluate it" (judged at step 5, logged in `c3-features.md`). `overview.jpg` opened and read today. Pass.
- Held out: `rg -n "check.json|C2|C4|C5|C6|window_a" Tools/relief` printed nothing.
- Not run: the cause check (autopsy 2.7) for any form, `unverified`; the full `pytest relief` suite (only `test_schema.py`).

Status set to `verified`.

## Build notes

Re-test (orchestrator, 2026-11-19, after the author's two fixes): `pytest Tools/relief/tests/test_schema.py -q` 5 passed; held-out grep empty. Requirements 1-3 pass with the comb field added; leave-one-out uses the C3 cells outside each sub-window (the other four overlap it).

Test (orchestrator, 2026-11-19): `pytest Tools/relief/tests/test_schema.py -q` 5 passed in 46.48s; held-out grep empty. 1 pass (C3 33/33). 2 pass for every new row; E1 asymmetry and E2 local_relief_m are kept existing gates that do not separate (listed). 3 pass (rows.md). Open: geomorphon range is in-sample; comb rows not yet proven on a real comb field.

**What I built.** `Tools/relief/schema.py`: `check(z, cell=20.0)` gives each row's value, C3 range and pass/fail; `print_table(result)` prints it. Run `python -m relief.schema table` (from `Tools/`) for the four-field table, `... build` to rebuild ranges. Row list in plain words: `Resources/Schemas/landforms/relief/rows.md`; ranges: `.../relief/ranges.json`. Outputs: `Tools/data/relief_out/schema/separation.md` and `.json`. 12 new rows plus the existing checker's 21 attributes (by import from `measure.py` and `c3-ranges.schema.json`; the brief said 12 gated numbers, the schema file holds 21, so I kept all 21).

**Check run.** `Tools/.venv/Scripts/python.exe -m pytest Tools/relief/tests/test_schema.py -q` gave `5 passed in 32.99s` (after the second-pass changes). The held-out grep `rg -n "check.json|C2|C4|C5|C6|window_a" Tools/relief` found nothing.

**Test requirements.**
1. C3 passes every row (33 of 33).
2. Every new row fails on at least one of iteration 10, smooth, noise, comb. Two existing rows pass all four and do not separate: `E1 asymmetry` and `E2 local_relief_m`. Kept because the brief said keep the existing rows; they are gates, not tests of structure.
3. Plain-words row list written (rows.md).

**Separation table** (value per field; "fails" = which of iteration 10, smooth, noise and the round 2 comb miss C3's range):

| row | C3 range | C3 value | iteration 10 value | smooth value | noise value | comb (round 2) value | fails |
|---|---|---|---|---|---|---|---|
| band_40_100_vs_200_1000_log10 | -5.165 to -4.474 | -4.74 | -5.311 | -9.19 | -3.182 | -4.556 | iteration 10, smooth, noise |
| band_50_200_vs_200_1000_log10 | -3.571 to -3.044 | -3.316 | -3.715 | -6.746 | -2.129 | -3.147 | iteration 10, smooth, noise |
| crest_notches_per_km | 0.7937 to 1.19 | 1.071 | 0.3546 | nan | 2.273 | 0.3448 | iteration 10, smooth, noise, comb (round 2) |
| crest_knobs_per_km | 1.429 to 2.609 | 1.587 | 0.3571 | nan | 4.396 | 0.5376 | iteration 10, smooth, noise, comb (round 2) |
| crest_notch_depth_m | 18.39 to 46.98 | 20.06 | 209.6 | nan | 18.7 | 19.53 | iteration 10, smooth |
| channel_straight_share | 0.573 to 0.6282 | 0.5879 | 0.7725 | 0.8907 | 0.5578 | 0.7646 | iteration 10, smooth, noise, comb (round 2) |
| channel_junctions_per_km | 2.795 to 3.216 | 2.91 | 2.581 | 3.014 | 3.486 | 2.844 | iteration 10, noise |
| channel_order2plus_share | 0.3776 to 0.4565 | 0.4043 | 0.374 | 0.1626 | 0.4373 | 0.3655 | iteration 10, smooth, comb (round 2) |
| steep_share_percent | 7.191 to 16.04 | 11.81 | 16.59 | 1.78 | 80.07 | 12.28 | iteration 10, smooth, noise |
| lowland_slope_p90_deg | 9.257 to 13.9 | 10.65 | 14.13 | 7.867 | 61.68 | 13 | iteration 10, smooth, noise |
| geomorphon_distance_r10 | 0 to 0.0708 | 0.01812 | 0.2337 | 0.1946 | 0.4728 | 0.2675 | iteration 10, smooth, noise, comb (round 2) |
| geomorphon_distance_r15 | 0 to 0.0874 | 0.02193 | 0.2464 | 0.1698 | 0.4456 | 0.2611 | iteration 10, smooth, noise, comb (round 2) |
| E1 strike_deg | -1.178 to 12.81 | 4.748 | 3.669 | 6.504 | -10.94 | 10.95 | noise |
| E1 against_dip_median_slope_deg | 11.97 to 13.66 | 12.8 | 12.87 | 11.13 | 45.77 | 14.22 | smooth, noise, comb (round 2) |
| E1 against_dip_area_percent | 30.11 to 41.06 | 33.16 | 30.05 | 39.26 | 24.64 | 31.15 | iteration 10, noise |
| E1 with_dip_median_slope_deg | 3.728 to 15.66 | 5.699 | 13.7 | 6.207 | 46.46 | 9.86 | noise |
| E1 with_dip_area_percent | 36.57 to 49.27 | 44.02 | 35.47 | 45.71 | 25.84 | 32.62 | iteration 10, noise, comb (round 2) |
| E1 asymmetry | 0.7941 to 3.211 | 2.246 | 0.9026 | 1.794 | 0.9854 | 1.404 | - |
| E1 crest_height_min_m | 431.4 to 535.1 | 491.5 | 533.7 | nan | 254.9 | 416.7 | smooth, noise, comb (round 2) |
| E1 crest_height_median_m | 598.6 to 691.1 | 631.8 | 633.5 | nan | 496.6 | 579.4 | smooth, noise, comb (round 2) |
| E1 crest_height_max_m | 747.3 to 912.5 | 903.8 | 761.6 | nan | 750.7 | 850.5 | smooth |
| E2 band_spacing_m | 1897 to 2000 | 1973 | 2000 | 1973 | 1874 | 1973 | noise |
| E2 local_relief_m | 263.5 to 417.9 | 349 | 335 | 334.8 | 363.9 | 305.9 | - |
| E2 valley_floor_slope_deg | 2.807 to 8.012 | 2.971 | 7.737 | 3.322 | 45.6 | 6.615 | noise |
| E2 hypsometric_integral | 0.1987 to 0.2832 | 0.2237 | 0.2376 | 0.2317 | 0.4834 | 0.182 | noise, comb (round 2) |
| E3 hogback_share_percent | 0.205 to 1.488 | 1.119 | 2.086 | 0 | 51.57 | 0.726 | iteration 10, smooth, noise |
| E3 block_tilt_contrast_deg | 4.518 to 12.41 | 6.371 | nan | nan | 20.6 | 9.897 | iteration 10, smooth, noise |
| E3 crest_sharpness_m | 98 to 134 | 115 | 100 | nan | 40 | 145 | smooth, noise, comb (round 2) |
| E8 drainage_density_km_per_km2 | 1.851 to 2.354 | 2.092 | 1.852 | 1.015 | 1.875 | 1.924 | smooth |
| E8 stream_bearing_vs_strike_deg | 47.8 to 88.81 | 77.46 | 86.92 | 35.27 | 70.02 | 60.86 | smooth |
| E8 headwater_above_median_share | 0.2222 to 0.3571 | 0.2667 | 0.2162 | 0.1875 | 0.1538 | 0.3 | iteration 10, smooth, noise |
| E9 top_slope_deg | none | nan | nan | 5.559 | nan | 6.031 | smooth, comb (round 2) |
| E9 high_ground_share_percent | 0 to 0 | 0 | 0 | 1.251 | 0 | 0 | smooth |


**Number to beat (geomorphon distance to C3):** iteration 10 scores 0.234 at radius 10 and 0.246 at radius 15; the round 2 comb scores 0.268 and 0.261, no better. C3's leave-one-out range tops out at 0.071 and 0.087. Smooth 0.19 and 0.17; noise 0.47 and 0.45.

**Dropped:** `lowland_local_relief_m`: C3's range is 16.6 to 42.3 m (one sub-window holds the cliff), iteration 10 (39.3) and smooth (16.5) both pass it; only noise (239) fails.

**Weak rows (they separate, barely).** `channel_junctions_per_km`: iteration 10 is 2.58 against a C3 low of 2.80. `channel_order2plus_share`: 0.374 against 0.378. `crest_notch_depth_m`: noise passes it. Treat these as supporting, not decisive. The best comb detectors are `channel_straight_share` (iteration 10 0.77, C3 0.57 to 0.63) and the geomorphon rows.

**Dials (all placeholders, none tuned to a result; no citation except where stated).** Flatness threshold 1 degree (GRASS manual default, `unverified` for 20 m cells); geomorphon radii 10 and 15 cells; notch and knob prominence 10 m; cliff threshold 30 degrees; lowland = below the 40th height percentile; sub-window median scoring (existing checker's rule). The 10-class lookup from counts of higher and lower directions is my own reduction of the paper's, not its table.

**Choices and gaps for the author.**
- The 20-50 m band can't exist on 20 m cells (Nyquist 40 m); I used 40-100 m beside `texture_bands`' 50-200 and 200-1000 m.
- C3's geomorphon range is now **leave-one-out** (author ruling): each sub-window is scored against the histogram of C3 cells outside it. The author said "the other four"; those overlap it heavily (3 km windows in a 4 km field), so I used the cells outside it. This widened the range from 0.028 and 0.032 to 0.071 and 0.087.
- C3 has no plateau, so the "plateau" row is the existing E9 row and demands none. It cannot tell a good plateau from a bad one.
- **Round 2 comb added as a fifth field** (`traced_7_erosion/z_eroded.npy`, flipped north-up and cropped to 200 x 200 as `spacing_check` does). It **fails** crest notches, crest knobs, `channel_straight_share` (0.765 against 0.573 to 0.628), `channel_order2plus_share`, both geomorphon rows, and 8 existing rows. It **passes** both detail-band rows, `crest_notch_depth_m`, `channel_junctions_per_km` (2.84), `steep_share_percent` and `lowland_slope_p90_deg` (13.0): the comb has plenty of small detail, so the detail rows do not catch it. I loosened nothing.
- `spacing_check.strahler` has a fixed window size; I set its module variable `N` per call to run on sub-windows (a shortcut; it is restored after).
- Iteration 10's file is 201 x 201; I dropped the last row and column to match C3's 200 x 200.
- The "smooth" field is C3 blurred (sigma 6 cells); "noise" is seeded 1/k^1.5 random-phase noise at C3's mean and spread. Both are my choices.
- Iteration 10 now fails 5 of the existing rows (the two facing-area shares, hogback share, block tilt contrast, headwater share), so the "passed all 12" in the brief was a different set (probably the held-back one, not opened). `unverified`.
- Tests take about 33 s; `check` about 8 s per field.

**Changed after the author ruled (second pass).** Geomorphon range now leave-one-out (ranges.json rebuilt). Comb field added to `reference_fields()`, the table and tests. The test margin for the geomorphon row went from 5x to 2.5x C3's high, because the honest range is wider; the row itself is unchanged. The determinism test now rescores the seeded noise field once against the table, to keep the run short.

**Third pass: directional rows (2026-11-19, handoff `m03-procgen-relief-2`). Status back to `ready-to-test` because the requirements grew.**
- **New rows (12)** in `schema.py` `directional_rows`; ranges in `ranges.json` (old rows unchanged). Plain words in `rows.md`; table and reasons in `c3-features.md`. Groups: across/along change (`anisotropy_100m`, `_500m`), E-W section repeat (`profile_repeat_2000m`, `_3000m`), flat floor (`flat_floor_share`, `flat_width_middle_m`, `flat_width_south_m`), `slope_east_deg`, `trunk_angle_deg`, `tributary_bend_deg`, `crest_fall_m_per_km`, `crest_bend_deg`.
- **Range method:** min-max of the five 3 x 3 km sub-windows, except `profile_repeat_3000m`, which needs the whole window (p10-p90 of C3's 50 section pairs).
- **Keep rule (my reading of "fails smooth, noise, comb, gen 42 and it10"):** a row is kept if C3 passes it and generator Seed 42 or iteration 10 fails it. A direction row can't fail every field: blurred C3 keeps C3's direction. **Confirmed by the author, 2026-11-19.**
- Which fields fail each row is in `Tools/data/relief_out/schema/separation.md`. Every kept row fails iteration 10, generator Seed 42 or both. Weak rows: `crest_bend_deg` (only iteration 10 fails, 6.5 against a high of 5.9) and `crest_fall_m_per_km` (only iteration 10 and noise fail).
- **Dropped** (pass both target fields): `anisotropy_1000m`, `flat_width_north_m`, `slope_west_deg`, `slope_middle_deg`.
- **Generator Seed 42** is a sixth reference field, frozen as `Tools/data/relief_out/schema/gen42_rejected_heightfield.png`, so later generator changes don't move the table.
- **Method dials** are placeholders, none tuned: floor under 3 deg, trunk at least 1 km2, channel 0.02 km2, near 200 m and far 500 m, crest step 100 m.
- **Faster cycles:** `python -m relief.batch NAME [--preview] [--seeds ..] "label:dial=v,..."` scores N variants in one process. It writes `Tools/data/relief_out/batch/NAME/`:
  - `sheet.jpg`: at most 480 px wide and under 60 KB; hillshade plus stacked E-W and N-S sections;
  - `sheet.png`;
  - `table.md`.
- **Preview and cache:** `--preview` runs at 40 m (correlation with 20 m 0.9998, median difference 1.1 m) and scores only the direction rows. A variant takes about 4 s, against about 18 s at full. Eroded fields are cached on disk, keyed by Seed and dials: about 0.8 s on a re-run. The cache is of the eroded field, not the base, because the base takes 0.06 s and erosion 13 s.
- **Tests:** `pytest -m fast` runs in about 20 s; the full run is about 60 s.

**Test (2026-11-19):**
- `pytest relief/tests` (full): 26 passed, 1 xfailed, 58.5 s. That was before `test_batch.py` was added.
- `-m fast`: 21 passed, 1 xfailed, 20.1 s.
- `test_batch.py`: 2 passed. `test_schema.py -m fast`: 2 passed.
- Final full run after all edits: 28 passed, 1 xfailed in 58.15s.
- Held-out grep `rg -n "check.json|C2|C4|C5|C6|window_a" Tools/relief`: no matches.

### Part 4: C3 gaps (2026-11-20)

- Sonnet agent added five rows (`face_zone_slope_deg`, `cliff_drop_ns_ratio`, `floor_widening_m`, `trunk_sinuosity`, `east_relief_m`). It dropped two that don't separate (`face_zone_width_ns_ratio`, `west_ledges_per_km`). Old ranges are unchanged; its `test_schema.py` run was `8 passed`.
- Report: `Resources/Docs/Explainers/m03-relief4-process-report.md`. Trace table rows 5 to 18 updated in `Resources/Schemas/landforms/relief/c3-features.md`.
- Checks: `pytest relief` gives `38 passed, 2 xfailed` (strike is a new xfail, crest minimum as before). The held-out grep prints nothing.
- Not checked: the pictures. The session hit its image limit, so zone presence and faults in the picture are `unverified` and need your look. Status stays `ready-to-test`.
