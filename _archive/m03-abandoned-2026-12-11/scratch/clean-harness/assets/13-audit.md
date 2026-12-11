# 13 audit: "Who judges and when"

## Verdict: **fail**, on one narrow point. Everything else is pass with fixes.

**What needs the author again:** the author's total load. In Q1 the author agreed to judge claimed passes on the strength of "roughly 5-6 looks per milestone, not 30+". Q4 then added stall reports and Q5 added a reading approval for every form, plus an OK for any reading change after try 1. The author accepted both with "follow the recommendations". Neither question gave the new count or a case against. On M03's own record that is about 6 reading approvals, 6 pass reviews and about 8 stall reports: roughly 20 looks, 3-4 times the number the author agreed to. The 11-23 standing ruling "i dont want to have to keep babysitting the approach" is never mentioned.

**The question to ask:**
> Under this decision you would look at each form up to three times: approve its C3 reading before the build, judge each claimed pass, and answer each stall report. On M03's record that is about 20 looks per milestone (6 readings, 6 passes, about 8 stalls), not the 5-6 quoted in Q1. The case against: your rulings of 11-23 ("i dont want to have to keep babysitting the approach") and 11-30 ("granular judgements"). Also, a reviewer corrected a wrong reading (shape 11) without you. Do you want all three looks? Or should the reviewer check readings and stalls, so you see them only at a claimed pass?

## Summary

- **Quotes:** every author quote matches the transcript (one trailing space dropped), and each sits under the right question. Two quotation marks elsewhere in the answer wrap paraphrases (fixes 1-2).
- **Leading questions:** Q4 gave one line against its own recommendation. Q5 and Q6 gave none. The per-form reading approval, the AI verdict being dropped at milestone end, the 3 unseen Seeds and the stall report rest only on "follow the recommendations" or "ok".
- **Table:** 30 rows. 22 hold. 4 cite wrong evidence: frozen measures, Phase 1, escalation and the sign-off count. 4 rest on unsupported evidence: Phase 1, Seed 303, stall, milestone end. In most of these the call itself still holds on the author's answers.
- **Internal contradiction:** the summary says "the author's eye is the only judge". But the fresh reviewer can reject a claim, and the author never sees that ("you see nothing", Q4). The answer also blurs whether locality blocks, although Q3's recommendation, which the author accepted, said it does.
- **Counts:** "6/18/6" holds. "6 of 8" holds, with a caveat. "About 10 of 38" should read "about 10 of about 48". "4 ARCHITECTURE rows" understates: the file marks 8 items "needs author sign-off", 5 of them in §2.1. "Forms 1-5 in about 2 days": the source says forms 2-5.
- **Missing rules:** 15 or more judging rules have no row. The most serious: the project CLAUDE.md "runs unattended" line, memory `dont-reimport-legacy-gates` (which the retro audit said to keep in intent), the 11-23 babysitting ruling, memory `map-review-to-picture`, and what happens when the author rejects a claimed pass.
- **Scope:** deleting Phase 1 outright also drops its correctness tests, which is engine work. It also contradicts the session's own Q3 reply. The render settings of the author's pictures were deferred, although they decide what the author is shown, which is this ticket's question. The choice of diagnostics was sent to "the engine effort", but ticket 02, inside this map, asks exactly that.
- **Fail 28:** the reading via verdict §1 is supported.
- **Six causes:** the self-check is too easy on itself for causes 1, 3 and 4. Q4 and Q5 copy verdict R3, R1, R4 and R5, so in practice the verdict decided them. 4 of the 6 deletes are "delete as a gate", with the diagnostic role deferred. The deference shown in "follow the recommendations" is never mentioned.

## Table: one row per row of the answer

