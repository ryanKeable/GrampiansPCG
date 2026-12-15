# Check of `C:\clean-review-08\START-08.md` (2026-12-10)

Checked by a fresh subagent that did not write the brief, in ledger D1's order: the author's words first, then the ticket and map Notes, then whether the steps are practical, then ledger rows D9, D11 and D12-D17.

## Summary

**Verdict: launch after fixes.** The brief's shape is sound. Every quote in it appears in its source: a script checked 27 quoted strings against `material/` and found all 27. The paths it names exist, and the routing mostly matches the files. But it has four kinds of fault:
- **It leans toward fewer pieces.** The heading "Lighter is the default" contradicts the brief's own next lines. The "record decides" rule shuts out new pieces, which have no record. Ticket 14 is cited without 05's "one judgement on one Seed" caveat. P11 is stated as already answered.
- **It frames two author asks wrongly.** The 02:55 ask comes from a different session, the one reviewing the Tan talk. And its two lines asking the session to examine the author's habits and shortfalls were dropped.
- **It applies three ledger rows "as written" that disagree with the author's answers.** D7 still says to reword two rulings the author deleted (05 Q8). D11's first sentence contradicts 06 r2 Q2. D9 predates r2 Q3 and Q4. It also asks the session to judge P6 and P4, which the author already confirmed in 05.
- **Some steps can't run as written.** Step 3 judges P9 before the held report may be opened. Step 9 writes outside `out/`. The 05 row count leaves out 7 §3 rows, and none of those rows has an ID for the coverage script. The session is too big for one pass: split Part B (skill adoption) into its own session.

**Fault count by tag (24 in all):** leak 5, drift 2, misquote 2, missing ask 4, ticket vs author 6, practical 5.

**The author's asks as one question (my restatement):** which rules, skills and hooks would drive the project forward, generic first and then PGen? That covers which of today's working processes and the talk's take-aways should become hooks or skills, so they hold when the author forgets to ask. It also covers what to do with each proposal in the 12-08 skill-adoption report.

## Faults

Line numbers are lines of `START-08.md`.

1. **leak** (l.25, heading). "**Lighter is the default**, and the case for each piece is evidence." The same paragraph ends "So neither adding nor removing is the default." A bold heading carries more weight than the line under it, and the author warned against exactly this lean. 02:03: "Often when I propose to look into new development method/direction or skill you will tell me that in fact it will not be necessary". The same warning appears in prompts the selection left out. 02:25: "you are making these recommendations on assumptions, there are many valuable insights that may be ignored". 03:04: "Again, you are assuming the methods we are already doing are correct". **Fix:** retitle it "Neither lighter nor heavier is the default".

2. **drift** (l.25, "Each piece stays or goes on what it caught or cost on record"). A new piece (a new hook, skill or script) has no record, so this rule quietly sets a default of fewer pieces. D12 and 17 Q3 handle new pieces another way: "each new check starts as a trial to milestone close". **Fix:** add "A new piece with no record enters as a D12 trial. No record is not a case against it. An existing piece stays or goes on its record."

3. **leak** (l.25, "The clean arm then beat the harness arm in a blind test (ticket 14)"). This is stated as plain fact. 05 qualified it. `05-answers.md` Q8 says "Noted that 14 is one judgement on one Seed, and this deletion does not rest on it". `05-verdict.md` says "No verdict here rests on it alone". The author also said the blind pick's instruction was unclear. 12-08 21:58: "the sessions did not specifically ask me to guess which one was best, it just told me to choose, leaving what the choice was ambiguoyus". **Fix:** add 05's caveat. Keep the author's 05:44 quote as the author's own reading.

4. **misquote (context)** (l.18-21, "And ten minutes later (02:55)"). This makes 02:55 read as a follow-up to the 02:45 asks list. The two prompts come from different sessions: 02:45 is from `dcdeff46`, and 02:55 is from `0729e8f7`. That session's previous prompt is 02:48: "review this youtube video https://www.youtube.com/watch?v=O_zcc6Xl12g as a global recommendation, not specific to this project or any project". So "these take aways" are the talk's take-aways, and they were framed as global. **Fix:** say that 02:55 follows the 02:48 video review. Add 02:48 to `author-words-08.md` with the extraction script.

5. **missing ask** (l.18-23 and l.39). The 02:55 quote stops after its second paragraph. It drops "Examine how I currently work based on this and previous projects and identify my shortfalls where this would work best" and "Grill me as required". Line 39 then sets the task as "gives each surviving piece its carrier". That covers only rows already routed (05, 06, 17, the ledger). The 02:45 ask, "identify and propose what currently working processes/rules should become new Hooks and Skills", asks for proposals, and no step searches for a working process or an author habit those lists missed. **Fix:** quote 02:55 in full. In step 3, add a short pass: list any working process or author habit not already routed, with its carrier. Sources: 05's prompt-habits table, 17's A1-A15 and the prompt file. If none are found, say so.

