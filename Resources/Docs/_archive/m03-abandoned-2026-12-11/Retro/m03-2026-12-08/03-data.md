# M03 retro, review 3 of 4: `Tools/data/` and `Tools/gen/out/`

Read-only review. Built on `01-commits.md` and `02-handoffs.md` (try counts follow review 2). Sizes come from `du`; reference checks come from `grep`. Anything I did not check is marked `unverified`.

## Summary

- `Tools/data/` is 14 GB, but 12 GB is the raw Vicmap DEM. That is source data and never a trim candidate. The rest (about 2 GB) is what we are tidying.
- Almost all of it is gitignored (`.gitignore` line 88 ignores `Tools/data/*`; only four json files are tracked). **Anything deleted from here cannot be recovered from git.** That is the main risk of trimming.
- `relief_out/` is 1,355 MB in 334 entries (220 folders). About 971 MB of it (72%) is outputs of failed tries, dial-sweep sub-runs and Route A/B runs that no code, test or live doc reads.
- Only a handful of paths are read by code: `relief_out/schema/`, `ridges_out/best` and `ridges_out/traced_7_erosion` (test `test_schema.py` runs `separation()` on them), `Tools/unreal/place_heightfield.py` (reads `relief_out/rank5_before`), `relief_out/c3_features` and `relief_out/grampians` (written by live code), and the DEM and four json files.
- Route A leftovers (`sim_out`, `erosion_out`, the rest of `ridges_out`, `forces_out`, `rev2*`, `revise*`, `vision_fix*`, `check6`, `a2_*`/`a3_*` sweeps) total about 130 MB outside `relief_out/`. Only a dead function (`gen/common.py` `load_failures`, never called) points at them.
- Some failed-try folders are embedded as pictures in review docs that are still live (for example `f3_m2_try3`, `f3_on_f4`, `f4_try1`, `f4_try3`). Trim those only together with their doc, or the pictures break.
- The data shows two kinds of tuning. Dial sweeps (A2, `tune/`) wandered: scores went up and down with no trend. Form-by-form tries (form 6) converged on the data gate, but the picture still failed, so the data gate does not predict the verdict.
- Reclaimable (proposal): about 971 MB inside `relief_out/`, about 130 MB outside it, and about 25 MB in `Tools/gen/out/` (tracked, so recoverable). Total about 1.1 GB. Nothing here needs the author's eye for the numbers to survive: gate results live in the handoff docs.

## 1. Inventory outside `relief_out/`

| Path | Size | Made by | Status | What references it |
|---|---|---|---|---|
| `vmelev_dem10m_Geotiff_GDA94_VicGrid/` | 12 GB | Vicmap download (M02) | **live, source data** | Mentioned in Visuals scripts `m03-reading/pictures.py`, `m03-se/neighbours/neighbours.py`; origin of the clip below |
| `grampians_clip_dem10m.tif` (+ `.aux.xml`) | 75 MB | M02 clip | **live** | `landforms/c3.py`, `relief/c3_features.py`, `relief/quilt.py`, `gen/common.py`, `dem_stats.py` |
| `evc_grampians_clip.gpkg` | 44 MB | M02 vegetation clip | **live, source data** (for M06 scatter) | No code reads it; only M02 and M03 docs and the calibration-windows research doc name it. Do not trim |
| `tuning.json`, `check.json`, `window_a_stats.json`, `windows_candidates.json` (+ `window_c3_stats.json`) | 30 KB | `dem_stats.py` (M02/M03 start) | **live** | `landforms/c3.py` (bounds from `tuning.json`), `gen/common.py` and `relief/quilt.py` (`windows_candidates.json`), `ridges/c3ref.py`. First four are git-tracked |
| `landforms_out/` | 196 KB | `landforms/c3.py`, `landforms/check.py` | **live** (regenerable output of live tools) | Written by frozen gate tooling; no reader found |
| `spike_heightfield/` | 41 KB | M03 spike (card 11, 11-19) | **live** (small) | `Tools/unreal/make_heightfield.py` path; `unreal/README.md` calls it the origin of the tracked copies |
| `ridges_out/best`, `ridges_out/traced_7_erosion` | about 2 MB | Route A direct/traced ridges | **live** (test input) | `relief/schema.py` lines 529-530, run by `relief/tests/test_schema.py` (`S.separation()`) |
| `ridges_out/` rest (iter_1..10, traced_1..9, rough1/3, spacing_check, log.md) | about 16 MB | Route A | **stale** | Only dead `ridges/run.py` and the `c3_features.py` line 174 picture (optional, uses `best/heightfield.png`); `iter_10` named in dead `gen/common.py` `FAILURES` |
| `sim_out/` | 88 MB | Route A Landlab sim (12 rounds) | **stale** | `gen/common.py` `FAILURES` (`sim_out/converge/n400`), but `load_failures` has no caller; Kanban and Research docs mention it as history |
| `erosion_out/` | 6.7 MB | Route A custom erosion | **stale** | `gen/common.py` `FAILURES` (dead); `erosion/outputs.py` docstring |
| `forces_out/` | 2.3 MB | Route A forces slice pictures | **stale** | Only Research/Kanban history. (`Tools/forces` code is live; these are old pictures) |
| `rev2/`, `rev2_review/` | 8.3 MB | A2 fix chain review (11-23) | **stale** | Own scripts load `gen/out/*`; one Tools/gen doc names `rev2_review` |
| `revise/`, `revise_review_fix5/` | 0.8 MB | A2 fix 5 review | **stale** | Same |
| `vision_fix4f_r1/r1b/r2/r2b`, `vision_fix9_face/` | 4.1 MB | Vision reviewer (route A2) | **stale** | Briefs in `Tools/gen/out/vision_fix*/reviewer*_brief.md` name them; those briefs are history |
| `check6/` | 52 KB | A2 fix 6 | **stale** | None found |
| `a2_final.log`, `a3_*.log` (10 files) | 44 KB | A2 east-face dial sweep (11-28) | **evidence** | `macro.py` line 51 cites `a3_s35_l32_h50`. `a2_final.log` is the same run as `a3_s35_l32_h50.log` (diff: only the timing line). Keep one |

