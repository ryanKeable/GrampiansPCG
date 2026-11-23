---
id: "m03-terrain-modelling-2026-11-11--editor-module"
status: "backlog"
priority: "medium"
assignee: null
epic: "m03-terrain-modelling-2026-11-11"
dueDate: null
created: "2026-11-18T00:00:00.000Z"
modified: "2026-11-18T00:00:00.000Z"
completedAt: null
labels: ["m03", "wayfinder:task"]
order: "b12"
---
# Editor-only C++ module: the calibrated simulation

Blocked by: [heightfield-to-meshterrain](m03-terrain-modelling-2026-11-11--heightfield-to-meshterrain.md) only (M03 split, author 2026-11-21; the forces-pictures sign-off no longer applies). Requirements to be rewritten after the grill.

Brief bullet 3, first half: port the calibrated simulation to C++ in an editor-only module (Plan.md: the Shipping build loads baked terrain and never runs this code). The Python version stays as the reference; the C++ output is compared with it using the `dem-stats` statistics.

Goal only. Proposed, to be mapped when the milestone reaches it, because the grid size, step count and structure depend on the calibration report. Open: module name and layout (Plan.md). Follow Epic's C++ coding standard (`.claude/skills/ue-cpp-*`) and run `LiveCodingToolset.CompileLiveCoding` after edits.

Note (2026-11-19): the author signed off the Python forces pictures, so that blocker is cleared. Still blocked by `--heightfield-to-meshterrain`.