6. **misquote (truncation)** (l.31, "One goal, in the author's words (12-09 05:37)"). The quote drops the sentence the author put first: "I still want agents to be able to move the cards through the board when permission is granted." That sentence bears directly on two carriers here: the `verified` hook trial and agents moving cards when a go-ahead lists them (05 Q6). Calling the second half "One goal" also raises it above the 02:45 asks. **Fix:** quote both sentences, and call it "the author's rule for the board (05 Q6, D14)".

7. **leak** (l.33, "Ticket 06 answered the reviewer half"). Ledger P11 is "Proposed (06's answer to 05's open question; not a sign-off question)". The ledger header says a Proposed row is "a claim under test… deleting it is a valid answer". Step 3 (l.74) says "Judge … P11", but l.33 treats P11 as settled and asks only for its carriers. **Fix:** "06 proposed an answer to the reviewer half (ledger P11, a claim under test). Judge it in step 4, and design its carriers if it holds."

8. **drift** (l.82, Skills table: "Say whether it can run as a script instead: 00:42 asks 'Are they deterministic then? Or subject to change?'"). In context, 00:42 item 1 was about the terrain measures, and it ends "Would we benefit future sessions by having the skills written alongside the code?". The author was asking whether to add skills next to the code. The brief turns the quote into a test for replacing skills with scripts. **Fix:** quote the whole item and ask both ways: could a script do it instead, and would a skill next to a script help future sessions?

9. **missing ask** (step 4, l.87). This step designs what stops a brief drifting, but it never names the author's limits on that design. 09:17: "we do not want to be spawning clean projects to audit reviews/milestones/anything surely?" (ledger D3). 09:29: "I'd happily run the fix again if the brief is verified to contain all items without drifting or dropping any. that should be enough without the seperate audit" (ledger D2). The step also holds up this brief's own route as the model ("This brief was itself built that way"). That route uses a separate clean folder and a separate check session, which is what 09:17 doesn't want for routine work. **Fix:** add to step 4: the carrier runs inside the project as a fresh-context subagent (D3). It checks once before launch that the brief holds "all items without drifting or dropping any" (09:29). No separate audit follows (D2).

10. **ticket vs author** (l.95, "Apply ledger D5, D6 and D7 as written"). D7 says to "reword the 11-30 and 11-23 rulings". That came from ticket 10's note ("Reword … don't just copy them"). The author then deleted that row. 05 Q8: "yes, confirm all with row 4 deleted", with 05:44 calling it "extra scaffolding". `05-verdict.md` marks both rulings **Delete**. **Fix:** "Apply D7 as 05 Q8 amended it: both rulings are deleted, not reworded." Better still, correct the ledger copy before launch.

11. **ticket vs author** (l.74 and l.95, "Judge P1, P4, P6…" and "judge P6 and P7"). P6 (rewrite or delete `Plan.md` l.38) was confirmed by the author in 05 Q8, row 5 ("rewrite `Plan.md` l.38"). `05-verdict.md` P42 records it as "Decided (10): Rewrite to the current route". P4 was settled by 05 §5 ("agree with change") in the table the author confirmed ("all good"). **Fix:** carry P6 as decided (rewrite; carrier only). Confirm P4 the way P2, P3 and P5 are confirmed.

12. **ticket vs author** (D11, applied "as written" at l.74). D11 still opens "Lints check how code is written and are set once for any project". Its own status note says "**First sentence replaced** (06 review fault 5…: 'set once for any project' was the session's reply, not the author's ruling)". The author's answer was 06 r2 Q2: "Global base + task lints". D11's "by 17's route" is the r2 session's gloss ("17 Q4 gives the route for adding a task lint"), not the author's option text: "the fix can become a new lint, added with the author's OK and recorded in the map JSON". **Fix:** before launch, rewrite D11's first sentence in the ledger copy to match r2 Q2. Also change l.74 to "applied as the answer each row cites records it; where they differ, the answer wins (a conflict)".

13. **ticket vs author** (D9, applied as written). D9 says "S13 size limits are a timed trial", which implies the other checks are permanent and that S13 blocks. Round 2 changed both. r2 Q4 ("Trial, blocking") made every new 06 Q1 check a trial, including format/lint, types and dead code (`06-standard.md` S11, S14, S15 all read "*Trial* (r2 Q4)"). r2 Q3 ("Flag it to you") made S13 and S6 flag only, never block. D9 also says nothing about r2 Q3. **Fix:** update D9 in the ledger copy: new checks are blocking trials (r2 Q4), and checks against a chosen number only flag (r2 Q3).

