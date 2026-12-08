# M03 retro, review 2 of 4: the handoff folder

Read-only review of `Resources/Docs/Handoff/` (91 docs, 2 patches, 3 script folders), built on review 1 (`01-commits.md`). Paths below are relative to `Resources/Docs/Handoff/` unless they start with `Tools/` or `Resources/`. Inferences I did not check are marked `unverified`.

## Summary

- **The visual gate decides; the data gate only guards.** From 11-30 on, every pass (E1, 2a, 3, 4, quilt, 5) came from the fresh visual reviewer. In all 7 cases where the two gates disagreed, the orchestrator sided with the picture, and later results backed it. No data row ever caught a fault that the picture missed and that later proved real. The exception is the locality and east-diff checks: the data gate caught form 4 try 1's Patch-wide re-pick.
- **Tries per form are not falling.** Gated tries: E1 5, 2a 1, form 3 7, form 4 4, quilt 1, form 5 2, form 6 4 (a 5th, the last, is running). The count follows how much shared ground a form touches, not how late in the milestone it came. Local add-ons (creek, hill) pass in 1-2 tries. Forms that reshape the ridge or the dip slope take 4-7.
- **The biggest harness fault was a rule: "quilt.py is frozen".** It forced the "pick-old" workaround. That workaround cost W1 (6 tries, then parked), failed form 4 try 1, made the form 3 data rows flip with noise, and stacked 4 texture patches onto ground that no longer existed. In the end the author lifted the freeze (ruling 30). So it *was* partly the harness.
- **Stall calls mostly worked.** 6 of 8 led to a real change of method or route (A2 outlier decouple, H1 dropped for E1, form 3 methods 2 and 3, form 4 method 2, form 6 method 2). One was overruled (form 3 try 5) and one only changed a dial (E1 m1 try 3).
- **Recurring faults have two roots.** The first is periodic or row-wise math: combs, ribs, ladders and straight E-W bars. The second is the quilt re-picking texture on moved ground: pits, far-off changes and noisy data rows. Soft, single, Seed-placed shapes fixed every form that passed (E1 m2, form 3 m3, E2 teardrop).
- **Held-out Seed 303 never changed a verdict on its own.** It has always agreed with the shown Seeds, so it shows the forms generalise. It has not caught overfitting so far.
- **Rulings: 38 numbered, plus about 10 "decisions".** 7 of them waive near-misses and about 10 change how a measure is read after the results were seen. The gate has turned into "the picture plus logged near-misses".
- **Trim:** about 60 of the 91 docs are superseded or history-only. The live set is small (list at the end). The orchestration plan is 107 KB and is the only full log, so it needs splitting more than trimming.

## Corrections to review 1

| Review 1 said | The handoffs show | Evidence |
|---|---|---|
| Form 5 took "4 to 7" tries | 2 gated tries (`f5_try4` = try 1, `f5_try7` = try 2), plus `f5_try1` (paused, never gated). The run numbers count tuning runs, not tries | `m03-orchestration-plan-2026-11-30.md` lines 794-815 |
| Form 6 is "at try 12 or more" | 4 gated tries: m1 tries 1-2 (`f6_try3`, `f6_try5`) and m2 tries 1-2 (`f6_try9`, `f6_try12`). `f6_try13…` is m2 try 3, the last | plan lines 824-882 |
| E1 "took about 5"; method 1 = "tries 3-5" | 6 tries in all (m1 1-3 = runs `e1_try3-5`; m2 1-3), 5 of them gated. The SE session made `e1_try1-2` before the orchestrator | plan lines 87-206; `m03-se-design-2026-11-30.md` lines 66-92 |
| Form 3 "took 6" | 7 gated (m2 1-3, `f3_on_f4`, m2 4-5, m3 6) plus 1 ungated (m1 try 1) | plan lines 282-724 |
| Form 6 "uncommitted for about a week" | Built 12-01/02. Its gates "died at the weekly limit" and work resumed 12-06, so this is a 4-day pause from the usage limit, not slow work | `m03-orchestration-handoff-2026-12-02.md` "Orchestrator 4 … stood down" |
| Seeds 42/101/202 + 303 "not reconciled" with Seed 42 only | Still true. The plan fixes it as "42 tune, 101 and 202 shown, 303 held out" (plan line 7). The project memory still says "Seed 42 only". The 11-30 census found the Seed-42-only phase had overfit: 42 scored 2 close / 5 partial / 4 wrong, 101 and 202 scored 0 / 5 / 6 | `m03-review-2026-11-30-three-seed-census.md` summary |
| W1 not covered | W1 west crest shoulder: tries 1-4 failed criterion 5 and the pick-old route (tries 5-6) also failed. The author ruled "Park W1" | `m03-w1-handoff-2026-11-28.md`; card line 1140 |
| File dates | Docs named `…-12-02-…` have file times of 1 Dec. The name dates run one day ahead (`unverified` cause) | folder listing |

