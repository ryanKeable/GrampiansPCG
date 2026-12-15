# M03 review: west lowland, L1 try 3 (Seed 42), 2026-11-27

Fresh-context reviewer (opus). Inputs: `git diff HEAD -- Tools/relief/macro.py`, the six fixed criteria, raw outputs in `Tools/data/relief_out/l1_try3/`, `baseline_d1/`, `l1_west_lowland/`. I tried to disprove the pass.

## Summary

**Verdict: PASS WITH CONDITIONS.** All six numeric criteria pass on the Seed 42 export. The try 1 faults are fixed: middle third now −7 m (was +7), the south-west pock-marks are gone, and 6a cliff cover is back to pass. But the change does more than add a west lowland:
- **It re-shapes the main dip slope.** The `k == 0` width cap binds on 97 % of main dip-slope cells and, with the lowland switched off, still lowers the west by 17 m on average (up to 67 m). Together with the eased drop, which is steepest at the crest, the north crest side goes from ~18° to ~26° over 200-800 m west (C3 20°). That is a second landform (the dip slope), and the author has not signed it off.
- **The north foot ends in a break.** The north slope drops from 20° to 2° within 200 m, about 1.0 km west of the crest; C3 tapers out to 1.3 km. The fitted reach is not achieved: 1.00 / 1.30 / 1.32 km vs C3 1.30 / 1.10 / 0.96 (north too short, south too long).
- **Held-out Seed 303 north is out of range (−28 m), and Seed 42 north is out by 1.7 m macro-only (−21.7).** The export passes (−17.9), so the margin is thin.

Conditions: (1) the author signs off the crest-side profile change, shown in the sections picture below; (2) the card records the cap as a dip-slope change too; (3) the north break and the reach mismatch are noted as known faults for a later run.

## Criteria

| # | Criterion | Result | Evidence |
|---|---|---|---|
| 1 | W−E per third in 0 to −20 m (export) | **PASS** | −17.9 / −7.3 / −12.7 (C3 −0.5 / −18.3 / −10.6). Macro-only: −21.7 / −10.8 / −16.8 (north 1.7 m out) |
| 2 | Crest per third within 10 m of baseline_d1 | **PASS** | Export: 773.0 → 781.2 (+8.2), 665.8 → 660.3 (−5.5), 499.8 → 495.9 (−3.9). Macro-only at 10 m: −5.6 / −8.3 / −2.1 |
| 3 | Deep basins (> 6 m) not above baseline | **PASS** | Export 35 → 9 (max 28.8 → 24.1). Macro 16 → 5 (max 20.0 → 20.0). West pits > 2 m: 51 → 12 |
| 4 | Only this landform; no guardrail broken | **PASS WITH CONDITIONS** | No pins, noise or new Seed stream in the diff; `quilt.py` untouched. Macro east of the crest: max \|Δ\| 3.4 m, 0.2 % of cells > 1 m. But the cap changes the main dip slope (finding 1) |
| 5 | Part A all pass; Part B / audit changes credited | **PASS** | Part A 12/12 both. Changes credited below |
| 6 | Held-out 101 / 202 / 303 macro-only | **2 of 3 in range** | 101 −19.1 / −17.1 / −12.8; 202 −19.2 / −15.3 / −13.5; **303 −28.0** / −18.8 / −12.6. Deep basins macro 8→2, 11→2, 7→1 |

**Part B and audit changes, export baseline → try 3, credited by the macro-only change (HEAD → try 3):**

