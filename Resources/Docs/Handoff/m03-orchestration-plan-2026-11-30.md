# M03 orchestration plan and log (2026-11-30)

**Summary.**
- The orchestrator session runs M03 terrain by `Tools/relief/VALIDATION.md`: reading → census → tooling → forms one per run → milestone review.
- No grill: the goal, the gates and the method rulings are already written; the only open question (does the reading match C3?) is for the reader and its reviewer, not the author.
- Split (ORCHESTRATION "When to split"): wave 1 runs three disjoint tasks in parallel; forms run one at a time (all share `macro.py`).
- Seeds: 42 tune, 101 and 202 shown, 303 held out (reviewer only).
- This file is the live log. The card gets a short entry per phase end.

**Standing author rulings:** the block in `Tools/relief/VALIDATION.md`, unchanged.

**Author's last message (verbatim):** see `m03-orchestration-handoff-2026-11-30.md`.

## Waves

| Wave | Task | Model | Owns | Needs |
|---|---|---|---|---|
| 1 | R: reading of C3 + 3x3 ring | opus | `Resources/Docs/Explainers/m03-c3-reading.md`, `Resources/Docs/Visuals/m03-reading/` | DEM |
| 1 | B: `form_bands.py` (D4, D5) | sonnet | `Tools/relief/tests/form_bands.py`, `Tools/relief/tests/test_form_bands.py` | - |
| 1 | P: `gate_sheet.py` (visual gate pictures: box + whole, any Seeds) | sonnet | `Tools/relief/tests/gate_sheet.py` | - |
| 1 | run `base_1130` (42/101/202/303, current code) | orchestrator, background | `Tools/data/relief_out/base_1130/` | - |
| 2 | V-R: reading reviewer (tries to disprove the reading against the DEM pictures) | opus | review doc | R |
| 2 | V-B: form_bands reviewer (script vs VALIDATION §2) | opus | review doc | B |
| 2 | C: census of `base_1130` vs the reading, ranked by fault | opus | `Resources/Docs/Handoff/m03-census-2026-11-30.md`, `Visuals/m03-census-1130/` | R, P, run |
| 3+ | forms, one per run, ranked order | sonnet build, haiku gate, opus reviewer | per-form Owns | C |
| end | milestone reviewer | opus | review doc | all |

## Decisions logged (orchestrator's call; author may overrule at milestone end)
- No grill round: nothing the author would see is undecided before the reading exists.
- Picture script is generalised (`gate_sheet.py`) rather than editing `Visuals/m03-se/hillshade_plain.py` (SE box only, no 303).
- The D4 reference band uses C2, C4, C5, C6 boxes of the same landform kind, which the reading names; until a box is named for a form, D4 uses ±30 % of C3 and flags it.
- Commits: the uncommitted R1/T1/F1-F3/C1 + E1 work shares `macro.py` hunks. The first passed form is committed with the files whole; the commit message lists every form the diff carries.

## Forms table (ranked by the census `Handoff/m03-census-2026-11-30.md` of `base_1130`)

