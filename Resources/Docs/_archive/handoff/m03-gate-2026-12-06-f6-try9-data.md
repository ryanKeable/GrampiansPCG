# Data gate: form 6 try 9 (summit and crest, summit_crest=True, Seeds 42/101/202)

Summary: raw results, no ruling. Seed 303 not run or reported. No code under `Tools/relief/` edited, nothing committed, no card status changed.
- Run: `Tools/data/relief_out/f6_try9`, baseline `f5_try7`. Seed 42 rerun in `f6_try9_d7`.
- Pass: D1 fast suite (69 passed), `test_crest.py` (12 passed), `test_west_lowland.py` (14 passed). D7 Seed 42 hash matches. D6 PNG present (existence only).
- Summit box (D4, ±30 % of C3): FAIL overall. Seed 42 passes all four scales. Seeds 101 and 202 fail at 20, 60 and 120 m and pass at 240 m.
- East face (crest x at y 3900): 1124 / 1196 / 1230 m (f5_try7: 1534 / 2004 / 2238 m; C3: 1012 m by the same measure).
- N edge: no rise over 30 m north of the summit on any Seed.
- Hill row (E2): identical to f5_try7 on all three Seeds.
- D3 frozen rows: 23 / 20 / 19 of 26 (f5_try7: 23 / 20 / 20).
- Change map vs f5_try7: no cells moved south of y 1750 or y 1900. South of y 2500: 1.4 / 5.5 / 3.8 %.
- Pits over 6 m: three new on Seeds 42 and 202 (two on 42, one on 202). The f5 pit on 101 is gone. No pit deepened by more than 3 m.

## Coordinate convention

Patch metres: x east from the W edge, y from the S edge (SW corner origin). All y values in this doc use that convention.
- The 20 m field from `measures.seed_grid` is north-up (row 0 = north). Conversion: `y_south = 4000 - y_north`.
- The raw 4 m export is south-first (row 0 = south). Pit coordinates: `y_south = (row + 0.5) * 4`, as in the try5 gate.
- Each pit, crest top and hill top is reported at its own measured position (centre of mass or argmax), not at a grid corner.

## Results

| # | Check | Result | Evidence |
|---|---|---|---|
| D1 | `pytest relief -m fast -q` | PASS. 69 passed, 55 deselected, exit 0. (try5 gate: 68. One more fast test now collected.) | `gate_data/d1_fast.log` |
| D1 | `pytest relief/tests/test_crest.py -q` | PASS. 12 passed. (try5 gate: 11.) | `gate_data/d1_crest.log` |
| D1 | `pytest relief/tests/test_west_lowland.py -q` | PASS. 14 passed. | `gate_data/d1_west_lowland.log` |
| D7 | Seed 42, `f6_try9_d7` vs `f6_try9` | PASS. Both `6d26c96f…91bb`, identical. f5_try7 is `646f31ae…`, different. | `gate_data/d7_sha256.txt`, `d7.stdout.txt` |
| crest_row | f6_try9 vs f5_try7 vs C3 | See the crest table. | `gate_data/crest_row.txt`, `crest_row_f5_try7.txt` |
| east face y 3900 | Derived, same ±100 m averaging as crest_row | See the table below. | `gate_data/crest_y3900.log`, `crest_y3900.json` |
| N edge | Crest height, y 3000 to 4000, 100 m steps | No rise over 30 m north of the summit. See the profile table. | `gate_data/nedge_profile.py`, `nedge_profile.json` |
| Hill | E2 hill, one per Seed | Identical to f5_try7 (`diff` shows no difference). | `gate_data/hill_row.txt`, `hill_row_f5_try7.txt` |
| D4 | Summit box `1000,3200,1700,3900`, ±30 % of C3, `--no-d5` | FAIL overall. Seed 42 passes all four scales. 101 and 202 fail at 20, 60, 120 m. | `gate_data/d4_summit_f6_try9.txt`, `.json` |
| D5 | Not run | Skipped on purpose (`--no-d5`), as instructed. | none |
| D3 | Frozen gate rows vs f5_try7 | 23 / 20 / 19 of 26. See the swap table. | `gate_data/d3_rows.log`, `d3_rows.json` |
| Change | Share of cells moved > 0.5 m | See the change table. | `gate_data/change_map_pits.json` |
| Pits | Closed basins over 6 m, 4 m export | See the pits table. | `gate_data/change_map_pits.json` |
| D6 | `contours_vs_c3.png` | PRESENT in the run folder (1,992,035 bytes). Not re-rendered or viewed. | existence only |