| # | Rule | Answer's call | Verdict | Opposite stronger? | Evidence |
|---|---|---|---|---|---|
| 1 | Author judges only at milestone end or on escalation | Change | holds (one count wrong) | no | The retro 06 quote, and the author-run side session that found the frozen-quilt cause (02-handoffs l.133), both hold. "4 ARCHITECTURE rows" is wrong: ARCHITECTURE.md marks 8 items "needs author sign-off" (l.34, 35 twice, 54-58), and retro 04 (l.11, 106) counts 5 in §2.1. Retro 01 names 4 "several". The Keep case is real but weaker. 05-audit §4 says the intent of `dont-reimport-legacy-gates` ("no human gate") is "what VALIDATION.md does today; don't drop its intent". The author's Q1 words override it, but the row should say it supersedes that. |
| 2 | 5-panel sheet signed off every run | Change | holds (wrong section cited) | no | "far too slow" (11-24) holds (memory `terrain-loop-speed`, 04-other l.177). The granular faults are in verdict **§4 item 1**, not "§5.1". The same wrong section is cited in Q5. What the 5-panel sheet holds is not defined anywhere in `material/`: `unverified`. It would be settled by the card, or by `grampians_check.py`, which is code and out of scope. |
| 3 | "I should not be required to make granular judgements" (11-30) | Change | holds | no | Q1 supersedes it for passes. |
| 4 | Data gate as pass/fail | Change | holds | no | 02-handoffs l.102-113: 8 disagreements. The picture was right in 6. E1 m2 t2 was ruled with the data, but by later outcome it was "both partly". Quilt t1 was "both". So "data 1" means data won 1 by ruling, not by outcome. |
| 5 | D1 tests pass | Keep | holds (weak) | no | No recorded outcome either way. 04-other l.13: whether the tests pass is `unverified`. F27: builder-written tests were weak. The Delete case is no stronger, because correctness checks are cheap. |
| 6 | D2 decoupling / locality | Change | holds, but incomplete | **yes, as a block** | W8 holds. The row says only "show it as a change map". The Q3 recommendation the author accepted said locality *blocks* ("A few checks stay as blocking correctness checks … a form only changes ground inside its own box"). The row and the summary must say it blocks. The row also silently drops the "dial off gives the old macro bit for bit" test. Whether locality becomes structural is ticket 06's question (peer inputs §2.4), not the engine effort's. |
| 7 | D3 frozen Phase 1 rows | Delete (as a gate) | holds (one clause unsupported) | no | F24 holds. "The Phase 1 suite never got real windows past it without re-deriving the bands" is not in the record. ARCHITECTURE §4 lists 6-10 rows on real windows as a known fault before the audit, not as an outcome. |
| 8 | D4 scale bands | Delete (as a gate) | holds | no | F25, F28 and the E1 diagnostic all hold (VALIDATION l.61, 02-handoffs l.94). |
| 9 | D5 regularity | Delete (as a gate) | holds | no | F26 holds, and so does "0.000 for C3" (02-handoffs l.95). |
| 10 | D6 contour pair | Change | holds | no | The quote is from `m03-contour-comparison-try3.md` l.40, an observation by eye, not a standing "ruling". Fix the label. |
| 11 | D7 determinism | Keep | holds | no | Correctness. No outcome either way. |
| 12 | Frozen measures with sha256 | Delete (as a judge) | **wrong** (evidence) | no for judging. Yes for the freeze as a guard on diagnostics, but that is engine scope | "F28: 'frozen' measures were re-based anyway" is wrong. F28's examples are the D4 ±30 % band, the outside zone and the form 6 locality. None of them is in the sha256-frozen `gate.json` or `reference_stats.json`. D4 lives in `form_bands.py`, which was never frozen (VALIDATION l.61). The freeze held. 04-other l.109 calls it "fine as a guard", and retro 04 l.232 says Keep "frozen measures only at Phase 1". The delete still follows from Q3. Rewrite the evidence. |
| 13 | Phase 1 "audit and freeze before any dial moves" | Delete | **unsupported**, and out of scope | **yes** (Change: keep the correctness half) | "A §4 was never passed as written" is contradicted. Retro 01 l.47 says "Two-phase gate … succeeded, then changed", and ARCHITECTURE l.94 records the freeze on 11-24. The guardrail 5 quote holds (04-other l.11). Phase 1 also holds correctness work that D1 and D7 depend on: the `hybrid` determinism test, the export-bundle check, pinned requirements and the `to20` fix (ARCHITECTURE l.98-102). The session's own Q3 reply sent "the frozen Phase 1 hashes" to the engine step. Fix: "Delete as judge-preparation. The tests and the hashes go to 06 or the engine effort." |
| 14 | Visual gate on every try | Change | holds | no | W2, W10 and R3 hold. |
| 15 | Visual gate pass rules | Change | holds | no | No evidence cited, but it follows from Q4. |
| 16 | Fresh reviewer; builder never grades | Change | holds | no | W3, F27 and peer inputs §3 hold. Memory `independent-review-for-validation` already says "reviewer checks first, then the author signs off". Cite it. |
| 17 | Reviewer gets reading, numbers.json and diff | Change | holds | no | Follows from Q3. |
| 18 | Picture first | Change | holds | no | Q2: "numbers fail me". |
| 19 | Plain hillshade, no overlays, 315°/45°, VE 2 | Change | holds (one deferral wrong) | no | The Q2 quote holds. Evidence the answer missed: memory `embed-pictures-in-docs` (the annotated form overview was "super useful") and 01-prompts l.164 (the author circles areas on screenshots). Both support the highlighted copy. Sending "render settings" to the engine effort is a scope error, because what the author is shown is this ticket's question. The author never answered "Tell me if you'd rather have the highlights only" (transcript, after Q2). Plain plus highlighted is the session's choice, not the author's. |
| 20 | Blurred vs blurred | Keep | holds | no | Author ruling (VALIDATION l.30). Memory `compare-blurred-vs-blurred`. |
| 21 | Seed 303 held out | Change | **unsupported** (overfit evidence) | no (about equal) | F11 itself says the overfit's "size is `unverified`". 05-audit §4: "one census … may be Seed spread". 02-handoffs l.11: "303 never changed a verdict on its own". The 3 unseen Seeds rest only on Q6's "ok". |
| 22 | Reference reading by an AI reader | Change | holds (facts) | partly: needs the author (see Verdict) | Shape 11 (02-handoffs l.98), the 11-30 correction and F23 all hold. Shape 11 also shows the reader-plus-reviewer loop correcting itself without the author, which supports the Keep case. The answer leaves that out. "Your approved reading would have held it" (Q5) is speculation: the crest ruling was lost by pruning a rulings block (F30), and an approved reading can be pruned the same way. |
| 23 | Changing a gate or reading after results | Change | holds (count off) | no | 02-handoffs l.13: "38 numbered, plus about 10 'decisions'", of which about 10 re-read a measure. So it is about 10 of about 48, not "of 38". 05-audit §4 adds support: "builder doesn't grade its own test doesn't clearly cover the orchestrator's own rulings". |
| 24 | Stall rule and tries per method | Change | **unsupported** (one-sided) | no (about equal) | "Stalled about 40 times with no change of route" is retro 06's claim (l.27), and "about 40" counts uses of the word. 02-handoffs l.10 says 6 of 8 stall calls led to a real change. 05-audit row 14 rates that `U` (unverified), and retro 04 l.233 keeps the stall call. The record is contested. The row should say so. |
| 25 | Escalation only when 2 methods stall | Delete | **wrong** (evidence) | no | "Kept the author out on form 3" is false. Form 3 m2 t3 was "escalated to author" (02-handoffs l.62, l.147, ruling 14). It was late, because the budget was bent (l.127), but it happened. Form 6 was queued to escalate (l.79). The replacement by the stall report rests on Q4. |
| 26 | Milestone-end AI verdict on the goal | Change | **unsupported** (evidence) | no | Retro 06 §3 is about the judge for the clean-rules *test* ("The author, or a blind fresh reviewer"), not a milestone review. Citing it here is a stretch. The call does rest on Q1 ("I judge work at the end of every milestone too") and Q6's "ok". The case for keeping the AI verdict as one input the author reads, not as the decider, was never argued. |
| 27 | `ready-to-test`, never `verified` | Keep | holds | no | project-CLAUDE l.48-50. Its l.49 ("The orchestrator tests and sets `verified`") is not handled; see Missing rules. |
| 28 | One form per run | Keep | holds | no | W5 and F10. |
| 29 | Phase 3 Unreal checks by the author | Keep | holds (untested) | no | ARCHITECTURE l.136. |
| 30 | 60 KB image hook | Change | holds (quote wrong) | no | F29 holds. The row's quotation "visualisations readable to a human" isn't the author's wording ("visualations that are readable to a human"). |