## 2. Inventory of `relief_out/` by family

Sizes are measured. Classes: **live**, **evidence**, **stale**. "Docs" means non-archive docs under `Resources/Docs`, `Tools/relief`, `Tools/landforms`, `.claude` that name the run (word match, so `unverified` for generic names).

| Family (folders) | Route / form | Try | Size | Class | Why |
|---|---|---|---|---|---|
| `schema/` | Route A schema | n/a | 1 MB | **live** | `relief/schema.py` line 522 (`GEN42_REJECTED`) and `separation.md`; used by `test_schema.py` |
| `grampians/` | current generator default output | n/a | 10 MB | **live** | `generator.py` line 22 `OUT`; `visual_audit.py` line 33 default folder |
| `generator/` | old two-ridge generator (rejected) | n/a | about 10 MB | **live, optional** | `c3_features.py` lines 174, 284 read `generator/seed_42/heightfield.png` if present. Only a comparison picture; `unverified` size |
| `c3_features/` | C3 feature measure | n/a | 4 MB | **live** | `c3_features.py` line 15 `OUT`; 8 docs name it |
| `baseline_d1/` (+ `.sha256`, `_a2_measure.json`) | D1 baseline (11-27) | n/a | 9 MB | **live** | Frozen reference; sha256 file pins its PNGs; 6 docs |
| `baseline_c41975e/` | first hybrid generator | n/a | 9 MB | **evidence** | 3 docs; reference for the pre-quilt-change state |
| `a2_final/` | A2 east face | final | 3 MB | **live** | `test_decouple.py` docstring "byte-identical to the signed-off run"; 19 docs |
| `base_1130/`, `base_2a/`, `base_e1/`, `current_2026-11-30/` | frozen bases for gates | n/a | 45 MB | **live** | Handoff 12-02 says D3 frozen rows compare to `base_2a`; census reads `base_1130`; macro.py line 167 names `base_1130` |
| `e1_m2_try3/` | E1 SE spur, method 2 try 3 | pass | 39 MB with sub-runs (main about 12 MB) | **live** (main only) | The pass; handoff names it |
| `f2a_try1/` | form 2a rills | pass | 13 MB (main) | **live** | The pass; handoff names it |
| `f3_m3_try6/` | form 3 dip valleys, method 3 try 6 | pass | 12 MB (main) | **live** | The pass; gate template doc |
| `f4_m2_try2/` | form 4 west lowland, method 2 try 2 | pass | 12 MB (main) | **live** | The pass; 13 docs |
| `quilt_baseline/`, `quilt_try1/` (+ `_303`, `_d7`) | quilt local pick (ruling 31) | pass | 10 MB + 3 | **live** | Pass; handoff 12-02 names both |
| `f5_try7/` (+ `_303`, `_d7`) | form 5 E2 hill | try 2 pass | 14 MB | **live** | Current default output (handoff 12-02 line 79) |
| `f5_try4/` (+ `_303`, `_d7`) | form 5 try 1 | fail | 14 MB | **evidence** | Gate pair cites it; review embeds pictures |
| `f6_try0_sheets`, `f6_try1..13` (+ `_303`, `_d7`) | form 6 summit crest | m1 t1-t2, m2 t1-t3 | 138 MB | **live** | Another session may be writing `f6_try13`; rule: every `f6_*` is live |
| `f3_m2_try3/` (+ `.log`) | form 3 m2 t3 | fail, escalated | 14 MB | **evidence** | Review embeds 40 images from it; escalation doc |
| `f3_on_f4/` (+ `_d7`) | form 3 re-gate on form 4 | fail | 15 MB | **evidence** | Review embeds 17 images |
| `f4_try1/`, `f4_try3/` (+ `_d7`) | form 4 m1 t1, t3 | fail | 31 MB | **evidence** | Their review docs embed 12 and 9 images. Trim with the docs (review 2 lists them as trim) |
| `rank5_before/`, `rank5_after`, `rank5_after2` | import round trip | n/a | 9 MB | **live** (`rank5_before`) | `unreal/place_heightfield.py` default `EXPORT`. After/after2 are stale (3 docs mention) |
| Sub-runs: `*_a1/a2/a3`, `*_cause`, `*_rerun42*`, `*_run1/run2`, `*_d7`, `*_303`, `*_nov`, `*_off*`, `f4_cc_*`, `f4_m2t2_*`, `f3_try1_a*`, `quilt_probe_run1` of failed or non-gated tries | dial sub-runs and diagnostics | n/a | 445 MB (106 entries) | **stale** | Zero doc and zero code hits for nearly all (see table in section 5). `f3_m2_try2_cause`, `f3_m2_try3_cause` alone are 40 MB of `.npz` |
| Failed mains: `e1_try1..5`, `e1_m2_try1`, `e1_m2_try2`, `f3_try1`, `f3_m2_try1/2/4/5`, `f4_solo`, `f4_try2`, `f4_m2_try1`, `f5_try1,2,3,5,6`, `h1_try1/2`, `q1_blind` | failed tries of E1, forms 3, 4, 5, H1 | fail | 247 MB (35 entries) | **stale** | Gate numbers sit in the handoff docs (plan, `*-data.md`); only names are cited. Note: Visuals folders `m03-e1-try3/4/5` keep the pictures separately |
| Route A / B / old-fix-chain and tool checks: `a2_s*`, `a2t*`, `a3_s*`, `od_*`, `c1_*`, `p1_*`, `r1_*`, `t1_*`, `form1_*`, `form2_*`, `f1_try1`, `f2_try*`, `l1_*`, `w1_*`, `h1`, `review*`, `rev_del*`, `tool_check*`, `run2_negative`, `erosion`, `tune`, `report`, `batch`, `cache`, `audit_dev`, `del_*`, `fixcheck`, `base_options`, `f2b_measure`, `log.md`, loose `.log`/`.json` | A2 dial sweeps (11-27/28), L1, W1 (parked), route B tuning, audit and deletion checks | n/a | 279 MB (120 entries) | **stale** | Mostly 3 MB each. Exceptions to check before cutting: `w1_try1..6` (W1 is parked, patch and scripts are kept in Handoff), `audit_dev` and `review_audit` (20 MB each, 11-27 audit), `rev_del_*` (the audit-deletion proof in fa808c8; `unverified` if still needed as proof) |

