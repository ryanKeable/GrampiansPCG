# Data gate D1-D7: f4_solo (form 4 alone, dip_valleys off, west_dip_deg 13.5)

Summary: the data gate does not pass. Three raw fails are not covered by a ruling, so the run is FAIL.
- Not covered, D3: Seed 202 `with_dip_area_percent` falls from 37.71 (base_2a) and 38.34 (base_1130) to 32.72, below the band floor of 36.57. Ruling 13 (cited in the form 3 try3 doc) accepted about 36.57 only.
- Not covered, D4 lowland box: Seed 101 at 240 m passes on base_2a (4.176) and fails on f4_solo (3.355, floor 3.385). Ruling 16 says no Seed is worse than baseline at any scale.
- Not covered, dip-slope width target: Seed 42 north west-edge height is 418 m, 4 m over the 414 m limit. The brief's extra targets have no ruling.
- Covered: D4 dip-slope box has no new fail vs baseline (ruling 9). D5 dip-slope box fails on all three Seeds (rulings 15/19: logged only).
- Pass: D1, D7 (Seed 42 hash matches f4_solo), east of x 2400 m (max diff 0.244 m, 0 cells over 0.5 m).
- D2: the pinned-hash test fails as expected. Its hash is `8927781311952b6c...3ffc8ad`, not f4_solo's; the pinned test runs the default recipe.
- Seed 303: nothing reported from it.

## Results

