# Data gate: form 6 try 5 (summit and crest, summit_crest=True, Seeds 42/101/202)

Summary: raw results, no ruling. Seed 303 not run or reported. No code under `Tools/relief/` edited, nothing committed, no card status changed.
- Run: `Tools/data/relief_out/f6_try5`, baseline `f5_try7`. Seed 42 rerun in `f6_try5_d7`.
- Pass: D1 fast suite (68 passed), `test_crest.py` (11 passed), `test_west_lowland.py` (14 passed), D7 Seed 42 hash matches, D6 PNG present.
- Summit box (D4, ±30 % of C3): FAIL. 42 fails at 120 and 240 m; 101 and 202 fail at 240 m. f5_try7 fails 101 and 202 at all four scales.
- D5 regularity reads 0.000 for C3 and all Seeds at bearing 5 and at 7.8. It cannot separate anything on this box, so it is not a pass or a fail.
- Crest N margin 630 / 810 / 770 m (f5: 570 / 10 / 30 m; C3 570 m). Crest x at y 3900: 1186 / 1160 / 1028 m (f5: 1534 / 2004 / 2238 m). The derived C3 value is 1012 m, not the 2070 in the brief (see Not done).
- D3 frozen rows: 22 / 22 / 23 of 26 (f5: 23 / 20 / 20). Net: 42 down one, 101 up two, 202 up three.
- Change map vs f5_try7: south of y 1750 almost untouched (0.29 / 0.23 / 0.0 % of cells moved). South of y 2500: 6.5 / 9.2 / 11.0 %.
- Pits over 6 m: four new (one on 42, two on 101, one on 202). Deepest new: 16.5 m at (1114, 3570) on 101. The deepest pit on 101, 22.5 m at (1435, 2765), is within 71 m of an f5 pit, so not new.
- E2 hill: identical to f5_try7 on all three Seeds (one 1 m rounding difference on 101).
- Coordinate fix: the pit y values in the f6_try3 gate doc are north-origin, not south (see the convention note below).

## Coordinate convention

