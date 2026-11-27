# M03 review: Phase 2 run L1, west lowland (Seed 42), 2026-11-27

Fresh-context reviewer (opus). Inputs: `git diff 8ceab94 -- Tools/relief/macro.py`, the L1 criteria in `m03-finish-and-import-2026-11-25.md` (row L1, "L1 formula"), raw outputs in `Tools/data/relief_out/`. I tried to disprove the pass.

## Summary

**Verdict: FAIL (criterion 1), with two more problems to fix before a re-run.** The west side now falls to low ground on both sides of the range, and the north fall looks like C3's. But:
- **C1 FAIL.** Middle third west-minus-east is **+6.9 m** (C3 −18; range 0 to −20). The formula only reaches the west base at the dip-slope foot, and in the middle third that foot is at or past the Patch edge (60 % of lines are still falling at the edge). A dial cannot fix this without breaking the other thirds.
- **C2 PASS.** Crest per third moved +3 / +6 / −3 m (export), −3 / −5 / −1 m (macro only).
- **C3 PASS on the count only (35 → 34).** Macro-only, the change raises deep basins 16 → 23. The two new ~35 m basins in the south-west come from this change: the gully cap now reads the lowered floor, so gullies cut ~39 m deeper there. The export count held only because the quilt re-rolled. They need fixing (not a creek).
- **C4 PASS WITH CONDITIONS.** No pins, no noise, quilt code untouched, no new Seed stream. But the quilt re-rolls its stamp choices across the whole Patch, so 25 % of east-side cells moved > 5 m. Any east-side audit change (7b now passing) is quilt noise, not L1.
- **C5 PASS on Part A (all 13 still pass).** Part B: hypsometric integral now passes, strike gets worse (still FAIL). Audit: 6a cliff cover now FAILS, and that is a real L1 effect (west slopes over 30° rise from 16.5 % to 25.3 %).

Recommended next step: **change the formula, keep the dial.** Bring the base in at a set distance west of the crest (C3: 1.0-1.3 km), not at the dip-slope foot. Cap gullies by the old floor, or by a share of the eased drop. Then re-run with −30 m and check Seeds 101 / 202 / 303 macro-only again.

## Findings

| # | Sev | What | Where | Evidence | Fix |
|---|---|---|---|---|---|
| 1 | High | Middle third misses C1 because of the formula's shape, not the dial | `macro.py:400-402` (drop eased by `(1-w/wd)^p`; full only at `w = wd`) | Seed 42 has only k ∈ {−2,−1,0}: the "k ≥ 1, full Dw" branch never applies in the Patch. Middle: crest is 1.32 km from the west edge, the base is reached at 1.28 km, and 60 % of lines bottom out on the edge cell. W−E: export +6.9, macro +1.8 | Ease the drop over a fixed width (fit to C3's 1.0-1.3 km reach), not `wd` |
| 2 | High | The gully cap on the lowered floor digs closed basins | `macro.py:403` → `_post` `above` (`macro.py:356-357`) | Macro-only deep basins (> 6 m): baseline 16, L1 23, L1 with the old-floor cap 5. At (588, 590) and (461, 450) m the cap change cuts 38.8 / 39.2 m deeper. The export SW quadrant shows a pock-marked field of closed contours (see `contours_vs_c3.png`) | Cap with the pre-L1 floor, or `GULLY_MAX_SHARE × (above − drop)`. Do not add a creek: the basins are gully pockets, not a missing outlet |
| 3 | Med | 6a cliff cover FAIL is a real L1 effect | west dip slope | Share of slope > 30°: west 16.5 → 25.3 % (export), 9.0 → 16.9 % (macro); east 10.6 → 10.7 %. North 200-800 m west of crest: 25.3° vs C3 20.1° | Mostly fixed by #2 (gully walls); re-check after |
| 4 | Med | Quilt cascade: any macro change re-rolls detail everywhere | `quilt.py:192-200` (SW→NE scan, `banned`, one rng stream) | Macro east of crest max \|Δ\| 1.66 m; export east p1/p99 ±26.8 m, 25 % of cells > 5 m. `east_hill_prom_m` 31 → 41 (7b pass), drainage density, strike shift are confounded | Attribute run-to-run changes with macro-only measures, or a fixed stamp log. Do not credit 7b to L1 |
| 5 | Low | South fall is longer and gentler than C3's | south third | Base reached at 1.36 km (C3 0.96 km). 200-800 m slope 6.8° vs C3 11.2°. Crest is 1.48 km from the edge vs C3 1.10 | Fixed-width ease (#1) also fixes this |
| 6 | Low | South-west is not too low on average, but it has holes | south third, x < 500 m | SW median 328 m = east lowest +25 m (C3 +11). p5 289 m = 14 m below east lowest (C3 p5 −10), and that is the #2 basins | #2 |
| 7 | Low | Gate B crest median jumps more than the skeleton crest | `gate.main_crest` vs `measures.crest` | B `main_crest_height_median_m` 635 → 656 (+21 m); skeleton crest +3 / +6 / −3 m | Info: C2 names the skeleton measure; the gate picker jumps lines |
| 8 | Info | −30 m is roughly theory, not overfit | dial | W−E ≈ offset + ~23 m (trough + creek) where the base is reached. Held-out macro-only −30: 101 = −18 / −17 / −13 (in range), 202 = −17 / −5 / −5 (in), 303 = **−26** / −18 / −12 (north out by 6 m) | Keep −30 m. Re-test after #1, because the reach change shifts every third |