| # | Check | Result | Evidence |
|---|---|---|---|
| D1 | `python -m pytest relief/tests -m fast` | PASS | 46 passed, 53 deselected, 1 warning (RuntimeWarning in test_schema, as before). Log: `Tools/data/relief_out/f4_solo/d1.log`, exit 0 |
| D2 | `test_west_lowland.py` + `test_decouple.py` (incl. slow `test_quilt_pick_east_of_the_crest_is_unchanged`) | PASS, with one expected failure | 12 passed, 1 failed: `test_seed42_heightfield_matches_pinned`. Test output hash `8927781311952b6cfad9e6e11337820b61ca00f1975ecdf48f0c4441c3ffc8ad`; pinned `a2999914a877...d3d10d87e64a4`. Expected because the default recipe changed. f4_solo's own Seed 42 PNG hash is `60b9d94a...`. Log: `Tools/data/relief_out/f4_solo/d2.log` |
| D3 | Frozen gate rows (`landforms/gate.py`, bands from `Resources/Schemas/landforms/gate.json`), Seeds 42/101/202, vs base_2a and base_1130 | FAIL, not covered | Lost row (both refs): Seed 202 B `with_dip_area_percent` 37.71 (base_2a) or 38.34 (base_1130) to 32.72 (band 36.57-49.27). Gained rows, vs base_2a: 42 B `with_dip_area_percent` 36.30 to 37.76; 101 B `floor_elevation_p5_m` 313.62 to 324.70; 202 B `floor_elevation_p5_m` 323.47 to 327.43. Gained vs base_1130: 42 B `strike_deg` 13.17 to -0.36; 42 and 101 and 202 as above; 202 B `crest_sharpness_m` 115.0 to 112.5. Pass counts of 26 rows: f4_solo 23/22/20 (42/101/202); base_2a 22/21/20; base_1130 21/21/19. Part A: all rows pass. Numbers: `Tools/data/relief_out/f4_solo/numbers_f4_solo_d3_gate.json` |
| D4 | Scale bands, dip-slope box `0 0 1300 4000`, compare C5 `0,0,2500,4000`, bearing 0 | FAIL, covered by ruling 9 (no new fail) | f4_solo: Seed 42 all ok (1.587 / 6.212 / 12.521 / 24.482). Seed 202 all ok (1.357 / 5.893 / 12.447 / 24.169). Seed 101 fails at 120 m (9.826, floor 10.580) and 240 m (19.226, floor 22.251). base_2a: Seed 42 all ok; Seed 202 all ok; Seed 101 fails at 60, 120 and 240 m. So f4 fails a subset of base_2a's cells. Band from C3 and C5 with the 30 % minimum. Numbers: `numbers_f4_solo_dip_box.json`, `numbers_base_2a_dip_box.json` |
| D4 | Scale bands, lowland box `0 0 350 2300`, compare C2 `2000,0,4000,700` | FAIL, see note | f4_solo: Seed 42 fails at 20/60/120 m (0.428, 1.729, 3.623), ok at 240 m (6.170). Seed 101 fails at 20/60/240 m (0.129, 0.741, 3.355), ok at 120 m (1.947). Seed 202 fails all four (0.948, 4.001, 8.601, 16.062). base_2a: Seed 42 fails all four; Seed 101 fails 20/60/120 m, ok at 240 m (4.176); Seed 202 fails all four. Versus base_2a, every cell is closer to the band or to C3 except Seed 101 at 240 m: it passes on base_2a and fails on f4_solo (3.355, 0.03 under the floor; distance from C3 rises 0.66 to 1.48). That is the only new fail, and ruling 16 does not allow it. |
| D5 | Regularity, dip-slope box, bearing 0 | FAIL, covered by rulings 15/19 (logged, not gated) | C3 0.060 at 1980 m, limit 0.210. f4_solo: Seed 42 0.428 at 680 m; Seed 101 0.286 at 660 m; Seed 202 0.339 at 880 m. base_2a: 0.078, 0.014, 0.092 (all ok). This is the old gully comb that form 3 replaces. |
| D5 | Lowland box | not run | `--no-d5` as briefed |
| D6 | Whole-Patch contour pair vs C3 | RENDERED, no verdict | `Tools/data/relief_out/f4_solo/contours_vs_c3.png`. Reviewer reads it |
| D7 | Determinism, Seed 42 re-run in a new process into `Tools/data/relief_out/f4_solo_d7` | PASS | Both `heightfield_16bit.png` hashes `60b9d94a4e9a3b09a2a60118d1dda0670fed8baa76b57cf4ee330b75f7f9d25e`; `heightfield.json` identical. Exit 0. Command: `-m relief.run f4_solo_d7 dip_valleys=False west_dip_deg=13.5 --seeds 42`. The brief's order (`--seeds 42 west_dip_deg=13.5 ...`) fails argparse, so the overrides come first. `west_dip_deg=13.5` is the default; run.json lists only `dip_valleys=False`. Stdout: `Tools/data/relief_out/f4_solo/d7.stdout.txt` |
| Dip | `relief/tests/dip_slope_width.py` (Seeds 42, 101, 202) | FAIL on one target, not covered | f4_solo: north lowland edge 0 / 50 / 20 m (target 200 m or less, pass); south lowland edge 200 / 200 / 0 m (target 450 m or less, pass); north west-edge height 418 / 342 / 371 m (target 334 to 414, **Seed 42 fails by 4 m**). base_2a for comparison: north edge 240 / 840 / 410 m; south 0 / 520 / 0 m; height 326 / 317 / 322 m |
| East | f4_solo vs base_2a, east of x = 2400 m (columns from x = 2404 m), heightfield decoded as v / 65535 × 1000 | PASS | Max abs diff 0.229 m (42), 0.244 m (101), 0.229 m (202). Cells over 0.5 m: 0 of 400,400 each. Cells over 1 m: 0. Numbers: `Tools/data/relief_out/f4_solo/east_check_vs_base_2a.json` |

## Notes

- D3 runs `landforms/gate.py` through `measures.seed_grid` on the 20 m grid, the same as the f3 try3 and f4 try1 docs. The runner script is in the session scratchpad. Only its output (`numbers_f4_solo_d3_gate.json`) is in the project.
- D4 and D5 use `relief/tests/form_bands.py` with the briefed boxes, bearing and compare boxes. The dip-slope C5 box is `0,0,2500,4000`, as in the f3 try3 and f4 try1 docs. Output: `numbers_f4_solo_*_box.json` and `numbers_base_2a_*_box.json` in the f4_solo folder.
- Ruling 17 (no south strip required on 202) is not needed here: 202's south lowland edge is 0 m, which passes.
- Ruling 16 is not met on the lowland box: Seed 101 at 240 m. The author should check this, since the ruling as written does not allow it.
- The Seed 42 north west-edge height miss (418 m vs 414 m) is small. No ruling covers it; the author should decide.
- Nothing was edited and nothing was committed. New files: `Tools/data/relief_out/f4_solo_d7/`, the logs and JSON files in `Tools/data/relief_out/f4_solo/`, and this doc.

Written by the data-gate runner, 2026-12-01.
