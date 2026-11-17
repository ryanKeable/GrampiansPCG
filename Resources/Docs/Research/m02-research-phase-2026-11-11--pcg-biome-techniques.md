# PCG biome and scatter techniques

Card: `m02-research-phase-2026-11-11--pcg-biome-techniques`. Date: 2026-11-13. Engine read: `C:\Program Files\UE_5.8` (5.8.4).

## Summary (plain language)

- **Question:** how do we put trees, shrubs and rocks on the Patch by rule (height, slope, plant community), and should we use Biome Core or plain PCG scatter?
- **Short answer:** plain PCG scatter. A graph of about six standard nodes does the job, and every rule maps straight onto one node.
- **Why not Biome Core:** it is built for hand-painted biome volumes (a box you place in the level), and its own tools are Experimental. Its simple filters only know density and height, not slope. It brings a lot of setup (five asset types) for rules we already want to write ourselves.
- **Rule inputs:** a point (a spot where something may spawn) carries a height, a surface direction, a density number and any attribute we add. Slope comes from the surface direction. A trap: PCG's point "Steepness" is not slope. It is how soft the point's edge is.
- **Nanite:** PCG's mesh spawner already treats Nanite meshes correctly (it avoids the slower instancing type). Nanite foliage (the new voxel/assembly kind) is Experimental and Epic says to be careful shipping it.
- **Speed:** Epic gives no frame-rate figure for scatter. The only hard number is a Nanite cap of 16 million instances. We must measure on the Patch.
- **Free assets:** Poly Haven (CC0) is the safe pick. Megascans licence terms for shipping were unclear, so it is left out for now.
- **Not yet tested here:** nothing was run. No graph was built, and I did not touch the editor this wave. Every "works on Mesh Terrain" claim is `unverified`.

So what for the Patch: build M06 as one plain PCG scatter graph per plant group. Details below. This is a recommendation for the author.

## The main picture

How an EVC rule becomes trees on the ground. EVC (Ecological Vegetation Class) is the Victorian vegetation map. Reduced offline to numbers (Plan.md), it ships as a small table. The dotted arrow is `unverified`; nothing in this diagram has been run.

```mermaid
flowchart LR
    E[EVC map, offline] -->|reduced to a table: class per height and slope band| T[Rule table]
    T -->|min and max height, max slope, species weights| G[Scatter graph]
    S[Seed] -->|random source for scatter| G
    M[Terrain surface] -->|height, surface direction| P[Points]
    P -->|Density, Position Z, custom attributes| G
    G -->|keep or drop points by rule| F[Filtered points]
    F -->|weighted mesh pick per point| N[Static Mesh Spawner]
    N -->|Nanite instances| W[Patch]
    M -.->|unverified: can the sampler read Mesh Terrain| P
```

Simplified: the real graph has more nodes (self-pruning, noise). The "can the sampler read Mesh Terrain" link is the main risk, see Open questions.

## Options table

| | A. Plain PCG scatter | B. Biome Core | C. Biome Core runtime ground scatter (GPU) |
|---|---|---|---|
| What it is | A PCG graph: Surface Sampler, filters, Static Mesh Spawner | Epic's data-driven biome system on top of PCG | A GPU path inside Biome Core for dense small plants near the camera |
| Setup effort | Low. One graph, about 6 nodes (my estimate; the smoke-test samples are 2 to 4 nodes each) | High. Five asset types plus two actors; the Epic skill says duplicate from the sample and never edit originals (Skill_PCGBiomeCore, "BEFORE YOU DO ANYTHING") | High, plus GPU graph assets |
| Runtime generation | Yes: PCG module is `Runtime` (`PCG.uplugin`); launch-time trigger `unverified` (Plan.md) | Yes: module `Runtime` (`PCGBiomeCore.uplugin`) | Yes, "Biome Core Runtime" (secondary source, older research doc) |
| Shipping fit | Core PCG is not marked Experimental in `PCG.uplugin` | Plugin is `IsExperimentalVersion: true`; Shipping build objects exist in the install under `Intermediate\Build\Win64\x64\UnrealGame\Shipping\PCGBiomeCore`, which shows it compiles, not that it works | Same plugin, same flag |
| Nanite instances | Yes. Spawner swaps HISM for ISM on Nanite meshes (`PCGActorHelpers.cpp` lines 139 to 155) | Unverified: uses its own spawn graphs (`BiomeCore_Spawning`), binary, not read | Sample uses separate `GPURuntime` mesh variants, so likely special setup (`unverified`) |
| Fit for EVC rules | Direct: one rule row is one filter plus one weight list | Partial. `BiomeDefinition` (name, colour, priority) looks like an EVC class, but the simple filter has only density and height, and slope is a separate generator toggle | Slope density min/max exists; needs Landscape or a height render target (`unverified` on Mesh Terrain) |

