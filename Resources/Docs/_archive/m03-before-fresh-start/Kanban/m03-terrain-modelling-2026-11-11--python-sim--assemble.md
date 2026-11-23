---
id: "m03-terrain-modelling-2026-11-11--python-sim--assemble"
status: "ready-to-test"
priority: "medium"
assignee: null
epic: "m03-terrain-modelling-2026-11-11--python-sim"
dueDate: null
created: "2026-11-18T00:00:00.000Z"
modified: "2026-11-18T00:00:00.000Z"
completedAt: null
labels: ["m03", "wayfinder:task"]
order: "d1"
---
# Assemble: sim.py, run.py and timing

Wave 2. Blocked by: recipe, stack, loop, finish, outputs (all five at `ready-to-test` and passing their tests). Parent: [python-sim](m03-terrain-modelling-2026-11-11--python-sim.md); read its section "Split into sub-cards" first (module contract, known pitfalls).

Replace the first-draft monolith `Tools/sim/sim.py` with a thin `run_recipe(path, out_dir, log)` that calls the five modules in order (see the contract in the parent card), keep `run.py` working (exit 0, or 2 with no output dir for a refused recipe), then choose the placeholder `loopCount` and `timeStep` by timing. No duplicate of module code stays in `sim.py`. Never read `tuning.json`, `check.json` or window B: no tuning here.

Owns: `Tools/sim/sim.py`, `Tools/sim/run.py`, `Tools/sim/recipes/timing.json`, `Tools/sim/recipes/seed*.json` (only `loopCount` and `timeStep`), `Tools/data/sim_out/**`
May read, not edit: every other file in `Tools/sim/`

## Test & pass requirements

1. **Thin.** Check: `sim.py` imports and calls the modules; no function body duplicated from them. Expected: under about 60 lines.
2. **Order and Seed.** Check: one `default_rng(seed)`, passed to `resolve` then `build_state`; nothing else random. Expected: yes (read the code).
3. **Refuses first.** Check: `run.py recipes/bad.json`. Expected: exit 2, message, and no out dir created.
4. **One end-to-end run.** Check: `run.py recipes/seed42.json`. Expected: exit 0 and the five output files.
5. **Timing table.** Check: seconds for at least 3 (loopCount, timeStep) pairs, with a one-line note on whether any ridge texture shows in `hillshade.png` (a check, not a look-and-feel judgement). Expected: table in Build notes; the chosen pair is marked placeholder.
6. **No DEM tuning.** Check: grep `tuning.json`, `check.json`, `windows_candidates` in `Tools/sim/`. Expected: no hits.

Run with: `Tools/.venv/Scripts/python.exe Tools/sim/run.py <recipe>`

## Build notes

Built by the assemble agent (sonnet). `sim.py` is now 39 lines: `run_recipe(path, out_dir, log)` = `recipe.load/validate`, one `default_rng(seed)`, `resolve`, `stack.build_state`, `loop.run_loop`, `finish.finish`, `outputs.write_outputs`. It re-exports `RecipeError` so `run.py` is unchanged (not edited). The report gets grid_cells, cropped_cells, cell_size_m, nan_cells, granite_cells, run_seconds, resolved_dials added; the assert on nan and negative-area cells stays.

| # | Check and real output |
|---|---|
| 1 Thin | `sim.py` 39 lines; imports and calls the five modules, no module code copied. Pass. |
| 2 Order and Seed | One `np.random.default_rng(recipe["seed"])`, passed to `resolve` then `build_state`; no other random call in `sim.py`. Pass (read the code). |
| 3 Refuses first | `run.py recipes/bad.json --out Tools/data/sim_out/bad_check`: `RECIPE REFUSED: ... bearing/value: 450 is greater than or equal to the maximum of 360`, `EXIT=2`, `bad_check` not created. Pass. |
| 4 End to end | `run.py recipes/seed42.json --out Tools/data/sim_out/seed42`: `ok ... grid [500, 500] -> [400, 400], steps 20, 211.4 s`, EXIT=0, files: heightfield.tif, hillshade.png, recipe.json, run_report.json, stats.json. Pass. |
| 5 Timing | table below. Pass (3 pairs, plus the seed42 run). |
| 6 No DEM tuning | `rg "tuning.json|check.json|windows_candidates" Tools/sim`: no hits. Pass. |

### Timing (Seed 42, `timing.json`, 500x500 grid; run_seconds as printed by run.py)

| loopCount | timeStep (yr) | run seconds | per step |
|---|---|---|---|
| 10 | 100000 | 121.9 | |
| 40 | 100000 | 399.0 | slope 9.24 s per step, fixed part about 29.5 s |
| 10 | 300000 | 125.5 | time step size barely changes cost |
| 20 | 100000 | 211.4 (seed42 run) | linear fit predicted 214 |

Extrapolated linearly (not run): 200 steps = about 1880 s (31 min). The 40-step run took 410 s wall, over the 5 minute target.

**Chosen placeholder pair: loopCount 20, timeStep 100000** (placeholder, 2 Myr model time, about 3.5 min per run; set in seed42, seed1337, seed2026 and timing.json). Seed files had 200; only those two values changed.

**Ridge texture check (hillshade.png of the 40 x 100000 run, 400px grayscale copy): none visible.** It reads as blotchy noise with no parallel ridge lines. `stats.json` ridge peak is identical (1788.9 m, bearing 26.6) in all three timing runs, so it is probably the FFT's lowest-frequency bin and not a real ridge. Relief drops with more steps (263 m at 10 steps, 218 m at 40): the start noise is being smoothed away faster than uplift builds stripes. Not tuned (no DEM tuning allowed); the orchestrator and author decide what to do about the dials.

### Findings and gaps
- **Per-step cost is about 9.2 s, not the loop card's 2.3 s.** The loop card measured a hand-built state; the real stack state is about 4x slower (pit count after setup is the likely cause, unverified). Under the 10 s alarm, but close.
- No module bug found. `run.py` and the recipe fixtures were not changed apart from the two values.
- `Tools/data/sim_out/` now also holds timing_10x100000, timing_40x100000, timing_10x300000 (and the earlier `_timing`); delete if not wanted.
- Unverified: determinism of two full runs (not run); seeds 1337 and 2026 (left to the orchestrator).
