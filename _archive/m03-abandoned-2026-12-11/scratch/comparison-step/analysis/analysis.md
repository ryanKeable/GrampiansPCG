# Comparison step, part C: the analysis

Done by the launching session while tests 15 and 16 ran, 2026-12-11. Read-only on `Tools/relief/`. One run: `dead_code_trace.py` (below). Everything else is from the record, cited by path. My own readings are marked "my reading".

## 1. What made forms 1-5 pass ("tools in concert, unpacked")

The author, 02 Q7: "if tools in concert was part of the process that produced the great results in 1-5 that shouldnt be dropped but unpacked and reapplied".

What passed, from the record (`Retro/m03-2026-12-08/02-handoffs.md` §1): E1 m2 try 3, 2a try 1, form 3 m3 try 6, form 4 m2 try 2, the quilt's local pick try 1, form 5 try 2. "Passed" means the discrepancies named were fixed, not that the shape is right (`taste.md`, "Not added").

Unpacked, the "tools in concert" are two kinds of thing. One kind is about the shapes, the other about the process.

| What worked (`Retro/m03-lessons.md`) | Kind | Reapply? | Evidence it mattered |
|---|---|---|---|
| 6. Soft, single, Seed-placed shapes (E1 m2, form 3 m3, the E2 teardrop) | Shape | **Yes: the core of any new engine** | Every form that passed used them. 02-handoffs §4: combs and ribs were fixed by "Seed-drawn discrete features with uneven gaps"; the stamped look by "rounded profiles, tapers, prominence-based height" |
| Failure 16: periodic or row-wise shapes keep coming back | Shape (what to avoid) | Yes, as a ban: no single periodic phase shared by many features | 02-handoffs §4 root cause: "one periodic phase (`sin`, `u`) for many features"; ladders from "grid-snapped crest x"; E-W bars from "row-wise ops (`_crest_shift`)" |
| Failure 22: one height dial can't fit every Seed; prominence above the col works | Shape | Yes: size features by a measure of the Seed's own ground (prominence, cliff height), not by absolute dials | Form 5 t1 failed on it, t2 passed with it (02-handoffs §1) |
| 7. Local add-ons pass in 1-2 tries; forms that reshape shared ground take 4-7 | Shape and engine | **Yes: the engine should make most features local add-ons** | 02-handoffs §1 "Trend": tries follow coupling, not time |
| 5. One landform per run, plus locality tests | Process | Yes | The f6 change maps are blank south of y 2300-2800 |
| 8. Locality checks in the data gate | Process | Yes, as a diagnostic | Caught form 4 t1's Patch-wide re-pick, which the picture missed |
| 2. A fresh visual gate, 20 m, blurred vs blurred | Process | Yes (already the project's judge) | It decided every pass from 11-30 on |
| 3. The builder never grades its own test | Process | Yes (claim-review) | Fresh reviewers failed L1 t1, A2, W1, the export contract |
| 4. Cause check first | Process | Yes | Found the blur eating the tongues, the gully fade making pits, the snapped crest x, `_crest_shift` |
| 1. Route C itself, macro plus quilt | Engine | **Partly**: see section 2 | Forms 1-5 passed in it. The quilt's re-picks moved ground far from a change (failures 13-15), partly because of the freeze rule that ruling 30 lifted. Failure 20 and `02-handoffs` l.125 say the pick did not drive texture |
| 9. Resuming the same builder across tries | Process | Optional | Kept context; no outcome measured |

So what for the Patch, my reading (not a test): the part that made forms 1-5 pass is mostly the shape rule (soft, single, Seed-placed, sized by the Seed's own ground, no shared periodic phase), and the process around it. The record cuts the other way too. Forms 3 and 4 passed only after engine patches: the quilt freeze was lifted (ruling 30), then came the pick-old patches and the local pick (02-handoffs). And tries follow coupling, which is a property of the engine. So the engine wasn't neutral: it set how hard each form was.

## 2. 04's plan against the old engine

04 says the country looks made by "composition along feature lines": one cross-section family swept along the crest line, the valley swept along **its own** line, then placed features and generic texture (`04-plan.md`, Summary and "One process or several"). Route C is from `Tools/relief/ARCHITECTURE.md` and `macro.py`'s header.

| Feature (02's "keeps") | 04: what made it | Route C: how it is built | Same or different |
|---|---|---|---|
| Dip slope, cuesta, east cliff, east rise | A cross-section family swept along the crest line (D1: 4 shapes from the neighbours rebuild C3) | A swept profile too, but derived from tilted strata: `forces.lookup` gives each cell a bed height, "beds repeat every ridge_spacing_m across strike, one cuesta per cycle" (`macro.py` l.6-8) | **Same family.** Route C's profile comes from a geology model, 04's from the neighbours' shapes |
| Valley pitching south, S-creek | Its own line at its own bearing, pulling away from the crest by about 1.3 km across C3 | "The thalweg is its own line, one x per row" (`macro.py` l.621), but it is built from the face's toe line: the smoothed toe, plus the apron wedge, plus a two-sine meander (stream 8, l.629-630) and the R1 squiggle (stream 16, l.647). T1 turns it with the crest: "crest, face, toe and thalweg all turn alike" (l.547) | **Partly coupled.** Its bends are its own, but its base position follows the crest's toe. 04's valley pulls away from the crest by about 1.3 km across C3; in route C that pull comes only from the apron wedge's two dials |
| Crest breaking into peaks and saddles, summit near the north | Irregular placement along the crest (CV 0.68, median 400 m) | Saddles from `_lobes` along the warped strike coordinate; the summit (form 6) as a block added to the crest height | **Different in coupling.** Form 6 failed four ways: the per-row crest shift re-rolled the range; "the crest is the face's lip", so moving it moved the face (ruling 36); dome; mesa (rulings 35-38) |
| Dip valleys, irregular and splayed | Placed with a minimum gap (CV 0.28-0.51) | Form 3 m3: 5-7 Seeded valleys, at least 330 m apart, no near-parallel twins | **Same** |
| Apron widening northward | Sized by the cliff above it (ρ 0.60) | A wedge set by two dials, `apron_width_south_m` to `apron_width_north_m` | **Different.** Route C sets it by position, 04 by the cliff |
| Short ridge and knob | One placed feature | Form 5's E2 teardrop, height set by prominence | **Same** |
| Spur tips at the SE corner | A structure off the Patch (untested) | E1's two tapered tongues | **Same idea** |
| Small detail | Generic texture: C3's detail matches spectrum-matched noise almost as well as real ground (0.56 against 0.58), and shows no local recurrence | The quilt copies real Vicmap detail, picked from the macro shape | **Different.** 04 found no sign that copying is needed. Route C's pick ties detail to the shape, which is the coupling behind failures 13-15 and W1 |
| Joined drainage | Unexplained by composition (maybe a conditioned DEM, `unverified`) | Breaching of 4-6 m pits; deeper basins stay | Neither explains it |

So what for the Patch: 04's leader is close to route C's own idea (sweep plus placed features). The differences are in what is tied to what: route C ties the crest's peaks and the detail to one shared frame and one shared macro, and ties the valley's base line to the crest's toe. 04 says each of those is its own item in C3.

## 3. 03's stamping verdict

03 left it **Open** for 04: "forms stamped one at a time onto the shared macro layer". Against it: "each one risks seams", forms that reshape shared ground took 4-7 tries, and the author expects "the form may fail as the generation engine may be set up wrong". For it: only the passes, which show the shapes can be reached this way, not that this is the way to build them (`Research/clean-harness-2026-12-08--inverse-procedural-terrain.md`, "Route C's layers").

What the comparison adds:
- **04 supports placing features.** Composition along lines with placed features is its leading account of C3. So placing shapes isn't the fault.
- **The record and the code point at the shared ground.** `generator.hybrid_parts` (l.331-374) is the visible cost. The quilt picks from a macro built *without* the dip valleys, then from one *without* the summit. It rescales old detail to new slopes, then blends in a re-pick where the summit moved more than a set amount. Each form needed its own patch so the shared quilt didn't re-roll the rest of the Patch. 02-handoffs §4: "Far-off changes from a local form … Shared layers: chaotic global quilt pick; per-row structure shift".

Verdict, my reading: **keep placing soft single shapes; stop stacking them on one shared macro that one quilt picks from.** Each feature should own its own term over its own line or footprint, and the detail should not be picked from the shape.

This differs from 03 on the quilt. 03 keeps the local pick: "The local quilt pick (still re-picks inside ~750 m-1.5 km) and the finishing step stay" (research doc l.11). Its "Keep" is "better than the old picks, not a fix" ("Route C's layers", quilt row). The local pick passed (ruling 31), and `hybrid_parts` says it "picks once, locally" (l.337-338). Why I go further: the same function still carries per-form patches after the local pick (the dip and summit picks, the rescale, the re-pick blend, the floor and hill calms). And 04 found no sign that detail needs to come from copied ground. Whether the shared macro and the quilt pick are one problem or two is my reading. Failure 20 cuts against it: the valley-keyed pick changed texture under 1 %, and "C3's blotchiness is shape at 100-300 m".

## 4. The dead-code question

Session 07 asked: "Live modules import failed-method folders through sys.path hacks. UNVERIFIED hypothesis: the dead code feeds the recurring periodic shapes (lesson 16)" (`peer-inputs-07.md` l.15).

**The check.** `dead_code_trace.py` generates Seed 42 with the frozen engine in memory (macro, quilt and finishing, no export, nothing written to `Tools/`). It records every function called from a `Tools/` module outside `relief/`. Result: `dead_code_trace.json`.

Result (Seed 42, 1001 × 1001 at 4 m, 278-921 m, 28 s):
- `Tools/` modules outside `relief/` that load: `forces.model` and `gen.common`. Nothing from `erosion/`, `ridges/`, `landforms/`, `calibrate/` or `gen.score` loads.
- Functions called: `forces.model.lookup` twice (one per macro build), and through it `inverse`, `_tilt`, `_fold` and `applied`. The thrust functions don't run (`n_thrusts=0`). No `gen.common` function runs; the quilt reads only its `DATA` path.
- A first run, recording every call with `sys.setprofile`, was too slow and timed out at 15 minutes. The second run counts calls by wrapping the functions instead.

**What the code and the record say:**
- The failed-route code that runs is the **forces slice's strata lookup** (`macro.py` l.31, used at l.575), and the round-3 skeleton it came with ("Shape (taken from the round-3 relief/generator.py structure, detail stripped)", `macro.py` l.4). The record lists the forces slice as "partly succeeded … `forces.lookup` still gives macro strata thicknesses" (`01-commits.md` l.38). It isn't dead; it is the base of the macro.
- **It does feed periodic structure.** Beds repeat every `ridge_spacing_m` (2300 m) across strike, giving the main cuesta and at most one remnant in a 4 km Patch. And the 45 m apron bed steps (`_post`, l.984) step along its strata coordinate `q`.
- Lesson 16's faults (combs, ribs, ladders, E-W bars) are a different matter. 02-handoffs §4 names their causes as phases and operations, not modules: "one periodic phase (`sin`, `u`) for many features", "grid-snapped crest x", "row-wise ops (`_crest_shift`)". The `sin` and `u` phases I can find are in `macro.py` itself, route C's code: the thalweg's two-sine meander (l.630) and `_lobes`' `u` (l.400). That those are the lines that made the recorded combs is my reading.
- The dead modules (`erosion/`, `ridges/model, run, traced`) load only on the measures path (`schema.py` → `spacing_check` → `ridges.run` → `erosion`; `05-audit.md` l.31, l.75). They don't take part in generation.

**Trace limits:** Seed 42 only, the default recipe, functions only (constants such as `EDGES` and `CENTRE` aren't counted). Modules imported lazily inside a function are counted only if they had loaded before generation; `gen.common` had.

**Answer:** for lesson 16's faults, no. The dead modules don't run in generation. But the one failed-route piece that does run, the strata lookup, feeds the 2300 m cuesta cycle and the 45 m apron steps. The one failed-route piece that runs, the strata lookup, is the skeleton every form sits on. Its tie of crest, face and valley to one strata frame is what section 2 names as the coupling. That link to form 6's failures is my reading, `unverified` by any run.

## 5. 02's hypothesis, for and against

The hypothesis is that a Seeded engine can give C3's arrangement, including a crest that breaks into several peaks, on most Seeds, and that form 6 failed because of how the old engine was set up, not because the form is out of reach.

| | Evidence |
|---|---|
| **For** | Form 6's recorded causes are set-up causes. One is row-wise shifts of shared structure (ruling 35). Another is the crest being the face's lip in the strata frame (ruling 36). A third is quilt re-picks on moved ground, patched in `hybrid_parts` per form (the dip and summit picks, the detail rescale, the summit re-pick blend, the floor and hill calms; l.337-374). 04 finds C3's peaks irregularly placed along a crest line, which is a placement problem like the ones that passed (forms 3 and 5), and the valley as its own line. Forms that only add a local shape passed in 1-2 tries |
| **Against** | No engine has yet made the crest break into peaks: P1 (the direct test) wasn't run (ruling 39), and form 6's method 2 (dome, then mesa; tries 1-2) was already a placed shape and still read as stamped. D1 shows the large form *can* be low-dimensional, "not that it was made that way", and that a random draw would look like C3 is untested (04, "Case against the leader"). Test 16 gave no evidence (stopped at its licence). Test 15 (uplift inversion) is unresolved: run forward, the U/K map inverted from C3 gave fine gullies and a rough ridge band, with no crest line, no scarp and about 40 % of C3's relief. But started from C3 itself, the builder's solver didn't hold C3, so a solver fault isn't ruled out (review 2's send-back). Either way it bears on erosion inversion as a way to build the crest, not on whether route C's set-up caused form 6's failures |
| **Net, my reading** | Supported on the cause of form 6's failures, which the record names as coupling. Untested on the claim that a fresh set-up succeeds. Only a P1-like build tests that, and ruling 39 leaves it to the author |
