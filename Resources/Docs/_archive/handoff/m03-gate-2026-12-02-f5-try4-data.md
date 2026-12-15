# Data gate: form 5 (E2 hill), f5_try4 (east_hill=True, Seeds 42/101/202)

Summary: raw results, no ruling. Seed 303 not run or reported.
- Run: `Tools/data/relief_out/f5_try4`, compared with the baseline `quilt_try1` (east_hill=False).
- Pass: D1 fast suite (58), `test_east_hill.py` (10 of 10 incl. slow), D2 decouple with the hill on (all three Seeds under 0.35 mm), D7 determinism (hash matches its rerun), hill_row count/height/footprint/prominence per Seed, D6 file present.
- Hill shape: one hill per Seed (n30 = 1, no other bumps over 20 m). Height above floor 121-163 m, footprint 418-466 m (C3 151 m, 426 m). Long axis: 42 is ESE (107 deg) against C3 NE (38 deg); 101 and 202 are NE-ish (31, 36 deg).
- Outside-zone (ruling 32, > 1.5 km, cells over 0.5 m): 202 passes (0.02 % of the Patch). 42 fails (3.8 %) and 101 fails (0.42 %). Both have one large changed area far from the hill.
- D4 hill box (±30 % of C3, `--no-d5`): FAIL. 42 has 2 fails, 101 none, 202 3 fails.
- D3 frozen rows: quilt_try1 24 / 20 / 20; f5_try4 23 / 20 / 20. One row lost (42 B `with_dip_area_percent`), none gained.
- Pits over 6 m: 42 loses its 6.5 m basin; 202 gains one new 8.7 m basin at (3851, 2073), which the builder placed at (3849, 1925).

## Results

| # | Check | Result | Evidence |
|---|---|---|---|
| D1 | `pytest relief/tests -m fast -q` (default `east_hill=False`) | PASS | 58 passed, 54 deselected, exit 0. `gate_data/d1_fast.log` |
| D1 | `pytest relief/tests/test_east_hill.py -q -m fast` | PASS | 9 passed, 1 deselected. `gate_data/d1_east_fast.log` |
| D1 | `pytest relief/tests/test_east_hill.py -q` (slow included) | PASS | 10 passed, exit 0. `gate_data/d1_east_all.log` |
| D2 | `test_east_range_moves_only_the_east` check, `east_hill=True`, limit 1 cm west of valley | PASS | 42: 0.000019 m; 101: 0.000057 m; 202: 0.000320 m. Structure arrays equal. `gate_data/d2_decouple.txt` |
| D3 | Frozen gate rows (26 per Seed), vs quilt_try1 | 23 / 20 / 20 (quilt 24 / 20 / 20) | Lost: 42 B `with_dip_area_percent` (37.199 pass to 36.450 fail). Gained: none. `gate_data/d3_rows.log`, `d3_rows.json` |
| D4 hill box `3300,1600,3950,2400` | ±30 % of C3, `--no-d5`, σ 20/60/120/240 m | FAIL | 42: 60 m 2.779 and 120 m 6.027 fail; 101 all ok; 202: 20 m 1.178, 120 m 15.419, 240 m 30.611 fail. C3 0.861 / 4.586 / 10.959 / 18.092. `gate_data/d4_hill_box.txt` |
| D5 | Not in this gate (`--no-d5`) | n/a | |
| D6 | `contours_vs_c3.png` | PRESENT, not re-rendered | `Tools/data/relief_out/f5_try4/contours_vs_c3.png`, existence only |
| D7 | Seed 42 re-run `f5_try4_d7`, `east_hill=True` | PASS (matches own rerun) | sha256 `9ff48110...5de6bb4` in both f5_try4 and f5_try4_d7. Not compared to a pinned expected value (none is set for f5). `gate_data/d7_sha256.txt` |
| hill_row | Hill per Seed (below) | see table | `gate_data/hill_row.txt` |
| Outside | Ruling 32, changed > 0.5 m, > 1.5 km from hill top | 42 FAIL, 101 FAIL, 202 PASS | see table. `gate_data/outside_zone_pits.json` |
| Pits | Closed basins over 6 m, 4 m export | see table | `gate_data/outside_zone_pits.json` |

## hill_row (C3 first)

