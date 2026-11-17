# PCG for a seeded 4x4 km Grampians Patch (UE 5.8) - research

Date: 2026-11-12. Method: Epic docs pages fetched via web tools. No local engine install was found (searched C:, D:, E: for UE_5.x), so no .uplugin or source was read. Epic's GitHub source was not accessed. Many dev.epicgames.com pages returned only a table of contents, so plugin descriptions below come from the search-index snippets of those pages. Several docs pages now sit in the 5.9 doc set (today is after 5.9). Anything not tied to a 5.8 page is flagged.

## Q1. What can PCG generate in 5.8, and what do the six plugins do?

Summary: PCG's core strength is scattering and spawning (points, meshes, ISM, actors). In 5.8, terrain is a separate Experimental system, Mesh Terrain / Mesh Partition, which Epic says is designed to work with PCG. The six enabled plugins are mostly Experimental building blocks, not a ready-made "generate a Landscape" button. Classic Landscape (heightmap) is not shown to be creatable by PCG in these sources.

Findings:
- 5.8 release headline for PCG: non-destructive manual editing of generated output and streamlined graph workflows. Mesh Terrain is described as experimental and "designed to work natively with PCG" for large environments. Sources: https://forums.unrealengine.com/t/unreal-engine-5-8-released/2729274 , https://80.lv/articles/unreal-engine-5-8-is-out-today-with-big-optimization-improvements-and-mesh-terrain/ , https://dev.epicgames.com/documentation/unreal-engine/unreal-engine-5-8-release-notes (page body did not render for me; only found via search snippets).
- Mesh Terrain page: status Experimental, "use caution when shipping with it". Not limited to heightfields (overhangs, tunnels, cliffs), variable resolution, stackable non-destructive modifiers. Weight channels (vertex attributes baked to a Texture2DArray for compiled sections) can be painted or injected by modifiers or PCG. "Compiled sections are for runtime only"; preview sections are editor-only. Source: https://dev.epicgames.com/documentation/unreal-engine/mesh-terrain-in-unreal-engine
- Required Mesh Terrain plugins (search snippet): MeshPartition, MeshPartitionWater, PCG MeshPartition Interop, Mesh Terrain Mode. Source: https://dev.epicgames.com/documentation/unreal-engine/accessing-mesh-terrain-in-unreal-engine
- Per plugin (API plugin-index descriptions, via search snippets only):
  - PCGPrimitives: "library of PCG Primitives and Examples Library for World Building", experimental, depends on core PCG. Primitive data types such as UPCGPrimitiveData wrap primitive components. https://dev.epicgames.com/documentation/unreal-engine/API/PluginIndex/PCGPrimitives
  - PCGPrimitives_MeshPartitionInterop: extra primitives/examples library for the Mesh Partition system. Page body unread (TOC only). https://dev.epicgames.com/documentation/unreal-engine/API/PluginIndex/PCGPrimitives_MeshPartitionInter-
  - PCGBiomeCore: data-driven biome generation with a fixed pipeline: Biome volume -> biome assets -> generators (root points) -> filter graphs -> recursive transform graphs (child points) -> local and global graphs. Includes "Biome Core Runtime" (separate component/graph for GPU runtime generation of detailed assets around the camera). Experimental, "cautious about shipping with them". https://dev.epicgames.com/documentation/unreal-engine/procedural-content-generation-pcg-biome-core-and-sample-plugins-glossary-in-unreal-engine (this page is in the 5.9 doc set).
  - PCGBiomeSample: showcase level, data assets and graphs demonstrating Biome Core. Same page. Sample content, not for shipping as-is.
  - PCGToolset: Python API lists it as a toolset for building/modifying PCG graphs; plugin page body unread. Whether it is editor-only is UNVERIFIED (page TOC lists "Editor-only or runtime" but I could not read it). https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/PCGToolset
  - PCGPythonInterop: "extra plugin for PCG interacting with the Editor Python Interpreter", Editor category, module PCGPythonInteropEditor (Execute Python Script / Python Data Processor nodes). Editor Python means it cannot run in a Shipping build. https://dev.epicgames.com/documentation/unreal-engine/API/PluginIndex/PCGPythonInterop
- Also seen in API index, not enabled: PCGFastGeoInterop ("runtime spawning of primitives using FastGeo components") and PCGGeometryScriptInterop. https://dev.epicgames.com/documentation/unreal-engine/API/PluginIndex/PCGFastGeoInterop

Verified vs unverified:
- Verified: Mesh Terrain Experimental; PCG interops with it via weight channels; Biome Core/Sample Experimental; PythonInterop is editor-side.
- Unverified: exact PCG nodes that create Mesh Partition geometry/heightfield from PCG; whether PCGPrimitives can emit terrain; PCGToolset runtime/editor scope; plugin descriptions of Primitives/MeshPartitionInterop beyond the one-line index text. Read the .uplugin files in a real 5.8 install to settle.

