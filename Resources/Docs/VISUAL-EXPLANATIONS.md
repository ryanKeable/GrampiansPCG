# Visual explanations

How to turn a concept into a picture for the author, who learns best visually. `CLAUDE.md` holds the rule (which kinds of context need a visual); this file holds the worked patterns and grows as we meet new concepts. Most concepts will be explored once, so the context types below matter more than the examples.

## Context types

Match the thing you are explaining to a type, then use that type's picture. A concept can have more than one type; draw the one that carries the most meaning first.

| Type | Signal: the thing has... | Picture | Check |
|---|---|---|---|
| Shape | A physical form or place (a fault, a valley, a rock layer, a footprint) | Labelled cross-section or top-down sketch; arrows for forces or movement | Every label names a real part, and the sketch says what is simplified |
| Sequence | An order or change over time (uplift, then erosion, then deposition) | Numbered stages, one small sketch each, plus a timeline with rough dates | Stages are in order and each one says what changed |
| Connection | Parts that affect each other (components, a PCG graph, a food web) | Node and arrow diagram, arrows labelled with what moves | Every part named in the prose is a node |
| Cause and effect | A chain of reasons ("so", "because") | Chain with the reason on each arrow | Each link can be read aloud as a sentence |
| Scale | A size, speed, age or quantity too big or small to picture | Comparison the author can imagine, with the real number beside it | The real number is cited, not rounded away |
| Category | Several kinds of one thing (rock types, plant communities, options) | Table: kind, how it forms or works, what it looks like, where in the Grampians or the project | One row per kind, same columns throughout |
| Hierarchy | Containment or nesting (folders, milestones, a graph inside a graph) | Tree with box-drawing characters | Depth matches the real nesting |

## Always add

- A "so what for the Patch" line: the terrain feature the concept explains and the generation rule it will become. Mark any link not yet researched `unverified`.
- A note on which parts of the picture are simplified or invented.

## Format

The author reads pictures in VS Code with the Markdown Preview Enhanced extension (installed). Chat can't render pictures, so a picture-worthy explanation is saved as a doc and the chat reply gives its project-relative path (not a link; the terminal can't open them) plus a one-line summary.

| Picture | Use | Notes |
|---|---|---|
| Flows, sequences, timelines, trees, cause chains | Mermaid code block | Renders in the preview and lays itself out, so text can't collide |
| Well-known spatial ideas (plate collision, rain shadow, valley stages) | An open-licence diagram, see "Spatial pictures" | Real diagrams are usually better designed than generated ones |
| Simple or project-specific spatial sketches | SVG file in `Resources/Docs/Visuals/`, checked with the render loop below | Mermaid can't draw spatial geometry |
| Categories, comparisons | Markdown table | |
| Diagram types Mermaid can't draw | PlantUML or Graphviz, only if the extension renders them | Graphviz `dot` is not installed here; test one first |
| Quick reply in chat | A table or a short list, with the doc path for the picture | No ASCII art |
| Shareable page | HTML artifact, only when asked | |

Saved explanations go in `Resources/Docs/Explainers/`, one doc per concept, with its SVGs in `Resources/Docs/Visuals/`.

## Mermaid layout

The preview shrinks a wide diagram to fit the pane and cuts off a tall one, so keep diagrams small and close to square.

- Node labels are a short title, about 5 words. Edge labels are about 4 words. Put the detail (methods, citations, numbers) in a numbered table under the diagram, numbered to match the nodes.
- A chain of more than 4 steps wraps into rows: `flowchart TB` with one `subgraph` per row set to `direction LR`. Link the subgraphs to each other, not the nodes inside them; Mermaid drops a subgraph's `direction` when its nodes link outside it.
- Avoid a loop arrow back to an earlier row; it reorders the rows. End on a node that says where to go back to (for example "rerun from step 2").
- Example: the pipeline diagram in `Research/m03-terrain-modelling-2026-11-11--procgen-relief-methods.md`.

## Spatial pictures

Claude is weak at spatial layout (Epic says LLMs struggle with spatial operations, TALK 3:11 in the skills-hooks research). So spatial pictures follow two rules.

**1. Prefer an open-licence diagram.** Look for a public-domain or Creative Commons diagram (for example USGS, Geoscience Australia, Wikimedia Commons). Save it in `Resources/References/` with its source URL and licence, link it from the explainer, and describe or annotate it in words. Only use one whose licence is free or open (brief dependency rule). If none fits, generate an SVG.

**2. Generated SVG goes through a render-and-check loop.**
1. Write the SVG using the style guide below.
2. Render it: `powershell -File .claude/scripts/render-svg.ps1 <svg> <png-out> [width] [height]` (headless Edge, nothing to install). Write the output to the scratchpad, not the repo. The script prints the path of a 480px-wide JPEG (a hook blocks larger images); read that. Check one panel at a time if labels are too small to read.
3. Look at the PNG and check: no text over other text, arrows or lines; no label cut off; every body that is one thing is one continuous shape; each material is clearly a different colour; the labels say what the picture means.
4. Fix and re-render until it passes. After 3 rounds that still fail, stop and tell the author what is wrong.
5. Delete the PNG and JPEG. Say in the reply that you checked a render, not that it looks good: whether it looks good is the author's call.

SVG style guide:
- One idea per panel and about 6 labels or fewer. Split into more panels instead of crowding.
- Panel title sits in its own band at the top, clear of the drawing.
- Labels sit in empty space beside the shape, joined to it by a thin leader line. Never put text on top of a shape's edge, an arrow or another label.
- Keep at least 12 px between any text and anything else. Text is 14 px or larger.
- Arrows sit on the thing that moves. Their labels sit beside them, not under them.
- Each material gets its own distinct colour and a legend (for example crust and mantle must differ clearly).
- Sketches are simplified: say so, and say which parts were invented for clarity.

Keep a diagram to about 12 nodes; split it otherwise. Label every arrow. For a PCG graph, read the real one with the PCG toolset instead of drawing it from memory. Skip the visual when one sentence says it faster.

## Project work

| You are doing this | Use this |
|---|---|
| Giving a plan with 3+ steps, or any step that depends on another | Numbered list plus a dependency flow (Connection) |
| Explaining how 3+ components connect | Component diagram (Connection) |
| Describing data moving through stages (Seed to Patch, DEM to rules) | Left-to-right flow, data named on each arrow (Sequence) |
| Comparing 2+ options on 3+ attributes | Table, one column per option (Category) |
| Showing folders or the milestone tree | Tree (Hierarchy) |

## Worked examples

Add a row when an explanation the author approved turns out to be reusable. Delete or merge rows that stop earning their place. 

| Concept | Types used | What the picture showed |
|---|---|---|
| Plate collision building mountains | Sequence, shape | [Three stacked panels](Visuals/plate-collision.svg): plates approach, crust piles up, range stands with a root. Author-approved after the render loop. |

## Plain-explanation checklist

Applies to every explanation, with or without a picture:

1. Define each Unreal, PCG or geology term in one clause on first use, using `GLOSSARY.md` wording where it exists. If the term isn't there, define it anyway and offer to add it.
2. Say why before how.
3. Use one example from this project or the Grampians.
4. No C++ or equations unless asked, no unexplained acronyms, about 8 sentences or fewer unless asked for more.
