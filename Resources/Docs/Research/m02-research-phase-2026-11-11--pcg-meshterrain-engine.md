# PCG and Mesh Terrain in the 5.8 engine

Read from the installed engine (UE 5.8.4, `C:\Program Files\UE_5.8`). Epic's online docs describe 5.9, so they are secondary and labelled. Paths below are under `Engine\Plugins\` unless stated. Nothing here was run in a Shipping build; that is the M04 spike.

## Summary

- **Mesh Terrain** is the user-facing name of the Mesh Partition plugin (Experimental). The terrain is cut into sections.
- **Creating terrain is editor-only.** The code that makes a new terrain (`FMegaMeshRectangleGenerator::Generate`, the heightmap importer, the Create Rectangle tool) all lives in Editor modules. None of it is a Blueprint/MCP function.
- **PCG does not create terrain.** The PCG nodes only read terrain (Query) and move its existing vertices (Write). The Write node logs "not supported at runtime" in non-editor builds.
- **At runtime the plugin only reads terrain that was baked by an editor or commandlet step, then packaged** (compiled sections). So "PCG builds Mesh Terrain at launch in Shipping" is not supported by the 5.8.4 source I read.
- So Plan.md's Option B, as written, looks blocked. Likely fallbacks: Option A (code-built Landscape), or a custom runtime mesh made in game code (`unverified`).
- **Seed:** PCG derives randomness from integer hashing of the settings seed and the component seed (default 42). That points to repeatable results, but "same Seed same terrain" stays `unverified` until the hash test in M04.
- **Nanite and Lumen:** baked sections are Nanite meshes with Lumen heightfield on. Nothing shows this for terrain built at runtime (`unverified`).

## The node chain

Read from the example graphs through the PCGToolset (read-only MCP) and the plugin content. Files are under `Experimental/PCGPrimitives_MeshPartitionInterop/Content/`.

```mermaid
flowchart LR
    A["Get_MeshTerrain<br/>(Mesh Partition Query)"] -->|surface data| B["Extract_MeshTerrainPoints<br/>(To Point, saves SourcePositions)"]
    B -->|points| C["A point transform<br/>(e.g. Transform_Points_SpatialNoise)"]
    C -->|moved points| D["Write_MeshTerrain<br/>(Mesh Partition Write)"]
    D -->|execution dependency| E["Query again<br/>(returns updated surface)"]
```

- **Get_MeshTerrain** reads a Mesh Partition Query node (`queryType` Intermediate, ray direction 0,0,-1). Graph: `Examples/MeshTerrain/` plus `Primitives/Get/Get_MeshTerrain`; core in `Subgraphs/Get_MeshTerrain_CoreProcess`.
- **Extract_MeshTerrainPoints**: Filter Data (Spatial), To Point, adds a `SourcePositions` attribute (a copy of each position). Read from `Extract_MeshTerrainPoints_CoreProcess`.
- **Transform step**: in `MeshTerrain_Hills` it is `Transform_Points_SpatialNoise` (noise amplitude 3000, 4 distort iterations). Also `Transform_MeshTerrain_Erosion`.
- **Write_MeshTerrain**: Mesh Partition Write moves points from `SourcePositions` to the new positions, then a second Query returns the updated surface. Read from `Write_MeshTerrain_CoreProcess`.
- Node code: `PCGMeshPartitionInterop/Private/Elements/PCGMeshPartitionQuery.cpp`, `PCGMeshPartitionWrite.cpp`.
- Query modes: Base, Intermediate, IntermediateLayer, Final. Source: the plugin skill `Toolsets/PCGToolset/Content/Skills/Skill_PCGMeshPartition.uasset` (text extracted).
- **Key point:** every example graph starts from terrain that already exists in the level. None creates it.

## How terrain gets created

| Route | Where (file:line) | Runs packaged? |
|---|---|---|
| `FMegaMeshRectangleGenerator::Generate` | `Experimental/MeshPartition/Source/MeshPartitionEditor/Private/MeshPartitionRectangleGenerator.cpp:514` (spawns `AMeshPartition` and editor component at 526-537, section modifiers at 574; flat mesh because the height function is null, `GenerateSectionMesh` at 279) | No. Editor module. |
| Create Rectangle tool in Mesh Terrain mode | `MeshPartitionModelingToolset/Private/MeshPartitionCreateMeshTool.cpp:1047-1050` calls the generator | No. Editor module. |
| Heightmap import | `MeshPartitionEditor/Public/MeshPartitionHeightmapImporter.h` (`FHeightmapImporter::Import`) | No. Editor module. Useful later for DEM data. |
| PCG Write node | `PCGMeshPartitionWrite.cpp:72-74, 136-138` (`#if !WITH_EDITOR` logs "not supported at runtime") | No. And it moves vertices, it does not create terrain. |
| Cook-time compiled sections | `WorldPartitionMeshPartitionBuilder.cpp:112, 572` (`-Builder=WorldPartitionMeshPartitionBuilder` commandlet) | Built in the editor/cook. The runtime only reads the result. |

