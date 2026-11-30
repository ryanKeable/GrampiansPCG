# Review: form_bands.py (D4, D5) — 2026-11-30

**Summary.** D4 (scale bands) PASS: it filters the whole grid before cutting the box, cuts the right rows, and the band logic works with and without `--compare`. D5 (regularity) FAIL: the code matches the words of §2 and does flag a clean, box-filling comb, but it cannot see the comb the Seeds actually have in the SE. Two causes: the straight-line detrend leaves the long slope wave, so the autocorrelation stays positive past the first spur repeat and the "first peak after the zero crossing" rule finds nothing; and the real comb is ~320-360 m spaced and fills only the south ~1500 m of the 2500 m box. With a 240 m high-pass detrend and a box over the comb, D5 fails Seeds 42 and 303 (0.25) against C3 (0.00). Reviewer: fresh opus, file read-only, no edits to the script.

## D4 — PASS

| Check | Evidence |
|---|---|
| Whole grid filtered before the cut | `d4_values`: `cut(z - gaussian_filter(z, s), box)` |
| Box to rows | marked grid: box (0,3980,20,4000) returns the NW cell, (3980,0,4000,20) the SE cell; SE box (2500 0 4000 2500) is 125 rows x 75 cols |
| Band, no compare | ±30 % of C3, flagged as a guess (SE box: s=1 band 0.593-1.102; 42 1.408 FAIL, 303 1.697 FAIL) |
| Band, `--compare` (first run ever) | `--compare C5:2500,0,4000,2500 C2:2500,0,4000,2500` ran, `band_is_guess` false, band = min/max of C3 and the compare boxes (s=1 0.773-1.756), exit 0 |
| Exit codes | fail 1, pass 0, bad args 2 |

Minor: edge mode `reflect` at the Patch edge (the SE box touches the south and east edges) applies to C3 and Seeds alike, so it is fair. §2 says the script writes `numbers.json`; it writes `form_bands_<name>.json`.

## D5 — FAIL

Command: `python -m relief.tests.form_bands data/relief_out/base_1130 --name se --box 2500 0 4000 2500 --bearing 0 --seeds 42 101 202 303` gives peak 0.000 for C3 and all four Seeds (exit 1, from D4 only).

What is right: bearing 0 = north, 90 = east (a synthetic grid of E-W ridges 400 m apart gives 0.90 at 400 m on bearing 0 and 0.01 on bearing 90). Lag range n/2 = 1250 m covers the spacing. Averaging the per-line autocorrelations (not the lines) is fine. The tests pass (2 of 2).

Synthetic combs (40 m ridges added to C3 or to a ramp, SE box, bearing 0):

| Case | Current D5 | High-pass detrend (σ 12 cells = 240 m) |
|---|---|---|
| C3 alone | 0.00 | 0.11 @ 980 m |
| ramp + 700 m comb + noise | 0.72 @ 680 m (flagged) | 0.72 @ 700 m |
| C3 + 300 m comb | 0.24 @ 900 m (wrong lag) | 0.49 @ 300 m |
| C3 + 600 m comb | 0.19 @ 1180 m (barely fails) | 0.35 @ 600 m |
| C3 + 800 m comb | 0.25 @ 780 m | 0.45 @ 780 m |

So D5 sees a strong, box-filling comb, but weakly and at the wrong lag when C3's long wave is underneath.

Real Seeds: the autocorrelation of N-S lines for 42 is 0.54, 0.27, **0.23**, 0.07 at 100, 200, **300**, 400 m and first goes negative at 440 m. The 300 m spur repeat is a shoulder on the long-wave decay, never a peak after the zero crossing, so it is reported as 0. The by-eye comb (`Resources/Docs/Visuals/m03-se/e1_try2/se_hillshade_plain.jpg`) is 3-4 spurs ~300 m apart in the south half, not 600-900 m.

D5 peak by detrend and box (bearing 0):

| Box | Detrend | C3 | 42 | 101 | 202 | 303 |
|---|---|---|---|---|---|---|
| 2500 0 4000 2500 | linear (current) | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| 2500 0 4000 2500 | high-pass 240 m | 0.11 | 0.08 | 0.09 | 0.11 | 0.19 |
| 3000 0 4000 1500 | linear (current) | 0.00 | 0.12 | 0.00 | 0.00 | 0.06 |
| 3000 0 4000 1500 | high-pass 240 m | 0.00 | **0.25 @ 360 m FAIL** | 0.01 | 0.00 | **0.25 @ 320 m FAIL** |
| 3000 0 4000 1500 | high-pass 120 m | 0.00 | 0.29 | 0.02 | 0.10 | 0.36 |

The detrend alone does not catch the comb in the full SE box (it is diluted); the box alone does not either. Both together catch 42 and 303 and pass C3, 101 and 202. That matches the by-eye read for 42; 303 was not in the picture. I also tried 1500 m sliding windows: they were weaker (42 0.16), so I am not recommending them.

## Minimum fixes

1. In `d5_peak`, replace the per-line `polyfit` linear detrend with `l = l - ndimage.gaussian_filter1d(l, 12, mode="reflect")` (σ = 12 cells, the largest D4 scale), then remove the mean. The result is still the §2 measure: the peak of the autocorrelation of the detrended profile. White noise gives 0.01. Not checked: whether the two existing tests still pass after this change (the 200 m stripes should be unaffected).
2. The D5 box must cover the repeating ground. For the SE comb use about 3000 0 4000 1500, not the whole form box. Note this in VALIDATION §2 or in the form's card.
3. If `--bearing` is missing, D5 is skipped and the run still exits 0 (checked: exit 0 with D4 only). Make `--bearing` required, or fail the run.
4. Minor: name the output `numbers.json`, as §2 says, or change §2.

## Re-check after the builder's fix round (2026-11-30)

**Result: all five checks pass.** I reran everything myself instead of trusting the builder's numbers. The script output went to scratch files; I did not write to the run folder.

| Item | Result | Evidence |
|---|---|---|
| Fix 1: 240 m high-pass detrend | PASS | `d5_peak` now uses `gaussian_filter1d(l, 12)`, then removes the mean. `pytest relief/tests/test_form_bands.py`: 4 passed |
| Fix 2: CLI on box 3000 0 4000 1500, bearing 0 | PASS | D5: C3 0.000; 42 0.261 @ 360 m FAIL; 101 0.005; 202 0.002; 303 0.252 @ 320 m FAIL. D4 fails 42 and 303 at σ 1, 3 and 6. Exit 1. All match the builder's report |
| Fix 3: missing `--bearing` | PASS | Without `--bearing`: OVERALL FAIL, exit 1. With `--no-d5`: PASS, exit 0, and the JSON records `d5: "skipped (--no-d5)"` |
| Fix 4: `numbers.json` merge | PASS | Ran `--name se_comb` and then `--name whole` into one scratch file. Both keys survived with their own boxes. Rerunning `se_comb` kept both keys |
| Default output path | PASS by reading the code | It is `RUN/numbers.json`. I did not run it, because that would write into the run folder |

Small leftover, not a fail: if you pass both `--no-d5` and `--bearing`, D5 still runs and counts. That is harmless.
