# M03 retro, review 1 of 4: the commit history

Read-only review of `git log` (46 commits, 2026-11-11 to 2026-12-01, last commit 9d5747e). Hashes are short. Anything I inferred and did not open a file to confirm is marked `unverified`.

## Summary

- M03 has had three routes. Route A (before 11-23): Landlab erosion sim, forces slice, "direct ridges" and hand-written relief steps. None reached a relief the author signed off, so the author restarted on 11-23 (a9b971a). Route B (11-23, one day): the brief's "continuous score plus automatic search" idea. Its scorer failed its own test the same day (af688ef). Route C (11-23 on, still running): hand fixes, then the hybrid generator (Seeded `macro.py` shape, real-DEM `quilt.py` detail, `generator.py` export), built one form at a time (c41975e onward).
- Route C is the one that works. Forms 1-5 passed both gates and are on by default (9d5747e is form 5). The census of the 11-30 base was "pass 0, partial 5, fail 8" (7537cf4); by 12-01 forms 1-5 pass. That matches the author's "close and almost usable".
- Frozen measures, one landform per run, a fresh-context reviewer and a hash-pinned Seed 42 export are the practices that show up as working. Reviewers visibly changed outcomes: they failed fixes 5c, 8, 9, 10 and form 5 try 4, and found that a linear detrend hid the SE spur comb (89bfdb5).
- Not everything is clean. Tries per form are not falling: form 1 (E1) took about 5, form 3 took 6, form 5 took 4 to 7, and untracked files show form 6 at try 12 or more (`unverified`, outside the commit history).
- The data gate no longer decides alone. Recent passes (ea80b6a, c70d81a, 9d5747e) pass with "near-misses logged", and rulings 24, 29, 33, 34 move rows aside. The visual gate and reviewer carry the decision. That is a fair choice, but "pass" now means "visual pass plus logged near-misses".
- A sign-off backlog is building. Several rows in `ARCHITECTURE.md` 2.1 (E1, forms 3, 4, 5) say "needs author sign-off" while later commits built on them.
- Harness cost shows up in commits: the image hook size limit (5ee2eae), a session image cap (5f0ac09), four orchestrator handoffs in two days (064ffd7, 7f193eb). No commit shows the Unreal asset hooks changed a terrain result; they guard editor assets, not terrain.
- The last commit is 12-01 but the working tree holds form 6 data dated 12-06, so form 6 has been uncommitted for about a week (`unverified`).

## 1. Timeline

| Dates | Phase | Start | End or replacement | Evidence |
|---|---|---|---|---|
| 11-11 to 11-12 | M01 setup: project, MCP, PCG smoke test, CLAUDE.md | 83c3d28 | M01 verified | 61a276a, aeed93a, 2aed636 |
| 11-17 | M02: decide offline-simulation terrain, DEM window A, toolchain | 5738348 | M02 verified | 6397738 |
| 11-17 to 11-23 | Route A: Landlab sim (12 calibration rounds), forces, direct ridges, hand-written relief steps. History exists only as one snapshot commit | d784964 (snapshot) | Abandoned by author 11-23 | a9b971a, archive README |
| 11-23 | Fresh start brief and independent review of old route | a9b971a | Brief is the plan | 504081a |
| 11-23 | Route B: reference stats, score, stages (Landlab hardness) | af688ef | Score test FAILS, stage 1+4 FAILS; author changes route same day | e03c673 |
| 11-23 | Route A2: relief step 5 fix chain (fixes 1-14), fault finder, vision reviewer | e03c673 | Fixes passed or stalled; replaced by hybrid next day | 4445f79, 2187996, b708545 |
| 11-24 | Hybrid generator (macro + quilt + generator), two-part gate frozen, ARCHITECTURE.md | c41975e | Current route | c41975e |
| 11-27 to 11-28 | Baseline D1, west lowland L1, A2 east face, outlier decouple, export contract, audit deletion | 8ceab94 | Author signed off | 992222d, fa808c8 |
| 11-30 | Validation tooling (D4 bands, D5 regularity, gate sheets), census, E1 SE spur, form 2a rills | 89bfdb5 | Forms 1, 2 pass | b3634e5, 807c333 |
| 12-01 | Form 4 west lowland, form 3 dip valleys, ruling 31 quilt pick, form 5 E2 hill | ea80b6a | Forms 3-5 pass | c70d81a, ac7b79a, 9d5747e |
| 12-02 to 12-08 | Form 6 summit crest, not committed | n/a | In progress | working tree only (`unverified`) |

