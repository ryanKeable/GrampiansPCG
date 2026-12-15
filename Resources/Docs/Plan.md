# Plan

How the Patch will be built. Traces to `Resources/Docs/Scope.md` (the authority for area, Tiers, performance and the real-data rule). Evidence: `Resources/Docs/Research/pcg-landscape-5.8.md`. Terms are defined in `GLOSSARY.md`.

## PCG approach

**Chosen: Mesh Terrain driven by PCG (Option B) for authoring in the editor, delivered as baked terrain (Option C), plus PCG scatter.** Decided by the user (revised 2026-11-17).

| Option | What it is | Verdict |
|--------|------------|---------|
| A | Code-built seeded Landscape + PCG scatter | Fallback. Runtime Nanite build for a Landscape is unproven. |
| **B** | **Mesh Terrain (Mesh Partition) fed by PCG, plus PCG scatter** | **Chosen.** PCG-native; best case-study story. |
| C | Terrain pre-baked per recipe (Seed plus dials) | **Chosen for delivery** (2026-11-17). Launch-time generation is Nice (Scope.md). |

- **PCG generates:** terrain (via Mesh Terrain), vegetation and rock scatter.
- **PCG does not generate:** sky and lighting, camera, HUD. These are ordinary Unreal content and code.
- **Risk (accepted):** Mesh Terrain is Experimental. If Stage 0 shows baked terrain cannot work in Shipping, the fallback is Option A and this doc is revised.
- **Research finding, not decided:** engine research (`Research/m02-research-phase-2026-11-11--pcg-meshterrain-engine.md`) found that terrain creation and the PCG write node are editor-only in 5.8.4 and that runtime only reads cook-baked sections. Runtime creation as first written looks unsupported. Editor-built, baked terrain looks supported. The M04 spike decides.

### How the pieces connect

```mermaid
flowchart LR
    D[Offline: DEM + EVC data] -->|reduced once to| R[Rule numbers]
    R -->|shape| T[Terrain PCG graph]
    S[Seed] -->|only randomness| T
    T -->|writes| M[Mesh Terrain]
    M -->|elevation and slope| V[Scatter PCG graph]
    V -->|Nanite instances| W[Patch]
    M --> W
    L[Sky, Lumen, camera, HUD: ordinary content] --> W
```

Simplified: the real graphs will have more nodes. The offline step is not built yet. The terrain graph now runs in the editor and its output is baked (see Terrain method).

## Terrain method

- **Fresh start (2026-12-11).** How the terrain is made: `Resources/Docs/method-objective.md` (the author's words: forms first, one known method per form, each graded against C3/C5, then the whole). The milestone: `Kanban/m03n-terrain-by-forms-2026-12-11.md`. Every earlier route (the Landlab sim, forces, route C's `Tools/relief/`, the M03R rebuild) is archived in `_archive/m03-abandoned-2026-12-11/`: history, not instructions. Still decided: prototype in Python, then generate in the editor; a landscape is a **recipe** (a Seed plus dial values set by the author and stored with the Seed); the shipped app loads baked terrain; generating at launch from a typed Seed is Nice tier.
- Target (Nice tier, Scope.md): the same recipe re-bakes to the same terrain, so every random node in the terrain graph takes its value from the Seed only. Scatter may use a different random source so it can vary between runs.
- **Unverified:** that PCG's seed handling is deterministic across runs and machines. Testing it is a Nice-tier follow-up, deferred to M06 (was M04, then M05; renumbered 2026-12-14); it does not block Stage 1.
- **Known gap (pcg-install, 2026-11-12):** a Mesh Terrain actor starts empty (`megaMeshComponent` is None), and no existing MCP tool creates terrain in it. A Project MeshTerrain toolset and skill is ticketed (`backlog-meshterrain-toolset-2026-11-12`). The exact node chain that turns PCG output into terrain is undecided.
- Scope.md (revised 2026-12-09): the same Seed gives the same export bytes on this machine, and that blocks a claim. The same terrain across machines and through PCG stays Nice.

## Real-data pipeline

Data is reduced once, offline, to numbers (slope ranges, ridge spacing, species mix per elevation band). Those numbers are the calibration target for the terrain simulation and set the scatter rules. Raw data does not ship.

| Source | Licence (per research) | Feeds |
|--------|------------------------|-------|
| Vicmap Elevation 10 m DEM (DataVic) | CC BY 4.0 | Terrain rules: height range, slope distribution, ridge spacing |
| Victorian EVC vegetation layer (DataVic) | CC BY 4.0 (older pages say CC BY 3.0 AU) | Scatter rules: species mix per elevation/slope band |
| OpenStreetMap | ODbL, share-alike | Research says avoid (see data-sources doc); share-alike licence |

Attribution for CC BY sources must ship in the app. Some LiDAR tiles on ELVIS are non-commercial, so each tile is checked before use.

The DEM is both the **source of landform ranges** and the **check**, kept apart by script inputs. Landform ranges (cuesta ridge shape, band spacing, slopes and others, see `Resources/Schemas/landforms/`) are measured on the tuning window C3 only. The held-out windows (A, C2, C4, C5 = window B, C6) are scored once, at the end. A generated heightfield, exported from Unreal, is checked against the schema by a Python checker; the checker is a diagnostic, not the gate (2026-11-21). **Revised 2026-12-09 (clean-harness ticket 02):** the reference is C3 plus its ring plus C5, every author picture shows C3 and C5, and C2, C4 and C6 are diagnostic. Revised 2026-11-19 (reshape grill); the earlier statistics calibration (`calibration-method`, 2026-11-18) is frozen with the Landlab sim.

## Generation timing