## 1. Try and gate verdicts per form

D = data gate, V = visual gate. "Raw FAIL" means data rows failed before any ruling.

### Before the orchestrator (author or reviewer decides)

| Form | Tries | Verdict | Cause of each fail | Evidence |
|---|---|---|---|---|
| Score + auto search (route B) | 1 | fail | Score cannot tell bad terrain from good (margin −1.21 / −1.48) | `m03-independent-review.md`; `m03-review-2026-11-24-code.md` |
| Form A / scarp, Form 2 peaks | several (`unverified` count) | superseded | Width fault was old (c41975e); ±25 % band blind to it; two forms batched | `m03-review-2026-11-24-plan.md`, `-code.md` |
| L1 west lowland | try 1 fail, try 3 pass (try 2 `unverified`) | pass, author "Signed off" | Try 1: the formula reached the base only at the dip-slope foot; the gully cap dug 35 m basins | `m03-review-2026-11-27-west-lowland.md`, `-try3.md` |
| A2 east face | 9 dial tries in 2 rounds → stalled → redo pass | pass with conditions | The outlier hills hung off the scarp toe, so face dials moved them; cliff band 140 m | `m03-review-2026-11-28-a2-east-face.md`, `-a2-redo.md`, `m03-handoff-2026-11-28b.md` |
| Outlier decouple (valley frame) | 1 | pass with conditions | (toe guard weak for wide faces) | `m03-review-2026-11-28-outlier-decouple.md` |
| Export contract | 1 | fail on step 4 | The mirror check passes a mirrored import (left-handed axes) | `m03-review-2026-11-28-export-contract.md` |
| W1 west shoulder | 6 | parked | Tries 1-4: the quilt re-pick moved the crest and east face (crit. 5). Tries 5-6 (pick-old) still failed | `m03-review-2026-11-28-w1-west-top.md`, `m03-w1-handoff-2026-11-28.md` |
| H1 outlier room | 2 | stalled, reverted | Numbers (prominence, 2 sections) said better; author: "shows no match to my eye" | `m03-se-design-2026-11-30.md` lines 35-54 |
| E1 (SE session) | try 0-2 | handed over | Busy knobs, then a periodic comb | `m03-se-design-2026-11-30.md` lines 66-92 |

### Orchestrator era (11-30 to 12-06)

