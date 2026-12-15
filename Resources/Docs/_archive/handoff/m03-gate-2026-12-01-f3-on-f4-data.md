# Data gate D1-D7: f3_on_f4 (form 3, dip valleys on, over committed form 4 `ea80b6a`)

Summary: raw result FAIL. This doc makes no ruling. Seeds 42, 101 and 202 only; no Seed 303 number is reported.
- Run: `Tools/data/relief_out/f3_on_f4` (run.json: `dip_valleys: true`, form 4 code, committed default valleys off).
- Ruling 24 rows (form 3 must clear 4 against base_2a): 3 of 4 pass. 202 dip box D4 at 240 m still fails (21.95, floor 22.25).
- D1 and D2 pass. D7 hash matches. East of x 2400 passes (0 cells over 0.5 m).
- FAILs: 13 D3 rows (all also fail on base_2a, none new), 202 dip box D4 at 240 m (new vs base_2a), D5 dip box 101 (0.220 > 0.210), D4 lowland box for 101 and 202 (all four scales fail on 101; 202 fails all four), and the width row for 101 (N west-edge height 333.07 m, target 334-414).
- Not covered by a listed ruling: 202 dip box 240 m, D5 dip box 101, the D4 lowland box rows for 101 and 202, the width row 101, and the 13 inherited D3 rows. Covered: only the D4 dip box 101 at 120 and 240 m (ruling 9, which fails also on base_2a).

## Results

| # | Check | Result | Evidence |
|---|---|---|---|
| D1 | `python -m pytest relief/tests -m fast` | PASS | 51 passed, 1 xfailed (the strict xfail `test_each_valley_is_cut_all_along[202]`, ruling 21), 53 deselected, exit 0. Log: `Tools/data/relief_out/f3_on_f4/d1.log` |
| D2 | `relief/tests/test_decouple.py` (committed default, valleys off) | PASS | 5 passed, exit 0, including `test_seed42_heightfield_matches_pinned`. Log: `Tools/data/relief_out/f3_on_f4/d2.log` |
| D2 | `relief/tests/test_west_lowland.py` (slow included) | PASS | 14 passed, exit 0. Same log |
| D3 | Frozen gate rows, Seeds 42/101/202 (`landforms/gate.py`, bands from `Resources/Schemas/landforms/gate.json`) | FAIL, 13 rows, all inherited | Pass counts of 26 rows: f3_on_f4 23 / 21 / 21; base_2a 22 / 21 / 20; f4_m2_try2 23 / 20 / 19. Numbers: `Tools/data/relief_out/f3_on_f4/numbers_f3_on_f4_d3_gate.json` |
| D4 | Dip-slope box `0,0,1300,4000`, compare C5 `0,0,2500,4000`, bearing 0 | FAIL, see coverage | Band (m): 20 m 0.890-1.653, 60 m 4.413-8.196, 120 m 10.580-19.649, 240 m 22.251-41.324 |
| D5 | Regularity, dip-slope box, bearing 0 | FAIL, see coverage | Lag is the distance of the peak. C3 0.060 at 1980 m (limit 0.210). |
| D4 | Lowland box `0,0,350,2300`, compare C2 `2000,0,4000,700`, `--no-d5` | FAIL, see coverage | Band (m): 20 m 0.187-0.416, 60 m 0.873-1.621, 120 m 1.925-3.575, 240 m 3.385-6.287 |
| D6 | Whole-Patch contour pair vs C3 | RENDERED, no verdict | `Tools/data/relief_out/f3_on_f4/contours_vs_c3.png` present |
| D7 | Determinism: Seed 42 re-run in a new process into `f3_on_f4_d7` with `dip_valleys=True` | PASS | `heightfield_16bit.png` sha256 `0b0115ef1742f392927777bfc6496b3181d6ea19ab9e1b23d2d4b3012f652119` in both f3_on_f4 and f3_on_f4_d7 (match). Exit 0. Stdout: `Tools/data/relief_out/f3_on_f4/d7.stdout.txt` |
| Width | `relief/tests/dip_slope_width.py data/relief_out/f3_on_f4` | FAIL, one row | N lowland edge (target 200 m or less): 42 0 m, 101 100 m, 202 0 m. S lowland edge (450 m or less): 42 260 m, 101 260 m, 202 0 m. N west-edge height (334-414 m): 42 377 m, 101 333.07 m (raw median; script prints 333), 202 358 m. Script output is rounded to whole metres. The same script on f4_m2_try2 gives 0 / 60 / 20 m, 260 / 260 / 0 m, 404 / 335 / 361 m (matches the f4 data gate doc) |
| East | f3_on_f4 vs f4_m2_try2, east of x 2404 m, heightfield v/65535 × 1000 | PASS | Max abs diff 0.214 m (42), 0.153 m (101), 0.229 m (202). Cells over 0.5 m: 0 of 400,400 each. Cells over 1 m: 0. Numbers: `Tools/data/relief_out/f3_on_f4/east_check_vs_f4_m2_try2.json` |
| Pits | Closed pits, from `Tools/data/relief_out/f3_on_f4.log` (copied) | n/a (raw) | seed 42: closed pits 4.0-6.0 m after breaching: 0; deeper basins left closed: 7 (max 21.1 m). seed 101: closed pits 4.0-6.0 m after breaching: 0; deeper basins left closed: 4 (max 10.1 m). seed 202: closed pits 4.0-6.0 m after breaching: 1; deeper basins left closed: 2 (max 14.1 m) |

