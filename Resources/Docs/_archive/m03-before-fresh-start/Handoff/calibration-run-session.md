# Handoff: run the calibration loop (card calibration-run)

You are a fresh session in D:\Unreal\Projects\PGenAusLandscape. Read CLAUDE.md first (project and user), then ~/.claude/ORCHESTRATION.md, ~/.claude/PROTOTYPE-PROCESS.md if you build anything prototype-like.

## Goal (author, 2026-11-18)
Run the offline Landlab simulation again, calibrate it against the real DEM, and repeat until it meets the matching rules in the `calibration-method` card. Card to implement: `Resources/Docs/Kanban/m03-terrain-modelling-2026-11-11--calibration-run.md`. Read in full before starting: that card, `--calibration-method.md`, `--calibration-windows.md`, `--python-sim.md` (its Build notes have the placeholder table and verdict), `Resources/Docs/Plan.md`, `Resources/Docs/Explainers/m03-calibration-loop.md`, `Resources/Docs/Research/m03-terrain-modelling-2026-11-11--terrain-rules.md`, `Resources/Schemas/terrain/README.md`.

## Author decisions for this run (already answered; do not re-ask)
- **Autonomous with a round log.** This overrides the card's "author approves each round" for this run only. Loop on your own, write one log entry per round (dials changed and why, tuning comparison table real vs sim vs gap, pictures), stop at the stop rule or the round cap (propose 12; stop and report if hit).
- **Stop rule:** tune until each C3 tuning statistic is inside tolerance, then score ONCE on the check set (2 of 3 of ridge spacing, drainage density, share over 45 degrees inside the A/C2/C4/C5/C6 min-max band passes). Proposed tolerance: +/-15% of C3's value for scalar stats (height p5/p25/p50/p75/p95, relief p95-p5, slope median and p10/p50/p90/p99), +/-0.05 on hypsometric integral. Height min/max and relief max-min are reported but not gated (noisy). If a check fails, rules/dials may change and tuning reruns, logged; count how many times the check set was scored.
- **Tuning window is C3** (valley floor plus cliffs). Tuning input is ONLY `Tools/data/tuning.json`. The tuning code must take no path to `check.json` or the other windows; a separate scoring script reads `check.json` and runs only after a tuned recipe is saved. Window B = C5. Window A is now in the check band.
- **Starting squeeze bearing: 90** (FFT 90, gradient tensor 88 on C3) with a range 80 to 100 so the Seed can vary it. Bearing is an input, not a tuned score. Dip direction = bearing + 180. Note the schema note's 153.4/333.4 vs the dial definition (ridges at right angles to bearing) is unresolved; ask the author if it changes results.
- One Seed (42) for tuning; Seed-to-Seed spread is not measured.

## Current state
- Sim: `Tools/sim/` (recipe.py, stack.py, loop.py, finish.py, outputs.py, compare.py, run.py; tests in `Tools/sim/tests/`). Run: `Tools/.venv/Scripts/python.exe Tools/sim/run.py <recipe.json> [--out DIR]`. Recipes in `Tools/sim/recipes/`. Outputs in `Tools/data/sim_out/` (git-ignored). Compare: `compare.py Tools/data/window_c3_stats.json <run>/stats.json`.
- Placeholder run (20 steps x 100,000 yr, ~3.5-4.5 min) vs C3: relief p95-p5 139 vs 382 m; heights -80..164 vs 304..913 m (the sim has NO base height); median slope 28% vs 18%; hypsometric integral 0.46 vs 0.22; share over 45 deg 0.01% vs 1.08%. Hypothesis verdict in python-sim card: not confirmed at 2 and 20 Myr, weak at 60 Myr (uplift 1200 m, timeStep 3e6) with ridge structure; run length decided the answer. Dials are listed in the python-sim Build notes table, all "placeholder, not calibrated".
- Known gaps: scree and outwash apron validated but not applied; the finish slope cap leaves many over-cap pairs on rough ground; cost ~9 s per step at 500x500; foldWavelength has no schema default; cross-machine determinism unverified.
- Run script helpers in the previous session's scratchpad are gone; re-write what you need under Tools/ (hillshade/compare pictures, ridge checks).

## Gaps you must raise with the author BEFORE round 1 (ask, do not guess)
1. The sim has no base elevation, so height stats cannot match C3 (304-913 m) by tuning the current dials. Options: add a `baseElevation` dial (schema change, needs the schemas-extend path and a cited source), or compare heights relative to the minimum. Ask which.
2. Which dials are allowed to be tuned (the tuning set cannot separate rainfall from K; terrain-rules flags this). Propose: kBase, kCap, upliftRate, diffusivity, loopCount x timeStep, noiseAmplitude, layerThickness, intensity, criticalSlope; hold rainfall (sourced 860 mm), bearing, exponents m=0.5 n=1.

## Rules
- Orchestrate per ORCHESTRATION.md: disjoint `Owns:` lists, haiku mechanical / sonnet scoped builds, narrow tests, orchestrator-only runs of the editor-free loop. No Unreal MCP work is involved (the unreal server is not connected; do not touch .uasset/.umap).
- Never tune against `check.json` or look at its numbers before the scoring run. Never set a card to `verified` unless the author asks; set `ready-to-test` after writing Build notes.
- Whether the result looks like the Grampians is the author's call; give pictures (real C3 vs sim hillshade, same light/exaggeration/scale) and the table, not a verdict on looks. Use `Resources/Docs/Kanban` conventions, sub-task cards `<parent-id>--<task>.md`.
- Every dial range/default you set must cite the calibration report (Scope.md real-data rule); mark unsourced values `unverified`.
- Write all docs for the author: start with a ~10 line plain-language summary and a picture where visual rules apply (Resources/Docs/VISUAL-EXPLANATIONS.md; save pictures in Explainers/Visuals, render SVGs with .claude/scripts/render-svg.ps1).
- No git commits unless the author asks. If the working tree has changes you did not make, ask before touching them. Real Seed use only: terrain randomness comes from the Seed.

## Deliverables
Calibration report (Resources/Docs/Research/), per-round log, final recipe(s) and a saved tuned recipe, scoring script + one check score with the count of scorings, updated python-sim/calibration-run Build notes, autopsy. End with the check you ran and its output; mark unverified items.
