# M03 retro, review 4 of 4: cards, research, archive, visuals, tests and the harness

Read-only review. Built on `01-commits.md`, `02-handoffs.md` and `03-data.md` (try counts follow review 2). Paths are relative to `Resources/Docs/` unless they start with `Tools/`, `.claude/` or `C:\Users\minion\.claude`. Things I did not open or run are marked `unverified`. This is a proposal; nothing was changed.

## Summary

- **The route that works is the one the research and the plain "what do games usually do" explainer pointed at.** Route C (real DEM detail plus a Seeded shape) is family 3/4 in `Explainers/m03-terrain-approaches.md`. The fresh-start brief of 11-23 (staged Landlab erosion, automatic dial search) is family 5, the slow, hard-to-tune family. It failed its own test the same day. The author's hybrid request on 11-23 was the right call. (Order of the explainer vs the brief on 11-23: `unverified`.)
- **Harness: it was not "never the harness". Some rules clearly cost tries; others clearly helped.** Cost: "quilt.py is frozen" (W1 6 tries, form 4 try 1, noisy form 3 rows, review 2); "Seed 42 only" (the 11-30 census found 42 close, 101 and 202 with 0 close, review 2); the fresh-start brief's method (a day lost, and it still sits in `Plan.md` and `CLAUDE.md` as if current); the 15-image hook and "never guess" rule (the author's own Autopsy, `Journal/m03-terrain-modelling-evidence.md` lines 19, 117, 132, 206).
- **Helped:** the fresh-context reviewer (changed outcomes in 5+ cases), one landform per run, the plain side-by-side hillshade, "by eye, not exact C3", blurred-vs-blurred, ruling blocks copied into handoffs. Review 2 shows the picture beat the data gate in all 7 disagreements.
- **The rules now contradict each other.** `CLAUDE.md` says "runs unattended, author reviews a top-20 contact sheet". `ARCHITECTURE.md` says Seed 42, no commit until the author rules, no dial tuned before Phase 1 passes. `VALIDATION.md` says 42 tune, 101/202 shown, 303 held out, orchestrator plus two gates, author signs once per milestone. Memory still says "Seed 42 only". The newest source (`VALIDATION.md` plus rulings) is what the work follows; the other three are stale.
- **Docs are out of date at the top.** `Plan.md` "Terrain method" still describes the Landlab brief. `ARCHITECTURE.md` section 2.1 has 5 rows "needs author sign-off" and guardrail 5 and 7 that the work no longer follows.
- **Kanban:** only 1 of 20 M03 cards is `verified` (the 11-19 import spike). 8 are `ready-to-test` (some are done work that nobody tested), 9 `backlog`, 2 `in-progress`. The board no longer tells you what is live.
- **Tests:** 18 test files, 5 touched after 11-30. They look current for forms 1-5; form 6 test (`test_crest.py`) is uncommitted. I did not run them (`unverified` that they pass).
- **Visuals:** 474 files, 56 MB. About 270 are pictures of failed or superseded tries or Route A (list below). `GeminiReview/` is a leftover 11-23 snapshot, not an active review.

## 1. Kanban (53 cards)

Statuses read from frontmatter. Card bodies and Build notes were not read except the opening lines (partial, frontmatter only for most; the main card is 461 lines, not read in full).

| Group | Cards | Status | Comment |
|---|---|---|---|
| M01, M02 (and children) | 23 | all `verified` (grep of non-verified found none) | Fine. Do not touch. |
| M03 epic `m03-terrain-modelling-2026-11-11.md` | 1 | `in-progress` | Correct. Modified in working tree. |
| `--grampians-generator` | 1 | `ready-to-test` | Right per rule "look-and-feel stays ready-to-test". Forms 1-5 passed since; card needs a sign-off pass or a "forms done" summary (`unverified` what it says). |
| `--f6-summit-crest` | 1 | `in-progress` | Live. |
| `--export-contract`, `--visual-audit`, `--phase1-measures`, `--calibration-windows`, `--dem-stats` | 5 | `ready-to-test` | Done work, never tested or closed. Phase 1 measures were superseded by VALIDATION.md gates; likely stale. `unverified`. |
| `--heightfield-to-meshterrain` | 1 | `verified` | The only verified M03 card. |
| `--f7-cliff`, `--f8-apron`, `--f9-benches` | 3 | `backlog` | Live queue (forms 7-9 in `_archive/handoff/m03-census-2026-11-30.md`). |
| `--quilt-roughness`, `--pit-sweep`, `--cleanup`, `--milestone-review` | 4 | `backlog` | Live, but `--cleanup` and `--pit-sweep` may overlap review 3's trim list. |
| `--editor-module`, `--pcg-terrain-graph` | 2 | `backlog` | M03b (Unreal import). Parked, not stale. |
| M04-M11 | 8 | `backlog` | Future milestones. |
| `backlog-*` (3) | 3 | `backlog` | Not M03. |
| `Kanban/done/` | 0 | n/a | Empty folder. |

