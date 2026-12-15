---
id: "backlog-research-1m-exemplars-2026-12-15"
status: "backlog"
priority: "medium"
assignee: null
epic: "m05-patch-1km-2026-12-14"
dueDate: null
created: "2026-12-15T00:00:00.000Z"
modified: "2026-12-15T00:00:00.000Z"
completedAt: null
labels: ["m05", "research"]
judge: "check"
review: "agent-a56762e182ce93034"
order: "b1d"
---
# Research: 1 m ground elsewhere, as technique and reference for detail past 10 m

Blocked by: none. From the [M05 map](done/m05-patch-1km-2026-12-14.md) grill, Q6.

## The author's words (2026-12-15)
"A works but further placement of rocks/ground material and shape should be derived in engine via mesh terrain and PCG (future milestone). We can research B for techniques and references to plan and shape against"

## Starting point
`Resources/Docs/Research/m05-patch-1km-2026-12-14--fidelity-past-10m.md`: example-based amplification (Guérin 2016), learned 10 m to 1 m super-resolution, open 1 m candidates (Ararat 2019, NSW via ELVIS), licensed Dunkeld 2016.

## Five parts (proposed; the author confirms or edits)
- **Goal:** know which techniques and which 1 m reference ground fit Grampians sandstone, to plan and shape the made detail against.
- **Done:** a research note naming, per candidate, the terrain type (sandstone range or not), licence and how it would be used (reference picture, measured statistics, or exemplar); and per technique: input, code licence, fit to sandstone. (Technique half added 2026-12-15, the author: "A".)
- **Don't touch:** the generator and the dials; nothing is downloaded into the build.
- **Proof:** the note, with sources and licences; each claim checked or marked `unverified`.
- **Where seen:** the fidelity note above.

## Log
- 2026-12-15: note written, `Resources/Docs/Research/m05-patch-1km-2026-12-14--1m-exemplars.md`. Claim review: three send-backs (Dunkeld row and unsourced claims; So-what licence words stronger than the tables; an invented licence origin and StyleDEM fit), each fixed; fourth review no fault found.
- Result: best open match Capitol Reef, Utah (tilted sandstone, USGS public domain, 3DEP not named: `unverified`); Blue Mountains and Stanage Edge as reference pictures for cliffs; Ararat and Horsham not sandstone. Best technique Guérin 2016 (MIT, checked with `gh api`), which cannot make cliffs.
- Reviewer's "author might rule the other way": Dunkeld in its own comparison table; Ararat, Horsham and NSW forests have "poor fit"/"not a candidate" instead of one of the three uses.
- Not checked by any reviewer (no web access): quotes and figures from papers and dataset pages. Re-checked by this session: Guérin's licence, Dunkeld surface geology (GA, eight points).
- Ideas, listed not built: measure slope and gully spacing on a Capitol Reef tile against C3; trial Guérin's code on 1 km of C3.
