# Data gate: form 6 try 3 (summit and crest, summit_crest=True, Seeds 42/101/202)

Summary: raw results, no ruling. Seed 303 not run or reported. No code under `Tools/relief/` edited, nothing committed.
- Run: `Tools/data/relief_out/f6_try3`, baseline `f5_try7` (committed default).
- Pass: D1 fast suite (66 passed), `test_crest.py` (9 passed), D7 Seed 42 rerun hash matches, D6 PNG present.
- Crest: the two N-edge faults in f5 are gone. Summit margin to the N edge is 590 / 850 / 710 m (f5: 570 / 10 / 30 m; C3 570 m). Summit heights 943 / 906 / 930 m (C3 910 m).
- Crest x at y 4000 moved east (1735 / 1960 / 2025 m against C3 1008 m). Not a gate by itself; reported raw.
- D4 summit box (`1000,3200,1700,3900`, ±30 % of C3, `--no-d5`): FAIL. 42 fails at 240 m; 101 fails at 20 and 60 m; 202 fails at 60 and 120 m.
- D3 frozen rows: 22 / 22 / 21 (f5: 23 / 20 / 20). Net change: 42 down one, 101 up two, 202 up one.
- Change map is large. 202: 98.9 % of south-of-1900 cells and 84.9 % of east-of-thalweg cells moved by more than 0.5 m. 42 and 101: 0 % south, under 3 % east; the change sits north of y 1900 and west of the thalweg.
- Pits over 6 m: new deep pits on all three Seeds (up to 23.6 m on 202 at (1639, 1122)). The f5 pit on 202 at (3816, 2951) is gone.
- E2 hill: one hill per Seed. 42 and 101 unchanged; 202's top moved about 45 m, from (3690, 2050) to (3710, 2090).

## Results

| # | Check | Result | Evidence |
|---|---|---|---|
| D1 | `pytest relief -m fast -q` (committed default) | PASS. 66 passed, 55 deselected, exit 0, 1 warning. No failures. | `gate_data/d1_fast.log` |
| D1 | `pytest relief/tests/test_crest.py -q` | PASS. 9 passed. | `gate_data/d1_crest.log` |
| D7 | Seed 42, `f6_try3_d7` vs `f6_try3` | PASS. Both `646…`? No: both `fb519f73…601ed601e`, identical. | `gate_data/d7_sha256.txt` |
| crest_row | f6_try3 vs f5_try7 vs C3 | See the crest table. | `gate_data/crest_row.txt`, `crest_row_f5_try7.txt` |
| D4 | Summit box, ±30 %, `--no-d5` | FAIL. See the D4 table. | `gate_data/d4_summit_box.txt`, `d4_numbers.json` |
| D3 | Frozen gate rows vs f5_try7 | 22 / 22 / 21 (f5 23 / 20 / 20). See the swap table. | `gate_data/d3_rows.log`, `d3_rows.json` |
| Change | Share of cells moved > 0.5 m | See the change table. | `gate_data/change_map_pits.json`, `change_denominators.py` output below |
| hill_row | E2 hill, one per Seed | 42, 101 same as f5; 202 top moved. | `gate_data/hill_row.txt`, `hill_row_f5_try7.txt` |
| Pits | Closed basins over 6 m, 4 m export | See the pits table. | `gate_data/change_map_pits.json` |
| D6 | `contours_vs_c3.png` | PRESENT, not re-rendered or viewed. | existence only |

Sanity check on the change metric: f5_try7 against its own rerun (`f5_try7_d7`) gives max difference 0.0 m, so the metric reads zero when nothing changed.

## Crest row (`relief.tests.crest_row`, 20 m north-up field)

Coordinates: Patch metres, x east from the W edge, y north from the S edge (SW corner origin). The builder's north-origin numbers convert as y_south = 4000 - y_north.

| Row | Top height (m) | Top (x, y) | N margin (m) | N edge height (m) | Saddles ≥ 30 m | Crest x at y 0 / 2000 / 4000 (m) |
|---|---|---|---|---|---|---|
| C3 | 910 | (1350, 3430) | 570 | 734 | 3 | 1035 / 1252 / 1008 |
| f6 42 | 943 | (1410, 3410) | 590 | 766 | 6 | 938 / 1348 / 1735 |
| f6 101 | 906 | (1670, 3150) | 850 | 752 | 6 | 975 / 1568 / 1960 |
| f6 202 | 930 | (1750, 3290) | 710 | 736 | 4 | 820 / 1472 / 2025 |
| f5 42 | 865 | (1430, 3430) | 570 | 829 | 6 | 938 / 1348 / 1545 |
| f5 101 | 913 | (2050, 3990) | 10 | 899 | 6 | 975 / 1568 / 2012 |
| f5 202 | 896 | (2270, 3970) | 30 | 883 | 6 | 325 / 1490 / 2250 |

## D4 summit box: std of detrended height (m), ±30 % band

