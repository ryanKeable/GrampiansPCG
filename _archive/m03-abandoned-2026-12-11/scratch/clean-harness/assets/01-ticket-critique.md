# Job 2: status-quo bias in the wayfinder map's tickets 02-10

## Summary

- **The map plans a clean harness by auditing again. The one test the record recommends is out of scope.** The retro's advice was "test it instead of auditing it again" (Retro 06 §1): a plain session against the heavy harness on form 6. "More form 6 tries" and "Building anything" are both out of scope, and no ticket runs the test. That is the biggest gap.
- **The clean environment only covers 4 of 9 tickets (02, 05, 07, 09).** Tickets 08 (hooks and skills) and 10 (prose rules) touch the harness most directly, and they would run inside it (cause 3).
- **The bias guard is prose.** The same brief paragraph is pasted into four tickets, and cause 6 says prose didn't stop it last time. Make it structural: start in the clean config, and if a keep has no evidence, the item is deleted.
- **Ticket 05's yardstick is the practice-review verdict**, which the harness produced. It loaded Ponytail (verdict §7), and it proposes adding 4 hooks and 2 skills. Cause 1 swaps one inside yardstick for another.
- **The ticket order rests on a talk nobody read.** peer-inputs §1 relays it "as relayed, not read here". Its first layer, code and API design, has no ticket: "engine shape" is parked under Not yet specified.
- **Several questions keep the current rule and change only how it's carried.** Ticket 06 moves gate rules into structure without asking if they should exist. Ticket 08 sorts kept rules into hook, skill or prose. Ticket 10 assumes CLAUDE.md files, memory and rulings all survive.
- **Harness habits are written into the tickets as givens:** the `grilling` type everywhere, the `mattpocock-skills`, the "~10-line summary" and "names the visible feature" formats, "the gathered research stands", the standing rulings, and AFK work with no budget.
- **Measures are presumed to be the judge** (02, 04). The record says pictures and the author's eye decided. Measures failed as judges (lessons fails 4, 5, 8, 24, 25).
- **Changes to the map:** add 3 tickets (the clean-vs-harness test, who judges and when, measuring hook and rule cost); merge 08 into 05; make 07 and 09 conditional; and cut ticket 09's `terrain-measures`, because it encodes the current code.
- **The Destination carries bias.** It lists every harness category as something to keep ("structure, tests, linters, hooks, skills and prose rules"), and "every decision made and written down" favours more paper over a tested result.

Key: **A** = assumptions taken from the current harness (quoted). **S** = what the ticket keeps safe from review. **E** = proposed edit. Causes refer to `peer-inputs-07.md` §3.

---

## 02 Objective and measures

- A: "seeded heightfield generator" fixes the product type before the objective is asked. It may be the author's goal (Scope.md), but it should be confirmed, not assumed.
- A: "how is its output measured against the reference" makes measurement the frame. The record says the picture decided every pass (lessons, "worked" item 2) and measures failed as judges (fails 4, 5, 8, 24, 25).
- A: "`Schemas/landforms/`" is a clean input, but it holds `gate.json` and `elements.md`'s "approximate" rule, which the inventory lists as process. Old gates come back in as research.
- A: "the gathered research stands" (map Notes) gives research a pass. The verdict found the research phase came before any prototype and asked whether it mattered (verdict §4.4).
- S: who owns the exit test is never asked. The 11-30 hand-over of gates to Claude (lessons fail 28) stays unreviewed.
- S: "Draft blind, then compare" is good: it tests the old docs instead of starting from them. Keep it.
- E: Replace the Question's first line with: "What is the generator for, and who judges its output, how and when? Say whether numbers judge or only diagnose. Confirm with the author that 'seeded heightfield generator' is the right product, and name the cheapest prototype that would show a Seed can give C3-like form at all."
- E: In the inputs, replace "`Schemas/landforms/`" with "`Schemas/landforms/` as research only; `gate.json` and the 'approximate' rule are harness and go to the compare step."

## 03 Prior art: inverse procedural terrain