## 2. Methods, routes and measures

| Item | Kind | Fate | Evidence | Note |
|---|---|---|---|---|
| Landlab sim calibration loop (Tools/sim, Tools/calibrate) | route | failed | a9b971a | Brief: 12 rounds, no tors, cliffs or branching valleys on Seed 42. Tools/sim deleted in fa808c8; 12 round JSONs still tracked |
| Custom erosion model (Tools/erosion) | method | failed | a9b971a | Brief called it hand-rolled with unit and timestep risk. Only its own tests and dead `ridges/run.py` import it |
| Forces slice (Tools/forces) | method | partly succeeded | c41975e | `forces.lookup` still gives macro strata thicknesses (macro.py line 31). The rest is unused |
| Direct and traced ridges (Tools/ridges) | route | failed | a9b971a | Archive README: no signed-off relief. Three helper modules are still imported (section 5) |
| Hand-written relief steps 1-4 | route | failed | a9b971a | Stalled on Seed 42 |
| Score: texture + C3 layout + forms (`gen/score.py`, score_test) | measure | failed | af688ef | Margin -1.21 on its own test; independent review agreed. Still imported by `grampians_check.py`, so partly live (`unverified` how much it weighs) |
| Stages: Landlab hardness stages 1 and 4 | method | failed | af688ef | Reviewer rejected the cuesta pass as a flat-top artefact. `gen/stages.py` deleted in fa808c8 |
| Fault finder v3, v4 against C3 (`gen/faults.py`) | measure | failed | 84c6f06 | 6 of 10 faults real, twice, "stalled". Deleted in fa808c8 |
| Vision reviewer on hillshade crops (`gen/vision.py`) | process | superseded | 98353d6 | Round 1 passed (9 of 10 real). Idea survives as `gate_sheet.py` plus a fresh reviewer (89bfdb5); code deleted |
| Fix chain 1-14 on the old generator (cliff, hill, crest, west lobes, dip slope) | method | superseded | b708545 | Fixes 1, 4f, 5a-c, 6, 7a, 8, 9, 11, 12 passed; 2, 3 (north hook, reverted), 10 stalled. Replaced by hybrid; "round-3 generator" deleted in fa808c8 (`unverified` that it is the same code) |
| Hybrid generator: macro + quilt + generator | route | succeeded | c41975e | Forms 1-5 pass on it (9d5747e) |
| Two-phase gate: freeze measures, then one landform per run with author sign-off | process | succeeded, then changed | c41975e, 89bfdb5 | 11-24 to 11-28: 5-panel sheet, author sign-off each run. From 11-30: data gate D1-D7 plus visual gate with reviewer; author sign-off deferred to ARCHITECTURE rows |
| Phase 1 frozen measures (`landforms/gate.py`, `grampians_check.py`) | measure | succeeded | c41975e | Live and imported |
| D4 scale band and D5 regularity (`form_bands.py`) | measure | succeeded | 89bfdb5 | D5 detrend fixed after reviewer found it hid the SE comb. D4 band widened to plus or minus 30% of C3 minimum (064ffd7) |
| Visual gate sheets (`gate_sheet.py`) | measure | succeeded | 89bfdb5 | Decides passes in forms 1-5 |
| Seed 42 PNG sha256 pin (`test_seed42_heightfield_matches_pinned`) | measure | succeeded | b3634e5 | Repinned every form (a2_final, e1_m2_try3, f2a_try1, f4_m2_try2). Cheap, catches silent drift |
| 3 Seeds plus held-out 303 in gates | measure | unclear | b3634e5 | Gates ran 42/101/202 plus 303 from 11-30, while project CLAUDE.md says Seed 42 only until it works. Not reconciled in any commit I read |
| Valley-floor rills, pit breaching 4-6 m | method | succeeded, then narrowed | c41975e, 807c333 | 2-6 parallel rills became one creek on the trunk path (form 2a) |
| West lowland L1 | method | succeeded | 992222d | Author "Signed off" |
| A2 east face, outlier decouple | method | succeeded | fa808c8 | Author signed off; decouple lets face dials move only the face |
| Export contract, Tools/unreal import scripts | method | succeeded | fa808c8 | `contract.py` live |
| E1 SE spur: method 1 (tries 3-5) | method | failed | b3634e5 | Visual dirs e1-try3/4/5 kept (`unverified` why each failed) |
| E1 SE spur: method 2 try 3 (tapered tongues) | method | succeeded | b3634e5 | Passes both gates; open gap: no Seed has C3's one bold spur |
| Form 2a rills on trunk path only | method | succeeded | 807c333 | 2b closed with no code change (72dda18) |
| Form 3 dip valleys: method 2 (3 tries) | method | failed | ea80b6a | Strict xfail at Seed 202 (ruling 21). Gate docs f3-m2 try1-3 |
| Form 3 dip valleys: method 3 try 6 | method | succeeded | c70d81a | Rounded, tapered, scalloped valleys; passes 42/101/202 and 303 |
| Form 4 west lowland: method 1 (tries 1, 3, solo) | method | failed | ea80b6a | Gate docs f4-try1, f4-solo, f4-try3 before method 2 |
| Form 4 west lowland: method 2 try 2 (`west_dip_deg` 14) | method | succeeded | ea80b6a | 4 dip-slope data rows deferred to form 3 re-gate (ruling 24) |
| Quilt "old-pick hack" (old, west, hill, dip picks) | method | superseded | ac7b79a | Ruling 31 local per-block pick. A macro change used to move detail up to 85 m Patch-wide; now about 1.5 km |
| Form 5 E2 hill: try 4 | method | failed | 9d5747e | Failed placement and prominence (ruling 33) |
| Form 5 E2 hill: try 7 | method | succeeded | 9d5747e | Height by prominence above col; placement clamped |
| Form 6 summit crest | route | unclear | none | Working tree only. Untracked data names tries 3, 5, 9, 12 (`unverified`) |

