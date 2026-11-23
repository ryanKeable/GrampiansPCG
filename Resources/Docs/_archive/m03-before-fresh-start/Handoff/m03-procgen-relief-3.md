# Handoff: M03 procgen relief, part 3 (option A base, edge inflow, process report)

Written 2026-11-20 by the session that ran part 2 (`m03-procgen-relief-2.md`). The author is awake and answering.

## Read first
- `Resources/Docs/Handoff/m03-procgen-relief-2.md` (constraints, held-out rule) and `m03-procgen-relief.md` (original brief).
- `Resources/Docs/Explainers/m03-base-options.md` (the three options; **the author chose A**).
- `Resources/Schemas/landforms/relief/c3-features.md` (ring survey, neighbour-influences picture, directional rows).
- Cards: `Resources/Docs/Kanban/m03-terrain-modelling-2026-11-11--procgen-relief*.md` (parent, `--generator`, `--erosion`, `--schema`, `--tune`).
- Memory: `feedback_look-before-verifying-terrain.md`, `feedback_no-fudge-dials.md`, `feedback_dont-drift-into-dial-loops.md`, `feedback_announce-long-runs.md`.

## Author decisions (2026-11-19/20)
- **Base: option A, rock-led.** One hard-layer ridge from `Tools/forces` with no thrust (`Dials(n_thrusts=0)`, crest at 1760 m east). It is swept along a fixed bending line: bearing 15 deg at the Patch's north edge to 5 deg at the south, rough values from the C3 ring. Its crest falls south (`crest_fall_m_per_km`). The flat floor is left to erosion. The throwaway sketch is `Tools/relief/survey_scratch/base_options.py` (`sketch("A", seed)`).
- **Keep rule for schema rows confirmed:** C3 passes, and generator Seed 42 or iteration 10 fails.
- **Add edge inflow now, in this build** ("it matters"). Water enters at the north and east edges during erosion. C3 numbers: `Tools/data/relief_out/c3_features/ring_numbers.json`, `water_entering_C3_km2_by_side`: N 10.29, E 13.0, S 0.46 km2 (D8 routing from the 10 m DEM; that DEM is the citation).
- **Stop after erosion.** No dial tuning.
- **Deliverable: a report, not just comparison pictures.** Pictures across the process, showing the evolution: ridge formation (the base steps), then the steps of erosion. Put it in `Resources/Docs/Explainers/`; the pictures go in `Resources/Docs/Visuals/`.

## Steps
1. **Ask the author first, in one AskUserQuestion,** about the details below. Part 2 did not settle them.
   - **Where the inflow enters along each edge.** Recommended: at the strike-valley foot east of the scarp on the north edge, which follows the rock, and spread along the east edge's lowest cells. C3's trunk enters its north edge at about 3100 E.
   - **How the inflow is applied.** Recommended: add the area to the drainage area of the entry cells in `stream_step` (`erosion.py`), and add matching water in `gully`.
   - **Which report stages they want pictured.** Proposed: base ramp, bend, crest fall, rounding, detail and warp; then erosion at 25/50/75/100 % and after gullies.
2. **Rebuild the base in `Tools/relief/generator.py` as A.**
   - Sweep along the bend, for example `u = x - x0 - bend(y)`.
   - **Make `hardness()` and `package()` follow the same bend.** They now look up rock by x only (`lookup(r.forces, x, ...)`), so a curved ridge would erode over a straight hard layer.
   - Each new dial is tagged [C3] or [PH].
   - Update the tests in `test_generator.py`, and `crest_cells`, which uses `crest_positions`.
   - The generator card goes back to in-progress, then to `ready-to-test`.
3. **Add the inflow to `Tools/relief/erosion.py`.** It is a new [C3] dial, cited to the ring numbers. The erosion card goes back to in-progress, then to `ready-to-test`.
4. **Run.**
   - Erode Seeds 42, 1337 and 2026 at 20 m. A full run takes about 18 s per Seed; announce runs over a minute.
   - Score with `schema.check`, the full table including the 12 directional rows.
   - Use `relief.batch` for the contact sheet (stacked sections). Its 40 m preview and cache are there for quick looks.
   - `erosion.run(..., frames=...)` already returns 25/50/75/100 % frames. Snapshots of the base steps need small hooks in `generator.base`/`generate`.
5. **Report.**
   - A plain summary of about 10 lines first.
   - The evolution pictures, in order.
   - The schema table across Seeds.
   - What changed, the checks run with their output, and what is `unverified`.
   - Look at every picture before presenting. Look and feel is the author's call.
6. **Update the cards** (generator, erosion, parent) with Build notes. Never set `verified`.

## Constraints (unchanged)
- **Held-out data:** never open `check.json` or windows A, C2, C4, C5 or C6. `rg -n "check.json|C2|C4|C5|C6|window_a" Tools/relief` must print nothing (it was clean at the end of part 2).
- **Code and git:** the Seed is the only terrain randomness. No GPL code. No commits. Leave other sessions' files alone.
- **Stopping:** stop after 2 failed fixes. After 3 iterations with no visible improvement, stop and recommend a new approach.
- **Images:** the image hook allows at most 15 image reads per session and only JPEGs under 60 KB. Use combined sheets.
- **Tools:** Python is `Tools/.venv/Scripts/python.exe`. Tests: `pytest -m fast` (about 20 s) for iterating, the full run (about 60 s) at the end. At the end of part 2: 28 passed, 1 xfailed.

## State at the end of part 2
- **`--schema`:** `ready-to-test`, with 12 directional rows in `schema.py` and `ranges.json`, and the separation table in `Tools/data/relief_out/schema/separation.md`.
- **New tools:** `Tools/relief/batch.py` (batch runner, contact sheet, 40 m preview, disk cache in `Tools/data/relief_out/cache/`). After changing `generator.py` or `erosion.py`, clear the cache: its key is the Recipe and Dials, not the code.
- **Generator and erosion:** unchanged so far (two copied ridges); both cards are `ready-to-test`.