## Ruling 24 rows (form 3 must clear these four against base_2a, valleys on)

| Row | f3_on_f4 | base_2a | f4_m2_try2 | Result |
|---|---|---|---|---|
| 101 A `stream_bearing_vs_strike_deg` | passes | passes | 85.109 (fail, max 84.833) | PASS |
| 202 B `with_dip_area_percent` | passes | passes | 36.340 (fail) | PASS |
| 202 B `crest_sharpness_m` | passes | passes | 115.0 (fail) | PASS |
| 202 dip box D4 at 240 m | 21.949 (floor 22.251) | 24.426 (pass) | 21.462 (fail) | FAIL, 0.30 under |

## D3 and D4 changes against base_2a and f4_m2_try2

- D3 vs base_2a: no row lost. Gained: 42 B `with_dip_area_percent` (base fails), 202 B `floor_elevation_p5_m` (base fails).
- D3 vs f4_m2_try2: no row lost. Gained: 101 A `stream_bearing_vs_strike_deg`, 202 B `with_dip_area_percent`, 202 B `crest_sharpness_m`.
- D4 dip box vs base_2a: 42 all pass (as base). 101 at 60 m passes (base fails); 101 at 120 m fails (base also fails; value 9.877 vs base 8.720, closer to the band); 101 at 240 m fails (base also fails; 19.041 vs base 18.793). 202 at 240 m fails (base passes, 24.426): new fail.
- D4 dip box vs f4_m2_try2: 101 at 120 m 9.877 (f4 8.910), at 240 m 19.041 (f4 16.947): moved toward the band. 202 at 240 m 21.949 (f4 21.462): moved toward the band, still a fail.
- D4 lowland box vs base_2a: 42 all four pass (base fails all four). 101: 20 m 0.135 (base 0.099), 60 m 0.505 (base 0.485), 120 m 0.995 (base 1.356, worse), 240 m 1.825 (base 4.176 pass, now fails). 202: 20 m 0.974 (base 1.004), 60 m 4.554 (base 4.208, worse), 120 m 9.401 (base 9.431), 240 m 16.810 (base 19.985). Against f4_m2_try2 (101: 0.148/0.518/1.051/1.938; 202: 0.848/3.645/7.796/14.752), 101 is lower at all four scales and 202 is higher at 60 m (4.554 vs 3.645) and at 120 and 240 m.
- D5 dip box: 42 0.189 at 600 m (ok; f4 0.310 at 700 m); 101 0.220 at 700 m (FAIL; f4 0.091 at 640 m); 202 0.081 at 940 m (ok; f4 0.127 at 820 m).

## FAIL coverage

Rulings checked: 9, 12, 13, 15, 16, 19, 21, 24 in `Resources/Docs/Handoff/m03-orchestration-plan-2026-11-30.md` (quoted from the file as read at the start of this run; not edited).

