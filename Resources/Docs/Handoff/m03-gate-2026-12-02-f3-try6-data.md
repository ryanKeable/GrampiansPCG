# Data gate D1-D7: f3_m3_try6 (form 3 dip valleys, try 6, valleys on by override)

Summary: raw result FAIL. This doc makes no ruling. Seeds 42, 101 and 202 only; no Seed 303 number is reported.
- Run: `Tools/data/relief_out/f3_m3_try6` (run.json: `dip_valleys: true`, commit `ea80b6a`, git `dirty: true`).
- Passes: D1 (52), D2 (31), D7 (hash matches the expected value), east of x 2404 m (0 cells over 0.5 m), 202 dip box at 240 m (23.487, floor 22.251), 101 A `stream_bearing_vs_strike_deg` (83.736, max 84.833), 202 B `floor_elevation_p5_m` (327.43, now passes; failed on base_2a).
- Fails: D4 dip box 101 at 240 m (20.190); D5 101 (0.244 at 700 m, limit 0.210); D4 lowland box for all of 101 and 202, and 42 at 20, 60 and 120 m (42 at 120 m passed on try 5); 202 B `with_dip_area_percent` (36.391, floor 36.573); 202 B `crest_sharpness_m` (102.5; passed on try 5 and base_2a); 202 B `plunge_south_m_per_km` (101.212; passed on try 5); width row, 101 N west-edge height 332 m (target 334 to 414).
- D3 frozen gate rows: 23 / 21 / 19 of 26 (try5 was 23 / 21 / 21; base_2a 22 / 21 / 20). 15 fails in total, against 13 on try 5.
- Against base_2a: 42 `with_dip_area_percent` is gained (36.299 fail to 37.226 pass); 202 `floor_elevation_p5_m` is gained (323.474 to 327.43); 202 `with_dip_area_percent` and `crest_sharpness_m` are lost.
- Against try 5: 202 `plunge_south_m_per_km` and `crest_sharpness_m` are lost (both passed on try 5); 42 `with_dip_area_percent` is unchanged (pass). Nothing is gained.
- Pits over 6 m: 42 has 4 closed basins (deepest 15.7 m), 101 has 3 (deepest 10.1 m), 202 has 3 (deepest 14.1 m). The builder's numbers files match my recompute to 0.01 m. I did not compare pit counts with the builder log.

## Results

| # | Check | Result | Evidence |
|---|---|---|---|
| D1 | `python -m pytest relief/tests -m fast` (from `Tools/`, `.venv`) | PASS | 52 passed, 53 deselected, 1 warning, exit 0. Log: `Tools/data/relief_out/f3_m3_try6/d1.log` |
| D2 | `relief/tests/test_decouple.py`, `relief/tests/test_west_lowland.py` (slow included), `relief/tests/test_dip_valleys.py` | PASS | 31 passed, exit 0 (5 + 14 + 12). Log: `Tools/data/relief_out/f3_m3_try6/d2.log` |
| D3 | Frozen gate rows, Seeds 42/101/202 (`landforms/gate.py`, bands from `Resources/Schemas/landforms/gate.json`) | FAIL, 15 rows | Pass counts of 26: try6 23 / 21 / 19; try5 23 / 21 / 21; base_2a 22 / 21 / 20. Recompute: `Tools/data/relief_out/f3_m3_try6/gate_recheck_d3_rows.json` (runs f3_m3_try6, base_2a, f3_m2_try5). Log: `d3_recheck.log` |
| D4 | Dip-slope box `0,0,1300,4000`, bearing 0, compare C5 `0,0,2500,4000` | FAIL, one value | 101 at 240 m 20.190 (band 22.251-41.324). All other dip-box values pass. Output: `gate_recheck_dip_box.txt` |
| D5 | Regularity, dip-slope box, bearing 0 (pass at or under C3 + 0.15 = 0.210) | FAIL, one seed | C3 0.060 at 1980 m. 42 0.145 at 700 m ok; 101 0.244 at 700 m FAIL; 202 0.086 at 1160 m ok |
| D4 | Lowland box `0,0,350,2300`, compare C2 `2000,0,4000,700`, `--no-d5` | FAIL, seeds 42, 101 and 202 | Band (m): 20 m 0.187-0.416, 60 m 0.873-1.621, 120 m 1.925-3.575, 240 m 3.385-6.287. 42 fails at 20 m (0.470), 60 m (2.200) and 120 m (3.712), passes at 240 m (5.296). 101 all four fail. 202 all four fail. Output: `gate_recheck_lowland_box.txt` (the D5 lines printed there are not judged, per `--no-d5`) |
| D6 | Whole-Patch contour pair vs C3 | RENDERED, no verdict | `Tools/data/relief_out/f3_m3_try6/contours_vs_c3.png` present (builder render). Not re-rendered in this run |
| D7 | Determinism: Seed 42 re-run in a new process into `f3_m3_try6_d7` with `dip_valleys=True` | PASS | `heightfield_16bit.png` sha256 `b4aa695b7cda798a94e15502ab48d101d694904c12fe02de1bc505dc569e03df` in both f3_m3_try6 and f3_m3_try6_d7 (matches the expected value). Exit 0. Stdout: `Tools/data/relief_out/f3_m3_try6/d7.stdout.txt` |
| Width | `relief/tests/dip_slope_width.py data/relief_out/f3_m3_try6 42 101 202` | FAIL, one row | N lowland edge (200 m or less): 42 0, 101 60, 202 20 m. S lowland edge (450 m or less): 42 280, 101 280, 202 0 m. N west-edge height (334-414 m): 42 379, 101 332, 202 355 m (script prints whole metres). Output: `gate_recheck_width.txt` |
| East | try6 vs f4_m2_try2, east of x 2404 m, heightfield v/65535 × 1000 | PASS | Max abs diff 0.229 m (42), 0.015 m (101), 0.015 m (202). Cells over 0.5 m: 0 of 400,400 each. Cells over 1 m: 0. JSON: `Tools/data/relief_out/f3_m3_try6/east_check_vs_f4_m2_try2.json` |
| Pits | Closed basins over 6 m (fill minus z, 4 m export), Seeds 42/101/202 | n/a (raw) | Listed below. Recompute: `Tools/data/relief_out/f3_m3_try6/gate_recheck_pits.json`. Counts of basins 4-6 m after breaching were not recomputed here |

