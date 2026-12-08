# Processes to hooks and skills

Type: grilling
Status: open
Blocked by: 05, 06, 07

## Question

For each rule 05 keeps, which carrier, if any: none, code or test (06), hook, skill or prose? Each hook states what it prevents, its exit, and its measured cost (fires, denies, false denies). Each skill states its trigger.

Rule of thumb under test, not assumed: hooks for "never do X" safety rules, not method rules (the reddit review; `m03-lessons.md` failure 33).

**Runs in the clean review environment** (map Notes: the brief, the six causes and the Delete-column check).

- 2026-12-08 (proposal, made inside the harness; a claim under test): independent review as a skill (`claim-review`, with a brief-check step), one hook on card status (a `Review:` line, link or `skipped: <reason>`) and one line of prose; four deletions. The hook is a method rule, so it tests this ticket's rule of thumb directly. Full table, evidence and Delete column: `assets/review-proposal.md`.
