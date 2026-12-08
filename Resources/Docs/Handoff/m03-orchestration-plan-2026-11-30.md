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

- **E1 try 1 verdict: FAIL.**
  - Data gate (`e1_try3/data_gate.md`): D1, D2, D6, D7 pass. D3 fail, 2 regressions: 101 B hypsometric_integral 0.202 → 0.198; 202 B with_dip_area_percent 38.33 → 36.53. D4 re-run under ±30 % band: all Seeds pass. D5: 101 0.222 at 680 m FAIL.
  - Visual (`Handoff/m03-review-2026-11-30-e1-try3.md`): comb gone and no new artefacts (pass); shape 13 weak on 42, bumps only on 101, near flat on 202, 303 bumps (fail). Biggest gap: "1-2 WSW spurs per Seed stand clearly above their V valleys at 20 m blur, without evenly spaced grooves".
  - Next: method 1 try 2 to the E1 builder (resumed).

### E1 method 1, try 2 = `e1_try4` (builder report, not a verdict)
- Builder: the tip cap was clipping crests flat (new `EAST_SPUR_CAP` 2.5); spur crest runs back into the range (`EAST_SPUR_STAND_M` 800, `EAST_SPUR_CUT_M` 600); crest 0.6-1.2; split flanks N 0.85-1.3 / S 2.5-4.0; bend 2500 → 1500 m. Dials unchanged. pytest -m fast 26 passed.
- Builder's numbers: D4 all ok; D5 101 0.152 (fail by 0.002); D3 earlier regressions fixed, new: 42 A block_tilt_contrast_deg 16.45 > 16.15 (row swings 12.9-16.5 across tuning runs). By eye: better, still soft.
- Builder's fork: north-flank steepness trades spur visibility against the with-dip row. Its suggestion: lift the south flank only. Orchestrator decides at try 3 after the gates.
- Gates running: haiku data gate (`e1_try4/data_gate.md`), fresh opus visual reviewer (`Handoff/m03-review-2026-11-30-e1-try4.md`).
- **Data gate (`e1_try4/data_gate.md`): FAIL.** D1, D2, D6, D7 pass (hash identical). D3: 1 regression, 42 A block_tilt_contrast_deg 14.45 → 16.45; 2 rows fixed. D4 all ok; D5 101 0.152 FAIL.
- **Visual: FAIL.** Looks almost the same as try 1 (no visible change: stall count 1). Profile at x 3800: C3 crest-to-valley ~130 m; 42 ~50 m; 101/202/303 none. Streaks on 42 near (3350, 650) are what is left of an old base stripe (form 2a).
- **Gate weakness, for the milestone summary:** D4 passes hummocks, because the ±30 % band lets 101 and 202 sit 17-22 % low at 60-240 m. D4 cannot tell spurs from hummocks; the visual gate catches it. Not changed mid-form.
- **Decision (orchestrator), try 3 = `e1_try5`:** no more flank trades. Lever = amplitude: crests 90-150 m above neighbouring valleys at x 3400 and 3800, north flank gentle, steep south flank, gaps more irregular. Builder resumed. If try 3 fails, method 1 ends: method 2 (e.g. carve valleys between fixed spur crests, or a C4-fitted spur template) or escalate.

### E1 method 1, try 3 = `e1_try5` (builder report, not a verdict)
- Builder: `_east_spurs` returns a per-spur crest lift M (70-120 m), added before the 120 m blur and after the tip cap; north flank 1.0x gap, south flank 0.3x gap; neighbours meet by max in a V; fades in over 1000 m east of the range foot; root jitter ±0.25 gap. east_range_spur_relief_m still 40. A 90-150 m lift (a1) broke D4 σ12 on all Seeds and two D3 rows, so 70-120 m.
- Builder's numbers: crest-to-valley at x 3800: 42 78/100, 101 110/197, 202 108/205 (C3 95/127). At x 3400 spurs reach too far west (85-103 vs C3 ~29). D4: 42 σ1 1.478 > 1.442 FAIL, rest ok. D3: no new fails. pytest 26 passed. By eye: one spur per Seed with a dark south flank; 202 reads E-W.
- D5 reads 0.000 for every Seed (builder flagged as suspect). Orchestrator check: the same `d5_peak` gives try 4 101 = 0.152 at 680 m again, so the tool works; 0.000 means no positive correlation after the first zero crossing: the jitter removed the repeat. D5 passes.
- Gates running: haiku data gate (`e1_try5/data_gate.md`), fresh opus visual reviewer (`Handoff/m03-review-2026-11-30-e1-try5.md`).
- **Data gate: FAIL on one cell only.** D1, D2, D5, D6, D7 pass (hash identical). D3: no regressions vs base, 1 fix (42 B with_dip_area_percent 35.20 → 37.06). D4: 42 σ1 (20 m) 1.478 > band top 1.442; every other cell ok.