Class totals (exclusive, adds to 1,355 MB): live pass and baselines 183, live form 6 138, evidence embedded 63, stale sub-runs 445, stale failed mains 247, stale old routes 279.

## 3. What the data says about measurement

| Loop | Evidence | Verdict |
|---|---|---|
| A2 east-face dial sweep (`a3_*` logs, 11 settings of scarp steepness, floor, crest height) | Gate part B passes 10, 11, 11, 11, 12, 11, 10, 11, 11, 10 of 14 across settings; `5b_bow_m` swings -17.9 to +39.8 m and fails in every run, including the chosen `a3_s35_l32_h50`; `7b` fails in 8 of 10 | **Wandered.** One setting reached 12/14 and was signed off; neighbours one step away lose 1-2 rows, so the pick is a noisy maximum, not a basin. The author's eye closed it, not the measure |
| `relief_out/tune/` (13 iterations, Route B scorer, frozen C3 ranges) | FAIL rows per iteration: 18, 17, 19, 13, 15, 12, 15, 13, 11, 15, 15, 14, 14; `state.json` ends at 19 passing | **Wandered then plateaued** at 11-15 fails. Matches review 1: the score failed its own test the same day |
| `tuning.json`, `check.json`, `window_*_stats.json` | `dem_stats.py` states C3 is the tuning window and A leaves the check band (author 2026-11-18); every later module reads `tuning.json` bounds | **Converged and stable.** A fixed reference, used unchanged for 3 weeks |
| Form 6 data-gate rows over tries (from review 2 table) | D4 fail at try 3, fail at 240 m at try 5, fail 101/202 at try 9, **12/12 at try 12**; the visual gate failed all four | **Data converged, picture did not.** Fits review 2's finding that the data gate only guards. try 12 is "cleanest yet" and still a flat mesa with a ring wall |
| Form 3 (7 gated tries) | Data rows pass or near-pass from try 1 on (rulings 9, 11, 12, 13), visual fails until method 3 | **Data was not predictive.** The picture decided |
| Seed 42 PNG sha256 pin (`baseline_d1.sha256`, test pins) | Repinned each form; test pins match `tmp_path` regeneration, not the folders | **Converged and cheap.** It does not need `relief_out/` to exist |
| `a2_final.log` vs `a3_s35_l32_h50.log` | Identical except the timing line (17 s vs 33 s) | **Reproducible.** Same dials give the same result |

