# Why the simulated Patch looks smooth and banded

> **Old engine, kept as reference (2026-12-11, clean-harness ticket 20).** This describes route C or an earlier M03 route, which is frozen: no more form tries under it (ruling 39). It is not instructions. The objective is `.scratch/clean-harness/assets/02-objective.md`; the next method comes from the comparison step. Read it to compare against the old engine.

Diagnosis of the current Landlab simulation, written 2026-11-19 after the author's review of round 9 b. Recipe: `Tools/calibrate/best_so_far_recipe.json` (Seed 42). Scripts: `Tools/calibrate/diagnose.py`, `analyse_diag.py`, `compare_diag.py`.

## Summary

- **The big shape is right.** The sim makes a north-south cuesta (a tilted-layer ridge with a steep east scarp and a gentle west dip slope [B][C], from the geology doc), facing the same way as the real C3 ridge.
- **The smooth dark band with stripes is an artefact of the finish step, not of the rock stack.** Before the slope cap the scarp is a narrow wavy line. The cap shovels it into a wide ramp at exactly 31 degrees and leaves stripes that follow the grid, not the slope.
- **The missing fine detail is mostly creep** (hillslope creep: soil slowly sliding downhill, the `diffusivity` dial). At the tuned value it smooths away everything smaller than about 200 m. At 1/50 of that value the sim has 14 to 19 times the real fine detail, so the right value lies in between.
- **The answer depends on the step size.** The same 10 million years run as 200 short steps gives 257 m of relief instead of 384 m. The calibration is partly fitted to the error of using 20 big steps.
- **The tuner hid missing physics behind three dials:** start noise (a 685 m field of smooth hills before any erosion), the slope cap, and creep. It could do that because all 11 tuning statistics are histograms, which cannot see shape or texture.
- **Still missing from the rules:** cliffs (hard rock cracking and dropping blocks), deposits on valley floors, more than two rock kinds, and rock that varies inside a layer.
- **So what for the Patch:** fix the steps in "Recommended order" before any more tuning; otherwise the dials keep compensating for artefacts.

## Picture 1: real versus sim, stage by stage

`Resources/Docs/Visuals/m03-sim-diagnosis-r09b.png` (6 panels, same light, vertical exaggeration and 4 x 4 km scale):
1. Real C3. 2. Sim start surface. 3. Sim after the loop, **before** the slope cap. 4. Sim after the slope cap (what you reviewed). 5. Rock exposed at the end. 6. Detail at each feature size, real against sim.

Panels 3 and 4 side by side are the key comparison. Low-creep experiment for contrast: `Resources/Docs/Visuals/m03-sim-diagnosis-low-creep.png` (creep 1e-4, before the cap).

Simplified: hillshades only, no colour for height. I checked the renders for readable titles; whether either looks right is your call.

## Picture 2: what the sim does now, and where it goes wrong

```mermaid
%%{init: {"htmlLabels": false}}%%
flowchart TD
  SEED["Seed 42"] -->|"random hills, 685 m relief"| S4["S4 start surface"]
  S4 -->|"surface to carve"| S1["S1 rock stack: 2 rocks, equal thickness, K ratio 100"]
  S1 -->|"rock at each cell"| LOOP["Loop x20, 500,000 yr each: route rain, cut rivers, creep, uplift"]
  LOOP -->|"heights"| F1["F1 slope cap at 31 degrees"]
  F1 -->|"cropped heightfield"| ST["11 histogram statistics"]
  ST -->|"gaps"| TUNE["Tuner"]
  TUNE -->|"raised noise, creep; lowered cap"| SEED
  S4 -.- P1(["finding 6: start relief already above real"])
  LOOP -.- P2(["findings 2, 3: creep erases detail; big steps change the result"])
  F1 -.- P3(["finding 1: makes the striped ramp"])
  ST -.- P4(["finding 7: blind to shape and texture"])
```

Simplified: granite, the buffer ring and pit filling are left out. Rounded boxes are findings, not steps.

