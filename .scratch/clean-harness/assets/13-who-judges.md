# 13: Who judges and when (decision)

## Summary

- **The author gives every pass verdict.** The author judges every claimed pass and every milestone end. The fresh reviewer can only send a claim back to the builder. It never passes one. No number judges the look.
- **Before a form is built,** the fresh reviewer checks its reading of C3: the named shapes, highlighted on C3 and the neighbouring cells, with 3-5 plain lines. The author then gives a short go-ahead to build, without checking the reading in detail (Q7). After the first try, a change to the reading needs the reviewer's check, and it is listed in the author's review at the claim. Every freeze or ban names its exit.
- **During tries,** the builder reads its own pictures to choose the next step. That is not a verdict, so no AI gate runs on each try.
- **A stall** (2 tries with no visible change, or the try budget spent) goes to the reviewer, not the author (Q7). The reviewer confirms the stall and the switch of method.
- **At a claimed pass,** one fresh reviewer tries to disprove the claim. If the claim survives, the reviewer writes the author's review:
  - a plain-words list of what changed in the relief;
  - plain and highlighted pictures (before | after, then C3 | Seeds, then the whole Patch with 303);
  - the contour pair;
  - a change map for locality.

  The review has no numbers. The author decides whether the claimed pass passes. If it doesn't, the author and the session work out the next solution or approach together, from the session's recommendations (Q7).
- **At milestone end,** the author sees:
  - the whole Patch against C3 and its neighbouring cells, on 3 new Seeds as well as 42/101/202/303;
  - a change map from the start of the milestone;
  - a list of what passed, what is still open and what is parked.

  There is no AI verdict on the goal.
- **Blocking checks** are correctness only, and each one blocks a claim before the author sees it: the tests pass, the same Seed gives the same bytes, and a form changes ground only inside its own box (locality, Q3). Locality is shown to the author as a change map. Which numbers agents use as diagnostics is left to the engine-judging effort (author, Q3; see Open).
- **This reverses the 11-30 hand-over** ("I should not be required to make granular judgements"). The author looks twice per form, at the go-ahead and at each claimed pass, plus once at milestone end. The author doesn't look at tries, readings or stalls. On M03's record that is about 12 looks per milestone (6 go-aheads, 6 passes), plus one for each rejected claim.

Draft of the options: `out/13-draft.md`. Note on labels: in `m03-lessons.md`, fail 28 is "measures re-based after results". The ticket calls it "gates handed to Claude". The verdict (§1) links the two: the 11-30 hand-over led to the drift.

## Every current judging rule

Sources: `VALIDATION.md` (V), `ARCHITECTURE.md` (A), `project-CLAUDE.md` (P), lessons `m03-lessons.md` (W = what worked, F = what failed).

