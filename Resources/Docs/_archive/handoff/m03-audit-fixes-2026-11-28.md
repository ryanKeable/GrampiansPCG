# Ponytail audit fixes 1–6 (2026-11-28): design

**Summary.** The author picked "Fix 1-6" from the ponytail audit. Five are small fixes and new tests. Item 6 deletes the old terrain routes that the live run no longer reaches. Pass bar for all six:
- The Seed 42 heightfield PNG bytes stay the same: sha256 matches `a2_final`.
- The relief tests pass.
- A fresh reviewer checks the deletion.

Split: 1–5 are done in the main session (small, disjoint files). 6 goes to an opus subagent that owns the deletion; the test files from 4–5 are off limits to it.

| # | File | Change | Check |
|---|---|---|---|
| 1 | `Tools/unreal/place_heightfield.py` | Skip a provider whose scale is already 8, so a rerun leaves it alone. Fix the L28 comment. | Read the code (needs the MCP to run: `unverified`) |
| 2 | `Tools/unreal/make_heightfield.py` | Use `heightfield_{N}.png/.json`, so N=1001 no longer overwrites the 201 px spike files. | Grep for readers of the old names |
| 3 | `.claude/hooks/asset-snapshot.cjs` | Prune snapshots by age (7 days), not by count (KEEP=20), so the pre-session snapshot survives a busy session. | `node --check` |
| 4 | `Tools/relief/tests/test_decouple.py` (new) | `_structure` at cell 20 with two face settings gives equal `hills` and `dx`. | pytest |
| 5 | same file | sha256 pin of the Seed 42 heightfield PNG against `a2_final`. It holds on this machine only: skip it when the hash is from another platform. | pytest |
| 6 | old routes across `Tools/` | Delete modules and functions the live run, its measures and its tests never reach. | PNG sha256, pytest, reviewer |

## Item 6 rules
- **The live set** is everything reached from:
  - `relief.run` (default recipe, Seed 42), `relief.visual_audit`, `relief.measures`, `relief.contract`, `Tools/unreal/*`, and their tests;
  - anything a live doc (`ARCHITECTURE.md`, `.claude/`, non-archive `Resources/Docs`) names as a command the author runs today.
- From the audit, keep: generator's exports, `_rills`, `_breach`, `_flood`, `_area_mfd`, `DI`, `DJ`, plus `gen/common`, `gen/score`, `ridges/c3ref` and `landforms`.
- Delete the duplicate `GrampiansRecipe`. Drop a dependency from `requirements.txt` only when no kept file imports it.
- Old route test files go with their modules. Tests marked xfail for an old route go too.
- Git keeps history, so a deleted file can come back. Docs that point at a deleted file are not rewritten; they are history.
- Don't touch `GeminiReview/`, the m06 card, `Research/unreal-astra-mont-saint-michel-workflow.md`, or `Tools/gen/out/score_test.json` (another session's change).
- Nothing is committed.

## Results

### Items 1–5 (main session)
1. `place_heightfield.py`: a provider whose scale is already 8 is skipped, and the log says when the count is 0. The step 2 comment now matches the code: the script saves, copies and loads the level itself.
   - Check: `py_compile` OK. Not run in the editor, since the MCP is down: `unverified`.
   - Left alone: a rerun on the same level copy still adds a second `HeightfieldPatch` actor.
2. `make_heightfield.py` writes `heightfield_{N}.png/.json`.
   - Check: `py_compile` OK, and grep finds no reader of `heightfield_201` that a 1001 run would break.
   - The gitignored copy in `data/spike_heightfield/` is unchanged.
3. `asset-snapshot.cjs` deletes snapshots older than 7 days and never the one it just wrote. Check: `node --check` OK. In a temp project, a 30-day-old snapshot was pruned, and both a 1-hour-old one and the new one were kept.
4. and 5. `relief/tests/test_decouple.py`:
   - The decouple test is marked `fast`.
   - The PNG pin is skipped off Windows, or with a numpy other than 2.5.5.
   - Check: `2 passed in 19.62s`.
   - Fail check: changing `valley_frame_scarp_deg` moves both `dx` and `hills`, so the test catches a frame that follows the face.

### Item 6 (subagent)
Reach was found by running code: a profiler over one `relief.run` (Seed 42) and over `pytest relief`, plus a static import closure (including imports inside functions) from `run.py` and the kept tests. Nothing is committed; the deletions are staged by `git rm`.