## 4. `relief_out/` try groups

"Keep" = the passing try plus the run a gate cites. Everything else is a trim candidate. For groups marked "embedded" the pictures are used by a review doc, so trim only with the doc.

| Group | Passing try (keep) | Gate-cited, keep | Trim candidates | Size reclaimable |
|---|---|---|---|---|
| E1 SE spur (`e1_*`) | `e1_m2_try3` (main) | `base_e1` | `e1_try1..5` + `_a1-3`, `_rerun42*`, `.log`; `e1_m2_try1`, `e1_m2_try2` and sub-runs; `e1_m2_try3_a1-3`, `_rerun42*` | about 275 MB |
| Form 2a (`f2a_*`, `f2_*`, `f2b_*`) | `f2a_try1` (main) | `base_2a`, `f2a_try1_d7` | `f2a_try1_a1/a2`; `f2_try1/2`, `f2b_measure` | about 15 MB |
| Form 3 (`f3_*`) | `f3_m3_try6` (main + `_d7`) | `f3_m2_try3` (escalated, embedded) | `f3_try1*`, `f3_m2_try1/2/4/5` + `_d7`, `f3_m2_a1/a2/d7`, `f3_m2_try2_a1-3`, `f3_m2_try3_a1-3`, `*_cause` (40 MB), `f3_cause`, `f3_m3_try6_run1/2` | about 215 MB |
| Form 3 re-gate (`f3_on_f4`) | n/a | `f3_on_f4` (embedded in review) | only if its review pair is trimmed (review 2 lists it) | 15 MB, coupled to the doc |
| Form 4 (`f4_*`) | `f4_m2_try2` (main + `_d7`) | `f4_try1`, `f4_try3` (embedded) | `f4_solo*`, `f4_try2`, `f4_m2_try1`, `f4_a1`, `f4_t3_a1-3`, `f4_m2_a1/a2`, `f4_m2t2_a2/_off`, `f4_cc_*`, `f4_off*`, `f4_try3_off` | about 90 MB; `f4_try1` and `f4_try3` another 31 MB if their docs go |
| Quilt (`quilt_*`, `q1_blind`) | `quilt_try1` (+ `_303`, `_d7`) | `quilt_baseline` | `quilt_probe_run1`, `quilt_try1_nov`, `q1_blind` | about 29 MB |
| Form 5 (`f5_*`) | `f5_try7` (+ `_303`, `_d7`) | `f5_try4` (embedded; gate pair) | `f5_try1,2,3,5,6` (8 MB each) | about 40 MB |
| Form 6 (`f6_*`) | none yet | all | none. Treat every `f6_*` as live | 0 |
| H1 and W1 (parked) | n/a | n/a | `h1_try1/2` (19 MB); `w1_try1..6` (18 MB) if the W1 patch and scripts stay in Handoff | about 37 MB |
| A2 sweeps, L1, route B and checks | `a2_final`, `a3_s35_l32_h50` | `baseline_d1`, `l1_west_lowland` (tracked doc cites) | `a2_s*`, `a2t*`, `a3_*` (nine others), `od_*`, `c1/p1/r1/t1_*`, `form1/2_*`, `l1_try3`, `review*`, `rev_del*`, `tool_check*`, `erosion`, `tune`, `report`, `audit_dev`, `del_*` | about 250 MB |