| Form | Try (run) | D | V | Verdict | Stated cause of fail | Evidence |
|---|---|---|---|---|---|---|
| E1 SE spurs | m1 t1 (`e1_try3`) | fail (D3 ×2, D5 101) | fail | fail | Spurs weak; bumps, not spurs | `m03-review-2026-11-30-e1-try3.md` |
| | m1 t2 (`e1_try4`) | fail (D3, D5 by 0.002) | fail, no visible change | fail (stall count 1) | Too soft; profile 50 m vs C3 130 m | `m03-review-2026-11-30-e1-try4.md` |
| | m1 t3 (`e1_try5`) | fail (one D4 cell) | fail | fail, method ends | One long E-W band per Seed; edits reach y≈3900 | `m03-review-2026-11-30-e1-try5.md` |
| | m2 t1 (`e1_m2_try1`) | builder: pass | builder's own look: fail | fail, not gated | The 120 m blur hid the tongues | plan line 130 |
| | m2 t2 | fail (D3 block_tilt) | pass, narrow | fail | block_tilt row (later shown to be a 1° bearing artefact) | `m03-review-2026-11-30-e1-m2-try2.md` |
| | m2 t3 | pass | pass | **pass** `b3634e5` | Open: no Seed has C3's one bold spur | `m03-review-2026-11-30-e1-m2-try3.md` |
| 2a floor stripes | t1 | pass (rulings 1, 4) | pass | **pass** `807c333` | Side rills lost (logged) | `m03-gate-2026-11-30-f2a-try1-data.md`, `m03-review-2026-11-30-f2a-try1.md` |
| 2b creek | 0 | measure only | reviewer confirms | closed, met by 2a | (first yardstick was wrong: C3 failed it too) | `m03-review-2026-11-30-f2b-stop.md` |
| 3 dip valleys | m1 t1 | builder | builder | stalled, not gated | Valleys hidden under quilt crumple | plan line 283 |
| | m2 t1 | pass (ruling 9) | fail | fail | No southern valleys; ladder in the blend band | `m03-gate-2026-11-30-f3-m2-data.md`, `m03-review-2026-11-30-f3-m2-try1.md` |
| | m2 t2 | pass (9, 11, 12) | fail | fail | Bowls, even ribs, beaded crease | `…-f3-m2-try2-data.md`, `…-f3-m2-try2.md` |
| | m2 t3 | pass (9, 12, 13) | fail | escalated to author | Southern valleys 10-35 m deep vs 45-70; 101/303 fail | `…-f3-m2-try3-data.md`, `…-f3-m2-try3.md`, `m03-orchestration-handoff-2026-11-30-f3.md` |
| | re-gate on form 4 (`f3_on_f4`) | raw fail | pass, borderline | fail (ruling 25) | No bold southern valley; 202 twin with ruled rib | `m03-gate-2026-12-01-f3-on-f4-data.md`, `m03-review-2026-12-01-f3-on-f4.md` |
| | m2 t4 | raw fail | pass, borderline | fail (ruling 26) | Too regular: long straight clean grooves | `m03-gate-2026-12-01-f3-try4-data.md`, `m03-review-2026-12-01-f3-try4.md` |
| | m2 t5 | raw fail | fail | fail (ruling 28) | Lens gash, pale ruled ribbon, visible pit | `m03-gate-2026-12-01-f3-try5-data.md`, `m03-review-2026-12-01-f3-try5.md` |
| | m3 t6 | raw fail | pass | **pass** `c70d81a` (ruling 29) | Open: valleys fainter than C3; 42's south blank | `m03-gate-2026-12-02-f3-try6-data.md`, `m03-review-2026-12-02-f3-try6.md` |
| 4 west lowland | m1 t1 | fail (east moved 40-49 m) | fail | fail | Quilt pick macro saw the new west, so it re-picked the whole Patch | `m03-gate-2026-11-30-f4-try1-data.md`, `m03-review-2026-11-30-f4-try1.md` |
| | m1 t2 (`f4_solo`) | fail (3 rows) | pass on 3 of 4 criteria | fail (ruling 20) | The old gully field spread swells onto the new slope | `m03-gate-2026-11-30-f4-solo-data.md`, `m03-review-2026-11-30-f4-solo.md` |
| | m1 t3 | raw fail | fail | fail (ruling 22) | Closed pits up to 45 m from the gully fade | `m03-gate-2026-12-01-f4-try3-data.md`, `m03-review-2026-12-01-f4-try3.md` |
| | m2 t1 | builder | builder: fail | fail, not gated | Carried detail smeared into E-W streaks | plan line 468 |
| | m2 t2 | raw fail (4 rows) | pass | **pass** `ea80b6a` (ruling 24) | Open: 101 lowland blank; 6-7 m pits | `m03-gate-2026-12-01-f4-m2-try2-data.md`, `m03-review-2026-12-01-f4-m2-try2.md` |
| Quilt local pick | t1 | fail (Q2 roughness, SE box, 202 cut) | pass, with mottle as the biggest gap | **pass** `ac7b79a` (ruling 31) | Mottle deferred to after form 9 | `m03-gate-2026-12-02-quilt-try1-data.md`, `m03-review-2026-12-02-quilt-try1.md` |
| 5 E2 hill | t1 (`f5_try4`) | fail (D4; outside-zone measured from the wrong spot) | fail | fail (ruling 33) | Placement and height vary per Seed; one height dial can't fit all | `m03-gate-2026-12-02-f5-try4-data.md`, `m03-review-2026-12-02-f5-try4.md` |
| | t2 (`f5_try7`) | D4 fail 42/202 | pass | **pass** `9d5747e` (ruling 34) | Open: hills airbrushed | `m03-gate-2026-12-02-f5-try7-data.md`, `m03-review-2026-12-02-f5-try7.md` |
| 6 summit + crest | m1 t1 (`f6_try3`) | D4 fail | fail | fail (ruling 35) | `_crest_shift` moved every row, so the whole range re-rolled | `m03-gate-2026-12-02-f6-try3-data.md`, `m03-review-2026-12-06-f6-try3.md` |
| | m1 t2 (`f6_try5`) | D4 fail at 240 m | fail | fail, method 1 closes (ruling 36) | The crest is the face's lip, so the face moved west; E-W bars, bowls | `m03-gate-2026-12-06-f6-try5-data.md`, `m03-review-2026-12-06-f6-try5.md` |
| | m2 t1 (`f6_try9`) | D4 fail 101/202 | fail, visible progress | fail (ruling 37) | Smooth round dome; straight E-W bar/wall | `m03-gate-2026-12-06-f6-try9-data.md`, `m03-review-2026-12-06-f6-try9.md` |
| | m2 t2 (`f6_try12`) | **cleanest yet; D4 12/12** | fail | fail (ruling 38) | Stamped flat mesa with a ring wall; 4 m ladder | `m03-gate-2026-12-06-f6-try12-data.md`, `m03-review-2026-12-06-f6-try12.md` |
| | m2 t3 (`f6_try13…`) | — | — | running | On a fail: escalate, form 7 starts | `m03-orchestration-handoff-2026-12-02.md` task queue |

