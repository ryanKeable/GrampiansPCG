# Grampians Terrain Generator — Handoff Brief

2026-11-23 · author. Live copy: https://claude.ai/artifact/79Gac58x6LM66FY92dVYBL (this file is a snapshot of it; the doc wins if they differ).

## Goal and stack

Build a seeded procedural terrain generator in Unreal Engine 5.8 that makes new ridge, cliff and valley formations which look like they belong to a specific section of the Grampians (Victoria), without copying it.

- **Engine:** UE 5.8 Mesh Terrain (experimental; supports cliffs and overhangs, imports heightmaps or meshes); creation and import are editor-only, and a 16-bit PNG heightmap imports over MCP through a Texture Patch modifier, within 0.1 cm (spike verified 2026-11-19; see the heightfield-to-meshterrain card) for the landform. PCG graphs for strata masks, talus, boulders and vegetation, writing to Mesh Terrain weight channels.
- **Editor control:** Unreal MCP plus the Python Editor Script Plugin, so Claude Code can drive the editor.
- **Generator inputs:** a seed plus dials based on the area's geology: tectonic tilt and folding, rock type and hardness layering, jointing, erosion.
- **Reference data:** the Vicmap 10 m DEM (CC BY 4.0; the credit ships in the app). Window C3 is the tuning reference and windows C2–C6 give the range a real 4 km window varies over. The geological research is in Resources/Docs/Research/.

## Current problem

The Python geology simulation does not produce accurate or useful terrain, and Claude Code sessions keep stopping for user input whenever a gate fails.

- It tries to analyse the rendered hillshade relief and reproduce similar shapes, and does this poorly.
- Validation gates are pass/fail, so almost every run fails and halts.
- The research is extensive but not distilled into a spec Claude can act on.
- Two routes have stalled: the Landlab sim calibration (12 rounds, Tools/calibrate) and the hand-written relief steps (Tools/relief). Neither gives tors, cliffs, an upland or branching valleys on Seed 42.

## Diagnosis

The likely cause is the approach, not the effort: the sim is being asked to do things simulation and image analysis are bad at. Checked against the repo and research on 2026-11-23: all five hold, two with corrections, and the research adds three more (6–8).

1. **It works backwards.** Forward-simulating hundreds of millions of years of geology to match one specific valley is chaotic: small early changes cause large later ones. The aim should be plausible terrain for the region, judged statistically, not a reproduction.
2. **It analyses the wrong input.** A hillshade is a lighting render, and reading shapes out of it is unreliable. The repo already measures the DEM (Tools/relief/c3_features.py), so the real gap is item 6: which statistics it measures.
3. **The gates are pass/fail.** Strict yes/no gates halt almost every run. They should be continuous scores feeding an automatic search.
4. **Erosion is hand-rolled.** Custom erosion code tends to have unit and timestep bugs. Tools/relief/erosion.py is custom numpy. Use Landlab (MIT, already installed). fastscapelib is GPL-3.0, so don't link it; Schott's StreamPowerErosion (MIT, C++) is the fast alternative.
5. **Too much context, no spec.** Large research notes give Claude no clear target.
6. **Its statistics are blind to shape.** The old sim matched 7 of 11 histogram statistics and still looked wrong. Histograms don't see ridge shape, valley branching or texture.
7. **The start surface did the work.** The old sim started on 120 m noise hills; published models start nearly flat (0.001–1 m roughness). The tuner then hid missing physics behind that noise, a slope cap and creep, and results changed with step size.
8. **The grid was too coarse to branch.** 200×200 cells at 20 m leaves the smallest valley 3 cells wide. Use a finer grid: 400×400 at 10 m. Landlab's stream-power eroders refuse multiple-flow-direction (MFD) routing in the installed version (checked 2026-11-23), so use D8, which branches on a fine grid.

## Target architecture

Build the terrain up in stages instead of simulating its history. Each stage is checked only on the property it is responsible for. The geology runs as a standalone Python module outside Unreal, outputs heightmaps and masks, and is imported into Mesh Terrain afterwards. Stage 7 is proven by the import spike; wrap it in a repeatable script early, in parallel with stage 1.