14. **ticket vs author** (D13). The option the author chose, 17 Q1 (a), includes its own exits: "you say 'go', edit it, or say 'as is'". All options also "skip short replies, answers to Claude's questions, and plain questions". D13 records neither. Applied "carrier only", it could produce a prompt hook with no way out. **Fix:** add the exits and the skip list to D13.

15. **ticket vs author** (D15). D15's design (a hook blocks the write, a queue, `rule-carrier` at session close) rests on the answer "Yes, keep auto memory". That answer replied to a two-part question: "simplified design … Should auto memory also be switched off?". The options are not recorded, so whether "Yes" accepted the blocking design is a reading. D15 also cites "check whether its better to apply it as a rule, skill, hook or script, then design it" as if it were a ruling. It is an instruction to the session. **Fix:** note the ambiguity in D15. If step 3 finds the design costly, let step 9 confirm the block.

16. **practical** (l.71, "about 71"). My count of rows whose "Goes to" contains 08, 09 or 10 is **78**: 71 in the §4 verdict tables plus 7 in §3 "What to add" (the board-JSON/`verified` hook, the go-ahead page, the claimed-pass sheet "07/08", the milestone-close card, the call-out hook, the rule-write note and try-this). The two prompt-habit rows come on top. The §3 rows and the habit rows have no IDs, and some §4 IDs are grouped ("G21-G22, G26, G28-G30", "M `name`"). Step 7's coverage-by-ID can't check them as written. **Fix:** say "78 rows (71 in §4, 7 in §3) plus 2 habit rows". Give the unnamed rows IDs (for example 05§3-1…7, HAB-1, HAB-2) and have the coverage script expand ranges.

17. **practical** (l.74, "Judge … P9"). P9 is the skill adoption decision, and its evidence is the held report, which "Don't open until step 5". Step 3 can't judge it honestly. **Fix:** move P9 to step 5, and leave its row in the step-3 table pointing there.

18. **practical** (l.114, "Record each answer verbatim in `out/08-answers.md` and update the answer files"). The answer files are in `material/`, and l.3 says "Write only into `out/`". **Fix:** "and update `out/08-carriers.md` and `out/08-harness.md`".

19. **practical** (l.87, "This brief was itself built that way … say whether that held, with what you saw"). The session doesn't have this check or the fix log, so it can only guess whether the check held. **Fix:** copy this report and the fix list into `material/map/` before launch, or drop the clause.

20. **practical** (session size). One session must:
    - read about 2,900 lines of inputs plus the harness copies;
    - do two rounds of web research (step 2, and three GitHub repos in step 5);
    - build a table over about 78 + 2 + 5 + 176 + 28 inputs, with three detail tables;
    - do the step 4 design, Part B, and Part C covering every line of the two CLAUDE.md files, 19 memory notes and the VALIDATION rulings;
    - write two proposed files, three check scripts, the six-cause check and a grilling.

    05 (114 rows) and 17 (176 ideas) were each a full session on their own. Part B depends on Part A only through P9 and its skill row, and it has its own web reading, its own hold and its own freeze rule. **Fix:** run Part B (step 5) as a separate clean session first, writing `out/08-skills.md`. The main session then reads its verdicts for step 9. If one session is kept, at least make step 3 group 17's 61 "already there" P-lines into one row per pointer from the start.

21. **missing ask** (the yardstick file). Some prompts in `sources/` bear on this ticket but are not in `author-words-08.md`:
    - 02:25, 03:04 and 02:48 (see faults 1 and 4);
    - 09:58, "how do the global proposals get put into affect then?": no step says how each proposed global piece takes effect or when its trial starts, and l.126 says only "nothing was installed";
    - 21:58 (quoted in fault 3): step 9's questions should each say exactly what is being chosen;
    - 00:13, "This will allow us to trim stale data while keeping the failed ideas/tasks as memory": this bears on the memory carrier.

    **Fix:** add these prompts with the extraction script. Step 9: each question names what is chosen. Answer: one line per global piece on how it gets installed.