## Check 1: the author's words

- All 6 blockquotes match the transcript's user turns (lines 153, 172, 180, 196, 205, 212). The only difference is a dropped trailing space in Q1. Each quote sits under the question it answered.
- **Rendering:** the Q2 blockquote puts "1 …" and "5 …" on consecutive `>` lines. In Markdown that renders as one line ("…I am a visual learner 5 numbers fail me"), and the "5" stops pointing at item 5. Add a blank `>` line between them.
- **Paraphrases in quotation marks:**
  - Effects, Global: "a claimed pass tasks the author to verify it personally". The author wrote "when a claimed pass is made it should task me to verify it personally".
  - Row 30: "visualisations readable to a human".
- **Stronger than said:**
  - Summary: "The author's eye is the only judge of the look." The author said "I can make eye judgements … when a claimed pass is made". The design also lets the reviewer reject claims unseen, so "only judge" is false as written. Say "the author gives every pass verdict. The reviewer can only send a claim back."
- **Missing context:** Q1 is shown without its recommendation. That recommendation had "a fresh AI reviewer screens it [each try]", and Q4 reversed it. Add it, so a reader sees what the author's Q1 answer was given.
- **Session's own answer:** the "(Answered yes …)" under Q3 is labelled correctly as the session's reply. But see Check 6: the reply was only partly right.

