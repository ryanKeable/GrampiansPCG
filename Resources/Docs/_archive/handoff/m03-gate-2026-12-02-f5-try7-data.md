# Data gate: form 5 try 2 (E2 hill), f5_try7 (east_hill=True, Seeds 42/101/202)

Summary: raw results, no ruling. Seed 303 not run or reported.
- Run: `Tools/data/relief_out/f5_try7`, compared with the baseline `quilt_try1` (east_hill=False).
- Pass: D1 fast suite (58), `test_east_hill.py` (10 of 10 incl. slow), D2 decouple with the hill on (all three Seeds under 0.35 mm), D7 determinism (rerun hash matches), outside-zone gate beyond 1.5 km on all three Seeds, D6 file present.
- Hill shape: one hill per Seed (n30 = 1). Height above floor 134-145 m, prominence 44-58 m, footprint 417-476 m, all inside the targets (C3 151 m, 53 m, 426 m).
- Placement moved: tops at 42 (3430, 2010), 101 (3710, 2170), 202 (3690, 2050). The C3 top is (3650, 2010). Long axis: 42 51 deg, 101 39 deg, 202 31 deg (C3 38 deg).
- D4 hill box (`3300,1600,3950,2400`, ±30 % of C3, `--no-d5`): FAIL. 42 fails at 240 m; 202 fails at 60, 120 and 240 m; 101 all ok.
- D3 frozen rows: quilt_try1 24 / 20 / 20; f5_try7 23 / 20 / 20. Lost and gained rows are listed below (swaps on 42 and 202).
- Pits over 6 m: no new basin. 202's quilt pit (7.5 m) is deepened to 10.9 m at the same spot.

## Results

| # | Check | Result | Evidence |
|---|---|---|---|
| D1 | `pytest relief -m fast -q` | PASS | 58 passed, 54 deselected, exit 0. `gate_data/d1_fast.log` |
| D1 | `pytest relief/tests/test_east_hill.py -q -m fast` | PASS | 9 passed, 1 deselected. `gate_data/d1_east_fast.log` |
| D1 | `pytest relief/tests/test_east_hill.py -q` (slow included) | PASS | 10 passed, exit 0. `gate_data/d1_east_all.log` |
| D2 | West of valley, `east_hill=True`, limit 1 cm | PASS | 42: 0.000019 m; 101: 0.000057 m; 202: 0.000320 m. Structure arrays equal. These match f5_try4 to the digit (the west macro did not change). `gate_data/d2_decouple.txt` |
| D3 | Frozen gate rows (26 per Seed) vs quilt_try1 | 23 / 20 / 20 (quilt 24 / 20 / 20) | See the swap table below. `gate_data/d3_rows.log`, `d3_rows.json` |
| D4 | Hill box `3300,1600,3950,2400`, ±30 % of C3, `--no-d5` | FAIL | See the table below. `gate_data/d4_hill_box.txt`, `d4_numbers.json` |
| D6 | `contours_vs_c3.png` | PRESENT, not re-rendered | `Tools/data/relief_out/f5_try7/contours_vs_c3.png`, existence only |
| D7 | Seed 42 re-run `f5_try7_d7`, `east_hill=True` | PASS (matches own rerun) | sha256 `646f31ae...e6b8de7764` in both runs. `gate_data/d7_sha256.txt`. No pinned expected value for f5. |
| hill_row | One hill per Seed (below) | see table | `gate_data/hill_row.txt` |
| Outside | Ruling 32, changed > 0.5 m, > 1.5 km from hill top | PASS on all three | see table. `gate_data/outside_zone_pits.json` |
| Pits | Closed basins over 6 m, 4 m export | no new pits | see table. `gate_data/outside_zone_pits.log` |

## hill_row (C3 first)

Gate targets: count 1; above floor 100-170 m; prominence 40-70 m (ruling 33); footprint 300-650 m.

| Row | n30 | top (x, y m) | Above floor | Prominence | Footprint at half height | Long axis (deg from N) | Slope E vs W (info only) |
|---|---|---|---|---|---|---|---|
| C3 | 1 | 3650, 2010 | 151 | 53 | 426 m (534 x 318) | 38 | 13.8 vs 18.0 |
| 42 | 1 | 3430, 2010 | 134 | 47 | 417 m (565 x 270) | 51 | 16.6 vs 22.0 |
| 101 | 1 | 3710, 2170 | 145 | 44 | 476 m (662 x 289) | 39 | 15.1 vs 16.8 |
| 202 | 1 | 3690, 2050 | 142 | 58 | 456 m (637 x 275) | 31 | 22.8 vs 18.7 |

