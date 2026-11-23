---
id: "m03-terrain-modelling-2026-11-11"
status: "in-progress"
priority: "medium"
assignee: null
epic: null
dueDate: null
created: "2026-11-12T00:00:00.000Z"
modified: "2026-11-23T00:00:00.000Z"
completedAt: null
labels: ["m03", "wayfinder:map"]
order: "a0"
---
# M03 - Terrain modelling

Blocked by: [M02](m02-research-phase-2026-11-11.md)

**Fresh start (author, 2026-11-23).** M03 restarts from the handoff brief: [`Handoff/m03-fresh-start-brief.md`](../Handoff/m03-fresh-start-brief.md) (live copy: https://claude.ai/artifact/79Gac58x6LM66FY92dVYBL). The brief is the plan for M03a. Where an older research doc recommends something else, the brief wins; say so when it matters.

Earlier routes (Landlab sim calibration, forces slice, direct ridges, hand-written relief steps) are archived in `Resources/Docs/_archive/m03-before-fresh-start/`. Their code in `Tools/` (`calibrate`, `sim`, `forces`, `erosion`, `ridges`, `relief`, `landforms`) is frozen reference: read it for ideas, don't extend it.

**Standing author rulings** (copy unchanged into every handoff):

> "looks like C3 to the author; geology is a source of ideas, not a test" (2026-11-21)
>
> "I asked for the independent review because I feel like this project needed a fresh start ... purge your notions that this project is working as intended or is close." (2026-11-23)

## Destination

- **M03a:** a seeded Python generator (staged geology, Landlab erosion, scored against frozen C3 statistics, dials found by automatic search). Runs unattended; the author reviews the top-20 contact sheet after a batch. No per-stage sign-off.
- **M03b:** that generator's heightmap goes into Mesh Terrain in the editor from a recipe (a Seed plus author-set dials). The import route is proven (card 11).

Baking and the Shipping test are M04.

## Cards

| Half | Card | Status note |
|---|---|---|
| M03a | Cards from the brief's "First tasks" | to be created by the next session |
| M03a | [DEM stats](m03-terrain-modelling-2026-11-11--dem-stats.md) | reference statistics already measured; input to `reference_stats.json` |
| M03a | [Calibration windows](m03-terrain-modelling-2026-11-11--calibration-windows.md) | C3 tuning window, C2-C6 band |
| M03b | 11 [Spike: heightfield into Mesh Terrain](m03-terrain-modelling-2026-11-11--heightfield-to-meshterrain.md) | verified: Texture Patch modifier over MCP, within 0.1 cm |
| M03b | 12 [Editor-only C++ module](m03-terrain-modelling-2026-11-11--editor-module.md) | can start |
| M03b | 13 [PCG terrain graph and recipe asset](m03-terrain-modelling-2026-11-11--pcg-terrain-graph.md) | blocked by 12 |
| M03b | [Project MeshTerrain toolset](backlog-meshterrain-toolset-2026-11-12.md) | backlog |

## Notes

Same board conventions as [M02](m02-research-phase-2026-11-11.md): a `Blocked by:` line, `## Build notes`, then `ready-to-test`. An agent never sets `verified` unless the author asked it to test the card. Look-and-feel cards stay `ready-to-test` until the author rules. Only one agent per wave touches the editor.

## Decisions still standing

- **Author, 2026-11-18:** tuning window is C3 (valley floor plus cliffs). See `calibration-windows`.
- **Author, 2026-11-13:** schemas are an agent contract only; the editor data asset is the runtime source of dials.
- **Author, 2026-11-19:** aim is approximation and emulation, not geological precision.

## Out of scope

- The Shipping cook test and baking the 4x4 km Patch with a bounded edge (M04).
- Applying EVC rules and naming the review Seeds (M05).