## Check 2: leading questions (Q4, Q5, Q6)

| Q | Fair case against? | Did the author know what they agreed to? | Rests only on the reply |
|---|---|---|---|
| Q4 | One line ("the reviewer also caught faults on failed tries"). Missing: the reviewer that failed to disprove a claim then writes the author's review, so it frames what the author sees; rejected claims never reach the author, so an AI veto stays; retro 06 §3 calls "the session judges its own pictures" "self-grading, which the record shows doesn't work", against "that's not a verdict"; the stall reports add author looks. | Partly. On cost, yes. On the framing, the veto and the extra looks, no. | No gate on each try. The reviewer writes the author's review. Stall reports to the author. |
| Q5 | **None.** No cost, no counter-evidence. The shape 11 fix by a reviewer, which shows the AI loop correcting itself, was presented only as a reason for the author to approve readings. "Every freeze or ban names its exit" (verdict R5) was bundled in with no evidence. | No. The added look per form, and the per-change approvals, were not counted against Q1's "5-6 looks". | Author approval of each form's reading before the build. Author OK for reading changes after try 1. The freeze/ban exit rule, although 04-other l.239 ("guardrail expiry") supports it independently. |
| Q6 | **None.** The overfit evidence was given as settled; its source marks it `unverified`. The removal of the AI verdict was argued by analogy (retro 06 §3). Q6 also asked "say what counts as a milestone", and "ok" doesn't answer that. | Mostly. It is low-cost and follows from Q1's "I judge work at the end of every milestone". | 3 unseen Seeds. Dropping the AI verdict on the goal. "The reviewer prepares the sheets". What counts as a milestone is still undecided, and the answer doesn't flag it. |

## Check 4: counts and numbers

| Claim | Result | Source |
|---|---|---|
| "picture won 6 of 8, data 1" | holds, with a caveat | Lessons W2. 02-handoffs l.102-113. The data "won" by ruling. By outcome the case is "both partly", and an 8th case (quilt) is "both". |
| "about 10 of 38 rulings re-read a measure" | slightly wrong | 02-handoffs l.13: about 10 of 38 numbered rulings plus about 10 decisions. |
| "4 ARCHITECTURE rows need sign-off" | understated | ARCHITECTURE.md has 8 such marks (5 in §2.1). Retro 04 counts 5. Retro 01 names 4. |
| "forms 1-5 in about 2 days" (Q1 question, not in the answer) | roughly holds | 01-commits l.81 and 02-handoffs l.130 say "forms 2-5 in two days". E1 passed 11-30 and form 5 on 12-01 or 12-02. |
| "5-6 looks per milestone, not 30+" (Q1) | holds for passes only | 6 passes in M03. The figure leaves out reading approvals (Q5) and stall reports (Q4), which were added later. See Verdict. |
| "6 keeps, 18 changes, 6 deletes" | holds | Recounted: K rows 5, 11, 20, 27-29. D rows 7-9, 12, 13, 25. 4 of the 6 Ds are "as a gate" or "as a judge". |
| "fresh reviewers changed real outcomes 5+ times" (Q4) | holds | 04-other l.9. |
| "4-day pause" | holds | Lessons W10. 02-handoffs l.24. |

## Check 5: missing rules (no row in the table)