Contradiction: the project rule "never set `verified` unless asked to test" plus "orchestrator tests and sets verified" means no M03 card gets verified while an orchestrator never closes cards. The board shows M03 as nearly untouched while the forms are on by default.

## 2. Research (41) and Explainers (9): what was followed

| Doc | Recommendation | What happened | Result | Evidence |
|---|---|---|---|---|
| `Research/m02-...--terrain-generation-techniques.md` (11-17) | Hybrid: stream power at launch, DEM only to tune numbers | Followed in M02/Route A (simulate, calibrate). Replaced 11-24 by a different hybrid (DEM detail, Seeded shape) | Route A failed; new hybrid works | `01-commits.md` section 2 |
| `Research/m03-...--landscape-evolution-models.md` | Landlab prototype to tune K, U, D, ship own C++ loop | Followed (12 calibration rounds). It said no sandstone K exists, so K was a placeholder | Failed: no tors, cliffs or branching valleys | archive README; `01-commits.md` |
| `Research/m03-...--procgen-relief-methods.md` | Base shape, then noise, then strata, then erosion last | Followed in Route A. Route C also builds base shape first and puts erosion last (or none) | Idea survives; erosion dropped | `Tools/relief/ARCHITECTURE.md` |
| `Research/m03-...--network-first-terrain.md` | Try a branching network first; check why erosion makes a comb | Never built (`unverified`) | Comb faults recurred in E1 and the SE spur work (review 2) | `_archive/handoff/m03-se-design-2026-11-30.md` |
| `Research/m03-...--rock-noise-layers.md` | Do not add rock-thickness drift or Worley cracks (invisible) | Followed: neither built | Good: saved work. | doc summary |
| `Research/m03-...--start-surface.md` | Start nearly flat, 0-1 m roughness | Applies to Route A only; moot now | Superseded | n/a |
| `Research/m03-...--late-uplift.md`, `sandstone-erodibility-k.md`, `forces-to-fields.md`, `terrain-rules.md`, `deformation-research.md`, `parameter-schemas.md` | Route A inputs (uplift, K, forces, schema) | `forces.lookup` strata thicknesses survive in `macro.py` line 31. The rest unused | Superseded | `01-commits.md` |
| `Research/m03-...--interactive-tuning-viewer.md` | Marimo viewer | Never built (`unverified`) | Unused | n/a |
| `Research/m03-...--calibration-windows.md`, `dem-stats.md`, `calibration-report.md` | C2-C6 windows, C3 statistics | Followed, still live (C3 is the reference for every gate) | Success | `03-data.md` section 1 |
| `Research/m03-se-eastern-slopes-2026-11-30.md` | SE block: no striped grain; broad lumpy hills, fault trends | Used by the SE session (11-30). Form E1 then needed 6 tries on spurs | Helped design; shapes still hard | `_archive/handoff/m03-se-design-2026-11-30.md` |
| `Explainers/m03-terrain-approaches.md` | Use real DEM plus detail (family 3/4); prove Unreal import in parallel | Not followed by the brief on 11-23; the author asked for the hybrid the same day. That is Route C | Route C works | CLAUDE.md "Terrain methods start from what games usually do" |
| `Explainers/m03-sim-diagnosis.md`, `m03-contour-comparison-try3.md`, `m03-west-base-level.md`, `m03-c3-reading.md`, `grampians-formation.md`, `m03-generator-tiers.md`, `m03-generator-layers.md`, `m03-se-neighbours.md` | Reading C3 and the layer model | `c3-reading`, `generator-layers`, `se-neighbours` are live; `sim-diagnosis` is kept as Route A lesson | Mixed: reading docs helped | `Tools/relief/ARCHITECTURE.md` |
| Other research (M01/M02: MCP, PCG, EVC species, transcripts, `unreal-astra-...`) | Non-terrain | Not M03 | Keep; `unreal-astra-mont-saint-michel-workflow.md` is untracked, from another session | `_archive/handoff/m03-orchestration-handoff-2026-12-02.md` |