Quoted words used:
- Ruling 9: "for this form, D4 is judged as no new fail in the box over the Seeds' own dip slope."
- Ruling 12: "D5 on the diagnostic box for 101 is 0.238 against a limit of 0.217. The diagnostic box is used for D4 only (ruling 9); D5 is gated on the C3 box, where it passes."
- Ruling 13: "202 D3 `with_dip_area_percent` is 36.57 against a limit of about 36.6, 0.03 under."
- Ruling 15: "D5 on the dip-slope box measures form 3's valleys, not form 4. It is logged and goes to form 3's re-gate."
- Ruling 16: "D4 lowland box is judged as 'no Seed worse than the baseline' (the ruling 9 standard)."
- Ruling 19: "D5 on the dip-slope box is form 3's (as ruling 15), for the solo run too."
- Ruling 21: "101 lowland box: ... ruling 16 is not applied to this row. The visual reviewer judges whether 101's lowland reads too flat against C3."
- Ruling 24: "Form 3's re-gate must clear all 4 against base_2a with its valleys on, and if it cannot, they are escalated with form 3."

| Row | Value | Covered? | Reason |
|---|---|---|---|
| D4 dip box 202 at 240 m | 21.949 < 22.251 | not covered | Base_2a passes (24.426), so this is a new fail, which ruling 9 does not cover. Ruling 24 names this row as one form 3 must clear and does not excuse it |
| D5 dip box 101 | 0.220 > 0.210 | not covered | Ruling 15 routes D5 on this box to form 3's re-gate (this run). It says the number "goes to" the re-gate and accepts no value |
| D4 lowland box 101 (all four scales fail) | 0.135 / 0.505 / 0.995 / 1.825 | not covered | Ruling 21 names this row but says ruling 16 is not applied and that the visual reviewer decides. It accepts no value. At 240 m, base_2a passed (4.176), so this is a new fail |
| D4 lowland box 202 (all four scales fail) | 0.974 / 4.554 / 9.401 / 16.810 | not covered | Ruling 16 covers "no Seed worse than the baseline". 202 at 60 m is worse than base_2a (4.554 vs 4.208), so this run is outside the words of ruling 16 |
| Width row 101, N west-edge height | 333.07 m < 334 | not covered | No listed ruling names the width row. f4_m2_try2 had 335 m for 101 and passed |
| D3 inherited fails (13 rows, all also fail on base_2a) | 42: `against_dip_median_slope_deg`, `crest_sharpness_m`, `cliff_band_width_m`; 101: `strike_deg`, `floor_elevation_p5_m`, `against_dip_median_slope_deg`, `crest_sharpness_m`, `cliff_band_width_m`; 202: `strike_deg`, `main_crest_height_min_m`, `plunge_south_m_per_km`, `against_dip_median_slope_deg`, `cliff_band_width_m` | not covered | None of these rows is named by a listed ruling. Not new vs base_2a |
| D4 dip box 101 at 120 m and 240 m | 9.877 and 19.041 | covered | Ruling 9: no new fail. Base_2a also fails both (8.720 and 18.793) |
| D4 lowland box 42 | all pass | n/a | |

Ruling 24 rows: 3 of 4 clear. The fourth (202 dip box at 240 m) fails. Ruling 24 says the rows "are not waived".

## Notes

- Runs and checks: D1 and D2 pytest ran from `Tools/` with `.venv/Scripts/python.exe`. D7 ran `-m relief.run f3_on_f4_d7 dip_valleys=True --seeds 42`. D4 and D5 ran `relief/tests/form_bands.py` with the briefed boxes, bearing and compare boxes. Outputs in `Tools/data/relief_out/f3_on_f4/`.
- D3 used the runner `d3_gate.py` in the session scratchpad (`C:\Users\minion\AppData\Local\Temp\claude\1276eb9ca2902a20\be6d65d6-3b59-4ec7-a4e5-d5c5ee2789bd\scratchpad\d3_gate.py`), which calls `landforms/gate.py` for the three Seeds only.
- Seed 303 is in the f3_on_f4 run folder and in the closed-pit log. Its numbers are not reported here.
- The dip-box numbers for base_2a and f4_m2_try2 are read from `Tools/data/relief_out/f4_m2_try2/numbers_base_2a_dip_box_gate.json` and `numbers_f4_m2_try2_dip_box_gate.json`. The lowland base_2a numbers are in `numbers_base_2a_lowland_box_gate.json` in the same folder.
- The f3_on_f4 D5 lag for each Seed is the distance of its autocorrelation peak: 42 600 m, 101 700 m, 202 940 m.
- Nothing was edited, and nothing was committed. New files: `Tools/data/relief_out/f3_on_f4_d7/`, the logs, numbers and east JSON in `Tools/data/relief_out/f3_on_f4/`, and this doc.

Written by the data-gate runner, 2026-12-01.