## 5. Trim-candidate size check

Exclusive buckets inside `relief_out/` (from `du -sk`, grouped by name pattern; the awk rules are in the scratchpad `cls.awk`, not in the repo):

| Bucket | Size | Entries |
|---|---|---|
| Sub-runs (stale) | 445 MB | 106 |
| Failed mains (stale) | 247 MB | 35 |
| Old routes and tool checks (stale) | 279 MB | 120 |
| **Stale total** | **971 MB** | **261** |
| Evidence, coupled to live docs | 63 MB | 10 |
| Live (passes, baselines, f6) | 321 MB | 63 |

## Keep as memory (one line per failed idea the data shows, and why)

- Dial sweeps on one macro landform (A2 `a3_*`, 11 settings): the rows traded places and `5b_bow` never passed. Memory: a sweep finds a noisy maximum; only the picture closes it. Keep `a3_s35_l32_h50.log` (identical to `a2_final.log`).
- Route B score loop (`relief_out/tune/`, 18 to 11 to 15 FAIL rows): continuous scoring plus auto search plateaued. Keep `iter_09_table.md` and `state.json` (a few KB), nothing else.
- Route A forward simulation (`sim_out/`, `erosion_out/`): 12 rounds and a custom erosion never gave tors, cliffs or branching valleys. Keep one picture each (`sim_out/converge/converge_pictures.png`, `erosion_out/seed42_gate.png`), about 1 MB.
- Direct and traced ridges (`ridges_out/`): drew cuesta ridges that never read as Grampians. Keep `best/` and `traced_7_erosion` (already live), plus `ridges_out/log.md`.
- Forces slice pictures (`forces_out/`): dip-angle pictures looked like hand-set slabs. Keep one (`forces_dip25_480.jpg`).
- E1 method 1 (`e1_try3..5`): one long E-W band per Seed; memory is the "E-W bar" fault family. Keep one contact sheet in Visuals (already there).
- Form 3 method 2 (`f3_m2_try1..5`, `f3_on_f4`): data rows pass while the picture fails, ending in ruled ribs. Keep `f3_m2_try3` (escalated) and the docs.
- Form 4 method 1 (`f4_try1`, `f4_solo`, `f4_try3`): the quilt re-picks the whole Patch; closed pits from the gully fade. Keep `f4_try1` for its "east moved 40-49 m" picture.
- Form 5 try 4 (`f5_try4`): one height dial cannot fit all Seeds. Keep.
- Form 6 method 1 (`f6_try3`, `f6_try5`) and method 2 tries 1-2 (`f6_try9`, `f6_try12`): shifts that re-roll the whole range; stamped mesa with a ring wall. Keep all while form 6 is open.
- W1 west shoulder (`w1_try1..6`): the quilt re-pick moved the crest. The patch and scripts in Handoff carry it; run data are not needed (`unverified` whether any picture from `w1_try5` or `w1_try3` is cited: Kanban cites both by name).
- Vision-reviewer and fault-finder runs on hillshade crops (`vision_fix*`, `rev2*`, `revise*`): found only 6 of 10 faults real. Keep the verdict docs in `Tools/gen/out/rev2_reviews/` and `vision_fix*/reviewer*_result.md`.

## Trim candidates (path, size, why stale, what references were checked)

Proposal only. **These paths are gitignored, so a delete is permanent.** Move to an external drive first if unsure. References were checked by `grep` over `Tools/relief`, `Tools/gen`, `Tools/landforms`, `Tools/forces`, `Tools/ridges`, `Tools/unreal`, `Tools/dem_stats.py`, the tests, `Resources/Docs` (not `_archive`, not `Retro`) and `.claude`. Word match only, so generic names (`review`, `report`) are excluded from the trim list.