## Crest row (`relief.tests.crest_row`, 20 m north-up field)

| Row | Top (m) | Top (x, y) | N margin (m) | N edge (m) | Saddles ≥ 30 m | Crest x at y 0 / 2000 / 4000 (m) |
|---|---|---|---|---|---|---|
| C3 | 910 | (1350, 3430) | 570 | 734 | 3 | 1035 / 1252 / 1008 |
| f6_try9 42 | 902 | (1430, 3410) | 590 | 760 | 5 | 938 / 1348 / 1128 |
| f6_try9 101 | 843 | (1710, 3190) | 810 | 678 | 5 | 975 / 1568 / 1182 |
| f6_try9 202 | 901 | (1530, 3190) | 810 | 685 | 5 | 325 / 1490 / 1240 |
| f5_try7 42 | 865 | (1430, 3430) | 570 | 829 | 6 | 938 / 1348 / 1545 |
| f5_try7 101 | 913 | (2050, 3990) | 10 | 899 | 6 | 975 / 1568 / 2012 |
| f5_try7 202 | 896 | (2270, 3970) | 30 | 883 | 6 | 325 / 1490 / 2250 |

## East face x at y 3900 (derived, mean crest x within ±100 m of y 3900)

| Seed | C3 | f5_try7 | f6_try9 |
|---|---|---|---|
| 42 | | 1534 | 1124 |
| 101 | | 2004 | 1196 |
| 202 | | 2238 | 1230 |
| C3 | 1012 | | |

The crest_row tool does not print y 3900; this uses the same averaging at y 3900. The try5 gate's note that C3 "is about 2070" for the face is not reproduced: by this measure C3 gives 1012 m (its high line). Not resolved here.

## N-edge profile: crest height (m) by y (m from S edge), ±50 m averaging

| Row | 3000 | 3100 | 3200 | 3300 | 3400 | 3500 | 3600 | 3700 | 3800 | 3900 | 4000 | Summit (y, m) | Rise > 30 m north of summit |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C3 | 762 | 804 | 853 | 888 | 905 | 909 | 864 | 821 | 807 | 756 | 726 | 3430, 910 | none |
| f6_try9 42 | 729 | 727 | 775 | 849 | 890 | 853 | 790 | 763 | 767 | 764 | 756 | 3410, 902 | none |
| f6_try9 101 | 767 | 828 | 832 | 754 | 695 | 698 | 706 | 698 | 678 | 677 | 678 | 3190, 843 | none |
| f6_try9 202 | 714 | 816 | 893 | 863 | 776 | 736 | 710 | 709 | 698 | 686 | 685 | 3190, 901 | none |

For 202 the largest step is +77 m from y 3100 to 3200. That step climbs to the summit at y 3190 and is not north of it. The profile falls from the summit to the north edge.

## D4 summit box: std of detrended height (m), ±30 % band

| Seed | 20 m | 60 m | 120 m | 240 m |
|---|---|---|---|---|
| Band | 2.156-4.004 | 9.330-17.327 | 18.375-34.125 | 30.312-56.293 |
| C3 | 3.080 | 13.328 | 26.250 | 43.302 |
| f6_try9 42 | 2.897 ok | 13.427 ok | 28.648 ok | 50.412 ok |
| f6_try9 101 | 1.470 FAIL | 6.976 FAIL | 15.969 FAIL | 30.608 ok |
| f6_try9 202 | 1.524 FAIL | 7.689 FAIL | 18.247 FAIL | 36.299 ok |
| f5_try7 42 (reference) | 2.259 ok | 9.744 ok | 20.726 ok | 35.935 ok |
| f5_try7 101 (reference) | 1.339 FAIL | 6.138 FAIL | 13.392 FAIL | 26.112 FAIL |
| f5_try7 202 (reference) | 1.263 FAIL | 5.309 FAIL | 10.868 FAIL | 21.606 FAIL |

The band is a guess at ±30 % of C3, as in the earlier gates. The f5 rows are shown for comparison only.

## D3 swaps (frozen gate rows, f6_try9 vs f5_try7)