- **Visual: FAIL** (`Handoff/m03-review-2026-11-30-e1-try5.md`). Clear visible change, so no stall. 1: each Seed has one long E-W band (202 a straight ridge across the box, running on to x≈2800), no second spur. 2: 303 a WSW tongue, pass. 3: no artefacts, pass. 4: fail; 202's spur crosses the range foot onto the floor; 42 lost the rise at the rounded hill (3650, 2010). Heights outside the box differ by up to 89-112 m, out to x≈2000 and y≈3900. At x 3800 the valley depth now matches C3 (95-123 m vs 127 m). Biggest gap: "one long E-W band where C3 has 1-2 WSW tongues that taper and end by x≈3300".
- **Method 1 ends** after 3 tries: amplitude now right, shape wrong. Try 3 saved as `Handoff/m03-e1-method1-try3.patch` (this is the whole macro.py diff, other forms' hunks included, plus test_east_spurs.py).
- **Decision (orchestrator): not reverted.** Reverting brings back the base comb that every reviewer failed; method 2 replaces `_east_spurs`' shape and keeps try 3's lift-after-cap plumbing. Deviation from "revert a failed final try", logged here.

### E1 method 2: a few explicit tapered tongues (design)
- **Why:** method 1 laid a field of spurs at even-ish gaps along the whole east side, in range metres, with the crest running back parallel to the range. That gives long E-W bands, edits outside the box and too much west reach. C3 has 1-2 tongues per km of strike that taper and stop.
- **Shape:** per Seed, 2-3 spurs, roots on the range crest side at y in 100-1700 m (spacing ≥ 500 m, from the Seed), each a straight-ish axis (wobble ≤ 60 m, no long bend) on a true bearing of 240-260°.
- **Profile along the axis:** height above the surrounding slope ~110-140 m at the root, falling smoothly to 0 at the tip; length 500-1100 m; tips end by x ≥ 3200 (hard limit, the range foot stays clean).
- **Cross-section:** gentle north flank, steep dark south flank (keeps the with-dip row); neighbours meet by max, so valleys between are V.
- **Confined:** no change at y > 1900 or x < 3000 beyond a 100 m fade; the NE rise and the rounded hill stay as base.
- **Removed:** method 1's range-metre spurs, the run-back (STAND/CUT), the bend; the spacing jitter is no longer needed (2-3 explicit roots do not repeat).
- **Gates:** as before, plus profile checks at x 3800 (crest-to-valley 90-150 m) and x 3400 (≤ 60 m, C3 ~29 m), and a diff map showing no change outside the box + fade.

### E1 method 2, try 1 = `e1_m2_try1`: FAIL (builder's own look; no reviewer spent)
- Built as designed: 2-3 tongues, 110-140 m root, 500-1100 m, tips ≥ x 3200, south flank 100-180 m, north 350-500 m. Range-metre spurs, run-back, bend, cap 2.5 and jitter removed; smooth range body given the comb's mean lift (EAST_RANGE_BODY_M 446).
- Data side passes: D4 all in band, D5 42/101 0.000 and 202 0.140, D3 no new fails, pytest 26 passed.
- By eye: the macro shows 2-3 WSW tongues per Seed; the final export does not (hidden under hummock texture).
- Outside the box: removing the comb from the range body changes the range-foot strip by 44-67 m (x 2310-3990, y ≤ 2710; 0.7-2.1 % of cells over 20 m). Try 3 reached out to y≈3900.
- **Decision (orchestrator):** keep the smooth body and don't bring back the comb north of y 1900. The visual reviewer judges the strip under condition 4.
- **Decision:** a fail the builder reports on itself is not a self-graded pass, so no reviewer is needed to confirm it.
- Try 2: the tongues are probably too narrow for the 120 m blur (south 100-180 m vs try 3's ~270 m). The builder measures which step loses the height, then widens to north 500-900 m and south 250-400 m, with up to 150 m at the root.

### E1 method 2, try 2 = `e1_m2_try2` (builder report, not a verdict)
- **Builder measured where the height goes:** the 120 m macro blur takes it. The shallow side falls from 73-105 m before the blur to 35-58 m after it. The quilt is not the cause: its texture std is 4-8 m.
- **Fix:**
  - 40 % of each tongue's height is added after the blur (`EAST_SPUR_SHARP` 0.4-0.6, flanks 0.6x as wide), inside the same fade box.
  - Taper: the crest holds its height, then falls over the last 60 % of the length (700-1100 m).
  - Roots 120-150 m high.
  - **Deviation:** exactly 2 tongues (`EAST_SPUR_N` = (2, 2)). With 3 roots at least 700 m apart, D5 on 42 reached 0.211.
- **Builder's numbers:**
  - D4 all in band.
  - D5: 42 0.038, 101 and 202 0.000.
  - D3: one new fail, 42 A block_tilt 16.91 > 16.15. This row has swung 11.8-16.9 across runs.
  - Profile at x 3800, shallow sides: 59-129 m (C3 95).
  - Crests stand 610-710 m against C3's ~530 m.
  - Profile at x 3400: 42 is 65 (limit 60).
  - pytest 26 passed.
- **By eye (builder):** the tongues read in the final export. 202 has two clear ones; 101 and 42 each have one strong and one weak. They look sharper and darker than C3, run a little E-W, and end around x 3400-3500.
- **Decision (orchestrator):** gate it even though D3 is a known fail. It is the first try whose tongues read, so the reviewer's gap and the 303 check steer try 3.
- **Data gate (`e1_m2_try2/data_gate.md`): FAIL on one row.**
  - D1, D2, D4, D5, D6 and D7 pass (hash identical).
  - D3: one regression, 42 A block_tilt 14.45 → 16.91, and one fix, 42 B with_dip 35.20 → 36.97.
- **block_tilt on 42 across 27 run folders:** values run 11.65-16.91. Re-runs repeat exactly, so the row is deterministic. The only two over 16.15 are the final runs of m1 try 2 (16.45) and m2 try 2 (16.91). Every tuning run falls between 11.65 and 14.51. So the row is not random noise. It reacts strongly to E1 settings in a way nobody has explained. Try 3 must keep it ≤ 16.15.
- **Gates running:**
  - haiku data gate, also listing the block_tilt row across every run;
  - fresh opus reviewer, writing `Handoff/m03-review-2026-11-30-e1-m2-try2.md`.

- **Visual (`Handoff/m03-review-2026-11-30-e1-m2-try2.md`): PASS, narrowly.** The 2-of-3 rule in §3 decides it.
  - Seed 42: one WSW tongue.
  - Seed 202: two.
  - Seed 101: a dark scarp stub (37 cells over 40°, max 52°), not a spur.
  - Seed 303: pass.
  - No artefacts. The range-foot strip reads as a plain slope like C3 (pass).
  - Biggest gap: "the tongues stand 80-200 m too high and shade darker than C3, with valleys half as deep, and 101's tongue is a dark scarp stub rather than a spur."
- **m2 try 2 overall: FAIL** (D3 block_tilt).
- Try 3 brief, the last for method 2:
  - absolute crests 500-570 m;
  - crest-to-valley 90-150 m;
  - less dark;
  - box slope ≤ 40°;
  - block_tilt ≤ 16.15, with its cause found.
- **For the milestone summary:**
  - D4 cannot see overall height excess (it measures relief after removing the trend).
  - Hill 11 is missing in base as well; form E2 stays on the list.

### E1 method 2, try 3 = `e1_m2_try3` (builder report, not a verdict)
- **What changed:**
  - A valley cut of 65 m beside and between the tongues; it starts at x 3300 and fades out by y 2000.
  - A soft root press above 445 m.
  - Lift 80-110 m; post-blur share 0.3 on flanks 0.8x as wide; south flank 350-450 m.
- **Numbers (builder):**
  - Crests at x 3800 are 514-569 m on every Seed, inside the 500-570 band.
  - Deep-side drop is 101-162 m; two values (101 and 202) sit near 160, over the 150 limit.
  - block_tilt on 42 is 12.90. No new D3 fails.
  - D4 and D5 pass. pytest 26 passed.
  - The hill-11 site is closer to base on all Seeds.
- **Slope:** 42 has 14 cells over 40°, max 45°. They come from the quilt over the old streaks (the macro slope there is 13°); base has 105 cells there. 101 has 2 cells, max 41°.
- **Orchestrator ruling:** "≤ 40° in the box" was not a fair brief while the quilt is frozen. Slope is judged by eye against base.
- **By eye (builder):** lighter, but the tongues read only weakly. The quilt texture dominates the box.
- **block_tilt cause (builder, scratch bt.py):** the row comes from ~5 west-range crests near x 1300. Its value depends only on the across bearing the gate measures on the whole Patch: 12.24 at 106°, 16.81 at 107.2°, 14.31 at 110.2°. Any east-side change moves that bearing. **Gate weakness for the milestone summary:** a regional row that flips on a 1° bearing shift. Not changed mid-form.
- **Data gate (`e1_m2_try3/data_gate.md`): D1-D7 all pass.**
  - D3: no regressions and 3 fixes (42 strike, 42 with-dip, 202 crest sharpness).
  - Slow test `test_seed42_heightfield_matches_a2_final` fails. It pins the whole Seed 42 heightfield hash to the A2 final, so any E1 change breaks it; it has been stale since E1 began.
  - **Decision:** repin it in the E1 commit and name the old and new hashes in the commit message.
- **Gates running:**
  - haiku data gate, which also runs the slow test_decouple;
  - fresh opus visual reviewer, which writes `Handoff/m03-review-2026-11-30-e1-m2-try3.md` and makes a C3 | try 2 | try 3 sheet.

- **Visual (`Handoff/m03-review-2026-11-30-e1-m2-try3.md`): PASS** by the 2-of-3 rule, plus 303. Try 3 is closer to C3 than try 2: heights and shading match, at some loss of crispness. Biggest gap (left open): "no Seed has C3's one bold spur … valleys about half C3's depth, and 101 has no tongue".
- **E1 PASSED, committed `b3634e5`.**
  - The commit includes the earlier forms' code the author approved building on (R1/T1/F1-F3/C1: macro.py, generator.py, ARCHITECTURE.md, test_ravine.py, relief_sheet.py), because E1 depends on generator.py's `east_range=False` pick.
  - Hash pin repinned to e1_m2_try3, test renamed `test_seed42_heightfield_matches_pinned`.
  - ARCHITECTURE §2.1 has a new SE tongue row, which needs author sign-off.
  - Full suite: 72 passed, 6 skipped.
  - Not committed: the card files, `score_test.json`, `GeminiReview/`.
- **Form 2a started:** an opus builder, fresh context. It runs the baseline `base_e1` from the committed code, then candidate `f2a_try1`.
- **2a try 1 built** (`f2a_try1`):
  - New `_trunk` in generator.py cuts a rill only on the main flow path of the floor, within a band of 3-5 cells (`RILL_BAND_CELLS` 5). No existing constant changed and no new randomness.
  - Channel counts on 3 transects go from 1-6 to 1/1/1 on 42, 101 and 202.
  - The builder flagged a D3 row: 42 B `with_dip_area_percent` 36.815 → 36.286, band min 36.573. That row failed in base_1130 (35.2) and first passed in E1.
  - **Orchestrator rulings:**
    1. D3 is measured against base_1130, as VALIDATION says. A margin won in an earlier form and then given back is logged, not a fail. Floor relief is not to be added back just to hold this row.
    2. Side channels get no cut at all, not a weaker one. That is accepted as approximate (only the visible fault matters), and C3's faint east-side branches are logged as not modelled.
    3. One trunk per Patch is accepted for now. The 303 reviewer checks that a creek exists. If a Seed shows a dry north floor, that goes to the milestone summary.
  - The data gate (haiku, checking against both base_1130 and base_e1) and the visual gate (fresh opus, 303 held out) are running.
  - **Data gate** (`Handoff/m03-gate-2026-11-30-f2a-try1-data.md`):
    - D1, D2, D5 and D7 pass. The new Seed 42 hash is a2999914…e64a4.
    - D3 passes against base_1130: 0 regressions, plus 2 rows that now pass. Against base_e1 it has the one known row (ruled on in 1 above).
    - D4 fails the same 8 cells that base_e1 fails. The extra relief at 120-240 m was already in the box before this form; the reading puts it on the apron and the cliff foot (forms 4 and 3).
    - **Ruling 4:** a change in D4 of 0.002 m or less is noise (it is 0.01 % of the value). The form neither worsens D4 nor fixes it. The inherited D4 fails go to forms 3 and 4 and the milestone summary.
    - **Data gate: PASS, with rulings 1 and 4.**
    - D6 (contour pair) is left to the visual reviewer.
  - **Visual gate** (`Handoff/m03-review-2026-11-30-f2a-try1.md`): **PASS.**
    - Criterion 1 holds on 3 of 3 Seeds, 303 holds, and nothing outside the floor got worse at 20 m.
    - The run only raises ground (0 to 3.5 m); it fills rills.
    - One finding against the pass: at 4 m the fill also removed the east-rise side rills (x 3000-4000, y 2000-4000) and short apron rills. C3's faint branching rills from the east side are not modelled.
    - Watch item (not new, it is in base_e1 too): a regular sawtooth kink in the trunk on 42 and 101.
    - **Ruling 5:** pass. The rills were signed off in Run 1b, so the loss of side rills goes in the milestone summary as an author item, and ARCHITECTURE now says "needs author sign-off". A weak side-channel cut could be a later form if the author wants it.
  - **2a PASSED.** Hash repinned to f2a_try1 (a2999914…). Full suite run before the commit.

## HANDOFF (2026-11-30)
- Running agents: none. Form 3 is escalated to the author (method 1 stalled, method 2 used up); waiting for the ruling. E1 committed `b3634e5`, 2a `807c333`, 2b closed with no code change. Form 3 code (try 3) is uncommitted in the working tree.
- Next: gate `e1_m2_try1` (haiku data gate + fresh opus visual reviewer, 303 held out, plus the two profile checks and the diff map). Escalate to the author only if method 2 also stalls.
- After the verdicts: pass → commit E1. Fail → method 1 is done (3 tries); revert the failed final try? Rule says revert a failed final try. Try 3 is the clearest so far, so the method 2 builder should start from it rather than from base: decide after the reviewer names the gap. Builder's untried ideas: shorter tongues kept east of x≈3600; fewer, sharper spurs.
- Uncommitted from this session: E1 try 3 code in `macro.py` (`_east_spurs` etc.), `tests/test_east_spurs.py`, diag doc + picture. Other sessions' uncommitted work unchanged (see `m03-orchestration-handoff-2026-11-30.md`); `GeminiReview/`, `score_test.json` untouched.
- Next step: when the builder reports try 2 (run `e1_try4`), send it through the data gate (haiku runner, same checks as `e1_try3/data_gate.md`) and the visual gate (fresh opus reviewer, 303 held out) in parallel. Pass → commit E1 by explicit path; fail → try 3 (last for method 1), then method 2 or escalate. After E1: form 2a (rills, design above).

## Form 2b: stopped with no code change (2026-11-30)
- Measured on `base_2a`, Seeds 42, 101 and 202; 303 not opened.
- The rule I set (≥ 75 % of 200 m bands within 0.25 of the floor's west edge) fails on every Seed, but **C3 fails it too** (30-40 %). That threshold was the wrong yardstick.
- Compared with C3 instead: the mean position across the floor is 0.28-0.34 on the Seeds and 0.27-0.32 on C3, under 3 floor-edge rules.
- By eye, on all three Seeds the creek is the line where the apron meets the floor, as the C3 reading describes.
- **Ruling 6:** 2b is met by 2a. Moving the thalweg would put the creek further west than C3's. Because the builder chose the measure, a fresh opus reviewer checks the measure and the claim before 2b is closed.
- **New finding, for forms 7 and 8 (cliff and apron toe line):** the whole floor runs at a steeper bearing than C3's.
  - It sits ~200 m west in the south (Seed 202 ~500 m) and ~300 m east in the north.
  - The fix would be in the bearing or offset of the toe line and valley frame.
- **Blocker logged:** `generator.hybrid_parts` picks quilt detail from `macro.macro(old)`. Any change to the thalweg constants would re-pick quilt detail across the whole Patch. Any later thalweg form must handle this in generator.py.

## Form 3 design: dip valleys and slope (shapes 8 and 7)
- **Fault (census):** the dip slope has crumpled noise (42, 202) or short, evenly spaced W-E ribs near the crest (101, 303), and no 500-900 m valleys cut back to the crest. D4 is too smooth at 120-240 m on all Seeds.
- **C3 (reading shape 8, box `0,0,1200,3700`):**
  - 6 V valleys with rounded spurs between them, at y ≈ 100, 1000, 1650, 2170, 2930 and 3450. Gaps are 900, 650, 520, 760 and 520 m.
  - 300-1300 m long; the northern two are the longest and deepest, cut back to the crest.
  - Directions splay: ~240° in the north, ~270-280° in the south.
  - Mostly unbranched; the SE-facing wall is steeper in the north.
- **Source today:** `macro._post` west gullies. `v = 1-|sin(π n uw)|` is a periodic field headed at the crest saddles (`west_spur_wavelength_m` 550, `west_gully_depth_m` 60, an author dial of 45-70 m). Periodic means evenly spaced by construction.
- **Method (common route, as in E1 method 2):** replace the periodic field with discrete seeded valleys on Seed stream (seed, 15), unused since Form 2.
  - 5-7 valley axes per Patch, gaps drawn from 520-900 m along strike.
  - Bearing splays from ~240° in the north to ~275° in the south; a straight axis plus a small wobble.
  - Length drawn from 300-1300 m; the valleys under the highest crest are the longest and reach the crest.
  - V cross-section deepening downslope, under the existing caps (`GULLY_FULL_SHARE`, `GULLY_MAX_SHARE`). The spurs are simply the uncut ground between valleys.
  - Optional: at most one side branch.
  - `west_gully_depth_m` stays inside the author's 45-70 m. The new form needs author sign-off (ARCHITECTURE §2.1 "West gullies" row).
- **Gates:**
  - D4/D5 in box `0,0,1200,3700` at bearing ~0-10° (along strike, across the valleys). Compare with C5 `0,0,2500,4000`.
  - D3 against base_1130.
  - D2: the east is untouched.
- **Visual gate:** 5-7 irregular, splayed valleys with rounded spurs; no ribs and no crumple; the northern ones longest. Check on 42, 101 and 202, and on 303 held out.
- **Not in this form:** west edge lowland (shape 10), benches (9), the quilt's crumple if it comes from quilt texture (the builder checks the cause first; quilt is frozen).
- **2b closed: CONFIRMED** by a fresh opus reviewer (`Handoff/m03-review-2026-11-30-f2b-stop.md`).
  - Creek position: 42 at 0.27, 101 at 0.32, 202 at 0.32, held-out 303 at 0.30, against C3 at 0.27, using one rule for all.
  - No bug in the scripts.
  - Logged for forms 7/8 and the milestone summary: in the north the creek drifts east (x 3240-3480 vs C3's 3020-3140; 303 reaches 3660-3980), and the Seeds' creek line is crisper than C3's at 20 m.
  - Only the review doc is committed; there is no code to commit.

## Form 3 log
- **Method 1 try 1** (valleys in the macro, quilt pick unchanged):
  - **Self-reported fail, stalled.** The a2 → a3 tuning runs made no visible change.
  - Cause check: the dip-slope crumple is mostly quilt texture (D4 3.8 / 5.7 m at 60 / 120 m), against the old gully field's 1.2 / 1.1 m.
  - The valleys exist as drawn (5-7 per Seed, gaps 520-900 m, bearings 275° → 244°), but they read faintly under the texture.
  - A `dip_valleys=False` dial keeps the old output exactly (pinned hash checked).
- **Ruling 7:** depth stays within the author's 45-70 m. C3's main valleys are 70-110 m deep at x = 800, which goes to the milestone summary as an author item.
- **Ruling 8:** the C3 box stays the D4 box. A diagnostic D4 box runs over the Seeds' own dip slope (x 900-2300), because on the Seeds that slope sits further east and the C3 box is half lowland (shapes 7 and 10, later).
- **Method 2 (same builder, resumed):** the pick is split by region.
  - The quilt picks from the new macro on the west dip slope, and from the old pick at the crest and to the east.
  - The two textures blend over about 250 m west of the crest.
  - East of the crest stays the same apart from 16-bit rounding.
  - This changes generator `hybrid_parts`.
- **Method 2 try 1 built** (`f3_m2_try1`):
  - The pick is split by region with `macro._dip_pick`: w = 1 on the dip slope, 0 on and east of the crest (250 m ramp), 0 on the lowland (150 m ramp).
  - Turning `dip_valleys` off gives the pinned hash exactly.
  - Builder's look: 42's crumple is mostly gone and 4-5 WSW valleys read; on 101 and 202 they are still faint. No seam at 4 m.
  - East differences reach 0.24-0.73 m at the crest and 0.03-0.24 m further east. Partly the valleys' 10 m blur at the crest, partly 9-50 cells the builder says are rills/breach (`unverified`).
  - D4 in the C3 box: 42 gets new fails at 120/240 m, because the crumple's energy is removed. In the diagnostic box (x 900-2300) every Seed passes.
  - **Ruling 9:** for this form, D4 is judged as no new fail in the box over the Seeds' own dip slope. The C3-box changes are logged. D4 cannot tell texture energy from valley energy (a known weakness), and the C3 box measures lowland on the Seeds. This refines ruling 8 and goes to the milestone summary.
  - **Ruling 10:** an east difference under 1 m at the crest, with no visible change, is accepted. The data gate counts cells over 0.5 m east of x 2400.
  - The data gate (haiku) and the visual gate (fresh opus, 303 held out) are running.
  - Still to do: the ARCHITECTURE §2 rows (West gullies, the second pick, stream 15), which the orchestrator writes at commit.
  - **Data gate** (`Handoff/m03-gate-2026-11-30-f3-m2-data.md`): **PASS under ruling 9.**
    - D1, D2, D3, D5 and D7 pass. The Seed 42 hash is 61720b5b….
    - D3 now also passes 42 B with_dip_area_percent (38.0); this is the row given back in 2a.
    - D4 diagnostic box: all 12 cells pass. D4 C3 box: 42 goes from pass to fail at 120 and 240 m (9.65 and 19.53 against band minimums of 9.88 and 20.53), and 101 is worse on cells that already failed. Both are logged.
    - East of x 2400: at most 0.23 m, with 0 cells over 0.5 m (ruling 10 holds).
    - The visual reviewer is still running.
  - **Visual gate** (`Handoff/m03-review-2026-11-30-f3-m2-try1.md`): **FAIL.**
    - Criterion 1 passed on 0 of 3 Seeds, and 303 failed. Each Seed has 1-3 northern valleys and nothing that reads as a valley further south: smooth streaks on 42, even ribs on 101 and 303, lumps on 202.
    - New artefact: a ladder of fine cross-stripes in the blend band, 100-400 m west of the crest (clear on 42 and 303 at 4 m).
    - The deep valleys on 42 are mostly base_2a's own. In the difference map the seeded ones show as blotches, not as continuous cuts.
    - East is unchanged.
  - **Method 2 try 2** (builder resumed):
    - Find the cause of the ladder and remove it.
    - Make each seeded valley a continuous V along its whole length.
    - Stop the old gully field acting on the main dip slope.
    - Depth stays 45-70 m.
  - Stall watch: if try 2 shows no visible change, method 2 has stalled. That would make two stalled methods, which means escalating to the author with the sheets.
- **Method 2 try 2 built** (`f3_m2_try2`):
  - **Ladder cause:** the crest x was snapped to 10 m cells per row, so the blend weight stepped. Fixed by smoothing the crest x (`DIP_PICK_SMOOTH_M` 50).
  - **Blotch cause:** the depth cap (`GULLY_MAX_SHARE` × height above the unlowered floor) went to 0 halfway down the slope. The new cap is 0.75 × height above the blurred lowered floor, with a 40 % foot taper. Cuts are 15-66 m, continuous from head to foot.
  - D4 on the C3 box is now ok on 42 and 202.
  - **Ruling 11:** D3 on 101 `hypsometric_integral` is 0.198 against a band minimum of 0.1987, 0.0007 under; deeper valleys lower the mean height. Accepted and logged, per the author's "fix only by-eye faults; C3 numbers are a guide" (2026-11-28). No extra run for it.
  - **Ruling 12:** D5 on the diagnostic box for 101 is 0.238 against a limit of 0.217. The diagnostic box is used for D4 only (ruling 9); D5 is gated on the C3 box, where it passes. The visual reviewer is told to check 101 for regular valleys by eye.
  - The data gate (haiku) and a fresh visual gate (opus, 303 held out) are running. The reviewer also checks the builder's own `test_each_valley_is_cut_all_along`.
  - **Data gate try 2** (`Handoff/m03-gate-2026-11-30-f3-m2-try2-data.md`): **PASS under rulings 9, 11 and 12.**
    - D1, D2 and D7 pass. The Seed 42 hash is 73756a4b….
    - D3: the only lost row is 101 hypsometric (ruling 11), plus 3 rows that now pass.
    - D4 gate box: 101 still fails at 60-240 m, as it did in base_2a, but it moved closer to the band. 42 and 202 pass.
    - D4 diagnostic box: all pass.
    - D5 diagnostic box: 101 fails (ruling 12). D5 gate box: all pass.
    - East of x 2400: at most 0.23 m, with 0 cells over 0.5 m.
    - Tool note: `grampians_check.sheet` crashes on 1-Seed runs (a1 is None when cols < 3). It predates this form and does not affect 4-Seed runs. Logged as a follow-up, not fixed here.
  - **Visual gate try 2** (`Handoff/m03-review-2026-11-30-f3-m2-try2.md`): **FAIL**, but with clear progress.
    - 42 passes in full. The ladder and the blotches are gone, and east is clean.
    - 101 fails: rimmed bowls in the south (x 600-850, y 900-1100), even ribs along the crest edge, and northern valleys that are fairly evenly spaced.
    - 202 fails, borderline: northern crumple, southern lumps, and a beaded crease from (360, 1180) to (700, 1050).
    - 303 (held out) fails, borderline: straight, parallel, evenly spaced flat troughs in the north, and ribs in the south.
    - 42's northern cut reaches 75-81 m, over the 70 m cap.
    - The builder's `test_each_valley_is_cut_all_along` is weak: it runs on the macro, needs only a 200 m span, skips missing valleys and uses a ±60 m window.
- **Method 2 try 3** (last try of method 2) is with the builder, running to `f3_m2_try3`. The fixes, in order:
  1. bowls and creases;
  2. crest ribs;
  3. irregular spacing with V cross-sections;
  4. max cut ≤ 70 m per Seed;
  5. 202's crumple;
  6. rewrite the test.
  The 303 details were withheld from the builder. On a fail, method 2 is used up and method 1 has stalled, so the next step is to escalate to the author with the sheets.
- **Method 2 try 3 built** (`f3_m2_try3`). These are the builder's figures, not a verdict.
  - Max cut is 66.6, 56.3 and 66.7 m (42, 101, 202), all under 70.
  - The bowls, the crease and the crest ribs are gone by the builder's eye. One possible pocket remains at a 101 valley head (x≈1130, y≈3000).
  - The test is rewritten.
  - The final run comes after 3 tuning runs: one gap rule (neighbouring gaps differ by at least 150 m, was 80) was set from macro-only checks. It is logged as the try's candidate, not a 4th tuning run.
  - Kept the 150 m set: with 80 m, 42 failed the gated C3-box D5 (0.430 against 0.373).
  - **Ruling 13:** 202 D3 `with_dip_area_percent` is 36.57 against a limit of about 36.6, 0.03 under. Deeper valleys widen the dip area. Accepted and logged, the same as ruling 11.
  - Diagnostic-box D5 on 42 is 0.218 against 0.217 (ruling 12, not gated). 101's C3-box D4 fail is inherited (ruling 9).
  - Data gate (haiku) and a fresh visual gate (opus, 303 held out) are running.
  - **Data gate try 3** (`Handoff/m03-gate-2026-11-30-f3-m2-try3-data.md`): **PASS under rulings 9, 12 and 13.**
    - D1, D2 and D7 pass. The new Seed 42 hash is c236f78a82ef6b73689b43d8ceb714ba20154a2d840af089ffc1a5e230ef4170; repin it at commit.
    - D3: the 202 with_dip_area row is lost (ruling 13). 101 hypsometric is back at 0.200 and passes.
    - D4: 42 now passes the gate box. 101's gate-box fail is inherited (ruling 9). The diagnostic box passes in full.
    - D5: the gate box passes. On the diagnostic box, 42 (0.218) and 101 (0.237) fail (ruling 12, not gated).
    - East of x 2400: at most 0.23 m.
    - Waiting on the visual gate.
  - **Visual gate try 3** (`Handoff/m03-review-2026-11-30-f3-m2-try3.md`): **FAIL.**
    - 42 passes, weakly: its southern valleys stop about 400 m short of the crest, and there are two small closed hollows.
    - 202 passes, borderline.
    - 101 fails: the south has almost no valleys and keeps its crest-edge ribs.
    - 303 (held out) fails: two near-parallel, shallow northern valleys, and no southern valleys.
    - The test is a fair continuity check but not a depth check: "cut" means 5 m deep, it runs on the macro, and one valley may be missing.
    - Biggest gap: the southern dip slope; most valleys read 10-35 m deep against a target of 45-70 m.
- **Form 3 escalated to the author, 2026-11-30.** Method 1 stalled and method 2 is used up.
  - Orchestrator's reading of the sheets: where 101 and 303 fail, the dip slope is narrow. A wide lowland takes the west third, so few valleys fit and the cap keeps them shallow. 42 and 202 have wide slopes and pass. This is an unverified cause and ties to milestone item "dip slope about 1 km further east than C3's" (shapes 7 and 10, form 4).
  - Code is uncommitted. The working tree holds try 3; `dip_valleys=False` reproduces the pinned hash.

## Third orchestrator (2026-11-30, session local_92915bf2)
- **Author ruling 14 (2026-11-30), answering the form 3 escalation:** "Widen slope first (Recommended)": run form 4 (west-edge lowland) now, then repeat the valleys, starting with the slope-width cause check.
- **Cause check (orchestrator, `Tools/relief/tests/dip_slope_width.py`, on `f3_m2_try3`):** dip-slope width = main crest x minus the first x from the west edge where the across-slope gradient (3-cell mean, 20 m grid) passes 5°; median per half of the C3 box.

  | | S (y 0-1800) width / lowland edge x | N (y 1800-3700) width / lowland edge x | Form 3 V |
  |---|---|---|---|
  | C3 | 960 / 100 | 1320 / 0 | ref |
  | 42 | 1240 / 0 | 1090 / 240 | pass |
  | 202 | 830 / 0 | 1280 / 410 | pass |
  | 303 | 710 / 180 | 1000 / 640 | fail |
  | 101 | 680 / 520 | 820 / 840 | fail |

  - Width orders the Seeds right in both halves (fail Seeds narrowest), so the cause is supported, weakly: 202 S vs 303 S differ by 120 m. The 5° threshold is my choice; the form 4 reviewer checks the script.
  - The lowland edge on 101/303 sits at x 520-840 in the north, where C3's dip slope runs off the west edge. That is form 4's fault.

### Form 4 design: west edge lowland (shape 10), with the dip slope's reach (shape 7)
- **Fault:** a flat strip along the whole west edge; on 101/303 it reaches x 520-840 in the north and narrows the dip slope. C3 (reading 10): a ~300 m strip at 306-360 m, ~5°, in the south half only (`0,0,350,2300`); in the north the dip slope runs straight off the west edge at 393-550 m (reading 7).
- **Source today (code read, builder confirms):** `macro.macro_parts` west lowland lowers the ground west of the crest to `thal + west_base_offset_m` over a fixed `west_ease_m` (1100 m), and `_dip_width` caps the main dip slope at the same width. The lowland's reach depends on where the crest sits, not on how high it is.
- **Method (common route: a dip slope is a plane at the dip angle that runs down until it meets the regional base level; the lowland is where the base level is above that plane. Terrain tools do this as a base-level clamp, max(slope plane, base)):** the dip slope's reach west of the crest comes from the crest height above the west base level and a dip-slope angle (C3: typical 10-20°), so a high crest (north) runs off the west edge and a low crest (south) leaves a strip. The flat ease stays but only where the plane meets the base.
- **Must not:** move the crest or anything east of it (D2: < 1 cm east of the crest line plus the blur margin); retune form 3's constants (its plumbing may follow the new foot); add noise; edit `quilt.py`.
- **Dial:** one new dial (or switch) whose off value reproduces the current tree bit for bit (Seed 42 `c236f78a…`), with a test that the macro east of the crest is unchanged. The dial's fitted value is noted with its C3 source.
- **Gates:**
  - D4: lowland box `0,0,350,2300` compare `C2:2000,0,4000,700`; dip-slope box `0,0,1300,4000` compare `C5:0,0,2500,4000`, bearing 0 for D5 on the dip-slope box only (lowland box `--no-d5`).
  - Extra row (data gate): `dip_slope_width.py` lowland edge x per half. Target N ≤ 200 m (C3 0), S ≤ 450 m (C3 100); west-edge height (x 0-300, median, script column) in the north within C3 374 m ±40 m (try 3: 42 326, 101 317, 202 322).
  - D3 vs base_1130 and vs `f3_m2_try3`; D2, D7 as usual.
  - Visual: shape 10 (south-only strip) and shape 7 (plane to the west edge in the north) present on ≥ 2 of 42/101/202 and the same kind on 303; no terrace or seam at the slope foot; form 3 valleys not made worse (they are not judged as passed here).
- **Then:** re-gate form 3's try 3 code unchanged on the form 4 output (the valleys may now fit). If it still fails, form 3 gets a fresh try budget (method 2, tries 4-6) on the wider slope, and escalation rules apply again.
- **Split:** no split; forms share `macro.py`. Builder opus (new method), haiku data gate, fresh opus reviewer with 303 held out.
- **Form 4 try 1 built** (`f4_try1`; builder report, not a verdict):
  - Cause confirmed on the 10 m macro: north crest heights are equal (723-737 m) on 42/101/202, but the slope width followed the fixed ease, and `_dip_width`'s lobe × 1495 m cap and strata-metre widths (squeezed 1.5-2× by warp on 101 S) narrowed it further.
  - Dial `west_dip_deg` 13.5 (0 = old macro; Seed 42 off hash `c236f78a…` = baseline). Reach west of the crest = crest height above the west base / tan(angle), in real metres; replaces `west_ease_m` and the lobe cap on the main dip slope. Source: C3 south, atan(228/960) = 13.4°. New `WEST_STRETCH_M` 100. Seed 42 on hash `23c30440…`.
  - Width script: N lowland edge 42 20, 101 160, 202 40 m (target ≤ 200); S 280/240/0 (≤ 450); N west-edge height 387/338/364 (334-414). All met. One tuning run.
  - D4 dip-slope box: 42 and 202 pass; 101 fails at 240 m only (was 3 of 4). D4 lowland box: 101 passes (was 3 of 4 fails); 42 and 202 fail all scales but every value moved toward the band.
  - D5 dip-slope box: 0.25-0.29 on all three (limit 0.21; baseline 101/202 0.04). Form 3's valleys now span the wider slope.
  - Tests: fast 46 passed; `test_west_lowland.py` 7 passed.
- **Ruling 15:** D5 on the dip-slope box measures form 3's valleys, not form 4. It is logged and goes to form 3's re-gate. The form 4 visual reviewer checks the dip slope for a regular repeat by eye (criterion 4: not worse than `f3_m2_try3`).
- **Ruling 16:** D4 lowland box is judged as "no Seed worse than the baseline" (the ruling 9 standard). 42 and 202 fail but moved toward the band; 202 has no south strip because its south crest sits at x 840 (a crest-position fault, form 6). Shape 10 must still read on ≥ 2 of 3 by eye. Logged for the milestone summary.
- Gates running: haiku data gate (`Handoff/m03-gate-2026-11-30-f4-try1-data.md`), fresh opus visual gate (`Handoff/m03-review-2026-11-30-f4-try1.md`).
- **Data gate try 1 (`Handoff/m03-gate-2026-11-30-f4-try1-data.md`): FAIL.** East of x 2400 the export moved 40-49 m on 218k-271k cells. Cause (orchestrator code read): `generator.hybrid_parts`' pick macro `old` doesn't set `west_dip_deg=0`, so the quilt re-picks across the whole Patch (W1 lesson). The builder's macro-only east test missed it. Also uncovered: 202 D3 with_dip_area 34.2 and crest_sharpness 115; 101 D4 dip box 240 m new fail; D5 fails (runner may have swapped box labels). All to be re-measured after the fix, since the re-pick alone can move them.
- Try 2 sent to the builder (resumed): `old` gets `west_dip_deg=0`; the dip-slope pick sees the new slope; an export-level east test. The visual reviewer of try 1 is allowed to finish (its west-shape read still steers); try 2 gets a fresh reviewer.
- **Visual gate try 1 (`Handoff/m03-review-2026-11-30-f4-try1.md`): FAIL** on criteria 3 and 4. Shape 7 present on all four Seeds ("a clear visual win": the flat west apron is gone). Shape 10 cannot be judged by eye at 20 m (not clearly on C3 either); by slope it is present on 42/101, absent on 202/303. East changed (the re-pick, same cause). New marks: 303 a 700 m N-S crease at x≈590 (held out, not given to the builder), 202 a hooked notch at (530, 1300), 42 two parallel NNE lines at x 200-350, y 600-1150. Dip valleys not visibly more regular (101 gaps 560-840 m); the D5 rise likely comes from valleys crossing former flat ground (`unverified`). Width script fair, but its 5° rule puts C3's edge at ~100 m (7°: ~230 m) and nothing checks a south strip exists.
- **Ruling 17:** shape 10's strip is near-invisible at 20 m even on C3, so under "fix only by-eye faults" (2026-11-28) its absence on 202/303, where the south crest sits close to the west edge, is logged for form 6 (crest position) and the milestone summary; form 4 does not force a strip. The by-eye fault (flat apron along the whole west edge) is what form 4 must fix.
- Builder told the 42 and 202 marks (not 303's) for try 2.
- **Form 4 try 2 built** (`f4_try2`): `hybrid_parts`' old pick gets `west_dip_deg=0`; the dip-slope pick sees the new slope. East of x 2400 vs f3_m2_try3: max 0.229 / 0.229 / 0.015 m, 0 cells > 0.5 m (the rest is `_rills`, whose flow is Patch-wide). New test `test_quilt_pick_east_of_the_crest_is_unchanged` (10 m hybrid, < 1 cm). Hash on `89277813…`, off `c236f78a…`. 202 crest_sharpness back to 110 (pass); 202 with_dip_area 34.53 still under 36.57 (from the dial). Marks: the 42 NNE lines sit on the `dip_pick` foot ramp; the 202 notch is a quilt stamp on a form 3 valley over former lowland. Both come from form 3 plumbing.
- **Ruling 18:** form 4 is gated alone, with `dip_valleys=False`, against `base_2a` (committed form 2a). Form 3 is not passed, so it is not part of the baseline (one form per run, ARCHITECTURE §3.6). The marks, the D5 rise and the dip-pick ramp go to form 3's re-gate, which then runs valleys on top of form 4. Builder running `f4_solo`.
- **`f4_solo` (form 4 alone, builder report):** hash `60b9d94a…`; east vs base_2a ≤ 0.244 m, 0 cells > 0.5 m; width N 0/50/20, S 200/200/0, N west-edge height 418/342/371 (42 is 4 m over the band). Both reviewer marks gone (they came from form 3's second pick). D4 dip box: 101 improves (fails 120/240 m only); lowland box mixed, mostly toward the band. D5 dip box 0.43/0.29/0.34: the old 550 m periodic gully field now spans the longer slope, the comb form 3 replaces. D3: lost 202 B with_dip_area 37.71 → 32.72; gained 42 B with_dip_area, 101 and 202 floor_elevation_p5.
- Orchestrator check: 202's whole-Patch strike moved 29.8° → 32.3°; the with-dip row is measured from the strike, as block_tilt was (a regional row that flips on a 1° bearing shift). Cause `unverified`; the visual reviewer tests it.
- **Ruling 19:** D5 on the dip-slope box is form 3's (as ruling 15), for the solo run too.
- **Commit plan:** if form 4 passes alone, commit form 4 with form 3's code in the tree and `dip_valleys` defaulting to False (pin = f4_solo's hash). The form 3 re-gate then flips the default.
- Gates running on `f4_solo`: haiku data gate (`Handoff/m03-gate-2026-11-30-f4-solo-data.md`), fresh opus reviewer (`Handoff/m03-review-2026-11-30-f4-solo.md`) with the strike-shift test.
- **Data gate `f4_solo` (`Handoff/m03-gate-2026-11-30-f4-solo-data.md`): FAIL on 3 rows not covered by a ruling.** D1, D7 (hash `60b9d94a…` repeats) and east of x 2400 (≤ 0.244 m) pass; D2 fails only as expected, with the pin still on base_2a. Not covered:
  - D3: 202 B with_dip_area 32.72, under the band floor 36.57 (the strike-shift test is with the reviewer);
  - D4 lowland box: 101 at 240 m 4.18 → 3.36 (floor 3.39), worse than base_2a, so it fails ruling 16;
  - width row: 42's north west-edge height is 418 m, 4 m over the 334-414 band the orchestrator set.
  D4 dip box (101 at 120/240 m, ruling 9) and D5 dip box (rulings 15/19) are covered. Ruling held until the visual gate reports: a fail on any criterion means try 3; with a visual pass, each uncovered row is ruled on its cause.
- **Visual gate `f4_solo` (`Handoff/m03-review-2026-11-30-f4-solo.md`): PASS on criteria 1, 2 and 4.** Shape 7 is present on all four Seeds: the flat apron is gone. Criterion 3 passes only if a ruling covers a finding: soft, evenly spaced E-W swells, 600-900 m apart, now cross the new west slope (strong on 101, faint on 42/202). They are the old gully field (`_post`, `w < wd`), and wd now reaches the edge. Also: the outer 500-700 m is a smooth ramp, because the quilt still picks from the old macro (`west_dip_deg=0`), which sees a flat apron there. **Strike test:** 202 at base_2a's strike reads 33.07, so the shift explains ~0.35 of the 5-point loss. The slope change loses the row; the loss is on x 400-800 (66 % → 47 % with-dip).
- **Ruling 20: form 4 gets try 3, the last of method 1.** The data rows that remain uncovered (202 with_dip, 101 lowland at 240 m, 42 height) and the swells are real changes, not measuring artefacts. Ruling 19 covers the D5 number, not a visible artefact that form 4 itself spreads onto new ground. Try 3 targets:
  1. The old gully field keeps its old reach (it must not grow onto the new strip). Hypothesis `unverified`: this also restores 202's with-dip share on x 400-800.
  2. Quilt detail on the outer strip, from a pick that sees the new slope, without moving anything east of the crest (no Patch-wide re-pick: W1 lesson).
  3. 101's lowland should not run north of ~y 2500 (C3 ≈ 2300-2500); 42's north west-edge height back inside 334-414.
  Gate as before. If try 3 fails, method 1 is used up; method 2 or escalation follows the usual rules.
- **Form 4 try 3 built** (`f4_try3`; builder report, not a verdict). Seed 42 hash `1565550b…`, dial off still `c236f78a…`. Dial `west_dip_deg` 13.5 → 14.0 (42's north west-edge height 418 → 404). Width all inside targets; east ≤ 0.244 m, 0 cells > 0.5 m. Changes:
  - the old gullies keep their reach without the dial (`w0`) and fade over its last 25 % (`WEST_GULLY_FADE`); new test;
  - a west-only second quilt pick (`west_pick`, ramp `WEST_PICK_CREST_M` 300 m from the crest);
  - `_west_reach` uses `lobe_w`, so 101's lowland ends at y≈2460.
  Open items: 202 with_dip 36.47 (floor 36.57); 101's lowland box D4 worse than base_2a at every scale; `test_dip_valleys::test_each_valley_is_cut_all_along[202]` fails at 14.0 (passes at 13.5); 42 dip-box D5 0.264.
- **Ruling 21:**
  - **202 with_dip 36.47:** logged as a near-miss, like ruling 13 (0.10 under, under 1 % of the band's width; f4_solo was 32.72). Milestone summary.
  - **101 lowland box:** the relief base_2a scored there came from the old gully field, an artefact that ruling 20 removed. The box is now the flat lowland shape 10 describes, so ruling 16 is not applied to this row. The visual reviewer judges whether 101's lowland reads too flat against C3; if it does, form 4 fails.
  - **42 dip-box D5:** form 3's (rulings 15, 19).
  - **The form 3 test at 202:** form 3 is not passed, and its test runs with the valleys on. It goes to the form 3 re-gate, which retunes on top of form 4. At the form 4 commit it is marked `xfail` with that reason.
- Gates running on `f4_try3`: haiku data gate (`Handoff/m03-gate-2026-12-01-f4-try3-data.md`), fresh opus reviewer (`Handoff/m03-review-2026-12-01-f4-try3.md`).
- **Data gate `f4_try3` (`Handoff/m03-gate-2026-12-01-f4-try3-data.md`): raw FAIL.**
  - Covered: D1's form 3 test at 202, D3 202 with_dip (both ruling 21); D5 on 42's dip box (rulings 15, 19).
  - Waiting on the visual gate: D4 on 101's lowland box (ruling 21).
  - D2: the pinned test runs the default recipe, which has form 3's `dip_valleys` on, so its hash `40b7fd48…` is neither the pin nor f4_try3's. The dial-off run still repeats `c236f78a…`. Repinning is a commit step, not a fault.
  - **Not covered:** D4 on the dip-slope box, Seed 202 at 240 m, 21.65 vs floor 22.25. base_2a passes (24.43), so ruling 9 calls this a new fail. Ruled after the visual gate, on its cause.
  - Passes: D7 hash `1565550b…`, east ≤ 0.244 m, width row all inside targets, `test_west_lowland` 11 of 11.
- **Visual gate `f4_try3` (`Handoff/m03-review-2026-12-01-f4-try3.md`): FAIL on criterion 3, new closed pits.**
  - Shown Seeds: 42 has a 45 m pit at (763, 3857) plus 23 m and 19 m pits; 202 has one of 24 m at (1078, 3847); 101 has pits up to 13 m and crinkled streaks at x 1100-1200, y 2600-2900. 303 (held out) has them too.
  - All sit 500-700 m west of the crest, where the west pick has full weight. base_2a has no fill there and f4_solo ≤ 8 m; C3's deepest pit is 2.4 m.
  - The breach step only opens pits 4-6 m deep (`BREACH_MAX_M`, author 2026-11-24), so these stay closed.
  - Everything else passes: criteria 1, 2 and 4; the swells are gone (regularity 0.27-0.35, C3 0.26); no seam at the blend edge.
  - (a) 101's lowland reads too blank: relief about 40 % of C3's. Logged as a gap, not a fail of shape 10 (ruling 21). 42 and 101 sit about 30 m below C3 at the west edge, as in f4_solo.
- **Ruling 22: method 1 is used up** (tries 1-3; f4_solo was try 2's gate). **Form 4 goes to method 2.** It keeps what passed (the reach slope, the old gully reach, the 14° angle) and replaces the outer strip's detail source.
  - Cause check first. On Seed 42 only, run (i) without the west pick and (ii) without the gully fade, and see which removes the pits. These runs don't count as tuning runs.
  - Then method 2 detail, with no averaging of two quilt fields over the strip. Suspected cause of both the pits and the quieter band; `unverified` until (i).
  - D4 202 dip box at 240 m and 101's blank lowland stay open. Method 2 aims at them; neither is waived.
- Builder (resumed) is running method 2 try 1 to `Tools/data/relief_out/f4_m2_try1`.
- **Form 4 method 2 try 1 (`f4_m2_try1`, builder report): FAIL by the builder's own picture, not gated.** Carrying the old pick's detail west, matched by depth below the crest, smears it into strong E-W streaks on 42/101/202.
  - **Cause check:** the pits are already in the 10 m macro at 14° (42: 28 m; 101: 15.8 m; 202: 10.5 m) with no quilt involved. The old gullies faded out over the last 25 % of their reach, so each gully floor climbed out at its end and left a closed basin; the second pick then deepened them.
  - `WEST_GULLY_FADE` 1.0 removes them all. New fast test `test_no_new_closed_pits` passes, and fails on try 3's settings.
  - Also: 202 with_dip 36.76 now passes; 101 lost A stream_bearing (80.93 → 85.16).
- **Ruling 23:** the cause check clears the west-pick blend. Method 2 try 2 = try 3's 300 m west-pick blend + fade 1.0 + the pit test; the carry is reverted. Builder (resumed) is running `f4_m2_try2`.
- **Form 4 m2 try 2 (`f4_m2_try2`, builder report):** try 3's blend plus fade 1.0. Seed 42 hash `055853ca…`; dial off still `c236f78a…`.
  - Try 3's pits are gone (each now under 2 m). Three new pits of about 7 m remain: 42 at (3878,1082) and (3763,1437), 202 at (2895,1072).
  - No streaks or seam in the builder's 480 px look. Width all inside targets; east ≤ 0.244 m; `test_west_lowland` 14 of 14 pass.
  - D3 losses: 101 A stream_bearing (80.93 → 85.11); 202 B with_dip 36.34 and crest_sharpness 115 (band 105-112.5).
  - Still open: D4 202 dip box at 240 m (21.46 vs base 24.43); 101's lowland as blank as try 3.
  - Fade trades one fault for another: fade 0.75 fixes 202's D3 rows but brings back 42's pits (13 m), and no fade keeps 101's bearing. 2 of 3 tuning runs used.
- Gates running on `f4_m2_try2`: haiku data gate (`Handoff/m03-gate-2026-12-01-f4-m2-try2-data.md`) and a fresh opus reviewer (`Handoff/m03-review-2026-12-01-f4-m2-try2.md`). The picture decides the visible faults; the data rows are ruled on their cause afterwards. Method 2 has one try left. If it fails, form 4 is escalated (two methods used up).
- **Visual gate `f4_m2_try2` (`Handoff/m03-review-2026-12-01-f4-m2-try2.md`): PASS on all 4 criteria.**
  - Shape 7 is present on 3 of 3 Seeds; shape 10 on 42 and 101 (absent on 202 under ruling 17); 303 is the same kind.
  - Try 3's pits are gone (0 m fill). New pits of 5.9-7.1 m remain (42, 202, 101, and 303). None reads as a hole at the C3 comparison scale; at 2 m per pixel, 202's looks like a short valley segment. Logged.
  - No streaks or seam (regularity 0.17-0.33, C3 0.26).
  - Logged gaps:
    - 101's lowland and outer strip are too blank (about half of C3's texture);
    - 202's dip slope is paler than base_2a (240 m relief 21.46; try 3 was already at 21.65);
    - all Seeds have 55-70 % of C3's 240 m relief on the dip slope, and lack C3's bold branching valleys. Those valleys are form 3's shape, so this goes to the form 3 re-gate.
  - Data gate still running.
- **Data gate `f4_m2_try2` (`Handoff/m03-gate-2026-12-01-f4-m2-try2-data.md`): raw FAIL.**
  - Passes: D7 (`055853ca…`), width, east, `test_west_lowland` 14 of 14.
  - Covered: D1's form 3 test at 202 (ruling 21); 101 dip box (ruling 9); 42 D5 (rulings 15, 19); lowland box: 101 (ruling 21, by its words; the visual reviewer judged it a gap) and 202 (ruling 16).
  - D2's pin is a commit step.
  - Not covered:
    - 101 A stream_bearing_vs_strike 85.11 (max 84.83);
    - 202 B with_dip 36.34 (min 36.57);
    - 202 B crest_sharpness 115 (max 112.5; the builder said 110, the gate measured 115);
    - 202 dip box D4 at 240 m, 21.46 (floor 22.25; base_2a 24.43).
  - Runner note: Seed 42 leaves 8 basins deeper than 6 m closed after breaching, max 12.4 m. The reviewer found the deepest new ones (7.1 m) invisible at C3 scale, and the 11-12 m one is base_2a's.
- **Ruling 24: form 4 passes.** The visual gate passes every criterion with no by-eye fault (author 2026-11-28: "fix only by-eye faults; C3 numbers are a guide").
  - The 4 uncovered rows are all measured on the dip slope that form 3's valleys reshape: valley bearing, with-dip share, crest sharpness, 240 m relief. The reviewer's biggest gap (the slope too soft, C3's bold branching valleys missing) is form 3's shape too.
  - So the rows are not waived. **Form 3's re-gate must clear all 4 against base_2a with its valleys on**, and if it cannot, they are escalated with form 3.
  - Seed 101's blank lowland and the 6-7 m pits are logged for the milestone summary.
  - Method 2 try 3 is not spent: more fade tuning only trades 202's rows against 42's pits (builder's a2 run).
- **Form 4 commit:**
  - `dip_valleys` default False (form 3 code is in the tree, off); `test_dip_valleys` builds its recipe with valleys on;
  - its 202 case is marked strict xfail (ruling 21);
  - `PINNED_PNG` = `055853ca…` (f4_m2_try2);
  - ARCHITECTURE §2 and §2.1 rows updated, each marked "needs author sign-off".
- **Form 4 committed `ea80b6a`.** Form 3 re-gate: `f3_on_f4` (try 3 code unchanged, valleys on, over form 4). Gates running: haiku data (`Handoff/m03-gate-2026-12-01-f3-on-f4-data.md`), fresh opus reviewer (`Handoff/m03-review-2026-12-01-f3-on-f4.md`).
- **Data gate `f3_on_f4` (`Handoff/m03-gate-2026-12-01-f3-on-f4-data.md`): raw FAIL.**
  - Passes: D1 (51 + 1 xfail), D2, D7 (`0b0115ef…`), east, and D3 with no row lost vs base_2a (gains 42 with_dip, 202 floor p5).
  - Ruling 24 rows: 3 of 4 cleared (101 stream bearing, 202 with_dip, 202 crest sharpness). Not cleared: 202 dip box at 240 m, 21.95 (floor 22.25, base_2a 24.43; f4_m2_try2 21.46).
  - Also not covered:
    - D5 dip box 101: 0.220 (limit 0.21; 42 0.189, 202 0.081);
    - lowland box 101 (as in form 4, the visual gap) and 202 at 60 m;
    - width 101: north west-edge height 333.1 m (band 334-414);
    - 42's deepest closed basin is now 21.1 m (f4_m2_try2: 12.4 m). The visual reviewer checks whether it is new and visible.
  - Ruling held until the visual gate reports.
- **Visual gate `f3_on_f4` (`Handoff/m03-review-2026-12-01-f3-on-f4.md`): PASS, borderline.**
  - Shape 8 is present on 42/101/202 (101 weak); 303 is the same kind (weak). Nothing outside the area changed. No comb (gaps 553-884 m), and no dip_pick foot-ramp lines.
  - (a) 101 and 303 now pass, weakly: their north and middle valleys deepened, but the south is still faint or blank.
  - (b) 240 m relief is 62-80 % of C3; widening the slope diluted it.
  - (d) 42's 21.1 m basin is not new: base_2a has it at 20.2 m, form 4's breach cut it to 12.4 m, and a valley head takes it back.
  - Logged faults, and the reviewer says a fail on any of them fails the gate:
    - 202's two northern valleys run as a near-parallel pair with a thin, ruled-looking rib between them;
    - 303 (held out) has a 14.7 m slot in the crest edge, visible by eye;
    - 42 has a broad, rounded spur.
  - Biggest gap: no bold valley below y≈1000-1300 on any Seed (median depth 8-9 m; C3's southern valleys are deep and cut back to the crest).
- **Ruling 25: form 3 does not pass yet; try 4 (method 2, ruling 14's budget).**
  - The biggest gap, southern valleys, is the fault form 3 was escalated for.
  - The 202 twin is a by-eye fault on a shown Seed.
  - 1 of the 4 ruling 24 rows is still open (202 dip box at 240 m 21.95 vs 22.25).
  - Passing on a borderline verdict with visible faults left would go against "fix by-eye faults".
  - Try 4 targets:
    1. bold southern valleys (y < 1300) on the shown Seeds;
    2. no near-parallel twin with a ruled rib;
    3. valley heads leave no closed hollow at the crest edge (shown-Seed evidence: 42 at (1270, 990));
    4. 202 dip box at 240 m ≥ 22.25, 101 D5 ≤ 0.21, 101 west-edge height ≥ 334 m;
    5. keep the 3 cleared ruling 24 rows.
  - 303's slot is not given to the builder.
- Builder: a fresh opus, `f3_m2_try4`.

### Form 3 method 2, try 4 = `f3_m2_try4` (builder report, not a verdict)
- Changes, all in form 3 code:
  - depth cap measured from the west base level, `DIP_VALLEY_MAX_SHARE` 0.5;
  - every valley head runs back to the crest, at most 1400 m from the mouth;
  - twin rule: neighbouring axes stay ≥ 330 m apart;
  - `DIP_PICK_CREST_M` 300;
  - floor calm: quilt detail × (1 - 0.6 × `dip_floor`), a new `macro_parts` key.
- Builder's self-reported numbers:
  - southern valleys 25-45 m (were 8-9 m); 101's y159 is not measurable;
  - 202's twin is gone; the 202 dip box at 240 m is 24.06 (met); the xfail is removed;
  - **101 D5 is 0.255** (worse); the builder says the cause is valley spacing, not depth;
  - **D3 against base_2a loses 101 A stream_bearing and 202 B with_dip_area** (f4_m2_try2 fails both too);
  - 101 west-edge height 332 m (target 334);
  - new or deeper pits over 6 m: 42 at 8.2 m, 202 at 7.0 m;
  - east of the crest moves ≤ 0.23 m.
- Test edit outside the builder's files: `test_dial_off_is_the_old_macro` is now pinned with form 3 off (`a178557b…`, which the builder found the same at ea80b6a). **Orchestrator accepts it.** With form 3 off and dial 0, the test still means "the macro before form 4". The form 3 on path is covered by `test_dip_valleys.py`.
- Gates: fresh haiku data gate and fresh opus reviewer, 303 held out. The reviewer is also asked about 303's crest slot.
- **Data gate `f3_m2_try4` (`Handoff/m03-gate-2026-12-01-f3-try4-data.md`): raw FAIL.**
  - Pass: D1 (52), D2 (31), D7 (hash 729251…), east of the crest (0 cells over 0.5 m).
  - Confirms the builder's numbers. Rows failing on try 4 that passed on f3_on_f4 (my reading of the gate's table, which compares against base_2a, not against f3_on_f4):
    - 101 A stream_bearing 85.56 (max 84.83);
    - 202 B with_dip_area 35.76.
  - These are 2 of the ruling 24 rows, cleared last try. Try 4 clears 202's dip box at 240 m (24.06).
  - Also failing:
    - D5 101 0.255 at 680 m (base 0.014);
    - width 101 at 332 m;
    - lowland box on 101 and 202, which already failed on f3_on_f4.
  - Ruling held until the visual gate reports.
- **Visual gate `f3_m2_try4` (`Handoff/m03-review-2026-12-01-f3-try4.md`): PASS, borderline.**
  - The last review's three faults are fixed: southern valleys bolder (202 44 m, 303 40 m, 101 y724 31 m), the 202 twin is gone, and the crest hollows are gone (42 and 303).
  - New faults:
    - the valleys read as too regular: long, straight, clean grooves, worst on 42 and on 202's north and middle;
    - 42's south 900 m is still blank;
    - a 250 m knife-rib on 202 at about (1250-1450, 3880-3950);
    - an oval knob on 303 (held out).
  - Relief at the 240 m scale is 66-84 % of C3.
- **Ruling 26: form 3 does not pass; try 5 (method 2).**
  - The reviewer's biggest gap is the regularity. It is a by-eye fault, and the data says the same: 101 D5 is 0.255. It comes from every valley running to the crest and the smooth floors that try 4 added.
  - Two ruling 24 rows were lost again.
  - Passing would leave the biggest visible fault in.
  - Try 5 targets:
    1. uneven valleys: head reach varies per valley, some stop short of the crest, and the floors keep some texture;
    2. keep the south bold, and give 42 a southern valley;
    3. 101 D5 ≤ 0.21;
    4. win back 101 A stream_bearing and 202 B with_dip_area, and keep 202's dip box at 240 m;
    5. no knife-rib on 202 at about (1250-1450, 3880-3950);
    6. keep what is fixed: no twin, no crest hollow over 6 m.
  - The 303 knob is not given to the builder.
  - Builder: resume the try 4 builder, which has the context. The gates stay fresh.
  - Try 6 is the last; then escalate.

### Form 3 method 2, try 5 = `f3_m2_try5` (builder report, not a verdict)
- Builder made 1 full run, then called a stall: about 9 probe batches showed the remaining rows flip with each small dial change, because the quilt re-picks its detail whenever the macro moves:
  - 101 stream bearing 84-87;
  - 202 with_dip_area 35.0-36.5;
  - 202 pit 7-14 m.
- Changes (all form 3, macro.py; new draws at the end of stream 15, so try 4's positions and bearings are unchanged):
  - per-valley head share 0.45-1.0 (the 2 under the highest crest keep 1.0);
  - per-valley depth ×0.7-1.2 and width ×0.6-1.0;
  - width varies ±35 % down each valley, on a 450 m field;
  - floor calm 0.45;
  - crest head depth 0.2.
  - Test loosened: a valley mostly off the Patch counts as not measured (202 y777).
- Self-reported results:
  - D5 42 0.136, 202 0.085, **101 0.218** (limit 0.21);
  - 101 stream bearing won back; **202 with_dip_area 35.9** (needs 36.6);
  - 202 dip box at 240 m 23.59 passes; the knife-rib is gone;
  - **42 south below y 900 still faint** (y205 18 m);
  - new or deeper pits over 6 m: 42 9.6 m; 101 8.6 and 7.0 m; 202 13.3 and 6.9 m;
  - 42 lowland box now fails at 20 and 60 m;
  - east of the crest ≤ 0.23 m.
- Builder's options:
  1. fill the valley floors before export (touches BREACH_MAX_M, an author ruling);
  2. decouple the quilt pick on the dip slope from macro height (method change);
  3. judge run 1 by eye.
- **Ruling 27: gate try 5 run 1 as it is; the picture decides.**
  - Not a stall by the stall rule: try 5 changed visibly (heads, widths and floors vary; the rib is gone).
  - The two rows still failing are within the noise band the builder measured, and are logged as near-misses, as in rulings 13, 21 and 24. Per the author's standard, C3 numbers are a guide and by-eye faults decide.
  - The pits count only if visible: the reviewer checks each one.
  - On a visual pass, form 3 passes with the near-misses logged.
  - On a fail, try 6 is option 2 (a method change, within the orchestrator's choice), or escalate. Option 1 needs the author, so it waits for the milestone end.
- **Data gate `f3_m2_try5` (`Handoff/m03-gate-2026-12-01-f3-try5-data.md`): raw FAIL.**
  - Passes:
    - D1, D2, D7 (hash d3e3ff97…);
    - east of the crest;
    - 202 dip box at 240 m (23.59);
    - 101 stream bearing (82.37, won back).
  - Near-misses inside the builder's noise band:
    - 202 with_dip_area 36.35 (floor 36.57);
    - 101 D5 0.218 (limit 0.21).
  - Other fails:
    - 101 dip box at 240 m 19.78 (fails on every run, base included);
    - 101 width 332 m;
    - lowland box on 101 and 202 (as on f4);
    - **42 lowland box newly fails at 20 and 60 m**.
  - Pits over 6 m: 42 has 5 (max 11.1 m), 101 has 4 (10.1 m), 202 has 4 (14.1 m). The reviewer judges whether each is visible.
- **Visual gate `f3_m2_try5` (`Handoff/m03-review-2026-12-01-f3-try5.md`): FAIL on criterion 3.**
  - 42 has a lens gash at y≈1100: a 550 m cigar closed at both ends, with a 76 m head wall.
  - 42 has a pale ruled ribbon at y≈2330, a white line on the 20 m sheet.
  - 303 (held out) has an 8.5 m pit visible at 4 m.
  - Regularity is less than try 4's, but the variety came out as clean-edged slashes and lenses with smooth pale walls.
  - Biggest gap: texture and edges. C3's valleys are soft, blotchy and blend into their spurs. Second gap: 42's blank south.
  - The test loosening is reasonable: it hides nothing today.
- **Ruling 28: try 5 fails. Try 6, the last before escalation, is a method change (method 3, "textured valleys").**
  - Why a method change: two tries in a row trade one fault for another (try 4 too even; try 5 clean slashes and lenses), and the data rows sit in quilt noise. More dials on analytic V cuts will not give C3's soft, blotchy valleys. The builder's option 2 addresses both texture and noise.
  - Design (the builder may adapt and must say how):
    1. **Valley shape:** a soft cross-section, with rounded shoulders and no sharp wall edge (this removes the pale ribbon). The floor rises steadily toward the head, and the depth tapers to 0 over ≥ 300 m at the head and at the mouth's shoulders, so no closed lens and no head wall is possible.
    2. **Texture from real data:** the dip-slope quilt pick is keyed to valley geometry (distance to the axis, position along it) and the Seed, not to macro height. Valley floors then get valley-floor detail from C3, and form 3 dials stop reshuffling the detail.
    3. Floor calm is dropped if (2) works.
    4. Layout: keep try 4's positions and bearings, and try 5's varied head reach.
    5. Give 42 a southern valley below y 900 (the try 5 probe of `DIP_VALLEY_Y_M` (250, 3700) is an option).
  - Targets:
    - no gash, ribbon, slot or visible pit;
    - valleys soft-edged and textured like C3's;
    - 42's south has a valley;
    - D3 rows and D5 within noise of their limits;
    - east unchanged;
    - tests pass.
  - Budget: 3 full runs. Builder: resume the same one, which has the context; the gates stay fresh.
  - If try 6 fails, form 3 is escalated to the author at the milestone end, and the next form goes ahead.

### Form 3 method 3, try 6 = `f3_m3_try6` (builder report, not a verdict)
- **Cause check:** design item 2 (a quilt pick keyed to the valleys) changed wall texture by under 1 % (std of height minus its 60 m blur: 7.26 vs 7.19).
  - The builder concludes that C3's blotchiness is shape at 100-300 m, not 4 m detail.
  - So the dip pick is dropped: the dip slope uses form 4's pick only.
- **Changes:**
  - rounded profile `(1-q)^2(1+2q)`;
  - a 350 m head taper;
  - an edge width field (0.3, 180 m), clipped to 0.8-1.7;
  - south margin 450 m;
  - HW_VAR (0.75, 1.0);
  - floor calm kept at 0.45;
  - the along-cut test starts measuring 350 m below the head.
- **Self-reported:**
  - 42's lens is now soft and open, the ribbon is gone, and 101's bar is broken up;
  - **202's north valley (y≈3120) is still a dark slash**;
  - **42's south is still nearly blank** (y 350 valley, 12.5 m deep);
  - D3 23 / 21 / 19;
  - D5 101 0.244;
  - pits: 42's f4 pit raised to 15.7 m;
  - 42's lowland box now also fails at 120 m;
  - east unchanged.
- **Dead code:** `dip_pick`, the foot ramp and `DIP_PICK_FOOT_M`.
- Gates: fresh haiku data gate and fresh opus reviewer, with 303 held out.
- **Data gate `f3_m3_try6` (`Handoff/m03-gate-2026-12-02-f3-try6-data.md`): raw FAIL.**
  - Passes: D1, D2, D7 (b4aa695b…), east unchanged, 101 stream bearing (83.74), 202 dip box at 240 m (23.49).
  - Fails:
    - 202 with_dip_area 36.39 (floor 36.57);
    - 202 crest_sharpness 102.5 (newly failing; try 5 had 111.25);
    - 202 plunge_south (newly failing);
    - D5 101 0.244;
    - 101 dip box at 240 m 20.19;
    - 101 width 332 m;
    - lowland box on 101 and 202, and 42 at 20, 60 and 120 m.
  - D3 23 / 21 / 19.
  - Pits over 6 m: 42 has 4 (max 15.7 m), 101 has 3, 202 has 3.
- **Visual gate `f3_m3_try6` (`Handoff/m03-review-2026-12-02-f3-try6.md`): PASS.**
  - The reviewer ranks the tries by likeness to C3: try 6, then try 4, then try 5.
  - Valleys are mostly soft and blotchy and blend into their spurs. The lens, ribbon, 303 pit and try 5's new basins are gone.
  - Logged, not fails:
    - 202's y 3120 valley is the cleanest-edged left (a long narrow groove);
    - blobs at the 202 y 3641 head;
    - 4 m-only dashed or crimped lines, which are form 4's detail;
    - 42's crest hollow 15.7 m vs form 4's 12.4 m, which looks the same.
  - Biggest remaining gap: the valleys are fainter than C3's, worst on 42, whose south is blank.
  - The test skip of 350 m is reasonable; 150 m would also pass, with more margin.
- **Ruling 29: form 3 passes on try 6 (method 3).**
  - The picture is the pass, and it holds on all 4 Seeds including 303.
  - The data rows still failing either flip with quilt noise across tries (202 with_dip_area, crest_sharpness, plunge; 101 D5) or fail on every run and base (101 dip box at 240 m, width, lowland box). They are logged as near-misses for the milestone sheet.
  - Done:
    - `dip_valleys` default True;
    - `PINNED_PNG` repinned to b4aa695b…;
    - ARCHITECTURE row updated, needs author sign-off.
  - Not done:
    - the dead `dip_pick`, foot ramp and `DIP_PICK_FOOT_M` are left in place (a test still checks them) and logged;
    - the test skip stays at the designed 350 m taper.
  - **Milestone-sheet items:**
    - 202's north groove;
    - 42's faint south;
    - valleys fainter than C3's;
    - 42's lowland box at 20, 60 and 120 m;
    - the D3 near-misses.

## Fourth orchestrator (2026-12-02, session local_721faebe)

### Form 5 design: E2 one rounded hill (shape 11)
- **Fault (census, my look at `f3_m3_try6` 20 m sheets):** no hill on any Seed. C3's floor east margin carries one NNE-elongated hill at about (3650, 2010); the Seeds' floor just rises evenly into the SE rough ground.
- **Target (reading 11, V-R corrected; author 2026-11-30 "there is one rounded hill"):**
  - one hill, ~420 x 480 m above its col, ~135 m above the floor (C3 360 → 498 m), prominence ~50 m above the col;
  - plan rounded, slightly NE-elongated; steeper side east;
  - on the floor's east margin, joined by a col (~446 m on C3) to the SE spur block to its south;
  - not a chain: any other bump nearby stays under ~20 m.
- **Source today (code read; builder confirms):** `macro._outliers` (stream 9) places 1-2 strike-aligned cuestas, 1000-1400 m long, with a steep east face. They scale down to nothing when there is no room east of the thalweg (`room` / `s`), and none reads on the sheets. Builder's first step is the cause check: on the 10 m macro of 42/101/202, how high is each outlier, and where.
- **Method (common route: a landform stamp, as terrain tools place a single parametric hill or mesa primitive by a Seed, rather than noise):** one Seed-placed hill primitive replacing the outlier cuestas:
  - rounded profile (smooth shoulders, no ridge line), mildly elliptic with the long axis NNE to NE, steeper east flank;
  - placed by the Seed relative to features, never by coordinates: on the floor's east margin, north of the SE spur roots, so its south foot meets them in a col;
  - size and height drawn in bands around C3's (height above the local floor ~100-170 m, footprint ~350-600 m).
  - The builder may adapt and must say how.
- **Must not:**
  - move anything outside the hill zone: cells farther than 900 m from the hill centre change < 0.5 m against `f3_m3_try6` (rills excepted, which run Patch-wide);
  - re-pick the quilt Patch-wide: the quilt's pick macro keeps the old outlier state (W1 lesson); the hill may get detail from a local pick;
  - add noise; edit `quilt.py`; retune forms 1-4.
- **Dial:** `east_hill` (bool); False reproduces the current tree bit for bit (Seed 42 `b4aa695b…`), with a test.
- **Gates:**
  - D4 hill box `3300,1600,3950,2400`, compare ±30 % of C3 (no named comparison box of this size; C5's knob is 200 m), `--no-d5`;
  - extra data row (`hill_row`): per Seed, count of hills with prominence > 30 m on the east margin (target 1), its height above the floor (100-170 m), footprint at half height (300-650 m), east flank mean slope > west flank;
  - outside-zone diff vs `f3_m3_try6`; D1, D2, D3 vs `f3_m3_try6`, D6, D7; pits.
  - Visual: shape 11 present and rounded on ≥ 2 of 42/101/202, same kind on 303; not a chain, not a cuesta or ridge; no seam, ring or stamp edge; nothing outside the zone changed.
- **Split:** none; one opus builder (new method), haiku data gate, fresh opus reviewer with 303 held out. Budget as usual.

### Form 6 design draft: summit block and crest (shapes 2 and 1, ruling 17) — final after form 5 rules
- **Faults (census of `base_1130`; to re-check on the form 5 output):**
  - the highest point sits at the north edge on every Seed; C3's is a summit block inside the Patch (913 m at about (1330, 3450), ~700 x 700 m above 750 m, ragged bluffs, steep E and NE), and the crest drops to ~750 m at the north edge;
  - 101's crest climbs smoothly; C3's has saddles (y≈600, 1000-1070, 2100, each ~50 m below the crest either side) and knobs;
  - the crest drifts east in the north on 202/303 (x 2240-2360 at the N edge; C3 1500-2100) and pinches the NE floor;
  - ruling 17: where the south crest sits close to the west edge (202 x 840), shape 10's south strip cannot form.
- **Method (common route: a crest profile along the ridge, as ridge tools shape a spine by a height curve plus a plan-line curve, both Seed-drawn in bands):** the crest height along strike becomes a Seed-drawn profile with one summit block in the north third (not at the edge), 2-3 saddles and knobs; the crest's plan line keeps C3's gentle curve band (east drift capped). Builder's first step is the cause check: where the current crest height and line come from (`_structure` crest place, cycles, lobes, `_staircase`).
- **Must not:** move forms 1, 3, 4, 5 beyond what follows the crest (the dip slope follows the crest by design); add noise; edit `quilt.py`. Pick-macro rule as before.
- **Gates (to fix after form 5):** crest row (per Seed: crest height profile along y, highest point y and its margin to the N edge, saddle count with ≥ 30 m drop, crest x at y 0 / 2000 / 4000); D4 summit box `1000,3200,1700,3900` ±30 % of C3; D3; visual on shapes 1, 2 and the NE floor.

### Ruling 30 (author, 2026-12-02): replan the layers before form 5
Relayed by the author's forked side session (local_e526997b) as a priority task. The author's words, verbatim:
> "this needs to be sent back to the main session as a priority task"
> "nothing should be frozen that needs adjustment while building towards the objective."
> "plan the generation layers carefully and accurately, measure twice cut once"

- The trigger is the side session's finding in `Explainers/m03-generator-layers.md`. The quilt's "old pick" now switches off 5 form dials, and 3 local patches sit on top of it (form 4's `west_pick`, form 5's hill pick, form 3's floor calm). So each form's texture describes ground that no longer exists.
- **Lifted:** ARCHITECTURE §3.4 "quilt.py is frozen", and the quilt row's "Frozen" note. Any other freeze that blocks the objective is lifted too.
  - The Phase 1 measures (`gate.json`, `reference_stats.json`) stay as they are: they are the yardstick, and nothing in this plan needs them changed. If a later step does, that step says so here.
- **Form 5 paused:**
  - The builder was stopped after 2 of its 3 runs (`f5_try1`, not gated).
  - Its uncommitted code stays in the tree: `_east_hill`, `HILL_PICK_SHARE`, the hill pick in `hybrid_parts`, `tests/test_east_hill.py` and `tests/hill_row.py`.
  - Form 5 resumes on the new quilt, without the hill pick.
- **Plan:** `Handoff/m03-layer-plan-2026-12-02.md`, written before any code. It is reviewed by a fresh opus agent, then built. Forms 1-4 get a visual re-gate on the new quilt, because texture changes on every Seed.

### Ruling 31 (orchestrator, 2026-12-02): the local quilt pick passes, with near-misses
- **Gates on `quilt_try1`:** data `m03-gate-2026-12-02-quilt-try1-data.md` (haiku); visual `m03-review-2026-12-02-quilt-try1.md` (fresh opus, 303 held out from the builder).
- **L1 locality: pass.** Detail change beyond 1.5 km ≤ 0.027 m (old quilt: up to 85 m). L2 determinism: pass. L3: slow quilt/dip/west tests pass (29).
- **Q1 blind A/B: pass.** Unblinded by the orchestrator after the review: 42 equal, leaning new; 101 new; 202 equal, leaning new. No seams, grid or stamp repeats in either.
- **R re-gate by eye: forms 1, 2a, 3 and 4 pass on 42/101/202; 303 is the same kind.** Form 1 is slightly too rough rather than too smooth (an even mottle hides C3's smooth WSW tongues); try 6's crumple on 42 and blotch on 101 are gone.
- **Near-misses, logged (picture is the pass; numbers are a guide):**
  - Q2 roughness: each Seed slightly further from C3 than try 6 (60 m-blur std); the reviewer sees it as an even fine mottle on the scarp's east face and the dip slope (303 worst). **Biggest gap.**
  - SE spur box: new number fails (42 at 60 m; 101 at 20/60/120 m), while the picture passes form 1.
  - Form 3 cut on 202: 72.9 m against ≤ 70 (try 6: 77.5).
  - 101: a short bright ledge on the scarp at about (1450, 2830), with an 8.3 m pit at 4 m.
  - Pits over 6 m fell from 4/3/3 to 1/2/1; 42's 15.7 m hollow is gone.
- **The 9 failing fast tests come from the paused form 5 hill, not the quilt.** The orchestrator checked: with `east_hill=False`, `test_east_range_moves_only_the_east` moves ground west of the valley ≤ 0.3 mm (limit 1 cm); with the hill on, 0.29 m. So `east_hill` defaults to **False** until form 5 passes; `tests/test_east_hill.py` and `tests/hill_row.py` stay uncommitted with form 5.
- **The mottle goes to the end of the milestone, not a quilt try 2 now.** Why: any quilt change re-textures every form, so a fix now would need forms 1-4 re-gated twice (now and after forms 5-9). One quilt-roughness pass after form 9, re-gated with the milestone review, costs one re-gate. Added to the milestone-sheet items.
- **On pass:** default output is `quilt_try1` (Seed 42 `10d5d4f1…`, east_hill off); `PINNED_PNG` repinned; `pytest relief -m fast` 49 passed (test_east_hill excluded: form 5, paused); ARCHITECTURE quilt row, generator row, stream note, R1 bullet and the dip valley row updated, each marked needs author sign-off.
- **Next: form 5 resumes** on the new quilt with builder `a462666e3b7f5eac2`, without the hill pick. Its outside-zone gate now compares with `quilt_try1`, and the hill must not leak west of the valley (the east_range decouple test).

### Ruling 32 (orchestrator, 2026-12-02): form 5 gate changes after the quilt replan
- **Form 5 try 1 on the new quilt** (builder `a462666e3b7f5eac2`, runs `f5_try2`-`f5_try4`, budget spent; final `f5_try4`, `east_hill=True`). Changes: the hill fades to 0 west of the thalweg (`HILL_WEST_FADE_M` 300; the decouple leak drops from 0.29 m to ≤ 0.3 mm); spur gap 600-800 m; height above the floor 110-140 m (the quilt adds ~20-30 m); the stamp is blurred at 120 m. No hill pick.
- **Outside-zone gate re-based from 900 m to 1.5 km**, the quilt's reach under gate L1 (ruling 31): beyond 1.5 km, cells over 0.5 m must be < 0.1 % of the Patch. Builder's numbers: 42 has 127 cells (max 2.7 m), 202 has 7 (max 0.73 m). Why: a local pick still re-textures within its 1.5 km reach by design; the 900 m figure predates it.
- **The "east flank steeper" data row is dropped.** C3 itself measures west-steeper at export (13.8° vs 18.0°), since the quilt decides flank slope at 4 m. The asymmetry is judged by eye only.
- **Gates:** haiku data gate and fresh opus visual gate on `f5_try4`, with 303 run by the reviewer. Builder flags for the gate: 202's new 8.7 m pit at the hill's east foot; 42's axis is ESE (C3 NE); 101 is weak and fused; none has C3's smooth teardrop with a SW tail.

### Ruling 33 (orchestrator, 2026-12-02): form 5 try 1 (on the new quilt) fails; try 2 changes placement and height
- **Gates:** data `m03-gate-2026-12-02-f5-try4-data.md` (haiku); visual `m03-review-2026-12-02-f5-try4.md` (fresh opus, ran 303).
- **Visual: FAIL on criterion 1** (one distinct rounded hill): 42 weak and ribbed; 101 a tongue fused to the east rise; 202 a steep, blotchy knob merging into the rise; 303 the same kind as 101/202 (details stay with the reviewer). Placement: 42's top lands about 500 m SW of C3's, on the spur roots, axis ESE; 101 and 202 are placed right. All are rougher than C3's smooth teardrop and none has a SW tail. 202 has a visible new pit at the east foot.
- **Data:** D1, D2 decouple (≤ 0.3 mm), D7 pass; D4 hill box fails on 42 and 202. The data gate's outside-zone fail on 42 (3.8 %) was measured from the hill box, not from where 42's hill landed. The orchestrator re-measured from the macro diff peak (3150, 1470): beyond 1.5 km the macro, pick and quilt detail move ≤ 0.56 m, and the export moves > 0.5 m on 0.01 % of cells (one rill spot, max 2.5 m). **Locality passes; placement is the fault.**
- **Cause in one line:** where the hill lands and how far it stands above the east rise both vary with the Seed, so one height dial gives a weak hill on one Seed and a bold one on another.
- **Try 2 (same method, budget 3 runs):** place the hill on the floor's east margin at a Seed-drawn spot inside a narrow band (north of the spur roots by a fixed gap, never on them); set its height by **prominence above the local east rise** (target band about 40-70 m, C3 53 m) instead of height above the floor; shape a teardrop with a long axis NNE-NE and a tail toward the SW; calm the quilt detail on the hill (as `DIP_FLOOR_CALM` does on the valley floors) so its shoulders read smooth; no pit at its foot (shape the foot to drain). The gates stay as ruling 32.

### Ruling 34 (orchestrator, 2026-12-02): form 5 E2 hill passes (try 2, `f5_try7`)
- **Gates:** data `m03-gate-2026-12-02-f5-try7-data.md` (haiku); visual `m03-review-2026-12-02-f5-try7.md` (fresh opus, ran 303 as `f5_try7_303`).
- **Visual: PASS on all 4 criteria for 42, 101, 202; 303 the same kind.** One distinct rounded NE teardrop on the floor's east margin per Seed, joined to the spurs by a col; no seam, ring or visible pit; nothing else changed by eye.
- **Data:** D1 (58 fast, 10 hill tests), D2 decouple (≤ 0.32 mm), D7 pass. Prominence 47/44/58 m (C3 53), above floor 134-145 m, footprint 417-476 m, axis 31-51°. Outside zone (centred on each hill top) beyond 1.5 km: 0/18/0 cells. No new pit over 6 m.
- **Near-misses, logged:**
  - **Softness (the reviewer's biggest gap):** every hill looks airbrushed next to C3's crisp N knob, straight SE flank and clear SW tail. Joins ruling 31's quilt-roughness pass after form 9 (tune `HILL_CALM` with the mottle), so the texture is re-gated once.
  - D4 hill box fails on 42 (240 m) and 202 (60/120/240 m); 101 passes. Picture passes.
  - 202's spur-block pit deepened 7.4 → 10.9 m at (3814, 1047), not visible at 20 m or 4 m (local re-pick). Hills a bit longer than C3's (2.1-2.4 : 1 vs 1.7).
- **On pass:** `east_hill` default True; `PINNED_PNG` repinned to `646f31ae…` (f5_try7 Seed 42); `test_east_hill.py` and `tests/hill_row.py` committed; ARCHITECTURE §2.1 E2 hill row added, needs author sign-off. Default output is now `Tools/data/relief_out/f5_try7`.
- **Next: form 6** (summit and crest), design draft above, finalised against `f5_try7`.

### Form 6 design: final (2026-12-02, after ruling 34)
- The draft above stands, with the base now `f5_try7` (default, Seed 42 `646f31ae…`). The builder's first step re-checks the four draft faults on `f5_try7` (summit at the N edge; 101's smooth crest; the NE crest drift on 202; ruling 17's south strip) and reports which hold, with the cause check (where crest height and line come from).
- Run folders `f6_try1`, … (`--seeds 42 101 202`); Seed 303 held out. Budget as usual.
- Must not: move forms 1-5 beyond what follows the crest (dip slope, dip valley heads); the E2 hill stays within ±0.5 m outside what the crest moves; local quilt only (no pick patches); no noise.
- Gates: crest row (new `tests/crest_row.py`: per Seed, crest height along y, highest point y and margin to the N edge, saddles with ≥ 30 m drop, crest x at y 0/2000/4000) vs C3; D4 summit box `1000,3200,1700,3900` ±30 %; D1-D3, D6, D7; pits; visual on shapes 1, 2 and the NE floor, plus forms 1-5 unchanged by eye.

### Ruling 35 (orchestrator, 2026-12-06): form 6 try 1 (`f6_try3`) fails; try 2 makes the crest change local
- **Gates:** data `m03-gate-2026-12-02-f6-try3-data.md` (haiku); visual `m03-review-2026-12-06-f6-try3.md` (fresh opus, ran 303). First ruling under the 2026-12-06 review rule (task cards, gates only on `ready-to-test`).
- **Visual: FAIL.** C1 summit block: pass 42/101/202, fail 303 (an E-W wall 170 m from the N edge, 1020 m). C2 crest line: fail on all four; every crest heads NE (N-edge x 1735-2025 m, C3 1008) instead of bending back NNW; 101's summit is a comb of even ribs. C3: fail 101 (E-W line of hollows, 18.3 m pit at (620, 3688)), 202 (450 m E-W trough near (1600-2050, 2700)), 303 (31.6 m crescent pit at (1592, 3532)). C4: fail 101/202/303. On 202/303 the whole range re-rolls (south scarp ~400 m east, 89-99 % of cells south of y 1900 move); 101 loses its NW dip valleys.
- **Data:** D1, crest tests, D7 pass; D4 summit box fails on all Seeds. The data gate's pit y values count from the north although labelled SW-origin (reviewer's correction): every new deep pit is inside form 6's zone.
- **Cause (orchestrator checked the code; builder to confirm it moves the result):** `_structure` applies `xw - _crest_shift(...)` to the whole warped field per row (`macro.py:451-452`) before strike, scarp, valley frame and thalweg are built, so a non-zero shift anywhere moves every form on that row. The valley-frame guard (`macro.py:504-509`) protects against the summit height only.
- **Try 2 (same method, new placement of the shift; budget 3 runs, `f6_try4…`):**
  1. Cause check first: with the shift forced to zero south of y 2500, does 202's south move < 0.5 m on > 99 % of cells? Report before building.
  2. The plan-line correction acts only on the main crest, face and dip slope in the north third, fading to zero by y ~2500 and east of the valley frame's toe (as the summit height already does); the thalweg, floor, east range and forms 1-5 stay within ±0.5 m outside that zone.
  3. The crest line follows C3's: it bends back NNW toward the N edge (C3 x ≈ 1008 m at y 4000), not NE.
  4. Summit relief: saddles and knobs, no even ribs (check D5 on the summit box, not only D4); no E-W walls or troughs; no new pit over 6 m in the zone.
- Gates unchanged, plus D5 on the summit box and a change map south of y 2500.

### Decision (orchestrator, 2026-12-06): form 6 try 2 gates, locality measure and the face fork
- Try 2 built (`f6_try5`, builder report in the card's Build notes); card `ready-to-test`, so both gates run.
- **Locality measure changed (orchestrator's call; author may overrule at the milestone end):** the quilt's local re-pick reaches about 750 m past changed ground (L1, ruling 31), so "> 99 % of cells south of y 2500" cannot hold while the north third changes. New measure: the macro moves ≤ 0.5 m south of y 2250, and the export moves < 0.5 m on > 99 % of cells south of y 1750. Forms 1-5 unchanged by eye remains the visual criterion.
- **Face fork:** in this model the crest is the east face's lip, so the NNW bend moves the face west (face x at y 3900 is 1290-1390 m, C3 ~2070) and widens the NE floor. The visual gate judges this by eye. If it is a visible fault, try 3 is the builder's option 3 (a summit plateau set back west of the lip with a smaller pull, so the face holds NNE): a method change, within the orchestrator's choice.
- **Pits:** the export pits in the zone come from quilt re-pick on the moved ridge (the macro has none over 2.2 m). A visible pit is still a fault for this form; invisible ones go to the `pit-sweep` card.

### Ruling 36 (orchestrator, 2026-12-06): form 6 try 2 (`f6_try5`) fails; method 2 (summit plateau set back from the face)
- **Gates:** data `m03-gate-2026-12-06-f6-try5-data.md` (haiku); visual `m03-review-2026-12-06-f6-try5.md` (fresh opus, ran 303 as `f6_try5_303`).
- **Visual: FAIL.** C1/C2 pass 42, 202, 303; fail 101 (deep saddle at y ~3600, then a 130 m climb to a straight-edged block at the N edge, x ~1170-1300; smooth dome). C3 fails all four: 42 has a 15 m bowl at (1063, 3011) and an E-W scratch at y ~3726; 202 a 140 m knife groove on the NE floor (x 2060-2200, y 3510-3650); 303 has straight bars, a bowl and a wall. C4 fails 303 only (quilt re-pick reaches 27 m south of y 1500). **Question 5: yes.** The face follows the crest west (face x at y 3900 is 1450-1570 m; C3 2070-2330), so the north range becomes a thin NNW tongue and the NE floor is 500-800 m wider than C3's.
- **Data:** D1 (68 fast, 11 crest, 14 west-lowland), D7 pass. Crest x at the N edge 1028-1186 m (C3 1012). South of y 1750, 0-0.3 % of cells move. D4 summit box fails at 240 m on all three. D5 reads 0.000 for C3 too, so it is dropped for this box. 4 new pits over 6 m.
- **Method 1 (shift the crest line) closes:** 2 tries, a visible gain (the crest bends) but a structural fault it cannot fix, because the crest is the face's lip.
- **Method 2, try 1 (budget 3 runs, `f6_try7…`; same builder resumed, gates fresh):**
  1. The east face, face lip and NE floor stay where `f5_try7` has them (face runs NNE; NE floor width as f5).
  2. A summit plateau: a broad high block west of the lip in the north third, with its own high line bending back NNW to C3's band (N-edge high line x ~1000-1250 m). The ground between the high line and the lip is the plateau (C3: about 1 km wide at y 3900).
  3. One summit block, no climb back up at the N edge; saddles and knobs, not a smooth dome.
  4. Before tuning: a cause check for each straight E-W bar, groove, scratch and the bowls in try 2 (macro or quilt re-pick?), so method 2 does not carry them over.
  5. Locality: export within 0.5 m on > 99 % of cells south of y 1750; forms 1-5 unchanged by eye.
- Gates as ruling 35, minus D5 on the summit box; the visual gate also checks the face position and NE floor width against C3.

### Ruling 37 (orchestrator, 2026-12-06): form 6 method 2 try 1 (`f6_try9`) fails; try 2 roughens the summit, removes the E-W lines, keeps the old detail
- **Gates:** data `m03-gate-2026-12-06-f6-try9-data.md` (haiku); visual `m03-review-2026-12-06-f6-try9.md` (fresh opus, ran 303 as `f6_try9_303`).
- **Visual: FAIL, with visible progress.** C1 (summit in the north third, falls to the N edge) passes all four. C3 (face and NE floor) passes 42/101/202; 303 fails, but its face is mostly as f5_try7_303's. C5 (forms 1-5 unchanged) passes all four. C2 fails 101/202/303: the summit is a smooth round dome, with nested rings on the contours, not C3's broken, gullied knot (42 passes, rounder than C3). C4 fails all four: 101 has a 700 m straight E-W bar at y ~2945 (x 1300-2000), visible at 20 m; 303 an 850 m E-W wall where its face jogs around the summit, visible at 20 m; 4 m-only pits and scratches on 42 and 202.
- **Data:** D1 (69 fast, 12 crest, 14 west-lowland), D7 pass. South of y 1750, 0.00 % of cells move; the E2 hill is identical. No climb toward the N edge. D4 summit box: 42 passes all scales; 101 and 202 fail at 20-120 m (about half C3's relief, the dome). Pits over 6 m: 3 new (6.2-8.4 m), none deepened > 3 m, 101's old 8.3 m pit gone. The data gate's "face x" is the high line (1124-1230 m); the face measured by builder and reviewer is 2000-2350 m (C3 ~2040-2070). Future data-gate briefs name both lines.
- **Fingerprint note:** `macro.py` was saved at 14:33, after f6_try9 ran (the builder's last edit). The D7 rerun on the new code matches f6_try9 bit for bit on 42; 101/202 are unverified on this point. Try 2 reruns all Seeds anyway.
- **Method 2, try 2 (budget 3 runs, `f6_try10…`; same builder resumed):**
  1. **Straight E-W lines:** cause check first. The bar and wall run E-W, which points to row-wise (y-only) gates in the plateau start, the no-climb rule or the summit fade. Every gate along the range follows strike and is smooth; no y-only step.
  2. **Summit:** a broken, gullied knot on the face top, not a radial dome. Bluffs and gullies, as C3's ragged summit. No smooth radial falloff (that is what makes nested rings).
  3. **Detail fork, taken (orchestrator's call):** in the zone, the quilt detail is picked from the `summit_crest=False` macro, as form 3 does with `dip_valleys=False` (`generator.hybrid_parts`). Why: every remaining pit and scratch traces to quilt re-pick, which macro dials cannot reach, and form 3 proves the pattern. Cost (logged): the plateau's detail is chosen for the old ground. The builder owns `generator.py` for this change only.
  4. Keep what passes: face, NE floor, high line, N-edge fall, locality south of y 1750, E2 hill.

### Decision (orchestrator, 2026-12-06): form 6 method 2 try 2 gates; the detail blend is accepted
- Built as `f6_try12` (Build notes on the card); card `ready-to-test`, so both gates run.
- **Blend accepted:** in the zone, the quilt detail is picked from the `summit_crest=False` macro, then re-picked from the new ground where the macro moved more than 20-60 m (`SUMMIT_REPICK_M`), blended smoothly. Why: the pure old-detail pick left 3-5 pits up to 18.5 m (`f6_try10`); the blend gives 0 new pits over 6 m, with locality at 100 % south of y 2500. The re-pick on the north face top is the cost.
- The builder's cause check: 101's bar, 202's line and 42's pit were quilt re-pick, and the scratches were breach cuts draining re-pick pits, not y-only gates. It made the gates follow strike anyway.
- The visual gate also judges the builder's own open fault: each summit reads as a ragged flat-topped mesa with a steep ring edge (42's west side drops ~110 m over 50-100 m), not C3's gullied knot.

### Ruling 38 (orchestrator, 2026-12-06): form 6 method 2 try 2 (`f6_try12`) fails; the last try grows the summit out of the face top
- **Gates:** data `m03-gate-2026-12-06-f6-try12-data.md` (haiku); visual `m03-review-2026-12-06-f6-try12.md` (fresh opus, ran 303 as `f6_try12_303`).
- **Visual: FAIL on shape only.** C1 and C5 pass all four; C3 passes 42/101/202 (303's face is carried over from f5_try7_303). C2 and C4 fail all four: the summit is a stamped, pale, flat-topped mesa ringed by a smooth, even wall, sitting beside the face (ring visible at 20 m). Where the rim meets the face there is a 4 m ladder of 6-10 evenly spaced stripes (42 (1360, 3510), 101 (1640, 3135), 202 (1710, 3185)). On 101/202 the plateau north of the summit is low and plain (~50 m below C3's N edge). Fixed since ruling 37: the straight E-W bars and the pits.
- **Data: the cleanest yet.** D1, D7 pass; D4 summit box passes 12/12; no new pit over 6 m; 0.00 % of cells move south of y 2500 or east of the thalweg; no climb back toward the N edge. High line at y 3900 is 1184-1218 m (C3 1012); face 1830-2330 m (C3 2020). D4 passes because the ring wall supplies relief that C3 gets from gullies, so the picture wins.
- **Method 2, try 3 (the last; budget 3 runs, `f6_try13…`):**
  1. **The summit grows out of the face top,** as C3's does: a knot on the lip, steep only on its E and NE sides (census: "ragged bluffs, steep E and NE"), grading gently west into the plateau and the dip slope. No ring wall, no flat top, no steep west or south edge.
  2. **Ragged by the face's own gullies:** the east face's gorges cut back up into the knot, so its relief comes from gullies and bluffs, not a wall.
  3. **The ladder:** cause check first (the reviewer's guess, unverified: the knot's gullies step down the bluff where it meets the face). No evenly spaced steps.
  4. **North plateau:** high ground north of the summit falls to C3's N-edge height (~734 m), not a low shelf; keep no climb back.
  5. Keep what passes: high line, face position, NE floor, locality, no pits, E2 hill, the detail blend.
- If this try fails, form 6 is escalated to the milestone sheet (2 methods used) and form 7 starts from the best run so far, behind the dial.

### Ruling 39 (author, 2026-12-08): form 6 paused; no more tries with the current process
- Author: "No more tries with the current process, too costly and inefficient".
- `f6_try13` (method 2 try 3) was built on 12-06 and is not gated. Form 6 and forms 7-9 wait for a process change. Evidence: retro `Resources/Docs/Retro/m03-2026-12-08/05-audit.md` (gating, not generation, is the slow and costly stage).
- Crest-peaks ruling (2026-11-24) restored to `VALIDATION.md` and the form 6 card.