## Q2. Runtime generation in Shipping

Summary: PCG has a runtime generation scheduler designed for packaged games. It generates around "generation sources" (usually the player/camera) with per-grid-size radii, which suits streaming a big world but not "generate all 16 km2 at launch". Seed determinism is not documented on the pages I could read. Mesh Terrain runtime creation is not confirmed.

Findings:
- Modes: non-partitioned (default), partitioned, hierarchical (HiGen), runtime. Runtime is "available in-editor, PIE, and standalone builds"; the page does not name Shipping explicitly. Set the graph's Generation Trigger to "Generate at Runtime". Hierarchical requires partitioned components; runtime is "most effective when paired with" HiGen. Source: https://dev.epicgames.com/documentation/unreal-engine/using-pcg-generation-modes-in-unreal-engine
- Runtime HiGen creates grid cells from streaming sources or PCG generation sources using the per-grid-size Generation Radius set in graph settings. Source: https://dev.epicgames.com/documentation/unreal-engine/runtime-hierarchical-generation
- Scheduler defaults (CVars): `pcg.RuntimeGeneration.NumGeneratingComponents` 16 parallel; `pcg.FrameTime` 16.667 ms budget; `pcg.RuntimeGeneration.BasePoolSize` 100 partition actors; `FramesBetweenGraphSchedules` 0. Scheduling is ordered by distance and view direction, with optional frustum culling. Same generation-modes page; scheduler API: https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/PCG/FPCGRuntimeGenScheduler
- Perf pitfall: passing data from a large grid to a small grid can duplicate points; use Cull Points Outside Actor Bounds. Same page.
- Trigger at launch (non-runtime): PCG components expose Generate (blueprint/C++ `UPCGComponent::Generate`) - not covered by the pages I read; UNVERIFIED in detail. Pattern: spawn a PCG volume/actor with the graph at BeginPlay and call Generate, or use GenerateAtRuntime and add a generation source.
- Seed: the PCG component has a Seed, and graph nodes use it for randomness (general PCG knowledge, NOT verified on a fetched 5.8 page). Epic's modes page "does not discuss random seeds or determinism". Cross-platform float determinism and scheduler-order independence are UNVERIFIED. For "same Seed = identical terrain", treat as something to test, or generate terrain from your own deterministic code.
- Mesh Terrain at runtime in a packaged build: a 5.8 forum thread asks exactly this; no Epic reply, one user says no. Editor-only preview sections vs runtime compiled sections is documented, but runtime authoring is not. https://forums.unrealengine.com/t/does-5-8-mesh-terrain-support-creation-of-a-terrain-at-runtime-in-a-packaged-build/2730244/1 . Same release thread: a user reports ~1 min load for a 16K Mesh Terrain level (unverified, anecdotal), and "water plugins don't work with it".
- 16 km2 cost: no official figures found. Needs profiling.

Verified vs unverified:
- Verified: modes, CVars/defaults, trigger setting, scheduler, HiGen requirement.
- Unverified: Shipping explicitly, seed determinism, launch-time trigger API, Mesh Terrain runtime creation, cost for 16 km2.

## Q3. Nanite / Lumen

Summary: Nanite and Lumen both work with static meshes and instances in general. Nanite Landscape needs data built in the editor (or at cook), which clashes with terrain generated in a packaged game. Mesh Terrain compat with Nanite/Lumen is not stated by Epic's page I read.

Findings:
- Nanite Landscape: build via the landscape Nanite "Build Data" step; if Nanite data is out of date the editor renders without Nanite and "the game builds the out-of-date data during cooking". Non-Nanite data is still kept for RVT and water, so both sets sit in memory. Skirt option for seams. CVars `Landscape.RenderNanite`, `Landscape.Nanite.LiveRebuildOnModification` (experimental). Source: https://dev.epicgames.com/documentation/unreal-engine/using-nanite-with-landscapes-in-unreal-engine
- Runtime rebuild: `ULandscapeSubsystem::BuildNanite` exists in the API (https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Landscape/ULandscapeSubsystem/BuildNanite); a forum report says calling `UpdateNaniteRepresentation` at runtime made the landscape vanish (single-user, UNVERIFIED): https://forums.unrealengine.com/t/nanite-landscape-falls-back-to-non-nanite-in-uncooked-game-standalone-nanite-components-removed-on-postload-due-to-content-id-mismatch/2849865
- Ray tracing / Lumen: forum discussion says full Nanite landscape is stored on disk and ray tracing uses a separate classic landscape proxy (extra memory). UNVERIFIED (forum): https://forums.unrealengine.com/t/questions-on-nanite-landscape-ray-tracing-proxy-design-and-static-mesh-generation/2720550
- Instances: release thread mentions Nanite Voxel Foliage and Procedural Vegetation Editor producing "Nanite-ready vegetation" (not detailed). PCG Static Mesh Spawner (ISM/HISM) with Nanite meshes is standard UE practice; not verified on a fetched page. FastGeo/Primitives paths: UNVERIFIED.
- Mesh Terrain: forum user reports Lumen shadow artifacts (Fab listing, third party). Not verified. Epic page silent on Nanite/Lumen.
- Lumen Lite is new in 5.8 (up to 2x faster than Lumen High Quality, per release thread) - relevant to the 60 fps target. https://forums.unrealengine.com/t/unreal-engine-5-8-released/2729274