**Trend.** Tries are not falling over time. They follow coupling: forms that add a local shape (2a creek, E2 hill, quilt) pass in 1-2 tries, and forms that reshape shared structure (dip slope 3, west edge 4, SE range E1, crest 6) take 4-7. The budget rule (3 tries per method, 2 methods) was bent once: form 3 got a fresh 3-try budget after escalation (ruling 14), so 7 gated tries in all. Rulings 22 and 27 also counted cause-check and probe runs outside the budget.

## 2. Methods and measurements

### What decided verdicts

| Measure | Role in practice | Misled? | Evidence |
|---|---|---|---|
| Fresh opus visual gate (20 m block-mean hillshade, blurred vs blurred, notes before numbers) | Decided every pass and most fails from 11-30 on | No case found where a later run reversed it. Biggest gaps it named (mottle, softness, faint valleys) are still open | all `m03-review-2026-1[12]-*` |
| Author's eye | Decided route changes: H1 rejected, W1 parked, ruling 14, ruling 30 | — | `m03-se-design-2026-11-30.md` lines 35-54; plan lines 380, 763 |
| D1 tests, D7 determinism, hash pin | Guard; never decided a verdict; reliable | No. One stale pin (A2) surfaced at E1 | plan line 199 |
| D2 decouple, east diff, outside-zone / locality, change map | Caught real faults: form 4 try 1 east re-pick (40-49 m), quilt L1 (85 m → 0.027 m) | Twice measured from the wrong spot (form 5 box instead of the hill; locality redefined for form 6) | plan lines 417, 803, 838 |
| D3 frozen rows (`gate.json`) | Failed E1 m2 t2 alone; otherwise waived as near-misses | **Yes.** block_tilt flips 12.2 → 16.8 on a 1° bearing shift; with_dip_area also tied to the strike bearing. Rows "flip with quilt noise" (rulings 13, 21, 24, 27, 29) | plan lines 159, 196, 425, 711 |
| D4 scale bands (`form_bands.py`) | Diagnostic; overruled by the picture each time | **Yes.** Passes hummocks as spurs (E1), can't see height excess, can't tell texture from valleys (ruling 9), passed f6_try12's ring wall 12/12. Its band was near zero width until widened to ±30 % | plan lines 93, 107, 179, 301, 875 |
| D5 regularity | Helped in E1 once fixed (240 m high-pass) | First version blind to the comb (linear detrend); reads 0.000 for C3 in the summit box, so dropped there; on the dip box it measured form 3's valleys during form 4 (rulings 15, 19) | `m03-review-2026-11-30-form-bands.md`; plan line 845 |
| Pits count | Guard; visible pits failed tries (form 4 t3, form 3 t5, form 6) | Pit y counted from the north once; depth alone overstates (7 m pits invisible at 20 m) | plan lines 482, 827 |
| Profile checks (crest-to-valley at x 3800/3400; dip-slope width) | Steered E1 m2; width check correctly predicted which Seeds failed form 3 | Width's 5° threshold puts C3's edge at ~100 m (7°: ~230 m) | plan lines 381-392, 419 |
| Census (13 shapes, reading reviewed) | Set the form order; held | Reading shape 11 was wrong ("knob chain") until the reviewer fixed it | `m03-census-2026-11-30.md`, `m03-review-2026-11-30-reading.md` |
| Scorer / profile-band test / fault finder (pre-11-30) | Retired | Yes: score fails its own test; a plain ridge passes the profile band; H1 numbers said "better" | `m03-independent-review.md`; `m03-review-2026-11-25-finish-plan.md` #6; `m03-se-design-2026-11-30.md` line 47 |
| Builder's own tests | Weak twice | Form 3 `test_each_valley_is_cut_all_along` (macro only, 5 m = cut); form 4 macro-only east test missed the export re-pick | plan lines 343, 417 |

