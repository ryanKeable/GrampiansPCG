# Grampians generator: architecture and gates

> **Old engine, kept as reference (2026-12-11, clean-harness ticket 20).** This describes route C or an earlier M03 route, which is frozen: no more form tries under it (ruling 39). It is not instructions. The objective is `.scratch/clean-harness/assets/02-objective.md`; the next method comes from the comparison step. Read it to compare against the old engine.

**Summary.** The generator builds the 4 × 4 km Patch from a Seed in three layers:
- `macro.py` makes the large shape. It never reads real elevation data.
- `quilt.py` adds small-scale detail copied from real Vicmap terrain (Vicmap is Victoria's elevation dataset).
- `generator.py` upsamples to 4 m, cuts rills on the valley floor, breaches closed pits 4–6 m deep, and exports the heightmap and PCG masks.

Each layer owns a fixed band of landforms. A layer may not fix another layer's faults.

Work runs in two gated phases:
- **Phase 1** audits and freezes the measures until real Grampians tiles pass them. No generator dial moves in this phase.
- **Phase 2** changes one landform per run. The author signs off the 5-panel sheet before the next run starts.

This file survives compaction. A session that breaks a rule here stops and asks first.

Status: **Signed off** by the author, 2026-11-24. §2.1 rule approved; Phase 2 order set by the author.

## 1. Pipeline

```
Seed + GrampiansRecipe dials
  → macro.macro()          10 m grid, structure over ~250 m, no DEM
  → quilt.quilt()          10 m grid, adds real-DEM detail under ~250 m
  → generator.hybrid()     cubic upsample to 4 m (1001²), valley-floor rills, pit breaching (4–6 m pits)
  → generator.export()     16-bit heightmap PNG + PCG masks
  → grampians_check        frozen measures + 5-panel sheet vs C3
```

## 2. Layer ownership and contracts

| Layer | Owns | Inputs | Outputs | Must not |
|---|---|---|---|---|
| `macro.py` | Structural landforms over ~250 m: strata, cuestas, the main crest and its lobes, the dip slope, the scarp face and bench, the apron, the thalweg line, the east upland and outliers. Also the named forms in §2.1. | `GrampiansRecipe`, Seed streams `(seed, k)` | 10 m height grid | Read a DEM; add random noise under 250 m; know about quilt stamps |
| `quilt.py` | Real Vicmap detail under ~250 m: the residual after a 120 m Gaussian (`MACRO_SIGMA_M`). It is scaled by macro slope. | Macro grid, Seed, strike | Macro + detail, 10 m | Change its band or library; pick from far-away ground. **Local pick** (ruling 31, 2026-12-02, **needs author sign-off**): each block's candidate is chosen by a min-hash over its top 24 matches with `default_rng((seed, stream, bi, bj))`, the calmest 25 % by rms first, no reuse only against neighbours' first choices, descriptor window 600 m / sigma 150 m. A change to the macro moves detail at most ~1.5 km away (gate L1, `tests/quilt_locality.py`: ≤ 0.03 m beyond 1.5 km, was up to 85 m) |
| `generator.py` | Upsampling to 4 m, valley-floor rills (slope under 9° and on the valley floor only, masked again after the 1-cell blur; since form 2a, 2026-11-30, cut only within 5 cells of the one trunk path `_trunk`, side channels uncut, **needs author sign-off**); one quilt pick from the full macro (ruling 31, 2026-12-02: `old`, `west_pick`, the hill pick and `dip_pick` are gone; with form 3 on the pick still uses the `dip_valleys=False` macro), **needs author sign-off**; least-cost breaching of pits 4–6 m deep only (`BREACH_MIN_M`–`BREACH_MAX_M`; the outlet cut is capped at 6 m (a pit needing more stays closed) and softened into a ~3-cell notch; lowers only), PCG mask export | Quilted 10 m grid, recipe | 1001² heightmap, masks | Reshape landforms; run rills on slopes; fill depressions |
| `grampians_check.py`, `gen/`, `landforms/` | The measures and the sheet | Exported grids, C2–C6 windows | Scores and pictures | Change during Phase 2 (frozen) |

Contract rules:
- `GrampiansRecipe` lives only in `macro.py`. Round-3 code was deleted (2026-11-28 audit fix 6; git history keeps it).
- Each layer uses its own Seed stream number. No two layers share one. Streams in use: macro 1–3, 6–10, 13, 14, 16 (R1 ravine); quilt 11, 12 (per-block substreams since ruling 31). **macro's west gullies move from `(seed, 11)` to `(seed, 15)`** (author 2026-11-24), so `quilt.py` stays untouched. This is a Phase 1 fix because it is a correctness bug. It changes the gully pattern, so the west slope is judged again by picture.
- ~~**The quilt picks its detail from the macro with the old straight thalweg** (`thalweg_squiggle_m` = 0; T1's `east_turn_deg` is kept, so the quilt re-picks on the turned side), and `generator.hybrid_parts` adds that detail (`quilt(pick) - pick`) to the full macro (R1, 2026-11-28). Why: the quilt is chaotic in its input, so a valley-line change would re-pick detail across the whole Patch (W1 lesson). `quilt.py` is unchanged. Cost: one extra macro build at 10 m.~~ **Replaced by the local pick (ruling 31, 2026-12-02, needs author sign-off):** the quilt reads the full macro once; a macro change re-picks detail only near it, so no form needs an "old" pick.
- The macro and quilt split at the same sigma (120 m). Changing it in one place means changing it in both.

### 2.1 Named sub-250 m forms in macro (approved 2026-11-24)

Round 4 added these deterministic forms to `macro.py` at your request. They sit under 250 m. They are not random noise, but they break a plain "macro is over 250 m only" rule:

| Form | Scale | Where |
|---|---|---|
| Crisp scarp lip | `SCARP_SIGMA_M` 25–40 m (now 25; Phase 2 may widen the cliff zone to a 170–220 m terraced escarpment: ~90–120 m of > 30° caprock cliff plus ~90–110 m of 20°–30° rocky upper talus, see §5 Run 2) | `_scarp` |
| Gorges at lobe saddles | `GORGE_WALL_DEG` 32° walls | `_lobes`, `_post` |
| Thalweg trough and creek | 80 m wide, creek 4–7 m deep; line wiggles (`thalweg_squiggle_m`, ~220 m), R1 author-asked 2026-11-28; bearing from T1 `east_turn_deg` (shear of the across-strike coordinate, all strike-parallel lines turn alike) | `_post`, line in `_structure` |
| Apron bed steps | 45 m spacing, 6 m | `_post` |
| West gullies | 550 m spacing, cut sharp; since form 4 (2026-12-01) they keep their reach without the dial and fade over all of it (`WEST_GULLY_FADE` 1.0: a shorter fade left closed pits at the gully ends), **needs author sign-off**. Form 3's dip valleys (`dip_valleys`, stream 15) replace them, on by default since form 3 passed (2026-12-02) | `_post` |
| Dip valleys (form 3, 2026-12-02, **needs author sign-off**) | 5-7 seeded valleys run WSW down the dip slope, ≥ 330 m apart, with no near-parallel twins. Each valley has its own reach toward the crest (0.45-1.0), depth (×0.7-1.2) and width (×0.75-1.0). The profile is rounded, `(1-q)^2(1+2q)`, and the depth rises from 0 over 350 m below the head. The edges are scalloped by a 180 m width field, clipped to 0.8-1.7. The cut is capped at 0.5 of the height above the west base level, and the first valley sits at most 450 m from the south edge. `generator.hybrid_parts` calms quilt detail on valley floors to 0.55 (`DIP_FLOOR_CALM`, `dip_floor`). The quilt pick uses the `dip_valleys=False` macro (ruling 31) | `_dip_valley_axes`, `_dip_valleys` |
| E2 hill (form 5, 2026-12-02, ruling 34, **needs author sign-off**) | One Seed-placed rounded hill on the floor's east margin, replacing the outlier cuestas. Placed at `HILL_DX_SHARE` (0.5-0.75) of the east range edge east of the thalweg, clamped 200-600 m east of the spur tips and near the spur block's north edge (≥ 600 m north of the northernmost spur axis). A NE teardrop with a SW tail 1.7-2.1× the NE half; stamp blurred at `HILL_SIGMA_M` 80 m; height solved by bisection so the macro prominence above its col hits `HILL_PROM_M` 40-52 m (`_prominence`). Fades to 0 west of the thalweg over `HILL_WEST_FADE_M` 300 m. `generator.hybrid_parts` calms quilt detail on it by `HILL_CALM` 0.5 (`hill_calm` mask), so its foot drains. Softer than C3's crisp shoulders (milestone roughness pass) | `_east_hill`, `_prominence` |
| West lowland reach (form 4, 2026-12-01, **needs author sign-off**) | The dip slope runs from the main crest down to the west base level at `west_dip_deg` 14° (C3 south: atan(228/960) = 13.4°), held to one ridge spacing; 0 = the fixed `west_ease_m` | `_west_reach`, `_dip_width` |
| SE spur tongues (E1, 2026-11-30; replaces the 500 m spur comb, **needs author sign-off**) | 2 tapered WSW tongues per Seed (stream 17), 80-110 m, tips east of x 3200; 30 % of the height added after the blur on 0.8x flanks; 65 m valley cut, soft press above 445 m | `_east_spurs`, `_structure`, `_post` |

Rule (approved): **macro may hold these named deterministic forms, with zero random noise under 250 m.** A new sub-250 m form needs author sign-off and a line in this table.

## 3. Hard guardrails (survive compaction)

1. **No coordinate pins.** No map positions or presets (`C3_PRESET`, `FIX*`, `F7A..F14`). All randomness comes from the Seed.
2. **No flat-pan depression filling.** Pits 4–6 m deep are breached through a least-cost outlet only, cut no deeper than 6 m (author 2026-11-24, Run 1b). Pits under 4 m stay. Basins over 6 m stay closed: they come from macro and quilt, and their fix belongs to those layers (follow-up), not to a deep generator slot.
3. **No random noise under 250 m in `macro.py`,** and none in post-quilt passes. The named forms in §2.1 are allowed.
4. ~~**`quilt.py` is frozen.**~~ **Lifted by the author on 2026-12-02** (ruling 30): "nothing should be frozen that needs adjustment while building towards the objective." The quilt's pick is redesigned under `Resources/Docs/_archive/handoff/m03-layer-plan-2026-12-02.md`.
5. **No generator dial is tuned until Phase 1 passes.**
6. **One landform per run in Phase 2.** Never batch form changes. Round 5 changed six at once, and nobody could tell which one hurt.
7. **The builder never grades its own test.** A fresh opus reviewer checks every pass. No commit until the author rules on the picture.
8. **Python:** use `Tools/.venv/Scripts/python.exe`, run from `Tools/`. Seed 42 is the focus. The sheet covers 42/101/202/303.

## 4. Phase 1 gate: audit and freeze the measures

**Goal:** real Grampians tiles pass the test suite before the suite judges a Seed.

| Measure | Known fault | Audit task |
|---|---|---|
| `gen/common.py` `to20` | Writes 0 m into the last row and column on grids that are not 400 or 200 cells | Fix, or delete it: its callers (`gen/stages.py`, `gen/render.py`) were deleted 2026-11-28 (audit fix 6); check no caller is left |
| `generator.py` `to201` | Not yet audited | Flat-grid and ramp round-trip test |
| `strike_deg` | Band is C3's own sub-windows (±6°); C2, C4, C5, C6 fail | Band from C2–C6; add a crest-line strike |
| `crest_height_*` | Pools spurs; on Seeds it swings 583–709 m with the threshold | Main crest only; stable within 10 m across thresholds |
| `tex.fine_relief` | Clipped at 3.0 on every Seed | Remove the clip, or rescale from C2–C6 |
| `check_field` (21 rows) | Real windows pass only 6–10 rows | Re-derive each band from C2–C6 |
| Scarp cliff-band width (new row) | No measure exists. A 34 m wire cliff would pass today. | Across-strike span (m) of ground over 30° on the main scarp, with the band set from C2–C6 (the author expects about 170–220 m on C3) |

**Pass condition: the two-part gate** (author 2026-11-24; replaces "19 of 21 rows"). Code: `landforms/gate.py`; design and audits on the phase1-measures card (archived: `Resources/Docs/_archive/kanban/m03-terrain-modelling-2026-11-11--phase1-measures.md`).
- **Part A, 12 orientation-free rows,** measured in each field's strike frame: C2–C6 each pass every row under leave-one-out bands (the other four windows, widened 25 %).
- **Part B, 14 C3-framing rows,** banded on C3's sub-windows: flat grid, tilted plane and fBm each fail at least 2 rows.
- Rotated and flipped C3 pass Part A.
- A row with fewer finite sub-windows than its reference fails.
- An independent opus reviewer confirms the pass. It alone runs the held-out failed runs.

**Frozen 2026-11-24** (sha256; `landforms/tests/test_gate.py` fails on any change, and a change goes back through this gate):
- `Resources/Schemas/landforms/gate.json`: `0cedc4867e07331f1723b9d493f65cd1fdbc5592943527cdc101f8c868335ad3`
- `Tools/gen/reference_stats.json`: `9e8f211ff5120b3f1d2a406446a7fa266b48948807c8bf0b00e7562fbb847008`

Also in Phase 1 (tests, not dials):
- a `hybrid` determinism test;
- fix the `test_quilt.py` lattice and smoothness tests;
- add `requirements.txt` with pinned versions;
- an export-bundle check: `heightfield_16bit.png`, `pcg_splat_rgb.png`, `pcg_flow_and_rims.png` and `heightfield.json` exist, are non-empty and valid. Each image opens at the export size and is not constant. The JSON parses and its size matches.

## 5. Phase 2 gate: one landform per run

Each run:
1. **Name the one landform** and the single visible fault, for example "west slope ripples". Write it on the card before building.
2. **Change only that form's code and dials.**
3. **Run:** pytest, the generator on 42/101/202/303, the frozen measures, the whole-Patch contour pair vs C3, and the 5-panel sheet.
4. **Review:** a fresh opus reviewer gets the code, the criteria and the raw outputs.
5. **Stop.** Send the sheet to the author. The next run starts only after sign-off.
6. A run the author rejects is reverted in full, and the lesson goes on the card.

Order (set by the author 2026-11-24; replaces the handoff doc's order):
1. Rills on the valley floor only. Delete the round-5 ravine shoulder noise (confirm it is gone: the 2026-11-24 revert removed it from the code). Remove the flat-pan hollow fills: breach pits over 4 m only.
2. Scarp width and a two-tiered cliff profile (a 170–220 m band). The band is two tiers (author 2026-11-24):
   - **~90–120 m of > 30° caprock cliff.** This matches C3's measured 100 m in the frozen Part B cliff-band row (> 30° ground at 20 m).
   - **~90–110 m of 20°–30° rocky upper talus** below it.

   So Run 2 widens the 34 m wire cliff to the full escarpment without failing the frozen > 30° row: only the cliff tier counts in that row.
3. Lobes: remove the horizontal ladder ribs.
4. West dip slope: broad valleys.
5. Cleanup (done 2026-11-28, audit fix 6: deleted, not archived): a single `GrampiansRecipe`. The dead round-3 code went: `GrampiansRecipe` (line 46), `structure`, `lobes`, `joints`, `profile`, `hardness`, `erode`, `rock_texture`, `generate` and their helpers. `export`, `masks`, `slope_deg`, `to201`, `_flood`, `_area_mfd`, `nodes` and `_rills` stay live in `generator.py` (X4). The scratch callers (`sketches/`, `survey_scratch/`) were deleted with it.

## 6. Phase 3: Unreal integration gate

Runs after Phase 2 cleanup (run 5), before any terrain ships (author 2026-11-24). Seed 42's export bundle goes into Unreal Engine Mesh Terrain + PCG, and each check is judged in the editor:

| Check | Pass |
|---|---|
| Orientation | `heightfield_16bit.png` row 0 lands at the south edge and column 0 at the west; the main scarp faces east as on the sheet |
| Z-scale | Heights in the editor match `heightfield.json` `height_min_m` / `height_max_m` (Z scale and offset from its `unreal` block) |
| Cliff mesh shading | The > 30° caprock cliff and the talus below it shade as rock faces, with no stretched texels or faceting on the cliff tier |
| Rock and flora placement | PCG reads `pcg_splat_rgb.png` and `pcg_flow_and_rims.png`: rock on the cliff and rim masks, scree flora on talus, wetland flora on the wet valley floor |

The author signs off an in-editor screenshot of each check.

The export contract (row/column sides, Z encoding, registration, mask channels, north axis, patch coverage status) is `CONTRACT` in `relief/contract.py`; `export` copies it into `heightfield.json` under `contract`. Importer copy: `Tools/unreal/`.

**In-editor mirror check (judged on screen).** Import the L-marker export (`contract.write_marker_export`; never in normal exports). Open the top view with east (+X) to the right and read the axis widget to note which way +Y points on screen. The L is a 400 m arm with a 200 m foot, south-west corner at heightfield (1000 m, 3500 m), world (-1000 m, +1500 m). Pass = an upright L: arm up the screen (north up), foot to the right (east). A mirror: arm down the screen (foot still right), or foot to the left. Unreal is left-handed, so with north = +Y and +X right the arm is expected to point down: that is the mirror, and what +Y does in the 5.8 top view is `unverified`. A failing check does not flip anything; whether to flip rows on export, set patch Y scale -1, or accept the mirror is the author's open decision (`contract.handedness_note`).

## 7. Sources

- Ordered task list: `Resources/Docs/_archive/handoff/m03-round6-reconciled-tasks.md`.
- Card (archived 2026-12-11): `Resources/Docs/_archive/kanban/m03-terrain-modelling-2026-11-11--grampians-generator.md`.
- Quilting method: Efros and Freeman 2001; Zhou et al. 2007.
- Library data: Vicmap Elevation, CC BY 4.0, State of Victoria.
