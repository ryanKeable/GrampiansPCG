---
id: "backlog-comparison-step-2026-12-11"
status: "done"
priority: "high"
assignee: null
epic: null
dueDate: null
created: "2026-12-11T00:00:00.000Z"
modified: "2026-12-11T06:07:52.000Z"
completedAt: "2026-12-11T06:07:52.000Z"
labels: ["backlog"]
judge: "author"
order: "c3"
---
# Comparison step: new methods against the old engine

The first effort after the clean-harness map (closed 2026-12-11). Moved from the map's "Out of scope" and "Not yet specified" sections, with tickets [15](../../../../.scratch/clean-harness/issues/15-uplift-inversion-test.md) and [16](../../../../.scratch/clean-harness/issues/16-styledem-test.md).

## Holds

- [04's plan](../../../../.scratch/clean-harness/issues/04-reverse-engineering-plan.md) against the current engine, and the code against 02's prototypes P1-P3 and their hypothesis (form 6 failed from the old engine's set-up, the author's instinct).
- Test 15 (uplift inversion, a layered engine) and test 16 (StyleDEM, a single model): proposed; the author picks whether either runs. Method and risks: [03's research doc](../../Research/clean-harness-2026-12-08--inverse-procedural-terrain.md).
- "Tools in concert, unpacked and reapplied": find what made forms 1-5 work; their passed shapes are the reference. "Passed" means the discrepancies the author named were fixed. The author, 2026-12-11: "I can't really judge whether the heightfields look correct taste wise. I can only point out perceived discrepancies", then "Which I have done in the past and the changes have reflected that and got us closer to target".
- 03's stamping verdict; session 07's dead-code finding (does code from failed methods feed the periodic shapes?).
- **Not yet specified, owned here:** the engine shape (layers or one model, and how Seeds vary; may reopen what "a form" means) and the generator's own architecture. Decide them before the generator-layout card is built.

## Suggested order of the effort (Claude's read, 2026-12-11; not ruled)

Generator layout, then the generator environment and correctness tests, then `ticket.py`, then terrain-measures and relief-compare, then this comparison. Engine checks wait until there is terrain to import. This card's design decision (engine shape) comes before the layout card.

No more form 6 tries under the current process (ruling 39).

## Run (2026-12-11, branch `comparison-step`)

Ran the approved go-ahead `.claude/go-ahead/2026-12-11-comparison-step.md`. The sheet is `.scratch/comparison-step/sheet.md`. Test 15: unresolved (review 2 send-back: its solver didn't hold C3). Test 16: stopped at its licence check. Analysis and engine-shape recommendation: feature-line layers, recommended only; nothing built. Five questions for the author are on the sheet.

review: claim-review on sonnet (builders on opus), without the taste screen (the tool refused `taste.md`; fault on the sheet). Test 16: 1 review, no fault found. Test 15: 2 reviews, send-back both, so the part stopped. Analysis: 2 reviews, send-back both, so it stopped with two known errors named on the sheet. Files: `.scratch/comparison-step/*/review-*.md`.

**The author's decisions (2026-12-11, q-a9e672 "As is"):** test 16 stopped, test 15 closed, the crest line tested on its own as the first layer (`backlog-crest-line-layer-2026-12-11`), engine shape layers of feature lines (decided after the crest test), taste-file fix go. Detail: the sheet, top.

**Closed by the author, 2026-12-11: "Close the comparison card here".** The engine shape is settled by the crest test (`done/backlog-crest-line-layer-2026-12-11.md`, accepted on try 4): layers of feature lines. Rebuilding the generator layer by layer, graded against the old engine, is a new effort with its own card.
