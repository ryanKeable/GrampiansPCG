# M03 structure audit: a chorus of decoupled tools (2026-11-25, written 2026-11-27)

**Summary.**
- Verdict: the three generator layers are already split cleanly. What's missing is everything around them: one way to run a variant, one measure layer, and named hand-offs between tiers.
- The live pipeline still pulls in 5 "legacy" pieces: `forces/`, `ridges/`, `dem_stats.py`, `schema.py` and `c3_features.py`. One is pulled in only for a `sys.path` side effect. Deleting `ridges/` today would break validation.
- There is no live variant runner. `batch`, `tune`, `report` and `review` all run the round-3 `legacy_generator`. Variants are made by editing `macro.py` and keeping backups in a scratchpad. Real instance: the default output folder holds Form 2 try 3, but the code is try 2.
- The skeleton (tier 1: crest line, crest heights, base levels) has no hand-off of its own. One dict key, `floor`, means a height in one place and a 0/1 valley mask in another. The missing west base level was hiding there.
- There are three different main-crest pickers, six resamplers and two cliff thresholds (30° in the gate, 40° in the export masks).
- Freezing covers the band files, not the code that measures with them.
- `numba` is live but not pinned. The Unreal importer script is gitignored.
- Before the west lowland, do four things: pin `numba` and record the full run in `heightfield.json`; add a run tool; add a `Skeleton` hand-off; add the skeleton measures. All four keep the PNG bytes as they are (checked by sha256).
- Checked: the current tree rebuilds Seed 42 byte-for-byte as `form2_try2` (all three PNGs, sha256 below). Not checked: anything in Unreal, and how much of `_structure` changes with cell size.

## Today: live import graph

```mermaid
flowchart LR
  MAIN["generator.main / hybrid_parts / export"] --> MAC["relief.macro"]
  MAC -->|"strata lookup"| FOR["forces.model (legacy pkg)"]
  MAC --> NOI["relief.noise"]
  MAIN --> QUI["relief.quilt (frozen)"]
  QUI -->|"DATA path only"| GC["gen.common"]
  MAIN --> VAL["grampians_check.validate"]
  VAL --> SC["gen.score"]
  SC -->|"tracers; schema import unused"| SCH["relief.schema + tracers + c3_features"]
  VAL -->|"import for sys.path only"| RID["ridges.c3ref (legacy pkg)"]
  RID --> LF["landforms check / gate / measure"]
  LF --> DS["dem_stats.py"]
  SC --> DS
```
Simplified: `gen.common` is also imported by `validate` and `gate`, and `visual_audit` (run on its own) imports `generator`, `gate` and `measure`. Source: runtime `sys.modules` dump after importing the pipeline (scratch `live_imports.py`): 21 Tools modules.

## Proposed: tiers as tools, typed hand-offs

```mermaid
flowchart TD
  RUN["relief.run NAME dial=v<br/>(one entry point, own out folder, run.json)"] --> REC
  REC["GrampiansRecipe, grouped by tier"] --> SK["1 skeleton(r) -> Skeleton<br/>crest line, crest heights, base_east, base_west, thalweg"]
  SK -->|"Skeleton"| PR["2 profile + 3 named forms (macro)"]
  PR -->|"Field z, 10 m, row0=south"| QU["4 quilt (frozen)"]
  QU -->|"Field 10 m"| WA["5 water: upsample, rills, breach"]
  WA -->|"Field 4 m"| EX["export: bundle + CONTRACT"]
  EX --> UE["Unreal importer (tracked)"]
  EX --> MS["relief.measures: one function per tier<br/>wraps frozen gate / visual_audit / score / check"]
  SK -->|"Skeleton"| MS
  MS --> PIC["pictures: contour pair, profile bands, sheet"]
```
Simplified: a "Field" here is only a convention written down (array plus cell size and row-0 side), not a new class everywhere. It becomes a type only at the generator-to-measure boundary.

## Findings

Severity: H = has caused a wrong result or a lost run; M = a live trap; L = tidy. Risk column: F = touches a frozen file; B = changes output bytes.