- A: "Check `Resources/Docs/Research/` first; the gathered research stands" anchors the search on what the harness already gathered.
- A: "opens with a ~10-line plain summary. Each finding names the visible feature it explains" are project CLAUDE.md format rules, written in as requirements (cause 1, mild).
- A: "AFK" is unattended work with no budget. Lessons item 10 (a 4-day pause) is the evidence against that.
- S: by asking only about *inverse procedural* methods, it shields the framing. Methods that skip the reverse-engineering question (use the DEM directly, example-based synthesis from C3 itself) are only partly covered by "example-based".
- S: not in the clean environment. Choosing what to research is where bias toward known routes (route C) gets in.
- E: Replace "Check `Resources/Docs/Research/` first; the gathered research stands" with "Search fresh first, then check `Resources/Docs/Research/` for overlap; say where existing research was wrong or incomplete."
- E: Add: "Include methods that make reverse engineering unnecessary, and any that would make route C obsolete. Budget: one session; stop and report at the limit."

## 04 Reverse engineering plan

- A: "Which features first" assumes the generator is built feature by feature, like the current one-landform-per-run route. The retro faults that route: forms "stamped" on existing layers, and the summit "looks dropped on" (Retro 06 §2).
- A: "how a fit is judged (using 02's measures)" locks judging to measures (see 02).
- S: the stamping habit stays safe. A whole-field model is never on the menu.
- S: "what would show the assumption is wrong" is good: it gives the assumption an exit. Keep it.
- E: Replace "Which features first" with "Whether to fit the whole field at once or feature by feature (the current route stamps forms on layers; say if that should continue), and in what order".
- E: Replace "(using 02's measures)" with "(using 02's answer on who judges and how)".
- E: Add: "Start with the cheapest experiment that could prove the assumption wrong, with a budget and a stop rule."

## 05 Delete-first harness review

- A: "Apply the global practice-review verdict" makes a harness-produced document the yardstick. It loaded Ponytail and a coordinator's addendum, and the author's output rules shaped it (verdict §7). It also adds 4 hooks and 2 skills (cause 1 and cause 4).
- A: "Enforcement order from the talk" comes from a source nobody read ("as relayed, not read here", peer-inputs §1) and from a withdrawn session.
- A: "`assets/harness-inventory.md`" is the list of things to review, and it was built from inside: "full logic is `unverified`". Anything missing from the inventory escapes review. The author's prompt habits are missing, for example (verdict §3-4).
- S: no default when evidence is missing. "Evidence of what it saved against what it cost" lets an item without evidence stay (cause 2).
- S: "Also blocked until … 02-verdict.md exists" is stale. The verdict exists (`material/harness/global/practice-review-verdict/02-verdict.md`).
- S: nobody checks 05's own output. The verdict's brief asked for an independent auditor; 05 has none.
- E: Replace the Question's first sentence with: "Judge this project's full harness against outcomes on record (Retro 01-06, `m03-lessons.md`) and the external sources (the r/aigamedev post, the Tan talk once read). The practice-review verdict is one input under test, not the yardstick."
- E: Add: "Burden of proof is on keeping. An element with no recorded outcome in its favour is deleted, or kept only as a timed trial with an end date."
- E: Add: "First, verify the inventory: read each hook's logic and record its fires and denies from transcripts. Then add anything the inventory misses, including the author's prompt habits."
- E: Delete the line "Also blocked until: ~/.claude/plans/practice-review-2026-12-08/02-verdict.md exists" and its "First step" bullet.
- E: Add: "A different fresh session audits the answer before it is closed."

## 06 Tests, linters, structure

- A: "enforce clean code and the project's standards" doesn't define the project's standards, so CLAUDE.md's standards are assumed.
- A: "C++ per Epic's standard" and "same Seed gives the same bytes" are both project CLAUDE.md rules, brought in as requirements. They are probably right, but untested here.
- S: "Which rules that are now reviewed by gates could become structure" keeps each gate rule and only changes how it is enforced (cause 3). Whether the rule should exist is never asked.
- S: not in the clean environment.
- E: Replace that sentence with "Which rules now checked by gates should be dropped, and which of the rest could become structure instead (e.g. …)".
- E: Replace "C++ per Epic's standard" with "C++ standard (Epic's is the default under test)", and add "say which checks are worth their run time".
- E: Add the clean-environment line (see Map, item 3).