| Deleted (89 tracked files, 7,163 lines) | Files |
|---|---|
| `sim/` (Landlab sim, its recipes and tests) | 20 |
| `calibrate/*.py` (the JSON results stay: a research doc cites them) | 6 |
| `relief/`: `legacy_generator`, `steps`, `forms`, `erosion`, `batch`, `tune`, `report`, `review`, `measure_round` | 9 |
| `relief/sketches/`, `relief/survey_scratch/` | 18 |
| `relief/tests/`: `test_legacy_generator` (7 xfails), `test_erosion` (1 xfail), `test_batch` | 3 |
| `gen/`: `faults`, `vision`, `stages`, `render`, `score_test`; `gen/out/*.py` scratch scripts | 24 |
| `erosion/`: `determinism`, `finalise`, `gate`, `plot`, `remeasure`; `forces/plot`; `ridges/`: `sweep`, `traced_erode`, `traced_run` | 9 |

- `generator.py` 792 to 342 lines: removed the duplicate `GrampiansRecipe` and the whole round-3 generator (`soft`, `margin`, `crop`, `grid`, `structure`, `lobes`, `joints`, `profile`, `benches`, `hardness`, `_hard*`, `_area`, `_transport`, `_slump`, `_thermal`, `erode`, `rock_texture`, `generate`, their constants, and the `forces`/`noise` imports). Kept: exports, `to201`, `nodes`, `_flood`, `_area_mfd`, `DI`, `DJ`, `MFD_P`, rills, breach, `hybrid_parts`, `hybrid`, `main`.
- `test_generator.py`: the round-3 `generate()` tests went; the grid and export round-trip tests now use `macro.GrampiansRecipe` and a synthetic face.
- `requirements.txt`: dropped `jsonschema` (only `sim/recipe.py` imported it; `check-jsonschema` still pulls it in).
- Net: 89 files, -7,163 lines; plus `git diff --stat` on the kept files: 3 files, +22, -503.

**Judgment calls (kept):**
- Measure modules stay whole (`schema`, `c3_features`, `tracers`, `grampians_check`, `gen/score`, `gen/common`, `landforms/*`, `dem_stats`, `visual_audit`, `quilt`), because ARCHITECTURE.md freezes the measures. Their unreached functions are not pruned.
- `ridges/{model,pictures,run,spacing_check,traced}` and `erosion/{model,outputs,metrics}` stay: `schema.channels` imports `ridges.spacing_check` inside a function, and that chain needs them. Their tests stay too.
- `gen/reference_stats.py` stays: it builds the frozen `reference_stats.json` that `gen/score` reads.
- `llvmlite` stays pinned: numba compiles with it, so it can change the terrain. `landlab`, `rasterio`, `numba`, `matplotlib` and `check-jsonschema` are all used by kept files.
- ARCHITECTURE.md lines 39 and 118 still say round-3 code "moves to `round3_archive.py`". It was deleted instead. Not edited: another session owns that file.
- `heightfield.json` provenance now lists fewer generator constants. The PNGs are unchanged.

**Checks:**
1. PNG sha256: `del_before`, `del_after` and `a2_final` are byte-identical (`cmp` OK on all three): `caf793c8…1ded49` heightfield_16bit, `20236e8b…98bd9` pcg_flow_and_rims, `f6ed93b8…b40` pcg_splat_rgb.
2. `pytest relief -q -k "not smooth"`: before `109 passed, 6 skipped, 2 deselected, 8 xfailed`; after `59 passed, 6 skipped, 2 deselected, 7 warnings in 142.30s`. Other packages (`forces`, `landforms`, `ridges`, `erosion` tests, plus `test_generator`): `51 passed`. `pytest --collect-only -q` over `Tools/`: `112 tests collected`, no errors.
3. `python -c "import relief.run, relief.generator, relief.visual_audit, relief.measures, relief.contract"`: `imports ok`.
- No fresh reviewer has checked this deletion yet: `unverified` until one does.

### Review (fresh opus): PASS WITH CONDITIONS
Write-up: `m03-review-2026-11-28-audit-deletion.md`. The live set is intact, the Seed 42 PNGs match `a2_final`, the relief tests give 59 passed, and the requirements change is right. Conditions, now closed:
- **F1:** the round-trip test missed north/south row flips. `test_export_round_trip` now puts the face in the north half only and tilts the field to the north. Check: `6 passed`. With the splat PNG flipped on purpose, the test fails (`1 failed`).
- **F3:** ARCHITECTURE §audit table: the `to20` row no longer names the deleted callers. Lines 39 and 118 now say the round-3 code was deleted, not archived.
- **F4:** `jsonschema==4.26.0` is pinned again, with a comment: it has no direct import, but `check-jsonschema` needs it to run the frozen gate's schema check.