## Ruling 24 rows (f3_m3_try6 against f3_m2_try5 and base_2a, valleys on)

| Row | f3_m3_try6 | f3_m2_try5 | base_2a | try 6 result |
|---|---|---|---|---|
| 101 A `stream_bearing_vs_strike_deg` | 83.736 (pass, max 84.833) | 82.372 (pass) | 80.931 (pass) | PASS |
| 202 B `with_dip_area_percent` | 36.391 (fail, floor 36.573) | 36.350 (fail) | 37.710 (pass) | FAIL, same as try 5; lost vs base_2a |
| 202 B `crest_sharpness_m` | 102.5 (fail) | 111.25 (pass) | 110.0 (pass) | FAIL, new vs try 5 |
| 202 dip box D4 at 240 m | 23.487 (floor 22.251) | 23.587 (pass) | 24.426 (pass) | PASS |

base_2a dip-box values are carried from the try 4 doc (recomputed there); the D3 rows were recomputed here.

## Try 6 targets

The targets are carried from the try 5 doc. The try 6 brief was not re-read for this run.

| Target | f3_m3_try6 | Result |
|---|---|---|
| 101 D5 ≤ 0.210 | 0.244 (at 700 m) | FAIL |
| 202 B `with_dip_area_percent` ≥ 36.573 (band floor) | 36.391 | FAIL |
| 101 A `stream_bearing_vs_strike_deg` ≤ 84.833 | 83.736 | PASS |
| 202 dip box 240 m ≥ 22.251 | 23.487 | PASS |

## D3 rows

| Seed | try6 fails (3 / 5 / 7 of 26) | New vs try5 | Passing now that failed on base_2a |
|---|---|---|---|
| 42 | B `against_dip_median_slope_deg`, `crest_sharpness_m`, `cliff_band_width_m` | none | B `with_dip_area_percent` |
| 101 | B `strike_deg`, `floor_elevation_p5_m`, `against_dip_median_slope_deg`, `crest_sharpness_m`, `cliff_band_width_m` | none | none (A `stream_bearing_vs_strike_deg` passes on both) |
| 202 | B `strike_deg`, `main_crest_height_min_m`, `plunge_south_m_per_km`, `against_dip_median_slope_deg`, `with_dip_area_percent`, `crest_sharpness_m`, `cliff_band_width_m` | B `plunge_south_m_per_km` (lost, 104.34 pass to 101.212 fail), B `crest_sharpness_m` (lost, 111.25 pass to 102.5 fail) | B `floor_elevation_p5_m` |

Against base_2a: 202 B `with_dip_area_percent` and `crest_sharpness_m` are lost; 202 B `floor_elevation_p5_m` is gained; 42 B `with_dip_area_percent` is gained.
Against try 5: 202 B `plunge_south_m_per_km` and `crest_sharpness_m` are lost. Nothing is gained. 101 is unchanged.

## D4 and D5 values (Seeds 42, 101, 202)

Dip box, D4 std of z-gauss (m), bands 20 m 0.890-1.653, 60 m 4.413-8.196, 120 m 10.580-19.649, 240 m 22.251-41.324. C3 1.272 / 6.304 / 15.114 / 31.788.

| Run | Seed | 20 m | 60 m | 120 m | 240 m | D5 peak |
|---|---|---|---|---|---|---|
| f3_m3_try6 | 42 | 1.327 ok | 6.139 ok | 12.765 ok | 24.990 ok | 0.145 at 700 m, ok |
| f3_m3_try6 | 101 | 1.176 ok | 5.283 ok | 10.891 ok | 20.190 FAIL | 0.244 at 700 m, FAIL |
| f3_m3_try6 | 202 | 1.396 ok | 6.573 ok | 13.224 ok | 23.487 ok | 0.086 at 1160 m, ok |
| f3_m2_try5 (from try5 doc) | 101 | 1.135 ok | 5.238 ok | 10.793 ok | 19.782 FAIL | 0.218 at 700 m, FAIL |
| base_2a (from try4 doc) | 101 | 0.937 | 4.090 FAIL | 8.720 FAIL | 18.793 FAIL | 0.014 at 1820 m, ok |

