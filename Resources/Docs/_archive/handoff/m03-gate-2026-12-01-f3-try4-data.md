# Data gate D1-D7: f3_m2_try4 (form 3 dip valleys, try 4, valleys on by override)

Summary: raw result FAIL. This doc makes no ruling. Seeds 42, 101 and 202 only; no Seed 303 number is reported.
- Run: `Tools/data/relief_out/f3_m2_try4` (run.json: `dip_valleys: true`, commit `ea80b6a`, git `dirty: true`).
- Passes: D1, D2, D7 (hash matches the expected value), east of x 2404 m (0 cells over 0.5 m), the 202 dip box at 240 m (24.059, floor 22.251), and the N lowland edge and S lowland edge width rows.
- New vs base_2a (passes on base, fails on try 4): 101 A `stream_bearing_vs_strike_deg` (80.931 to 85.560, max 84.833), 202 B `with_dip_area_percent` (37.710 to 35.756, limit about 36.6), 101 lowland box at 240 m (4.176 to 1.637), 101 D5 dip box (0.014 to 0.255, limit 0.210).
- Also failing, not new vs base_2a: 101 dip box at 240 m (base also fails), 202 lowland box at all four scales (base also fails all four), and the 14 D3 rows listed below (all fail or pass the same way on base except the two new D3 rows above).
- Width row: 101 N west-edge height 332 m (target 334 to 414). Not new vs base_2a (base not measured for this row); f4_m2_try2 had 335 m.
- Against f3_on_f4: D3 loses 101 A and 202 B `with_dip_area_percent`; gains 202 B `plunge_south_m_per_km`.
- Seed 42 passes the D4 dip and lowland boxes at all four scales. Seed 101 fails the lowland box at all four and the dip box at 240 m. Seed 202 fails the lowland box at all four.
- Builder numbers files in the run folder were recomputed here: the D3, dip-box and lowland-box values match.

## Results

| # | Check | Result | Evidence |
|---|---|---|---|
| D1 | `python -m pytest relief/tests -m fast` (from `Tools/`, `.venv`) | PASS | 52 passed, 53 deselected, 1 warning, exit 0. No xfail this run (the f3_on_f4 doc had 1 xfailed, `test_each_valley_is_cut_all_along[202]`). Log: `Tools/data/relief_out/f3_m2_try4/d1.log` |
| D2 | `relief/tests/test_decouple.py`, `relief/tests/test_west_lowland.py` (slow included), `relief/tests/test_dip_valleys.py` | PASS | 31 passed, exit 0 (5 + 14 + 12). Log: `Tools/data/relief_out/f3_m2_try4/d2.log` |
| D3 | Frozen gate rows, Seeds 42/101/202 (`landforms/gate.py`, bands from `Resources/Schemas/landforms/gate.json`) | FAIL, 14 rows | Pass counts of 26: try4 23 / 20 / 21; f3_on_f4 23 / 21 / 21; base_2a 22 / 21 / 20. Recompute: `Tools/data/relief_out/f3_m2_try4/gate_recheck_d3_rows.json` |
| D4 | Dip-slope box `0,0,1300,4000`, bearing 0, compare C5 `0,0,2500,4000` | FAIL, one value | 101 at 240 m 20.177 (band 22.251-41.324). All other dip-box values pass. Output: `gate_recheck_dip_box.txt` |
| D5 | Regularity, dip-slope box, bearing 0 (pass at or under C3 + 0.15 = 0.210) | FAIL, one seed | C3 0.060 at 1980 m. 42 0.145 at 1420 m ok; 101 0.255 at 680 m FAIL; 202 0.122 at 1200 m ok |
| D4 | Lowland box `0,0,350,2300`, compare C2 `2000,0,4000,700`, `--no-d5` | FAIL, seeds 101 and 202 | Band (m): 20 m 0.187-0.416, 60 m 0.873-1.621, 120 m 1.925-3.575, 240 m 3.385-6.287. 42 all pass; 101 all four fail; 202 all four fail. Output: `gate_recheck_lowland_box.txt` |
| D6 | Whole-Patch contour pair vs C3 | RENDERED, no verdict | `Tools/data/relief_out/f3_m2_try4/contours_vs_c3.png` present. Not re-rendered in this run |
| D7 | Determinism: Seed 42 re-run in a new process into `f3_m2_try4_d7` with `dip_valleys=True` | PASS | `heightfield_16bit.png` sha256 `729251020c8fc52ae4a4c90556770a4cd2f13679b03b3a8184ee6935999bcf2d` in both f3_m2_try4 and f3_m2_try4_d7 (matches the expected value). Exit 0. Stdout: `Tools/data/relief_out/f3_m2_try4/d7.stdout.txt` |
| Width | `relief/tests/dip_slope_width.py data/relief_out/f3_m2_try4 42 101 202` | FAIL, one row | N lowland edge (200 m or less): 42 0, 101 120, 202 20 m. S lowland edge (450 m or less): 42 240, 101 260, 202 0 m. N west-edge height (334-414 m): 42 382, 101 332, 202 355 m (script prints whole metres). Output: `gate_recheck_width.txt` |
| East | try4 vs f4_m2_try2, east of x 2404 m, heightfield v/65535 × 1000 | PASS | Max abs diff 0.229 m (42), 0.015 m (101), 0.229 m (202). Cells over 0.5 m: 0 of 400,400 each. Cells over 1 m: 0. JSON: `Tools/data/relief_out/f3_m2_try4/east_check_vs_f4_m2_try2.json` |
| Pits | Closed pits, from `Tools/data/relief_out/f3_m2_try4.log` (Seeds 42, 101, 202 lines only) | n/a (raw) | Seed 42: closed pits 4.0-6.0 m after breaching: 0; deeper basins left closed: 4 (max 9.4 m). Seed 101: 0; 2 (max 10.1 m). Seed 202: 0; 3 (max 14.1 m) |