Sources for the table: `.uplugin` files and source files named above; filter fields read from strings in `BiomeAsset_FilterOptions.uasset` (DensityMin, DensityMax, HeightMin, HeightMax only); slope toggles from strings in `TPL_BiomeCore_Generator_Advanced.uasset` (EnableSlopeMasking, SlopeMaskLow, SlopeMaskHigh) and `GroundScatterGeneratorGraphGPU.uasset` (SlopeDensityMin, SlopeDensityMax). These are strings pulled from binary assets, so the field meanings are inferred from names.

## Detail

### What a scatter rule can read (requirement 3)

- **Position Z:** the point's height. Filter with an attribute range. Source: Biome Core's own filter has HeightMin and HeightMax (strings above); for plain PCG the Attribute Filter node lives in `Elements\PCGAttributeFilter.h` (not read in detail, so the range options are `unverified`).
- **Surface direction (normal) to slope:** the Normal To Density node compares each point's direction to an axis you set, with Offset and Strength (`PCGNormalToDensity.h` lines 50 to 63). Flat ground gives high density, cliffs give low. That is how a "maximum slope" rule becomes a density, then a Density Filter. Exact wiring `unverified`.
- **Density:** a 0 to 1 number on every point. The Surface Sampler sets it, filters can change it (`PCGSurfaceSampler.h`).
- **Point count:** `PointsPerSquaredMeter`, default 0.1, and `Looseness` (`PCGSurfaceSampler.h` lines 134 to 143).
- **Weight channels:** per-vertex values on Mesh Terrain that can be painted or written by PCG (Mesh Terrain page, secondary, from `pcg-landscape-5.8.md` Q1). This is where a precomputed EVC class could live. Not tested.
- **Custom attributes:** any named value on a point, for example an EVC class id. Standard PCG; the spawner can also override mesh settings from an attribute (`PCGStaticMeshSpawner.h` lines 93 to 97).
- **Warning, Steepness is not slope:** `PointSteepness` "establishes how hard or soft that volume will be", a 0 to 1 edge softness (`PCGSurfaceSampler.h` lines 155 to 161). Do not use it for terrain slope.
- **Seed:** the Surface Sampler uses the Seed (`UseSeed() returns true`, line 124). That fits Scope.md: scatter may vary on its own random source.

EVC rule mapping, per plant group (offline numbers, my proposal): min height, max height, max slope, species weights. They become: attribute range filter on Position Z, Normal To Density plus density filter, and weights on the mesh entries (`FPCGMeshSelectorWeightedEntry` has an integer `Weight`, `PCGMeshSelectorWeighted.h` lines 24 to 39).

### Nanite foliage (requirement 4)