| Path | Size | Why stale | References checked |
|---|---|---|---|
| `relief_out/*_a1`, `*_a2`, `*_a3`, `*_cause`, `*_rerun42*`, `*_run1/2` (about 60 folders) | about 300 MB | Dial and cause sub-runs of tries that are decided | Zero doc and code hits for each (list in scratchpad `refs.txt`). `f3_m2_try2_cause` (18 MB), `f3_m2_try3_cause` (22 MB) have none |
| `relief_out/e1_try1..5`, `e1_m2_try1`, `e1_m2_try2` (mains and `.log`) | about 110 MB | Failed E1 tries; the pass is `e1_m2_try3` | Plan names them; gate numbers live in `m03-review-2026-11-30-e1-*`. No image embeds. Handoff/plan keep the numbers |
| `relief_out/f3_try1`, `f3_m2_try1`, `f3_m2_try2`, `f3_m2_try4`, `f3_m2_try5` (+ `_d7`) | about 75 MB | Failed form 3 method 2 tries | Their review docs do not embed `relief_out` images (embedded list: `f3_m2_try3`, `f3_on_f4`, `f4_*`, `f5_try4/7`, `f6_*`, `quilt_try1`) |
| `relief_out/f4_solo*`, `f4_try2`, `f4_m2_try1`, `f4_off*`, `f4_cc_*`, `f4_m2_off`, `f4_try3_off` | about 55 MB | Failed or diagnostic form 4 runs | None embed |
| `relief_out/f5_try1,2,3,5,6` | 40 MB | Form 5 tries before the gated `try4` and `try7`. Handoff line 141 ("brief to `f5_try1`") is old queue text, form 5 has passed | Handoff 12-02 lines 79, 141 only |
| `relief_out/quilt_probe_run1`, `quilt_try1_nov`, `q1_blind` | 29 MB | Probes of the quilt pick | Zero hits for `quilt_probe_run1`; `q1_blind` 2 docs (history) |
| `relief_out/h1_try1/2`, `w1_try1..6` | 37 MB | H1 reverted, W1 parked | Kanban names `w1_try3,5` in text only; keep if the author wants W1 pictures |
| `relief_out/a2_s*`, `a2t*`, `a3_s*` (nine, not `a3_s35_l32_h50`), `od_*`, `a2*_a2_measure.json` | about 60 MB | A2 sweep outputs; the log files give the numbers | Cited only by A2 review docs and `macro.py` line 51, which names the kept `a3_s35_l32_h50` |
| `relief_out/c1_*`, `p1_*`, `r1_*`, `t1_*`, `form1_*`, `form2_*`, `f1_try1`, `f2_try*`, `l1_try3`, `review_*`, `tool_check*`, `run2_negative`, `rank5_after*`, `del_*`, `fixcheck` | about 70 MB | Route A2 and L1 era runs, review scratch | 1 to 4 doc mentions each, all in old handoffs |
| `relief_out/erosion/`, `tune/`, `report/`, `review/`, `batch/`, `cache/`, `audit_dev/`, `review_audit/`, `review_tooling/`, `rev_del_*` | about 90 MB | Route A and B tuning, audit scratch | `gen/common.py` `FAILURES` names `relief_out/erosion/seed_42/z_eroded.npy` but `load_failures` has no caller (grep); keep `tune/state.json` and `iter_09_table.md` first. `rev_del_*` proves fa808c8 deletion: `unverified` if still wanted |
| `ridges_out/` except `best`, `traced_7_erosion`, `log.md` | about 16 MB | Route A | `schema.py` reads only `best`, `traced_7_erosion` |
| `sim_out/` (keep `converge/converge_pictures.png`) | about 87 MB | Route A sim | `gen/common.py` dead function; docs history only |
| `erosion_out/` (keep `seed42_gate.png`) | about 6 MB | Route A erosion | same |
| `forces_out/` (keep `forces_dip25_480.jpg`) | about 2 MB | Route A forces pictures | none in code |
| `rev2/`, `rev2_review/`, `revise/`, `revise_review_fix5/`, `vision_fix4f_*`, `vision_fix9_face/`, `check6/` | about 13 MB | A2 fix-chain review scratch | Verdict docs are tracked under `Tools/gen/out/`; the data folders are only named in briefs |
| `Tools/gen/out/` (fix1-14 `*_gate.json`, `*_range.png`, `*_z.npy`; `s14_*`; `zones_*`; `relief_step5_*`; `vision_fix*`; `rev2_reviews`) | about 24 MB, 143 tracked files | Superseded fix-chain outputs. **Tracked, so recoverable from git** | No Tools code reads it; only `Tools/data/rev2_review/*.py` scratch scripts load `gen/out/fix6/7*`. Keep `reference_stats.json`; `score_test.json` has uncommitted edits (leave it) |