## Picture 3: how the banded ridge is made

```mermaid
%%{init: {"htmlLabels": false}}%%
flowchart TD
  A["Tuner wants fewer steep cells (slope p90)"] -->|"so it lowers the critical slope from 1.0 to 0.6"| B["Finish step caps every row and column pair at 31 degrees"]
  B -->|"so it moves up to 77 m of rock per cell downhill"| C["The narrow scarp becomes a wide flat ramp at 31 degrees"]
  C -->|"because rows are relaxed almost one at a time"| D["Neighbouring rows end at different lengths"]
  D -->|"so"| E["Stripes that follow the grid, not the slope"]
```

The effect is checked (before/after pictures, and the 30-degree rotation test below). The "rows relaxed one at a time" link is my reading of `finish.py`, `unverified`.

## Findings

| # | What you see | Cause in the sim | Evidence (checked) |
|---|---|---|---|
| 1 | Smooth dark band with stripes | Finish slope cap (F1) | Absent before the cap, present after. Cells within 1 degree of 31: 1.4% before, 6.4% after, 2.4% in real C3. Up to 77 m of height moved. Rotating the field 30 degrees: the stripes stay horizontal, so they follow the grid. The cap only checks row and column neighbours, so measured across the diagonal it does not hold: cells more than half a degree steeper than the cap rise from 8.3% before it to 13.7% after |
| 2 | No detail smaller than about 200 m | Creep too strong for the K values | Detail at 50 to 200 m: 1% of real; at 20 to 50 m: about zero. Creep 1e-4 instead of 5e-3: 19 and 14 times real. A rough start alone changes nothing (0.6%) |
| 3 | Result changes with step size | 20 steps of 500,000 years; cutting, creep and uplift are applied one after another inside each big step | Same 10 Myr as 200 steps: relief 384 to 257 m, median slope 7.8 to 3.2 degrees |
| 4 | Two humps in the height and slope histograms | Only two rock K values, in equal thickness | Median slope on hard rock 17.8 degrees, on soft rock 2.6. Exposed rock: 45% hard, 45% soft, 10% granite |
| 5 | Dead-flat valley floors; straight grid-line channels when creep is low | No deposition; rain routed to the single steepest neighbour (D8) over filled flats | 25% of the sim under 2 degrees against 10% real. Straight channels: seen in the low-creep picture (my reading) |
| 6 | Blobby ridge outline instead of one long clean scarp | Start noise of 120 m bends where hard layers reach the surface | Start relief 685 m (real 609 m). Hard-rock islands in panel 5. Mechanism `unverified` |
| 7 | Tuning could not see any of this | The 11 tuning statistics are all histograms | The tuner moved cap 1.0 to 0.6, creep 1e-3 to 5e-3 and noise 50 to 120; each improved a histogram and worsened the shape |

Not a cause (checked): hard rock is not just uplifted start noise. It wore down a median 296 m against 300 m of uplift.

### Experiments (diagnostic only, not tuning rounds; Seed 42; heights before the slope cap)

| Run | Change from round 9 b | Detail 20-50 m / 50-200 m vs real | Relief p95-p5 | Median slope | Share under 2 degrees |
|---|---|---|---|---|---|
| Real C3 | | 1 / 1 | 382 m | 10.3 | 10% |
| r09b | none | 0.000002 / 0.01 | 384 m | 7.8 | 25% |
| e1 | 200 steps x 50,000 yr | 0.00007 / 0.34 | 257 m | 3.2 | 42% |
| e2 | rough start (noise smoothing 1 cell, not 10) | 0.000002 / 0.006 | 380 m | 7.6 | 19% |
| e3 | e1 + e2 | 0.0001 / 0.16 | 196 m | 3.7 | 29% |
| e4 | creep 1e-4 | 14 / 19 | 443 m | 18.7 | 27% |
| e5 | e4 + rough start | 16 / 8.5 | 442 m | 14.5 | 25% |