- **project-CLAUDE l.9:** "Terrain runs unattended … stages are not gated on author sign-off; the author reviews the top-20 contact sheet after a batch. Seed 42 only until it works." This is a direct conflict, and it should be Delete.
- **project-CLAUDE l.49:** "The orchestrator tests and sets `verified`". This conflicts with Q1. **l.3:** "relies on you to review your own work".
- **VALIDATION standing ruling 11-23:** "i dont want to have to keep babysitting the approach … I want to have trust that the processes can match the brief." This is the main counter-ruling to Q1, and it is not addressed.
- **Memory `dont-reimport-legacy-gates`:** "never add per-stage author sign-off … add a statistic, not a human gate". 05-audit §4 says keep its intent. The decision overrides it, and should say so.
- **Memory `map-review-to-picture`:** map each phrase of the author's picture review to a feature and confirm it before building. The author now reviews every claim, so this decides what happens after a rejection. It is missing.
- **What happens when the author rejects a claimed pass:** a full revert (ARCHITECTURE §5.6, VALIDATION §4 "Revert")? A new try? Is the commit made before or after the author's verdict (VALIDATION §7, guardrail 7)? This is a harness decision, and it is neither made nor deferred.
- **Memory `whole-range-contours-first`:** "Gate each run on … contour wander, crest height along the range, and the height difference after 500 m smoothing" are numeric gates with no row. "Brief reviewers with the whole-Patch contour pair first" also has none.
- **Memory `look-before-verifying-terrain`:** look at the picture before presenting it. This supports "the builder reads its own pictures". It also says it "does not gate unattended M03 runs".
- **Memory `terrain-loop-speed`:** "send [the picture] before the builder or reviewer reports … one reviewer pass at the end of a form". This supports Q4, and it also implies the author sees a picture per run.
- **Memory `one-seed-until-it-works` and ARCHITECTURE guardrail 8** ("Seed 42 is the focus"): no row. They conflict with the 4+3 Seeds.
- **Memory `by-eye-not-exact-c3`:** "take the author's by-eye faults as the target list". This bears on who sets the target (Q5).
- **Global CLAUDE l.12:** "The picture is the pass … Numbers help diagnose." It supports the decision, and should be a Keep row.
- **Global CLAUDE l.16:** "Record both verdicts; a disagreement is a fail until resolved", "Only the reviewer sees holdouts" (which Q6 changes) and "Reviewers over-flag, so skip trivial changes".
- **Global CLAUDE l.8:** "At most 3 questions a session". Do stall questions count toward it?
- **ORCHESTRATION l.33, 56:** "visual verdicts" by haiku, as "a text verdict". This conflicts with the opus reviewer.
- **PROTOTYPE-PROCESS l.17:** "Held-out checks run once, at milestone end", and gates are added only for faults the author points at. This supports Q6, and is uncited.
- **ARCHITECTURE §2.1 l.60:** "A new sub-250 m form needs author sign-off". The backlog of 8 pending sign-offs is also not decided.
- **ARCHITECTURE §4:** "An independent opus reviewer confirms the [Phase 1] pass. It alone runs the held-out failed runs." It falls under row 13 but is not named.
- **VALIDATION §4:** escalate "when the reading itself is in doubt". This second trigger is not carried into the stall report or Q5.

## Check 6: scope

- **Engine or code decided anyway:**
  - Row 13 deletes Phase 1 whole, including its determinism test, export-bundle check, pinned requirements and the `to20` fix. That is code work, and it contradicts the session's Q3 reply ("the frozen Phase 1 hashes all go to the engine-judging step").
  - Row 6 silently drops D2's "dial off gives the old macro bit for bit" test, which is a code design choice.
- **Harness decisions deferred or left out:**
  - The render settings of the author's pictures (row 19).
  - Whether locality blocks (row 6 and the summary).
  - What happens when the author rejects a claim (Check 5).
  - What counts as a milestone (Q6).
- **Deferred to the wrong place:**
  - "Which measures serve as diagnostics" goes to "the engine effort". But ticket 02 (in this map) asks "how is its output compared … say whether numbers judge or only diagnose", and sends only `gate.json` to the compare step.
  - The session told the author "Yes, that's correct" to "all set up work should be on the harness". That is right for the current code, but it misses that 02 designs measures from research.
  - The author's own words ("when we judge the engine that can be decided") support the deferral. So: `unverified` which the author meant. It would be settled by one line to the author when 02 opens, not now. Fix: the "Effects on 02" line should name the conflict, not silently drop part of 02's question.
  - Locality as structure belongs to 06, not to the engine effort.

## Check 7: the fail 28 label

**Supported.** Lessons F28 reads "Measures re-based after results … the gate drifts toward the run". Verdict §1 l.9 reads "On 11-30 you asked Claude to 'generate rules and gates' … The retro later found the gates drifting toward the runs (lessons #28)", and scorecard l.25 makes the same link. The ticket's label is the verdict's causal reading, not the lessons' wording. The answer states this openly.

