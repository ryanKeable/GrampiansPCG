# Who judges and when

Type: grilling
Status: closed
Blocked by: 01
Blocks: 02, 04, 07

## Question

Who judges the generator's output, how, and when? Your eye on every run, at milestones, or by a reviewer, and what you're shown each time. Do numbers judge, or only diagnose?

- Evidence: the retro ("your eye was taken out of the loop"), `m03-lessons.md` fail 28 (gates handed to Claude, 2026-11-30) and fails 4, 5, 8, 24, 25 (measures failed as judges), practice-review verdict R1.
- Promoted from the map's fog by the author, 2026-12-08, from ticket 01's critique (`assets/01-ticket-critique.md`, Map §Missing tickets 2).

**Runs in the clean review environment** (map Notes: the brief, the six causes and the Delete-column check).

## Brief

`C:\clean-review\START-13.md` (written 2026-12-08). Start it from a plain terminal: `$env:CLAUDE_CONFIG_DIR='C:\claude-clean'; cd C:\clean-review; claude`, then prompt: `Read START-13.md.`

## Answer (2026-12-08)

Decided in the clean environment, audited by a different clean session, and the audit's 19 small fixes applied. Files: `assets/13-who-judges.md` (the decision and the 36-row rules table), `assets/13-answers.md` (the author's words, verbatim), `assets/13-audit.md` (the audit; it predates Q7, so its verdict section refers to the question Q7 has since answered). The options draft stays at `C:\clean-review\out\13-draft.md`.

- **The author judges.** The author gives every pass verdict and judges every milestone end. No number judges the look.
- **Before each form:** a fresh reviewer checks the form's reading of C3 (the named shapes, highlighted on C3 and its neighbouring cells, with 3-5 plain lines); the author gives a short go-ahead to build without checking the reading in detail. A changed reading after the first try is re-checked by the reviewer and listed in the author's review. Every freeze or ban names its exit.
- **During tries:** no AI gate. The builder reads its own pictures to choose its next step. A stall (2 tries with no visible change, or the try budget spent) goes to the reviewer, which confirms it and the switch of method; the author isn't asked.
- **At a claimed pass:** the fresh reviewer tries to disprove it and can only send it back. If it survives, the reviewer writes the author's review: what changed in plain words, plain and highlighted pictures (before | after, C3 | Seeds, the whole Patch with 303), the contour pair and a change map. No numbers. The author decides; on a reject, the author and the session choose the next approach from the session's recommendations.
- **At milestone end:** the whole Patch against C3 and its neighbouring cells, on 3 new Seeds plus 42/101/202/303, a change map since the milestone started, and a list of passed, open and parked. No AI verdict on the goal.
- **What blocks a claim:** correctness only: tests pass, same Seed gives the same bytes, and a form changes ground only inside its own box (locality).
- **Author's load:** about 12 looks per milestone on M03's record (6 go-aheads, 6 pass reviews), plus one per rejected claim and the milestone-end review. The author doesn't look at tries, readings or stalls. This reverses the 11-30 hand-over. The audit failed on load; the author answered Q7: "reviewer check readins and stalls. I want to approve the build and resolve false passes".

Rules table (36 rows): 7 keep, 21 change, 8 delete.
- Delete: data gate rows D3, D4 and D5 as gates; the frozen measures as a judge; Phase 1 as judge-preparation (its correctness tests go to 06); the 2-method escalation rule; the project CLAUDE.md line "terrain runs unattended"; the memory note `dont-reimport-legacy-gates`.
- Keep: D1 tests; D7 determinism; blurred vs blurred; `ready-to-test`; one form per run; the Phase 3 Unreal checks; the memory note `map-review-to-picture`.
- Change, worth naming: project CLAUDE.md "The orchestrator tests and sets `verified`" (only the author sets `verified` on picture-judged cards); Seed 303 joins the author's review and 3 unseen Seeds are added at milestone end; the 60 KB image hook must not cap the author's or reviewer's sheets.

Caveats from the answer's own six-causes check and the audit (read these before using the counts in 05 or 10):
- Only 3 deletes are real removals: the escalation rule, the "runs unattended" line and `dont-reimport-legacy-gates`. The other 5 are "as a gate", "as a judge" or "as judge-preparation", with the rest of the role deferred, so in practice they are changes. About 7 things are added.
- Deference: the author answered "follow the recommendations" twice (Q4, Q5) and "ok" once (Q6), to questions with little or no case against, so verdict R1, R3 and R4 decided them in practice. When the audit put the count and the case against, the author changed the answer (Q7). R3 (one reviewer, at claims only) still rests on "follow the recommendations".
- No outcome on record for the new rules (the reviewer writing the author's review, the reading and stall checks, the go-ahead, the highlighted copy), nor for the keeps D1, D7 and Phase 3. The author's eye was never tested either: no record shows the author re-checking a reviewer's pass.
- The audit could disprove facts (5 evidence claims, 2 inconsistencies, one count; all fixed) but not the core design, and it shares the answer's prior. Only a trial settles whether the author's eye at every claim beats the reviewer (ticket 14).

Open (none blocks closing): (1) after a rejected claim, whether the try is reverted in full and whether the commit waits for the verdict; (2) what counts as a milestone; (3) highlighted pictures only, or plain plus a highlighted copy, and render settings; (4) whether 02 or the engine effort chooses the diagnostic numbers (ask when 02 opens); (5) what the go-ahead shows the author.

Effects recorded on 02, 04, 05, 06, 07, 10, 12 and 14 (dated notes at the end of each). Nothing in the live harness is changed yet: the deletes above are 10's to apply.

- 2026-12-09 (from 02's closing): the fresh reviewer's reading check also checks the C3 reading and 02's "keeps" list against the DEM before the go-ahead (02 row R1; the DEM contradicts `m03-c3-reading.md` shapes 4, 5, 6, 10 and 11). Every author picture shows C3 and C5 (02 Q3). Judge the arrangement and kinds, not C3's positions (02 Q2).
