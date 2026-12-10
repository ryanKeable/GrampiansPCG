# Data gate: quilt_try1 (local quilt pick, east_hill=False, Seeds 42/101/202)

Summary: raw results, no ruling. Seed 303 not run or reported.
- L1 locality: PASS. Largest change beyond 1500 m is 0.027 m (baseline 85.3 m).
- L2 D7 determinism: PASS. Seed 42 hash matches quilt_try1 and the expected value.
- L3 D1 fast suite: FAIL, 9 failed, 49 passed. All 9 are in `test_decouple` (east_range) or `test_east_hill` (paused form 5).
- D3 frozen rows: 24 / 20 / 20 of 26 (f3_m3_try6: 23 / 21 / 19). Two rows gained, one lost. 14 rows fail, against 15.
- D4/D5 dip and lowland boxes: same fail set as f3_m3_try6, no new fails. Dip D5 peak for 101 is 0.253 (limit 0.210).
- SE spur box: FAIL, with new fails against f3_m3_try6 (which passed). The band is a guess (no compare box).
- Q2 roughness: FAIL. Quilt is further from C3 than f3_m3_try6 on the 60 m-blur std for all three Seeds.
- Form 3 cut: FAIL on Seed 202 (max 72.9 m against a 70 m target). Seeds 42 and 101 pass.
- Pits: quilt 1 / 2 / 1 closed basins over 6 m (deepest 8.8 m). f3_m3_try6 4 / 3 / 3. D6 contour PNG exists.

## Results

| # | Check | Result | Evidence |
|---|---|---|---|
| L1 | Locality, 2 bumps x 3 Seeds, bands from 1500 m | PASS | Max 0.027 m (101, bump (1200,1200), 1500-2000 m). Beyond 1500 m every other max is 0.0 to 0.023 m. Baseline (`quilt_baseline/locality.json`) max 85.3 m. `quilt_try1/gate_locality.json` |
| L2 | D7 determinism, Seed 42 re-run in `quilt_try1_d7` | PASS | sha256 `10d5d4f1...642ba` in quilt_try1, quilt_try1_d7 and the expected value. `quilt_try1/gate_d7.stdout.txt` |
| L3 | `pytest relief/tests -m fast -q` | FAIL | 9 failed, 49 passed, 54 deselected, exit 1. `quilt_try1/gate_d1.log` |
| L3b | `test_quilt`, `test_dip_valleys`, `test_west_lowland` (slow included) | PASS | 29 passed, exit 0. `quilt_try1/gate_l3_slow.log` |
| D3 | Frozen gate rows (`landforms/gate.py`, `gate.json`) | counts only | quilt 24 / 20 / 20; f3 23 / 21 / 19 (recomputed; matches template). `quilt_try1/gate_d3.py`, `gate_d3_rows.json` |
| D4 dip | Box `0,0,1300,4000`, bearing 0, C5 compare | FAIL, one value | 101 at 240 m 20.636 (floor 22.251). Same as f3 (20.190) |
| D5 dip | Peak limit C3 + 0.15 = 0.210 | FAIL, one seed | 101 0.253 at 700 m (f3 0.244). 42 0.095 ok; 202 0.102 ok |
| D4 lowland | Box `0,0,350,2300`, C2 compare, `--no-d5` | FAIL, seeds 42, 101, 202 | Same fail set as f3. No new fails |
| SE spur | Box `3000,0,4000,1500`, bearing 0, no compare | FAIL | Band is a guess (+-30 % of C3). New fails vs f3 (PASS): 42 at 60 m (3.961 vs 3.999 floor); 101 at 20 m (0.765), 60 m (3.480), 120 m (7.819). |
| Q2 | Roughness, 60 m blur std and mean abs Laplacian, whole Patch | FAIL | Std: quilt further from C3 than f3 for 42, 101, 202. Laplacian: passes for 42 only. `quilt_try1/gate_roughness.py` |
| Cut | Form 3 cut, valleys off minus on | FAIL, Seed 202 | max 68.5 / 55.5 / 72.9 m; p99.9 62.0 / 50.8 / 67.1 m. f3_m3_try6 not reported (no valleys-off run) |
| Pits | Closed basins over 6 m, 4 m export | counts only | quilt 1 / 2 / 1; f3 4 / 3 / 3. `quilt_try1/gate_cut_pits.py` |
| D6 | `contours_vs_c3.png` | PASS | File present in `quilt_try1/`. Not re-rendered; this checks existence only |