Verified vs unverified:
- Verified: Landscape Nanite is built at editor/cook time; non-Nanite data retained.
- Unverified: runtime Nanite landscape build, Mesh Terrain with Nanite/Lumen, any frame-rate numbers.

## Q4. Free Grampians data

Summary: Victoria publishes the 10 m DEM and EVC layers under CC BY 4.0, which permits redistribution/adaptation with attribution. Safer plan: preprocess to a derived heightmap/data asset offline and ship that, with credits. A seeded procedural terrain would use the data only as reference/statistics (or not at all).

Findings:
- Vicmap Elevation DEM 10 m: CC BY 4.0; formats ECW, GeoTIFF, JPEG, JPEG 2000, TIFF (Cloud-optimised GeoTIFF / ASCII grid per Land Vic); 10 m cells, horizontal accuracy 12.5 m, vertical 5 m or better; dataset updated 10/11/2026. https://discover.data.vic.gov.au/dataset/e28c6ecb-b2f7-4fe1-99df-e1d7e89d0dc0 . Attribution wording (State of Victoria / DTP) should be copied from the record; the DataVic page itself gave no explicit string.
- Land Vic notes some project-specific LiDAR DEMs are CC BY-NC 4.0 (found on ELVIS), so check each tile. https://www.land.vic.gov.au/maps-and-spatial/spatial-data/vicmap-catalogue/vicmap-elevation (direct fetch got 403; content via search snippet).
- Geoscience Australia ELVIS: GA states most ELVIS data is CC BY; national 5 m LiDAR DEM is CC BY 4.0 but Grampians coverage not verified. https://www.ga.gov.au/scientific-topics/national-location-information/digital-elevation-data
- Native Vegetation Modelled 2005 EVC (with Bioregional Conservation Status): CC BY 4.0 on DataVic (older data.gov.au resource pages say CC BY 3.0 AU); SHP, GDB, TAB; derived layer, not current. https://discover.data.vic.gov.au/dataset/native-vegetation-modelled-2005-ecological-vegetation-classes-with-bioregional-conservation-sta
- OpenStreetMap: ODbL; credit required; adaptations of the database must be shared under ODbL. Share-alike risk for a shipped app: the "produced work" rules are not on the copyright page. Either avoid OSM in the shipped data or read the OSMF produced-work guidance. https://www.openstreetmap.org/copyright (I am not a lawyer).
- Not checked: Victorian LiDAR tile coverage of Grampians, Landsat/Sentinel, SRTM, Geoscience Australia 1-second DEM licences.
- Redistribution in a shipped app: CC BY 4.0 allows it with attribution and a licence link, and derivative works are allowed (my reading of CC BY 4.0; not legal advice). Coat of Arms/branding excluded.

Verified vs unverified:
- Verified: licences above on the named records.
- Unverified: ELVIS tile-level licence for the Grampians; attribution exact string; legal reading of ODbL for a game.

## Recommendation options

A. PCG scatter only on a code-built or editor-built Landscape (recommended starting point)
- Terrain: deterministic noise/erosion in C++ from a Seed -> heightmap -> Landscape (or a pre-baked Landscape, if per-seed terrain is not required).
- Vegetation via PCG with HiGen + runtime generation.
- Pros: avoids Experimental Mesh Terrain; PCG scatter is the best-documented part. Seed determinism is under your own control.
- Cons: runtime Landscape creation and Nanite Landscape build are poorly supported (Q3), so Nanite terrain may fall back to non-Nanite; tests needed.

B. Mesh Terrain / Mesh Partition + PCG for terrain and scatter
- Pros: Epic's intended PCG-native terrain; non-heightfield features.
- Cons: Experimental, "caution when shipping", runtime creation in a packaged build unconfirmed, reported slow loads, no water, Nanite/Lumen stance unstated.
- Only choose after a quick spike building the project in Shipping.

C. Static baked terrain per Seed shipped as assets
- Pre-generate for a fixed set of seeds in editor; fully supports Nanite Landscape and Lumen. Breaks "generated at launch".

Suggested next steps (cheap spikes): (1) Install 5.8 and read the six .uplugin files and node lists; (2) Shipping smoke test of GenerateAtRuntime scatter on a Landscape; (3) test seed determinism by hashing output across two runs/machines; (4) try Mesh Terrain runtime compile in a packaged build; (5) profile at 1440p with Lumen Lite.
