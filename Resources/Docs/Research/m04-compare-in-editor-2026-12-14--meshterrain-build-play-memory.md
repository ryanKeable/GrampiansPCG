# Mesh Terrain: build-to-play pipeline and memory (M04, 2026-12-14)

Visible feature it explains: whether the author can walk on the Patch in play mode (PIE), and why the editor runs out of memory first.

Sources read 2026-12-14 (Epic pages are headed "Unreal Engine 5.9 Documentation"; the project is on 5.8, so details may differ, `unverified` for 5.8):
- Epic, Crafting Mesh Terrain: https://dev.epicgames.com/documentation/unreal-engine/crafting-mesh-terrain-in-unreal-engine
- Epic, Mesh Partition Definition: https://dev.epicgames.com/documentation/unreal-engine/mesh-partition-definition-in-unreal-engine
- Forum, WP builders crash with Out of Page File: https://forums.unrealengine.com/t/world-partition-builders-crash-with-out-of-page-file-hasexceededmaxmemory-only-checks-physical-ram-never-commit-charge-affects-all-wp-builders/2731619
- Forum, Mesh terrain workflow for 8k worlds freezes: https://forums.unrealengine.com/t/mesh-terrain-workflow-for-8k-worlds-it-freezes-and-crashes/2739333
- Forum, Mesh Terrain/Mesh Partition 5.8: https://forums.unrealengine.com/t/mesh-terrain-mesh-partition-5-8/2730153
- Epic knowledge base "Introduction to Mesh Terrain" returned no body; not read.

## Q1. What is Epic's pipeline from editing to play?
- Preview sections "are transient and only visible in the editor viewport. You must generate compiled sections to use them with PIE or cooked games." Build: Build menu > "Build Mesh Partitions". Level must be World Partition ("Open World").
- The definition's "Compiled Sections Build Variants" (Name, Max Section Complexity, Transformer Pipeline) make the compiled sections; per-platform entries pick which variants load, with a Default entry used when no platform matches.
- No commandlet, automatic PIE build, way to turn off the editor preview, or region-limited build is documented.
- So for the Patch: what we ran (commandlet builder, then PIE) is the documented pipeline. Nothing is missing from it.

## Q2. Is the memory problem known?
- Epic's pages give no RAM, page file or cache guidance.
- Forum (user diagnosis, no Epic reply): the World Partition builders' memory check looks only at physical RAM, never commit charge, so builds hit "Out of Page File". Suggested fix in the thread: a larger page file. This matches what we saw (commit exhausted while RAM was not).
- Forum: a 4k x 4k Mesh Terrain froze the editor (about 17 GB); 2k x 2k worked. Advice given: Landscape for the main terrain, Mesh Terrain only for overhangs and cliffs.

## So what for the Patch
- No known pipeline fixes the memory cost; the community remedies are a larger page file, smaller terrain, or Landscape.
- The play-check level is a 4 x 14 km strip; only the 4 x 4 km C3 Patch is needed to feel the walk.