## Ruling 24 rows (f3_m2_try4 against f3_on_f4 and base_2a, valleys on)

| Row | f3_m2_try4 | f3_on_f4 | base_2a | try 4 result |
|---|---|---|---|---|
| 101 A `stream_bearing_vs_strike_deg` | 85.560 (fail, max 84.833) | 83.868 (pass) | 80.931 (pass) | FAIL, new vs base_2a |
| 202 B `with_dip_area_percent` | 35.756 (fail, limit about 36.6) | 36.673 (pass) | 37.710 (pass) | FAIL, new vs base_2a |
| 202 B `crest_sharpness_m` | 112.5 (pass) | 110.0 (pass) | 110.0 (pass) | PASS |
| 202 dip box D4 at 240 m | 24.059 (floor 22.251) | 21.949 (fail) | 24.426 (pass) | PASS |

## Try 4 targets

| Target | f3_m2_try4 | Result |
|---|---|---|
| 202 dip box 240 m ≥ 22.251 | 24.059 | PASS |
| 101 D5 ≤ 0.210 | 0.255 (at 680 m) | FAIL |
| 101 N west-edge height ≥ 334 m | 332 m (script, whole metres) | FAIL |

## D3 rows

| Seed | try4 fails (3 / 6 / 5 of 26) | New vs base_2a | Passing now that failed on base_2a |
|---|---|---|---|
| 42 | `against_dip_median_slope_deg`, `crest_sharpness_m`, `cliff_band_width_m` | none | `with_dip_area_percent` (base failed) |
| 101 | A `stream_bearing_vs_strike_deg`; B `strike_deg`, `floor_elevation_p5_m`, `against_dip_median_slope_deg`, `crest_sharpness_m`, `cliff_band_width_m` | A `stream_bearing_vs_strike_deg` | none |
| 202 | B `strike_deg`, `main_crest_height_min_m`, `with_dip_area_percent`, `against_dip_median_slope_deg`, `cliff_band_width_m` | B `with_dip_area_percent` | `floor_elevation_p5_m`, `plunge_south_m_per_km` (base failed) |

Against f3_on_f4: no row fails on try 4 that passed there except 101 A and 202 B `with_dip_area_percent`; 202 B `plunge_south_m_per_km` passes on try 4 (failed on f3_on_f4).