Run cost: 200 short steps took 5.5 to 8 min against about 2.5 to 4 min for 20 big ones, so finer steps are affordable. Reproduce: `Tools/.venv/Scripts/python.exe Tools/calibrate/diagnose.py Tools/calibrate/best_so_far_recipe.json <out> '{"dials": {"diffusivity": 1e-4}}'`, then `compare_diag.py <out>`.

## Why the start noise is so high

Short answer: it was never measured or researched. Terrain-rules S4 says "Own design, no source. Placeholders", the schema marks `noiseAmplitude` `x-unmeasured`, and the smoothing width (`NOISE_SIGMA_CELLS = 10`, so bumps about 100 m across) is a placeholder in `consts.py`. The tuner (me) then raised it from 50 to 120 m because that was the quickest way to raise relief.

```mermaid
flowchart TD
  A["S4 rule: flat surface plus Seed noise, own design, no source"] -->|"so its size was a placeholder: 50 m"| B["Round 1: placeholder K about 100 times too weak"]
  B -->|"so erosion did almost nothing and relief followed the noise (noise 150 gave 292 m relief)"| C["Tuner treats noise as a relief knob"]
  C -->|"so rounds 7 to 12 raised it to 80, then 120 m"| D["Start relief 382 m (p95-p5), the same as real C3, before any erosion"]
  D -->|"so erosion only reshapes Seed hills"| E["Blobby ridges; relief not built by uplift and erosion"]
```

The numbers come from the calibration report's round log and `compare_diag.py`. The last arrow is my reading (`unverified`).

What the geology doc says about the real start (stages 2 to 5 [B][D]): the layers were laid down flat in a sinking basin, squashed and tilted, then several kilometres were stripped off between about 400 and 170 million years ago. Ridges stand because hard layers wear more slowly than soft ones. Nothing in that story starts with random hills hundreds of metres high.

Why have any noise at all: on a perfectly flat surface water has no downhill direction, so a small random roughness is needed to start channels in different places. How small is common in landscape models is `unverified`; I have not researched it.

So what for the Patch: the start surface should be nearly flat, or a worn surface cutting across the tilted layers, with only enough noise to start channels. Relief should come from uplift and erosion. Which moment in the real history the 10-million-year run starts from is undecided, and it decides what that start surface looks like.

## Missing physics

| Process | In the real Grampians (geology doc) | In the sim now | Landlab 2.11 option (installed; docstring read) |
|---|---|---|---|
| Cliffs and rockfall | Quartz sandstone cracks along joints and drops blocks, making cliffs, scarps and scree [A][B]; undercut ledges [H] | None; the cap planes faces to 31 degrees | `BedrockLandslider` (HyLands, Campforts 2020), `ThresholdEroder` |
| Steep-slope creep | Creep speeds up sharply near a critical slope (Roering 1999 summary, `unverified`) | Linear creep, then a separate cap | `TaylorNonLinearDiffuser` (Ganti 2012) |
| Valley-floor deposits | Sand apron up to about 5% gradient [A]; fans 20 to 50 m thick [B] | None; floors are planed bedrock | `SpaceLargeScaleEroder` (SPACE, Shobe 2017; built for large steps), `ErosionDeposition` |
| Varied rock | Several rock kinds [B]; tilt changes block by block [H]; dip slopes are smooth, dissected or rubble-covered [A] | Two K values, equal thickness, one tilt | `LithoLayers` already takes any number of layers and rock kinds; `FractureGridGenerator` for joints |

- So what for the Patch, cliffs: the dark crags along the top of C3's scarp need a rule that keeps a hard layer near-vertical while the soft rock under it wears back; scree then comes from the dropped blocks.
- So what for the Patch, deposits: C3's eastern plain is a gently sloping sand surface with fine channels, not flat bedrock. It needs a deposition rule (and the outwash apron that `finish.py` already validates but never applies).
- Generation rule warning: `BedrockLandslider` and `FractureGridGenerator` take their own `seed` argument. Both must be fed from the recipe's Seed, or terrain randomness leaks outside the Seed.
- Paper citations above come from the component docstrings; I have not read the papers (`unverified`).

