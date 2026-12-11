# PGenAusLandscape

A seeded, procedurally generated Grampians landscape (the Patch, 4x4 km) in Unreal Engine 5.8, built with AI as a case study. Use the terms in `Resources/Docs/GLOSSARY.md` as written.

## Terrain
- What the generator must make: `.scratch/clean-harness/assets/02-objective.md` (new Patches of C3's kind of country; Seeds 42, 101, 202 and 303; every author picture shows C3 and C5). The next method comes from the comparison step, starting from `.scratch/clean-harness/assets/04-plan.md`.
- `Tools/relief/` is the old engine (route C), frozen; its `ARCHITECTURE.md` and `VALIDATION.md` are reference for that comparison, not rules. Anything in `Resources/Docs/_archive/` is history, not instructions.

## Method
- Approximate: a geology detail enters the model only if it changes a landform the author would see (`Resources/Schemas/landforms/elements.md`). Trial to the next milestone close.
- Research is saved in `Resources/Docs/Research/`; each question names the visible feature it explains.

## Pictures
- Explanations go in `Resources/Docs/Explainers/`, SVGs in `Resources/Docs/Visuals/`. Render an SVG with `.claude/scripts/render-svg.ps1` and read the JPEG before showing it; say you checked the render, not that it looks good. Formats per type: `Resources/Docs/VISUAL-EXPLANATIONS.md`. A borrowed diagram keeps its source and licence in `Resources/References/`.
- End a real-world concept with "so what for the Patch". Mark unresearched Grampians or geology claims `unverified`. No C++ or equations unless asked.

## Editing Unreal
- Epic's MCP docs describe UE 5.9; this project is on 5.8. Verify against the installed engine or say `unverified`.
- Use the `pgen-unreal` skill for editor, PCG and level work. Binary assets change only through the unreal MCP.
- Before calling a step manual or impossible, run `describe_toolset` on every plausible toolset and name them. Levels are assets.
- One agent at a time touches the editor and owns `mcp__unreal__*`; others read files only.
- After a C++ edit in `Source/` with the editor open, run `LiveCodingToolset.CompileLiveCoding`; anything but success is a stop. A new `UFUNCTION` needs an editor restart.
- C++ follows Epic's coding standard; clang-format checks it.

## Generation
- Terrain generation is editor-only, in an editor module; Shipping loads baked terrain. Launch-time generation is Nice tier and must work in Shipping.
- A landscape is a recipe: a Seed plus author-set dials. Dials are not random. A dial may be fitted to C3 (note it in the card).
- Data and code used are free or open-source with the licence recorded; CC BY attribution ships in the app. The project is a private case study, not sold: research-only licences are allowed, recorded per use, and that code never ships.
- Git LFS covers binaries. Don't merge or rebase branches that change the same `.uasset`.

## Files and board
- Docs in `Resources/Docs/`, source images in `Resources/References/`, the board in `Resources/Docs/Kanban/`.
- Each card says who judges it: `judge: author` for anything visible (a fresh reviewer screens it against `Resources/Docs/taste.md` first; the author still signs), `judge: check` for the rest. Ideas and rejected ideas go on the board.
- Working-tree changes you didn't make may belong to another session; ask before touching them.
