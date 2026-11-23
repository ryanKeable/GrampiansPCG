---
id: "m03-terrain-modelling-2026-11-11--nonlinear-creep"
status: "ready-to-test"
priority: "medium"
assignee: null
epic: "m03-terrain-modelling-2026-11-11"
dueDate: null
created: "2026-11-19T00:00:00.000Z"
modified: "2026-11-19T00:00:00.000Z"
completedAt: null
labels: ["m03", "wayfinder:task"]
order: "b10a"
---
# Nonlinear creep instead of the finish slope cap

Source: step 1 of `Resources/Docs/Explainers/m03-sim-diagnosis.md`; plan `Resources/Docs/Explainers/m03-sim-fixes-plan.md`. Author approved the plan 2026-11-19 (grilling round 1, all recommended answers).

The finish step's slope cap (F1) turns the scarp into a wide striped ramp at 31 degrees. Remove it and use Landlab's `TaylorNonLinearDiffuser` for hillslope creep inside the loop (L3), with `diffusivity` as the linear rate and `criticalSlope` as the slope where creep runs away. Changes the behaviour built in [python-sim--finish](m03-terrain-modelling-2026-11-11--python-sim--finish.md) (F1) and [python-sim--loop](m03-terrain-modelling-2026-11-11--python-sim--loop.md) (L3).

Owns: `Tools/sim/finish.py`, `Tools/sim/loop.py`, `Tools/sim/tests/test_finish.py`, `Tools/sim/tests/test_loop.py`, the `criticalSlope` description text in `Resources/Schemas/terrain/finish.schema.json`, this card.

## Test & pass requirements

1. **Cap gone.** Check: `finish()` output equals the input cropped and flipped (test). Expected: equal.
2. **Nonlinear creep.** Check: `loop.py` uses `TaylorNonLinearDiffuser` with `diffusivity` and `criticalSlope`, stable at 500,000-year steps; the docstring lines it relies on are cited. Expected: present.
3. **Tests pass.** Check: `Tools/.venv/Scripts/python.exe -m pytest Tools/sim/tests -q`. Expected: all pass.
4. **Run time stated.** Check: one run of `Tools/calibrate/best_so_far_recipe.json`, wall time against 2.5 to 4 min before. Expected: stated; over 3 times slower is flagged.
5. **Schema still valid.** Check: the validator in `Resources/Schemas/terrain/README.md`. Expected: passes; no default or range changed.

## Build notes

Status left `in-progress`: requirement 4 (run time) failed.

Changed: `finish.py` (removed `_relax_slopes`, `count_over_cap`, the call; docstring updated), `loop.py` (`TaylorNonLinearDiffuser(linear_diffusivity=diffusivity, slope_crit=criticalSlope, dynamic_dt=True)`, cited lines in a comment), `tests/test_finish.py` (one crop-and-flip test), `tests/test_loop.py` (BASE has criticalSlope=0.8; check 8: creep changes the surface, max height not raised), `finish.schema.json` criticalSlope description only.

Checks:
- pytest is not installed in Tools/.venv ("No module named pytest"), so the suite was run as scripts: test_loop "all ok" (check 8 ok, max 15.907 -> 15.907; 3.24 s/step at 500x500 with 3 steps), test_finish "ok", test_stack ok, test_outputs "ALL PASS". test_recipe FAILS at check_3_resolve_modes (`d["layerThickness"] == 450.0 and d["loopCount"] == 200.0`); it reads recipe.py and the schema defaults, none of which this card touched. Cause not investigated.
- Schema validator: check-jsonschema is not installed, so it was not run (unverified). Only the one description string changed; JSON parse of finish.schema.json was not separately confirmed after the edit.
- Req 4 FAILED: run of Tools/calibrate/best_so_far_recipe.json with output Tools/data/sim_out/nonlinear_creep_check started about 10:32 local and was still running after more than 11 minutes (before: 2.5 to 4 min, so over 3x of 4 min); stopped on the coordinator's instruction. No stats.json, so max height and relief p95-p5 were not obtained. No NaN or error was seen.

Why it is slow: in `taylor_nonlinear_hillslope_flux.py` (Landlab 2.11), l.264-279 sets `dt_max = courant_factor * shortest_link**2 / (K * sum((max_slope/slope_crit)**(2i), i < nterms))`; l.304-306 uses `sub_dt = min(dt, dt_max)` and loops until dt is used up. With dt = 500,000 yr, a 10 m cell and the steepest link well above slope_crit, dt_max is small, so each loop step runs very many sub-steps, each with a full gradient and flux pass.

Options in the 2.11 source, not built: `courant_factor` (default 0.2, l.195) can be raised toward 0.5 for fewer sub-steps (stability limit not verified); `nterms` (l.192) below the default 2 is not possible, but with nterms=1 the term is linear (no slope runaway), so it only helps if creep is not wanted; keep `dynamic_dt=False` is unstable at this dt. Alternatively run creep with a smaller outer split (e.g. several short diffusion calls) gains nothing since the Courant limit is the same. Not tested.

### 2026-11-19 follow-up (orchestrator)

- The slowness came from one link: nonlinear creep sizes its small steps from the steepest link on the whole grid, and that link sat within 2 cells of the grid edge in 6,119 of 6,120 small steps (`Resources/Docs/Explainers/m03-creep-cost.md`).
- Tried and dropped: `courant_factor` 0.5 (unstable, crashed after 571 small steps), and an uplift ramp across the ring (still slow, and it changed the Patch: average height difference 58 m). The ramp was reverted.
- Author decision: keep nonlinear creep and move to 20 m cells. `consts.CELL` is 20.0. `NOISE_SIGMA_CELLS` is 5, so the start-noise smoothing stays 100 m.
- Req 4 now: the best recipe so far (creep rate 0.005) runs in 20.2 s at 20 m, against over 11 min at 10 m. That was a one-off override run, before the const changed.
- Req 3: all five test files pass as scripts (test_stack, test_loop, test_finish, test_outputs, test_recipe). pytest is still not installed, so the suite was not run under pytest. test_stack and test_finish now read CELL and PATCH instead of hard-coding 10 m. test_recipe's stale `loopCount == 200` is now 20, by the author's decision.
- Req 5 is still `unverified`: check-jsonschema is not installed.

## Frozen 2026-11-19

Reference only; not to be tested to `verified`. The Landlab sim is frozen by the M03 reshape grill (author, 2026-11-19; decisions in the M03 card). The geometric Python tool gets its own cards.