## Recommended order

```mermaid
%%{init: {"htmlLabels": false}}%%
flowchart TD
  A["1 Remove finish cap; nonlinear creep in the loop"] -->|"faces no longer planed"| B["2 Choose step size by convergence"]
  B -->|"results stop depending on steps"| C["3 Add a texture statistic to tuning"]
  C -->|"tuner can see detail"| D["4 Calm start surface; 5 richer rock stack"]
  D -->|"ridges from rock, not noise"| E["6 Deposition on floors"]
  E -->|"floors and aprons"| F["7 Cliffs and rockfall"]
  F -->|"all dials reset"| G["Re-tune from scratch"]
```

Each step is a separate piece of work. Steps 1 to 3 are small and make the tuner trustworthy; steps 4 to 7 add missing physics.

| Step | What changes | Where | Fixes | Size | Open questions before building |
|---|---|---|---|---|---|
| 1 Remove the slope cap | The finish step stops planing slopes to 31 degrees. Creep inside the loop becomes nonlinear (`TaylorNonLinearDiffuser`), so steep slopes shed soil fast and `criticalSlope` moves from the finish step into the loop | `finish.py`, `loop.py`, the `criticalSlope` schema text | 1 (striped band) | Small | None |
| 2 Choose the step size | Run the same recipe at 20, 50, 100 and 200 steps; keep the coarsest step length whose statistics stop changing. Then the step length is fixed and the run length (`loopCount`) stays a dial | runs only, plus one small script | 3 (result depends on steps) | Small, about 30 min of runs | What counts as "stopped changing" (I would propose within half the tuning tolerance) |
| 3 Add a texture statistic | The tuner also compares detail power in 4 feature-size bands (20-50 m, 50-200 m, 200-1000 m, 1-4 km) with C3. Approved by the author 2026-11-19, C3 only | `tune.py`, `tuning.json` | 7 (tuner blind to shape) | Small | The tolerance: power spans orders of magnitude, so ±15% may be too tight |
| 4 Reset the start surface | Replace the tuned 120 m noise with a nearly flat (or worn, tilted) surface and only enough noise to start channels, so relief comes from uplift and erosion. See "Why the start noise is so high" | `stack.py` S4, `noiseAmplitude` in the schema and the tuned-dial list | 6 (blobby ridge) | Small code | Which moment the run starts from; a source for the noise size (`unmeasured`); whether noise stays a tuned dial |
| 5 Richer rock stack | Hard and soft layers of different thickness, more rock kinds, K per layer drawn from a range by the Seed, joints | `stack.py`, new dials | 4 (two humps), part of 2 | Medium | Sources for layer thicknesses and K values |
| 6 Deposition | River cutting swapped for `SpaceLargeScaleEroder` (cuts rock and drops sand); water over flats split between several paths | `loop.py`, new dials | 5 (flat floors) | Medium to large | New dials need citations |
| 7 Cliffs and rockfall | `BedrockLandslider` drops blocks off over-steep hard rock, its random source fed from the Seed | `loop.py`, new dials | Cliffs and scree (Missing physics table) | Large | Sources for landslide dials |

After any of these, re-tune from scratch.

The current tuned dials compensate for these artefacts, so they will not carry over; re-tune after the changes.

## Checked and not checked

- Checked: the diagnostic run reproduces the tuned heightfield exactly (largest difference 0.0 m). Before/after-cap pictures, the rotation test, power spectra and the five experiments above were all run on this machine. The check set was not looked at; these experiments are not tuning rounds.
- Not checked (`unverified`): why short steps lower relief; the row-by-row mechanism of the stripes; the D8 straight-channel reading; how each Landlab component behaves beyond its docstring; the Grampians facts, which come from the geology doc's sources [A][B][C][H] and were not re-checked here; cross-machine sameness.