| Row | Export | Macro-only | Cause |
|---|---|---|---|
| B hypsometric integral | 0.285 FAIL → 0.259 pass | 0.284 → 0.260 | L1 |
| B asymmetry | 1.76 → 1.40 | 1.67 → 1.28 | L1 (steeper west) |
| B with-dip slope / area | 6.0° / 38 % → 7.7° / 44 % | 6.0 / 38 → 7.4 / 48 | L1 |
| B floor p5 | 335 → 327 m | 335 → 327 | L1 |
| B strike (FAIL both) | −11.6 → −8.6 | −1.2 → −4.0 | Quilt; L1 makes the macro worse by 2.8° |
| B crest median | 635 → 657 | 665 → 654 | Quilt / crest picker (opposite signs) |
| A local relief, gentle slope, tilt contrast | 325 → 304; 7.8 → 8.0; 8.6 → 9.5 | 321 → 305; 5.6 → 7.2; 3.4 → 5.7 | L1, all still pass |
| A band spacing, drainage, stream bearing, headwater | changed | flat | Quilt |
| Audit 1 scarp MAE | 4.09 → 2.58 | 3.15 → 3.14 | Quilt |
| Audit 3 rib ratio (info) | 3.1 → 21.2 | 14.1 → 13.9 | Quilt |
| Audit 5b bow (FAIL both) | −7.4 → −23.5 | +17.0 → −4.5 | **L1** (worse by ~20 m) |
| Audit 6a cliff cover | 3.33 → 3.33 pass | 1.51 → 1.31 | No change (try 1's fail is gone) |
| Audit 6b rim continuity | 0.53 → 0.66 | 0.14 → 0.20 | Partly L1 |
| Audit 7b prominence (FAIL both) | 31.4 → 29.2 | 16.9 → 16.9 | Quilt |

## Top findings

| # | Sev | Finding | Evidence | Fix |
|---|---|---|---|---|
| 1 | High (sign-off) | The `k == 0` width cap is a dip-slope change, not part of the lowland. It applies with the lowland off | Uncapped main dip-slope width: median 1416 m (p5 1116); 97 % of cells capped. Lowland off, cap only: west mean −16.9 m, min −67 m | Author signs off the new crest side, or the cap applies only when the lowland is on and is named on the card |
| 2 | Med | The eased drop `1 − (1 − t)^1.3` is steepest at the crest, so the crest side steepens | Slope 200-800 m west, export: N 17.8 → 26.6° (C3 20.1), M 8.6 → 15.9° (C3 13.2), S 5.3 → 6.3° (C3 11.2). 0-200 m N 13.4 → 23.9° (C3 23.6) | Ease with a profile that is flat at the crest, or accept: the north near-crest now matches C3 |
| 3 | Med | North foot break and reach mismatch | North, 100 m bands from 800 m west: 20.1, 9.7, 1.6, −1.6°; C3 18.5, 7.0, 15.5, 12.6, 9.4. Reach N / M / S 1.00 / 1.30 / 1.32 km vs C3 1.30 / 1.10 / 0.96 | A later run: reach per third from the crest-to-edge layout, not one 1100 m width |
| 4 | Low | 5b bow is ~20 m worse because of L1 | Macro-only +17.0 → −4.5 m | Note only; fails in both runs |
| 5 | Low | Seed 303 north is out of range (−28 m), and Seed 42 north is just outside macro-only | Criterion 6 | The −30 m offset sits at the edge; −25 m would centre the north, but check middle |
| 6 | Info | The south-west is a little low | Export SW strip p5 282 m = 20 m below the south east-lowest (C3 −10); median +9 (C3 +11) | None yet |

## Picture

![L1 try 3 sections](../Visuals/m03-review-l1t3-sections.png)

Median crest-aligned lines per third. Dashed line: 1100 m west of the crest. I checked the render (downsized JPEG). North: try 3 (green) follows C3 near the crest and ends sooner. In the builder's `l1_try3/contours_vs_c3.png` (checked downsized), the west side is smooth bands like C3's west, and the try 1 SW pock-mark field is gone. A few small closed rings remain near x 0.9 km, y 0.5-0.7 km. I see no terrace in the contours at 1.1 km; the north break in finding 3 shows in the measured slopes, not clearly in the picture.

## Commands and outputs

From `Tools/`, `.venv/Scripts/python.exe`. Scripts are in `scratchpad/reviewer_l1t3/b1-b6.py`.
- Repro `python -m relief.run review_l1t3 --seeds 42` → heightfield PNG and JSON **IDENTICAL** to `l1_try3`.
- `git show HEAD:Tools/relief/macro.py` = `scratchpad/macro_head.py` (diff empty).
- Narrow pytest: **1 failed, 9 passed**; the fail is `test_macro_never_reads_a_dem_and_is_smooth` at 0.0612. HEAD gives **0.0622** (pre-existing, confirmed); lowland off 0.0596.
- `git diff HEAD --stat -- Tools/relief/` lists only `macro.py` and `generator.py`; `quilt.py` is untouched.

## Unverified

- That the Skeleton dataclass and the `valley_floor` rename change no bytes. Checked by reading only: they add a return value and rename a key.
- Full exports for Seeds 101 / 202 / 303 (macro-only, as briefed).
- Whether the north break shows in Unreal at eye height.
- What causes the 5b bow shift inside the crest picker. Not traced.
