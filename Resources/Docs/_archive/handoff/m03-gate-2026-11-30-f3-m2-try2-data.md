# Data gate D1-D7: f3_m2_try2 (form 3, seeded valleys on the west dip slope)

Summary: the candidate does not pass the data gate. It fails D3, D4 (gate box) and D5 (diagnostic box).
- D3: one gate row that passed in both references fails now. Seed 101, hypsometric_integral, 0.198 against a band floor of 0.1987 (base_1130 0.202, base_2a 0.201).
- D3 gains: three rows newly pass (Seed 42 strike, Seed 42 with-dip area, Seed 202 crest sharpness). No Part A row changes.
- D4, gate box: Seed 101 is below the band at 60, 120 and 240 m. base_2a fails the same Seed in the same way, so this is not new.
- D5, diagnostic box: Seed 101 peak 0.238 against a limit of 0.217. base_2a passed this at 0.211, so this is new.
- D1, D2, D7 pass. D6 is rendered with no verdict.
- East of x = 2400 m the heightfield matches base_2a to about 0.23 m for all three Seeds, with no cell over 0.5 m.
- Seed 303 is held out. Its numbers are not in this report.

## Results

| # | Check | Result | Evidence |
|---|---|---|---|
| D1 | `pytest relief/tests -m fast` | PASS | 39 passed, 52 deselected, 1 warning (RuntimeWarning in test_schema, unrelated) |
| D2 | `test_decouple::test_east_range_moves_only_the_east` + `test_dip_valleys.py` | PASS | 15 passed. The decouple test asserts < 1e-2 m west of the mask (test_decouple.py line 37) |
| D3 | Gate A and B rows vs base_1130 and base_2a | FAIL | 1 row lost on both references (Seed 101 hypsometric_integral). 3 rows newly pass. Lists below |
| D4 | Scale bands, gate box `0 0 1200 3700` (band from C3 and C5 compare) | FAIL | Seed 101 at 60, 120, 240 m is below band. Seeds 42 and 202 pass. base_2a fails the same Seed in the same way |
| D4 | Scale bands, diagnostic box `900 0 2300 3700` | band is a guess (±30 % of C3) | All Seeds inside the guessed band |
| D5 | Regularity, gate box | PASS | Peaks 0.195 (42), 0.056 (101), 0.105 (202); limit C3 0.223 + 0.15 |
| D5 | Regularity, diagnostic box | FAIL | Seed 101 peak 0.238 at 600 m; limit C3 0.067 + 0.15 = 0.217. base_2a passed at 0.211 |
| D6 | Whole-Patch contour pair, C3 vs Seed 42 | RENDERED, no verdict | `Tools/data/relief_out/f3_m2_try2/relief_sheet.png` (C3 column, Seed 42 column; colour and grey rows) |
| D7 | Determinism, Seed 42 twice | PASS | a, b and f3_m2_try2/seed_42 all have heightfield_16bit.png sha256 `73756a4b816fd3faac5e4c3f2b72a85364cac6d339e23f1b001705fd14f1d2e3` |

Gate result on the two form_bands boxes: gate box FAIL (D4 on Seed 101, D5 passes), diagnostic box FAIL (D5 on Seed 101).

## D3 lists (gate rows, Seeds 42, 101, 202)

Against base_1130:
- Passed there, fails now: Seed 101 B `hypsometric_integral` 0.202 (pass) → 0.198 (band 0.1987 to 0.2832, fail).
- Newly pass: Seed 42 B `strike_deg` 13.174 (fail, band -1.18 to 12.81) → 11.075 (pass). Seed 42 B `with_dip_area_percent` 35.199 (fail, band 36.573 to 49.270) → 36.779 (pass). Seed 202 B `crest_sharpness_m` 115.0 (fail, band 105 to 112.5) → 110.0 (pass).
- Part A: no changes on any Seed.

