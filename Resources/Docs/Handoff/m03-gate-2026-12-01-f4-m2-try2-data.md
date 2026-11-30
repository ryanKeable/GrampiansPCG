# Data gate D1-D7: f4_m2_try2 (form 4, method 2, try 2, dip_valleys=False, west_dip_deg 14.0)

Summary: raw result FAIL. This doc makes no ruling. Seeds 42, 101 and 202 only; no Seed 303 number is reported.
- Passes: D6 is rendered but has no verdict here; D7 (hash matches); east of x 2400 (max 0.244 m, 0 cells over 0.5 m); width row (all three targets); `test_west_lowland.py` in full (14 passed, including `test_no_new_closed_pits` and the slow tests).
- Fails covered by a listed ruling: D1 `test_each_valley_is_cut_all_along[202]` (ruling 21); D4 dip box 101 at 120 and 240 m (no new fail, ruling 9); D4 lowland box 101 (ruling 21, which names this row); D4 lowland box 202 (ruling 16); D5 dip box 42 (rulings 15 and 19).
- Fails not covered by a listed ruling: D2 pinned Seed 42 test; D3 new fails 101 A `stream_bearing_vs_strike_deg`, 202 B `with_dip_area_percent` (36.34, 0.23 under) and 202 B `crest_sharpness_m` (115.0); D4 dip box 202 at 240 m (new fail); and 16 D3 rows that also fail on base_2a.

## Results

