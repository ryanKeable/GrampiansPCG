---
id: "m02-research-phase-2026-11-11--pcg-biome-techniques"
status: "verified"
priority: "medium"
assignee: null
epic: "m02-research-phase-2026-11-11"
dueDate: null
created: "2026-11-13T00:00:00.000Z"
modified: "2026-11-13T00:00:00.000Z"
labels: ["m02", "wayfinder:research"]
order: "a0Vf"
---
# PCG biome and scatter techniques

Blocked by: none

Research how to place vegetation and rock by rule (elevation, slope, moisture, rock type) in PCG for the Patch, and whether PCGBiomeCore or plain PCG scatter fits better. Read the installed 5.8.4 plugin skills and sample content. Save findings to `Resources/Docs/Research/m02-research-phase-2026-11-11--pcg-biome-techniques.md`.

## Test & pass requirements

1. **Doc and summary.** Check: the research doc exists and opens with a plain-language summary of about 10 lines. Expected: present.
2. **Options table.** Check: the doc compares PCGBiomeCore and plain PCG scatter (and any third option found) on setup effort, runtime generation, Shipping fit, Nanite instance support and fit for EVC-driven rules. Expected: a table, same columns, sources cited.
3. **Rule inputs.** Check: the doc lists which attributes a scatter rule can read in PCG (height, slope, weight channels, point density) and how EVC rules would map onto them. Expected: a Mermaid diagram of data flow; links not yet tested marked `unverified`.
4. **Nanite foliage.** Check: what 5.8 offers for Nanite vegetation and how PCG spawns it. Expected: cited or `unverified`.
5. **Performance.** Check: instance-count and density guidance that bears on the 60 fps target. Expected: numbers cited, or "no official figure".
6. **Licences.** Check: any free vegetation or rock asset source named has its licence. Expected: free or open source only.
7. **So what for the Patch.** Check: closing section. Expected: a recommended scatter approach for M06, flagged as a recommendation for the author.
8. **Open questions.** Check: listed as placeholders. Expected: none guessed.


**Style (author, 2026-11-13).** Written like the Journal: short headings, plain short bullets, casual and simple, no jargon without a one-clause definition. The main body is about one page; a diagram (Mermaid, table or tree) wherever the topic has shape, sequence, connection, cause and effect, scale, category or hierarchy. Detail goes in a tightly kept section below the summary.

## Build notes

Doc: `Resources/Docs/Research/m02-research-phase-2026-11-11--pcg-biome-techniques.md` (2026-11-13).

Did: read the 5.8.4 `.uplugin` files (PCG, PCGBiomeCore, PCGBiomeSample, PCGPrimitives, three interops), PCG headers and `PCGActorHelpers.cpp`, and string-extracted the Biome Core skill text and Biome Core content names from the binary `.uasset` files. Web: Epic Nanite, Assemblies and Dynamic Wind pages (5.9 docs, secondary), Poly Haven licence.

Not verified: nothing run in the editor; Mesh Terrain with the Surface Sampler or Biome Core; launch-time generation in Shipping; Megascans licence; Biome Core graph logic (binary, inferred from names).

Believed passing: 1 to 8. Req 3's Mermaid diagram and req 2's table are present; unverified links are marked.

Recommendation (for the author): plain PCG scatter for M06.