- Terrain is generated in the editor and baked. At launch the Shipping app loads baked terrain (Scope.md, 2026-11-17). Launch-time generation is Nice tier.
- Performance is measured on the loaded Patch.
- The 60 fps rule is met by what is shipped: Nanite terrain and instances, Lumen (Lumen Lite is the fallback), and scatter density tuned against the benchmark flight.
- **Unverified:** that baked Mesh Terrain sections cook and load in a Shipping build, with Nanite and Lumen. Stage 0 tests it.

## Build order

Mapped to Tier. Each stage has a check.

| Stage | Tier | Work | Check |
|-------|------|------|-------|
| 0 | Prereq | Install and verify 5.8 (done in `pcg-install`: plugins read and enabled). **Still open (M06 spike; was M04, then M05; renumbered 2026-12-14):** baked Mesh Terrain sections cook and load in a Shipping build. Determinism test is Nice tier. | Packaged build loads baked terrain. (Nice: same recipe re-baked twice gives identical heights) |
| 1 | Must | Terrain simulated, calibrated, then baked for the 4×4 km Patch with bounded diorama edge | M03a: the author signs off Seeds 42, 101, 202 and 303 beside C3 and C5. Baked terrain appears; edge visible, nothing beyond. (Nice: same recipe, same terrain) |
| 2 | Must | Real-data rules applied to terrain; review Seeds 42, 101, 202, 303 (Scope.md) | Each rule cites a source; user compares to `Resources/References` |
| 3 | Must | Vegetation scatter | Scatter follows elevation/slope rules; Nanite instances |
| 4 | Must | Sky and lighting (Lumen) | Metrics gate: Nanite and Lumen enabled |
| 5 | Must | Free-flight camera and minimal HUD (pick a baked recipe, quit) | A recipe chosen in the HUD loads that baked Patch |
| 6 | Must | Benchmark flight and performance tuning | ≥60 fps average, ≥45 fps 1% lows, Shipping, 1440p |
| 7 | Should | Water | User sign-off on Review shots |
| 8 | Nice | Fauna/FX, audio, walk mode | Not blocking "done" |

## Tool and plugin implications

- **Plugins** (final list in `pcg-install` build notes, read from the 5.8.4 `.uplugin` files): PCG, GeometryScripting, PCGGeometryScriptInterop, MeshPartition, PCGMeshPartitionInterop, PCGBiomeCore, PCGPrimitives, PCGPrimitives_MeshPartitionInterop. PCGBiomeCore is Experimental; use only if useful. PCGBiomeSample is sample content and does not ship.
- **Editor-only (authoring, never launch-time):** MeshTerrainMode, PCGToolset, PCGPythonInterop (each has an Editor module only).
- **Tools:** an offline step (script) to reduce DEM/EVC data to rule numbers; the Unreal MCP for graph inspection (`PCGToolset` reads and builds graphs, per `pcg-install`); a MeshTerrain toolset and skill (backlog ticket above).
- **Rules and checks:** terrain randomness comes only from the Seed (project `CLAUDE.md`, and the Seed-ban lint on `Tools/pgen/`, clean-harness ticket 19).

## Geology research and simulation (M02, M03)

- **M02** researched the Grampians' topology, geology, environment and biome classes (`Research/m02-*`).
- **Terrain (fresh start, 2026-12-11):** see Terrain method above. The route history to 2026-12-11 is in this file's git history (commit before the fresh start) and in `_archive/m03-abandoned-2026-12-11/`.
- Recorded geoscience sources (for example Victorian geology maps, Geoscience Australia) are not yet in the Real-data table. Their licences need confirming.

## Open questions

- Do baked Mesh Terrain sections cook and load in a packaged Shipping build, with Nanite and Lumen?
- Is PCG seed handling deterministic across runs and machines? (Nice tier; deferred to M06, was M04, then M05)
- **How does a simulated heightfield become Mesh Terrain in the editor?** Answered 2026-11-19 (card `--heightfield-to-meshterrain`, verified): a 16-bit PNG through a Texture Patch modifier over MCP, within 0.1 cm. Earlier note, kept for history: open (M02 engine research, 2026-11-17). The engine can create only a flat terrain; PCG Write only moves points of terrain that already exists; nothing is exposed to Blueprint, Python or MCP. The heightmap importer (`FHeightmapImporter::Import`, editor module) is the likely route and is untested. Four candidate routes are listed in the engine research doc, all `unverified`. Decided by the author to defer to M03/M04.
- Do Nanite and Lumen work on Mesh Terrain? Epic does not state it.
- Can OpenStreetMap data be used in a shipped app under ODbL?
- Geoscience Australia 5 m DEM: licence CC BY 4.0; **no Grampians coverage** (NoData at every tested point, 2026-11-17), so it cannot cross-check Vicmap 10 m.
- Calibration windows: chosen 2026-11-18. Tuning window C3; window B = C5; pass band = A, C2, C4, C5, C6. **Revised 2026-12-09:** C3 plus its ring plus C5 are the reference; C2, C4 and C6 are diagnostic.
- Which dials are exposed, and their ranges. Combinations may give similar terrain (`unverified` here), so ranges need testing.
- Is vegetation scatter baked too, or generated at launch?
- How many recipes ship beyond Seeds 42, 101, 202 and 303, and how the HUD presents them.
- Module name and layout for the editor-only terrain code.
- How rock layers are stored in Unreal (decided at port time).
- **History:** C3 has been the reference window since 2026-11-18 (see Calibration windows). Window: **A (Mount William ridge)**, chosen by the author 2026-11-17 from 10 m Vicmap measurements (4.0% of cells over 45°, median slope 41%). Vicmap DEM downloaded; Grampians clip at `Tools/data/grampians_clip_dem10m.tif`.
