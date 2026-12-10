# Data gate D1-D7: f3_m2_try5 (form 3 dip valleys, try 5, valleys on by override)

Summary: raw result FAIL. This doc makes no ruling. Seeds 42, 101 and 202 only; no Seed 303 number is reported.
- Run: `Tools/data/relief_out/f3_m2_try5` (run.json: `dip_valleys: true`, commit `ea80b6a`, git `dirty: true`).
- Passes: D1 (52), D2 (31), D7 (hash matches the expected value), east of x 2404 m (0 cells over 0.5 m), the 202 dip box at 240 m (23.587, floor 22.251), 101 A `stream_bearing_vs_strike_deg` (82.372, max 84.833), 202 B `plunge_south_m_per_km` (104.34, now passes; failed on base_2a and f3_on_f4).
- Fails: D4 dip box 101 at 240 m (19.782); D5 101 (0.218 at 700 m, limit 0.210); D4 lowland box for all of 101 and 202, and 42 at 20 m and 60 m (new: 42 passed on try 4); 202 B `with_dip_area_percent` (36.35, band floor 36.573; base_2a passed at 37.71); width row, 101 N west-edge height 332 m (target 334 to 414).
- D3 frozen gate rows: 23 / 21 / 21 of 26 (try4 was 23 / 20 / 21; base_2a 22 / 21 / 20). 13 fails in total, against 14 on try 4.
- Against base_2a: 202 `with_dip_area_percent` is lost (passed on base, fails now); 202 `floor_elevation_p5_m` and `plunge_south_m_per_km` and 42 `with_dip_area_percent` are gained.
- Against try 4: 101 A `stream_bearing_vs_strike_deg` is gained (85.560 fail to 82.372 pass); nothing is lost.
- Pits over 6 m: 42 has 5 closed basins (deepest 11.1 m), 101 has 4 (deepest 10.1 m), 202 has 4 (deepest 14.1 m). The builder's log gives the same counts.
- The builder's numbers files match my recompute (dip and lowland D4 values agree to 0.01 m).

## Results

| # | Check | Result | Evidence |
|---|---|---|---|
| D1 | `python -m pytest relief/tests -m fast` (from `Tools/`, `.venv`) | PASS | 52 passed, 53 deselected, 1 warning, exit 0. No xfail this run. Log: `Tools/data/relief_out/f3_m2_try5/d1.log` |
| D2 | `relief/tests/test_decouple.py`, `relief/tests/test_west_lowland.py` (slow included), `relief/tests/test_dip_valleys.py` | PASS | 31 passed, exit 0 (5 + 14 + 12). Log: `Tools/data/relief_out/f3_m2_try5/d2.log` |
| D3 | Frozen gate rows, Seeds 42/101/202 (`landforms/gate.py`, bands from `Resources/Schemas/landforms/gate.json`) | FAIL, 13 rows | Pass counts of 26: try5 23 / 21 / 21; f3_on_f4 23 / 21 / 21; base_2a 22 / 21 / 20; try4 23 / 20 / 21. Recompute: `Tools/data/relief_out/f3_m2_try5/gate_recheck_d3_rows.json` (runs f3_m2_try5, base_2a, f3_m2_try4), `gate_recheck_d3_f3_on_f4.json`. Log: `d3_recheck.log` |
| D4 | Dip-slope box `0,0,1300,4000`, bearing 0, compare C5 `0,0,2500,4000` | FAIL, one value | 101 at 240 m 19.782 (band 22.251-41.324). All other dip-box values pass. Output: `gate_recheck_dip_box.txt` |
| D5 | Regularity, dip-slope box, bearing 0 (pass at or under C3 + 0.15 = 0.210) | FAIL, one seed | C3 0.060 at 1980 m. 42 0.136 at 700 m ok; 101 0.218 at 700 m FAIL; 202 0.085 at 1180 m ok |
| D4 | Lowland box `0,0,350,2300`, compare C2 `2000,0,4000,700`, `--no-d5` | FAIL, seeds 42, 101 and 202 | Band (m): 20 m 0.187-0.416, 60 m 0.873-1.621, 120 m 1.925-3.575, 240 m 3.385-6.287. 42 fails at 20 m (0.518) and 60 m (1.826), passes at 120 m (3.200) and 240 m (5.304). 101 all four fail. 202 all four fail. Output: `gate_recheck_lowland_box.txt` |
| D6 | Whole-Patch contour pair vs C3 | RENDERED, no verdict | `Tools/data/relief_out/f3_m2_try5/contours_vs_c3.png` present. Not re-rendered in this run |
| D7 | Determinism: Seed 42 re-run in a new process into `f3_m2_try5_d7` with `dip_valleys=True` | PASS | `heightfield_16bit.png` sha256 `d3e3ff9756d89927d8eaa0d38c711dde84c1b762c6a6e03066a1d31068597988` in both f3_m2_try5 and f3_m2_try5_d7 (matches the expected value). Exit 0. Stdout: `Tools/data/relief_out/f3_m2_try5/d7.stdout.txt` |
| Width | `relief/tests/dip_slope_width.py data/relief_out/f3_m2_try5 42 101 202` | FAIL, one row | N lowland edge (200 m or less): 42 0, 101 100, 202 20 m. S lowland edge (450 m or less): 42 240, 101 260, 202 0 m. N west-edge height (334-414 m): 42 379, 101 332, 202 358 m (script prints whole metres). Output: `gate_recheck_width.txt` |
| East | try5 vs f4_m2_try2, east of x 2404 m, heightfield v/65535 × 1000 | PASS | Max abs diff 0.229 m (42), 0.015 m (101), 0.015 m (202). Cells over 0.5 m: 0 of 400,400 each. Cells over 1 m: 0. JSON: `Tools/data/relief_out/f3_m2_try5/east_check_vs_f4_m2_try2.json` |
| Pits | Closed basins over 6 m (fill minus z, 4 m export), Seeds 42/101/202 | n/a (raw) | Listed below. From the builder's log (`Tools/data/relief_out/f3_m2_try5.log`, Seeds 42, 101, 202 lines): closed pits 4.0-6.0 m after breaching: 42 0, 101 1, 202 0; deeper basins left closed: 42 5 (max 11.1 m), 101 4 (max 10.1 m), 202 4 (max 14.1 m). Same counts as the recompute |

