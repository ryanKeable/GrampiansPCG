# Delete first harness review

Type: grilling
Status: closed (2026-12-09)
Blocked by: 01, 12, 14 (added 2026-12-08: 12's merged A/B list replaces the A-arm verdict as the input)

## Question

Judge this project's full harness against outcomes on record (Retro 01-06, `m03-lessons.md`, ticket 14's result) and the external sources (the r/aigamedev post; the Tan talk once read). The practice-review verdict, via 12's merged list, is one input under test, not the yardstick. For every element: delete it, turn it into code or structure, or keep it, each with evidence of what it saved against what it cost. Burden of proof is on keeping: an element with no recorded outcome in its favour is deleted, or kept only as a timed trial with an end date.

- Inputs: 12's merged list; `assets/harness-inventory.md`; `assets/peer-inputs-07.md` (the Lauren Tan talk, findings 1-4, the six causes); Retro 01-06 and `m03-lessons.md`; `Handoff/process-review-2026-12-08-ai-gamedev-reddit.md`.
- First step: verify the inventory. Read each hook's logic and record its fires and denies from transcripts (see the cost step below). Add anything the inventory misses, including the author's prompt habits.
- Enforcement order from the talk (relayed, not read; a claim under test): code and API design, then lint, types and tests, then verification, then prose last.
- This ticket blocks every ticket that adds rules, hooks, gates or skills.
- A different fresh clean session audits the answer before the ticket closes.

**Runs in the clean review environment** (map Notes: the brief, the six causes and the Delete-column check).