## 07 Spec-driven development fit

- A: "fit the clean harness" assumes the outcome is adopting a tool or method into the harness.
- A: "for picture-judged behaviour what plays the role of the test" is the same opening that shielded the gates last time ("a bad fit for picture-judged work", cause 3). It invites the answer "the current visual gate".
- S: the visual gate and fresh-reviewer process are never measured against spec review the same way.
- S: the verdict says to stop reviewing outside methods unless a result raised the question (verdict §6, last row). 07 doesn't say which result raised it.
- E: Replace the last line with: "Answer which parts to adopt and which not. For picture-judged behaviour, compare the current visual gate and fresh reviewer against a spec line plus picture check, judged by the same standard. Close as 'not needed' if no result from 02 or 05 raises the question."

## 08 Processes to hooks and skills

- A: "which become hooks, which become skills, and which stay prose" offers three carriers for every kept rule. "Needs no carrier" and "code or test" (06's job) are missing.
- A: "Each hook states what it prevents and its exit" comes from lessons 29 and 33 (evidence-based). Keep it.
- S: not in the clean environment, though it decides hooks, and hooks fire in the session doing the review. `rules-guard.cjs` fires on subagents too (peer-inputs §3 consequences).
- S: hook cost is never asked. Two quota hooks blocked a plain web fetch twice (peer-inputs finding 2).
- E: **Merge into 05.** 05's verdict per element becomes "delete / code-test-structure (to 06) / hook / skill / prose", with the hook and skill details. That saves one ticket and one review session.
- E (if kept separate): Replace the first sentence with "For each rule 05 keeps, which carrier, if any: none, code or test (06), hook, skill or prose?" and add "Each hook also states its measured cost: fires, denies and false denies." Run it in the clean environment.

## 09 Skill adoption

- A: "terrain-measures draft" is a map of the current code's helpers (`Tools/relief/measures.py`, `gen/score.py`…). Adopting it brings the current code into a map that says "Ignore the current code" (cause 3: the code is shielded through a skill).
- A: the candidate list (ue-procedural-generation, terrain-hydrology, geomaster) came from an inside session's search. The ticket can only rule on what that session found.
- S: `ue-procedural-generation` is Unreal PCG work, which doesn't help the Destination's generator decisions.
- S: "adopt, adapt, write our own, or reject" does include reject. Keep that.
- E: Replace the Question with: "Do 04's plan or 08's carriers need a skill at all? If yes, search fresh and assess against 04 and 08, using `skill-adoption-2026-12-08.md` as one input. `terrain-measures` is deferred to the compare-with-engine effort, because it encodes the current code. Recommend adopt, adapt, write our own or reject. Close as 'none needed' if 04 and 08 need none."

## 10 Clean rule set

- A: "the clean set of CLAUDE.md files (global and project), memory notes and standing rulings" assumes all three containers survive.
- A: "global" puts the user's harness for every project inside a project map. The verdict brief says the author wanted global judged globally. A project lens would cut global rules to fit one project.
- A: "Include the handoff mechanism" assumes a handoff stays. Shorter sessions, or a status file of open threads (reddit review proposal 1), might replace it.
- S: not in the clean environment. This is the prose-rules ticket, where cause 1 bit last time.
- S: no cap and no comparison with zero. The answer can't be "fewer than the verdict's 6 rules" unless it is tested.
- E: Replace the Question with: "Prose last: after 05-09, which project CLAUDE.md lines, memory notes and standing rulings are still needed? Zero is a valid answer. For each one kept, give the outcome that supports it and its expiry date. Say whether a handoff is needed at all, or what replaces it (failures 30, 34). Global rules go to a separate global review; list here only what this project needs from them."
- E: Add the clean-environment line, and change `Blocked by` to add the new test ticket (see Map, item 1).

---

## Map as a whole

### Missing tickets

1. **Clean-vs-harness test (Retro 06 §1).** A plain session (one paragraph of goal, the C3 picture, only safety hooks) against the harness on the same task, judged by the author, with a fixed budget. It answers "native vs scaffolding" with evidence, and it feeds 05 and 10. Ruling 39 bans form 6 "under the current process", so a clean-process try isn't banned. The author should confirm.
2. **Who judges, and when.** Move it up from "Not yet specified". It decides 02, 04 and 07 (lessons fail 28; the retro's "your eye was taken out of the loop"; verdict R1).
3. **Measure the harness's cost.** Count hook fires, denies and false denies, and rule-caused stalls, from transcripts. Without this, 05 has no evidence on hooks (cause 2). It can be a first step of 05 instead of a ticket.
4. **Code and API design** (the talk's first layer). If the order is kept, its first layer needs a ticket. If it stays parked under "engine shape", stop claiming that "the ticket order follows" the talk.
5. **Cost budget for unattended work.** Move it up from "Not yet specified" (4-day pause, lessons item 10). It is one line in 02 or 05, not a whole ticket.

### Merge or delete

- **Merge 08 into 05** (see 08).
- **Make 07 and 09 conditional:** each closes as "not needed" unless 02, 04 or 05 raise the question. This follows the verdict's advice to stop reviewing outside methods unless a result raised the question.
- **Keep 03** as research, with a budget.
- **Note on 01:** its step 5 is this document.

### Notes in the map that carry bias

- "Enforcement order (Lauren Tan, via session 07) … The ticket order follows it." The source wasn't read (peer-inputs §1). E: "Read the talk transcript before 05; until then the order is a claim under test."
- "Skills: `mattpocock-skills:grilling` … `research`" prescribes the harness's plugins, which don't load in the clean environment. E: delete the line, or "optional; not loaded in the clean environment".
- "Type: grilling" on 8 of 9 tickets: grilling is the author's habit, under review (verdict §4.7: asked for 39 times, then resented). E: let each ticket's type say what the answer needs (a decision, research, or a test).
- "Standing author rulings: `VALIDATION.md` …" imports the rulings as givens, though the rulings are harness (inventory). E: "Standing rulings apply to generator work; for this map they are inputs under test (ticket 10)."
- "Review tickets (02, 05, 07, 09) run in the clean review environment". E: "Every ticket in this map runs in the clean environment (`CLAUDE_CONFIG_DIR=C:\claude-clean`), started from a plain terminal, not VS Code (`out/01-loaded.md`)."
- The brief paragraph is pasted into four tickets (cause 6: prose). E: keep one copy in the map, and add a structural check: each review answer has a table with a Delete column, and a different session audits it.

### The Destination

- "the clean set of structure, tests, linters, hooks, skills and prose rules" lists every current category, so the answer comes out shaped like the harness. E: "…and the smallest set of checks and rules that the evidence supports; zero in any category is a valid result."
- "Every decision needed … is made and written down" sets paper as the finish line, and "Building it is the next effort" rules out the test. E: "…made, written down, and the main one (does the harness beat a plain session?) tested once (missing ticket 1)."
- "the generator's objective and how it's measured" assumes measures (see 02). E: "…and who judges it, and how".

---

## This critique checked against the six causes

1. **Yardstick:** I used the retro, lessons and verdict as evidence, and all three were written inside the harness. I treated outcomes as evidence and their rules as claims, and still cited verdict R1 and R4. Some of cause 1 remains.
2. **Credit without evidence:** "keep" appears 4 times (02's draft-blind step, 04's exit question, 08's hook exits, 09's reject option). Each cites a reason, but none has a measured outcome.
3. **Shielding:** I left the generation rules (Seed-only randomness, determinism) unchallenged in 06, apart from calling them "under test". I didn't question the C3 reference itself.
4. **Adding vs deleting:** this proposes 3 new tickets (plus 2 moved up), 1 merge, and 2 tickets made conditional, so it adds roughly as much as it removes. The edits mostly widen questions to allow deletion, not to add rules.
5. **Ponytail:** not loaded (`out/01-loaded.md`).
6. **Written warning:** the brief I was given is prose, the same as last time. Nothing structural stopped this answer from repeating the bias. An outside audit of this file would be the check.
