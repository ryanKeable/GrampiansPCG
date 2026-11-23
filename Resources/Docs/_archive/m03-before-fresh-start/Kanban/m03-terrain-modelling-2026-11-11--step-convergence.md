---
id: "m03-terrain-modelling-2026-11-11--step-convergence"
status: "ready-to-test"
priority: "medium"
assignee: null
epic: "m03-terrain-modelling-2026-11-11"
dueDate: null
created: "2026-11-19T00:00:00.000Z"
modified: "2026-11-19T00:00:00.000Z"
completedAt: null
labels: ["m03", "wayfinder:task"]
order: "b10c"
---
# Step size by convergence

Source: step 2 of `Resources/Docs/Explainers/m03-sim-diagnosis.md`; plan `Resources/Docs/Explainers/m03-sim-fixes-plan.md`. Author approved the plan 2026-11-19 (grilling round 1, all recommended answers).

Blocked by: [nonlinear-creep](m03-terrain-modelling-2026-11-11--nonlinear-creep.md), [texture-statistic](m03-terrain-modelling-2026-11-11--texture-statistic.md).

The result changes with step size (200 steps of 50,000 years gave 257 m relief, 20 steps of 500,000 gave 384 m). Run `best_so_far_recipe.json` over the same 10 Myr at 20, 50, 100 and 200 steps; keep the coarsest step count whose tuning statistics all sit within half the tuning tolerance of the 200-step run; if 100 and 200 still differ by more, also run 400. The step length is then fixed and `loopCount` stays a dial. Re-check once on the final tuned recipe.

Owns: `Tools/calibrate/converge.py` (new), this card.

## Test & pass requirements

1. **Table.** Check: every tuning statistic at each step count against the finest run. Expected: present.
2. **Choice stated.** Check: the chosen step length and why. Expected: present, or "not converged by 400" reported.
3. **Re-check.** Check: one run at half the chosen step on the final tuned recipe. Expected: within half the tolerance.

## Build notes

`Tools/calibrate/converge.py` (self-check built in: `--selfcheck`; a row against itself gives 0 and passes, texture ratio 2 gives exactly 1.0 and fails). Runs `best_so_far_recipe.json` at the recipe's total (20 x 500,000 = 10 Myr) with 20/50/100/200 steps in parallel, adds 400 if 100 vs 200 fail. Uses tune.py's `evaluate`, tolerances and texture; reads only tuning.json. Outputs in `Tools/data/sim_out/converge/n*`.

Result: **NOT CONVERGED by 400 steps.** Gap / tolerance (pass <= 0.5), 100 vs 200 failed (9 of 13 rows), so 400 was run and became the reference:

| row | 20 | 50 | 100 | 200 |
|---|---|---|---|---|
| height p5 | 3.02 | 3.90 | 3.65 | 4.89 |
| height p25 | 1.30 | 1.27 | 0.73 | 1.96 |
| height p50 | 0.28 ok | 0.50 ok | 0.11 ok | 1.29 |
| height p75 | 5.17 | 2.16 | 0.80 | 0.99 |
| height p95 | 4.92 | 2.89 | 1.33 | 0.60 |
| relief p95-p5 | 5.40 | 3.31 | 1.63 | 0.34 ok |
| slope median | 2.92 | 0.61 | 0.33 ok | 0.19 ok |
| slope p10 | 2.54 | 2.18 | 1.23 | 1.10 |
| slope p90 | 3.64 | 3.02 | 1.85 | 0.70 |
| slope p99 | 2.47 | 2.64 | 2.19 | 1.39 |
| hypsometric integral | 3.57 | 3.77 | 3.77 | 2.88 |
| texture 200-1000 m | 2.06 | 0.99 | 1.09 | 0.26 ok |
| texture 50-200 m | 7.54 | 4.60 | 1.90 | 1.85 |

Versus 200 as reference (first table): 100 passed only height p75, slope p10, texture 50-200 m.

Why not converged: relief, p75/p95 and slope p90 shrink toward the finest run, but height p5/p25, hypsometric integral and texture 50-200 m are not decreasing from 200 to 400 (hypsometric integral gap 2.9 to 3.8 tolerances at every n), so the result has not settled. Possible causes (unverified, not investigated): the step-size effect is not a plain truncation error, or heights relative to the field minimum amplify low-end changes. Needs the author's call (try 800, loosen the rule, or look at the sim).

Wall times (4 parallel for 20-200, then 400 alone, includes startup): 20 steps 57 s, 50 78 s, 100 93 s, 200 121 s, 400 143 s. Whole script about 4.5 min.

Requirement 3 (re-check on the final tuned recipe) is pending until re-tuning ends. Requirements 1 and 2 are met as written (table present, "not converged by 400" stated). Not verified: a second seed, or whether the verdict is stable run to run.

## Frozen 2026-11-19

Reference only; not to be tested to `verified`. The Landlab sim is frozen by the M03 reshape grill (author, 2026-11-19; decisions in the M03 card). The geometric Python tool gets its own cards.
