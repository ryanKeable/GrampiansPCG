# Data gate D1-D7: f3_m2_try3 (form 3, dip valleys, method 2 try 3)

Summary: the candidate passes the data gate once the three rulings are applied. No raw FAIL is left uncovered.
- Raw FAILs: three. D3 (202 with_dip_area_percent, 38.33 to 36.57, lost a pass), D4 gate box (Seed 101 at 60, 120, 240 m), D5 diagnostic box (Seeds 42 and 101).
- Ruling 13 covers the D3 loss. Ruling 9 covers the D4 gate-box fails (C3-box D4 changes are logged). Ruling 12 covers the D5 diagnostic-box fails (D5 is gated on the C3 box only, and that passes).
- D4 on the diagnostic box passes for all three Seeds. Seed 42 now passes all four scales on the gate box (try2 failed two).
- D1 passes (39). D2 passes (16 of 17). The one failure is the pinned hash, expected, and the new hash matches the builder's c236f78a.
- D7 passes: two Seed 42 runs give the same heightfield_16bit.png hash.
- East of x = 2400 m the heightfield matches base_2a to 0.23 m or less, with no cell over 0.5 m.
- D6 is rendered with no verdict (the reviewer reads it).
- Seed 303 was generated but is held out: its numbers are not in this report, as in try2.

## Results

| # | Check | Result | Evidence |
|---|---|---|---|
| D1 | `python -m pytest relief/tests -m fast` | PASS | 39 passed, 52 deselected, 1 warning (RuntimeWarning in test_schema, unrelated). Log: `Tools/data/relief_out/f3_m2_try3_d1.log`, exit 0 |
| D2 | `test_decouple.py` + `test_dip_valleys.py` | PASS, with one expected failure | 16 passed, 1 failed: `test_seed42_heightfield_matches_pinned` (expected, default recipe changed). New hash `c236f78a82ef6b73689b43d8ceb714ba20154a2d840af089ffc1a5e230ef4170`, matches the builder's c236f78a. Repin at commit |
| D3 | Gate A and B rows vs base_1130 (Seeds 42, 101, 202) | FAIL, covered by ruling 13 | One row lost: Seed 202 B `with_dip_area_percent` 38.331 (pass) to 36.569 (band fail). Accepted at about 36.57 |
| D3 | Gate A and B rows vs base_2a (Seeds 42, 101, 202) | no loss | Seed 202 `with_dip_area_percent` 37.724 (pass) to 36.569 (fail): the same row as above, covered by ruling 13 |
| D3 | Gains vs base_1130 | info | Seed 42 B `strike_deg` 13.174 to 11.194 (now pass); Seed 202 B `crest_sharpness_m` 115.0 to 112.5 (now pass). Part A: 12/12 on every Seed |
| D3 | Seed 101 `hypsometric_integral` | PASS | 0.200 (band floor 0.1987). Ruling 11 not needed. Base_1130 0.202 |
| D4 | Scale bands, gate box `0 0 1200 3700`, compare C5 | FAIL, covered by ruling 9 | Seed 42 all ok (1.205 / 5.640 / 11.884 / 22.972). Seed 202 all ok. Seed 101 fails at 60 m (4.142 vs 4.197 floor), 120 m (8.676 vs 9.877), 240 m (18.242 vs 20.532). Logged, not gated |
| D4 | Scale bands, diagnostic box `900 0 2300 3700` | PASS | All 12 cells inside the band. Seed 101 1.772 / 8.327 / 19.316 / 39.888. Band is a ±30 % guess (no compare box), flagged by the tool |
| D5 | Regularity, gate box | PASS | Peaks 0.361 (Seed 42, 600 m), 0.059 (Seed 101), 0.123 (Seed 202); limit C3 0.223 + 0.15 = 0.373 |
| D5 | Regularity, diagnostic box | FAIL, covered by ruling 12 | Seed 42 0.218 at 620 m; Seed 101 0.237 at 600 m. Limit C3 0.067 + 0.15 = 0.217. Seed 202 0.131 ok. Not gated on this box |
| D6 | Whole-Patch contour pair, C3 vs Seed 42 | RENDERED, no verdict | `Tools/data/relief_out/f3_m2_try3/relief_sheet.png` |
| D7 | Determinism, Seed 42 re-run in a new process into `Tools/data/relief_out/f3_m2_try3_d7` | PASS | Both `heightfield_16bit.png` hashes `c236f78a82ef6b73689b43d8ceb714ba20154a2d840af089ffc1a5e230ef4170`. Re-run exit 0 |
| Extra | East of x = 2400 m vs base_2a, heightfield decoded as v / 65535 × 1000 | PASS | Max abs diff 0.214 m (42), 0.229 m (101), 0.229 m (202). Cells over 0.5 m: 0 of 400,400 each. Whole-Patch max diff for context: 66.6, 57.6, 66.7 m |

## Notes

- The C5 compare box for D4 is `C5:0,0,2500,4000`. It is not written in the Handoff docs. I found it by searching for the box whose C5 values match try2's stored band (1.6189, 7.3582, 15.8661, 31.4049). Only this box matched in a 100 m grid search.
- The diagnostic-box D4 band is a guess (±30 % of C3), so its pass is weak evidence.
- The D7 re-run exited 0. The `grampians_check.sheet` crash noted in try2 did not occur here.
- Nothing was edited and nothing was committed. New files are only the run folders under `Tools/data/relief_out/f3_m2_try3*`, the `numbers_*.json` files in the try3 folder, the D1 log, and this doc.

Written by the data-gate runner, 2026-11-30.