Lowland box, D4 std (m), bands 20 m 0.187-0.416, 60 m 0.873-1.621, 120 m 1.925-3.575, 240 m 3.385-6.287. C3 0.320 / 1.247 / 2.750 / 4.836.

| Run | Seed | 20 m | 60 m | 120 m | 240 m |
|---|---|---|---|---|---|
| f3_m3_try6 | 42 | 0.470 FAIL | 2.200 FAIL | 3.712 FAIL | 5.296 ok |
| f3_m3_try6 | 101 | 0.148 FAIL | 0.530 FAIL | 0.948 FAIL | 1.690 FAIL |
| f3_m3_try6 | 202 | 1.098 FAIL | 5.012 FAIL | 10.312 FAIL | 17.452 FAIL |
| f3_m2_try5 (from try5 doc) | 42 | 0.518 FAIL | 1.826 FAIL | 3.200 ok | 5.304 ok |
| f3_m2_try5 (from try5 doc) | 101 | 0.161 FAIL | 0.624 FAIL | 1.128 FAIL | 1.890 FAIL |
| f3_m2_try5 (from try5 doc) | 202 | 1.081 FAIL | 5.081 FAIL | 10.691 FAIL | 18.128 FAIL |

Against try 5, 42 at 120 m moves from pass (3.200) to fail (3.712). 42 at 20 m (0.518 to 0.470) is closer to its band but still fails; 60 m (1.826 to 2.200) is further from its band and still fails. Nothing else in the lowland box changes class.

## Pits: closed basins over 6 m (4 m export, fill minus z)

Location is the basin centre (x east, y north, metres). Depth is the max of fill minus z in try6. The f4 column is the max depth of f4_m2_try2 over the same footprint.

| Seed | x, y (m) | try6 depth (m) | area (m²) | f4_m2_try2 depth, same footprint (m) |
|---|---|---|---|---|
| 42 | 1245, 1002 | 15.7 | 7824 | 12.4 |
| 42 | 3565, 447 | 9.6 | 5344 | 9.6 |
| 42 | 3916, 170 | 6.5 | 3296 | 6.5 |
| 42 | 3394, 498 | 6.3 | 1168 | 6.3 |
| 101 | 3933, 227 | 10.1 | 5232 | 10.1 |
| 101 | 3881, 753 | 9.4 | 5856 | 9.4 |
| 101 | 1076, 3908 | 6.3 | 4368 | 6.4 |
| 202 | 3726, 1003 | 14.1 | 49696 | 14.1 |
| 202 | 2019, 3917 | 6.5 | 2864 | 6.4 |
| 202 | 971, 1094 | 6.2 | 2128 | 6.5 |

Against try 5, these basins are no longer over 6 m: 42 at 1433, 3763 (was 9.6 m); 101 at 895, 490 (was 8.6 m) and 1615, 3450 (was 7.0 m); 202 at 776, 3388 (was 6.9 m). 42 at 1242, 1006 is now 15.7 m, up from 11.1 m, and 202 at 2013, 3928 is now 6.5 m at 2019, 3917 (was 13.3 m). These are the same basins at different depths or footprints, so they are not compared one-to-one.

Script: `Tools/data/relief_out/f3_m3_try6/gate_recheck_pits.json` (scratchpad script `pits_try6.py`, copied from `pits_try5.py`).

## Notes

- Commands, from `Tools/` with `.venv/Scripts/python.exe`: D1 `-m pytest relief/tests -m fast`; D2 `-m pytest relief/tests/test_decouple.py relief/tests/test_west_lowland.py relief/tests/test_dip_valleys.py`; D7 `-m relief.run f3_m3_try6_d7 dip_valleys=True --seeds 42` (run in a new process; hash checked with sha256sum); D4/D5 `-m relief.tests.form_bands` with the briefed boxes, bearing and compare boxes; width `relief/tests/dip_slope_width.py data/relief_out/f3_m3_try6 42 101 202`; east `east_check.py f3_m3_try6 f4_m2_try2`.
- D3 used the runner `d3_gate.py` (scratchpad) on the three Seeds only, calling `landforms/gate.py`.
- Code state: run.json records commit `ea80b6a` with `dirty: true`. D7 matched the hash, so the run and the working tree agree for Seed 42 only.
- Seed 303 was run by the builder (run.json lists it) and is in the builder's files. Its numbers are not reported here.
- Builder numbers files (`numbers_f3_m3_try6_*.json`) were not overwritten. Recomputed copies are `gate_recheck_*` in the same folder. The builder's dip and lowland values match these to 0.01 m, and its D3 pass counts (23 / 21 / 19) match.
- Not done: D6 contour pair was not re-rendered; the existing picture is listed only. The base_2a dip-box values are from the try 4 doc.
- Nothing was edited in code, and nothing was committed.

Written by the data-gate runner, 2026-12-02.