### When the data gate and visual gate disagreed

| Run | D | V | Ruled | Who was right, by later outcome |
|---|---|---|---|---|
| E1 m2 t2 | fail (block_tilt) | pass, narrow | fail | Both partly. The row was an artefact, but try 3 was closer to C3 by the reviewer's own ranking |
| Form 3 m2 t1-t3 | pass under rulings | fail | fail | Visual. It took method 3 to pass |
| `f3_on_f4`, f3 m2 t4 | raw fail | pass, borderline | fail (by-eye faults the reviewer listed) | Visual's own findings. Try 6 fixed them |
| Form 4 m2 t2 | raw fail (4 rows) | pass | pass | Visual. 3 of the 4 rows cleared themselves at the form 3 re-gate |
| Form 3 m3 t6 | raw fail | pass | pass | Visual. Held through the quilt re-gate (ruling 31) |
| Quilt t1 | fail (Q2 roughness) | pass (mottle = biggest gap) | pass, mottle deferred | Both. The data row and the reviewer named the same fault, and the pass deferred it |
| Form 5 t2 | D4 fail | pass | pass | Visual |
| Form 6 m2 t2 | D4 12/12 pass | fail (ring wall) | fail | Visual. The builder flagged the mesa itself |

## 3. Process and harness

| Process | Helped / hurt / no difference | Evidence |
|---|---|---|
| Fresh reviewer per try (builder never grades) | **Helped.** Failed L1 try 1, A2, W1, export contract, finish plan (mirror, cliff transect). Corrected the reading (shape 11). Caught the data gate's flipped pit y and the 101 bar | reviews listed in §1; plan line 827 |
| Builder/gate split, gates always fresh | **Helped**, at a cost: gates died at the weekly limit on f6_try3 | `m03-orchestration-handoff-2026-12-02.md` |
| Resuming the same builder across tries | Helped (context kept); stated lesson | handoff "Lessons from form 3" |
| One form per run + locality tests | **Helped.** f6_try9/12 change maps blank south of y 2300-2800; earlier forms held | `m03-review-2026-12-06-f6-try12.md` crit. 5 |
| "quilt.py is frozen" (ARCHITECTURE §3.4) | **Hurt most.** Forced pick-old patches (W1, `dip_pick`, `west_pick`, hill pick, floor calm). Caused form 4 try 1's re-pick fail, W1's park, and noise-flipping D3 rows. Lifted by the author (ruling 30), not by the harness | `m03-w1-handoff-2026-11-28.md`; plan lines 417, 595, 763-776 |
| Data rows as pass/fail | **Hurt mildly.** Cost E1 one try on an artefact; about 10 mid-form rulings reinterpret them | §2 |
| Cause check first | **Helped.** Found real causes: blur ate the tongues, gully fade made pits, crest x snapped to cells made the ladder, `_crest_shift` moved every row, the quilt pick was *not* the cause of texture (form 3 m3) | plan lines 140, 323, 469, 665, 828 |
| Stall rule | **Mostly helped**: 6 of 8 stall calls changed method or route (table below) | below |
| Budget (3 tries × 2 methods, then escalate) | Bent: form 3 got 7 gated tries; probe runs outside the count | §1 trend |
| Held-out Seed 303 | **No difference to verdicts so far.** Never the sole reason to pass or fail. Useful as a generalisation check. 303's NE face offset was carried from f5 without being caught at form 5 | plan lines 826, 857; `m03-review-2026-12-06-f6-try12.md` crit. 3 |
| Seed 42 only (pre-11-30) | **Hurt.** Overfit: 42 best, 101/202 0 close | `m03-review-2026-11-30-three-seed-census.md` |
| Orchestrator handoff chain (5 orchestrators, 11-30 to 12-06) | Neutral. Pace held (forms 2-5 in 2 days), but the plan doc grew to 882 lines and is the only full log | handoffs 11-30, -f3, -f4, 12-02 |
| Image size cap (~60 KB, 300 px sheets) | Hurt reviewer resolution ("cannot see under 10-15 m") | plan line 54; `m03-review-2026-11-28-outlier-decouple.md` crit. 5 |
| "Read first: fresh-start brief" | **Stale.** The brief's method (continuous scores, Landlab stages) failed on day 1, but every orchestrator is still told to read it first | `m03-orchestration-handoff-2026-12-02.md` Rules; review 1 route B |
| Author not asked for granular calls | Mostly met from 11-30. But the structural fault (the frozen quilt) was found by an author-run side session, not the orchestrator | plan line 764 |