| Seed | 20 m | 60 m | 120 m | 240 m |
|---|---|---|---|---|
| Band | 2.156-4.004 | 9.330-17.327 | 18.375-34.125 | 30.312-56.293 |
| C3 | 3.080 | 13.328 | 26.250 | 43.302 |
| f6 42 | 2.941 ok | 12.492 ok | 27.553 ok | 57.256 FAIL |
| f6 101 | 2.085 FAIL | 8.978 FAIL | 20.202 ok | 41.359 ok |
| f6 202 | 2.335 ok | 8.460 FAIL | 17.395 FAIL | 40.642 ok |
| f5 42 (reference) | 2.259 ok | 9.744 ok | 20.726 ok | 35.935 ok |
| f5 101 (reference) | 1.339 FAIL | 6.138 FAIL | 13.392 FAIL | 26.112 FAIL |
| f5 202 (reference) | 1.263 FAIL | 5.309 FAIL | 10.868 FAIL | 21.606 FAIL |

The band is a guess at ±30 % of C3, as in the f5 gate. The f5 rows are not gated; shown for comparison only.

## D3 swaps (frozen gate rows, f6 vs f5_try7)

| Seed | Gained (fail to pass) | Lost (pass to fail) | Net (f5 to f6) |
|---|---|---|---|
| 42 | none | B:crest_sharpness_m | 23 to 22 |
| 101 | B:crest_sharpness_m, B:plunge_south_m_per_km | none | 20 to 22 |
| 202 | B:crest_sharpness_m, B:main_crest_height_min_m, B:plunge_south_m_per_km | B:against_dip_median_slope_deg, B:main_crest_height_max_m | 20 to 21 |

## Change map vs f5_try7 (20 m field, cells moved > 0.5 m)

| Seed | Share of Patch moved | South of y 1900: share of cells moved | East of thalweg: share of cells moved | North of 1900 moved | West of thalweg moved | Max change (m) |
|---|---|---|---|---|---|---|
| 42 | 30.0 % | 0.0 % (8 cells in total) | 1.4 % | 57.0 % | 44.1 % | 164 |
| 101 | 34.2 % | 0.0 % (1 cell in total) | 2.6 % | 65.1 % | 49.5 % | 231 |
| 202 | 91.8 % | 98.9 % | 84.9 % | 85.3 % | 95.2 % | 328 |

- Denominators: 19,000 cells south of y 1900; 13,000 east-of-thalweg cells per Seed. The east region is the thalweg mask from `relief.tests.hill_row.east_region` on f5_try7.
- The "share moved" columns are shares of each region's cells. A row of 0 % does not mean nothing changed north of 1900.
- The moved-cells-only shares (share of moved cells that lie south of 1900) are 0.1 %, 0.0 % and 51.2 % for 42, 101, 202, in `change_map_pits.json`.
- The ruling on forms 1-5 (must not move beyond what follows the crest) is for the author and the gate to read. Not ruled here.

## Pits over 6 m (4 m export, `generator._pits`, Patch coordinates)

| Seed | f5_try7 | f6_try3 | New in f6 (not within 150 m of an f5 pit) |
|---|---|---|---|
| 42 | (3782, 3441) 6.5 m | (3782, 3441) 6.5 m; (1100, 981) 13.2 m; (1403, 20) 8.3 m | (1100, 981) 13.2 m; (1403, 20) 8.3 m (on the S edge, 20 m in) |
| 101 | (1470, 1173) 8.3 m | (606, 301) 18.3 m; (1413, 774) 10.7 m; (1419, 1251) 6.8 m; (3769, 197) 6.6 m | (606, 301) 18.3 m; (1413, 774) 10.7 m; (3769, 197) 6.6 m. The (1419, 1251) pit is 93 m from the f5 pit, so not counted as new |
| 202 | (3816, 2951) 10.9 m | (1639, 1122) 23.6 m | (1639, 1122) 23.6 m. The f5 pit at (3816, 2951) is no longer over 6 m |

- Builder's 202 pit at (1639, 2878) north-origin is (1639, 1122) south-origin here. Depth 23.6 m against the builder's 24 m. Matches.
- Builder's 101 (18 m) and 42 (13 m) pits: 18.3 m and 13.2 m here.

## Not done or unverified
- Seed 303: not run, not reported.
- D6 contour PNG: existence checked only; not re-rendered or viewed.
- Dip and lowland D4 boxes (forms 1 and 3): not run.
- The D4 band is a ±30 % guess around C3, as in the f5 gate.
- Change map uses the 20 m field, not the 4 m export. The pits use the 4 m export.
- f6 and f5 pit lists use a 150 m match radius for "new". A different radius changes which of the 101 pits count as new.

## Files (Tools/data/relief_out/f6_try3/gate_data/)
Scripts: `d3_rows.py`, `change_map_pits.py`, `change_denominators.py` (adapted from the f5 gate scripts and new). Outputs: `d1_fast.log`, `d1_crest.log`, `d7.stdout.txt`, `d7_sha256.txt`, `crest_row.txt`, `crest_row_f5_try7.txt`, `hill_row.txt`, `hill_row_f5_try7.txt`, `d4_summit_box.txt`, `d4_summit_box_f5_try7.txt`, `d4_numbers.json`, `d4_summit_box_f5_try7_numbers.json`, `d3_rows.log`, `d3_rows.json`, `change_map_pits.json`.

Written by the data-gate runner, 2026-12-02. No code under `Tools/relief/` edited, nothing committed.
