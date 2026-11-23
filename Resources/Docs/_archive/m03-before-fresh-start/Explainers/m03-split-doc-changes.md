# Doc changes for the M03 split (draft, 2026-11-21, waiting on the author)

**Summary.** M03 splits in two. **M03a:** a Seed 42 relief that the author signs off as looking like C3. It's built in Python, with any method. **M03b:** that relief as Mesh Terrain in the editor, made from a recipe asset. M03b can start now, since the import spike works. Geology is a source of ideas, not a test. Every cited source is a guide. Nothing below is saved yet; approve, change or reject each block.

```mermaid
flowchart LR
  A["M03a: Seed 42 relief (Python)"] -->|"author signs off side-by-side"| H["Heightfield + recipe"]
  S["Spike: heights into Mesh Terrain (verified)"] -->|"import route"| B["M03b: editor module + recipe asset"]
  H -->|"loaded by"| B
  B -->|"baked terrain"| M4["M04: Shipping test"]
```

Simplified: M03b's first cards (editor module, recipe asset) can run alongside M03a on a placeholder heightfield.

## 1. `Resources/ProjectBrief.md`, milestone 03

**Old:** the three bullets (rules traced to the research's three stages; Python base and forces prototype; C++ and PCG tools passing a landform schema).

**New:**
> - 03a: a Seed 42 relief prototyped in Python that the author signs off as looking like the reference window C3; the research is a source of ideas, not a test
> - 03b: C++ and PCG tools that generate that relief as Mesh Terrain in the editor from a recipe (a Seed plus author-set dials)

## 2. `Resources/Docs/Plan.md`

- **Terrain method, first bullet:** "three stages traced to the geology research ... checked against a landform schema" becomes "procedural relief (noise and shape models plus erosion, the common game route) fitted to C3, checked by the author's sign-off of a Seed 42 side-by-side. A landscape is a recipe ..." (the rest unchanged).
- **Real-data pipeline, last paragraph:** "Landform ranges ... are measured on the tuning window C3 only" stays. "The held-out windows ... are scored once, at the end" stays. The checker becomes a diagnostic, not the gate.
- **Geology research and simulation:** add "**Revised (2026-11-21, M03 autopsy):** the forces route is parked. M03a builds procedural relief fitted to C3 (`--procgen-relief`); M03b ports it to the editor. Research is a source of ideas; dials may be fitted to C3."
- **Build order, stage 1 "Check":** add "M03a: author signs off Seed 42 against C3."

## 3. `Resources/Docs/Scope.md`

- **Real-data rule:** "Every generation rule cites a free or open-source data source" becomes "Generation rules draw on free or open-source data; sources are a guide, and a dial may be fitted to the reference. Data used is free or open-source with its licence recorded."
- **Real-data rule, last bullet:** "Every dial range cites a source or is shown as a flagged placeholder" is deleted.
- **Review seeds:** add "Shape work uses Seed 42 only; all three Seeds are used from the final build on (author, 2026-11-19)."

## 4. M03 card

- **Destination** becomes "M03a: the author signs off a Seed 42 side-by-side with C3. M03b: a recipe asset generates that relief as Mesh Terrain in the editor."
- **Cards table:** split into M03a (`--procgen-relief` and its sub-cards) and M03b (11 spike, 12 editor module, 13 PCG graph and recipe asset, the backlog MeshTerrain card). Card 12's "blocked by 16 (author sign-off)" becomes "blocked by 11", so it can start now.
- **Mermaid and Waves:** redrawn for the two halves; the parked forces and erosion cards move under "Parked".