Patch metres, x east from the W edge, y north from the S edge (SW corner origin). The 20 m field from `measures.seed_grid` is north-up (row 0 = north). The raw 4 m Seed export is south-first (row 0 = south, checked: the raw Seed 42 peak sits at row 844, which is y 3378 south-origin and matches the crest tool's peak at (1230, 3390)). The pit list in this doc converts from the raw array as `y_south = (row + 0.5) * 4`.

The f6_try3 gate read the raw array as north-up, so its pit y values are north-origin, not south. Its pit printed at (1639, 1122) is (1639, 2878) south-origin, and its f5 pit printed at (3816, 2951) is (3816, 1049) south-origin. The old note that the 202 pit "matches the builder" was made on the wrong y and is not established.

## Results

| # | Check | Result | Evidence |
|---|---|---|---|
| D1 | `pytest relief -m fast -q` | PASS. 68 passed, 55 deselected, exit 0, 1 warning. | `gate_data/d1_fast.log` |
| D1 | `pytest relief/tests/test_crest.py -q` | PASS. 11 passed. | `gate_data/d1_crest.log` |
| D1 | `pytest relief/tests/test_west_lowland.py -q` | PASS. 14 passed. | `gate_data/d1_west_lowland.log` |
| D7 | Seed 42, `f6_try5_d7` vs `f6_try5` | PASS. Both `10109f75…8ce6`, identical. f5_try7 is `646f31ae…` (different, as expected with summit_crest on). | `gate_data/d7_sha256.txt`, `d7.stdout.txt` |
| crest_row | f6_try5 vs f5_try7 vs C3 | See the crest table. | `gate_data/crest_row.txt`, `crest_row_f5_try7.txt` |
| crest y 3900 | Derived, same ±100 m averaging as crest_row | See the table below. | `gate_data/crest_y3900.log`, `crest_y3900.json` |
| D4 | Summit box `1000,3200,1700,3900`, ±30 % of C3, bearing 5 | FAIL. See the D4 table. | `gate_data/d4_d5_summit_f6_try5.txt`, `.json` |
| D5 | Same box, bearing 5 and bearing 7.8 | Uninformative: every value 0.000, C3 included. | `gate_data/d4_d5_summit_f6_try5.txt`, `d5_bearing7p8_diag.txt` |
| D3 | Frozen gate rows vs f5_try7 | 22 / 22 / 23 of 26. See the swap table. | `gate_data/d3_rows.log`, `d3_rows.json` |
| Change | Share of cells moved > 0.5 m | See the change table. | `gate_data/change_map_pits.json` |
| hill_row | E2 hill, one per Seed | Same as f5_try7 (101 above floor 146 vs 145 m). | `gate_data/hill_row.txt`, `hill_row_f5_try7.txt` |
| Pits | Closed basins over 6 m, 4 m export | See the pits table. | `gate_data/change_map_pits.json` |
| D6 | `contours_vs_c3.png` | PRESENT in the run folder, not re-rendered or viewed. | existence only |

## Crest row (`relief.tests.crest_row`, 20 m north-up field)

Coordinates: x east from the W edge; y from the S edge (SW origin).

| Row | Top height (m) | Top (x, y) | N margin (m) | N edge height (m) | Saddles ≥ 30 m | Crest x at y 0 / 2000 / 4000 (m) |
|---|---|---|---|---|---|---|
| C3 | 910 | (1350, 3430) | 570 | 734 | 3 | 1035 / 1252 / 1008 |
| f6_try5 42 | 985 | (1230, 3370) | 630 | 752 | 6 | 938 / 1348 / 1212 |
| f6_try5 101 | 922 | (1470, 3190) | 810 | 742 | 6 | 975 / 1568 / 1158 |
| f6_try5 202 | 893 | (1450, 3230) | 770 | 662 | 6 | 325 / 1490 / 1032 |
| f5_try7 42 | 865 | (1430, 3430) | 570 | 829 | 6 | 938 / 1348 / 1545 |
| f5_try7 101 | 913 | (2050, 3990) | 10 | 899 | 6 | 975 / 1568 / 2012 |
| f5_try7 202 | 896 | (2270, 3970) | 30 | 883 | 6 | 325 / 1490 / 2250 |

Crest x at y 3900 (derived: mean crest x within ±100 m of y 3900, as crest_row does for y 0/2000/4000; the tool itself does not print y 3900):

| Seed | C3 | f5_try7 | f6_try5 |
|---|---|---|---|
| 42 | | 1534 | 1186 |
| 101 | | 2004 | 1160 |
| 202 | | 2238 | 1028 |
| C3 | 1012 | | |

## D4 summit box: std of detrended height (m), ±30 % band

| Seed | 20 m | 60 m | 120 m | 240 m |
|---|---|---|---|---|
| Band | 2.156-4.004 | 9.330-17.327 | 18.375-34.125 | 30.312-56.293 |
| C3 | 3.080 | 13.328 | 26.250 | 43.302 |
| f6_try5 42 | 3.252 ok | 17.159 ok | 38.727 FAIL | 72.632 FAIL |
| f6_try5 101 | 2.506 ok | 13.196 ok | 31.396 ok | 60.036 FAIL |
| f6_try5 202 | 2.434 ok | 12.481 ok | 30.482 ok | 66.253 FAIL |
| f5_try7 42 (reference) | 2.259 ok | 9.744 ok | 20.726 ok | 35.935 ok |
| f5_try7 101 (reference) | 1.339 FAIL | 6.138 FAIL | 13.392 FAIL | 26.112 FAIL |
| f5_try7 202 (reference) | 1.263 FAIL | 5.309 FAIL | 10.868 FAIL | 21.606 FAIL |

The band is a guess at ±30 % of C3, as in the earlier gates. The f5 rows are shown for comparison only.

D5 (`--bearing 5`): autocorrelation peak 0.000 m at 0 m for C3, 42, 101 and 202. The bearing 5 choice follows the main-box gates (`form_bands ... --bearing 5`); the earlier summit-box D4 run had no bearing. At bearing 7.8 (the recipe's strike) the result is the same. The zero reading is a tool result, not evidence of regularity or its absence. Not diagnosed.

## D3 swaps (frozen gate rows, f6_try5 vs f5_try7)

| Seed | f5_try7 pass | f6_try5 pass | Gained (fail to pass) | Lost (pass to fail) |
|---|---|---|---|---|
| 42 | 23 of 26 | 22 of 26 | B:against_dip_median_slope_deg | B:crest_sharpness_m, B:strike_deg |
| 101 | 20 of 26 | 22 of 26 | B:crest_sharpness_m, B:plunge_south_m_per_km | none |
| 202 | 20 of 26 | 23 of 26 | B:crest_sharpness_m, B:plunge_south_m_per_km, B:strike_deg | none |

## Change map vs f5_try7 (20 m field, cells moved > 0.5 m)

| Seed | Share of Patch moved | South of y 1750 | South of y 1900 | South of y 2500 | East of thalweg | Max change (m) |
|---|---|---|---|---|---|---|
| 42 | 29.7 % | 0.29 % (50 of 17,400 cells) | 0.69 % (132 of 19,000) | 6.5 % (1,624 of 25,000) | 0.02 % (13,231 cells) | 434 |
| 101 | 33.2 % | 0.23 % (40 of 17,400) | 0.78 % (148 of 19,000) | 9.2 % (2,291 of 25,000) | 0.02 % (13,076 cells) | 460 |
| 202 | 36.2 % | 0.00 % (0 of 17,400) | 0.60 % (114 of 19,000) | 11.0 % (2,758 of 25,000) | 1.25 % (13,421 cells) | 474 |

- Each share is moved cells over all cells in that region. "East of thalweg" is the mask from `relief.tests.hill_row.east_region` on f5_try7, as in the earlier gate.
- Max change south of y 2250 from the macro: not reported. The run folder holds no macro file.
- The change map uses the 20 m field, not the 4 m export. The pits use the 4 m export.
- The ruling on forms 1-5 (must not move beyond what follows the crest) is for the author and the gate to read. Not ruled here.

## Pits over 6 m (4 m export, `generator._pits`, Patch coordinates, y from the S edge)

| Seed | f5_try7 | f6_try5 | New in f6 (not within 150 m of an f5 pit) |
|---|---|---|---|
| 42 | (3782, 559) 6.5 m | (1066, 3014) 15.1 m; (3782, 559) 6.5 m | (1066, 3014) 15.1 m |
| 101 | (1470, 2827) 8.3 m | (1435, 2765) 22.5 m; (1114, 3570) 16.5 m; (1260, 3202) 6.3 m | (1114, 3570) 16.5 m; (1260, 3202) 6.3 m. (1435, 2765) is 71 m from the f5 pit, so not counted as new |
| 202 | (3816, 1049) 10.9 m | (1642, 2740) 14.2 m; (3816, 1049) 10.9 m | (1642, 2740) 14.2 m |

## Not done or unverified
- Seed 303: not run, not reported.
- D5: reads 0.000 on C3 and every Seed at both bearings tried. Not a pass. Cause not diagnosed.
- Crest y 3900: derived here, not a crest_row output. C3 comes out at 1012 m, not the "about 2070" in the brief. The 2070 may be a different feature (an east face or the east edge of the summit). Not resolved.
- Dip and lowland D4 boxes (forms 1 and 3): not run.
- The D4 band is a ±30 % guess around C3, as in the earlier gates.
- D6 contour PNG: existence checked only; not re-rendered or viewed.
- Pit "new" uses a 150 m match radius. A different radius changes which pits count as new.
- The change-metric sanity check (f5_try7 against its own rerun) was not repeated for this gate.
- Macro change south of y 2250: not held in the run folder, not reported.

## Files (Tools/data/relief_out/f6_try5/gate_data/)
Scripts: `d3_rows.py`, `change_map_pits.py`, `crest_y3900.py` (new for this gate, adapted from the f6_try3 gate scripts). Outputs: `d1_fast.log`, `d1_crest.log`, `d1_west_lowland.log`, `d7.stdout.txt`, `d7_sha256.txt`, `crest_row.txt`, `crest_row_f5_try7.txt`, `crest_y3900.log`, `crest_y3900.json`, `hill_row.txt`, `hill_row_f5_try7.txt`, `d4_d5_summit_f6_try5.txt`, `d4_d5_summit_f6_try5.json`, `d4_d5_summit_f5_try7.txt`, `d4_d5_summit_f5_try7.json`, `d5_bearing7p8_diag.txt`, `d5_bearing7p8_diag.json`, `d3_rows.log`, `d3_rows.json`, `change_map_pits.log`, `change_map_pits.json`.

Run folder `Tools/data/relief_out/f6_try5_d7` created (Seed 42 only). Written by the data-gate runner, 2026-12-06. No code under `Tools/relief/` edited, nothing committed.
