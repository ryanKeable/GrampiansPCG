# Delete first harness review

Type: grilling
Status: open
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
- 2026-12-09 (from 02's closing): try budget proposed at **3 gated tries per method**, runs counted alongside; the stall stays at 2 tries with no visible change. Its evidence was produced under the 3-try rule it supports, and the author wasn't asked. Revisit if 04 changes what a try is ([02-objective.md](../assets/02-objective.md), "Try budget").