Pattern: the research that said "this is hard, small effects, skip it" was followed and saved work. The research that recommended a physics route was followed and failed. The route that worked was named in an explainer with all names marked `unverified` and was not followed until the author asked. Lesson for the project CLAUDE.md rule "Terrain methods start from what games usually do": it works only if it is applied before a plan is chosen, not after.

## 3. Archive (83 files, skim only; partial, README plus Autopsy plus review 1)

Contents: 39 Kanban cards, 26 Explainers, 17 Handoffs, plus README. One-line lessons from before 11-23:

| Route or idea | Lesson |
|---|---|
| Five methods in 2.5 days, about 25 sessions (18-20 Nov) | Trying more methods did not help; the shape-finding work was the missing step (Autopsy line 17) |
| Feature schema turned into box-median statistics | A number that matches while the picture is wrong teaches nothing (RC1) |
| Landlab sim (12 rounds) and custom erosion | Placeholder erosion constants plus a short model clock gave no tors, cliffs or branching valleys on Seed 42 |
| Direct and traced ridges | A hand-placed ridge network never got the author's sign-off |
| Hand-written relief steps 1-4, noise-wobble crest | The author prescribed the noise-wobble crest; later the author read the crest as a sine plus bumps from the AI's own picture |
| Forces slice | Geology as fields is fine; only the strata lookup was reusable |
| Process: "never guess", 15-image cap, one card per session, plans that start with the hardest method | The process added to the cost (Autopsy line 19 and RC3/RC5/RC6) |

## 4. Journal, Evidence, GrampiansGeology, Visuals

| Folder | Count | Verdict |
|---|---|---|
| `Journal/` | 7 (M01, M02, M03 evidence, PROCESS, TEMPLATE) | The only M03 entry is `m03-terrain-modelling-evidence.md` (322 lines), an interim Autopsy dated 11-20. Nothing covers Route C. The Journal process says to draft on `verified`, and no M03 card is verified, so none was written. Keep; the Autopsy is the best self-review on record. |
| `Evidence/` | 2 (pcg-smoke) | M01. Keep. |
| `GrampiansGeology/` | 1 PDF | Source. Keep. |
| `Visuals/` | 474 files, 56 MB, 160 top-level entries | Table below. 9 untracked entries (`m03-census-3seed`, `m03-forms-a2`, `m03-progress`, `m03-r1-ravine`, `m03-se`, three loose PNG/JPG). |

Visuals by prefix and fate (prefix counts from `find`; fates from reviews 1-3):

| Prefix | Files | Tied to | Fate |
|---|---|---|---|
| `m03-relief*` | 66 | Route A2 hand-written relief (relief3, 4, 8-12; 10 has about 20) | failed route; history |
| `m03-hybrid-quilt-round*`, `m03-phase2-run*`, `m03-grampians-generator-round3-sheet` | about 25 | 11-24 hybrid rounds, early Phase 2 ("round 5 changed six at once") | superseded |
| `m03-claims-review-*`, `m03-form2-*`, `m03a-status`, `m03-visual-audit-scarp`, `m03-contour-*` | about 17 | 11-21 to 11-27 review pictures | history |
| `m03-e1-try3`, `-try4` | 22 | E1 method 1 failed tries | failed tries |
| `m03-e1-m2-try2` | 20 | E1 method 2 try 2, failed | failed try |
| `m03-e1-try5` | 18 | E1 method 1 try 3, failed, method ended | failed, last of a method |
| `m03-e1-m2-try3` | 14 | E1 pass | keep |
| `m03-f3-try4` | 27 (1.1 MB) | form 3, failed | failed try |
| `m03-f3-try5` | 22 | form 3 (gate pair kept in review 2) | keep for now |
| `m03-f3-try6` | 28 | form 3 pass; gate template | live |
| `m03-r1-ravine` | 43, untracked | ravine R1 (11-28; outcome not checked, `unverified`) | check before trim |
| `m03-se` | 36, untracked | SE session (H1 stalled and reverted, E1 handover) | memory of a failed idea; keep a few |
| `m03-census-1130`, `m03-census-3seed` | 35 | 11-30 census; overfit finding | superseded by forms passing; keep one sheet |
| `m03-methods`, `m03-reading`, `m03-forms`, `m03-forms-a2` | about 65 | C3 reading, form scoping | partly live (`m03-reading` is used by explainers) |
| `m03-west-*`, `m03-w1-*` | about 8 | W1 (parked) and west base level | keep while W1 is parked |