**Standing rulings.** The live block (`Tools/relief/VALIDATION.md`, copied into every handoff since 11-30) holds 9. The 11-28 handoffs held 11. When the block moved to VALIDATION.md, 6 older ones were dropped and 4 new ones added. One of the dropped rulings is "We still need to make sure our crest is breaking up into multiple peaks like c3" (2026-11-24), which is form 6's open fault. Whether the author approved the pruning is `unverified`. Numbered orchestrator rulings: 38 (14 and 30 are the author's). 7 waive near-misses (13, 21, 24, 27, 29, 31, 34). About 10 change how a measure is read after its result was known (4, 8, 9, 10, 12, 15, 16, 19, 32, and the form 6 locality decision).

**Stall declarations.**

| Stall | What happened next | Method changed? |
|---|---|---|
| Route A sim, relief steps (brief) | Fresh start | yes (route) |
| A2, 9 dial tries | Cause found (outlier coupling); valley frame; A2 redo passed | yes |
| W1, 4 tries | Pick-old route, 2 more tries, parked | yes, still failed |
| H1, 2 tries | Author: picture says no; neighbours read; E1 replaced H1-H3 | yes (route) |
| E1 m1 t2 (stall count 1) | Try 3 changed the lever (amplitude) only | no, then method 2 |
| Form 3 m1 t1 | Method 2 (split pick) | yes |
| Form 3 escalation (m1 stalled, m2 used) | Ruling 14: form 4 first, then 3 more tries | yes (order) |
| Form 3 m2 t5, builder's stall | Overruled (ruling 27: visible change), gated, failed; then method 3 | yes, one try later |

## 4. Recurring fault classes

| Fault | Seen in | Root cause | Fixed by | Still open? |
|---|---|---|---|---|
| Combs, even ribs, swells | Base SE comb, E1 m1, form 3 old gully field, f4_solo swells, f6_try3 101 ribs | One periodic phase (`sin`, `u`) for many features | Seed-drawn discrete features with uneven gaps (E1 m2, form 3 m2-3) | Form 3 t4 showed even discrete valleys can still read as regular |
| Ladders / terrace stripes | Form 3 blend band, f6_try12 rim | Grid-snapped crest x; rim steps where shape meets face | Smoothing (`DIP_PICK_SMOOTH_M`); f6 try 13 cause check | yes (form 6) |
| Straight E-W bars, troughs, walls | f6_try3/5/9, E1 m1 E-W bands | Row-wise ops (`_crest_shift`), quilt re-pick, breach cuts draining re-pick pits | Local change + detail blend (f6_try12) | fixed in f6_try12 |
| Closed pits / bowls / lens gashes | L1 t1, form 4 t3 (45 m), form 3 t5, form 5 t1, form 6 t1-t2 | Valley/gully ends that climb out; quilt re-pick on moved ground; breach max 4-6 m (author) | Fade 1.0, head tapers, soft profiles, local pick | 6-7 m pits logged for `pit-sweep` |
| Far-off changes from a local form | A2 (outliers), W1 (crest), form 4 t1 (east 40-49 m), f6_try3 (whole range) | Shared layers: chaotic global quilt pick; per-row structure shift | Valley frame, local quilt (ruling 31), zone-limited shift | quilt reach still ~750 m-1.5 km |
| Stamped / dropped-on look | E1 m2 t2 scarp stub, form 3 t5 slashes, f5 t1 knob, f6_try12 mesa | Analytic primitive with sharp edges or a flat top | Rounded profiles, tapers, prominence-based height (E1 m2 t3, form 3 m3, E2 teardrop) | form 6 |
| Height lost to blur | E1 m2 t1, E1 m1 | 120 m macro blur | Part of the height added after the blur | — |
| Texture level: mottle vs airbrushed | Quilt t1 mottle, E2 softness, f6 dome | One global quilt roughness; calm masks | Deferred to `quilt-roughness` | yes |

## 5. Doc status