Against base_2a:
- Passed there, fails now: Seed 101 B `hypsometric_integral` 0.201 (pass) → 0.198 (fail).
- Newly pass: Seed 42 B `with_dip_area_percent` 36.286 (fail) → 36.779 (pass).
- Part A: no changes on any Seed.

## D4 and D5 tables (`form_bands`, `--seeds 42 101 202 --bearing 5`)

Gate box `0 0 1200 3700`, compare C5. Values are std of z - gauss(σ) in metres.

| | σ=1 (20 m) | σ=3 (60 m) | σ=6 (120 m) | σ=12 (240 m) | D5 peak (lag) |
|---|---|---|---|---|---|
| Band | 0.848-1.619 | 4.197-7.795 | 9.877-18.343 | 20.532-38.131 | limit 0.373 |
| C3 | 1.211 | 5.996 | 14.110 | 29.332 | 0.223 (1180 m) |
| Seed 42 | 1.184 ok | 5.154 ok | 10.830 ok | 21.944 ok | 0.195 ok (620 m) |
| Seed 101 | 0.859 ok | 4.003 FAIL | 8.857 FAIL | 18.903 FAIL | 0.056 ok (720 m) |
| Seed 202 | 1.158 ok | 5.413 ok | 11.730 ok | 25.023 ok | 0.105 ok (1040 m) |

Overall: FAIL. base_2a has the same band and the same Seed 101 failures (3.909, 8.110, 17.448). Here Seed 101 is slightly closer to the band.

Diagnostic box `900 0 2300 3700`. The band is a guess (±30 % of C3).

| | σ=1 | σ=3 | σ=6 | σ=12 | D5 peak (lag) |
|---|---|---|---|---|---|
| Band (guess) | 1.167-2.167 | 5.189-9.637 | 11.788-21.892 | 24.638-45.756 | limit 0.217 |
| C3 | 1.667 | 7.413 | 16.840 | 35.197 | 0.067 (520 m) |
| Seed 42 | 1.547 ok | 7.429 ok | 16.768 ok | 33.758 ok | 0.204 ok (620 m) |
| Seed 101 | 1.691 ok | 8.334 ok | 19.956 ok | 41.037 ok | 0.238 FAIL (600 m) |
| Seed 202 | 1.394 ok | 6.577 ok | 14.619 ok | 30.263 ok | 0.097 ok (880 m) |

Overall: FAIL on D5 only. base_2a for comparison: all Seeds pass, D5 0.202 / 0.211 / 0.135.

The files are `Tools/data/relief_out/f3_m2_try2/numbers_f3_gate.json` and `numbers_f3diag_gate.json`. The base_2a files were read, not rewritten.

## Extra check: f3_m2_try2 vs base_2a heightfield, east of x = 2400 m

Decoded as h = v / 65535 × 1000 (heightfield.json hmax_m = 1000). The 16-bit step is 0.015 m. Columns with x > 2400 m (4 m cells).

| Seed | max abs diff east of 2400 m | cells over 0.5 m (of 400 400) | whole-Patch max diff (for context) |
|---|---|---|---|
| 42 | 0.214 m | 0 | 87.2 m |
| 101 | 0.229 m | 0 | 73.6 m |
| 202 | 0.229 m | 0 | 71.0 m |

The east side is unchanged to within quantisation. The change is on the west dip slope, as the form intends.

## Notes and gaps

- D7 generation runs exited with code 1. The cause is `grampians_check.sheet` at line 143 (`a1.hist` on None, `AttributeError`), which runs after the exports. All export files were written and the hashes were taken from them. validation_sheet.png was not written. The earlier f3_m2_d7 folder has no sheet either, so this predates this run. Not investigated further.
- D7 for the earlier folder f3_m2_d7 (hash 61720b...) differs from this run. It was made with an earlier code state. I did not check why, and it is not part of the gate.
- D4 diagnostic box band is a guess (flagged by the tool); its pass/fail is weak evidence.
- Seed 303 is held out: not reported, and not used.
- No code, no commits, no changes to other run folders.

Written by the data-gate agent, 2026-11-30.