## 3. Process and harness changes

| Change | Commit | Did the result change after it? |
|---|---|---|
| Hooks (asset guard, asset snapshot, restore), settings, ue-cpp skills | dfed200 | No evidence either way. They protect Unreal assets, not terrain. Snapshot prune was changed from count to age in fa808c8. `unverified` whether they ever fired in M03 |
| Rule: fresh opus reviewer grades builder's tests | af688ef onward | Yes. The reviewer failed the scorer, fixes 5c/8/9/10, form 5 try 4, and the D5 detrend. About 40 review docs in Handoff. I cannot show it cut tries per form (it did not) |
| Rule: unattended runs, continuous scores, no per-stage sign-off | a9b971a | No. The score test failed the same day and the author took back the route (e03c673) |
| Author route change: "find faults without the author naming them" | e03c673 | Mixed. Finder stalled twice at 6 of 10 real; vision reviewer passed at 9 of 10 (98353d6). Neither is in the tree now |
| Image hook 60,000-byte limit; session image cap 40 | 5ee2eae, 5f0ac09 | Cost a commit and a round where reviewers could not open crops. No benefit visible in commits |
| Phase gate frozen, ARCHITECTURE.md, layer ownership | c41975e | Yes. Forms passed in clean order afterwards. Layer rules let ruling 31 change the quilt without breaking forms 1-4 |
| Ponytail audit fix 6: delete 89 files of unreached old routes, PNG sha pin as proof | fa808c8 | Yes. Safe cleanup: Seed 42 PNGs byte identical, 59 tests passed |
| Forms census (13 named shapes, pass 0, partial 5, fail 8) | 7537cf4 | Yes. It set the order of work; forms 1-5 now pass |
| Orchestrator handoffs (4 in 2 days) | 064ffd7, 7f193eb | Neutral to negative: each handoff costs a doc and a cold start. Pace stayed high (forms 2-5 in two days) |
| Numbered rulings (up to 34) | 8ceab94 to 9d5747e | They resolve near-misses fast. Risk: the gate becomes whatever the rulings allow |
| Handoff and Kanban docs per try | many | 91 tracked Handoff files, 45 Kanban cards, mostly one-use gate and review evidence |

Candid read: the pieces that earn their place are the reviewer, frozen measures and the PNG pin. The pieces that did not move terrain results are the unattended score loop, the fault finder, the image-limited vision runs and the asset hooks. Rising tries and the growing near-miss list say the process catches faults but is not getting cheaper per form. I do not think this is only the harness: form 6 (summit crest) may simply be a harder landform (`unverified`).