| Group | Docs | Status |
|---|---|---|
| Live handoff and log | `m03-orchestration-handoff-2026-12-02.md`, `m03-orchestration-plan-2026-11-30.md` | live (split the plan: rulings / per-form logs) |
| Gate templates | `m03-gate-2026-12-02-f3-try6-data.md`, `m03-review-2026-12-02-f3-try6.md` | live (named as templates) |
| Form 6 in progress | f6 try3/5/9/12 gate + review pairs (8 docs) | live until form 6 closes; then keep try12 + the pass |
| Forms 7-9 order | `m03-census-2026-11-30.md` | live |
| Quilt contract and open roughness item | `m03-layer-plan-2026-12-02.md`, `m03-review-2026-12-02-layer-plan.md`, `m03-gate-2026-12-02-quilt-try1-data.md`, `m03-review-2026-12-02-quilt-try1.md` | live until the `quilt-roughness` card (whether ARCHITECTURE already holds the contract is `unverified`) |
| M03b import | `m03-review-2026-11-28-export-contract.md` | live for M03b (mirror check unresolved, `unverified` since) |
| Superseded handoffs | `m03-orchestration-handoff-2026-11-30.md`, `-f3.md`, `-f4.md` → 12-02; `m03-handoff-2026-11-27.md`, `-27b`, `-28`, `-28b` → orchestration 11-30; `m03-se-handoff-2026-11-30.md` → `m03-se-design`; `m03-w1-handoff-2026-11-28.md` → card ("Park W1") | superseded |
| Superseded plans | `m03-round6-reconciled-tasks.md`, `m03-visual-audit-review.md`, `m03-plan-reconcile-2026-11-24.md`, `m03-finish-and-import-2026-11-25.md` → handoffs 11-27 on | superseded |
| Superseded censuses | `m03-review-2026-11-28-forms-census.md`, `m03-review-2026-11-30-three-seed-census.md`, `m03-review-2026-11-30-reviewer.md` → `m03-census-2026-11-30.md` | superseded (keep the overfit finding) |
| Route A/B history | `m03-fresh-start-brief.md` (goal and constraints still apply), `m03-independent-review-brief.md`, `m03-independent-review.md` + `m03-independent-review/`, `m03-claims-review-2026-11-24.md`, `m03-review-2026-11-24-code.md`, `-plan.md`, `m03-review-2026-11-25-finish-plan.md`, `phase1-audit/` | history |
| Tooling and cleanup history | `m03-structure-audit-2026-11-25.md`, `m03-review-2026-11-27-tooling.md`, `m03-audit-fixes-2026-11-28.md`, `m03-review-2026-11-28-audit-deletion.md`, `m03-review-2026-11-30-form-bands.md`, `m03-review-2026-11-30-reading.md`, `m03-diag-2026-11-30-floor-stripes.md` | history |
| Pre-orchestrator form reviews | L1 ×2, A2 ×2, outlier decouple, W1 review, `m03-se-design-2026-11-30.md` | history (keep one per form as memory) |
| Per-try gate/review docs, forms 1-5 | 33 docs (see §1) | history except the keepers below |
| Patches and scripts | `m03-e1-method1-try3.patch` (method 1 replaced), `m03-w1-west-top-try4.patch` (replaced by try 6), `m03-w1-west-top-try6.patch` (W1 resume point), `m03-w1-scripts/` | trim the first two; keep try 6 + scripts while W1 is parked |

## Keep as memory (failed ideas and tries, one line each with why it failed)

- Continuous score + auto search: the score ranked a known-bad field above real windows (`m03-independent-review.md`).
- Profile-band test as a pass: a plain ridge from C3's median passes it (`m03-review-2026-11-25-finish-plan.md` #6).
- H1 outlier room: numbers and two sections said "better"; the plain hillshade showed no change (`m03-se-design-2026-11-30.md`).
- W1 west shoulder: 6 tries; the quilt re-pick moved the crest and face; parked (`m03-w1-west-top-try6.patch` to resume).
- A2 first round: face dials moved the outlier hills; fixed by the valley frame, not more dials (`m03-handoff-2026-11-28b.md`).
- E1 method 1 (field of spurs at even gaps): long E-W bands, edits far outside the box (plan line 117).
- E1 m2 try 1: narrow tongues vanish under the 120 m blur (plan line 140).
- Form 3 periodic gully field and analytic V cuts: ribs, then grooves, then slashes; dials swap one fault for another (ruling 28).
- Form 3 valley-keyed quilt pick: changed wall texture by under 1 %; C3's blotchiness is 100-300 m shape (plan line 665).
- Form 4 gully fade: valleys climbing out left 45 m closed basins (plan line 469).
- Form 4 carried detail: smeared into E-W streaks (plan line 468).
- Form 5 height above floor: one height dial gives weak and bold hills on different Seeds; prominence above the col works (ruling 33).
- Form 6 per-row crest shift: moves every form on that row (ruling 35).
- Form 6 crest-as-face-lip: bending the crest drags the face west (ruling 36).
- Form 6 radial dome, then ringed mesa: smooth falloff makes nested rings; a stamped rim reads as dropped on (rulings 37, 38).
- Frozen quilt + pick-old patches: texture described ground that no longer existed; the freeze was lifted (ruling 30).
- Regional D3 rows (block_tilt, with_dip_area) as pass/fail: flip on a 1° strike shift (plan line 196).
- Seed 42 only: overfit; 101/202 scored 0 close (`m03-review-2026-11-30-three-seed-census.md`).