- `AMeshPartition` is `NotPlaceable` (`MeshPartition.h:24`) and its only UFUNCTION is `GetMeshPartitionDefinition` (`:51`). No creation function is exposed to Blueprint, Python or MCP.
- Runtime Query only supports the Final type and reads `ACompiledSection` actors, read-only (`PCGMeshPartitionQuery.cpp:354-374`). The editor path builds previews (`:235-352`).
- Whether a compiled section can be built inside a game build is `unverified`. The compiler is reached through `IMeshPartitionCompilerInterface` in the editor package (`MeshPartitionCompiledSection.cpp:120-170`).

### Options for the M03 toolset (nothing impossible claimed without checks)

Toolsets described over MCP: PCGToolset, PCGSpatialToolset, ObjectTools, ActorTools, SceneTools, AssetTools, EditorAppToolset, ProgrammaticToolset. AgentSkillToolset was listed but not described.
- Result: none of the ones described exposes a call-any-function or console-command tool. So an existing tool cannot run the generator.
- Candidates, all `unverified`:
  1. Duplicate an example level (`L_MeshTerrain_Basic`) with `AssetTools.duplicate` or `SceneTools.create_level_instance`, then edit it.
  2. `ActorTools.add_component` with `UMeshPartitionEditorComponent`.
  3. A small editor-C++ toolset that calls the generator or the heightmap importer (needs an editor restart for a new UFUNCTION). Fits the `create-toolset` skill.
  4. Do it once by hand in Mesh Terrain mode.
- These only help authoring. They do not give runtime terrain.

## Editor-only vs runtime, per module

| Plugin / module | Type | Ships in Shipping? |
|---|---|---|
| MeshPartition / MeshPartition | Runtime | Yes |
| MeshPartition / MeshPartitionCompute | Runtime (PostConfigInit) | Yes |
| MeshPartition / MeshPartitionEditor | Editor | No |
| MeshPartition / MeshPartitionModelingToolset | Editor | No |
| MeshPartition / MeshPartitionEditorUI | Editor | No |
| MeshTerrainMode / MeshTerrainMode | Editor | No |
| PCGMeshPartitionInterop / PCGMeshPartitionInterop | Runtime | Yes (editor dependency only `if Target.bBuildEditor`, its Build.cs) |
| PCGMeshPartitionInterop / PCGMeshPartitionInteropEditor | Editor | No |
| PCG / PCG, PCGCompute | Runtime | Yes |
| PCG / PCGEditor | Editor | No |
| PCGBiomeCore | Runtime | Yes |
| PCGToolset | Editor (allow-list Editor) | No |
| PCGPrimitives, PCGPrimitives_MeshPartitionInterop | Content only, no modules | Content only |
| PCGPythonInterop, PCGGeometryScriptInterop | `unverified` this session (PythonInterop was recorded as Editor-only earlier) | `unverified` |

Source: each `.uplugin` (module lists, e.g. `MeshPartition.uplugin:19-41`). `UMeshPartitionComponent` is described as strippable at cook (`MeshPartitionComponent.h:14-41`).

## Seed and determinism

- Component seed: `int Seed = 42` (`PCG/Source/PCG/Public/PCGComponent.h:314`). Default constant: `PCGValueConstants::DefaultSeed = 42` (`PCGCommon.h:336`).
- A node's seed mixes its own seed with the component's: `UPCGSettings::GetSeed` (`PCGSettings.cpp:723-726`) calls `PCGHelpers::ComputeSeed(Seed, component seed)`.
- `ComputeSeed` is plain integer multiply and XOR with fixed constants (`Private/Helpers/PCGHelpers.cpp:35-53`). Random streams are `FRandomStream(Seed)` (`:55-93`). Integer maths like this normally repeats across machines.
- What could still break repeatability (all `unverified`, not read or tested):
  - float noise nodes (different CPUs or compilers can round differently);
  - GPU nodes (`PCGCompute`);
  - async execution order and the runtime scheduler;
  - nodes using `ComputeSeedFromPosition`, which casts a position to int (`PCGHelpers.cpp`), so tiny float shifts could change it;
  - nodes that do not use the Seed at all.
- **"Same Seed, same terrain" stays `unverified`** until the M04 hash test.

## Nanite and Lumen

