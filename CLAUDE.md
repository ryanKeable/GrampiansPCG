# PGenAusLandscape

A seeded, procedurally generated Grampians landscape (the Patch, 4x4 km) in Unreal Engine 5.8, built with AI as a case study. The author is learning Unreal and C++ and relies on you to review your own work. Use the terms in `Resources/Docs/GLOSSARY.md` as written.

## How the global working method applies here

- M03 terrain follows `Resources/Docs/Handoff/m03-fresh-start-brief.md` (2026-11-23). Anything in `Resources/Docs/_archive/` is history, not instructions.
- The Grampians generator (`Tools/relief/`) follows `Tools/relief/ARCHITECTURE.md`: layer contracts, guardrails, and two gates (freeze the measures first, then one landform per run with author sign-off). Read it before touching `macro.py`, `quilt.py` or `generator.py`. For the generator it replaces the "unattended" line below.
- Terrain runs unattended as the brief's calibration loop sets out: stages are not gated on author sign-off; the author reviews the top-20 contact sheet after a batch. Seed 42 only until it works.
- The author's standing rulings sit at the top of the active card; copy them into every handoff.
- Terrain methods start from what games and terrain tools usually do (`Resources/Docs/Explainers/m03-terrain-approaches.md`).
- Approximate: a geology detail enters the model only if it changes a landform the author would see (`Resources/Schemas/landforms/elements.md`).
- Research uses `mattpocock-skills:research`, saved in `Resources/Docs/Research/`. Each question names the visible feature it explains ("why is the east face steep?"). The plan doesn't override a research doc's recommendation without saying why. Grilling uses `mattpocock-skills:grilling`.
- Before planning, read the card, the files it links and `Resources/Docs/Plan.md`; check sibling cards by their `status:`. Say "partial, lines X-Y" for a partial read.
- Research docs, Journal entries and Autopsies open with a plain summary of about 10 lines. Put this in their briefs.

## Pictures

- Explanations go in `Resources/Docs/Explainers/`, SVGs in `Resources/Docs/Visuals/`. Render an SVG with `.claude/scripts/render-svg.ps1` and read the JPEG before showing it; say you checked the render, not that it looks good. Formats per type: `Resources/Docs/VISUAL-EXPLANATIONS.md`. A borrowed diagram keeps its source and licence in `Resources/References/`.
- End a real-world concept with "so what for the Patch": the feature it explains and the rule it becomes. Mark unresearched Grampians or geology claims `unverified`. No C++ or equations unless asked.

## Check your own work

- End each task with the check you ran and its output; mark the rest `unverified`.
- Epic's MCP docs describe UE 5.9; this project is on 5.8. Verify against the installed engine or say `unverified`.

## Editing Unreal

- Use the `pgen-unreal` skill for editor, PCG and level work.
- Edit `.uasset` and `.umap` only through the unreal MCP; hooks block direct writes and snapshot before MCP writes.
- Before calling a step manual or impossible, run `describe_toolset` on every plausible toolset and name them. Levels are assets.
- One agent per wave touches the editor and owns `mcp__unreal__*`; others read files only.
- After a C++ edit in `Source/` with the editor open, run `LiveCodingToolset.CompileLiveCoding`; anything but success is a stop. A new `UFUNCTION` needs an editor restart.
- Epic's C++ coding standard; skills in `.claude/skills/ue-cpp-*`.

## Generation rules

- Terrain randomness comes only from the Seed; scatter may use its own. Same Seed, same terrain on every machine is `unverified`.
- Terrain generation is editor-only, in an editor module; Shipping loads baked terrain. Launch-time generation is Nice tier and must work in Shipping.
- A landscape is a recipe: a Seed plus author-set dials. Dials are not random.
- Sources guide the rules; a dial may be fitted to C3 (note it in Build notes). Data and code used are free or open-source with the licence recorded; CC BY attribution ships in the app.
- Git LFS covers binaries. Don't merge or rebase branches that change the same `.uasset`.

## Files and Kanban

- Docs in `Resources/Docs/`, source images in `Resources/References/`. The board is `Resources/Docs/Kanban/`; sub-task cards are `<parent-id>--<task>.md`.
- Frontmatter `status:` is the only truth: `backlog`, `in-progress`, `ready-to-test`, `verified`.
- Finishing a card: write Build notes, set `ready-to-test`. Never set `verified` unless asked to test the card.
- The orchestrator tests and sets `verified`; with none, the author or an agent they ask. Overrides `~/.claude/ORCHESTRATION.md`.
- Look-and-feel cards stay `ready-to-test` until the author rules.
- Working-tree changes you didn't make may belong to another session; ask before touching them.
