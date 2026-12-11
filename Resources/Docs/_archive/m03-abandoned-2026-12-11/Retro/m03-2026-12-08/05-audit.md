# M03 retro, review 5 of 5: independent audit of reviews 1-4

Read-only audit. I checked the four reviews against git, the files, the data folders and an import test. I did not use their reasoning as evidence. Anything I could not check is marked `unverified`.

## Summary

- **For memory, the retro can mostly be trusted.** The story is right: three routes, and the hybrid generator (route C) works. Forms 1-5 pass, form 6 is stuck, and the fresh reviewer changed real outcomes. 23 of 37 claims I checked hold up. 13 are wrong and 1 is unsupported, plus one sub-claim. Most errors are counts or labels, but a few change the lessons (see "Harness verdict corrections").
- **Don't use the retro's trim lists as written: 14 entries would break something or lose something for good.** The worst are three code or data paths that live code still uses:
  - `relief_out/run2_negative` is read by `visual_audit.py` and its test.
  - `relief/schema.py` is imported by the generator's own check step.
  - `Tools/ridges/model.py`, `run.py`, `traced.py` and `Tools/erosion/` are pulled in by modules everyone agreed to keep.
- **Two live tools sit in untracked folders that the reviews call history.** `Visuals/m03-se/hillshade_plain.py` is the picture spec that `VALIDATION.md` names for the visual gate. `Visuals/m03-census-1130` holds the sheets the form 7-9 cards point to.
- **Many trim candidates are untracked, not only `Tools/data/`.** Several Handoff docs, the W1 patch and scripts, and the `m03-se` pictures are untracked too, so deleting them is permanent.
- **"It's never the harness" is wrong, but so is the reviews' fix of it.** The reviews blame rule text. The record also shows behaviour:
  - Agents found the frozen quilt was the cause on 11-28, but passed on "don't edit `quilt.py`" for 4 days. The rule itself allowed edits with the author's sign-off.
  - Agents logged the user's own 60 KB image hook as a tool limit. They never asked to raise it, though it capped what the deciding gate could see.
  - The standing-rulings block lost the author's "crest breaking up into multiple peaks" ruling. Form 6, the crest form, is the one now stuck.
- **Use the corrected lists at the end, not the ones in reviews 1-4.**

## 1. Spot-check of facts (37 claims)

C = confirmed, W = wrong, U = unsupported.