## 4. Test state seen in commits

- 8ceab94: `test_quilt` smoothness test fails (35 degree mask artefact, deferred). ac7b79a edits `test_quilt` (`unverified` whether fixed).
- b3634e5: relief suite 72 passed, 6 skipped. 807c333: 73 passed, 6 skipped.
- ea80b6a: form 3 test at Seed 202 is strict xfail by ruling.

## 5. Live code (do not trim)

`Tools/relief/*` (generator, macro, quilt, noise, measures, visual_audit, run, contract, schema, tracers, c3_features, grampians_check), `Tools/gen/common.py`, `score.py`, `reference_stats.*`, `Tools/landforms/*` (frozen gate and measures, used via sys.path), `Tools/forces/model.py` (macro strata), `Tools/ridges/c3ref.py`, `spacing_check.py`, `pictures.py` (imported by relief), `Tools/dem_stats.py`, `Tools/unreal/*`.

## Keep as memory (failed ideas worth remembering)

- Forward Landlab sim to match one valley: chaotic, 12 rounds, no tors or branching valleys (a9b971a, archive README).
- Strict pass/fail gates plus unattended auto-search: halted constantly, and the score failed its own test (af688ef).
- Hillshade-reading fault finder: only 6 of 10 faults real, stalled twice (84c6f06).
- Direct and traced ridges: drew cuesta ridges that never read as Grampians (archive README).
- Parallel NNE valley-floor rills: wrong shape, replaced by one creek (807c333).
- Round-3 generator and its dial fixes (fixes 2, 3, 10 stalled): piling dials on a hand-written generator did not converge (b708545, fa808c8).
- Quilt picks tied to global macro state: a small macro change moved detail 85 m Patch-wide (ac7b79a).
- E1 method 1 and form 3 method 2: first approaches failed their gates (b3634e5, ea80b6a).

## Trim candidates (proposal only; check each before moving)

- `Tools/calibrate/` (12 round JSONs, two recipes): the Landlab sim is already deleted, this is its leftover.
- `Tools/erosion/` (model, metrics, outputs, tests): only imported by dead `ridges/run.py` and its own tests. `erosion/metrics.py` pulls `landforms.measure`, which is live, but nothing live imports erosion.
- `Tools/ridges/model.py`, `Tools/ridges/run.py`, `Tools/ridges/traced.py`, `Tools/ridges/tests/test_ridges.py`: dead (only the test imports them). Keep `c3ref.py`, `spacing_check.py`, `pictures.py`.
- `Tools/relief/schema.py` lines 529-530 read `Tools/data/ridges_out/...` from the dead ridges route. Check whether that function runs before cutting the data (`unverified`).
- `Tools/gen/out/` (143 tracked files, about 25 MB): fix1-14 gate JSONs and range PNGs, `vision_fix4f_hill/`, `vision_fix9_face/`, `rev2_reviews/`, `zones_*`, `relief_step5_*`, `s14_*`. All belong to the superseded fix chain. Keep `reference_stats.json`; `score_test.json` has uncommitted edits from another session, so leave it.
- `Tools/data/` (14 GB on disk, 4 files tracked): `ridges_out`, `sim_out`, `erosion_out`, `forces_out`, `rev2*`, `revise*`, `vision_fix*`, `a3_*.log`, `a2_final.log`. Review 3 covers this folder.
- `Resources/Docs/Visuals/m03-e1-try3`, `m03-e1-try4`, `m03-e1-try5`, `m03-e1-m2-try2`, `m03-f3-try4`, `m03-f3-try5`, `m03-methods/`: pictures of failed tries. Keep one contact sheet per form as memory.
- `Content/Spikes/HeightfieldImport/` and its external actors (107e2db): spike verified 11-19. Keep one note, consider archiving the assets (`unverified` whether any tool still opens them).
- Per-try gate and review docs in `Resources/Docs/Handoff/` (about 40 `m03-gate-*-data` and `m03-review-*`): keep passing tries and the last failing one per form, archive the rest.
- `Resources/Docs/_archive/m03-before-fresh-start/` is already archived; leave as is.

Check run: `git log`, `git show --stat`, import grep over `Tools/relief`, `gen`, `landforms`, `ridges`, `erosion`, `forces`. I did not run tests or open any untracked file's content.