Sizes by folder were not measured except `m03-f3-try4` 1.1 MB, `m03-e1-m2-try2` 608 KB, `m03-e1-try3` 348 KB, `m03-e1-try4` 452 KB, `m03-r1-ravine` 3.6 MB, `m03-se` 3.6 MB. Review 3 warns that live review docs embed some of these pictures, so trim with the doc.

## 5. `Tools/relief/` contracts and tests

| Item | Current? | Evidence |
|---|---|---|
| `ARCHITECTURE.md` (147 lines, last commit 9d5747e, 12-01) | Mostly. Rows for E1, forms 3, 4, 5 are in. Missing: form 6 (in progress). Stale: 5 rows "needs author sign-off"; guardrail 5 "no dial tuned until Phase 1 passes", 7 "no commit until the author rules" and 8 "Seed 42 is the focus" no longer match `VALIDATION.md` | lines 35, 54-58, 67, 69-76 |
| Guardrail 4 "quilt.py frozen" | Correctly struck through, with the author's ruling 30 quote | line 67 |
| `VALIDATION.md` (111 lines, 11-30) | Current in intent. Says it overrides ARCHITECTURE on who signs off. D3 row still names the "frozen Phase 1 gate" `landforms/gate.py` | line 53 |
| Frozen gate `Tools/landforms/tests/test_gate.py` | Still pins the Phase 1 measures by sha256. The phase these tests belong to is over, and a change "goes back through the gate". Fine as a guard; costs a re-gate on any measure change | `ARCHITECTURE.md` line 94 |
| `relief/tests/` 18 test files, 59 test functions by `def test` count | Test dates: `test_crest.py` untracked/uncommitted (form 6); `test_west_lowland.py` modified (uncommitted); forms 3, 4, 5, quilt, decouple 12-01; `test_phase1.py` 11-24; `test_schema.py` 11-23 | `git log -1` per file |
| `test_schema.py` and `schema.py` (559 lines) | Route A code (`separation()` on `ridges_out/best`). Review 3 says it is the only live reader of those folders | `03-data.md` |
| Not run | I did not run pytest (read-only; `unverified` that all pass) | n/a |

Mismatch to watch: tests were written by the builder for each form, and the VALIDATION contract has the orchestrator and fresh reviewer check them. Form tests (`test_dip_valleys.py`, `test_east_hill.py`) check that rows pass; whether they fail on a regressed shape is `unverified`.

## 6. The harness: rule by rule

Verdict key: Helped / Hurt / Contradicted / Unused / Unclear. "Review N" refers to reviews 1-3.

### 6a. Global `C:\Users\minion\.claude\CLAUDE.md`

| Rule | Verdict | Evidence |
|---|---|---|
| Ask only about choices the user would see; decide and log the rest | Helped | Methods-are-mine (11-23), orchestration plan rulings; Autopsy RC3 asked too much before this |
| Build what the user describes first ("You said X; building X") | Helped, partly used | Autopsy RC2 (words not built); later rulings quoted verbatim |
| Picture is the pass; stall rule; common route first | Helped, late | Review 2: 6 of 8 stall calls changed method. "Common route first" would have avoided Route A and B had it been applied in M02 and on 11-23 (explainer vs brief) |
| Check a cause before building on it | Unclear | No evidence either way in reviews 1-3 |
| Builder doesn't grade its own test (fresh opus reviewer) | Helped, strongly | Review 1: reviewers failed fixes 5c, 8, 9, 10 and form 5 try 4; found the detrend hiding the SE comb |
| Research starts from a question the result raises; sources are a guide | Helped | Rock-noise and SE research saved work |
| Standing rulings block copied into every handoff | Helped but expensive | 9-11 quote blocks per handoff (review 2); the plan is 107 KB; this is real overhead |
| Context-budget triggers (a)-(d) force a split plus design to the card | Mixed | Produced the orchestrator model and four handoffs in two days (review 1). It also gave the 107 KB plan and the written design. Not shown to have cost shape tries; shown to cost sessions |
| Output rule (director-style, tables, pictures) | Unclear | Not measured in the reviews; likely helped the author read results |
| UserPromptSubmit hook re-injecting rules | Unclear | Autopsy blames "never guess" injected into every prompt (RC3). The hook now reads "ask only about visible choices", so that cost has been reduced |
| Pointers to Unity, graphify | Unused | Not an M03 workflow; no evidence either way |
| `delegate-dirs.json` in the global rules | Unused | `.claude/delegate-dirs.json` does not exist in this project |

