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

- The 4×4 km heightfield comes from an **offline simulation** of the forces that formed the Grampians, per the geology research. Its parameters are **calibrated against DEM statistics** to give the Grampians setting. A landscape is a **recipe**: a Seed (random starting detail only) plus dial values (erosion amount, tectonic force and direction, rock hardness and others). Dials are set by the author and stored with the Seed. The shipped app loads baked terrain. Generating at launch from a typed Seed is Nice tier.
- Target (Nice tier, Scope.md): the same recipe re-bakes to the same terrain, so every random node in the terrain graph takes its value from the Seed only. Scatter may use a different random source so it can vary between runs.
- **Unverified:** that PCG's seed handling is deterministic across runs and machines. Testing it is a Nice-tier follow-up, deferred to M02 pending research; it does not block Stage 1.
- **Known gap (pcg-install, 2026-11-12):** a Mesh Terrain actor starts empty (`megaMeshComponent` is None), and no existing MCP tool creates terrain in it. A Project MeshTerrain toolset and skill is ticketed (`backlog-meshterrain-toolset-2026-11-12`). The exact node chain that turns PCG output into terrain is undecided.
- Scope.md (2026-11-12) demotes deterministic Seeds to Nice. This plan keeps them as the target but Stage 1 is no longer gated on them.

## Real-data pipeline

Data is reduced once, offline, to numbers (slope ranges, ridge spacing, species mix per elevation band). Those numbers are the calibration target for the terrain simulation and set the scatter rules. Raw data does not ship.

| Source | Licence (per research) | Feeds |
|--------|------------------------|-------|
| Vicmap Elevation 10 m DEM (DataVic) | CC BY 4.0 | Terrain rules: height range, slope distribution, ridge spacing |
| Victorian EVC vegetation layer (DataVic) | CC BY 4.0 (older pages say CC BY 3.0 AU) | Scatter rules: species mix per elevation/slope band |
| OpenStreetMap | ODbL, share-alike | Candidate only (water or tracks); user chose to check the licence later |

Attribution for CC BY sources must ship in the app. Some LiDAR tiles on ELVIS are non-commercial, so each tile is checked before use.

The DEM is both the **calibration target** and the **check**. The data used to tune and the data used to check are kept separate. Which statistics and areas fall on which side, and the pass tolerance, are decided when the calibration method is designed (open question below).

## Generation timing

- Terrain is generated in the editor and baked. At launch the Shipping app loads baked terrain (Scope.md, 2026-11-17). Launch-time generation is Nice tier.
- Performance is measured on the loaded Patch.
- The 60 fps rule is met by what is shipped: Nanite terrain and instances, Lumen (Lumen Lite is the fallback), and scatter density tuned against the benchmark flight.
- **Unverified:** that baked Mesh Terrain sections cook and load in a Shipping build, with Nanite and Lumen. Stage 0 tests it.

## Build order

Mapped to Tier. Each stage has a check.

| Stage | Tier | Work | Check |
|-------|------|------|-------|
| 0 | Prereq | Install and verify 5.8 (done in `pcg-install`: plugins read and enabled). **Still open (M04 spike):** baked Mesh Terrain sections cook and load in a Shipping build. Determinism test is Nice tier. | Packaged build loads baked terrain. (Nice: same recipe re-baked twice gives identical heights) |
| 1 | Must | Terrain simulated, calibrated, then baked for the 4×4 km Patch with bounded diorama edge | Baked terrain appears; edge visible, nothing beyond. (Nice: same recipe, same terrain) |
| 2 | Must | Real-data rules applied to terrain; review Seeds 42, 1337, 2026 (Scope.md) | Each rule cites a source; user compares to `Resources/References` |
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
- **Rules and skills:** a Claude rule that terrain randomness comes only from the Seed; a review skill that runs the determinism check (Nice tier).
- **Cards to re-check against this plan:**
  - `pcg-install`: done for the plugin list (core PCG and Mesh Terrain added, PCGPythonInterop marked editor-only). Stage 0 spike and determinism are deferred, see Build order.
  - `claude-rules` and `skills-hooks-research`: add the rules and skills above.
  - `plan-milestones`: still says "10 km²" (already flagged in Scope.md); the build order above should feed M02+.

## Geology research and simulation (M02, M03)

Already specified in `Resources/ProjectBrief.md`; not restated here.
- **M02** researches the Grampians' topology, geology, environment and biome classes.
- **M03** turns that research into rules (tectonic shifts, geological make-up, ancient volcanic and river activity, erosion), uses the rules to generate simulation data, then builds the PCG tools from the rules and data.
- User request (2026-11-12): M02 research should be thorough on how the geology and topography formed over time (tectonics, magma movement, rock variety, river, water and wind erosion). The resulting simulation data is checked against recorded geoscience data, Vicmap elevation and EVC vegetation.
- **Decided (2026-11-17):** the simulation runs offline. Prototype in Python (Landlab, `Tools/.venv`) until it is calibrated against the DEM. Then port to C++ and PCG graphs that generate terrain offline in the editor, in an editor-only module. The Python version stays as the reference the C++ output is compared with. Runtime simulation is Nice.
- Recorded geoscience sources (for example Victorian geology maps, Geoscience Australia) are not yet in the Real-data table. M02 must confirm their licences.

## Open questions

- Do baked Mesh Terrain sections cook and load in a packaged Shipping build, with Nanite and Lumen?
- Is PCG seed handling deterministic across runs and machines? (Nice tier; deferred to M02)
- **How does a simulated heightfield become Mesh Terrain in the editor?** Open (M02 engine research, 2026-11-17). The engine can create only a flat terrain; PCG Write only moves points of terrain that already exists; nothing is exposed to Blueprint, Python or MCP. The heightmap importer (`FHeightmapImporter::Import`, editor module) is the likely route and is untested. Four candidate routes are listed in the engine research doc, all `unverified`. Decided by the author to defer to M03/M04.
- Do Nanite and Lumen work on Mesh Terrain? Epic does not state it.
- Can OpenStreetMap data be used in a shipped app under ODbL?
- Geoscience Australia 5 m DEM: licence CC BY 4.0; **no Grampians coverage** (NoData at every tested point, 2026-11-17), so it cannot cross-check Vicmap 10 m.
- Calibration method: which DEM statistics tune the simulation, which are held back for the check, and the pass tolerance.
- Which dials are exposed, and their ranges. Combinations may give similar terrain (`unverified` here), so ranges need testing.
- Is vegetation scatter baked too, or generated at launch?
- How many recipes ship beyond Seeds 42, 1337 and 2026, and how the HUD presents them.
- Module name and layout for the editor-only terrain code.
- Window: **A (Mount William ridge)**, chosen by the author 2026-11-17 from 10 m Vicmap measurements (4.0% of cells over 45°, median slope 41%). Vicmap DEM downloaded; Grampians clip at `Tools/data/grampians_clip_dem10m.tif`.
