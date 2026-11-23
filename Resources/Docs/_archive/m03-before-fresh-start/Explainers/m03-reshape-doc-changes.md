# Doc changes after the M03 reshape grill (applied 2026-11-19, author approved all blocks)

**Summary.** These are the edits to the top-level docs that the reshape grill (2026-11-19, decisions in the M03 card) calls for. Nothing here is saved to those docs yet; the author approves, changes or rejects each block. The change in one line: M03 no longer calibrates a physics sim to match statistics. It builds terrain in three stages traced to the research (base, forces, erosion), tries the base and forces stages in Python as pictures first, then builds them as Unreal tools, and checks the result against landforms measured from the real DEM.

```mermaid
flowchart LR
  B["1 Base: flat layers (Python)"] -->|"layer stack"| F["2 Forces: thrust, fold, tilt (Python pictures)"]
  F -->|"author signs off pictures"| U["Port to Unreal editor module (C++)"]
  H["Spike: heights into Mesh Terrain"] -->|"import route"| U
  F -->|"rock at each point"| E["3 Erosion after modest uplift (method chosen after pictures)"]
  E -->|"heights"| L["Landform check (schema from DEM)"]
  U -->|"Mesh Terrain in editor"| L
  L -->|"pass, plus author's look"| D["M03 done"]
```

Simplified: where erosion runs (Python or Unreal) is not decided yet, so stage 3 is drawn without a side.

## 1. `Resources/ProjectBrief.md`, milestone 03

**Old:**
> - classify terrain modelling as a set of rules based on research (tectonic shifts, geological make up, ancient volcanic/river activity, erosion)
> - build an offline simulation of those forces and calibrate it against the Vicmap DEM (Python prototype first)
> - port the calibrated simulation to C++ and PCG graphs that generate terrain offline in the editor; a landscape is a recipe (a Seed plus author-set dials such as erosion amount and tectonic force)

**New:**
> - classify terrain modelling as rules traced to the research's three stages: base (flat river-laid layers), forces (thrust stacking, folding, west tilt) and erosion after a modest late uplift
> - prototype the base and forces stages in Python as geometric deformation with readable dials, checked by the author as pictures
> - build them as C++ and PCG tools that generate Mesh Terrain in the editor from a recipe (a Seed plus author-set dials); the result passes a landform schema measured from the Vicmap DEM and the author's look at Review shots

And the note under it: "...revised on 2026-11-17 to match the offline-simulation decision" gains "; M03 revised again on 2026-11-19 (reshape grill: three-stage model, landform schema)."

## 2. `Resources/Docs/Scope.md`

**Generator, old:** "The simulation behind it is calibrated against the Vicmap DEM."
**New:** "Its output is checked against landform ranges measured from the Vicmap DEM (the landform schema), with one DEM window held out for a final check."

**Real-data rule, old:** "The DEM is the calibration target for the terrain simulation; every dial range cites the calibration report."
**New:** "The DEM supplies the landform schema's ranges (tuning windows) and a held-out check window. Every dial range cites a source or is shown as a flagged placeholder."

## 3. `Resources/Docs/Plan.md`

**Terrain method, first bullet, old:** "The 4×4 km heightfield comes from an **offline simulation** of the forces that formed the Grampians, per the geology research. Its parameters are **calibrated against DEM statistics** to give the Grampians setting."
**New:** "The 4×4 km heightfield comes from **three stages traced to the geology research**: a flat base stack of layers, **geometric deformation** of that stack (thrust repeats, folds, west tilt), and **erosion** after a modest late uplift. The result is checked against a **landform schema** measured from the DEM, and the author's Review shots."
(The rest of the bullet, recipe and Seed, stays.)

**Real-data pipeline, the paragraph starting "The DEM is both the calibration target and the check", new text:**
"The DEM is both the **source of landform ranges** and the **check**, kept apart by script inputs. Landform ranges (cuesta ridge shape, band spacing, slopes and others, see `Resources/Schemas/landforms/`) are measured on the tuning window C3 only. The held-out windows (A, C2, C4, C5 = window B, C6) are scored once, at the end. A generated heightfield, exported from Unreal, is checked against the schema by a Python checker. Revised 2026-11-19 (reshape grill); the earlier statistics calibration is frozen with the Landlab sim."

**Geology research and simulation, after the "Decided (2026-11-17)" bullet, add:**
"- **Revised (2026-11-19, reshape grill):** the Landlab sim is frozen as a reference. Base and forces stages are prototyped in Python as geometry (`Tools/forces/`), checked by the author as pictures, then built in the editor module. The erosion method is chosen after those pictures. Why: `Explainers/m03-research-to-model-drift.md`."

**Open questions, add:**
"- How rock layers are stored in Unreal (decided at port time).
- Erosion method for stage 3 (after the stage 2 pictures)."

## 4. M03 card (`Kanban/m03-terrain-modelling-2026-11-11.md`)

- **From the brief:** the three bullets replaced with the new brief text above.
- **Destination, new:** "A recipe (Seed plus dials) generates Mesh Terrain in the editor that passes the landform schema (ranges from the tuning windows, scored once on the held-out windows) and the author's look at fixed Review shots. The Python sim is not a target to match. Baking and the Shipping test are M04."
- **Cards table:** add 14 deformation-research (done), 15 late-uplift (done), 16 forces-slice, 17 landform-list. Cards 7, 9 and 10 marked "frozen". Card 12 blocked by 11 and 16 (author sign-off). A stage 3 erosion card and a landform checker card are added after the pictures.
- **Mermaid and Waves:** redrawn to match the picture above. Wave 1: 11 (editor), 16, 17 in parallel.
- **Not yet specified:** remove grid resolution and step count, flexure, deposition and K values (frozen or settled); add rock storage in Unreal, erosion method, fine-detail pass.
- **Out of scope:** the line "Editing Plan.md or Scope.md, except the calibration decision in card 7" becomes "except the reshape edits the author approved on <date>".