| Stage | Dials | Must produce |
| --- | --- | --- |
| 1. Layered block | Dip angle, strike direction, layer thickness, hard/soft contrast | A hardness field that gives the cuesta shape: steep scarp on one side, gentle dip slope on the other. Dip is to the west; no angle is measured, so take it from the DEM. The same hardness feeds stages 4 and 5 |
| 2. Deformation | Fold wavelength and amplitude, fault offset, tilt per fault block | Bent and offset layers before erosion; tilt that changes between fault blocks gives the hogbacks |
| 3. Jointing | Joint spacing and orientation per set | Lines of weakness that cliffs and gullies follow; joints at the cliff top cut the tors |
| 4. Fluvial erosion (Landlab, D8 routing, 10 m grid) | Uplift rate, erodibility per layer, iterations (hard/soft ratio about 30, range 10–200; late uplift 100–250 m, roughly even) | Valleys and drainage cut into the hardness field |
| 4b. Deposition and inflow (no proven method yet: the agent tests this before any search. Try in order: floor_belt from Tools/relief/erosion.py, which passed the old route's floor checks; a fill step; Landlab's SPACE at a smaller timestep. Pass: cells under 3° in the lowest 40 % cover 12–28 % of the Patch, C2–C6's range, and the floor shows in the forms picture. On 2026-11-23 Fastscape alone gave 0 % and SPACE diverged within 100 steps; test in Resources/Docs/Handoff/m03-independent-review/floor_test.py) | Sediment erodibility, inflow drainage area at the north and east edges | The flat floor and a trunk river that enters from outside |
| 4c. Meanders (after 4b). Trace the trunk across the floor and redraw it as a sine-generated curve, the usual model of a meander (Langbein and Leopold, 1966), with Kinoshita skew so the bends lean downstream. Solve the bend angle from the target sinuosity. Don't use the small-swing formula in the old meander() in Tools/relief/erosion.py: asked for 1.41 it gives 1.33 (checked 2026-11-23), part of why that row failed at 1.15–1.28. Cut the channel at least 2 cells wide and deep enough that a D8 trace follows it. Let the swing shrink only where the floor is narrower than it, and log where. Score with trunk_sinuosity from Tools/relief/schema.py on both C3 and the result (C3 1.39–1.44). If the top 20 look too regular in the picture, switch to curvature-driven migration (Howard and Knutson, 1984; meanderpy is one open implementation, check its licence). | Meander wavelength (tighter in the south, as in C3), sinuosity (fitted to C3), skew | The trunk's meanders on the floor, tightest in the south |
| 5. Thermal erosion and talus | Angle of repose | Slope collapse and scree below cliffs |
| 6. Seeded detail noise | Amplitude, scale | Fine surface variation only, never the large shapes |
| 7. Unreal import | None | Mesh Terrain from the heightmap; PCG reads the masks for strata, talus, boulders and vegetation |

The seed varies a near-flat start surface (up to 1 m random roughness) and the detail noise. The dials set the geology.

## Which stage makes each C3 form

Every form C3 has needs a stage that makes it; the search can't tune in a form no stage can produce. The agent checks this draft against Resources/Schemas/landforms/relief/c3-features.md before building, and builds a missing stage before running any search.

| C3 form | Made by |
| --- | --- |
| 1. Crest line, falling south | 1 + 2 (plunge) + 4 |
| 2. East face wider in the north | 1 + 2 + 5 |
| 3. Cliff band | 1 + 5 |
| 4. Tors on the north cliff | 3: joints cut blocks at the cliff top |
| 5. Apron | 5 |
| 6. Flat floor (21 % of C3) | 4b: deposition (new) |
| 7. Trunk river entering from outside, meandering | 4b: inflow at the north and east edges (new); meanders: 4c (new), since stream-power models don't meander |
| 8. Apron gullies | 4 on stage 5's apron |
| 9. Dip slope valleys | 3 + 4 |
| 10. Second spur line | 2 (fault block) |
| 11. East upland and remnant hill | 1 + 2 (hard block) + 4 |
| 12. Outside the Patch | edge conditions of 4 and 4b |

## Calibration loop

Success is a distance score against frozen reference statistics, minimised by an automatic search, so no run needs a human to judge it.

1. **Freeze the reference.** Compute these once from the DEM and save them to one file (for example `reference_stats.json`). Never recompute them during a run.
   - slope histogram
   - hypsometric curve (share of area at each elevation)
   - cliff-height distribution
   - drainage density
   - radial power spectrum (roughness by scale)
   - geomorphon histogram (share of peak, ridge, shoulder, slope, hollow, valley and so on): the shape statistic histograms lack
   - valley spacing from the Perron spectrum: branching versus parallel combs
   - channel slope against drainage area
   - slope by aspect: east-facing against west-facing, so the cuesta's steep side is scored
   - form measures along the ridge (copy `numbers()` from Tools/relief/forms.py into the new scorer): crest swing, fall and wobble; face, apron and cliff north against south; floor share; east-third relief. Score them as ratios and directions (the crest falls south, the face is wider in the north), not C3's positions, so results resemble C3 without copying it
2. **Score each output.** Compute the same statistics for a generated heightmap and combine their differences into one weighted distance number. Score C2–C6 against C3 the same way: a generated map that lands inside their spread is as close as a real window gets. Before any search, test the score itself, with C2–C6 and the old failed heightmaps in Tools/data (ridges iter 10, calibration n400, erosion flat top, procgen part 10) as test cases: every failed one must score worse than every real window. On 2026-11-23 the whole-window statistics alone failed this test (procgen part 10 and ridges iter 10 scored inside the real windows' spread); the form measures set C3 apart from C4–C6 as well as from the failures (C4–C6's crests rise to the south like procgen part 10's), so on their own they don't separate good from bad (independent review, 2026-11-23). This is a code test the agent fixes, not a review. Each run also logs a cause check: the share of crest and cliff cells on hard rock against the Patch's share. Equal shares (the old erosion stage had 79 % against 79 %) mean stage 1 isn't shaping the ridge.
   - **Split the score.** Texture statistics (the list in step 1) are scaled by how far C2–C6 spread from C3. A short C3-layout part comes from Resources/Schemas/landforms/relief/c3-features.md: east face steeper than west, crest falls south, cliff stronger in the north, floor share. Choose a term because C3 has that form, never because it catches an old failure. Hold 2 of the old failed heightmaps back: the score is tuned without them and must still rank them below C2–C6. (Independent review, 2026-11-23: whole-window and directional statistics both put old failures, and a plain tilted plane, inside the real windows' spread.)
3. **Search the dials.** Use Optuna or CMA-ES to minimise the distance in batches of hundreds of runs, logging every result. A stage-4 step takes about 80 ms at 400×400 with D8 (1000 steps in about 1.3 minutes, measured 2026-11-23), so 300 runs across the PC's 24 cores take roughly 15–20 minutes; how many steps a run needs is unverified.
   - **Guards.** A run whose start surface is still mostly uncut (the old flat top) gets the worst score. How many steps a run needs depends on erodibility: in the review, K = 1.5e-6 left a plateau after 1200 steps where K = 1e-5 grew a cuesta. So a run ends when relief stops changing, not at a fixed step count.
4. **Set dial ranges.** The region where scores are good defines each dial's legal range in Unreal.
5. **Review in batches.** Render a hillshade PNG per result and produce a contact sheet of the best 20 for the user to look over.
   - Before the user sees a batch, the agent checks the best result form by form against the form table and marks it. SUMMARY.md opens with the best result next to C3 and the marked forms overview (reuse `overview` and `schema_map` from Tools/relief/forms.py); scores come second. A form missing from the picture is logged as its stage's fault, not left for the user to find.

## Autonomy rules for CLAUDE.md

Put rules like these in `CLAUDE.md` so sessions keep working instead of stopping. Adjust the numbers to suit.

```markdown
## Running experiments
- A bad score is not a failure. Log it, then try the next variant.
- Do not ask the user for input during a run.
- Stop only when: the run budget is spent, the code crashes 3 times in a row, or the best score hasn't improved in N batches.
- If the top 20 miss the same C3 form for 2 batches, change the stage that makes it (see the form table), log the change in SUMMARY.md and rerun. Don't stop for the user.
- When stopping, write a summary to results/SUMMARY.md: best scores, dial values, what was tried, and a contact sheet of the top 20 hillshades.
- Never recompute or edit reference_stats.json.
- Use Resources/Docs/geology-spec.md as the geology reference. Open the full research only to check a specific fact.
```

Also distil the research into `Resources/Docs/geology-spec.md`, one page long: rock units, dip directions, layer thicknesses, which processes matter at the map's scale, and what can be ignored. Start from Resources/Schemas/landforms/elements.md and the M02 geology research. Write uncertain values as ranges and mark them: sandstone ~150 m over mudstone ~750 m is unverified, and the erodibility ratio is low confidence.

## Working rules and definition of done

The independent review (2026-11-23) checked the project's working rules against what went wrong before. The first session makes these edits to the project files; every other rule stays as it is.

- **ProjectBrief.md AI tenets**
  - "Confer at all times over ambiguity" becomes "ask only about forks you would see in the picture; decide and log the rest". Before, the AI asked 152 questions, and 66 % were answered with its own pick.
  - "Grilling for all planning" becomes "grill at milestone start or when the route changes".
  - "Single-purpose tasks" becomes "one session per sub-goal". Before: 16 handoffs and 15–16 compactions.
  - Critical thinking: add "common route first".
  - Opus plans, smaller models execute: keep, but the planning model judges shape. A smaller agent once dropped the face-width row.
- **Unattended runs.** "Propose the smallest version and ask" applies to planning, not inside a run. The stall rule for the search: N batches with no score gain and no visible change.
- **Image guard.** Exempt subagents. One was blocked from overview.jpg because the parent session had already viewed it.
- **Standing rulings.** The M03 card quotes all 4 rulings word for word; it quotes 2 now.
- **Definition of done**
  - ProjectBrief's "AAA … 60 fps" points at Scope.md, which makes it checkable: Nanite and Lumen, 60 fps average and 45 fps 1 % lows at 1440p, and author sign-off on the Review shots.
  - Scope.md line 8: drop the stale "10 km²" flag. Line 13: replace "landform schema ranges with one held-out window" with the score from the calibration loop.
  - Terrain is done when each of the 12 C3 forms in Resources/Schemas/landforms/relief/c3-features.md shows in the side-by-side, and then the author signs off.

## First tasks for the new session

Start a new Claude Code session on the desktop app with the project folder added, then paste in this doc or point Claude at it.

- [ ] Freeze Tools/relief and Tools/calibrate as reference only; build the new generator beside them, not on them
- [ ] Make the edits in Working rules and definition of done, and quote all 4 standing rulings in the M03 card; write `Resources/Docs/geology-spec.md` from the research
- [ ] Write the reference-stats script and freeze `reference_stats.json` from the DEM
- [ ] Write the scoring function and a hillshade/contact-sheet renderer
- [ ] Script the proven import route (Texture Patch modifier, Coverage 402 000 cm) so any heightmap goes into Mesh Terrain in one call (stage 7, in parallel)
- [ ] Build stage 1 (layered block) and run it under a fixed stage 4; confirm together they give the cuesta shape, and that the cause check puts more crest cells on hard rock than the Patch's share (a hardness field has no shape until erosion runs)
- [ ] Add stages 2 to 5, using Landlab for erosion, on a near-flat start; pass the 4b floor test before any search, then add 4c
- [ ] Add the Optuna or CMA-ES search and the CLAUDE.md autonomy rules
- [ ] Run a first unattended batch and review the top 20

Get the reference stats and scoring working before changing any generator code.

The independent review behind the 2026-11-23 changes is in Resources/Docs/Handoff/m03-independent-review.md; its test scripts are in Resources/Docs/Handoff/m03-independent-review/.
