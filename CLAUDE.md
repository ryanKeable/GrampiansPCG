# PGenAusLandscape

A seeded, procedurally generated Grampians landscape (the Patch, 4x4 km) in Unreal Engine 5.8, built with AI as a case study. Use the terms in `Resources/Docs/GLOSSARY.md` as written.

## Terrain
- What the generator makes: "What the generator makes" in `Resources/Docs/Kanban/m03n-terrain-by-forms-2026-12-11.md`. How: `Resources/Docs/method-objective.md` (the author's words; it wins over any plan, card or rule).
- `_archive/` and `Resources/Docs/_archive/` are history: don't read, cite or compare against them unless the author asks.

## Method
- Approximate: a geology detail enters the model only if it changes a form the author would see. Trial to the next milestone close.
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