| # | Check | Result | Evidence |
|---|---|---|---|
| D1 | `python -m pytest relief/tests -m fast` | FAIL, one, covered by ruling 21 | 51 passed, 1 failed: `test_dip_valleys.py::test_each_valley_is_cut_all_along[202]`; 53 deselected; 1 warning (RuntimeWarning in schema.py, as before). Log: `Tools/data/relief_out/f4_m2_try2/d1.log`, exit 1 |
| D2 | `test_decouple.py` + `test_west_lowland.py` (slow included) | FAIL, one, not covered | 18 passed, 1 failed: `test_decouple.py::test_seed42_heightfield_matches_pinned`. Output hash `0b0115ef1742...4b3012f652119`; pinned `a2999914a877...d3d10d87e64a4`. The test runs the default recipe (form 3's `dip_valleys` on), so it does not match this run's hash. Log: `Tools/data/relief_out/f4_m2_try2/d2.log` |
| D2 | f4_m2t2_off, Seed 42, hash | PASS | `c236f78a82ef6b73689b43d8ceb714ba20154a2d840af089ffc1a5e230ef4170` (expected `c236f78a…`). Existing folder hashed here; not re-run in this gate |
| D2 | `test_west_lowland.py` in full (extra row) | PASS | 14 passed, exit 0, including `test_no_new_closed_pits[42/101/202]` and the slow tests. Log: `Tools/data/relief_out/f4_m2_try2/d2_west_lowland_full.log` |
| D3 | Frozen gate rows (`landforms/gate.py`, bands from `Resources/Schemas/landforms/gate.json`), Seeds 42/101/202 | FAIL, see coverage below | Pass counts of 26 rows: f4_m2_try2 23 / 20 / 19 (42/101/202); base_2a 22 / 21 / 20. New fails vs base_2a: 101 A `stream_bearing_vs_strike_deg` 85.109 (max 84.833); 202 B `with_dip_area_percent` 36.340 (min 36.573); 202 B `crest_sharpness_m` 115.0 (band 105.0-112.5). Fixed vs base_2a: 42 B `with_dip_area_percent` (36.299 to 39.687); 202 B `floor_elevation_p5_m` (323.474 to 327.430). Numbers: `Tools/data/relief_out/f4_m2_try2/numbers_f4_m2_try2_d3_gate.json` |
| D4 | Scale bands, dip-slope box `0,0,1300,4000`, compare C5 `0,0,2500,4000`, bearing 0 | FAIL, see coverage below | f4_m2_try2: Seed 42 all ok (1.276 / 5.396 / 11.078 / 22.816). Seed 101 fails at 120 m (8.910, floor 10.580) and 240 m (16.947, floor 22.251); 20 and 60 m ok. Seed 202 fails at 240 m (21.462, floor 22.251); other scales ok. base_2a: Seed 42 all ok; Seed 101 fails at 60, 120, 240 m (4.090 / 8.720 / 18.793); Seed 202 all ok (24.426 at 240 m). Output: `numbers_f4_m2_try2_dip_box_gate.json`, `numbers_base_2a_dip_box_gate.json` |
| D5 | Regularity, dip-slope box `0,0,1300,4000`, bearing 0 | FAIL, covered by rulings 15 and 19 | C3 0.060 at 1980 m (limit 0.210). f4_m2_try2: Seed 42 0.310 at 700 m (FAIL); Seed 101 0.091 at 640 m (ok); Seed 202 0.127 at 820 m (ok). base_2a: 0.078 at 720 m, 0.014 at 1820 m, 0.092 at 1820 m (all ok) |
| D4 | Scale bands, lowland box `0,0,350,2300`, compare C2 `2000,0,4000,700`, `--no-d5` | FAIL, see coverage below | f4_m2_try2: Seed 42 all ok (0.350 / 1.539 / 2.875 / 5.003); base_2a: Seed 42 all fail. Seed 101 fails all four (0.148 / 0.518 / 1.051 / 1.938; band floors 0.187 / 0.873 / 1.925 / 3.385); base_2a 101 fails 20, 60, 120 m (0.099 / 0.485 / 1.356) and passes 240 m (4.176). Seed 202 fails all four (0.848 / 3.645 / 7.796 / 14.752); base_2a 202 fails all four (1.004 / 4.208 / 9.431 / 19.985). Output: `numbers_f4_m2_try2_lowland_box_gate.json`, `numbers_base_2a_lowland_box_gate.json` |
| D5 | Lowland box | not run | `--no-d5` as briefed |
| D6 | Whole-Patch contour pair vs C3 | RENDERED by the run, no verdict | `Tools/data/relief_out/f4_m2_try2/contours_vs_c3.png`. Not re-rendered here; the reviewer reads it |
| D7 | Determinism, Seed 42 re-run in a new process into `Tools/data/relief_out/f4_m2_try2_d7` | PASS | `heightfield_16bit.png` hash `055853ca4b3e7b3837da06464e6f716628318b14dfcdafa06e9b75c7336c76e8` (expected `055853ca…`). `heightfield.json` byte-identical to the original run. Exit 0. Command: `-m relief.run f4_m2_try2_d7 dip_valleys=False --seeds 42`. Stdout: `Tools/data/relief_out/f4_m2_try2/d7.stdout.txt` |
| Width | `relief/tests/dip_slope_width.py data/relief_out/f4_m2_try2` | PASS, all three targets | N lowland edge (y 1800-3700, target 200 m or less): 42 0 m, 101 60 m, 202 20 m. S lowland edge (y 0-1800, target 450 m or less): 42 260 m, 101 260 m, 202 0 m. N west-edge height (x 0-300, target 334 to 414): 42 404 m, 101 335 m, 202 361 m. base_2a for comparison: N edge 240 / 840 / 410 m; S edge 0 / 520 / 0 m; N height 326 / 317 / 322 m |
| East | f4_m2_try2 vs base_2a, east of x = 2404 m, heightfield decoded as v / 65535 × 1000 | PASS | Max abs diff 0.214 m (42), 0.244 m (101), 0.229 m (202). Cells over 0.5 m: 0 of 400,400 each. Cells over 1 m: 0. Numbers: `Tools/data/relief_out/f4_m2_try2/east_check_vs_base_2a.json` |

## FAIL coverage

Rulings checked: 9, 13, 15, 16, 19, 21, 22, 23 in `Resources/Docs/Handoff/m03-orchestration-plan-2026-11-30.md`. Ruling 9: "D4 is judged as no new fail in the box over the Seeds' own dip slope." Ruling 13: "202 D3 `with_dip_area_percent` is 36.57 against a limit of about 36.6, 0.03 under." Ruling 15: "D5 on the dip-slope box measures form 3's valleys, not form 4." Ruling 16: "D4 lowland box is judged as 'no Seed worse than the baseline'." Ruling 19: "D5 on the dip-slope box is form 3's (as ruling 15), for the solo run too." Ruling 21: "202 with_dip 36.47: logged as a near-miss ... (0.10 under ...)"; "101 lowland box: ... ruling 16 is not applied to this row." Ruling 22 and 23 name no FAIL row here.

| Row | Value | Covered? | Reason |
|---|---|---|---|
| D1 `test_each_valley_is_cut_all_along[202]` | fails | covered | Ruling 21: form 3 test at 202, xfail at the form 4 commit |
| D2 pinned Seed 42 test | hash `0b0115ef…` | not covered | No listed ruling names it. The plan's f4_try3 entry calls the repin a commit step, not a ruling |
| D3 101 A `stream_bearing_vs_strike_deg` | 85.109 > 84.833 | not covered | New vs base_2a (base passes). No ruling names this row |
| D3 202 B `with_dip_area_percent` | 36.340 < 36.573 | not covered | Rulings 13 and 21 accept 36.57 and 36.47 (0.03 and 0.10 under). This is 0.23 under, so the words do not plainly cover it |
| D3 202 B `crest_sharpness_m` | 115.0 > 112.5 | not covered | New vs base_2a (base passes). No ruling names this row |
| D3 inherited, also fail on base_2a | 42 `against_dip_median_slope_deg` 11.474, `crest_sharpness_m` 97.5, `cliff_band_width_m` 140.0; 101 `strike_deg` 18.327, `floor_elevation_p5_m` 317.805, `against_dip_median_slope_deg` 11.089, `crest_sharpness_m` 100.0, `cliff_band_width_m` 210.0; 202 `strike_deg` 28.973, `main_crest_height_min_m` 581.603, `plunge_south_m_per_km` 99.868, `against_dip_median_slope_deg` 11.682, `cliff_band_width_m` 160.0 | not covered | Not new, but no listed ruling names them |
| D4 dip box 101 at 120 m and 240 m | 8.910 and 16.947 (fail) | covered | Base_2a also fails both, so there is no new fail: ruling 9 standard. The 240 m value moved further from the band (base 18.793) |
| D4 dip box 202 at 240 m | 21.462 < 22.251 | not covered | New fail (base_2a 24.426 passes). Ruling 9 asks for no new fail |
| D4 dip box 42 | all ok | n/a | |
| D5 dip box 42 | 0.310 > 0.210 | covered | Rulings 15 and 19: the dip-box D5 is form 3's |
| D4 lowland box 101 (all four scales fail) | 240 m 1.938 (base 4.176 pass); 120 m 1.051 (base 1.356) | covered, with a caveat | Ruling 21 names this row and says ruling 16 is not applied to it; the visual reviewer decides. Ruling 21 was written for f4_try3's numbers, so the orchestrator should confirm it reaches this run |
| D4 lowland box 202 (all four scales fail) | 0.848 / 3.645 / 7.796 / 14.752 (base 1.004 / 4.208 / 9.431 / 19.985) | covered | Ruling 16: no Seed worse than the baseline; every 202 value moved toward the band |

## Notes

- D3 used a runner written for this gate, kept in the session scratchpad: `C:\Users\minion\AppData\Local\Temp\claude\1276eb9ca2902a20\be6d65d6-3b59-4ec7-a4e5-d5c5ee2789bd\scratchpad\d3_gate.py`. It calls `landforms/gate.py` `measure` and `check` on `relief/measures.seed_grid` output, for f4_m2_try2 and base_2a, Seeds 42/101/202 only. Only its output is in the project.
- The east check ran from `scratchpad\east_check.py`. The width row's base_2a numbers are the script's own output: the N lowland edge is 240 / 840 / 410 m (42 / 101 / 202), the S lowland edge is 0 / 520 / 0 m, and the N west-edge height is 326 / 317 / 322 m.
- D7 stdout also reports, for Seed 42: `closed pits 4.0-6.0 m after breaching: 0; deeper basins left closed: 8 (max 12.4 m)`. This is the run's own output and is not a gate row here; it is raw data for the reviewer, since the builder said the closed pits are removed.
- D4 and D5 use `relief/tests/form_bands.py` with the briefed boxes, bearing and compare boxes. The four `numbers_*` files were written in this folder with new names and did not overwrite the builder's `numbers_dip_box.json` and `numbers_lowland_box.json`.
- Builder's figures differ from the gate's for two rows: 202 `crest_sharpness_m` (builder 110, gate 115.0) and 101 `stream_bearing_vs_strike_deg` (builder 85.16, gate 85.109). The gate figures are reported here.
- The fast suite count is 51 passed here; the f4_try3 doc recorded 48 passed. The test count changed between runs, not in this gate.
- Nothing was edited, and nothing was committed. New files: `Tools/data/relief_out/f4_m2_try2_d7/`, the logs and JSON files in `Tools/data/relief_out/f4_m2_try2/`, and this doc.
- The orchestration plan file (`Resources/Docs/Handoff/m03-orchestration-plan-2026-11-30.md`) reported as changed on disk during this run. The rulings above are quoted from the version read at the start of the run; this gate did not edit it.

Written by the data-gate runner, 2026-12-01.
