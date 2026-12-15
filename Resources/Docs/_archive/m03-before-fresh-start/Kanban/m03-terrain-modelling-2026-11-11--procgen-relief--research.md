---
id: "m03-terrain-modelling-2026-11-11--procgen-relief--research"
status: "verified"
priority: "high"
assignee: null
epic: "m03-terrain-modelling-2026-11-11"
dueDate: null
created: "2026-11-19T00:00:00.000Z"
modified: "2026-11-19T08:58:59.220Z"
completedAt: null
labels: ["m03", "wayfinder:task"]
order: "b12a"
---
# Research: how relief like this is built and validated elsewhere

Parent: `m03-terrain-modelling-2026-11-11--procgen-relief`. Brief: `Resources/Docs/Handoff/m03-procgen-relief.md`.

Find what other people do, from primary sources (tool docs, GDC talks, papers, code with licences), and list the gaps in our plan.

Questions:
1. **Pipelines:** how terrain tools (Gaea, World Machine, Houdini heightfields, World Creator) and game or film studios build realistic mountain relief: order of steps, base shape, noise types, warping, strata or terraces, erosion types (hydraulic droplet, grid or pipe-model, thermal, flow, deposition).
2. **Layered rock:** methods where hard and soft layers drive cliffs and benches (a cuesta is a hard cap over soft rock). Can our `Tools/forces` layer stack act as the hardness map?
3. **Erosion at 20 m cells over 4 km:** which methods hold up at that scale; known failure modes (comb channels, grid bias, over-smoothing, speckle).
4. **Validation:** how papers and studios check generated terrain against real terrain: which statistics (slope, curvature, spectrum by feature size, drainage, geomorphons, landform classes), and which ones separate good from bad by eye.
5. **Portability:** which methods port to C++ and PCG in an editor module later.

Output: `Resources/Docs/Research/m03-terrain-modelling-2026-11-11--procgen-relief-methods.md`: a plain summary of about 10 lines, a pipeline table, a recommended pipeline (Mermaid, arrows labelled), the gap list, and sources with licences. Mark anything not confirmed from a primary source `unverified`.

## Test & pass requirements
1. Every claim has a link; licences noted for all code.
2. The gap list covers each of the 5 questions.
3. The recommended pipeline names a cited method for each step.

## Build notes

Test (orchestrator, 2026-11-19): 1 pass, every claim links a source or is marked `unverified`; code licences given (FastNoiseLite MIT, Lague MIT, runevision MPL-2.0, fastscapelib GPL-3.0 read-only, Landlab MIT). 2 pass, gaps tagged Q1-Q5. 3 pass, each of the 7 pipeline steps names a method; step 3 rests on unverified sources (Cordonnier 2016) plus ESurf 2019 (read).


Written 2026-11-19. Output: `Resources/Docs/Research/m03-terrain-modelling-2026-11-11--procgen-relief-methods.md` (summary, pipeline table, Mermaid pipeline, gap list A to M plus the brief's 5, sources with licences).

**What I did:** read the brief, parent and this card, `Tools/forces/model.py`, the ridges log, elements.md and the earlier network-first doc; opened the Houdini, Gaea, World Machine, runevision, GRASS, FastNoiseLite, Lague and fastscapelib pages, plus the PTRM, geomorphons, Jakó 2011 and ESurf 2019 papers. No code run; no held-out data opened; no other files edited.

**Answer to Q2:** partly. `Tools/forces` `lookup` gives hard or soft by position and depth, which is the input that Houdini's strata ramp, World Machine's hardness mask and Jakó's hardness factor take. Limits: 2D extruded north, needs the current ground height each round, placeholder thicknesses, untested at 20 m.

**Unverified:** anything from Galin 2019, Cordonnier 2016 and 2017, Mei 2007, Schott 2023, Braun-Willett 2013, Musgrave (paywalled or blocked); World Creator (search snippet only); Gaea/World Machine/World Creator/Houdini base-shape and noise pages not read; the ESurf author name; geomorphon search radius at 20 m; that MFD routing fixes our comb; that the geomorphon histogram separates C3 from iteration 10; the order of steps 3 to 5; cross-machine determinism. The wording of tool-doc facts comes from fetch summaries, not verbatim page reads.

**Self-check against Test & pass:** (1) claims link to a source or are marked unverified; code licences listed (MIT, MPL-2.0, GPL-3.0 reading only, Landlab MIT); (2) gap list covers Q1 (A, B), Q2 (C to F), Q3 (G to I), Q4 (J, J2 and brief 1, 4), Q5 (K to M); (3) each pipeline step names a method, three of which are `unverified` (steps 1's Cordonnier idea, step 3 Cordonnier/Braun, step 4 Mei) because the paper was not opened.