## Check against the six causes (the answer's self-check, then mine)

1. **Yardstick.** The self-check says "the answers decided". But Q4 is verdict R3, Q5 is R1 plus R5, and the stall report is R4. Two of them were accepted with "follow the recommendations", so in practice the verdict decided them. "One input, not the yardstick" is overstated.
2. **Credit without evidence.** It names the weak keeps (D1, D7, Phase 3). It doesn't count the *new* rules: the reviewer writing the author's review, the reading approval, the highlighted copy and the stall report. None of them has an outcome in the record.
3. **Shielding.** It says the visual gate and the reviewer were challenged. But "both are author rulings" exempted the blur ruling and the highlight answer from challenge. The author's eye itself was never tested: there is no record of the author re-checking a reviewer's pass, the same gap the draft (item 6) found for the visual gate.
4. **Adding vs deleting.** "6 deletes" hides that 4 are "as a gate" or "as a judge", with the diagnostic role deferred. In practice they are Changes. Real removals are 2 (Phase 1, which is overreaching, and the escalation rule), against about 7 additions. Author touchpoints go from 1 per milestone plus escalations to up to 3 per form. The deference this cause names showed up twice in this session ("follow the recommendations"), and the self-check doesn't mention it.
5. **Ponytail.** Holds: it is off (map Notes) and not loaded (`out/01-loaded.md`).
6. **Written warning.** The structural check (a Delete column) was met in form. The "as a gate" deletes show it can be met without deleting much.

**My own check.**
- *Cause 1:* I used the same records the answer used, all written inside the harness. My corrections are record against record (lessons vs retro 02 vs 05-audit), not against outside truth.
- *Cause 3:* I did not challenge the author's Q1 to Q3 answers. They are the author's to give.
- *Cause 4:* I recommend asking the author one more question, not adding rules. Most of my fixes cut or correct text.
- *Same model family:* I could disprove facts. Five evidence claims are wrong or unsupported (rows 12, 13, 25, 24, 21), there are two inconsistencies (the "only judge" line, the locality block), and the sign-off count is wrong. I could not disprove the core design: the author judges at claims, no number judges, and the reviewer works only at claims. I lean the same way as the answer, and that shared prior is exactly what this audit can't test. The record can't settle whether the author's eye at every claim beats the reviewer. Only a trial would (ticket 14).

## Fixes (small; no author input needed)

1. Q2 blockquote: add a blank `>` line between "1 …" and "5 …".
2. Remove quotation marks from the two paraphrases (Effects, Global; row 30), or quote the author exactly.
3. Summary: replace "only judge" with "gives every pass verdict; the reviewer can only send a claim back". State that tests, determinism and locality **block** (Q3 recommendation, accepted).
4. Show Q1's recommendation under Q1, as the other questions have.
5. Row 1: say 8 sign-off marks (5 in §2.1). Mark the 11-23 babysitting ruling and `dont-reimport-legacy-gates` as superseded by Q1.
6. Row 2 and the Q5 evidence: verdict §4.1, not §5.1.
7. Row 7: drop the unsupported clause about the Phase 1 suite.
8. Row 10: "observation", not "ruling".
9. Row 12: replace the F28 claim. The re-based measures were not the frozen files. The delete rests on Q3.
10. Row 13: change to "Delete as judge-preparation". The correctness tests and the hashes go to 06 or the engine effort, which matches the Q3 reply.
11. Row 19: keep the render settings in this ticket, or mark them as open. Note that "highlights only" was never answered.
12. Row 21: mark the overfit evidence `unverified`. Cite 02-handoffs: 303 never changed a verdict.
13. Row 23: "about 10 of about 48".
14. Row 24: note that the stall record is contested (02 vs 06, 05-audit `U`).
15. Row 25: correct it. Form 3 *was* escalated, late.
16. Row 26: drop the retro 06 §3 analogy. Cite Q1 and Q6.
17. Add rows for the Check 5 items. At least: project-CLAUDE l.9 and l.49, the 11-23 ruling, `dont-reimport-legacy-gates`, `map-review-to-picture`, and the reject-a-claim path (mark that one open).
18. Add to "Open": what counts as a milestone (Q6 unanswered), and diagnostics in 02 vs the engine effort.
19. Self-check: rewrite causes 1, 3 and 4 as above, and name the deference.