| # | Sev | What | file:line | Change | Effort | Risk |
|---|---|---|---|---|---|---|
| 1 | H | No live variant runner. `main` writes to a fixed `OUT` and runs 4 Seeds. `batch`, `tune`, `report` and `review` import `legacy_generator`. The default folder holds try 3 (heightfield sha `28136a15…`), but the code is try 2 (`6105e025…`). | generator.py:42,740-757; batch.py:23; tune.py:20; report.py:17; review.py:11; card:788 | `relief/run.py` (rank 1) | S-M | none |
| 2 | H | Module constants act as hidden dials: `SADDLE_LIFT` was tuned (0.25; "0.4 overshot"), as were `FLANK_EASE_MIN` and `GORGE_DEPTH_SHARE`. `heightfield.json` stores only `asdict(r)`, so two runs that differ only in a constant export the same recipe. | macro.py:87,95-102,127; generator.py:595 | Record constants and the git hash; move tuned ones into the recipe (rank 2) | S | json only |
| 3 | H | `numba` is imported by live code but missing from the pinned `requirements.txt`. | generator.py:33; requirements.txt (12 lines, no numba; venv has 0.68.1) | Pin it | S | none |
| 4 | H | `floor` means two things: a height (apron plus plinth) in `_structure`, and a 0/1 valley-floor mask in `macro_parts`, which `_rills` reads. The west base level is buried in the first. | macro.py:276-278 vs :385-386; generator.py:643 | `Skeleton` hand-off with `base_east` / `base_west`; rename the mask `valley_floor` (rank 3) | M | B-neutral (sha check) |
| 5 | M | Scratch tools reach into `_structure` and must remember to set `cell_m=10` and crop by `_margin`. `measure_round` calls it at 4 m, a different grid from the pipeline's 10 m. | measure_round.py:48,58; west_base_figs.py:37; generator.py:728 | `macro.skeleton(r)`, cropped, on the pipeline grid | S (with #4) | none |
| 6 | H | Three main-crest pickers: per-row argmax (`gate`), tracked (`visual_audit`) and a 400-2600 m window (`tracers`). The per-row pick jumps about 300 m west on Seed 42's south third. | gate.py:67-76; visual_audit.py:71-94; tracers.py:17-22; finish-plan review:24 | One crest picker in `relief.measures` (rank 4) | M | F if frozen rows move: wrap, don't edit |
| 7 | M | Two cliffs: the gate and `schema` use 30°, the export masks use 40° (R channel). On try 2 Seed 42, 12.8 % of cells are over 30°, but only 4.4 % are rock in the mask. The audit checks masks at 10 m; Unreal gets 4 m. | gate.py:25; schema.py:33,427; generator.py:568-573; visual_audit.py:317-320,410-412 | Author call; shared threshold later | M | B (splat PNG), F (audit) |
| 8 | M | Legacy packages are live: `macro` imports `forces.model`; `validate` imports `ridges.c3ref` only so that `landforms/` lands on `sys.path`; `score` imports `schema`, which it never uses (`tracers` does use it). | macro.py:31; grampians_check.py:33-35; score.py:18; tracers.py:7 | Direct imports; stop importing legacy packages for side effects (rank 6) | S | none |
| 9 | M | Two `GrampiansRecipe` classes with different internals (`SADDLE_POWER` 4.0 vs 1.0; `MAIN_ACROSS` 0.3-0.5 vs 0.35-0.5). About 510 of generator.py's 764 lines are round-3 code. `round3_archive.py` does not exist yet (it is ARCH Run 5). | generator.py:46,93,101,119-555; macro.py:37,95,103; ARCH:39,118 | Archive (rank 7) | M | none |
| 10 | M | Six resamplers using different methods: `to20` (zoom), `to200` (block mean), `visual_audit.to20` (flip plus block mean), two `to10` (one blurs first) and `to201` (every k-th node; only a test uses it). `to20` once wrote 0 m along the edge. | common.py:21; grampians_check.py:22; visual_audit.py:59,317; measure_round.py:33; generator.py:614; ARCH:74 | One `relief/grid.py` for new code; frozen copies stay, and a test checks they agree | S | none |
| 11 | M | Orientation is a docstring convention: the generator is row-0-south, measures are north-up, `field_measure` takes south-up at 10 m, and `common.py` says "every field here is north-up". | macro.py:18; common.py:1; grampians_check.py:49; visual_audit.py:410 | Name it in the argument (`z_south`, `z_north`) at every boundary; a `Field` only at the measure boundary | S | none |
| 12 | M | The freeze hashes band files (`gate.json`, `reference_stats.json`), not the code that measures with them. `score` depends on `schema` constants that are free to change. `visual_audit` has the better pattern: a test rebuilds its JSON and compares. | test_gate.py:16-18,53-57; score.py:18; test_visual_audit.py:34 | Add the rebuild-equals-file test for `gate.json` | S-M | F (test only) |
| 13 | M | One dial moves three tiers: `outlier_remnant_strength` sets the fold amplitude (skeleton), the remnant breaks (profile) and the east outlier height (forms). | macro.py:229,245,290 | Split into three dials at the same value | S | B-neutral |
| 14 | M | Seed stream 13 is read in turn by four forms: gully warp, gully strength, apron-step warp, step strength. One more read before the steps would move the apron steps. Form 2 kept the count by luck. The stream test only checks macro against quilt. | macro.py:324-341; test_phase1.py:31-35 | Rule: a new form takes a new stream (west lowland: 16). Don't re-split old ones (bytes) | S | none |
| 15 | M | The export contract is split across the `export` JSON text, ARCH §6, the spike card, and `place_heightfield.py`, which is gitignored (`Tools/data/*`). The mirror question is open. `texture_patch_coverage_cm` = n × cell (4004 m) while the node grid spans (n−1) × cell (4000 m): pixel or node registration is `unverified`. | generator.py:583-609; ARCH:120-131; .gitignore:88; handoff-11-27:54 | One `CONTRACT` block plus a tracked importer plus an asymmetric marker test (rank 5) | S | none |
| 16 | L | Measures have side effects: `check_field` writes a JSON file into `data/landforms_out` and runs a jsonschema subprocess for each Seed. | check.py:22-30 | Leave (frozen route); call it once per run | – | – |
| 17 | L | `measure_round.py` hard-codes an absolute path and reads `argv` at import. There are 67 untracked `.py` scratch scripts in `data/` and 19 in `gen/out/`. | measure_round.py:9,17 | Move live helpers into `relief.measures`; leave the scratch scripts | S | none |
| 18 | L | Dormant dials: `bench_strength` = 0 and `bench_width_m` = 0 turn the bench off. `ravine_width_m` is really the creek width. | macro.py:54-56,76 | Comment, or rename after the import | S | B-neutral |

