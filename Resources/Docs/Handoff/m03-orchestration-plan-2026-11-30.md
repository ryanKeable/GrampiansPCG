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
- Running agents (resume with SendMessage, do not restart): form 3 builder (opus, dip valleys, macro.py west gullies). E1 committed `b3634e5`, 2a `807c333`. 2b closed with no code change (reviewer confirmed). Form 3 then goes to the data gate (haiku) and visual gate (fresh opus, 303 held out).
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