- Baked sections are static meshes: `UMeshPartitionStaticMeshComponent` sets `bLumenHeightfield = true` (`MeshPartitionStaticMeshComponent.cpp:9`).
- Nanite is on by default for the compile step: `bUseNanite = true` (`MeshPartitionStaticMeshTransformer.h:213`, `MeshPartitionEditorUtils.cpp:341`). The far-field mesh turns it off (`MeshPartitionFarFieldTransformer.cpp:190`).
- Mesh distance fields are off, `MaxLumenMeshCards = 4`, ray tracing support on (`MeshPartitionEditorUtils.cpp:269-270, 350-351`).
- The virtual-texture fallback mesh is disabled when Nanite is not available (`MeshPartitionCompiledSection.cpp:138-152`).
- Meaning: Nanite and Lumen are designed in for baked terrain. For terrain built at runtime this is `unverified`, because Nanite data is built by the editor/cook step.

## Epic's Unreal Fest talk (second source)

Source: "Introducing Mesh Terrain" (Unreal Fest Chicago 2026, Epic, 47:40). Full transcript: `youtube-QJwTTmNez3k-mesh-terrain-unreal-fest-transcript.md` (auto-captions, so some words are mis-heard). It is a vendor talk, so it says what Epic intends; the source code above is still the evidence. Times in brackets are talk timestamps.

**What it says, in plain terms**

- **Why it exists [0:30-7:30].** Heightmaps only push the ground up or down, so no overhangs, tunnels or floating islands. Epic chose real triangle meshes over voxels (voxels are "a 3D height map" and would need new tools).
- **Three layers of data [15:00-16:30].** Source (base sections plus modifiers) becomes intermediate (an editor preview) becomes runtime (plain Nanite or static meshes, plus collision). Runtime uses ordinary engine systems, no custom terrain code.
- **Modifiers are the tools [19:00-21:30].** Mesh, texture (heightmap), spline, brush, boolean (union, subtract, trim), remesh, noise. All non-destructive. They run in layers like Photoshop; a layer's order decides the result (noise before road, or the road breaks) [21:30-22:30].
- **Weight channels [23:00-24:00].** A per-vertex number you paint (gravel, mud, sand). It becomes a texture per section. The same channel can drive the material and PCG scatter.
- **PCG link [32:00-33:30].** Needs the PCG Mesh Partition Interop plugin. The Mesh Partition Query node reads the terrain plus a painted channel. A Mesh Projection Instance Spawner then scatters rock formations at any angle, with collision.

```mermaid
flowchart LR
    A["Source<br/>base sections + modifiers"] -->|"apply modifiers by layer"| B["Intermediate<br/>editor preview"]
    B -->|"transformers in a pipeline"| C["Runtime data<br/>Nanite or static mesh + collision"]
    C -->|"per-platform packaging"| D["Shipped build"]
    E["Editor build or commandlet"] -.->|"triggers, and you check in the result"| C
```

**Where it backs up what I read in source**

- **Runtime data is built in the editor, not by game code [39:00-40:00].** "We don't build the runtime data at cook, at least at the moment." You trigger it in the editor or with a commandlet, and check the result into source control. Matches the editor-only finding. It also corrects my summary wording: "baked at cook time" should read "baked by an editor or commandlet build step, then packaged".
- **Nanite vs low end [16:00].** High end gets Nanite; mobile and Switch get static-mesh LODs. Fits the Nanite finding.
- **Collision is Chaos triangle mesh [41:00-42:30].** About 59 times bigger than Landscape collision if converted naively; simplification cuts about 90%. Matters for a 4 km Patch.

**What is new**

- **RVT (runtime virtual texturing, a texture cache for many materials) is not in 5.8 for Mesh Terrain [43:30-44:00].** Landscape gets it free; Mesh Terrain needs a proper UV projection, "missed the 5.8 release". The Patch's material plan (Rock Materials card) should not assume RVT.
- **Performance [44:00-45:30].** Epic says on par or better than Landscape on all platforms, tested on live Fortnite data. Their claim, not tested here (`unverified`).
- **Status [45:30-46:30].** Experimental in 5.8. Production-ready is targeted for late 2027. APIs may change in 5.9. Source is on GitHub.
- **Landscape limits [3:00-3:30].** Landscape is comfortable to about 8K by 8K. The Patch (4 km) is well inside that, so Landscape is not blocked by size.
- **Creating terrain.** Start from a flat rectangle, import a heightmap, or convert a static mesh into N by N base sections (their demo: a 1 km mesh into 4 by 4 sections of about 250 m) [25:30-26:30].

**How PCG reads weight channels (checked in 5.8.4 source, not Landscape)**

Files under `Plugins/Experimental/PCGMeshPartitionInterop/Source/PCGMeshPartitionInterop/Private/` unless stated.