22. **missing ask** (l.68, 17's carry-forward). The brief carries the four relabels but not two other parts of 17's "Closed" section. It drops the audit's global forms for those rows: "a cap held outside the agent, set before an unattended run starts" for R109/T20, and "run or frame time from the first build; worst frames before and after, for games" for R5/R53. It also drops the caveat "The other 'both' rows' G lines were sampled (33 of 37 held), not checked one by one". **Fix:** add both, pointing to `map/17-reddit-and-talk-ideas.md` l.91-95.

23. **leak** (l.29, "the author chose 'Lightest that holds'"). As offered, the option read "Lightest that holds (Recommended)". D12, D13, D16 and D17 were all picks of an option the session had marked recommended. This doesn't reopen them, since they are the author's rulings. But the brief hides the label while step 9 bans such labels. **Fix:** quote the labels whole, "(Recommended)" included.

24. **leak** (l.90, "'defer to the engine effort' is a valid outcome, with its reason"). Of the four verdicts, this is the only one singled out. Under 02:03 it points toward the "not necessary" answer the author distrusts, and 00:29 asked to "extract the relevant elements out to construct a new skill". **Fix:** name all outcomes equally. Require a defer verdict to say what would have to be true to adopt, and answer 00:42 items 2 and 3 whatever the verdict.

## Ledger rows D9, D11, D12-D17 against the answers

| Row | Matches its source? | Note |
|---|---|---|
| D9 | **No (stale)** | Fault 13: r2 Q3 (S13 and S6 only flag) and r2 Q4 (all new checks are blocking trials) are missing |
| D11 | **No** | Fault 12: the first sentence contradicts r2 Q2 and its own "replaced" note. "By 17's route" is a session gloss. r2 Q3's "flags, never blocks" for S6 is absent |
| D12 | Yes | Matches 17 Q3 and Q1 vs Q3, including the habit clause and the trial |
| D13 | Partly | Fault 14: the "go" / edit / "as is" exits and the skip list are dropped |
| D14 | Yes | Matches 17 Q2's "Recorded as" |
| D15 | Yes, with a soft spot | Fault 15: rests on "Yes, keep auto memory" answering a two-part question whose options are not recorded |
| D16 | Yes | Matches 17 Q5 |
| D17 | Yes | Matches 17 Q6 |

## Ticket vs author, listed

- Ticket 10's note and ledger D7 say to reword the two rulings. The author deleted them (05 Q8). The brief follows the ticket. Fault 10.
- Ledger P6 is listed as Proposed, but the author confirmed the rewrite (05 Q8 row 5). Fault 11.
- Ledger D9 and D11 vs 06 r2. Faults 12 and 13.
- Ticket l.9 asks about "each rule 05 keeps". The author asked to "identify and propose" new hooks and skills from working processes. Fault 5.
- Ticket 08 l.17 and ticket 10 say "Global rules go to the global review (tickets 11-12)". The author's 02:48, 03:09 and 02:56 ask for global first. The brief already follows the author here (tagging global / project / both), so no fault.

## Practical checks that passed

- Every path the brief names exists: `material/author-words-08.md`, all eight answer files, every `inputs/` file, `05-cost/` (scripts plus deny, injection and eligible-call counts), every `map/` file, `outcomes/Retro/m03-lessons.md`, the `2026-12-08` retro, `14-harness-arm-docs/`, the `harness/global|plugins|project` copies (`.claude` is renamed `dot-claude`) and `held-until-step-5/` with its draft skill and test files. `out/` exists and is empty.
- The prompt file has 304 entries. `17-ideas.md` has 176 idea rows (R125, C5, S6, T24, A15, H1), and its l.40 is the global-parts note with "Q2 usage".
- `m03-lessons.md` numbers worked 1-10 and failed 1-34. `peer-inputs-07.md` §3 holds the six causes. `05-review.md` gives 290 / 41.
- The hold on `held-until-step-5/` blocks nothing before step 5, apart from P9 (fault 17).
- 06's leftovers to 08 that the brief lists match `06-standard.md`: row 14 (the `verified` hook trial), row 24 (the claimed-pass sheet skill), row 43 (l.34's wording), l.276 (the reviewer-brief skill) and Q2 (the spec carriers).
- 05's rows routed to "07" (G13, P25, P27, `look-before`, `map-review`) were carried by 06 (rows 2, 5, 9, 15, 17), so reading 07 as 06 drops nothing.

## What I did not check

- The full text of the harness copies, `harness-inventory.md`, `13/02/04-answers.md`, `02-objective.md`, `04-plan.md`, `17-audit.md` (beyond the carry-forward), `05-brief-check.md` (only grepped) and the held report past its first 35 lines.
- The brief's claim that the harness copies are "Unchanged since 05 copied them" (`unverified`).
- Whether the clean environment has web access, and whether the three GitHub repos and the Gloaguen paper still resolve (`unverified`).
- Ledger rows D1-D8 and D10 against their sources. D7 was checked only on its "reword" clause.
- The content of prompts marked `[paste]` (not in the file).
- Whether `05-cost/` has a fire count for every hook that step 3's hook table needs (I saw deny, injection and eligible-call counts, but not a fire count per hook).
- The 78-row count was made by a parser over the `Goes to` column and could miss a row with an unusual table layout.
