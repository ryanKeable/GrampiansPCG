---
id: "m02-research-phase-2026-11-11"
status: "verified"
priority: "medium"
assignee: "ryanKeable"
epic: null
dueDate: null
created: "2026-11-12T00:00:00.000Z"
modified: "2026-11-13T00:00:00.000Z"
completedAt: null
labels: ["m02", "wayfinder:map"]
order: "a0V"
---
# M02 - Research phase

Blocked by: [M01](m01-project-setup-2026-11-11.md)

Research the Grampians and the PCG/tooling needed to build the Patch. Source: brief.

From the brief:
- research grampian's topology, geology, environment and biome classifications
- research PCG terrain and biome techniques and methods
- research additional project dependencies and their usage
- install any other relevant dependencies

## Destination

All child cards (`m02-research-phase-2026-11-11--*`) are `verified`, so M03 can turn the research into terrain rules, and M04 has a written plan for the Shipping spike.

## Cards

| # | Card | Type | Blocked by |
|---|------|------|------------|
| 1 | [Grampians geology and formation](m02-research-phase-2026-11-11--grampians-geology.md) | research | none |
| 2 | [Grampians topography and biomes](m02-research-phase-2026-11-11--grampians-topography-biomes.md) | research | none |
| 3 | [Grampians data sources and licences](m02-research-phase-2026-11-11--grampians-data-sources.md) | research | none |
| 4 | [Terrain generation techniques](m02-research-phase-2026-11-11--terrain-generation-techniques.md) | research | none |
| 5 | [PCG and Mesh Terrain in the 5.8 engine](m02-research-phase-2026-11-11--pcg-meshterrain-engine.md) | research | none |
| 6 | [PCG biome and scatter techniques](m02-research-phase-2026-11-11--pcg-biome-techniques.md) | research | none |
| 7 | [Dependencies research](m02-research-phase-2026-11-11--dependencies-research.md) | research | 1 to 6 |
| 8 | [Install dependencies](m02-research-phase-2026-11-11--install-dependencies.md) | task | 7 |
| 9 | [Grampians rock materials and surface looks](m02-research-phase-2026-11-11--rock-materials-surface.md) | research | none (added 2026-11-13, feeds M03 material look) |
| 10 | [Grampians reference images](m02-research-phase-2026-11-11--reference-images.md) | research | none (added 2026-11-13, landscape/biome/rock photos and video frames) |
| 11 | [EVC species tiers](m02-research-phase-2026-11-11--evc-species-tiers.md) | research | none (added 2026-11-17, big/medium/small species per EVC; method from the Aziel Arts video) |
| 12 | [Reference gaps](m02-research-phase-2026-11-11--reference-gaps.md) | research | none (excluded from closing M02 by its own card) |

Cards 1 to 6 run in parallel (wave 1). Card 7 runs after them (wave 2). Card 8 needs a grill with the author first.

## Notes

Same board conventions as [M01](m01-project-setup-2026-11-11.md): one card per session, a `Blocked by:` line, `## Build notes`, then `ready-to-test`. Research cards are sonnet subagents using the `research` skill, and findings are saved to `Resources/Docs/Research/<card-id>.md`. A card the author has not tested stays `ready-to-test`.

## Decisions so far (author, 2026-11-13)

- **Stage 0 Shipping spike and Seed determinism test:** researched in M02 (card 5 writes the spike plan), run in M04.
- **MeshTerrain toolset** ([backlog card](backlog-meshterrain-toolset-2026-11-12.md)): left for M03. Card 5 only researches the route.
- **Grampians research** is split into three cards: geology, topography/biomes, data sources.
- **Install card** waits for a grill with the author on what card 7 recommends.

## Decisions (author, 2026-11-17)

- **M03 approach: simulate the forces (tectonics, tilting, erosion), then calibrate against the DEM.** Reasons given: the simulation is reusable content for other environmental artists; reproducing the real Grampians from the DEM proves the process; once the simulation is shown to be correct, changing its inputs gives new, usable landscapes that differ from the DEM.
- Install list agreed in the [install card](m02-research-phase-2026-11-11--install-dependencies.md) Build notes (Python venv, Landlab, QGIS). Biome Core stays on until the M04 spike.
- Window: A (Mount William ridge), chosen by the author on 2026-11-17 after measuring the 10 m DEM (see `Resources/Docs/Plan.md`).
- Licences: engine plugins count as free; MIT and MPL 2.0 code acceptable ("nothing ships, personal research project").

## Not yet specified

- Open licence questions listed in `Resources/Docs/Plan.md` (OSM). Card 3 answers them. GA 5 m DEM is settled: no Grampians coverage (Plan.md).

## Out of scope

- Running the Shipping spike (M04) and building the MeshTerrain toolset (M03).
- Editing `Plan.md`, `Scope.md` or `GLOSSARY.md`. Research cards propose edits; the author approves them.