| Row | n30 | top (x, y m) | Above floor (target 100-170) | Prominence (target > 30) | Footprint at half height (300-650) | Long axis (deg from N) | Slope E vs W (info only) |
|---|---|---|---|---|---|---|---|
| C3 | 1 | 3650, 2010 | 151 | 53 | 426 m (534 x 318) | 38 | 13.8 vs 18.0 |
| 42 | 1 | 3130, 1490 | 127 | 48 | 435 m (450 x 419) | 107 | 14.7 vs 18.8 |
| 101 | 1 | 3650, 2210 | 121 | 31 (barely over 30) | 418 m (512 x 325) | 31 | 11.2 vs 12.7 |
| 202 | 1 | 3690, 2170 | 163 | 97 | 466 m (498 x 435) | 36 | 24.4 vs 22.4 |

quilt_try1: no hill (n30 0) on all three Seeds. East-steeper row is dropped per ruling 32; shown for information.

## Outside zone (ruling 32): changed cells vs quilt_try1, 4 m export

Centre = hill_row top. Gate beyond 1.5 km: under 0.1 % of the Patch (about 1,000 cells of 1,000,000).

| Seed | Cells > 0.5 m, 900-1500 m | Cells > 0.5 m, > 1500 m (share) | Gate | Max beyond 1.5 km | Largest far component (cells, x, y) |
|---|---|---|---|---|---|
| 42 | 62,969 | 38,208 (3.81 %) | FAIL | 47.4 m | 27,202; x 2366-3946, y 2784-3668 |
| 101 | 30,543 | 4,253 (0.42 %) | FAIL | 3.1 m | 1,361; x 3138-3326, y 560-768 |
| 202 | 18,468 | 207 (0.02 %) | PASS | 1.8 m | 128; x 3338-3370, y 584-704 |

Notes:
- Rills: the far changes are not thin lines. The 42 component is a 27k-cell area, median change 1.3 m. I did not classify the rill mask, so "rills dominate" is not confirmed or ruled out.
- Whole-Patch change is larger than the far field: 14.6 % (42), 10.5 % (101), 10.0 % (202) of cells change over 0.5 m. Per Seed, the whole-Patch mean difference is 1.6, 1.1 and 2.0 m.
- The builder's figures (42: 127 cells, max 2.7 m; 202: 7 cells, max 0.73 m) do not match this recompute. I did not find the cause (metric, grid or threshold). Logged as a discrepancy.

## Pits over 6 m (4 m export, `generator._pits`)

| Seed | quilt_try1 | f5_try4 | Change |
|---|---|---|---|
| 42 | (3782, 3441) 6.5 m | none | 6.5 m basin gone |
| 101 | (3943, 2069) 8.8 m; (1470, 1173) 8.3 m | (1470, 1173) 8.3 m | 8.8 m basin gone |
| 202 | (3818, 2953) 7.5 m | (3851, 2073) 8.7 m NEW; (3819, 2953) 7.4 m | new 8.7 m basin, 190 m NE of the hill top |

- Builder's 202 pit at (3849, 1925): the nearest cell of the 8.7 m basin is 87 m from that point. Its centroid is (3851, 2073), 148 m north of the builder's point. Not reconciled.

## Not done or unverified
- Seed 303: not run, not reported.
- D6 contour PNG: existence checked only, not re-rendered or looked at.
- The D7 hash has no pinned expected value for f5_try4 (only the rerun match).
- Dip and lowland boxes (D4 for forms 1/3) were not run; this gate covers the hill box only.
- Cause of the far-field change (shared macro effect, rills, or the quilt re-texturing) not checked.

## Files (Tools/data/relief_out/f5_try4/gate_data/)
Scripts: `d2_decouple_hill_on.py`, `d3_rows.py`, `outside_zone_pits.py`, `outside_diag.py`, `outside_bbox.py`. Outputs: `d1_fast.log`, `d1_east_fast.log`, `d1_east_all.log`, `d2_decouple.txt`, `d3_rows.log`, `d3_rows.json`, `d4_hill_box.txt`, `d4_hill_box.json`, `d7.stdout.txt`, `d7_sha256.txt`, `hill_row.txt`, `hill_row_quilt_try1.txt`, `outside_zone_pits.json`, `outside_zone_pits.log`, `outside_diag.log`, `outside_bbox.log`.

Written by the data-gate runner, 2026-12-02. No code edited, nothing committed.