| Rank | Form (reading #) | Fault (census, plain words) | Status | Last run | D | V |
|---|---|---|---|---|---|---|
| 1 | E1 SE spur tips (13) | straight, evenly spaced ENE furrows (comb), not lumpy WSW spurs ~900 m apart with irregular V valleys | next | `base_1130` | D5 fail 42/303 | fail |
| 2 | Floor + creek (5, 6) | 2-4 parallel NNE channels stripe the floor; no single creek along the apron toe | not started | `base_1130` | D4 fail all | fail |
| 3 | Dip valleys + slope (8, 7) | no 500-900 m valleys cut back to the crest; crumpled noise or even ribs | not started | `base_1130` | D4 low 120-240 m | fail |
| 4 | West edge lowland (10) | flat strip the full west edge; C3 has it in the south only | not started | `base_1130` | - | fail |
| 5 | E2 one rounded hill (11) | missing on every Seed | not started | `base_1130` | - | fail |
| 6 | Summit block + crest (2, 1) | highest point on the N edge, no summit block; crest drifts east on 202/303 | not started | `base_1130` | - | fail/partial |
| 7 | Cliff (3) | even gully rhythm on 101/303 (mostly the number) | not started | `base_1130` | D5 fail 101/303 | partial |
| 8 | Apron (4) | straight toe, not lobed; slumps on 202 | not started | `base_1130` | - | partial |
| 9 | Benches (9, optional) | absent | not started | `base_1130` | - | fail |

Census: pass 0, partial 5, fail 8 of 13. Seed 303 shows the same kinds and faults. The reading corrections (V-R) don't change any census verdict: shape 11 is still missing (one hill instead of a chain), 13 is still a comb, 5 is still striped. So the census is not re-run.

## Log
- 2026-11-30: plan written; wave 1 started.
- `base_1130` (current code, 42/101/202/303) done; its 42/101/202 `heightfield_16bit.png` are byte-identical to `e1_try2` (cmp), so the code state is E1 try 2 and a re-run in a new process repeats (D7 evidence).
- Wave 1 B done: `form_bands.py` + test (2 passed). D5 gave peak 0 for all on the SE box at bearing 0: sent to reviewer V-B (running) to check whether D5 is blind to the comb.
- Wave 1 P done: `gate_sheet.py`. Read tool refuses images over ~60 KB, so gate sheets use `--px 300` (2x2 whole ≈ 55 KB). Baseline sheets: `Visuals/m03-census-1130/whole.jpg`, `whole_holdout.jpg` (303, reviewer only).
- V-B verdict (`m03-review-2026-11-30-form-bands.md`): **D4 pass, D5 fail** (linear detrend hides the ~300-360 m spur repeat; full SE box dilutes it). Fix sent back to builder B: 240 m high-pass detrend, missing bearing fails unless `--no-d5`, output `numbers.json`. Box choice is per form, from the reading (comb sits in ~3000 0 4000 1500). Then V-B re-checks.
- V-B re-check: **D4 and D5 pass** (4 tests; CLI reproduced; merge run for real). Minor open: `--no-d5` with `--bearing` still runs D5. Tooling wave closed and committed.
- Orchestrator's own glance at `whole.jpg` (not a verdict, for the census brief only): SE E-W knife-line comb on 42/202; evenly spaced NNE parallel lines across the east floor on all Seeds, which C3 lacks.
- Wave 1 R done: reading `Explainers/m03-c3-reading.md`, 13 shapes (pictures `Visuals/m03-reading/`). Changes vs the SE reading: the rounded hill is the largest of a NNE chain of 3 knobs (shape 11), floor 0.8-1.5 km, SE spur spacing 550-850 m. The knob chain sits against the author's "one rounded hill" ruling, so V-R checks it hardest; if V-R cannot settle it, that is a reading-in-doubt escalation (VALIDATION §4).
- Wave 2 started in parallel: V-R (reading reviewer, opus) and C (census of `base_1130`, opus). If V-R corrects the reading, the census rows it touches are redone.
- V-R verdict (`m03-review-2026-11-30-reading.md`): PASS with corrections. Shape 11 is ONE rounded hill (498 m, ~135 m above the floor; the other bumps are 13-19 m dots at 20 m), agreeing with the author ruling, so no escalation. 13 spacing 600-1400 m (median ~900); 5 floor 0.5-1.2 km; 1 gains a third saddle at y~2100. Sent back to the reader (VALIDATION §1).
- C census done: pass 0 / partial 5 / fail 8; ranked in the forms table. Not re-run after V-R: no verdict changes.
- Reader applied the V-R corrections (agrees on 1, 5, 11 by its own DEM re-check). Reading final; committed with the census.
- Form run 1 (E1) started: opus builder, design below.

## Running agents (resume with SendMessage, do not restart)

- E1 builder (opus) → `data/relief_out/e1_try3`
- (diag floor stripes done: source = generator rills; form 2a designed below, starts after E1)


## Form run 1: E1 SE spur tips (reading #13), design (orchestrator, 2026-11-30)
- **Fault (census):** straight, evenly spaced ENE furrows (a comb), D5 0.25-0.26 at 320-360 m on 42/303 vs C3 0.00. **Target (reading, as corrected by V-R):** lumpy W/SW spurs ~600-1400 m apart (median ~900), irregular V valleys, tips only crossing the SE corner; body of the range off-Patch to the east.
- **Cause (code read):** `macro._post` adds spur relief from ONE periodic phase `u` (`_structure` E1 block, spacing `east_range_spur_m · U(0.75,1.3)` per Seed), so every spur has the same width, length, bearing and height; the skewed post-blur profile gives knife-line furrows.
- **Method (common route: discrete feature placement, as terrain tools scatter landform primitives, rather than one periodic function):** a Seed-drawn list of individual spurs along the range foot: gaps drawn from ~600-1400 m; each spur its own bearing (W to SW, splayed), length (tongue reach), width and height; the range surface = foot + the spurs combined with a soft max, so V valleys form between spurs of different size. Built in `_structure` (before the 120 m blur) as far as possible; the periodic `_post` spurs go. Any post-blur relief must be per-spur, not periodic.
- **Dials:** existing `east_range*` kept where they still mean the same; new spur-list dials logged with their source (reading #13).
- **Decoupling (D2):** `east_range=False` stays the old macro bit for bit; `test_east_range_moves_only_the_east` stays green; the quilt still picks from `east_range=False`.
- **Gates:** D4/D5 on reading #13's box, bearing 0 (spurs repeat N-S); D3 = no gate row in `validation.json` that passed in `base_1130` fails (Seeds 42/101/202); D6 contour pair; D7 hash re-run. Visual: opus reviewer, box + whole + 303.
- **Tries:** ≤ 3 for this method; stall rule applies.

## Form run 2a: floor stripes (reading #5), design (orchestrator, 2026-11-30)
- **Source (diag `Handoff/m03-diag-2026-11-30-floor-stripes.md`, Seed 42):** generator `_rills` (`generator.py:206-220`, called `:316`), 3.5 m deep, start at `RILL_A0_M2` = 2e4 m². Macro and macro+quilt show no parallel channels; the final does. The quilt's 1-2 m swales on a 0.3° floor split the flow into several lines, and every line past the threshold gets a rill.
- **Note:** rills were signed off by the author in Phase 2 Run 1b (`c41975e`). Changing them is the orchestrator's call under VALIDATION §4 (methods are the orchestrator's, author may overrule at milestone end); flagged here for the milestone summary.
- **Method (common route: channel extraction by drainage-area threshold keeps one trunk on a low-gradient floor):** cut a rill only on the main flow path(s): raise the start threshold so only the trunk(s) carrying the floor's own catchment qualify, and/or keep the single largest-area path per floor reach; side channels fade. No new randomness.
- **Split from 2b:** "creek along the apron toe" (#6) is a macro line change (`macro.py:338-347`), its own run after 2a.
- **Gates:** D4/D5 in reading #5's box with the bearing across the floor axis (~107°); visual: no parallel NNE lines on the floor on 42/101/202, kind holds on 303.

### E1 method 1 (discrete spurs), try 1 = `e1_try3` (builder report, not a verdict)
- Builder: `_east_spurs` (Seed list on stream 17, gaps 600-1400 m, median ~925; own bearing 238-262°, reach, width, height, curve per spur), soft max with the range slope in `_structure`; periodic `_post` spurs removed, per-spur crest lift instead. Dials `east_range_spur_gap_m`, `east_range_spur_bearing_deg`; `east_range_spur_relief_m` 70 → 40. New `tests/test_east_spurs.py`. pytest -m fast 26 passed.
- Builder's numbers: D5 42 0.138, **101 0.222 (fail)**, 202 0.000 (C3 0.00). D4 fails on every Seed against a C3+C4 band only a few % wide; 120-240 m relief 10-25 % below C3. By eye (builder): no comb; spurs weak, no distinct spur with a dark south flank.
- **Decision (orchestrator):** a "try" = one candidate sent through the gates; a builder may make ≤ 3 tuning runs inside it (here a1-a3). So this is method 1, try 1.
- **Decision pending:** the D4 band with one near-identical compare box is near zero width. Sent to V-B (gate reviewer, blind to the E1 numbers) to rule on a general band rule. Not changed by the orchestrator after seeing a fail.
- Running in parallel: haiku data-gate runner (D1-D7 → `e1_try3/data_gate.md`), opus visual reviewer (→ `Handoff/m03-review-2026-11-30-e1-try3.md`), V-B on the D4 band rule.
- D4 band rule (V-B, blind to E1 numbers): gate bug; band is now ±30 % of C3 at least, compare boxes only widen it. Applied in `form_bands.py` run() and VALIDATION §2 D4 row; test_form_bands 4 passed. **Re-run form_bands on e1_try3 before judging D4** (box 3000 0 4000 1700, bearing 350, `--compare C4:2000,0,4000,1500`).

## HANDOFF (usage limit reached, 2026-11-30)
- Running agents (resume with SendMessage, do not restart): data-gate runner (haiku) → `Tools/data/relief_out/e1_try3/data_gate.md`; E1 visual reviewer (opus) → `Handoff/m03-review-2026-11-30-e1-try3.md`.
- Uncommitted from this session: E1 try 3 code in `macro.py` (`_east_spurs` etc.), `tests/test_east_spurs.py`, diag doc + picture. Other sessions' uncommitted work unchanged (see `m03-orchestration-handoff-2026-11-30.md`); `GeminiReview/`, `score_test.json` untouched.
- Next step: read both E1 verdicts + re-run D4; pass → commit E1; fail → try 2 with the reviewer's biggest gap (likely more 120-240 m spur relief); then form 2a (rills, design above).