### 6b. `C:\Users\minion\.claude\ORCHESTRATION.md`

| Rule | Verdict | Evidence |
|---|---|---|
| Written from a Unity/JS case (S10c, `npm test`, Playwright, `tests/run.js`) | Contradicted by terrain work in parts | The brief template and "no screenshots in build tasks" fit poorly: the task here is judged on pictures |
| Disjoint "Owns" files per task, waves | Helped where used | Orchestrator era (11-30 on) |
| "Agents never commit; orchestrator commits per wave by explicit path" | Mixed | Project CLAUDE.md "do not commit until the author rules" plus this rule left form 6 uncommitted from 12-02. Review 2 says most of that pause was a usage limit (so partly, not wholly, the rule) |
| Model tiering (haiku gates, opus design) | Unclear | Review 2 shows opus reviewers decided outcomes; no cost data in reviews |
| "Kanban sub-tickets only orchestrator edits status" | Contradicted by the project CLAUDE.md ("orchestrator tests and sets verified; with none, the author"), which says it overrides | Project CLAUDE.md |

### 6c. Project `CLAUDE.md`

| Rule | Verdict | Evidence |
|---|---|---|
| "M03 follows `m03-fresh-start-brief.md`" | Hurt (stale) | Route B failed 11-23 (review 1); route C replaced it. Review 2 also says the orchestrator rules still say "read the brief first" |
| "Terrain runs unattended; author reviews the top-20 contact sheet; stages are not gated on sign-off" | Hurt (stale) | Actual practice is A2 sign-off, W1 park, two gates per form, the author ruling on pictures. `ARCHITECTURE.md` states it replaces this line, but the line is still in `CLAUDE.md` |
| "Seed 42 only until it works" | Hurt | Census: overfit. `VALIDATION.md` uses 4 seeds |
| `Tools/relief/ARCHITECTURE.md` layer contracts, guardrails, two gates | Helped | Form-by-form passes; one-landform-per-run |
| "Terrain methods start from games' usual methods" | Helped, late (see section 2) | |
| "Approximate: a detail enters only if the author would see it" | Helped | `rock-noise-layers.md` skipped a build |
| Docs conventions (summary first, pictures, SVG render, Glossary) | Helped for readability | Not measured against terrain progress |
| "Finishing a card: write Build notes, set ready-to-test" | Unclear | Cards sit at ready-to-test; no clear tester |
| "Working-tree changes you didn't make: ask before touching" | Helped, with a cost | Sound; but `GeminiReview/`, `score_test.json`, the m06 card, and the Astra research doc were re-listed in at least 5 handoffs for 2 weeks (grep) |
| Unreal rules (MCP only for assets, Live Coding, asset hooks, `pgen-unreal`, ue-cpp skills) | Unused for M03 | Terrain is Python; reviews 1-3 show no use. The `.claude/hooks` asset-guard guards editor assets, not terrain. They will matter for M03b and later |
| "Research uses `mattpocock-skills:research`... grilling skill" | Unclear | Research docs are in the repo; skill use not traced |

### 6d. Memory files (`...\memory\`, 17 notes)