## Trim candidates (proposal only)

- Superseded handoffs: `m03-orchestration-handoff-2026-11-30.md`, `-11-30-f3.md`, `-11-30-f4.md`, `m03-handoff-2026-11-27.md`, `-27b.md`, `-28.md`, `-28b.md`, `m03-se-handoff-2026-11-30.md`, `m03-w1-handoff-2026-11-28.md`.
- Superseded plans: `m03-round6-reconciled-tasks.md`, `m03-visual-audit-review.md`, `m03-plan-reconcile-2026-11-24.md`, `m03-finish-and-import-2026-11-25.md`.
- Superseded censuses: `m03-review-2026-11-28-forms-census.md`, `m03-review-2026-11-30-three-seed-census.md`, `m03-review-2026-11-30-reviewer.md` (move the overfit line into memory first).
- Route A/B and tooling history: `m03-independent-review/` (scripts, outputs), `phase1-audit/`, `m03-review-2026-11-24-code.md`, `-plan.md`, `m03-claims-review-2026-11-24.md`, `m03-review-2026-11-27-tooling.md`, `m03-audit-fixes-2026-11-28.md`, `m03-review-2026-11-28-audit-deletion.md`, `m03-structure-audit-2026-11-25.md`, `m03-review-2026-11-30-form-bands.md`, `m03-diag-2026-11-30-floor-stripes.md`.
- Per-try docs, keeping only the pass and the last fail per form. Trim: E1 `e1-try3`, `e1-try4`, `e1-m2-try2` reviews; form 3 `f3-m2` try1/try2 pairs, `f3-on-f4` pair, `f3-try4` pair; form 4 `f4-try1` pair, `f4-solo` pair. Keep: `e1-try5`, `e1-m2-try3`, `f2a-try1` pair, `f2b-stop`, `f3-m2-try3` (escalation), `f3-try5` pair, `f4-try3` pair, `f4-m2-try2` pair, `f5-try4` and `f5-try7` pairs.
- Patches: `m03-e1-method1-try3.patch`, `m03-w1-west-top-try4.patch`.
- Not trim, but fix: drop "read the fresh-start brief first" from the orchestrator rules, or cut the brief to goal + constraints, since its method failed.

## Live, do not trim

- `m03-orchestration-handoff-2026-12-02.md` (live handoff, task queue).
- `m03-orchestration-plan-2026-11-30.md` (all rulings and gate results; the only full log).
- `m03-gate-2026-12-02-f3-try6-data.md`, `m03-review-2026-12-02-f3-try6.md` (gate templates).
- All form 6 gate/review docs until form 6 closes.
- `m03-census-2026-11-30.md` (forms 7-9).
- `m03-layer-plan-2026-12-02.md`, `m03-review-2026-12-02-layer-plan.md`, quilt try 1 gate + review (for `quilt-roughness`).
- `m03-review-2026-11-28-export-contract.md` (for M03b import).
- `m03-w1-west-top-try6.patch`, `m03-w1-scripts/` (while W1 is parked).
- `m03-fresh-start-brief.md` (goal and hard constraints only).

## Check run and reads

- Read in full: `m03-orchestration-plan-2026-11-30.md` (lines 1-883), `m03-orchestration-handoff-2026-12-02.md`, `01-commits.md`.
- Partial, lines 1-~25 (the summary) each: every other `.md` named above. Also partial, lines 25-140 of `m03-w1-handoff-2026-11-28.md` and grep hits in lines 30-200 of `m03-se-design-2026-11-30.md`. One grep of the main card for the W1 outcome (lines 1071, 1139-1140).
- Not read: the patches, scripts and `phase1-audit/` contents; the data-gate docs' result tables; most review bodies beyond their summaries. Verdicts for those come from the plan's log and their summaries.
- Counted with grep: standing-ruling quotes per handoff (11 in 11-28b, 9 in 12-02); "stall" mentions per doc.