## Details

### L3, failing tests
All 9 failures are in the two files named by the builder:
- `relief/tests/test_decouple.py::test_east_range_moves_only_the_east[42|101|202]` (3)
- `relief/tests/test_east_hill.py::test_hill_moves_only_its_foot[42|101|202]` (3)
- `relief/tests/test_east_hill.py::test_one_hill_on_the_east_margin[42|101|202]` (3)

Each name or file refers to east_hill or east_range, so the builder's grouping matches. The claim that they failed before the quilt change is unverified: git stash was not allowed, and no committed-code run was made.

The test counts differ from the template (52 passed, 53 deselected). The suite size has changed since f3_m3_try6, so the counts are not directly comparable.

### D3 row changes, quilt_try1 against f3_m3_try6
- Gained: 42 B `against_dip_median_slope_deg`; 202 B `crest_sharpness_m`.
- Lost: 101 B `plunge_south_m_per_km`.
- Net +1 pass (64 against 63 of 78 rows).

### D4/D5 values
Dip box, D4 std (m) at 20/60/120/240 m: 42 1.457 / 6.606 / 13.242 / 25.289; 101 1.136 / 5.219 / 11.026 / 20.636 (fail); 202 1.418 / 6.477 / 13.245 / 23.731. Bands 0.890-1.653 / 4.413-8.196 / 10.580-19.649 / 22.251-41.324.

Lowland box, D4 std (m): 42 0.434 / 1.950 / 3.637 / 5.558 (20, 60 and 120 m fail; 240 m passes); 101 and 202 fail at all four scales. Against f3: 42 is nearer its band at each scale but still outside it.

### Q2 roughness
C3: std 5.360, mean abs Laplacian 1.722. quilt_try1 / f3_m3_try6 std: 42 5.657 / 5.571; 101 5.167 / 5.235; 202 5.588 / 5.536. Pass rule: |quilt - C3| <= |f3 - C3| on both metrics, per Seed. Result per Seed: 42 FAIL (std), 101 FAIL (both), 202 FAIL (both). The brief set no threshold for this check; the rule is the one stated in the task.

### Form 3 cut
Cut = valleys-off export (`quilt_try1_nov`) minus valleys-on export (`quilt_try1`), in metres from `visual_audit.load_seed`. Seed 202 has 209 cells above 70 m. The minimum is negative (-18 to -22 m), so valleys-on also raises some cells. The f3_m3_try6 value is not available because no valleys-off run exists for it.

### Pits
quilt_try1, centres (x, y, depth m): 42 (3780, 557, 6.5); 101 (3941, 1929, 8.8), (1468, 2825, 8.3); 202 (3816, 1045, 7.5).
f3_m3_try6 recomputed with the same function: 42 (1244, 1003, 15.7), (3565, 447, 9.4), (3393, 499, 6.3), (3916, 170, 6.1); 101 (3931, 226, 10.1), (3881, 752, 8.8), (1074, 3909, 6.2); 202 (3718, 1004, 14.1), (2018, 3918, 6.5), (971, 1094, 6.2). The template listed 6.5 for (3916, 170) and 9.6 for (3565, 447). The recompute differs by up to 0.4 m; the cause is not checked.

### Paths
The first D7 run was started with `data/relief_out/...` and wrote to `Tools/data/relief_out/data/relief_out/quilt_try1_d7`. It was stopped, its stray folder was removed, and the run was repeated as `python -m relief.run quilt_try1_d7 ...`. The no-valleys run was started with the correct name, `quilt_try1_nov`. `quilt_try1_303` was not touched.

### Files written
In `Tools/data/relief_out/quilt_try1/`: `gate_locality.json`, `gate_d7.stdout.txt`, `gate_d1.log`, `gate_l3_slow.log`, `gate_d3.py`, `gate_d3_rows.json`, `gate_bands.sh` and its `gate_bands_*.txt` and `gate_bands_quilt_try1.json`, `gate_roughness.py` and `.json`, `gate_cut_pits.py` and `.json`. The f3 form-bands output went to the scratchpad, not to f3_m3_try6.

Written by the data-gate runner, 2026-12-02. No code edited, nothing committed.