| # | Review | Claim | Verdict | Evidence |
|---|---|---|---|---|
| 1 | 1 | 46 commits, 11-11 to 12-01, last 9d5747e | C | `git log` (46) |
| 2 | 1 | fa808c8 deleted 89 files | C | `git show --diff-filter=D` (89) |
| 3 | 1 | 12 calibration round JSONs still tracked | C | `git ls-files Tools/calibrate/rounds` (12) |
| 4 | 1 | Reviewers failed fixes 8, 9, 10 | C | 2187996 body: "8 rounds 1-2 FAIL, 9 round 1 FAIL, 10 round 1 FAIL" (5c not checked) |
| 5 | 1 | Session image cap of 40 blocked reviewers (5f0ac09) | C | 5f0ac09 body; `~/.claude/hooks/guard-images.cjs` lines 16, 19 (60 KB, 40) |
| 6 | 1 | `Tools/erosion` has no live importer; `ridges/model, run, traced` are dead (only the test imports them) | **W** | `spacing_check.py` imports `.model`, `.run`, `.traced`; `pictures.py` imports `.model`; `ridges/run.py` imports `erosion.outputs`. Import test: `import ridges.spacing_check, relief.c3_features` loads `erosion.model`, `erosion.outputs`, `ridges.model/run/traced` |
| 7 | 1 | Form 5 took "4 to 7" tries | **W** as tries | 2 gated tries (plan lines 800-815). 7 builder runs (`f5_try1-7`). Review 1 counted runs |
| 8 | 1 | ARCHITECTURE §2.1 has "needs author sign-off" on E1 and forms 3, 4, 5 | C | ARCHITECTURE lines 55-58 (4 rows) |
| 9 | 2 | Form 6: 4 gated tries; `f6_try13` is try 3 of method 2 and is "running" | C / **U** | Plan lines 824-882 confirm the count. "Running" is unverified: `f6_try13` was last written 12-06 15:21 and has no gate docs |
| 10 | 2 | E1: 6 tries, 5 gated | C | Plan lines 87-206 |
| 11 | 2 | Form 3: 7 gated tries | C | Plan lines 282-724 |
| 12 | 2 | 38 numbered rulings | C | Plan headings; ruling 38 at line 872 |
| 13 | 2, 4 | "In all 7 cases where the gates disagreed, the orchestrator sided with the picture" | **W** | E1 m2 try 2: data FAIL, visual PASS, ruled FAIL on the data row (plan lines 156-171). Review 2's own table has 8 rows, and that one went with the data |
| 14 | 2 | "6 of 8 stall calls led to a real method change" | **U** | The summary's list (form 4 m2, form 6 m2) doesn't match its table. Form 4 m2 came from the budget running out (ruling 22), not a stall. After the form 3 escalation, method 2 ran 2 more failed tries |
| 15 | 2 | The form 6 pause was the weekly usage limit | C | Handoff 12-02 line 103: "f6_try3 gates died at the weekly limit" |
| 16 | 2 | The "crest breaking up into multiple peaks" ruling was dropped from the standing block | C | Only in `m03-handoff-2026-11-28b.md` line 38. Absent from `VALIDATION.md` and the f6 card |
| 17 | 2 | Docs named `…-12-02-…` have file times of 1 Dec | C | `ls` times 12-01 06:33 to 11:48 |
| 18 | 2 | Handoff holds "91 docs, 2 patches, 3 script folders" | **W** | 87 `.md` at top level, 3 patches, 3 folders. 91 is the tracked-file count including subfolders |
| 19 | 3 | `relief_out` is 1,355 MB in 334 entries (220 folders) | C | `du -sm` 1356, `ls` 334, 220 folders |
| 20 | 3 | `.gitignore` line 88 ignores `Tools/data/*`; 4 JSON files tracked | C | `.gitignore` 88-92; `git ls-files Tools/data` |
| 21 | 3 | `a2_final.log` equals `a3_s35_l32_h50.log` except the timing line | C | `diff`: only line 2 (17 s vs 33 s) |
| 22 | 3 | `relief_out/tune/` is the Route B scorer loop and "matches review 1" | **W** | FAIL counts are right (18…14). But the folder is dated 11-19, before the 11-23 brief, and holds schema-row tables. It is a route A schema-tuning loop |
| 23 | 3 | "Only a handful of paths are read by code" (its list) | **W** | Leaves out `relief_out/run2_negative`. `visual_audit.py` line 528 reads it for negative controls, through `build()` and `tests/test_visual_audit.py` |
| 24 | 3 | `relief_out/generator/` is about 10 MB | **W** | 520 KB |
| 25 | 3 | The list of runs embedded in docs | C | `grep ](…relief_out/<run>` gives the same 12 runs |
| 26 | 3 | Memory line: "vision-reviewer and fault-finder runs found only 6 of 10" | **W** | The finder got 6 of 10. The vision reviewer got 9 of 10 (98353d6) |
| 27 | 4 | Kanban: "1 of 20 M03 cards verified, 8 ready-to-test"; M01+M02 = 23 | **W** | 18 M03 cards: 1 verified, 6 ready-to-test, 2 in progress, 9 backlog. M01+M02 = 24 |
| 28 | 4 | 18 test files, 59 test functions | **W** (half) | 18 files is right; `def test` count is 73 |
| 29 | 4 | Visuals: 474 files, 56 MB | C | `find`, `du` |
| 30 | 4 | `Plan.md` "Terrain method" still describes the Landlab brief | C | `Plan.md` line 38 |
| 31 | 4 | `.claude/delegate-dirs.json` does not exist | C | `ls .claude` |
| 32 | 4 | `schema.py` is "Route A code kept alive only by the tests" | **W** | `generator.main` → `grampians_check.validate` → `gen.score` → `relief.tracers` → `relief.schema`. Every generator run imports it |
| 33 | 4 | ARCHITECTURE has 5 "needs author sign-off" rows | **W** | 4 (see #8) |
| 34 | 4 | Proposed change: "add a cap on tries per method (for example 3)" | **W** | Already in `VALIDATION.md` line 83: "at most 3 tries per method" |
| 35 | 3 | Route A data is named only by the dead `load_failures` | C | `grep`: `FAILURES` and `load_failures` have no caller |
| 36 | 2 | Census: Seed 42 scored 2/5/4; Seeds 101 and 202 scored 0/5/6 | C | `m03-review-2026-11-30-three-seed-census.md` summary. "Overfit" is the reviews' word, not the census's |
| 37 | 1 | ruling 30 lifted the quilt freeze; ARCHITECTURE strikes guardrail 4 | C | Plan lines 763-776; ARCHITECTURE line 66 |

Tally: **23 confirmed, 13 wrong, 1 unsupported** (#14). One more sub-claim is unsupported: the "running" part of #9, whose try count is confirmed.

## 2. Unsafe trims (14)

These are entries from reviews 1-4 that would break code, tests or live docs, or would permanently delete live material. "Permanent" means gitignored or untracked.

| # | Candidate (review) | Why unsafe | Permanent? |
|---|---|---|---|
| U1 | `Tools/data/relief_out/run2_negative/` (3, old-routes bucket) | `visual_audit.controls()` loads it, and `build()` and `test_visual_audit.py` use it (`test_json_matches_code`, `test_aimed_control_fails[1b_resteepen_deg]`). Deleting it changes the frozen audit or fails the test | yes |
| U2 | `Tools/relief/schema.py` + `tests/test_schema.py` (4) | `schema.py` is imported by `tracers.py` and `gen/score.py`, which every generator run uses | no (tracked) |
| U3 | `Tools/ridges/model.py`, `run.py`, `traced.py`, `tests/test_ridges.py` (1) | The kept `spacing_check.py` and `pictures.py` import them. `c3_features.py` (live) uses `pictures`. Only `test_ridges.py` alone is removable | no |
| U4 | `Tools/erosion/` (1) | `ridges/run.py` imports `erosion.outputs` and `erosion.model`. The chain `schema.channels()` → `spacing_check` → `run` → `erosion` is what `test_schema` runs | no |
| U5 | `Visuals/m03-census-1130/` (4) | Embedded in the live `m03-census-2026-11-30.md` (form 7-9 order) and named as box sheets by the f7, f8 and f9 cards and the plan | no |
| U6 | `Visuals/m03-se/` (4, "keep a few") | `VALIDATION.md` §3 names `m03-se/hillshade_plain.py` as the visual-gate picture spec, and §2 names `m03-se/neighbours/neighbours.py`. The folder is untracked | **yes** |
| U7 | `Tools/gen/out/` (1, 3) | No code reads it. But the live M03 epic card embeds `gen/out/vision_fix4f_hill/00_whole_patch.jpg` and names about 10 other pictures in it. Fix the card's links before moving it | no |
| U8 | `relief_out/quilt_try1_nov` (3) | `quilt_try1/gate_cut_pits.py` (the kept quilt-pass gate, needed for the `quilt-roughness` re-gate) loads it | yes |
| U9 | `relief_out/l1_try3` (3) | The author signed off this L1 run (992222d). `macro.py` line 59 says its face dials were fitted to it. The export-contract card (untested) byte-checks it | yes |
| U10 | `relief_out/rank5_after`, `rank5_after2` (3) | Proof for step 5 of the export-contract card, which is `ready-to-test`, not yet tested, and live for M03b | yes |
| U11 | `relief_out/f5_try6` (3, in "f5_try1,2,3,5,6") | `macro.py` lines 207-219 cite `f5_try6` as the fit source for the live dials `HILL_LONG_M`, `HILL_TAIL` and `HILL_CALM` | yes |
| U12 | Untracked Handoff items on review 2's list: `m03-orchestration-handoff-2026-11-30.md`, `m03-se-handoff-2026-11-30.md`, `m03-w1-handoff-2026-11-28.md`, `m03-review-2026-11-28-forms-census.md`, `m03-review-2026-11-30-three-seed-census.md`, `m03-review-2026-11-30-reviewer.md`, `m03-diag-2026-11-30-floor-stripes.md`, `m03-w1-west-top-try4.patch` | Untracked and written by other sessions (project rule: ask first). The W1 handoff is the only account of W1's tries. Commit them, then archive. Don't delete | **yes** |
| U13 | `Content/Spikes/HeightfieldImport/` (1) | `.umap` and `.uasset` files may only change through the unreal MCP. `Tools/unreal/place_heightfield.py` writes into `/Game/Spikes/HeightfieldImport`. This is not a file-level trim | n/a |
| U14 | `Visuals/m03-r1-ravine/` (4) | Untracked, and the grampians-generator card links it. Review 4 itself said "check first". The ravine outcome is `unverified` | **yes** |

Lower-risk cautions (not counted):
- Moving `Research/…deformation-research.md` breaks a citation in live `Tools/forces/model.py`, the provenance of the macro strata.
- Review 2's tracked per-try docs are linked from the plan, which is the only full log. Archive them, don't delete.
- Review 3 says "gate numbers live in the handoff docs". Several of those docs are untracked (U12), so the numbers have no safe home until they are committed.

## 3. Contradictions resolved

| Topic | Versions | Which is right |
|---|---|---|
| Tries per form (1 vs 2) | Review 1: E1 ~5, F3 6, F5 4-7, F6 12+. Review 2: E1 6 (5 gated), F3 7, F5 2, F6 4 | **Review 2, for gated tries.** Review 1 counted builder runs. Both units matter: runs are the cost. Main runs per form: 2a 3, E1 8, F3 8, F4 6, F5 7, F6 12 (`f6_try1-13`, no `try6`). By either unit, the count is not falling |
| Form 6 "uncommitted a week" (1) vs "4-day usage-limit pause" (2) | | **Review 2** (handoff 12-02 line 103). The code is still uncommitted as of today: `generator.py` and `macro.py` modified, `test_crest.py` untracked |
| `schema.py`: live (1) vs trim (4) | | **Review 1** on `schema.py`. But review 1 was wrong about `ridges/*` and `erosion` (U3, U4) |
| `f4_try1`: trim its review pair (2) vs keep its data for the picture (3) | | Couple them. The review embeds 12 images from that run, and `test_west_lowland.py` cites the gate. Keep both, or archive both together |
| Picture beat data "in all 7" (2 summary, 4) vs review 2's table | | **The table.** 8 disagreements. The orchestrator went with the data once (E1 m2 try 2), and two rows were "both partly" |
| "Unattended" hurt (4, §6c) vs "orchestrator era is unattended" (4, §6f) | | **§6f.** `VALIDATION.md` line 5 keeps the author out of granular calls. Only the method text in CLAUDE.md and the memory (score, auto search, top-20 sheet) is stale |
| `tune/` is route B (3) vs route A | | **Route A** (11-19 schema rows) |
| Vision reviewer 6/10 (3) vs 9/10 (1) | | **Review 1.** The finder got 6 of 10; the vision reviewer got 9 of 10 |
| "Needs sign-off" rows: 4 (1) vs 5 (4) | | **4** |

## 4. Harness verdict corrections

| Review claim | Correction | Status |
|---|---|---|
| "quilt.py is frozen" was the biggest cost, and it "came from the harness's own text, not the AI's behaviour" (2, 4) | Half right. The 11-24 rule read "Frozen: no edits without author sign-off". So it had an exit. On 11-28 the W1 handoff named the frozen quilt as the cause (line 6), then told the next agent "Don't edit `quilt.py`; it is frozen" (line 54). Nobody asked for the sign-off. Form 3 method 2 and form 4 method 1 ran on pick-old patches until an author side session forced ruling 30 on 12-02. The cost is the rule plus agents treating its exit as closed. Whether "ask only about visible choices / at most 3 questions" discouraged asking is `unverified` | corrected |
| "Seed 42 only" hurt; it caused overfit (2, 4) | The author gave this ruling several times. It had a planned exit ("until the author says…"), and the exit fired on 11-30 at the author's request. The evidence is one census: 2 "close" on Seed 42 vs 0 on 101 and 202. The crest misfit on 101 and 202 is strike variance (15° and 25°), which may be Seed spread, not tuning. The note is stale now. "Hurt" is not shown | unsupported |
| Image cap: "hurt then, probably neutral now" (4) | Still live. The plan logs it as "Read tool refuses images over ~60 KB" (line 54), but it is the user's own hook. Gate sheets were cut to 300 px, roughly 13 m per pixel on 4 km. That matches the reviewers' "cannot see under 10-15 m". The visual gate is the one that decides, and no one raised the limit | corrected |
| Fresh reviewer "helped, strongly", no cost given (4) | It did help: it changed outcomes (#4, #13 and the D5 detrend). The cost the reviews skip: two gates per try (haiku data, opus visual) used up the weekly limit and paused form 6 for 4 days. Builder runs are fast (`f6_try10`-`f6_try13` were written 14:53-15:21 on 12-06). The slow part of the loop is gating, not generation, so memory `terrain-loop-speed` "not met" points at the wrong stage | added |
| Standing-ruling blocks "helped" (4) | The rule is good, but carrying it out failed once in a way that matters. The pruning into `VALIDATION.md` dropped "crest breaking up into multiple peaks". Form 6 fails as a dome, then as a ringed mesa, and its card doesn't carry that ruling | corrected |
| "Not the harness: tries follow coupling, not rule load" (2, 4) | Untested. No one compared forms. Coupling is partly the architecture the freeze kept in place. And after the local pick (ruling 31), form 6 still had quilt re-pick bars and pits (plan line 866). Treat it as a hypothesis | unsupported |
| `dont-reimport-legacy-gates` is "contradicted" and should be dropped (4) | Its intent, no human gate and the author not babysitting, is what `VALIDATION.md` does today with fresh AI gates. Rewrite its method lines; don't drop its intent | corrected |
| Add a tries-per-method cap (4) | Already in `VALIDATION.md` line 83 | wrong |
| Rulings make the gate "the picture plus near-misses" (1, 2) | Agreed. One addition: measures were re-based after results came in (D4 ±30 %, outside zone 900 m → 1.5 km, the form 6 locality). How many of the ~10 re-readings a fresh agent reviewed is `unverified`. The rule "the builder doesn't grade its own test" doesn't clearly cover the orchestrator's own rulings | added |

Net: the harness did cost tries. The quilt freeze, the image hook and the lost crest ruling each sit where rule text meets agent behaviour. In each case the agents treated a rule as fixed and didn't escalate it.

## 5. Gaps no review caught

- **Live code and tools were on the trim lists** (U1-U4, U6). None of the reviews ran an import check.
- **Live gate tooling lives in an untracked picture folder** (`Visuals/m03-se/*.py`, also `m03-reading/pictures.py`). Losing the working tree would lose the visual-gate spec.
- **Single-copy risk:** form 6 code (`generator.py`, `macro.py` diffs, `test_crest.py`, `tests/crest_row.py`) and about 20 Handoff, Kanban and Research docs are untracked or uncommitted. The last commit was 12-01.
- **The cost unit:** every review counted tries, but each try has "a budget of 3 runs" (plan line 878). Runs per form are the real cost, and form 6 is at 12 runs.
- **Agents mislabelled harness limits as tool limits** ("Read tool refuses…"). Mislabelling hides them from any audit of the harness.
- **No review ran the test suite**, and this audit was told not to. Whether `test_schema` and `test_visual_audit` pass today is `unverified`.
- **The data gate passed a fault:** form 6 try 12 passed D4 12/12 *because* the ring wall added the relief (plan line 875). Review 2 notes this. The lesson for memory is that a band measure rewards a wrong shape that has the right amount of relief.
- I found no major success that the reviews missed.

## 6. Trim list (safe, corrected and merged)

`Tools/data/` is gitignored, so copy anything you cut to an external drive first. Each folder below had no reader in code, tests, `.claude/` or live docs (word-match `grep`, plus a scan of scripts inside the kept run folders).

- `Tools/data/sim_out/`: keep `converge/converge_pictures.png`.
- `Tools/data/erosion_out/`: keep `seed42_gate.png`.
- `Tools/data/forces_out/`: keep one dip picture.
- `Tools/data/` folders `rev2/`, `rev2_review/`, `revise/`, `revise_review_fix5/`, `vision_fix4f_r1`, `vision_fix4f_r1b`, `vision_fix4f_r2`, `vision_fix4f_r2b`, `vision_fix9_face/` and `check6/`.
- `Tools/data/` logs: the nine `a3_*.log` other than `a3_s35_l32_h50.log`, plus `a2_final.log` (a duplicate of `a3_s35_l32_h50.log`).
- `Tools/data/ridges_out/`: everything except `best/`, `traced_7_erosion/` and `log.md`.
- `relief_out` sub-runs of decided tries: `*_a1`, `*_a2`, `*_a3`, `*_rerun42*`, `*_cause`, `f3_cause`, `f3_m3_try6_run1`, `f3_m3_try6_run2`, `f4_cc_*`, `f4_off*`, `f4_m2_off`, `f4_m2t2_*`, `f4_try3_off`, and the `_d7` runs of failed tries.
- `relief_out` failed mains: `e1_try1` to `e1_try5`, `e1_m2_try1`, `e1_m2_try2`, `f3_try1`, `f3_m2_try1`, `f3_m2_try2`, `f3_m2_try4`, `f3_m2_try5`, `f4_solo`, `f4_try2`, `f4_m2_try1`, `f5_try1`, `f5_try2`, `f5_try3`, `f5_try5`, `h1_try1`, `h1_try2`, `q1_blind` and `quilt_probe_run1`. Keep `f5_try6` (U11).
- `relief_out` old route and scratch: `a2_s*`, `a2t*`, the `a3_s*` runs other than `a3_s35_l32_h50`, `od_*`, `c1_*`, `p1_*`, `r1_*`, `t1_*`, `form1_*`, `form2_*`, `f1_try1`, `f2_try*`, `tool_check*`, `del_*`, `fixcheck`, `erosion/`, `report/`, `batch/`, `cache/` (empty), `audit_dev/`, `review_audit/` and `review_tooling/`.
  - From `tune/`, keep `state.json` and `iter_09_table.md`.
  - Keep `rev_del_*` until the author says the fa808c8 proof isn't needed.
- `relief_out/w1_try1` to `w1_try6`: only if the author doesn't want W1 pictures. The card names `w1_try3` and `w1_try5`.
- `Tools/calibrate/`: tracked, so it can be recovered from git.
- `Tools/ridges/tests/test_ridges.py`: only this test, not the modules (U3).
- `Tools/gen/out/`: only after the M03 epic card's links are repointed or the named pictures are kept (U7). Keep `vision_fix*/reviewer*_result.md`, `rev2_reviews/` and `score_test.json` (another session's edits).
- Tracked superseded Handoff docs from review 2's list: move them to `_archive/`, don't delete. Commit the untracked ones first (U12).
- Failed-try docs and their Visuals (`m03-e1-try3`, `m03-e1-try4`, `m03-e1-m2-try2`, `m03-f3-try4`) go together with their review docs. `m03-relief*`, `m03a-status` and `m03-methods` have no live link.
  - `m03-hybrid-quilt-round*`, `m03-phase2-run*` and `m03-form2-*` are linked from the grampians-generator card, so fix the links when they move.
- Route A Research docs: move them to `_archive/` (tracked), but keep `deformation-research` or update the citation in `forces/model.py`.

## 7. Keep as memory (corrected and merged, one line each)

1. **Landlab forward sim:** 12 rounds with a placeholder K gave no tors, cliffs or branching valleys. Don't retry without a real K.
2. **Custom erosion and direct or traced ridges:** neither reached author sign-off. Their code survives only as helpers that live modules import.
3. **Hand-pinned generator with fix chain 1-14:** piling dials on map-pinned shapes; fixes 2, 3 and 10 stalled. Map pins are now banned (guardrail 1).
4. **Schema-row tuning loop (`tune/`, 11-19):** FAIL rows went 18 → 11 → 15 over 13 iterations. That is a noisy optimum, not convergence.
5. **Route B score plus auto search:** the score ranked a known-bad field above real windows (margin −1.21). Don't build a search on it.
6. **Landlab hardness stages 1 and 4:** flat-top artefact.
7. **Hillshade fault finder:** 6 of 10 faults real, stalled twice. The vision reviewer (9 of 10) survives as `gate_sheet` plus a fresh reviewer.
8. **Box-median statistics and the profile band as a pass:** they matched while the picture was wrong. A plain ridge passes the profile band.
9. **Dial sweeps on one landform (A2):** rows trade places and `5b_bow` never passed. The picture closed it, not the sweep.
10. **Batching forms (round 5 changed six at once):** no one could tell which change hurt. Hence one landform per run.
11. **Seed 42 phase:** the 11-30 census found Seed 42 best and 101 and 202 with none close. The direction is plausible; the size is `unverified`.
12. **H1 outlier room:** the numbers said better; the author's eye saw no change.
13. **W1 west shoulder:** 6 tries, and the quilt re-pick moved the crest. Parked; resume from the try 6 patch.
14. **Frozen quilt plus pick-old patches:** the texture described ground that no longer existed. The cause was known 11-28, but the freeze's sign-off exit wasn't used until the author forced it on 12-02.
15. **Global quilt pick:** a macro change moved detail by up to 85 m across the Patch. The local pick cut the reach to about 1.5 km, but still re-picks inside it.
16. **Periodic or row-wise shapes** (combs, ribs, ladders, E-W bars) keep coming back. Soft, single, Seed-placed shapes fixed every form that passed.
17. **E1 method 1 (an evenly spaced spur field):** long E-W bands, with edits reaching far outside the box.
18. **E1 method 2 try 1:** narrow tongues vanish under the 120 m blur, so add height after the blur.
19. **Form 3 gully field and analytic V cuts:** ribs, then grooves, then slashes. Changing dials swaps one fault for another.
20. **Form 3 valley-keyed quilt pick:** under 1 % texture change. C3's blotchiness is shape at 100-300 m.
21. **Form 4 gully fade and carried detail:** closed basins up to 45 m deep, and E-W streaks.
22. **Form 5 height above floor:** one dial can't fit every Seed. Prominence above the col works.
23. **Form 6 attempts:** the per-row crest shift, crest as the face's lip, the radial dome and the ringed mesa all failed (rulings 35-38). The author's dropped "crest breaks into multiple peaks" ruling applies here.
24. **Regional D3 rows as pass/fail:** `block_tilt` flips from 12.2 to 16.8 on a 1° bearing shift.
25. **D4 bands as a judge:** they passed hummocks as spurs and passed the form 6 ring wall 12/12. Use them as diagnostics only.
26. **D5's first version (linear detrend)** was blind to the comb, and a reviewer caught it.
27. **Builder-written form tests** were weak twice: one counted 5 m as a cut, and a macro-only east test missed the export re-pick.
28. **Measures re-based after results** (D4 ±30 %, outside zone 900 m → 1.5 km, the form 6 locality): the gate drifts toward the run.
29. **The 60 KB image hook** forced 300 px gate sheets, about 13 m per pixel, so reviewers can't see under about 10-15 m. Agents logged it as a tool limit and never raised it.
30. **Standing rulings pruned during a move** can drop a live instruction (the crest-peaks ruling).
31. **The 15-image cap and "never guess" (Autopsy):** the AI looked less and asked more.
32. **The GeminiReview snapshot** (11-23 pure-seed generator): 8-10 of 21 rows per Seed. Hypsometry read 1.77 on every Seed, so that measure is suspect (`unverified`).
33. **Trusting rule text as fixed:** three of the costs above lasted until the author stepped in. None of the reviews or handoffs flagged a stale rule unprompted.

## Check run and reads

- Read reviews 1-4 in full.
- `git log`, `git show` (fa808c8, 2187996, 5f0ac09, c41975e's ARCHITECTURE), `git ls-files`, `git status --untracked-files=all`.
- `du` and `ls` of `Tools/data` and `relief_out`; `diff` of the two A2 logs; FAIL counts in `tune/iter_*`.
- `grep` across `Tools/` (excluding `.venv`), `Resources/`, `.claude/` and `CLAUDE.md` for every trim path and run name, including scripts inside kept run folders. Embedded-image grep for `relief_out`, `gen/out` and `Visuals/` paths.
- Import check, read-only (`python -B -c "import ridges.spacing_check, relief.c3_features"`). It loads `erosion.model`, `erosion.outputs`, `ridges.model`, `ridges.run` and `ridges.traced`.
- Read in part: the plan (headings, plus lines 50-58, 150-200, 282-287, 763-777, 800-816 and 866-882); handoff 12-02 (grep); the W1 handoff (grep); the three-Seed census (lines 1-30); ARCHITECTURE (lines 34-78); VALIDATION (grep); `visual_audit.py` (lines 506-560 and 610-633); `test_visual_audit.py` (lines 1-80); the `guard-images` hook (grep); two memory notes; the GeminiReview files; Kanban frontmatter.
- Not done: pytest (the brief forbids it, so whether the tests pass today is `unverified`); I opened no images; file-level copies inside run folders were not compared; f-string run names in scratch scripts could escape the word-match `grep`.