quilt_try1 has no hill on any Seed (not re-run here; it is the baseline). The slope column is information only (ruling 32).

## D4 hill box: std of the detrended height (m), ±30 % band

| Seed | 20 m | 60 m | 120 m | 240 m |
|---|---|---|---|---|
| Band | 0.603-1.120 | 3.210-5.962 | 7.671-14.247 | 12.664-23.520 |
| C3 | 0.861 | 4.586 | 10.959 | 18.092 |
| 42 | 0.961 ok | 5.399 ok | 13.901 ok | 25.272 FAIL |
| 101 | 0.907 ok | 5.357 ok | 13.338 ok | 21.355 ok |
| 202 | 1.048 ok | 6.097 FAIL | 15.393 FAIL | 25.166 FAIL |

Compared with f5_try4: 42 has one fail (240 m; try4 had two, at 60 and 120 m). 202 still has three fails, but they moved: 20 m now passes, and 60 m now fails (120 and 240 m fail in both runs).

## D3 swaps (frozen gate rows, vs quilt_try1)

| Seed | Gained (fail to pass) | Lost (pass to fail) |
|---|---|---|
| 42 | B:crest_sharpness_m | B:against_dip_median_slope_deg, B:with_dip_area_percent |
| 101 | none | none |
| 202 | B:against_dip_median_slope_deg | B:crest_sharpness_m |

Net: 42 down one (24 to 23), 202 unchanged in count (20 to 20) with one swap.

## Outside zone (ruling 32): changed cells vs quilt_try1, 4 m export

Centre = the hill_row top for each Seed (table above). Gate beyond 1.5 km: under 0.1 % of the Patch (about 1,000 cells of 1,000,000).

| Seed | Cells > 0.5 m, 900-1500 m (not gated) | Cells > 0.5 m, > 1500 m | Share of Patch | Gate | Max beyond 1.5 km |
|---|---|---|---|---|---|
| 42 | 16,873 | 0 | 0 % | PASS | 0.43 m |
| 101 | 17,580 | 18 | 0.0018 % | PASS | 0.64 m |
| 202 | 13,129 | 0 | 0 % | PASS | 0.43 m |

- 101's 18 cells are scattered, not a cluster: x 2226-3066, y 790-2790, the nearest 1,508 m from its hill top (just past the 1.5 km line). Mean change 0.57 m.
- Hill-top placement changed the 900-1500 m band (the band is not gated, so no ruling on it).

## Pits over 6 m (4 m export, `generator._pits`)

| Seed | quilt_try1 | f5_try7 | Change |
|---|---|---|---|
| 42 | (3782, 3441) 6.5 m | (3782, 3441) 6.5 m | none |
| 101 | (3943, 2069) 8.8 m; (1470, 1173) 8.3 m | (1470, 1173) 8.3 m | 8.8 m basin gone (same as f5_try4) |
| 202 | (3818, 2953) 7.5 m | (3816, 2951) 10.9 m | deepened 7.5 to 10.9 m; no new basin |

- Builder's 202 pit at (3814, 1047): this is the same basin in north-origin rows (4000 - 2951 = 1049 m). It is not a new pit; it is the quilt's 7.5 m pit, deeper by 3.4 m. Confirmed the depth and position (within 4 m).

## Not done or unverified
- Seed 303: not run, not reported.
- D6 contour PNG: existence checked only; not re-rendered or viewed.
- D7: rerun hash matches; no pinned expected value exists for f5.
- D2 numbers are identical to f5_try4 to six digits. Consistent with the west macro being unchanged; not separately checked.
- Dip and lowland D4 boxes (forms 1/3) not run.
- Gate-level checks of the hill's shape (C3-like teardrop, SW tail) are for the visual gate, not this data gate.

## Files (Tools/data/relief_out/f5_try7/gate_data/)
Scripts: `d2_decouple_hill_on.py`, `d3_rows.py`, `outside_zone_pits.py` (adapted from f5_try4 with the new centres). Outputs: `d1_fast.log`, `d1_east_fast.log`, `d1_east_all.log`, `d2_decouple.txt`, `d3_rows.log`, `d3_rows.json`, `d4_hill_box.txt`, `d4_numbers.json`, `d7.stdout.txt`, `d7_sha256.txt`, `hill_row.txt`, `outside_zone_pits.json`, `outside_zone_pits.log`.

Written by the data-gate runner, 2026-12-02. No code under `Tools/relief/` edited, nothing committed.