## Ruling 24 rows (f3_m2_try5 against f3_on_f4 and base_2a, valleys on)

| Row | f3_m2_try5 | f3_on_f4 | base_2a | try 5 result |
|---|---|---|---|---|
| 101 A `stream_bearing_vs_strike_deg` | 82.372 (pass, max 84.833) | 83.868 (pass) | 80.931 (pass) | PASS |
| 202 B `with_dip_area_percent` | 36.350 (fail, floor 36.573) | 36.674 (pass) | 37.710 (pass) | FAIL, new vs f3_on_f4 and base_2a |
| 202 B `crest_sharpness_m` | 111.25 (pass) | 110.0 (pass) | 110.0 (pass) | PASS |
| 202 dip box D4 at 240 m | 23.587 (floor 22.251) | 21.949 (fail) | 24.426 (pass) | PASS |

f3_on_f4 dip-box and base_2a dip-box values are carried from the try 4 doc (recomputed there); the D3 rows were recomputed here.

## Try 5 targets

| Target | f3_m2_try5 | Result |
|---|---|---|
| 101 D5 ≤ 0.210 | 0.218 (at 700 m) | FAIL |
| 202 B `with_dip_area_percent` ≥ 36.573 (band floor) | 36.350 | FAIL |
| 101 A `stream_bearing_vs_strike_deg` ≤ 84.833 | 82.372 | PASS |
| 202 dip box 240 m ≥ 22.251 | 23.587 | PASS |

## D3 rows

| Seed | try5 fails (3 / 5 / 5 of 26) | New vs base_2a | Passing now that failed on base_2a |
|---|---|---|---|
| 42 | B `against_dip_median_slope_deg`, `crest_sharpness_m`, `cliff_band_width_m` | none | B `with_dip_area_percent` |
| 101 | B `strike_deg`, `floor_elevation_p5_m`, `against_dip_median_slope_deg`, `crest_sharpness_m`, `cliff_band_width_m` | none | none (A `stream_bearing_vs_strike_deg` passes on both) |
| 202 | B `strike_deg`, `main_crest_height_min_m`, `against_dip_median_slope_deg`, `with_dip_area_percent`, `cliff_band_width_m` | B `with_dip_area_percent` (lost) | B `floor_elevation_p5_m`, `plunge_south_m_per_km` |

Against f3_on_f4: 202 B `with_dip_area_percent` is lost (36.674 pass to 36.350 fail); 202 B `plunge_south_m_per_km` is gained (100.026 fail to 104.34 pass). 101 is unchanged.
Against try 4: 101 A `stream_bearing_vs_strike_deg` is gained (85.560 fail to 82.372 pass). Nothing is lost.

## D4 and D5 values (Seeds 42, 101, 202)

Dip box, D4 std of z-gauss (m), bands 20 m 0.890-1.653, 60 m 4.413-8.196, 120 m 10.580-19.649, 240 m 22.251-41.324. C3 1.272 / 6.304 / 15.114 / 31.788.

| Run | Seed | 20 m | 60 m | 120 m | 240 m | D5 peak |
|---|---|---|---|---|---|---|
| f3_m2_try5 | 42 | 1.450 ok | 6.348 ok | 12.645 ok | 24.520 ok | 0.136 at 700 m, ok |
| f3_m2_try5 | 101 | 1.135 ok | 5.238 ok | 10.793 ok | 19.782 FAIL | 0.218 at 700 m, FAIL |
| f3_m2_try5 | 202 | 1.510 ok | 6.831 ok | 13.519 ok | 23.587 ok | 0.085 at 1180 m, ok |
| f3_m2_try4 (from try4 doc) | 101 | 1.053 | 4.958 | 10.635 | 20.177 FAIL | 0.255 at 680 m, FAIL |
| f3_on_f4 (from try4 doc) | 101 | 1.107 | 4.773 | 9.877 FAIL | 19.041 FAIL | 0.220 at 700 m, FAIL |
| base_2a (from try4 doc) | 101 | 0.937 | 4.090 FAIL | 8.720 FAIL | 18.793 FAIL | 0.014 at 1820 m, ok |