**Added 2026-12-08 (author, from ticket 01's critique):**
- Part of the first step: measure what the harness costs. From transcripts, count each hook's fires, denies and false denies, and the stalls a rule caused. An element with no counted effect has no evidence for keeping.
- Set a usage budget for unattended work (usage limits paused form 6 for 4 days; the reddit review proposes a budget). Moved here from the map's fog.

- 2026-12-08 (from 13's closing): The 60 KB image hook (F29) must not cap the author's or reviewer's review sheets; the hook itself is judged here. The size of the try budget behind the stall rule is left to 02 or 05 (verdict R4).

- 2026-12-08 (from `assets/review-proposal.md`, a harness-made proposal under test): delete clean-environment audits for routine work, reviews of reviews, the memory note `independent-review-for-validation` and ORCHESTRATION's haiku visual verdicts. Judge each here.
- 2026-12-08 (from 12's closing): the merged list is `C:\clean-review-ab\out\ab.md` §Layer 4 "Merged list" (27 items; global edits in `global-change-list.md` beside it). It was not audited: recheck any claim against `C:\clean-review-ab\material\` before a decision rests on it. Candidate lesson for `m03-lessons.md`: "A run names its judge, cap and usage budget before it starts; a counter enforces the cap" (failures 1, 4, 33; worked 10), the finding both arms reached.
- 2026-12-09: **brief written.** `C:\clean-review-05\START-05.md`, in its own folder. Material: today's live global, project and plugin harness (incl. `C:\clean-audit`, which the prompt hook starts), all renamed so nothing auto-loads; static copies of the PGen, ExploreAndDefend and both ticket-14 arm transcripts (~940 MB) for the cost count; 12's raw evidence; Retro 01-06, lessons, and the reddit and spec-driven reviews. The brief has the session draft blind first. Held in `held-until-step-4/` until it compares: 12's output, the review proposal, the A arm, tickets 02, 08, 10, 12, 13 and their assets, and this map's own 23 sessions' transcripts. A fresh reviewer (opus) checked the brief line by line against this ticket and the map's Notes (10's cheaper rule). It found 7 faults: live-linked transcripts that held this map's reasoning; `clean-audit` and plugin hooks not copied; a blind draft that wasn't blind; the cheaper rule both "decided" and "to judge"; the try budget's 04 condition dropped; the decided-(10) list incomplete. It also found 6 gaps: standing rulings, 02's differences table, expiry dates for kept rules, the 07 row, a settings file, and "no counted effect". All were fixed; the fixes were not rechecked. Side note for the cost count: the `agent-build-brief` hook denied that reviewer's first spawn (a read-only review with no `Owns:` line).
  - **Start** (a plain terminal): `$env:CLAUDE_CONFIG_DIR='C:\claude-clean'; cd C:\clean-review-05; claude`, then `Read C:\clean-review-05\START-05.md and follow it.` Steps 1-4 run without you; step 5 is a grilling, one question at a time.
  - **Then one review**, in a different (new or `/clear`ed) clean session in the same folder: `Review C:\clean-review-05\out\05-verdict.md against C:\clean-review-05\START-05.md. Try to disprove each verdict, each cost count and both budgets from the evidence they cite: rerun out\05-cost\ scripts, check claims against material\, and check the answer against material\map\assets\peer-inputs-07.md section 3. Write out\05-review.md: a 10-line summary, then pass, or fail with correctness faults listed. Don't edit other files.` A second audit runs only if it lists a correctness fault.
- 2026-12-09: **drift check before launch.** Author: "check that this harness hasn't influenced the brief so that it might drift from my intent and context". Then: "The fix is to check the brief's questions against your own words first, and against the ticket second." The reviewer above checked the brief against the ticket only, and the ticket was written inside the harness. A clean check is set up in `C:\clean-review-05-briefcheck\` (`START-check.md`), and **05 doesn't launch until it's done and its fixes are applied**. Its material: the brief; the author's 202 typed prompts since 2026-12-08, verbatim (`author-prompts.md`, from both history files); the ticket and map; and the harness rule files, so each brief line can be traced to the author, the ticket, a harness rule or the brief writer.
  - **Start** (a plain terminal): `$env:CLAUDE_CONFIG_DIR='C:\claude-clean'; cd C:\clean-review-05-briefcheck; claude`, then `Read START-check.md and follow it.`
  - A repo session applies `out\check.md`'s fixes to `START-05.md` after the author reads it.
  - **Result (2026-12-09):** `C:\clean-review-05-briefcheck\out\check.md`. The brief carried the ticket almost line for line, but against the author's words it **tilted toward deleting and toward obeying harness rules while judging them**. It traced 42 brief lines and flagged 13 as drift. 2 of those come straight from harness rules: the step budget (global CLAUDE.md l.31) and "ask only what the author would notice" (l.8, re-injected by the prompt hook). 2 more harness-sourced lines were rated low drift: the question format and the writing style. It found 11 missing asks, chief among them 02:45's "identify conflicts/failures … propose resolutions" and "what currently working processes/rules should become new Hooks and Skills". It also found 6 places where the ticket disagrees with the author's words. Among them: the clean audit after every ticket (against 09:14, 09:17, 09:29); "the cheaper rule applied to 12 only" (wrong: also 02 and 03); and delete-first framing (against 02:03, 02:25, 03:09). Its one doubt, that the yardstick quote isn't in the history, was timing: the quote reached `history.jsonl` after extraction.
  - **Applied to `START-05.md` the same day**, using the check's wording where it gave one:
    - "be fair both ways" replaces "burden on keeping";
    - a prompt-cited prose rule counts as an effect;
    - true denies (saves) are counted;
    - "none" is valid for both budgets;
    - a conflicts list and a "what to add" list;
    - a global-scope line;
    - the audit record shown as split, with both sides quoted;
    - the author-source test for rulings (10:01);
    - Decided (10) split into the author's words (Seed 42) and "decided by accepting a recommendation" (reopenable);
    - step 5 asks about every split group, opens with the 02:45 asks, and states exactly what is being chosen (21:58);
    - removed: the scan-budget line and the clean review after the work (the author decides that after reading the verdict).

    The author's 214 typed prompts since 2026-12-08 were added as `material/sources/author-prompts-2026-12-08.md`. Every new quote was checked verbatim against that file. The ticket's own lines (T l.9 burden of proof, T l.15 clean audit) are unchanged here; the brief says the author's words win where they disagree.
- 2026-12-09: **steps 1-4 done** in the clean session (`C:\clean-review-05\out\`: `05-inventory.md`, `05-tan-talk.md`, `05-draft.md`, `05-compare.md`; scripts in `05-cost\`). Step 5, the grilling, is next.
  - A repo session checked only that the files have the parts the brief asks for; it did not judge the verdicts. All present at this stage: the cost table with true and false denies, prose citation counts, conflicts with resolutions, "what to add", both budgets, and the draft-before-compare order. The lighter-or-heavier summary line and the author-source column are due in `05-verdict.md`.
  - Headline facts from `05-inventory.md` (the clean session's counts, not rechecked):
    - 321 hook denies; 278 false, 43 form-filling, 0 verifiable saves;
    - the image guard alone made 231 denies, 163 of them inside reviewers, because its state is shared with the parent;
    - GitNexus made 519 injections (about 25 min) and was never called in PGen;
    - `clean-audit` never fired.
  - The Tan talk is now read (`05-tan-talk.md`): the order holds as "where to spend time", not as a sequence, and hooks aren't one of her layers.
  - **For tickets 10 and 12:** `history-dev.jsonl` (12's prompt evidence) has **no PGen prompts from 11-22 09:47 to 12-07 23:03**, when most rulings were made. 12's prompt counts miss that span; the clean session filled it from transcripts.
- 2026-12-09 (from 02's closing): try budget proposed at **3 gated tries per method**, runs counted alongside; the stall stays at 2 tries with no visible change. Its evidence was produced under the 3-try rule it supports, and the author wasn't asked. Revisit if 04 changes what a try is ([02-objective.md](../assets/02-objective.md), "Try budget").
- 2026-12-09: **step 5 done; verdict final.** `C:\clean-review-05\out\05-verdict.md`, with the author's answers word for word in `05-answers.md` (Q1-Q8). The author confirmed the full table ("all good").
  - **A much lighter harness.** Of 114 rows: 42 Delete, 29 Code or structure, 26 Keep, 11 Timed trial, 6 Decided (10).
  - **Hooks:** 331 denies (321 from project transcripts, 10 from map sessions). 288 were false, 43 were form-filling, and 0 were verifiable saves. 9 hooks are deleted: the image hook, GitNexus, the prompt hook, `clean-audit` and others. Kept: a narrowed git guard and the asset guard. The asset snapshot goes on trial.
  - **Ponytail** (Q4): off by default, on only for code builds. The go-ahead page asks whether to switch it off.
  - **Tracking** (Q6, Q8): wayfinder tickets become Kanban cards, the map is their parent card, and a protected JSON per map holds decisions and acceptance criteria. Handoff docs and standing-rulings blocks are deleted.
  - **Budgets** (Q2, Q3): no usage budget, since no multi-form runs go without the author. The try budget has no fixed number: the plan proposes it per build, the go-ahead sets it, and the run script counts it. This replaces 02's proposed 3 tries.
  - **Who judges:** each card carries `judge:`. A `judge: author` card waits for the author. A `judge: check` card passes on tests plus a fresh reviewer, never the builder.
  - **End dates** (Q7): trials end at each milestone close, keeps are reviewed there, and the backstop is 2027-03-09.
  - **Open, for 07 and 08** (Q1): briefs, plans and reviews written inside the harness can still drift from the author's intent.
  - **Not checked:** Ponytail's `PONYTAIL_DEFAULT_MODE=off` was read in its code but not tested. PGen's local off switch is unconfirmed, because Ponytail was still loading on 12-08 22:07.
  - **Brief deviation:** one script read the time range (not the content) of the held-back transcripts before step 4. This is logged in the verdict's "Not done" list.
  - A repo session checked only that the parts exist and that the deny totals agree. It did not judge the verdicts. Summary line 11 reads "on by default" for Ponytail, meaning within code builds; row G51 is the exact wording.
  - **Closing:** the clean review (prompt above) is the author's call, as the brief says. Until the author decides, 05 stays open.
- 2026-12-09 (author: "there were ideas in the reddit post specifically that I wanted to implement … did not seem to be adjudicated"): **gap found, not yet fixed.** The verdict judges harness elements against the reddit review but never goes through the post's own ideas. 08 only places "rules 05 keeps", so ideas without a 05 row reach no later ticket.
  - Adjudicated: claimed pass → author verifies (`judge: author`); usage budget (not needed); rule-adding hook (warn-only trial); status file (folded into board + map JSON).
  - Narrowed: the author's 03:09 ask ("I want to be called out on that when I do make general ambigous prompts"; the post's five-part prompt as the example) became a prose play-back trial (G6+G8) plus a hook trial that only catches uncapped loop words. Prompting vs forcing the author to restructure a prompt was never asked.
  - Not adjudicated: three options on one sheet; delegation levels with the level claimed logged; noise floor; read-when table; one job per session; numbered feedback reported item by item; "find other examples like that" (03:09; 05 has a five-row prompt-habits table, not checked against the post).
- 2026-12-09: **narrow review, run inside the harness** (author away from the computer: "Can it be reviewed in this harness?"). It checks only what could flip a decision: whether the counts reproduce (321/331; 288/43/0), and whether any deny of the 9 deleted hooks was a real save. It does not check the full verdict. A fresh opus subagent from the repo session does the review, rerunning copies of the scripts in `out\05-review-rerun\` and writing `out\05-review.md`. Known limit: the reviewer runs in the harness it is checking. Its bias would lean toward finding saves, which is the safe direction for this check.
- 2026-12-09: **review PASS; ticket closed.** `C:\clean-review-05\out\05-review.md`. The totals reproduce exactly (321 / 331; reruns byte-identical). An independent count agrees. None of the 28 denies read in context was a real save: the image hook, `Owns:`, model-required and parallel guard were sampled, and the other 5 deleted hooks never denied.
  - **Correction for 08** (`05-verdict.md` left as written): the false / form-filling split is **290 / 41**, not 288 / 43. Two script bugs:
    - `deny_detail.py` picks the wrong spawn when the subagent type is empty;
    - `hand-labels.csv` has a duplicate key at `2026-11-20T05:31:41,parallel-guard`.
    G42 becomes 59 false, and G44 becomes 13 false / 7 form-filling. No verdict outcome changes.
  - Not checked: about 300 denies were not read in context; the image-hook labelling rule is loose (it moves denies between false and form-filling only); whether another session held the Unity Editor at parallel-guard denies; and "ask" prompts, which leave no error.
