# Proposed edits to Plan.md, Scope.md and CLAUDE.md (M03 approach)

Status: **applied 2026-11-17 after the author approved** ("yes apply the edits"). Edits made to `Plan.md`, `Scope.md` and the project `CLAUDE.md`. The wording below is the proposal as drafted; the files are the current text.

## Summary

- M03 builds terrain by **simulating the forces that shaped the Grampians** (uplift, tilt, river, water and wind erosion), then **calibrating the simulation against the real height map (DEM)**. The result is a "Grampians setting".
- A landscape is a **recipe**: a Seed (random starting detail) plus **dials** (erosion amount, tectonic force and direction, rock hardness and so on). Other landscapes are other recipes. The dials are set by the author, not drawn at random.
- Work order: prototype in **Python** (Landlab, `Tools/.venv`), calibrate, then **port to C++ and PCG graphs** that generate terrain **offline in the editor**. The Python version stays as the reference the C++ is compared with.
- The app **ships baked terrain for a small fixed set of recipes** (first pass: Seeds 42, 1337 and 2026). The HUD picks among them. Generating a new Patch at launch from a typed Seed becomes Nice tier.
- That moves Option B's authoring into the editor, which fits what the engine research found (Mesh Terrain is written in the editor; runtime reads baked sections). The M04 spike now tests baked terrain in Shipping, not runtime creation.
- It also means three existing lines no longer hold: `Scope.md` "generation runs at app launch", the Must item "seed entry", and `CLAUDE.md` "launch-time generation must work in Shipping". Edits below.

```mermaid
flowchart LR
    DEM[Real DEM numbers] -->|tune parameters to match| CAL[Grampians setting]
    CAL -->|author moves dials| REC[Recipe: Seed + dials]
    SEED[Seed: random start detail] --> REC
    REC -->|C++ and PCG, in the editor| BAKE[Baked terrain per recipe]
    BAKE -->|cooked into| APP[Windows app]
    APP -->|HUD picks one| PATCH[Patch on screen]
```

Simplified: many dials, not three. Whether vegetation scatter is baked too is open (Q-C).

## Plan.md

**1. Terrain method (replace the first two bullets).**
"The 4×4 km heightfield comes from an **offline simulation** of the forces that formed the Grampians, per the geology research. Its parameters are **calibrated against DEM statistics** to give the Grampians setting. A landscape is a **recipe**: a Seed (random starting detail only) plus dial values (erosion amount, tectonic force and direction, rock hardness and others). Dials are set by the author and stored with the Seed. The shipped app loads baked terrain. Generating at launch from a typed Seed is Nice tier."

**2. Real-data pipeline (add one paragraph under the table).**
"The DEM is both the **calibration target** and the **check**. The data used to tune and the data used to check are kept separate. Which statistics and areas fall on which side, and the tolerance, are decided when the calibration method is designed (Q-A)."

**3. Geology research and simulation (replace 'Fit with this plan').**
"**Decided (2026-11-17):** the simulation runs offline. Prototype in Python (Landlab, `Tools/.venv`) until it is calibrated. Then port to C++ and PCG graphs that generate terrain offline in the editor. The Python version stays as the reference the C++ output is compared with. Runtime simulation is Nice."

**4. PCG approach, Generation timing and Build order (rewrite to match).**
- Options table: authoring is Option B (PCG feeding Mesh Terrain in the editor). Delivery is Option C (baked per recipe). Option C's old verdict "Rejected: breaks generation at launch" is replaced by "Chosen for delivery; launch-time generation is Nice".
- Generation timing: "Terrain is generated in the editor and baked. At launch the app loads baked terrain. Performance is measured on the loaded Patch."
- Stage 0 spike: "Packaged Shipping build **cooks and loads** baked Mesh Terrain sections" (not "creates terrain at launch").
- Stage 1 check: "Baked terrain appears; edge visible, nothing beyond."
- Stage 5 check: "A recipe chosen in the HUD loads that baked Patch."

**5. Option B note (add under 'Risk').**
"Research finding, not decided: engine research (`m02-research-phase-2026-11-11--pcg-meshterrain-engine`) found that terrain creation and the PCG write node are editor-only in 5.8.4 and that runtime only reads cook-baked sections. Runtime creation as originally written looks unsupported. Editor-built, baked terrain looks supported. The M04 spike decides; fallback is Option A."

**6. Open questions (remove and add).**
- Remove: "Does the M03 simulation run offline and ship as rule numbers, or drive terrain at launch?" (answered).
- Remove: "Can Mesh Terrain be created at runtime in a packaged Shipping build?" Replace with: "Do baked Mesh Terrain sections cook and load in a Shipping build, with Nanite and Lumen?"
- Edit: the HUD 'seed entry' question is answered by Scope edit 2 below.
- Add the placeholders in the last section.

## Scope.md

1. **Generator.** Replace "Generation runs at app launch. There is no load-time limit." with: "Terrain is generated offline in the editor from a recipe (Seed plus dials) and baked into the app. The app loads baked terrain at launch. Generating a new Patch at launch is Nice tier."
2. **Tiers.** Must: "minimal HUD (seed entry, quit)" becomes "minimal HUD (pick a baked recipe, quit)". Nice: add "launch-time generation from a typed Seed".
3. **Seeds.** "Deterministic Seeds" stays Nice, reworded as "the same recipe re-bakes to the same terrain". Review shots are repeatable now, because baked terrain does not change. Replace the sentence saying review Seeds only give repeatable shots once deterministic Seeds work.
4. **Real-data rule.** Add: "The DEM is the calibration target for the terrain simulation; every dial range cites the calibration report."

## CLAUDE.md (project)

Replace "Launch-time generation must work in a Shipping build." with: "Terrain generation code is editor-only and lives in an editor module; the Shipping build must load the baked terrain. Anything that generates at launch is Nice tier and must work in Shipping." Keep "Terrain randomness comes only from the Seed": the Seed is the only random input; dials are author-set.

## Placeholders (none guessed)

- **Q-A.** Which DEM statistics tune the simulation, which are held back, and the pass tolerance. Decided when the calibration method exists.
- **Q-B.** Which dials are exposed and their ranges. Decided after calibration, and the effect of combinations on the result needs testing (general landscape-model caveat, `unverified` for this project).
- **Q-C.** Is vegetation scatter baked too, or generated at launch? `Scope.md` says scatter may vary between runs.
- **Q-D.** How many recipes ship beyond 42, 1337 and 2026, and how the HUD presents them.
- **Q-E.** Module name and layout for the editor-only terrain code.
- **Q-F.** Window (A, B or C) and the DEM order via Vicmap DataShare; provisional window A.
- **Q-G.** "Nothing ships" is read as licence-only; the Windows app stays the deliverable (author confirmed 2026-11-17).

## Not covered

- Edits to `ProjectBrief.md` (its "10 km²" figure is stale, already flagged).
- The data-sources proposals for the Real-data table (in `m02-research-phase-2026-11-11--grampians-data-sources.md`).