| Rule (source) | Keep | Change | Delete | Evidence |
|---|:-:|:-:|:-:|---|
| Author judges only at milestone end or on escalation (V summary, V §4 escalate, V §5) | | ✔ | | Q1. Retro 06: "your eye was taken out of the loop". ARCHITECTURE.md has 8 items marked "needs author sign-off" (5 in §2.1; retro 04 counts 5) while later work built on them. The frozen-quilt cause was found by the author's side session, not by the gates (retro 02). **New rule:** the author judges every claimed pass and every milestone end. |
| Author signs off the 5-panel sheet on every run (A §5 step 5, A guardrail 7 "no commit until the author rules") | | ✔ | | It was too slow ("far too slow", 11-24), and the author ended up judging granular faults (verdict §4 item 1). **New rule:** sign-off on claimed passes only, not on every run or try. What the 5-panel sheet holds isn't defined in the material (`unverified`). |
| Standing ruling "I should not be required to make granular judgements and changes" (V, 11-30) | | ✔ | | Q1 supersedes it for passes. It still holds for tries: the author isn't asked about each try. Ticket 10 should reword the ruling, not just copy it. |
| Standing ruling "i dont want to have to keep babysitting the approach ... I want to have trust that the processes can match the brief" (V, 11-23) | | ✔ | | Superseded for passes by Q1. Q7 keeps the author off readings and stalls: the author gives a go-ahead per form and judges claimed passes. |
| P l.9: "Terrain runs unattended ... stages are not gated on author sign-off; the author reviews the top-20 contact sheet after a batch. Seed 42 only until it works." | | | ✔ | Contradicts Q1 and Q6. Retro 04 already listed it as stale. |
| Memory `dont-reimport-legacy-gates` ("never add per-stage author sign-off ... add a statistic, not a human gate") | | | ✔ | Superseded by Q1 and Q3. 05-audit §4 said to keep its intent (no human gate, no babysitting). Q1 reverses that intent for claimed passes. |
| Data gate as a pass/fail gate (V §2, "both must pass") | | ✔ | | Q3: "no numbers judge". Measures failed as judges: F4, F5, F8, F12, F24, F25. In 8 gate disagreements the picture was right 6 times. Once the ruling went with the data (E1 m2 t2, the `block_tilt` artefact; by later outcome "both partly"), and once both named the same fault (quilt t1). **New rule:** only the correctness checks below block. |
| D1 tests pass (V §2) | ✔ | | | Correctness, not taste. It blocks. Which tests exist is left to ticket 06. |
| D2 decoupling / locality (V §2), quilt L1 (A §2) | | ✔ | | W8: it caught form 4's Patch-wide re-pick, which the picture missed. Q3: it **blocks** a claim, and the author sees it as a change map. How it's computed, including the current "dial off gives the old macro bit for bit" test, and whether it becomes structural, go to ticket 06 and the engine effort. |
| D3 frozen Phase 1 gate rows (V §2) | | | ✔ (as a gate) | F24: `block_tilt` flips on a 1° shift. Whether it survives as a diagnostic is left to the engine effort (Q3). |
| D4 scale bands (V §2) | | | ✔ (as a gate) | F25: it passed hummocks as spurs, and passed the ring wall 12/12. F28: its ±30 % band was re-based after results. It helped as a diagnostic on E1. Whether to keep it as one is left to the engine effort. |
| D5 regularity (V §2) | | | ✔ (as a gate) | F26: the first version was blind to the comb. It reads 0.000 for C3 in the summit box (retro 02). The diagnostic role is left to the engine effort. |
| D6 whole-Patch contour pair (V §2) | | ✔ | | It is a picture already, and it moves into the author's review sheet (Q2). The author's observation on C3's contours: "far cleaner … flowing". |
| D7 determinism (V §2) | ✔ | | | Correctness, not taste. It blocks. |
| Frozen measures with sha256 (A §4, `gate.json`, `reference_stats.json`) | | | ✔ (as a judge) | Measures don't judge (Q3), so a frozen judge has no role. The freeze itself held: the measures re-based after results (F28) were the D4 band and locality zones, not these files. Retro 04 called it "fine as a guard". Whether to keep the files as a guard on diagnostics is left to the engine effort. |
| Phase 1 "audit and freeze the measures before any dial moves" (A §4, guardrail 5) | | | ✔ (as judge-preparation) | It exists to make measures fit to judge, and Q3 removes that role. Retro 04: guardrail 5 is one "the work no longer follows". Its correctness work (the `hybrid` determinism test, the export-bundle check, pinned requirements, the `to20` fix) and the frozen hashes go to ticket 06 and the engine effort, not deleted here. The same goes for its independent reviewer, who confirms the Phase 1 pass. |
| Visual gate on every try, fresh opus reviewer (V §3, V §4) | | ✔ | | W2: it decided every pass correctly. W10: two gates per try paused form 6 for 4 days. Q4: one fresh reviewer, at claimed passes only (verdict R3). |
| Visual gate pass rules: shapes present on 2 of 3 Seeds, 303 the same kind, no new artefacts, nothing outside the mask changed (V §3) | | ✔ | | These become the reviewer's disproof checklist at a claim. The author's verdict decides. |
| Fresh reviewer; "the builder never grades its own test" (A guardrail 7, V §3, user rule) | | ✔ | | W3: reviewers failed L1, A2 and W1, and caught a flipped pit y. F27: builder-written tests were weak. Memory `independent-review-for-validation` already sets the order: "reviewer checks first, then the author signs off". **Kept at claims.** The reviewer also writes the author's review, so the author never reads the builder's own account (Q4). A fresh subagent isn't fully clean: hooks fire on it (peer inputs §3). |
| Reviewer is given the reading, numbers.json and diff, not the builder's reasoning; it tries to disprove (V §3) | | ✔ | | Drop numbers.json from what decides. Keep "try to disprove" and "no builder reasoning". |
| "Picture first" (reviewer writes by-eye differences before numbers, V §3) | | ✔ | | With no numbers in the verdict, it becomes "no numbers in the author's review" (Q2: "numbers fail me"). |
| Plain hillshade, no overlays, 315°/45°, VE 2 (V §3, memory `plain-hillshade-not-numbers`) | | ✔ | | Q2: "highlight on the patch and reliefs. I am a visual learner". It is supported by memory `embed-pictures-in-docs` (the annotated form overview was "super useful") and by the circled screenshots (verdict 01-prompts §4). The plain picture stays, with a highlighted copy beside it so the highlight can be checked. The session proposed that, and the author didn't answer "highlights only?" (Open). The render settings are part of what the author is shown, so they stay with this ticket: open. |
| Blurred vs blurred, 20 m block mean (V summary, author 11-30) | ✔ | | | An author ruling. Comparing raw output with the blurred C3 is unfair. Retro 04: it helped. |
| Seed 303 held out, reviewer only (V §3) | | ✔ | | Add 3 new, unseen Seeds at milestone end (Q6). 303 goes into the author's review too. The overfit evidence is weak: F11 marks its size `unverified`, and 303 never changed a verdict on its own (retro 02). |
| Reference reading by an AI reader; builder never edits it; re-run reader if wrong (V §1) | | ✔ | | Q7 (replaces Q5's author approval): the fresh reviewer checks the reading, with highlighted pictures, and the author gives a short go-ahead before the build. Shape 11 was misread until a reviewer fixed it, which shows the AI loop can correct a reading without the author. The author's 11-30 correction changed the SE reading. The dropped crest-peaks ruling sits on stuck form 6. |
| Changing a gate or reading after results (orchestrator rulings, V §4 "methods are the orchestrator's call") | | ✔ | | F28: about 10 of about 48 rulings (38 numbered, plus about 10 decisions) re-read a measure after its result. Q7: a change to the reading after the first try needs the reviewer's check, not the author's OK (Q5's recommendation, from verdict R1). The change is listed in the author's review at the claim, so drift shows up where the author judges. Methods stay with the orchestrator. On a rejected claim, the next approach is chosen with the author (Q7). |
| Stall rule (2 tries with no visible change) and at most 3 tries per method (V §4) | | ✔ | | The record is contested. Retro 06 says the handoffs say "stalled" about 40 times with another try on the same route each time. Retro 02 says 6 of 8 stall calls led to a real change, and 05-audit rates that `unverified`. A stall now goes to the fresh reviewer, which confirms it and the switch of method (Q7, replacing Q4's report to the author). The budget size is left to ticket 02/05 (verdict R4). |
| Escalation only when 2 methods stall, or when the reading is in doubt (V §4) | | | ✔ | Replaced by the reviewer's stall and reading checks (Q7). Form 3 was escalated under this rule, but late: the try budget was bent first (retro 02). |
| Milestone end: fresh reviewer verdict on the goal, 1 sheet, 10-line result (V §5) | | ✔ | | Q1 ("I judge work at the end of every milestone too") and Q6: no AI verdict on the goal. Unseen Seeds, the neighbouring cells, a change map since the start of the milestone, and a plain list of passed / open / parked forms, with pictures. |
| Status `ready-to-test`, never `verified` (V §5) | ✔ | | | The author verifies, consistent with Q1. |
| P l.49: "The orchestrator tests and sets `verified`" | | ✔ | | Conflicts with Q1 for picture-judged cards. Only the author sets `verified` on them (P l.50 already says look-and-feel cards wait for the author). |
| Memory `map-review-to-picture` (map each phrase of the author's picture review to a feature, and confirm it before building) | ✔ | | | The author now reviews every claimed pass, so a rejection comes as words about a picture. This rule turns those words into the next try. |
| What happens when the author rejects a claimed pass: revert in full (A §5 step 6, V §4 "Revert"), and commit before or after the verdict (V §7, A guardrail 7) | | ✔ | | Q7: the author decides whether a claimed pass passes. On a reject, the author and the session choose the next solution or approach together, from the session's recommendations. Still open: whether a rejected try is reverted in full, and whether the commit comes after the author's verdict. |
| One form per run (A guardrail 6) | ✔ | | | W5 and F10: batching hid which change hurt. A pass review needs a single change to describe in plain words (Q1). Whether it becomes structural belongs to ticket 06. |
| Phase 3 Unreal checks, judged in the editor by the author (A §6) | ✔ | | | It is already the author's eye on screenshots, which fits Q1. Not tested yet. |
| 60 KB image hook (300 px sheets) as it applies to review pictures (F29) | | ✔ | | It blocks visualisations that are readable to a human (Q1). It must not cap the author's or reviewer's sheets. The hook itself goes to ticket 05. |

Rules with no row here: memories `whole-range-contours-first` (its numeric gates fall under "no numbers judge"), `look-before-verifying-terrain`, `terrain-loop-speed`, `one-seed-until-it-works` and `by-eye-not-exact-c3`; global CLAUDE.md l.8, l.12 and l.16; ORCHESTRATION's haiku visual verdicts; PROTOTYPE-PROCESS l.17; and ARCHITECTURE §2.1's "a new sub-250 m form needs author sign-off". The audit (`out/13-audit.md`, Check 5) lists them. They go to ticket 10.

## The author's answers, word for word

**Q1. Who has the final say that a form passes?** (Recommended: the author's eye has the final say on every claimed pass, not on every try; a fresh AI reviewer screens each try first. Q4 later dropped the screen on each try.)

> for this project: I can make eye judgements on this project when a claimed pass is made. Those reviews must detail the changes made in simple terms to the relief along with visualations that are readable to a human
>
> for other projects: it should also stand that when a claimed pass is made it should task me to verify it personally, this comes in the recommendations in the reddit post to be assessed later
>
> I judge work at the end of every milestone too

**Q2. At a claimed pass, what exactly are you shown?** (Recommended: plain change list, before | after, C3 | Seeds, whole Patch, contour pair, numbers last.)

> 1 go so far as to even highlight on the patch and reliefs. I am a visual learner
>
> 5 numbers fail me

**Q3. Do numbers decide anything, or are they only for the agents?** (Recommended: no number judges; tests, determinism and locality block; locality shown as a change map.)

> agree, no numbers judge. change map works for me BUT setting which numbers matter for agent diagnostics should not be part of this session. when we judge the engine that can be decided. I beleive all set up work should be on the harness at this stage, is that correct?

(The session answered yes: the map's Destination and Notes keep it to harness decisions, and comparing against the current engine is the next effort. That reply was only partly right: ticket 02, inside this map, asks how output is measured. See Open.)

**Q4. What does the fresh AI reviewer do now that you judge every claimed pass?** (Recommended: no gate on each try; one fresh reviewer at a claim tries to disprove it and writes the author's review; stalls come to the author as one picture and one question.)

> follow the recommendations

**Q5. Who approves what "pass" means for a form, before it's built?** (Recommended: the author approves the highlighted reading before the build; after the first try it changes only with the author's OK; every freeze or ban names its exit.)

> follow the recommendations

**Q6. What do you see at milestone end?** (Recommended: whole Patch against C3 and its neighbours on unseen Seeds, change map since the start of the milestone, list of passed / open / parked, no numbers, no AI verdict on the goal.)

> ok

**Q7 (after the audit). Your total load.** (Asked: up to three looks per form, at the reading, the claimed pass and each stall, about 20 per milestone against the 5-6 quoted in Q1, with the case against: the 11-23 and 11-30 rulings, and the reviewer's fix of shape 11. Keep all three, or let the reviewer check readings and stalls?)

> reviewer check readins and stalls.
>
> I want to approve the build and resolve false passes

Asked to clarify: (a) "approve the build": a go-ahead before building, or approving the claimed pass? (b) "resolve false passes": what does it cover?

> (a) chose the option "Go-ahead before building" ("Before each form is built, you give a short yes or no to start, without checking its reading in detail. Then you also judge the claimed pass.")
>
> (b) I decide if a claimed pass, passes. We work on the next solution/appoach together based on recomendations

Q7 replaces Q5's author approval of the reading and Q4's stall report to the author.

## Open

1. **After a rejected claim:** whether the try is reverted in full, and whether the commit comes after the author's verdict.
2. **What counts as a milestone.** Q6 asked, and "ok" doesn't answer it.
3. **Highlights only, or plain plus highlighted** (asked after Q2, not answered), and the render settings of the author's pictures.
4. **Who chooses the diagnostics:** ticket 02 (in this map, from research) or the engine effort (the author's "when we judge the engine"). Ask when 02 opens.
5. **What the go-ahead shows the author.** The session's proposal: the form named in plain words, with its highlighted reading for reference. Not confirmed.

## Effects on other tickets

- **02 Objective and measures:** "how output is measured" becomes "the author's eye at claims and milestones". Whether 02 or the engine effort chooses the diagnostics is open (Open, item 4). 02's own question asks it, and the author's Q3 points to the engine effort.
- **04 Reverse-engineering plan:** a fit is judged by the author's eye on highlighted pictures, not by 02's measures.
- **06 Tests, linters, structure:** the correctness half of Phase 1 (determinism test, export-bundle check, pinned requirements), and locality as structure.
- **07 Spec-driven development:** for picture-judged work, the "test" is the reviewer-checked reading, the author's go-ahead, and the author's verdict at a claim. Compare spec review against that.
- **10 Clean rule set:** reword the 11-30 "granular judgements" and 11-23 "babysitting" rulings. Delete P l.9 and `dont-reimport-legacy-gates`. Reconcile the rules listed under the table.
- **14 Clean vs harness test:** the author judges, as Retro 06 §1 advised and Q1 confirms.
- **Global (not this project):** the author's Q1 words for other projects ("when a claimed pass is made it should task me to verify it personally"). They go to the global review with the reddit-post recommendations.

## Check against the six causes (`peer-inputs-07.md` §3)

1. **Yardstick:** the judging rules were evidence under test, not instructions. But Q4's recommendation is verdict R3, Q5's is R1 plus R5, and the stall report is R4. The author accepted two of them with "follow the recommendations", so in practice the verdict decided them. After the audit, Q7 overrode the R1 part (author approval of readings) and the stall report. R3 still stands on "follow the recommendations". The lessons, retro and verdict were all written inside the harness.
2. **Credit without evidence:** 7 rows are Keep. D1 and D7 are correctness checks with no recorded outcome either way. Phase 3 is untested. These are the weakest keeps. The new rules have no outcome in the record either: the reviewer writing the author's review, the reviewer's reading and stall checks, the go-ahead and the highlighted copy.
3. **Shielding:** the visual gate and the fresh reviewer, the two rules the record praised most, were both changed. But the blur ruling and the highlight answer weren't challenged because they are author rulings. The author's eye itself was never tested: no record shows the author re-checking a reviewer's pass.
4. **Adding vs deleting:** 8 deletes, 21 changes, 7 keeps. Five of the deletes are "as a gate", "as a judge" or "as judge-preparation", with the rest of the role deferred. In practice they are changes. Real removals: the escalation rule, P l.9 and `dont-reimport-legacy-gates`. About 7 things are added. Judging steps per try go from 2 AI gates to 0, and author looks go from 1 per milestone plus escalations to 2 per form plus the milestone review (Q7). Deference showed up: the author answered "follow the recommendations" twice and "ok" once to questions that gave little or no case against. When the audit put the count and the case against, the author changed the answer (Q7).
5. **Ponytail:** not loaded in this environment (`out/01-loaded.md`, map Notes).
6. **Written warning:** this answer was also guided by a prose brief. The Delete column was met partly with "as a gate" deletes, which shows the check can be met without deleting much. A different clean session audited the answer (`out/13-audit.md`).
