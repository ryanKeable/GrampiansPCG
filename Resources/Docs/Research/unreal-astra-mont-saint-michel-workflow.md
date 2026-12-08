# Workflow ideas: Epic's Mont-Saint-Michel PCG build

**Summary.** Quentin Marmier (Technical Art Director, Epic) built a hill-town level in UE with GPT-6 Astra.
The AI did not make the scene. It built the tools: five PCG tools (Road, Platform, Stairs, Building, Wall) that work alongside Mesh Terrain.
He then designed the town by hand inside Unreal, moving a walkway and regenerating only that piece.
His layout came from a 2D vector map (first from OpenStreetMap, later drawn by the AI), and the map's paths became splines that drive the PCG tools.
The spline approach suits his town because built things are deterministic: a spline *is* the design intent.
It suits the Patch less, because our landforms come from process (uplift, faulting, erosion), not from drawn lines.
Two ideas carry over: (1) the AI builds the generator and the author tunes the result, which we already do; (2) Mesh Terrain modifiers can make local, non-destructive edits on top of the generated terrain, for tracks, pads and author fixes.
His advice: "Give it more to do than you think it can."

Source: X Article by @UnrealEngine, 24 Nov 2026, https://x.com/UnrealEngine/status/2124911349775868138 (read 2026-11-24). The images are Epic's and are not copied here.

## His workflow

| Step | What he did |
|---|---|
| 1. Turn obstacles into tools | Used OSM for the layout. Its heights were poor, so he built controls that set platform heights and reuse the OSM splines to shape Mesh Terrain. |
| 2. Reusable PCG collection | Five PCG tools that share surface heights and connections, using modular instanced Nanite assets (the City Sample approach). |
| 3. Rules, then new towns | Pulled out spatial rules (roads wind uphill, buildings sit on terraces, stairs join levels). The AI drew a vector map following them, and PCG built the level in about 2 h. |
| 4. Design at player scale | Edit a piece, regenerate the affected pieces, then play. No AI remodel or Blender pass in the loop. |
| 5. Detail | Facade grammar, roof variants, procedural materials, and generated modules refined with generative AI. |

What each tool does, from his slides:

- **Road:** routes and paths.
- **Platform:** a usable terrace. Its Mesh Terrain Modifier uses the same source spline to level the ground beneath it. Dials seen: Falloff Distance, Plateau Distance, Blend Mode Min, Max Z Distance, Edge Falloff Curve.
- **Stairs:** link a start surface and an end surface. Move a target, regenerate, and the stair adapts. Each tread is a Nanite instance.
- **Building:** shape grammar.
- **Wall:** follows a boundary surface (part above it, part below), adds coping, and leaves openings where routes connect.

## What carries over to the Patch

| Idea | Use on the Patch | When |
|---|---|---|
| AI builds tools; author tunes results | Already our split (`Tools/relief/`, author judges pictures). | Now |
| Layout as a cheap 2D layer, 3D built from it | Our macro layer already pins crest and scarp lines to C3 as data. No spline tool needed. | Done in effect |
| Spline modifier grades ground under a feature | Fire tracks, car park, campsite pad, lookout. The terrain stays generated, and the modifier cuts into it. | Scatter/dressing, after bake |
| Non-destructive modifier layers | Author fixes (flatten a spot, soften a cut) without touching the Seed's recipe. Layer order matters (see the Mesh Terrain research below). | Later |
| Connected pieces (stairs know their ends, walls open at routes) | Walking tracks that follow the baked terrain and know their trailheads. | Nice tier |

**Not for us:** drawing the landforms themselves with splines. A Grampians cuesta (a ridge with a steep face on one side and a long gentle dip slope on the other) comes from bedding and erosion. Drawing it as a spline would replace the generator rather than feed it.

## Checks

- Mesh Terrain is in UE 5.8.4 as the Experimental Mesh Partition plugin, and it has spline modifiers: see `m02-research-phase-2026-11-11--pcg-meshterrain-engine.md` (lines 7, 110, 132).
- I have not checked whether his platform modifier's dials (Plateau Distance, Blend Mode Min) exist under those names in 5.8. `unverified`.
- His screenshot shows the warning "MeshPartition: the transformer pipeline is temporarily disabled". He may be on a newer build than ours. `unverified`.