- **Read.** The Mesh Partition Query node has a `Channels` list of names (`Data/PCGMeshPartitionData.h:72`, also `PCG_Overridable`). Each name becomes a float attribute on the output points (`Data/PCGMeshPartitionData.cpp:100-108`).
- **Value per point.** The three vertex values of the hit triangle are blended by barycentric weights (`PCGMeshPartitionData.cpp:217-223`). So a point between vertices gets a smooth value, not a stepped one.
- **Scatter.** Those attributes feed ordinary PCG filters and density nodes, so a painted channel can decide where a biome or feature spawns. This matches the talk [32:30-33:30]. I have not run it (`unverified`).
- **Other nodes.** `GetMeshTerrainSectionChannelTextures` outputs the per-section channel textures (`Elements/PCGGetMeshTerrainSectionChannelTextures.h:44-54`). `GetMeshPartitionGrassTypes` and `GetMeshPartitionTexelSizes` exist; I did not read them.
- **Vertex colour in.** The Boolean modifier's channel source is `VertexColor`, `VertexWeight` or `Constant`; for vertex colour you pick R, G, B or A (index 0-3) (`MeshPartitionEditor/Public/Modifiers/MeshPartitionBooleanModifier.h:58-101`). The Mesh Project modifier has the same `VertexColor` source (`MeshPartition/Public/Modifiers/MeshPartitionProjectModifierTypes.h:105-110`).
- **Limits seen.** A channel must already exist in the Mesh Partition definition (the picker lists the definition's channels). Only UV set 0 is exposed to PCG (`PCGMeshPartitionData.cpp:183`, an upstream `#TODO`).

**So what for the Patch**

- The talk gives no route to build Mesh Terrain at launch from a Seed. Everything is authored or built in the editor. Same conclusion as above: Option B as written stays blocked.
- A real option the talk does support: build the Patch in the editor from a Seed, then ship it as baked runtime data. That is "generate at build time", not "generate at launch". Whether the project accepts that is the author's call (placeholder below).
- Modifiers and the noise modifier are authoring tools; nothing here says they are Seed-deterministic. `unverified`.

## M04 spike plan

Goal: prove terrain at launch in a Shipping build, and measure repeatability. Each step becomes an M04 requirement. One agent drives the editor.

1. **Shipping smoke build.** Package the project (Shipping, Windows) with the current plugins. Check: build succeeds. Expect: no missing-module errors for the Editor-type modules.
2. **Baked-terrain control.** Cook a level that holds an editor-created Mesh Terrain with compiled sections. Check: the packaged build shows the terrain. Expect: it renders (proves the runtime read path works).
3. **Runtime Write test.** Run a PCG graph with the Write node in the packaged build. Check: the log. Expect: "not supported at runtime" (confirms the source reading). Record the result either way.
4. **Runtime creation attempt.** Test whether a compiled section can be produced in a packaged game (placeholder: how, `unverified`). Check: terrain exists after launch with no editor. Expect: fail, per source. If it fails, go to step 5.
5. **Fallback prototype.** Build a 4 km heightfield in game code from a Seed (Option A Landscape, or a dynamic mesh). Check: the packaged build shows it at launch. Expect: visible terrain. Record Nanite/Lumen state.
6. **Nanite and Lumen check.** In the packaged build, check Nanite and Lumen are on for the terrain (visualisation modes or stat output). Expect: both active. If not, record what is missing.
7. **Determinism test.** Generate the height data with Seed 42 twice, plus 1337 and 2026. Hash the height array (for example a SHA-256 of the float bytes) and log it. Check: same-Seed hashes equal across two runs, then across two machines. Expect: equal; different Seeds differ. Any mismatch is a finding, not a failure of the spike.
8. **Write up.** Update Plan.md Option B/A decision from the evidence.

## Open questions (placeholders, none guessed)

- Can any cook-time compiled-section build run from a packaged game? `unverified`
- Does a runtime-built mesh get Nanite? `unverified`
- Are PCG noise nodes float-stable across machines? `unverified`
- Does the GPU path (`PCGCompute`) change results? `unverified`
- Which M03 toolset route (1 to 4 above) does the author want?
- Does the author accept Option A if step 4 fails? Awaiting the author.
- Does the author accept "generate in the editor from a Seed, ship baked" as meeting the project goal, or must generation happen at launch? Awaiting the author.
- Module types of PCGPythonInterop and PCGGeometryScriptInterop: `unverified`.

## Proposed edits to other docs (not made)

- Plan.md "Risk (accepted)" and "Open questions": add that source says runtime creation and Write are editor-only; Option A or a custom runtime mesh is the likely path.
- GLOSSARY: "Compiled section" (the cook-baked, Nanite static-mesh piece of Mesh Terrain), "Mesh Partition" = engine name for Mesh Terrain.