| Memory | Verdict | Evidence |
|---|---|---|
| `one-seed-until-it-works` (11-20) | Hurt; stale | Census overfit; contradicted by VALIDATION.md and the plan |
| `m03-fresh-start` (11-23) | Stale | Points to a brief whose method failed |
| `dont-reimport-legacy-gates` (11-23) | Contradicted | The work now has per-form gates and sign-offs; the "unattended" idea is what failed |
| `methods-are-mine` | Helped | Autopsy RC3 |
| `independent-review-for-validation` | Helped, strongly | Section 6a |
| `plain-hillshade-not-numbers` | Helped | "H1 numbers said better; author: no match to my eye" |
| `by-eye-not-exact-c3` | Helped | Stops the fiddly match loop (W1, A2 dial sweeps wandered, review 3) |
| `compare-blurred-vs-blurred` | Helped | VALIDATION.md rule |
| `whole-range-contours-first` | Unclear | Likely helped early; not checked |
| `look-before-verifying-terrain`, `map-review-to-picture`, `read-evidence-before-judging` | Probably helped; `unverified` | No review traces these directly |
| `terrain-loop-speed` | Not met | Author on 11-24: "far too slow". Per-form tries are not falling (review 1, 2) |
| `announce-long-runs`, `embed-pictures-in-docs`, `write-docs-for-the-author`, `context-budget-at-prompt-time` | Unclear | Not traceable in the reviews |

### 6e. Hooks and skills

| Item | Verdict | Evidence |
|---|---|---|
| `guard-images.cjs` (global): 60 KB per image, 40 images per session now (15 at the time of the Autopsy) | Hurt then, probably neutral now | Autopsy RC1; review 1 lists commits 5ee2eae, 5f0ac09 |
| `parallel-guard.cjs` (needs an in-progress ticket) | Unclear; plausible friction (`unverified`) | Not traced |
| `.claude/hooks/asset-guard`, `asset-snapshot` plus tests | Unused for M03 | No M03 evidence |
| Skills `pgen-unreal`, `ue-cpp-*`, `journal` | Unused for M03 (journal skill is gated on `verified`, which no M03 card has) | Section 4 |

### 6f. Contradictions in one table

| Rule A | Rule B | Which won in practice |
|---|---|---|
| Seed 42 only (memory, `CLAUDE.md`, ARCH 8) | 42/101/202 shown plus 303 held out (VALIDATION, plan line 7) | The second |
| Unattended, no sign-off (`CLAUDE.md`, memory) | Author sign-off on A2, W1, and per-gate rulings (ARCH 5) | Mixed: orchestrator era is unattended, with an escalation |
| No commit until the author rules (ARCH 7) | Commit per form when both gates pass (commits ea80b6a, c70d81a, 9d5747e) | The second |
| `quilt.py` frozen (ARCH 4) | "nothing should be frozen" (ruling 30) | The second, after about 2 weeks |
| Frozen measures, no change without re-gate | D4 band changed to +-30 % (064ffd7) and rows moved aside by rulings 24, 29, 33, 34 | The second (review 2: rulings change readings after results) |
| Only the orchestrator sets `verified` (ORCHESTRATION) | The orchestrator never verified any M03 card | Nobody |

### 6g. Candid answer on "it's never the harness"

- **Harness costs the reviews do show:** the quilt freeze (largest), Seed-42-only (the census), the stale brief and "unattended" idea, the image cap and "never guess" (Autopsy), a sign-off backlog and a board that no longer reflects state.
- **Harness helps the reviews do show:** fresh reviewer, one-form-per-run, picture over numbers, by-eye, stall calls.
- **Not the harness:** the shape problem is hard. Tries per form follow how much shared ground a form touches (review 2), not rule load. The forms that took 4-7 tries (3, 4, E1) touch the dip slope or ridge; local add-ons pass in 1-2.
- **The author's earlier audits' "never the harness" is partly right and partly missing:** the rules were rarely the cause of a single fail, but three of them each cost a multi-try detour. All three came from the harness's own text, not from the AI's behaviour, and each was lifted only after the author or a census pointed at it. No review shows the harness catching its own stale rule.

## Keep as memory (one line per failed idea, route or rule, and why)

