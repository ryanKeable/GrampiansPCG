# PGenAusLandscape

A seeded, procedurally generated Grampians landscape (the Patch, 4x4 km) in Unreal Engine 5.8, built with AI as a case study. The author is learning Unreal and C++ and relies on you to review your own work. Terms are defined in `Resources/Docs/GLOSSARY.md`; use them as written and don't invent synonyms.

## Explain visually, in plain terms

The author is a visual learner, so lead with a picture, then add prose. This covers project work (plans, architecture, data flow) and real-world concepts you research or teach, such as tectonics, erosion, volcanism and river formation.

Use a visual when the thing you are explaining has any of these:
- Shape: a physical form or place. Draw a labelled cross-section or top-down sketch.
- Sequence: change over time. Draw numbered stages and a timeline.
- Connection: parts that affect each other. Draw nodes and labelled arrows.
- Cause and effect: a chain of reasons. Draw a chain with "so" or "because" on each arrow.
- Scale: a size, speed or age too big or small to picture. Give a comparison the author can imagine, with the real number beside it.
- Category: several kinds of one thing. Use a table.
- Hierarchy: nesting. Draw a tree.

- Match a new concept to these types even when `Resources/Docs/VISUAL-EXPLANATIONS.md` has no entry for it. That file holds the picture for each type, the format to use, and worked examples. Read it before you explain.
- Chat can't render pictures. Save the explanation in `Resources/Docs/Explainers/` (Mermaid for flows and sequences, SVG in `Resources/Docs/Visuals/` for cross-sections and anything spatial), then give the author the project-relative path and a one-line summary. Don't draw ASCII art.
- Spatial pictures: prefer an open-licence diagram (source and licence kept in `Resources/References/`). If you generate an SVG, render it with `.claude/scripts/render-svg.ps1`, read the JPEG it prints, and fix overlaps and unreadable labels before showing it. Rules are in `VISUAL-EXPLANATIONS.md`. Say you checked a render, not that it looks good; that is the author's call.
- If a concept you explained should be reusable, offer to add it to that file.
- End each real-world concept with a "so what for the Patch" line: the terrain feature it explains and the generation rule it will become. Mark any factual claim about the Grampians or geology that you haven't researched `unverified`, anywhere in the explanation.
- Say which parts of a picture are simplified or invented.
- Skip the visual for a single fact, a yes/no, or two steps or fewer. If you skip one, say why in one line.
- Define each term in one clause on first use, say why before how, and use no C++ or equations unless asked.

## Read before you plan or ask

- Before planning or writing a doc, read these in full, with no `head` or line limits: `Resources/ProjectBrief.md`, `Resources/Docs/Scope.md`, `Resources/Docs/Plan.md`, the milestone card, and its sibling cards.
- If you only read part of a file, say "partial, lines X-Y" instead of "I read it".
- Search these docs before you ask the author a question. Ask only what they don't answer.

## Check your own work

- End each task with the check you ran and its output. Mark anything you didn't verify as `unverified`.
- Epic's MCP docs describe UE 5.9. This project is on 5.8, so verify behaviour against the installed 5.8 engine or label it `unverified`.
- Plan with `mattpocock-skills:grilling`. Research with `mattpocock-skills:research` and save the result in `Resources/Docs/Research/`.
- Write every doc for the author, not another agent. Research docs, Journal entries and the Autopsy start with a plain-language summary of about 10 lines (what we found, what it means for the Patch; a picture where the visual rules apply). Detail goes below it, kept tight. Applies to new docs; existing ones are left as they are. Put this in every research, journal and autopsy brief.

## Editing Unreal

- Use the `pgen-unreal` skill for all editor, PCG and level work. It holds the conventions, so they aren't repeated here.
- Edit `.uasset` and `.umap` files only through the unreal MCP. `.claude/hooks/asset-guard.cjs` blocks direct writes, and `asset-snapshot.cjs` backs assets up before MCP writes.
- Before you tell the author a step is manual or impossible over MCP, run `describe_toolset` on every toolset that could plausibly cover it, not just the obvious one. Treat levels as assets. Say which toolsets you checked.
- Only one agent per wave touches the editor. Put `mcp__unreal__*` in that agent's `Owns:` list. Other agents read files only.
- After you edit C++ in `Source/` with the editor open, run `LiveCodingToolset.CompileLiveCoding`. Treat anything other than success as a stop. A new `UFUNCTION` needs an editor restart.
- Follow Epic's C++ coding standard for C++. Skills for it are in `.claude/skills/ue-cpp-*`.

## Generation rules

- Terrain randomness comes only from the Seed. Scatter may use its own random source. Don't claim the same Seed gives the same terrain on every machine; that is still `unverified`.
- Terrain generation code is editor-only and lives in an editor module; the Shipping build must load the baked terrain. Editor-only plugins (for example `PCGPythonInterop`) are for authoring. Anything that generates at launch is Nice tier and must work in Shipping.
- A landscape is a recipe: a Seed (random starting detail) plus author-set dials (erosion amount, tectonic force and direction, rock hardness and others). Dials are not random.
- Every generation rule cites a free or open-source data source and its licence. Reject a rule number with no citation. CC BY attribution ships inside the app.
- Git LFS covers binary assets. Don't merge or rebase branches that change the same `.uasset`.

## Project files

- Docs go in `Resources/Docs/`, source images in `Resources/References/` and saved explanations in `Resources/Docs/Explainers/` (neither exists yet; make each when the first file arrives).
- The Kanban board is `Resources/Docs/Kanban/`. A card's frontmatter `status:` is the only truth. Statuses in use: `backlog`, `in-progress`, `ready-to-test`, `verified`.
- Sub-task cards are named `<parent-id>--<task>.md`.
- An agent that finishes a card's work sets that card's `status:` to `ready-to-test`, and writes its Build notes first. It never sets `verified` unless the author asked it to test the card.
- The orchestrator sets up the card's test, runs it, and sets `verified` only when the requirements pass. With no orchestrator, the author verifies, or an agent they asked to test the card does. This overrides `~/.claude/ORCHESTRATION.md`, which says only the orchestrator edits `status:`.
- A card that needs the author's judgement of look and feel stays `ready-to-test` until they rule on it.
- If the working tree has changes you didn't make, another session may own them. Ask before touching them.