**Live vs dead (item 1).** Live, from the runtime import dump: `relief/{generator(lines 1-45 and 555-764 in use), macro, quilt, noise, grampians_check, schema, tracers, c3_features}`, `gen/{common, score}`, `landforms/{c3, check, gate, measure}`, `forces/model`, `ridges/c3ref`, `dem_stats`. `visual_audit` is also live but run separately. Dead: `legacy_generator`, `relief/erosion`, `steps`, `forms`, `batch`, `tune`, `report`, `review`, `generate()` and its helpers (generator.py:119-555), `gen/{stages, render, faults, vision}`, and the top-level `erosion/`, `sim/`, `calibrate/` and most of `ridges/` (2,653 lines in relief's dead modules alone).

**Recipe by tier (item 5).** Proposed groups. All 36 dials are read by live code; checked by counting `r.<dial>` uses.
- Grid: seed, size_m, cell_m.
- Skeleton: strike_bearing_deg, crest_elevation_m, floor_elevation_m, south_plunge_m_per_km, ridge_spacing_m, dip_deg, macro_warp_*, ridge_pinch_strength, saddle_spacing_m, south_taper_share, valley_grade_m_per_km, apron_width_north_m/south_m (where the thalweg sits). Hidden: MAIN_ACROSS, MIN_RELIEF_SHARE, SADDLE_*, THALWEG_EDGE_M, VALLEY_MEANDER_*.
- Profile: dip_slope_power, scarp_steepness_deg, scarp_lower_deg, bench_*, valley_converge_slope_deg, east_upland_*. Hidden: FLANK_EASE_MIN, APRON_TOE_DEG, DIP_SLOPE_SHARE, OUTLIER_*.
- Forms: cliff_bay_depth_m, west_gully_depth_m, west_spur_wavelength_m, apron_step_ripple_m, ravine_*, creek_depth_m, se_ridge_relief_m. Hidden: GORGE_*, SCARP_SIGMA_M, CLIFF_PAD_M.
- Water: valley_rill_depth_m. Hidden: RILL_*, BREACH_* (generator.py:625-631).
- Texture: none (quilt is frozen).

**Randomness (item 6).** Live streams: macro uses 1, 2, 3, 6, 7, 8, 9, 10, 13 and 14; 15 is unused (macro.py:20); quilt uses 11 and 12. No numpy random call outside `(seed, k)` in macro, quilt, generator or noise (grep). `gen/common.controls` uses a fixed `default_rng(42)` for the negative controls: measure side, fine. Same Seed on another machine is still `unverified`: numpy has no stable-stream promise (requirements.txt:1), and `numba` isn't pinned.

**Tests (item 8).** The live code is covered by `test_phase1` (hybrid determinism, export bundle, streams), `test_quilt`, `test_gate`, `test_visual_audit`, `test_landforms` and three rill/breach tests in `test_generator` (lines 72-118). Tests of dead code only: `test_generator` lines 19-42 and 53 (they run `generate()`), plus `test_export_round_trip` (live `export`, but fed a round-3 field), `test_legacy_generator` (40 tests), `test_erosion`, `test_batch`, `test_schema`. Timing: see "Check run".

## Ranked changes

| Rank | Change | Bug class it removes (real instance) | Cost | Bytes |
|---|---|---|---|---|
| 1 | `relief/run.py NAME [--seeds 42] dial=v CONST=v`: `replace(r0, ...)` → `hybrid_parts` → `export` into `data/relief_out/NAME/` → `validate` → `visual_audit.main(folder)` → contour pair and profile bands. Writes `run.json` with the git hash, a hash of the `git diff`, the recipe and every module constant. Only `main` needs an `out` argument. | Lost provenance: the default folder holds try 3 while the code is try 2; variants are kept as scratchpad backups (card:788) | S-M | PNG none |
| 2 | Pin `numba`; add `constants` and `git` blocks to `heightfield.json`; move the constants tuned in Form 2 into the recipe (same values) | Unpinned live dependency; recipe JSON can't tell try 1 from try 2 by constants | S | PNG none; json yes |
| 3 | `macro.skeleton(r) -> Skeleton` (frozen dataclass, cropped, 10 m): crest_line, crest_height, saddles, base_east (thalweg), base_west (new; equals the plinth today), dx, er. `_structure` builds it. The mask is renamed `valley_floor`. | The `floor` name clash; the undeclared west base level (tiers doc:31); scratch tools run at the wrong cell size (measure_round.py:58) | M | none (sha check) |
| 4 | `relief/measures.py`: one function per tier, wrapping the frozen code. Skeleton: tracked crest, crest height per third, lowest ground west and east (new). Profile: gate Part B, audit check 1, profile bands. Forms: audit 2, 3 and 7. Texture: gate Part A and `tex.*`. Water/export: pit counts (`_pits`), bundle check, mask cover at 4 m. **One** crest picker, chosen once. | Three crest pickers disagree (south crest jump, finish-plan review:24); the 10 m vs 4 m mask audit | M | none |
| 5 | One export `CONTRACT` (orientation, Z encoding, registration, mask meanings) used for both the JSON and ARCH §6; move `place_heightfield.py` under `Tools/unreal/` (tracked); add an asymmetric L-marker test export for the mirror check | Mirrored import (`unverified`); 4004 vs 4000 m coverage | S | none |
| 6 | Cut the side-effect imports (`ridges.c3ref` in validate, the unused `schema` in score); put `landforms` on the path once, in `gen/common` | Deleting a legacy package breaks validation | S | none |
| 7 | ARCH Run 5: `round3_archive.py` for generator.py:46-555 and its tests; `batch`, `tune`, `report` and `review` go too (rank 1 replaces them) | Two recipes and two constant sets; tests that pass on dead code | M | none |
| 8 | `relief/grid.py` (to20n, to10, block-mean) for new code; a test that the frozen copies agree on a ramp | Edge-zeroing resample (ARCH:74) | S | none |

**Byte check plan** (ranks 2, 3, 6, 7, 8 and finding 13 must not change the terrain). Baseline taken today, with the current tree rebuilt in scratch. Seed 42: heightfield `6105e025c201…`, splat `57c28ad5ae61…`, flow `d9655a05715d…`; identical to `data/relief_out/form2_try2/seed_42`. After each change, run Seeds 42/101/202/303 and compare the sha256 of all three PNGs with `form2_try2`. `validation.json` and `visual_audit_result.json` must be equal. Any difference is a stop. If the baseline commit sets `FLANK_EASE_MIN = 1.0` first, re-take the baseline after that commit.

## Order against the plan

1. Author decision 1 (baseline commit). Re-take the sha baseline.
2. **Before the west lowland:** rank 2 (S), rank 1 (S-M), rank 3 (M) and the skeleton part of rank 4 (lowest ground both sides, one crest picker; M). Reason: the west lowland is a tier-1 form. It needs a declared `base_west`, a measure that judges it, and runs that can be repeated. Give it stream 16.
3. West lowland, then A2, each through `relief.run`.
4. **Before the import:** rank 5 (the mirror marker and the contract).
5. Import (U1/U2).
6. After the import (Run 5 cleanup): ranks 6, 7 and 8, findings 13 and 18.
7. Author call, any time: finding 7 (cliff threshold, 4 m mask audit). It changes a frozen audit and the splat bytes.

## Not changing
- `quilt.py` (frozen) and its streams 11 and 12. `MACRO_SIGMA_M` stays duplicated (macro.py:89, quilt.py:26): it gets a test that the two are equal, not a shared import.
- The frozen JSON (`gate.json`, `reference_stats.json`, `visual_audit.json`) and the code of `gate.py`, `visual_audit.py`, `score.py` and `check.py`. New measures wrap them.
- The existing Seed streams (re-splitting stream 13 would move the gullies and apron steps).
- `forces.model` strata (live, placeholder thicknesses), until a skeleton census asks for it.
- Legacy folders on disk, sketches, `survey_scratch` and `data/` scratch scripts: no deletion. Only the live imports stop.

## Check run
- Runtime import dump (scratch `live_imports.py`): 21 Tools modules, listed above.
- Seed 42 rebuilt from the current tree in scratch, 24 s: byte-identical to `form2_try2`; `form2_try3` and `grampians` differ (`28136a15…`).
- Try 2 Seed 42: slope > 30° on 12.83 % of cells, splat R > 0.5 on 4.42 %, rim G > 0.3 on 2.24 %.
- `pytest relief/tests landforms/tests --durations=25`: 1 failed, 112 passed, 6 skipped, 8 xfailed in 451 s (7.5 min).
  - The failure is on the live tree: `test_quilt::test_macro_never_reads_a_dem_and_is_smooth`, high-pass ratio 0.059 against a 0.05 limit. It matches the "smoothness-test mask artefact" deferred in the 11-27 handoff, so the uncommitted `macro.py` does not pass the suite.
  - About 245 s of the 451 s is two legacy tests: `test_legacy_generator::test_step3_strike` (126 s) and `test_step2_master_bearing` (120 s). With the dead tests archived (rank 7), the live suite would take about 3 min. The slowest live test is hybrid determinism (28 s call + 16 s setup).
- `unverified`: the Unreal mirror; how much `_structure` output depends on `cell_m`; same Seed on other machines; gate.json rebuild cost; the top-level `erosion/`, `sim/` and `calibrate/` internals (only their imports were read).
