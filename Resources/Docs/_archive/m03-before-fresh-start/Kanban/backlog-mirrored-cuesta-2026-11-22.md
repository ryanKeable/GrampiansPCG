---
id: "backlog-mirrored-cuesta-2026-11-22"
status: "backlog"
priority: "medium"
assignee: null
epic: "m03-terrain-modelling-2026-11-11"
dueDate: null
created: "2026-11-22T00:00:00.000Z"
modified: "2026-11-22T00:00:00.000Z"
completedAt: null
labels: ["backlog", "m03", "wayfinder:task"]
order: "c3"
---
# Mirrored cuesta: the ridge may face west

Raised from the methods-plan grill (`m03-terrain-modelling-2026-11-11--procgen-relief--methods-plan`, Q1). Author, 2026-11-22, verbatim: "1 B - it would hold the assumption that the tectonic folding came from forces in the opposite direction. A plausible hypothesis to generate from. If A gets us there sooner that's fine but b needs to be added to the backlog".

**What:** a layout dial (or Seed draw) that mirrors the cuesta across its crest: steep face to the west, dip slope to the east, floor and apron on the west side. With it, a Seed may put the ridge in the east of the Patch (placement rule Q6: face and part of the floor inside the Patch).

**Why it should be cheap:** the methods plan writes every method in the ridge's own frame (across and along the ridge), so mirroring flips the across-ridge axis. Inflow edges, floor side and erosion direction must follow the flip.

## Test & pass requirements

1. Seed 42 with the mirror dial on gives a west-facing ridge whose zones read as C3-type terrain (author's eye).
2. The mirror dial off gives the same field as before (test).
3. The Seed can draw the mirror on or off; the dial can pin it.
