---
id: "m03-terrain-modelling-2026-11-11--python-sim--outputs"
status: "ready-to-test"
priority: "medium"
assignee: null
epic: "m03-terrain-modelling-2026-11-11--python-sim"
dueDate: null
created: "2026-11-18T00:00:00.000Z"
modified: "2026-11-18T00:00:00.000Z"
completedAt: null
labels: ["m03", "wayfinder:task"]
order: "c5"
---
# Outputs: files, stats and compare

Wave 1. Blocked by: none. Parent: [python-sim](m03-terrain-modelling-2026-11-11--python-sim.md); read its section "Split into sub-cards" first (module contract, known pitfalls).

Extract the writing half of `run_recipe` in the first draft `Tools/sim/sim.py` into `Tools/sim/outputs.py` as `write_outputs(out_dir, recipe, z, report, log) -> dict`, and review `Tools/sim/compare.py` (its docstring claims it compares arrays by their integral, but the code compares scalar leaves only; fix the docstring or the code). Reuse `measure` and `write_json` from `Tools/dem_stats.py`. Do not edit `sim.py`.

Owns: `Tools/sim/outputs.py`, `Tools/sim/compare.py`, `Tools/sim/tests/test_outputs.py`
May read, not edit: `Tools/sim/sim.py`, `Tools/dem_stats.py`, `Tools/data/window_a_stats.json`

## Test & pass requirements

1. **Files written.** Check: `write_outputs` on a synthetic 400x400 surface. Expected: `heightfield.tif` (float32, 400x400, reads back equal), `recipe.json` (equal to the input), `stats.json`, `run_report.json`, `hillshade.png`.
2. **Same shape as the DEM stats.** Check: `stats.json` has the keys `window`, `method`, `stats` and the same nested key names under `stats` as `Tools/data/window_a_stats.json` (array lengths may differ). Expected: key sets equal.
3. **Deterministic.** Check: writing twice gives byte-identical files. Expected: identical, or the difference reported.
4. **Compare runs.** Check: `compare.py window_a_stats.json <stats.json>` exits 0 and lists every scalar statistic as real, sim, gap.
5. **Docstring true.** Check: `compare.py` docstring matches what the code does.

Run with: `Tools/.venv/Scripts/python.exe Tools/sim/tests/test_outputs.py`

## Build notes

Built 2026-11-18 by the outputs sub-agent (haiku). Narrow test: `Tools/.venv/Scripts/python.exe Tools/sim/tests/test_outputs.py`, exit 0, output `ALL PASS`.

**What was made**
- `Tools/sim/outputs.py`: `write_outputs(out_dir, recipe, z, report, log=print) -> dict`. Writes `heightfield.tif` (float32, north-up origin from the shape and `consts.CELL`), `recipe.json`, `stats.json` (window/method/stats, built like the `sim.py` draft), `run_report.json` (the report as given), `hillshade.png`. Stats come from `dem_stats.measure`; `write_json`, `CHANNEL_AREA_M2` and `RIDGE_WAVELENGTH_RANGE_M` also from `dem_stats`. Returns the stats dict.
- `Tools/sim/compare.py`: docstring now says arrays (hypsometry bins, area_share) are not compared and the scalar `hypsometric_integral` stands for them. Code change beyond the docstring: a scalar present in only one file prints as `not in sim` / `not in real` instead of being dropped silently.
- `Tools/sim/tests/test_outputs.py`: plain asserts, one per requirement plus the one-sided compare case.
- `sim.py` not edited. It still writes its five files inline; switching it to `write_outputs` is the assemble card's job.

**Requirements (real output)**
1. Files written: PASS. `req 1 PASS: five files, heightfield float32 400x400 reads back equal, recipe equal, report equal`. The directory holds exactly the five names; the returned stats equal `stats.json`'s stats.
2. Same shape as DEM stats: PASS. `req 2 PASS: stats.json has window/method/stats; 30 nested stat keys equal` (key paths compared against `Tools/data/window_a_stats.json`, list contents not walked).
3. Deterministic: PASS. `req 3 PASS: two writes give byte-identical files` (all five files, `filecmp` shallow=False). Checked on this machine only.
4. Compare runs: PASS. Exit 0 and every scalar row printed as real | sim | gap (30 rows, e.g. `height_m.mean  783.1  623.6  -159.5`); no array rows, no "not in" rows.
5. Docstring true: PASS. Test checks the docstring says "not compared" and the output has `hypsometry.hypsometric_integral` but no `hypsometry.area_share`. Read against the code by hand as well.

**Design choices**
- `write_outputs` takes the cell size from `consts.CELL` (the signature has no cell argument). The synthetic test surface is 400x400 at that cell size.
- Imports need `Tools/sim` and `Tools/` on `sys.path`, as the contract says (sim.py and the test insert them).

**Unverified**
- Byte-identical PNG and GeoTIFF across machines or matplotlib/rasterio versions: not checked (this machine only).
- The synthetic surface is not the simulator's output; the real-run path through `sim.py` is untested here.