- **Rock and trees as plain Nanite meshes:** the spawner turns HISM into ISM for Nanite meshes because Nanite inside HISM is "potentially less efficient" (`PCGActorHelpers.cpp` lines 141 to 155). The switch is on by default (`bAllowDescriptorChanges`, `PCGStaticMeshSpawner.h` line 81). Secondary check: Epic's Nanite page lists ISM, HISM and the foliage painter as supported, and says Nanite supports Opaque and Masked materials but not Translucent (https://dev.epicgames.com/documentation/unreal-engine/nanite-virtualized-geometry-in-unreal-engine, 5.9 docs, secondary).
- **Nanite Foliage (voxel and assemblies):** needs the experimental Nanite Foliage project setting and Shader Model 6. Dynamic Wind says "use caution when shipping with it" (https://dev.epicgames.com/documentation/unreal-engine/dynamic-wind-for-nanite-foliage-in-unreal-engine, 5.9 docs, secondary).
- **Nanite Assemblies:** one tree is a base plus many small instanced parts, much lighter per instance. Epic's Witcher 4 example: 500k instances of dozens of tree variants (https://dev.epicgames.com/documentation/unreal-engine/nanite-assemblies, 5.9 docs, secondary). The PCG link plugin `PCGNaniteAssembliesInterop` has an `Editor` module only (`.uplugin`), so assemblies are authored in the editor, not built at launch.
- **Procedural Vegetation Editor:** builds Nanite-ready plants on PCG. Experimental, off by default; the docs say 5.7 assets will not open in 5.8 (secondary, via search summary, `unverified` in detail).
- **How the 5.8 install spawns Nanite on the GPU:** `UPCGProceduralISMComponent` writes instance data straight to the GPU scene and has a Nanite scene-proxy hook (`PCGProceduralISMComponent.h` lines 32 and 125). Whether the Static Mesh Spawner uses it by default: `unverified`.
- **Not claimed:** that any of this works on Mesh Terrain. Epic's page is silent on that (Plan.md open questions).

### Performance (requirement 5)

| Fact | Number | Source |
|---|---|---|
| Nanite instance cap, streamed-in instances only | 16 million | Nanite page, 5.9 docs, secondary |
| Epic fps guidance for scatter density | "No official figure." Epic says to measure triangles per mesh and instance count per content and hardware | same page |
| Epic Nanite Assemblies example | 500k instances of tree variants | Assemblies page, secondary |
| Scale of the Patch at default density (my arithmetic) | 16 km2 is 16,000,000 m2. At 0.1 points per m2 that is 1.6 million points. At 1 per m2 it is 16 million, the whole Nanite cap | `PCGSurfaceSampler.h` line 135 plus Scope.md |

- A vendor blog claims shadows, not instance count, often cost most under dense foliage, and that Nanite foliage with World Position Offset hurts under virtual shadow maps. Low trust, not Epic: https://www.strayspark.studio/blog/ue57-nanite-foliage-vs-hism-vs-pcg-benchmark . Forum reports of game-thread slowdowns exist for 5.7.2 Nanite foliage (`unverified`, single users).
- Verdict: no official fps number exists. Density must be tuned during M09's benchmark flight. Plan.md already says this.

### Free vegetation and rock sources (requirement 6)

| Source | Licence | Notes |
|---|---|---|
| Poly Haven models and textures | CC0, no attribution needed, commercial use and shipping allowed (https://polyhaven.com/license) | Safe. Whether it has Australian-looking trees: `unverified` |
| Megascans via Fab | Not confirmed. Search results only (forum posts, a news item), no Epic licence text read | Left out until the licence is read from Epic. `unverified` |
| Procedural Vegetation Editor | It ships with the engine; we make the plants ourselves, no outside licence | Experimental |

### Biome Core, what it actually is

- Pieces, from the Epic skill text inside `Skill_PCGBiomeCore.uasset`: BiomeDefinition (what a biome is), BiomeAsset (what spawns), BiomeGenerator (where), BiomeFilter (orchestrator), and `BP_PCGBiomeVolume` (a box). Sample biomes are priority numbers, lower wins.
- Skill rules that matter to us: never scale the actors; `heightMin` defaults to 100 and silently drops every point near ground zero; generators using the sample samplers return zero points silently without a Landscape; for no-Landscape use `EnableWorldRayHitQuery` and a solid surface to hit (`Skill_PCGBiomeCoreRefinement`, Phases 2C to 2E). Mesh Terrain is neither a Landscape nor known to be hit by those rays: `unverified`.
- The examples cover 256 m boxes ("Single 256m: boxExtent 15000..."). Covering 4 km: `unverified`.
- The skills are binary assets; text came from reading strings out of the files, not from the editor.

## So what for the Patch (recommendation for the author)

- **Recommend:** plain PCG scatter for M06, one graph per plant group (for example open woodland, heath, rock outcrop). Each graph: Surface Sampler, Position Z range filter, slope density filter, weighted Static Mesh Spawner. Rule numbers come from the EVC table. Reasons: fewest moving parts, no Experimental dependency, rules map one to one, and it reads cleanly for the Journal.
- **Do not take on Biome Core now.** Reconsider only if we want painted biome volumes or blended edges between communities, and only after a spike on Mesh Terrain.
- **Use plain Nanite meshes first** (Poly Haven CC0 rock and tree models). Treat Nanite Foliage and Assemblies as an optional upgrade after the benchmark, because they are Experimental.
- **First spike (small, before M06):** a surface sampler on the Mesh Terrain output, plus a count check. It settles the main risk in one go.
- **Rule for every number:** each EVC band cites the DataVic EVC record (CC BY 4.0, per Plan.md); attribution ships in the app.

## Open questions (placeholders, none guessed)

1. Can PCG's Surface Sampler read Mesh Terrain output, and does it give correct surface directions? (needs the editor)
2. Does scatter at launch need runtime generation mode, or can one Generate call at startup do it in Shipping? (Plan.md open question)
3. Which Nanite foliage setting, if any, does the author want to risk shipping (Experimental)?
4. Is Megascans/Fab content allowed under the project's "free or open source" rule? Epic's licence text must be read.
5. Does the author want painted biome blending (which would favour Biome Core), or are slope and height bands enough?
6. What are the actual EVC classes on the Patch? (M02 data-sources card)

## What I did not verify

- Nothing ran in the editor. No Biome Core sample level was opened.
- Binary assets were read as strings only, so Biome Core graph logic is inferred.
- Epic web pages are the 5.9 docs (secondary). Blogs and forums are low trust and flagged.