1. Landlab sim, 12 rounds (Route A): physics erosion with placeholder K and a short clock gives no cliffs or tors; do not re-try without a real K.
2. Custom erosion and `Tools/erosion`: unit and timestep risk; superseded.
3. Direct and traced ridges: a hand-placed network never got sign-off.
4. Hand-written relief steps 1-4 and noise-wobble crest: the crest is a sine plus bumps (author read), not a wobble.
5. Route B score and auto-search: the scorer cannot tell bad terrain from good (margin -1.21); do not build an automatic search on it.
6. Landlab hardness stages 1 and 4: flat-top artefact.
7. Fault finder v3/v4 and the vision reviewer code: faults were half real, stalled; the idea lives on as the gate sheet plus fresh reviewer.
8. Box-median statistics as the check: matched while the picture was wrong (Autopsy RC1).
9. Pick-old quilt workaround: described ground that no longer existed (W1, form 4 try 1); ruling 30.
10. Seed 42 only: overfit; the census found 0 close on 101 and 202.
11. H1 outlier room: numbers said better, the author's eye did not; fix only by-eye faults.
12. Periodic or row-wise shapes (combs, ribs, ladders, straight bars): recurring fault; soft single Seed-placed shapes work.
13. Regional D3 rows as pass or fail: flip on a 1 degree strike shift.
14. W1 west crest shoulder: parked after 6 tries (the re-pick moved the crest).
15. Batching forms (round 5 changed six at once): nobody could tell which hurt.
16. The 15-image cap and "never guess": made the AI look less and ask more (Autopsy).
17. The `GeminiReview/` snapshot: a 4-Seed validation of the 11-23 pure-seed generator (Numba erosion): check_field passes 8-10 of 21 on each Seed and a note that the hypsometry term read 1.77 for every Seed (unverified measure). The reviewer run "stopped before finishing". It is evidence for why the Route B score failed.

## Harness: rules to keep / change / drop

| Action | Rule | Review evidence |
|---|---|---|
| Keep | Fresh-context reviewer for every pass | Review 1, 2 |
| Keep | One landform per run; frozen measures only at Phase 1; blurred vs blurred; plain hillshade; by eye | Review 1, 2, memory notes |
| Keep | Stall call after two rounds with no visible change | Review 2 (6 of 8 led to a method change) |
| Keep | Ruling block in handoffs, but only the live rulings | Review 2 (9-11 quotes each, 107 KB plan) |
| Keep | "Ask before touching others' working-tree changes" | `CLAUDE.md`; but write the list once, in one file, not in every handoff |
| Change | `CLAUDE.md` "M03 follows the fresh-start brief", "runs unattended", "Seed 42 only": replace with "M03 follows `Tools/relief/VALIDATION.md` and `ARCHITECTURE.md`; 42 tune, 101/202 shown, 303 held out; author signs once per milestone, plus escalations" | Review 1, 2; census |
| Change | `Plan.md` "Terrain method": describe the hybrid route and `Tools/relief/`, not the Landlab brief | Section 4 |
| Change | `ARCHITECTURE.md` guardrails 5, 7, 8 and the "needs author sign-off" rows: rewrite to match VALIDATION.md or move sign-off to one list for the author | Section 5 |
| Change | Add a "guardrail expiry" line: any freeze (like `quilt.py`) states what ends it, e.g. "unfrozen when two forms fail from the same layer" | Review 2 |
| Change | Kanban: add a tester for M03 cards; close or merge the 5 stale `ready-to-test` cards | Section 1 |
| Change | Make the common-route-first check happen at plan time: a short "what do games usually do and is our plan that" box in every brief | Section 2 |
| Change | Add a cap on tries per method (for example 3) with a forced reread of the research doc before method 2 | Review 2 (forms 3, 4, E1 took 6-7) |
| Drop | Memory `one-seed-until-it-works`, `project_m03-fresh-start` (replace with a note that points at VALIDATION.md), `dont-reimport-legacy-gates` | Section 6d |
| Drop | "Read the fresh-start brief first" from orchestrator rules (review 2 said the same) | Review 2 |
| Drop | Re-listing `GeminiReview/` and `score_test.json` in each handoff | Section 6c |
| Drop (or park) | Pointers to Unity and graphify in the global file for this project; `delegate-dirs.json` reference | Section 6a |
| Keep unchanged, parked | Unreal hooks and skills (`pgen-unreal`, `ue-cpp-*`, asset guards) | They are needed for M03b and later; no M03 evidence |

## Trim candidates (path, why)

All proposals; the author decides. Review 3 lists the data and handoff candidates; these are the additions.

