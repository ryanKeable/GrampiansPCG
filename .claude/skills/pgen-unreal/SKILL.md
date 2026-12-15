---
name: pgen-unreal
description: Project conventions for Unreal Engine 5.8 work in PGenAusLandscape, covering PCG graphs, PCG Primitives, landscape and terrain generation, vegetation scatter, and anything done through the unreal MCP server. Use before building or editing PCG graphs, placing or transforming actors, or touching the level.
---

# PGenAusLandscape: Unreal work

Hi. This is the one place for how we work in the editor on this project. Project vocabulary
(terms like Patch, Seed, Scatter, Rule) lives in `Resources/Docs/GLOSSARY.md`; read it rather than
guessing what a word means here. Terms it doesn't define yet (PCG, node, EVC, biome) get a one-clause
definition when first used. Scope and milestones are in `Resources/Docs/Scope.md` and `Resources/Docs/Plan.md`.

## Editing goes through the unreal MCP

Make every editor change through the unreal MCP server. Never hand-edit `.uasset`, `.umap` or
other binary content files, and don't write them from scripts outside the editor; the editor owns
them and a raw write can corrupt the asset or be silently overwritten. C++ in `Source/` and the
docs are ordinary file edits.

Before you tell the author a step is manual or can't be done over MCP, `describe_toolset` every
toolset that could plausibly cover it: Asset, EditorApp, Object and Programmatic, not just the
obvious one. Levels are assets, so create, move, duplicate and save them with the asset tools
(for example moving the Untitled level to its `/Game/...` path, then `save_assets`). When you do
report a real gap, list the toolsets you checked.

The editor handles one tool call at a time on its game thread, so don't fire overlapping calls
at it. Serialize anything that mutates the same asset or level. Long PCG or landscape runs can
outlast the Claude Code tool timeout; if a call times out, check the editor state before retrying
rather than re-issuing the mutation.

A tool call returning doesn't mean the engine is done: Mesh Terrain keeps building after
`load_level`. Before PIE or a height read-back, run `Tools/.venv/Scripts/python Tools/unreal/wait_idle.py`
from the shell; it returns when the build lines stop and the editor's CPU drops.

## PCG: one actor at a time per graph

When pulling a node's output data or executing a graph instance for a given graph, do it for a
single actor, finish, then move to the next. Doing several actors against the same graph at once
can freeze the editor. This is a hard rule from the engine's own PCG toolset header, so treat it
as non-negotiable even when a batch looks tidy.

## Prefer PCG Primitives over hand-wired nodes

The PCGPrimitives plugin ships ready-made subgraphs grouped by verb. For scatter and rule
filtering, reach for these before building bespoke node chains, and ask the PCG toolset to list
what is available instead of trusting this list to stay current.

- Filtering: Filter_Areas_BySize, Filter_AttributeValue, Filter_Points_Overlapping,
  Filter_RandomChoice, Filter_RelativePosition, Filter_Tags
- Placement: Place_Assets_OnAGrid, Place_OnSpline, Place_RadialScatter, Place_Points_AtCenter
- Spawning: Spawn_Assets, Spawn_SplineActor
- Reading the world: Get_ActorData, Get_ActorDataByRef, Trace_Bound_Footprint
- Writing per-point data: Write_Noise, Write_Attribute, Write_Attribute_fromTexture,
  Write_Attribute_fromProjection, Write_DistanceFrom, Write_Tag
- Shaping point sets: Transform_Jitter, Transform_Project, Transform_Align, Transform_Offset,
  Transform_Points_SpatialNoise, Transform_Resample
- Splitting space: Subdivide_Areas_withGrid, Subdivide_Areas_WithRecursiveSplit

Instant graphs (the Instants folder) are one-shot, fire-and-forget actions that leave nothing
behind in the level; use them for quick editor operations, not for content we want to keep.
Complete example graphs live under the Examples folder; read them as patterns, don't copy them.
Epic's own shipped PCG skills are good reading but treat them as read-only examples.

## What the primitives do not do

They place and filter points; they do not sculpt landscape heights. Heightmap writing, DEM and
EVC data reduction, and the determinism check are our own work (C++ and automation tests). Don't
hunt for a primitive that does terrain; there isn't one that we found.

`Write_Noise` appears to take a seed, but we have not confirmed it is exposed or deterministic
across machines (unverified). Don't assume a "same seed, same world" guarantee from it; verify
before relying on it for the seeded-terrain milestone.

## Transforms and pivots

Expect generated placement to go wrong first on pivots, overlaps and orientation, so check those
before declaring a scatter done. Epic's advice is to standardise transform conventions per
project and write them down.

Our conventions (decided 2026-11-12): mesh pivots sit at the bottom-centre so scatter lands on
the ground without offsets; units and axes are Unreal defaults (1 unit = 1 cm, +X forward,
+Z up, uniform scale 1.0 unless a rule says otherwise).

## Verification status

Primitive names were checked against the installed UE 5.8 plugin content. The one-actor rule,
single-threaded editor behaviour and instants intent come from engine headers and research notes,
not from Epic documentation pages (unverified against docs).