## D4 and D5 values (Seeds 42, 101, 202)

Dip box, D4 std of z-gauss (m), bands 20 m 0.890-1.653, 60 m 4.413-8.196, 120 m 10.580-19.649, 240 m 22.251-41.324. C3 1.272 / 6.304 / 15.114 / 31.788.

| Run | Seed | 20 m | 60 m | 120 m | 240 m | D5 peak |
|---|---|---|---|---|---|---|
| f3_m2_try4 | 42 | 1.282 | 6.080 | 12.805 | 24.965 | 0.145 at 1420 m, ok |
| f3_m2_try4 | 101 | 1.053 | 4.958 | 10.635 | 20.177 FAIL | 0.255 at 680 m, FAIL |
| f3_m2_try4 | 202 | 1.363 | 6.685 | 13.827 | 24.059 | 0.122 at 1200 m, ok |
| f3_on_f4 (recomputed) | 101 | 1.107 | 4.773 | 9.877 FAIL | 19.041 FAIL | 0.220 at 700 m, FAIL |
| f3_on_f4 (recomputed) | 202 | 1.322 | 5.975 | 11.798 | 21.949 FAIL | 0.081 at 940 m, ok |
| base_2a (recomputed) | 101 | 0.937 | 4.090 FAIL | 8.720 FAIL | 18.793 FAIL | 0.014 at 1820 m, ok |
| base_2a (recomputed) | 202 | 1.289 | 5.581 | 11.595 | 24.426 | 0.092 at 1820 m, ok |

Lowland box, D4 std (m), bands 20 m 0.187-0.416, 60 m 0.873-1.621, 120 m 1.925-3.575, 240 m 3.385-6.287. C3 0.320 / 1.247 / 2.750 / 4.836.

| Run | Seed | 20 m | 60 m | 120 m | 240 m |
|---|---|---|---|---|---|
| f3_m2_try4 | 42 | 0.397 | 1.546 | 3.142 | 5.193 (all pass) |
| f3_m2_try4 | 101 | 0.127 FAIL | 0.445 FAIL | 0.834 FAIL | 1.637 FAIL |
| f3_m2_try4 | 202 | 0.985 FAIL | 4.946 FAIL | 10.665 FAIL | 18.408 FAIL |
| base_2a (from its file) | 101 | 0.099 | 0.485 | 1.356 | 4.176 (pass) |
| base_2a (from its file) | 202 | 1.004 | 4.208 | 9.431 | 19.985 |

## Notes

- Commands, from `Tools/` with `.venv/Scripts/python.exe`: D1 `-m pytest relief/tests -m fast`; D2 `-m pytest relief/tests/test_decouple.py relief/tests/test_west_lowland.py relief/tests/test_dip_valleys.py`; D7 `-m relief.run f3_m2_try4_d7 dip_valleys=True --seeds 42`; D4/D5 `relief/tests/form_bands.py` with the briefed boxes, bearing and compare boxes; width `relief/tests/dip_slope_width.py data/relief_out/f3_m2_try4 42 101 202`.
- D3 used the runner `d3_gate.py` (scratchpad) on the three Seeds only, calling `landforms/gate.py`.
- Code state: run.json records commit `ea80b6a` with `dirty: true`. The working tree has uncommitted edits to `Tools/relief/generator.py` and `macro.py`. D7 re-ran on that working tree and matched the hash, so the run and the working tree agree for Seed 42 only.
- Seed 303 was run by the builder (run.json lists it) and is in the closed-pit log. Its numbers are not reported here.
- Builder numbers files (`numbers_f3_m2_try4_*.json`) were not overwritten. Recomputed copies are `gate_recheck_*` in the same folder; they match the builder's dip and lowland values and D3 pass counts.
- base_2a and f3_on_f4 dip-box values were recomputed for this doc. Base lowland values are from `Tools/data/relief_out/f4_m2_try2/numbers_base_2a_lowland_box_gate.json`.
- Not done: D6 contour pair was not re-rendered; the existing picture is listed only.
- Nothing was edited in code, and nothing was committed.

Written by the data-gate runner, 2026-12-01.
