---
id: "m03-terrain-modelling-2026-11-11--pcg-terrain-graph"
status: "backlog"
priority: "medium"
assignee: null
epic: "backlog-unreal-import-2026-12-11"
dueDate: null
created: "2026-11-18T00:00:00.000Z"
modified: "2026-11-18T00:00:00.000Z"
completedAt: null
labels: ["m03", "wayfinder:task"]
order: "b13"
---
# PCG terrain graph and recipe data asset

Blocked by: [editor-module](m03-terrain-modelling-2026-11-11--editor-module.md)

Brief bullet 3, second half: "PCG graphs that generate terrain offline in the editor". A recipe data asset (Seed plus dials, the runtime source per the 2026-11-13 decision) drives the editor module, and a PCG graph writes the result to Mesh Terrain. Done when a recipe produces Mesh Terrain in the editor whose statistics match the Python reference within the calibration tolerance.

Goal only. Proposed, to be mapped when the milestone reaches it. Baking, the Shipping cook test and the bounded edge are M04, not this card.
