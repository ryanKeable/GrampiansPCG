---
id: "m06-seeded-terrain-2026-11-11"
status: "backlog"
priority: "medium"
assignee: null
epic: null
dueDate: null
created: "2026-11-12T00:00:00.000Z"
modified: "2026-11-12T00:00:00.000Z"
completedAt: null
labels: ["m06"]
order: "b2"
---
# M06 - Seeded runtime terrain

**Renumbered 2026-12-14** from M04 to M05 (the author: "New is M04, shift rest"); M05-M11 moved up one. **Renumbered again 2026-12-14** from M05 to M06 for the new [M05 - 1 km Patch](done/m05-patch-1km-2026-12-14.md) (the author: "A"); M06-M12 became M07-M13.

Blocked by: none since [M05 - 1 km Patch](done/m05-patch-1km-2026-12-14.md) closed 2026-12-15 (was blocked by it from 2026-12-14; was M04 - Patch Compare, which continues). Was blocked by M03N (closed as failed, `done/`) and the Unreal import card (replaced by that milestone). M03 and M03R are archived (`_archive/m03-abandoned-2026-12-11/`).

Prove the baked terrain loads in a Shipping build and generate the 4x4 km Patch from a Seed with a visible bounded edge. Source: Plan.md Stage 0-1; DoD gap: 4x4 km bounded diorama.

Proposed, not from the brief. Added during M01 planning; goal only, to be mapped when the milestone starts.

## Cards
- [Made detail](m06-seeded-terrain-2026-11-11--made-detail.md): moved from M05 at its close (2026-12-15, the author: "A"); builds on the walked Seed ground (`L_WalkFaceSeed`).

## Reading (2026-11-20, `unverified`)

From the [`unreal-packaging`](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/main/skills/unreal/unreal-packaging/SKILL.md) skill (targets UE 5.8; not installed). These bear on the Shipping-load spike:

- Content that nothing references isn't cooked. Baked Mesh Terrain sections must be referenced by the level or listed under "Additional Asset Directories to Cook".
- In 5.8 the cook output goes into the Zen store, so `Saved/Cooked` holds only a marker. Package with `-pak`, or the build can't be shipped.
- Shipping builds strip logging. Smoke-test a Development build first and check its log for the `LoadMap` line.
- Use `RunUAT BuildCookRun` so the build can be repeated from the command line.

## Mesh Terrain play-mode build: lessons from M04 (2026-12-14)
The author: "we will use mesh terrain for the shippable product". Play mode and cooked games need compiled sections; the editor preview is not used ([research note](../Research/m04-compare-in-editor-2026-12-14--meshterrain-build-play-memory.md); figures in the [M04 card](m04-compare-in-editor-2026-12-14.md) log).
- Levels copied from Epic's PCG sample (`L_MeshTerrain_Basic`) use `/PCGPrimitives_MeshPartitionInterop/.../MPD_Basic`: its `compiledSectionBuildVariants` is empty, so every build makes empty sections and nothing is drawn or solid in play. The engine's `/MeshPartition/DataAssets/MPD_Default` has Common_GameplayData (collision), HighEndPlatform_RenderData and LowEndPlatform_RenderData; its runtime default loads only the first two on PC.
- Memory: with `MPD_Default` the editor settled at 12.4 GB (8.0 GB with `MPD_Basic`) on a 4 x 14 km strip holding C3 and Seed 42. The builder ran out of Windows commit on the low-end set (no mesh reduction set, LODs kept at 100 %); with the low-end set removed it built (8.75 GB peak), but the editor preview plus PIE still passed the ~13 GB free. A single 4 x 4 km Patch is not measured.
- Wait for the editor's preview build to settle before starting PIE: on 2026-12-14 PIE started 3 s after the level load and stacked on the preview build.
- Texture Patch: set the shortest edge equal to the longest (10 m); the engine default 0 took C3 alone from 7.8 to 21+ GB (`Tools/unreal/patch_compare_place.py` sets it).
