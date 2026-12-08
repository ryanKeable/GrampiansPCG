# Delete first harness review

Type: grilling
Status: open
Blocked by: 01
Also blocked until: ~/.claude/plans/practice-review-2026-12-08/02-verdict.md exists

## Question

Apply the global practice-review verdict (session pgenauslandscape-bd) to this project's full harness. For every element: delete it, turn it into code or structure, or keep it, each with evidence of what it saved against what it cost.

- Inputs: the verdict; `assets/harness-inventory.md`; `assets/peer-inputs-07.md` (the Lauren Tan talk, findings 1-4, the six causes); Retro 01-06 and `m03-lessons.md`; `Handoff/process-review-2026-12-08-ai-gamedev-reddit.md`.
- First step: check that the verdict file exists. If it doesn't, stop; don't start a duplicate review.
- Enforcement order from the talk: code and API design, then lint, types and tests, then verification, then prose last.
- This ticket blocks every ticket that adds rules, hooks, gates or skills.

**Runs in the clean review environment** (ticket 01's answer says how). The brief states: deleting is an allowed outcome; argue the case for change first, then the case for keeping; treat every current rule as a claim under test, not an instruction. Give the reviewer the six causes in `assets/peer-inputs-07.md` §3.
