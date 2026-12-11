# Reddit post and talk: ideas for the new harness

Type: analysis
Status: closed (2026-12-10, on the author's call after a narrow audit fail; 08 applies the 4 fixes)
Blocked by: 05's verdict (final 2026-12-09; taken as the new advised harness)
Feeds: 08 (the recommendation round); 06 for any check or test

## Question

The author (2026-12-09): "I want to go through both the reddit post and the all code is slop video to pick out ideas and recommendations based on the new advised harness - those recommednations can be validated and verified against the other recommendations and proposed in the recommendation round"

Why: 05 judged the existing harness *against* these sources but never went through their own ideas (gap note on 05, 2026-12-09). Among the unsettled ideas the author named: being "either forc[ed] or prompt[ed] … to enhance my own words/prompts when required, as per their examples" (post §6, "How I prompt"; the author's 12-08 03:09 ask).

- Both sources were asked for as **global** recommendations (12-08 02:48, 03:09). Ideas are written in global form first.
- Output: every idea, fitted against 05's verdict (already there / fits / conflicts / doesn't fit) and checked against the ledger, 12's merged list and 05's "What to add" (duplicate / conflict / new), each with a proposed verdict and carrier. Plus the questions for the author in 08. No grilling here: the author decides in 08.
- An analysis ticket, so there is no Delete-column table (ledger D4). Reject is a valid proposal.

**Runs in the clean review environment**, in its own folder: `C:\clean-review-17\` (`START-17.md`).
- Material: the post and both comment files (from 12's folder); the talk transcript (fetched 2026-12-09 from The-Focus-AI/ai-engineer-code-2026-nov); 05's verdict and answers; the ledger; 12's `ab.md`; the author's prompts since 12-08; `material/author-words-17.md`, the yardstick (12-08 02:48, 02:55, 02:56, 03:09, 05:15 extracted verbatim by script, plus the three messages of 12-09).
- Held until step 5, so the session reads the sources first: the reddit review, 05's talk notes, and `peer-inputs-07.md`.
- A quote-check script is part of the work (step 6).

- **Start** (a plain terminal): `$env:CLAUDE_CONFIG_DIR='C:\claude-clean'; cd C:\clean-review-17; claude`, then `Read START-17.md and follow it.`
- 2026-12-09: **brief written and checked.** A fresh opus subagent checked it against the author's words first, then this ticket (ledger D1, D2). Verdict: launch after fixes. It listed 7 drift lines, 4 missing asks and 5 practical faults. All fixed in `START-17.md` the same day; the fixes were not rechecked.
  - **The author's part** (asked, 2026-12-09): "Questions at the end". Steps 1-6 run without the author, and step 7 grills the author one question at a time, starting with "prompted or forced". The answers go into `out\17-answers.md` and the table.
  - **Scope:** each idea is tagged global / project / both, with a line for each scope. Neither leads, because the 12-09 ask fits the ideas to a mostly-PGen harness while the 12-08 asks were global.
  - **Named ideas:** the 05:15 claimed-pass ask is checked against `judge: author`. Ideas take the form the 03:09 ask asked for: rule, skill, hook, or code/test.
  - **Conflicts with 05** say whether the source brings new evidence against the 05 answer, so the brief doesn't assume the harness is right (03:09).
  - **Leak warning:** 05-verdict §6 and §8, ledger P3 and P8, and `12-ab.md` carry harness-made readings of the sources. They are flagged as claims under test.
  - **Evidence added:** `author-prompts-all-projects-to-12-08.jsonl` (777 prompts across 6 projects, for "this and previous projects"). Its gap (no PGen prompts 11-22 to 12-07) is stated.
  - **Limits stated:** 12-09 quotes can't be checked against a prompt file; the comments summary is second-hand; there are no slides.
  - **Dropped:** "only forks the author would see" (a harness rule, flagged the same way in 05's brief check) and the "needs a shipping game" example.
- **Then one review** (ledger D2), in a different (new or `/clear`ed) clean session in the same folder: `Review C:\clean-review-17\out\17-ideas.md against C:\clean-review-17\START-17.md and material\author-words-17.md. Try to disprove each fit and each duplicate/conflict call from the material it cites; rerun out\17-check\; read the post and transcript for ideas the table missed. Write out\17-review.md: a 10-line summary, then pass, or fail with correctness faults listed. Don't edit other files.` A second audit runs only if it lists a correctness fault.

## Result (run 2026-12-09, not yet reviewed)

Outputs in `C:\clean-review-17\out\`: `17-ideas.md` (table), `17-answers.md` (step 7, verbatim), `17-check\` (quote check: 189 found, 0 not found; 6 second-hand). The session changed nothing in the harness.

- **171 ideas:** 130 adopt (53 already in place), 32 adapt, 5 reject (R8, R90, R94, T11, T16). 8 conflict with 05.
- **Author's answers:** Q1 "Forced for new tasks (Recommended)"; Q2 "Visible: you; rest: check"; Q3 "Lightest that holds (Recommended)"; Q1 vs Q3 "Q1 wins: widen Q3"; Q4 "Yes, keep auto memory"; Q5 "Global, full version (Recommended)"; Q6 "Ask before any push (Recommended)".
- **Reopens 05 (08 applies):** G6+G8 and 05§3's call-out hook (Q1); §6 layer 4 and ledger P8 (Q3, hooks also for the author's own habits); 05§3's rule-write note, now a block on CLAUDE.md/AGENTS.md writes (Q4).
- **Step 5 caught:** ledger P8's "hooks only for never-do-X" isn't in the reddit sources (the reviewer's own inference); the earlier review marked the five-part prompt "have" from harness text (0 "don't touch" lines in 777 prompts).
- **Limits:** one day of recent prompts; no PGen prompts 11-22 to 12-07; talk read from a machine transcript; Q4's best-practice check came from search summaries.
- **Next:** the one review (prompt above), then 17 closes and feeds 08.

## Review (2026-12-09): FAIL

`C:\clean-review-17\out\17-review.md`. The quote check reproduces (189 found, 0 not found), and hand checks of sections, timestamps and about 25 prompt dates hold. It found 8 correctness faults and 5 missed ideas. None changes an answer the author gave, and step 7's answers stay.

| # | Fault | Rows |
|---|---|---|
| 1 | "Both" rows judged for PGen only: about 125 of 139 have no separate global and project line; "about 71 already there" is overstated for global | R39, R50, R63, R83, R45, R118, R86 and the rest |
| 2 | Conflict calls don't quote the author's answer behind 05; two are source-vs-source, not with 05 | R9, T7; R27, R37, R49, C1, C2, T11 |
| 3 | Missed conflict with Q4's rule-write block | R46 |
| 4 | "Live case" misread: the re-pin was by design and stated | R68, step 5 point 3 |
| 5 | "done means" count wrong: the author typed it 0 times | R51 |
| 6 | Wrong cross-references | R18, R59, C1 |
| 7 | Seed 42 trap was a prose ruling, not a code default | R22 |
| 8 | Leaves out that per-feature streams may already exist | R71 |

Missed ideas: the post's lore and voices file (§4), comment-swallowed data fields and an all-or-none multi-file edit tool (§11), the talk's revert rate as a trust measure (00:14:22), and verification as an intent check (00:02:55).

## Round 2

- 2026-12-09: **fix brief written**, `C:\clean-review-17\FIX-17.md`, on the 06 round-2 pattern. It freezes round 1 (`17-ideas-r1.md`, `17-check/`), fixes the plain errors, gives every "both" row a G and a P line (a G line may rest only on a global part), re-lays the conflicts under START's rule, adds the 5 rows, and adds a cross-reference listing and a row counter to the checker. It asks the author only about a new conflict with evidence that step 7 didn't settle (expected none). Not checked by a subagent: it follows the review's fault list.
- **Start** (a plain terminal, new or `/clear`ed clean session): `$env:CLAUDE_CONFIG_DIR='C:\claude-clean'; cd C:\clean-review-17; claude`, then `Read FIX-17.md and follow it.`
- **Then the second audit**, in another new clean session (prompt at the end of `FIX-17.md`); it samples 20 "both" rows off the review's list. 17 closes when it passes.

## Second audit (2026-12-10): FAIL, narrowly

`C:\clean-review-17\out\17-audit.md`. The auditor changed no other file. Round 2's fix log: `out\17-fix-log.md`; no `17-answers-r2.md` (no question met step 4's bar, and the audit agrees).

- **Holds:** all 8 review faults and the 5 missed ideas are fixed. The auditor could not disprove any fix from the material it cites. The checker change is sound: it caught 4 of 4 planted faults, and both checkers reproduce the fix log's counts (r2: 196 found, 0 not found, 188 right place, 0 wrong; 111 cross-references, 0 missing; 176 rows, 0 problems).
- **Fails on the sample:** 37 "both" rows outside the review's list were read; 4 still have round 1's scope fault.

| Row | Fault | Fix the audit gives |
|---|---|---|
| R109, T20 | G line "already there" rests on 05 Q2 "a", a PGen-only answer (forms, run script's try counter) | G: "fits, no global home"; global form: an unattended run gets a cap held outside the agent (`--max-turns`, `--max-budget-usd`), set before it starts |
| R5, R53 | G line "already there" while naming its own global gap (nothing measures performance; worst frames have no home) | G: "partly there"; global form: log run or frame time from the first build (R5); worst frames before and after, for games (R53) |
| Table note (l.40) | Lists "Q2 usage" as a global answer: the root of the R109/T20 fault | Remove it |

- Then rerun `count_rows.py` and update the summary: global "already there" falls from 42 to 38.
- **Nits, not faults:** T11 says "a web app" (transcript: "an electron app", 00:14:22); T23 quotes "reverted", the builder's reading of "diverted"; the fix log lists P-line label changes (R5, R106, T3, T14, A10) only by script; A7's G line says "already there" but proposes a new go-ahead line.
- None of this changes an answer the author gave.

## Closed (2026-12-10)

The author's call: "Close; 08 fixes them". No round 3. The table stays as round 2 left it.

**Carry-forward to 08** (apply before reading the table's counts):
- R109 and T20: G becomes "fits, no global home", with the audit's global form (a cap held outside the agent, set before an unattended run starts).
- R5 and R53: G becomes "partly there", with the audit's global forms (run or frame time from the first build; worst frames before and after, for games).
- The table's global-parts note (l.40) wrongly lists "Q2 usage"; 05 Q2 is PGen-only, apart from the briefing line "caps live outside the agent".
- Global "already there" is 38, not the summary's 42.
- The other "both" rows' G lines were sampled (33 of 37 held), not checked one by one.