## Criteria table (Seed 42 export, re-measured)

| Third | C3 W−E | baseline W−E | L1 W−E | crest base → L1 |
|---|---|---|---|---|
| north | −0.5 | +156.8 | −6.5 | 773.0 → 776.3 |
| middle | −18.3 | +117.4 | **+6.9** | 665.8 → 671.7 |
| south | −10.6 | +86.5 | −6.4 | 499.8 → 497.1 |

Audit rows that changed (baseline → L1): 1 scarp MAE 4.09 → 3.34 pass; 1b 0.24 → 0.31 pass; 3 rib ratio 3.12 → 4.25 (info); 5a −6.2 → −7.0 pass; **5b bow −7.3 → −22.4 FAIL (was FAIL)**; **6a 3.33 → 4.60 now FAIL**; 6b 0.53 → 0.61 pass; **7b 31.4 → 41.3 now pass (quilt, #4)**. Part B changed: hypsometric 0.285 FAIL → 0.280 pass; strike −11.6 → −16.2 (FAIL both); cliff band 120 → 80 m; asymmetry 1.76 → 1.53; main crest median 635 → 656. Part A: all pass both runs. Score total 1.643 → 1.506.

## Picture

![L1 sections vs baseline vs C3](../Visuals/m03-review-l1-sections.png)

Median crest-aligned lines per third; the window is −1200 to +1500 m. North: L1 (green) now follows C3's fall closely. Middle: L1 is still 20-40 m above C3 from −600 to −1200 m. South: L1 falls more gently than C3. I checked the render (downsized JPEG); the SW pock-marks are in the builder's `l1_west_lowland/contours_vs_c3.png`.

## Commands and outputs

All from `Tools/` with `.venv/Scripts/python.exe`. Scripts are in the reviewer_l1 scratch folder (a1-a5.py).
- Repro: `python -m relief.run review_l1_repro --seeds 42`, then `cmp` heightfield vs `l1_west_lowland` → **IDENTICAL**. `tool_check_r1` = `baseline_d1` bytes → same.
- `measures.skeleton(seed_grid)`: numbers in the table above (they match `run.json`).
- `generator._pits(z, 4.0, 6.0)`: export base 35 (max 28.8), L1 34 (max 36.3; 36.3 @ x588 y590, 34.9 @ x461 y450, both k = 0). Macro base 16 (max 20.0), macro L1 23 (max 23.8), macro L1 with the old-floor cap 5 (max 20.0).
- Macro east of crest (k < 0), L1 − baseline: max \|Δ\| 1.66 m, 0.06 % of cells > 1 m (x 1088-1328 m, the blur next to the crest).
- Held-out, macro-only at 10 m, W−E N/M/S: 42 no-offset 156 / 117 / 84; −10 → 12 / 21 / 10; −30 → −7 / 2 / −9; −40 → −17 / −8 / −18 (builder's fit reproduced). 101: −18 / −17 / −13; 202: −17 / −5 / −5; 303: −26 / −18 / −12.
- Distance to the west base (the first point within 10 m of the line's west minimum), median N/M/S: C3 1.30 / 1.10 / 0.96 km; L1 1.03 / 1.28 / 1.36 km.

## Unverified

- Why 5b bow moved −7 → −22: it may be the crest picker shifting or quilt noise. Not traced.
- That fix #2 removes the basins in the export (only checked macro-only, where the old-floor cap gives 5 basins).
- Full runs for Seeds 101 / 202 / 303 (macro-only skeleton only, as briefed).
- Whether the export's middle +6.9 vs macro +1.8 gap is all quilt detail. It is likely, given #4.
