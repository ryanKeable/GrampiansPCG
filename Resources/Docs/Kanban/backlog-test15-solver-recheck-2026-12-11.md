---
id: "backlog-test15-solver-recheck-2026-12-11"
status: "closed"
priority: "high"
assignee: null
epic: null
dueDate: null
created: "2026-12-11T00:00:00.000Z"
modified: "2026-12-11T03:10:00.000Z"
completedAt: null
labels: ["backlog"]
judge: "author"
order: "c3"
---
# Test 15 recheck: make the solver hold C3, then re-read try 1

From the comparison step (`.scratch/comparison-step/sheet.md`, part A). Test 15's forward run from the U/K map lost the crest line and the scarp (about 40 % of C3's relief). But its second review found the builder's own solver didn't hold C3 when started from C3 (913 m fell to about 491 m; `15-uplift/review-2.md`). So "the method fails" isn't yet separated from "the solver is unsound at 10 m".

The author, 2026-12-11, on the sheet's item "Test 15: what next?": "recheck".

## Five parts (proposed, for the author to confirm or edit)

- **Goal:** find out whether the uplift-inversion route really fails, or only test 15's solver did.
- **Done:** (1) started from C3, the solver holds C3 within a tolerance fixed before the run (proposed: max height change under 5 m and no visible change at 20 m after 1 Myr). (2) Only then is the run from nearly flat redone, and its picture is set beside C3 and C5 with the same reading as the ticket: pass, fail, or stopped.
- **Don't touch:** the U/K map's method (no smoothing: that is the separate "15 smooth" idea), the DEM, `Tools/relief/`, the old test 15 files (copy them, don't edit).
- **Proof:** a saved log of the C3-start run against the tolerance; the 20 m hillshade sheet (from flat, from C3, C3, C5); a fresh `claim-review` with the taste screen once the wildcard card is fixed.
- **Where seen:** `15-uplift/out/try2.log` and `out/onestep_check.txt` (the C3 start falling, up to 0.35 m moved in one 1 m step); review 2's suggested causes: pit handling, filled vs raw DEM inversion, one 1 kyr step.

Tries: at most 3, counting the solver fixes; stop after 2 with no visible change. Work folder `.scratch/comparison-step/15-recheck/`. Step size is varied at least once (route A's result moved with step size).

## Closed unbuilt (2026-12-11)

The author, reviewing the choices against the objective, took the set with `15 close` (q-a9e672: "As is"). Why: even a pass rebuilds C3's valleys and crest at best, with no cliff (stream power makes no vertical faces) and no Seed variation, so it can't reach the objective.
