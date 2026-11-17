---
id: "m02-research-phase-2026-11-11--pcg-meshterrain-engine"
status: "verified"
priority: "medium"
assignee: null
epic: "m02-research-phase-2026-11-11"
dueDate: null
created: "2026-11-13T00:00:00.000Z"
modified: "2026-11-13T00:00:00.000Z"
labels: ["m02", "wayfinder:research"]
order: "a0Ve"
---
# PCG and Mesh Terrain in the 5.8 engine

Blocked by: none

Answer the engine questions M01 deferred, from the installed 5.8.4 engine (`C:\Program Files\UE_5.8`, source, plugin content and example graphs) rather than from 5.9 docs. Read only; no edits to the project or engine. Write the M04 spike plan. Save findings to `Resources/Docs/Research/m02-research-phase-2026-11-11--pcg-meshterrain-engine.md`.

## Test & pass requirements

1. **Doc and summary.** Check: the research doc exists and opens with a plain-language summary of about 10 lines. Expected: present.
2. **Node chain.** Check: the doc names the PCG nodes or primitives that turn PCG output into Mesh Terrain heights, read from the plugin example graphs, with a Mermaid diagram of the chain. Expected: each node names the file it was read from.
3. **Terrain creation route.** Check: the doc says how terrain sections get created (`FMegaMeshRectangleGenerator::Generate`, in `MeshPartitionRectangleGenerator.cpp`, and any other route), whether any of it runs in a packaged build, and the options for the M03 toolset. Expected: source file and line cited; unknowns marked `unverified`.
4. **Runtime and Shipping.** Check: the doc says what in the Mesh Terrain and PCG modules is editor-only or runtime, from `.uplugin` module types and source. Expected: a table per module.
5. **Seed determinism.** Check: how PCG derives randomness from the Seed, and what could break repeatability across runs or machines, from source. Expected: stated; "same Seed same terrain" stays `unverified` until tested.
6. **Nanite and Lumen.** Check: what the source and example content say about Nanite and Lumen on Mesh Terrain. Expected: evidence cited or `unverified`.
7. **M04 spike plan.** Check: a numbered plan to prove runtime terrain in a Shipping build, and a determinism test (hash the generated data). Expected: each step has a check and an expected result, ready to become M04 requirements.
8. **Toolset check.** Check: before the doc says an action is impossible over MCP, `describe_toolset` was run on every plausible toolset and the doc names the ones checked. Expected: named. Only this card may call `mcp__unreal__*`, and only read-only calls.
9. **Open questions.** Check: listed as placeholders. Expected: none guessed.


**Style (author, 2026-11-13).** Written like the Journal: short headings, plain short bullets, casual and simple, no jargon without a one-clause definition. The main body is about one page; a diagram (Mermaid, table or tree) wherever the topic has shape, sequence, connection, cause and effect, scale, category or hierarchy. Detail goes in a tightly kept section below the summary.

## Build notes

- Done: wrote `Resources/Docs/Research/m02-research-phase-2026-11-11--pcg-meshterrain-engine.md` from the installed 5.8.4 source, `.uplugin` files and example graphs (read-only MCP).
- Headline: terrain creation and the PCG Write node are editor-only; runtime only reads cook-baked compiled sections. Option B as written looks unsupported.
- Added 2026-11-13: section "Epic's Unreal Fest talk (second source)" from the transcript `Resources/Docs/Research/youtube-QJwTTmNez3k-mesh-terrain-unreal-fest-transcript.md`. It confirms runtime data is built by the editor or a commandlet, not by game code; new finding: no RVT for Mesh Terrain in 5.8.
- Not verified: any Shipping run; PCG noise/GPU/scheduler determinism; PythonInterop and GeometryScriptInterop module types; AgentSkillToolset (listed, not described); runtime Nanite on non-baked terrain.
- Believed to pass: 1 to 9 (4 has two rows marked `unverified`; 5 and 6 are source-only by design).

(Doc written; status set below.)
## Author ruling (2026-11-17)

Verified on the card's letter. The open question "how does a simulated heightfield become Mesh Terrain in the editor" is NOT answered by this research (four candidate routes, all `unverified`; heightmap importer untested). The author chose to defer it to M03/M04. Recorded in Plan.md open questions.