| Seed | f5_try7 pass | f6_try9 pass | Gained (fail to pass) | Lost (pass to fail) |
|---|---|---|---|---|
| 42 | 23 of 26 | 23 of 26 | none | none |
| 101 | 20 of 26 | 20 of 26 | B:plunge_south_m_per_km | A:stream_bearing_vs_strike_deg |
| 202 | 20 of 26 | 19 of 26 | B:plunge_south_m_per_km | A:stream_bearing_vs_strike_deg, B:against_dip_median_slope_deg |

## Change map vs f5_try7 (20 m field, cells moved > 0.5 m)

| Seed | Share of Patch moved | South of y 1750 | South of y 1900 | South of y 2500 | East of thalweg | Max change (m) |
|---|---|---|---|---|---|---|
| 42 | 25.15 % | 0.00 % (0 of 17,400 cells) | 0.00 % (0 of 19,000) | 1.38 % (344 of 25,000) | 0.02 % (13,231 cells) | 232 |
| 101 | 30.15 % | 0.00 % (0 of 17,400) | 0.00 % (0 of 19,000) | 5.46 % (1,366 of 25,000) | 0.02 % (13,076 cells) | 296 |
| 202 | 30.18 % | 0.00 % (0 of 17,400) | 0.00 % (0 of 19,000) | 3.80 % (950 of 25,000) | 1.18 % (13,421 cells) | 269 |

- "East of thalweg" uses the mask from `relief.tests.hill_row.east_region` on f5_try7, as in the try5 gate.
- The change map uses the 20 m field, not the 4 m export. Its y bands use the S-edge convention above.

## Pits over 6 m (4 m export, `generator._pits`, Patch coordinates, y from the S edge)

"New" means not within 150 m of an f5_try7 pit. "Changed" means a matched pit deeper by more than 3 m.

| Seed | f5_try7 | f6_try9 | New in f6_try9 | Changed (> 3 m) |
|---|---|---|---|---|
| 42 | (3782, 559) 6.5 m | (1071, 3023) 8.4 m; (3782, 559) 6.5 m; (1695, 3697) 6.2 m | (1071, 3023) 8.4 m; (1695, 3697) 6.2 m | none (3782, 559) 6.5 m unchanged |
| 101 | (1470, 2827) 8.3 m | none over 6 m | none | none. The f5 pit at (1470, 2827) is no longer over 6 m |
| 202 | (3816, 1049) 10.9 m | (3816, 1049) 10.9 m; (1374, 2747) 6.2 m | (1374, 2747) 6.2 m | none (3816, 1049) 10.9 m unchanged |

## Not done or unverified
- Seed 303: not run, not reported.
- D5: skipped on purpose (`--no-d5`), as instructed.
- East face: C3 gives 1012 m by this measure, not the "about 2070" in the brief. The 2070 may be a different feature. Not resolved.
- D4 band is a ±30 % guess around C3, as in the earlier gates.
- D6 contour PNG: existence checked only; not re-rendered or viewed.
- "North of the summit" in the N-edge check means y greater than the summit's y.
- Pit "new" uses a 150 m match radius. A different radius changes which pits count as new.
- The change-metric sanity check (f5_try7 against its own rerun) was not repeated for this gate.
- Dip and lowland D4 boxes (forms 1 and 3): not run.

## Files (Tools/data/relief_out/f6_try9/gate_data/)
Scripts (copied from the try5 gate, paths changed to try9): `d3_rows.py`, `change_map_pits.py`, `crest_y3900.py`. New this gate: `nedge_profile.py`.
Outputs: `d1_fast.log`, `d1_crest.log`, `d1_west_lowland.log`, `d7.stdout.txt`, `d7_sha256.txt`, `crest_row.txt`, `crest_row_f5_try7.txt`, `crest_y3900.log`, `crest_y3900.json`, `nedge_profile.json`, `hill_row.txt`, `hill_row_f5_try7.txt`, `d4_summit_f6_try9.txt`, `d4_summit_f6_try9.json`, `d4_summit_f5_try7.txt`, `d4_summit_f5_try7.json`, `d3_rows.log`, `d3_rows.json`, `change_map_pits.log`, `change_map_pits.json`.

Run folder `Tools/data/relief_out/f6_try9_d7` created (Seed 42 only, `relief.run f6_try9_d7 summit_crest=True --seeds 42`). No code under `Tools/relief/` edited, nothing committed, no card status changed.