| Path | Why |
|---|---|
| `Visuals/m03-relief*` (66 files) | Route A2 pictures; failed route |
| `Visuals/m03-hybrid-quilt-round*`, `m03-phase2-run*` (about 25) | Superseded early rounds; keep the last sheet of each if desired |
| `Visuals/m03-e1-try3`, `m03-e1-try4`, `m03-e1-m2-try2`, `m03-f3-try4` (about 70 files, about 2.5 MB) | Failed tries; trim together with their review docs (review 3 list), since live docs may embed them |
| `Visuals/m03-claims-review-*` (5), `m03-form2-*` (4), `m03a-status*` (2) | History |
| `Visuals/m03-census-1130`, `m03-census-3seed` (35) | Superseded; keep one sheet and the overfit line (memory item 10) |
| `Visuals/m03-r1-ravine` (43, untracked) | Not checked; confirm the ravine outcome first (`unverified`) |
| `Kanban/m03-...--phase1-measures.md`, `--calibration-windows.md`, `--dem-stats.md` | Done and superseded; set to `verified` or close with a one-line note |
| `Explainers/m03-sim-diagnosis.md`, `m03-contour-comparison-try3.md` | Route A history; archive README already points to the first |
| `Research/` Route A docs: `late-uplift`, `sandstone-erodibility-k`, `forces-to-fields`, `terrain-rules`, `deformation-research`, `parameter-schemas`, `start-surface`, `interactive-tuning-viewer`, `procgen-relief--methods-plan-gaps` | Route A inputs; keep summaries in one "failed route" note, then move to `_archive/` |
| `_archive/m03-before-fresh-start/` (82 files) | Already history; the README plus the Autopsy is enough. Candidate to compress into one note or leave alone because it is already out of the way |
| `Tools/relief/schema.py` and `tests/test_schema.py` (559 lines) | Route A code kept alive only by the tests; review 3 notes the data folders it reads |
| `GeminiReview/` (3 files, untracked) | Dated 11-23 snapshot of an old generator; ask the author, then archive the check_field table (item 17 above) |
| `Handoff/` per-try docs, patches, superseded handoffs | See review 2 list |

## Live, do not trim

- `Tools/relief/ARCHITECTURE.md`, `VALIDATION.md`, `tests/` (except `schema` pair), `Tools/landforms/tests/test_gate.py`.
- `Resources/Docs/Handoff/` live set from review 2 (12-02 handoff, orchestration plan, form 3 try 6 gate/review templates, form 6 docs, census, layer plan, export contract).
- `Kanban/` M01, M02, M03 epic, `--grampians-generator`, `--f6`, `--f7`-`--f9`, `--quilt-roughness`, `--export-contract`, `--editor-module`, `--pcg-terrain-graph`, `--heightfield-to-meshterrain`.
- `Research/` `calibration-windows`, `dem-stats`, `calibration-report`, `m03-se-eastern-slopes`, `rock-noise-layers`, `procgen-relief-methods`, `network-first-terrain` (not yet tried), `landscape-evolution-models` (as the failed-route record), plus M02 sources, `pcg-landscape-5.8.md` and the transcripts.
- `Explainers/m03-terrain-approaches.md`, `m03-c3-reading.md`, `m03-generator-layers.md`, `m03-generator-tiers.md`, `m03-se-neighbours.md`, `m03-west-base-level.md`, `grampians-formation.md`.
- `Journal/m03-terrain-modelling-evidence.md` (the Autopsy), PROCESS, TEMPLATE; `Evidence/`; `GrampiansGeology/`.
- `Visuals/m03-f3-try6`, `m03-e1-m2-try3`, `m03-reading`, `m03-w*` (while W1 is parked), `m03-se` (a few), and any folder embedded by a live doc.
- Memory: the 9 notes marked Helped plus `compare-blurred-vs-blurred`.
- `.claude/hooks`, `.claude/skills` (needed for M03b).

## Check run and reads

- Run: `find`/`ls`/`grep`/`git log` counts only; no tests, no edits. Visual counts are from `find` by prefix (they add to 474 only roughly: some prefixes overlap).
- Read in full: `GeminiReview/check_field.md`, `ORCHESTRATION.md` (partial, lines 1-80), memory notes (partial, lines 1-12 each), `Tools/relief/ARCHITECTURE.md` (partial, lines 1-120, grep elsewhere), `VALIDATION.md` (partial, lines 1-12 plus grep).
- Partial: Research summaries (`## Summary` blocks only for 11 docs); `Journal/m03-terrain-modelling-evidence.md` lines 9-30 plus grep; `Plan.md` lines 7-42; `_archive/README.md`; Kanban frontmatter only.
- Not read: Kanban bodies and Build notes, the 20 other research docs, Archive file bodies, `.claude/skills/*`, `settings.local.json`, the global hooks beyond a grep of three constants, the `GeminiReview/generator.py` beyond its docstring and imports.