Lowland box, D4 std (m), bands 20 m 0.187-0.416, 60 m 0.873-1.621, 120 m 1.925-3.575, 240 m 3.385-6.287. C3 0.320 / 1.247 / 2.750 / 4.836.

| Run | Seed | 20 m | 60 m | 120 m | 240 m |
|---|---|---|---|---|---|
| f3_m2_try5 | 42 | 0.518 FAIL | 1.826 FAIL | 3.200 ok | 5.304 ok |
| f3_m2_try5 | 101 | 0.161 FAIL | 0.624 FAIL | 1.128 FAIL | 1.890 FAIL |
| f3_m2_try5 | 202 | 1.081 FAIL | 5.081 FAIL | 10.691 FAIL | 18.128 FAIL |
| f3_m2_try4 (from try4 doc) | 42 | 0.397 | 1.546 | 3.142 | 5.193 (all pass) |
| f3_m2_try4 (from try4 doc) | 101 | 0.127 FAIL | 0.445 FAIL | 0.834 FAIL | 1.637 FAIL |
| f3_m2_try4 (from try4 doc) | 202 | 0.985 FAIL | 4.946 FAIL | 10.665 FAIL | 18.408 FAIL |

base_2a seed 42 lowland values are not reported: the base file `Tools/data/relief_out/f4_m2_try2/numbers_base_2a_lowland_box_gate.json` gives 42 values (13.2 at 240 m) that do not look like a lowland box, so they were not used. Unverified.

## Pits: closed basins over 6 m (4 m export, fill minus z)

Location is the basin centre (x east, y north, metres). Depth is the max of fill minus z in try5. The f4 column is the max depth of f4_m2_try2 over the same footprint.

| Seed | x, y (m) | try5 depth (m) | area (m²) | f4_m2_try2 depth, same footprint (m) |
|---|---|---|---|---|
| 42 | 1242, 1006 | 11.1 | 6192 | 12.4 |
| 42 | 3565, 447 | 9.6 | 5344 | 9.6 |
| 42 | 1433, 3763 | 9.6 | 3568 | 6.6 |
| 42 | 3916, 170 | 6.5 | 3296 | 6.5 |
| 42 | 3394, 498 | 6.3 | 1168 | 6.3 |
| 101 | 3933, 227 | 10.1 | 5232 | 10.1 |
| 101 | 3881, 753 | 9.4 | 5856 | 9.4 |
| 101 | 895, 490 | 8.6 | 5152 | 4.0 |
| 101 | 1615, 3450 | 7.0 | 4368 | 1.8 |
| 202 | 3726, 1003 | 14.1 | 49696 | 14.1 |
| 202 | 2013, 3928 | 13.3 | 6928 | 6.4 |
| 202 | 776, 3388 | 6.9 | 4336 | 0.0 |
| 202 | 971, 1094 | 6.2 | 2128 | 6.5 |

Script: `Tools/data/relief_out/f3_m2_try5/gate_recheck_pits.json` (scratchpad script `pits_try5.py`).

## Notes

- Commands, from `Tools/` with `.venv/Scripts/python.exe`: D1 `-m pytest relief/tests -m fast`; D2 `-m pytest relief/tests/test_decouple.py relief/tests/test_west_lowland.py relief/tests/test_dip_valleys.py`; D7 `-m relief.run f3_m2_try5_d7 dip_valleys=True --seeds 42` (run in a new process; hash checked with sha256sum); D4/D5 `relief/tests/form_bands.py` with the briefed boxes, bearing and compare boxes; width `relief/tests/dip_slope_width.py data/relief_out/f3_m2_try5 42 101 202`; east `east_check.py f3_m2_try5 f4_m2_try2`.
- D3 used the runner `d3_gate.py` (scratchpad) on the three Seeds only, calling `landforms/gate.py`.
- Code state: run.json records commit `ea80b6a` with `dirty: true`. D7 matched the hash, so the run and the working tree agree for Seed 42 only.
- Seed 303 was run by the builder (run.json lists it) and is in the builder's log. Its numbers are not reported here.
- Builder numbers files (`numbers_f3_m2_try5_*.json`) were not overwritten. Recomputed copies are `gate_recheck_*` in the same folder. The builder's dip and lowland values match these to 0.01 m.
- Not done: D6 contour pair was not re-rendered; the existing picture is listed only. The f3_on_f4 and base_2a dip-box values are from the try 4 doc.
- Nothing was edited in code, and nothing was committed.

Written by the data-gate runner, 2026-12-01.