Total reclaimable: about 971 MB in `relief_out/`, about 130 MB in other `Tools/data/` folders, about 24 MB tracked in `Tools/gen/out/`. About 1.1 GB, of which 24 MB is git-recoverable.

## Live, do not trim

| Path | Why live |
|---|---|
| `vmelev_dem10m_Geotiff_GDA94_VicGrid/` | Raw source data |
| `grampians_clip_dem10m.tif` (+ `.aux.xml`) | Read by `c3.py`, `c3_features.py`, `quilt.py`, `common.py`, `dem_stats.py` |
| `evc_grampians_clip.gpkg` | Source data for vegetation (M06); no code reads it yet |
| `tuning.json`, `check.json`, `window_*_stats.json`, `windows_candidates.json` | Read by `c3.py`, `common.py`, `quilt.py`, `ridges/c3ref.py` |
| `landforms_out/` | Written by the frozen gate tooling |
| `spike_heightfield/` | Origin of tracked `Tools/unreal` scripts |
| `ridges_out/best`, `ridges_out/traced_7_erosion` | `schema.py` 529-530, run by `test_schema.py` |
| `relief_out/schema/` | `schema.py` line 522, `test_schema.py` |
| `relief_out/grampians/`, `generator/`, `c3_features/` | Default output folder, optional comparison, feature output |
| `relief_out/base_1130`, `base_2a`, `base_e1`, `current_2026-11-30`, `baseline_d1` (+ `.sha256`), `baseline_c41975e`, `a2_final`, `a3_s35_l32_h50` | Frozen bases and signed-off references (`test_decouple.py`, D3 rows, `macro.py`) |
| `relief_out/e1_m2_try3`, `f2a_try1`, `f3_m3_try6`, `f4_m2_try2`, `quilt_baseline`, `quilt_try1` (+ `_303`, `_d7`), `f5_try7` (+ `_303`, `_d7`) | Newest passing run of each form; `f5_try7` is the current default |
| `relief_out/f6_*` (all, including `f6_try13` which may be mid-write) | Open form 6 |
| `relief_out/rank5_before/` | `Tools/unreal/place_heightfield.py` default `EXPORT` |
| `relief_out/f3_m2_try3`, `f3_on_f4`, `f4_try1`, `f4_try3`, `f5_try4` | Embedded pictures in kept review docs. Trim only with the docs |

## Check run and reads

- `du -sk` and `du -sh` over `Tools/data` and `relief_out` (total 1,355 MB across 334 entries); `ls` of each folder.
- `grep` of Tools code and tests for every data path name (`relief_out`, `ridges_out`, `sim_out`, `erosion_out`, `forces_out`, `landforms_out`, `rev2`, `revise`, `vision_fix`, `check6`, `spike_heightfield`, json names, DEM names). Found: `schema.py` 522/529/530, `test_schema.py`, `c3_features.py` 174/284, `gen/common.py` 46-49 (dead `load_failures`, no caller), `unreal/place_heightfield.py` 7, `generator.py`, `run.py`, `visual_audit.py`, `quilt.py`, `landforms/c3.py`, `dem_stats.py`. Test pins regenerate into `tmp_path`, not the data folders.
- Doc references: a word match of 246 distinct names in 306 doc and code files. Embedded-picture check: `grep` for `](...relief_out/<run>/...)` in docs (list in section 4).
- Logs read in full: `a3_s35_l32_h50.log`; fields extracted from all 11 `a2/a3` logs; `diff` of `a2_final.log` against `a3_s35_l32_h50.log`. `tune/iter_*_table.md` counted for FAIL rows.
- Not done: no run of `test_schema.py` (`unverified` that it passes today); no image opened; I did not read any `.npz` or raster; the size of `relief_out/generator` is a guess; `sim_out` and `ridges_out` subfolders were not opened beyond name and size.
- No file other than this one was created or changed; scratch files are in `/tmp/x` (outside the repo).
