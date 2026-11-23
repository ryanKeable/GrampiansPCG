# What the base-step review points at (relief part 6)

Written 2026-11-20. Seed 42 only. Your review, still open after part 5: "the fall, wobble pass is too parallel, there is no directional change on the y during the process. the zones look like ripples and do not match how the slopes are built in c3".

## Summary

- **Teeth on the east face (A).** Below the cliff, steps 3 to 6 show a row of saw teeth about 400 m apart. They come from the rubble-fan rule (lobes: rounded tongues of rubble that push the apron's outer edge out). It is set once per east-west row, so whole rows tilt alternately steeper and gentler. Part 5 left these in. C3's apron is smooth; only its outer edge is lobed.
- **Every row is the same shape (C).** In step 3, each east-west slice is one shape, only slid sideways by the bend and scaled by the crest fall. After taking out the steady north-south trend, its face width changes by 3 % from row to row; C3's changes by 42 %. The same holds for the crest height above the floor (0.3 % against 18 %) and the dip-slope width (2 % against 19 %).
- **The crest and cliff turn little (B, D).** Measured from 0.2 to 3.2 km north (the north end of C3 is left out because both tracers jump there), C3's crest wanders about ±60 m off a straight line and its cliff top about ±80 m. Ours wander ±17 m and ±23 m. The -16 deg north-end bearing in my first count was the tracer jumping between knobs, not C3.
- **So what for the Patch:** the face and slopes need to change shape along the ridge in two dimensions, not row by row. Which of A, B and C your words mean decides the fix; the questions are at the bottom.

## Pictures

Hillshades (sun from the north-west), 4 x 4 km, north up. Red is the traced crest; the yellow box (A) marks the teeth. Real C3 ground on the left; the steps are the generator's.

![C3, step 3, step 5 with the teeth marked](../Visuals/m03-relief6-review-map.jpg)

Along the ridge, south (bottom) to north (top). B: where the crest sits. C: how far east of the crest the face has dropped half its height. C3 in black, step 3 in orange. Simplified: both lines are smoothed a little; the C3 crest line is the tracer's guess.

![Crest line and face width along y](../Visuals/m03-relief6-along-y.jpg)

## Your words, mapped to panels

| Phrase | Panel and feature | Measured | Still there after part 5? |
|---|---|---|---|
| "too parallel" | Step 3 thumbnail: the teeth (A), evenly spaced and all alike | slope repeats every 400 m at 500 m east of the crest (= `lobe_spacing_m` 400) | yes |
| "too parallel" | Step 3 E-W sections: five lines of one shape | face width change 3 % (C3 42 %) | yes |
| "no directional change on the y" | Step 3 N-S sections: straight lines; map: crest nearly straight (B) | crest bearing 6 / 6 / 4 deg against C3's -16 / +13 / +7 | yes |
| "no directional change on the y" | Step 3: the slope shape does not change going north (C) | see the row above | yes |
| "zones look like ripples" | Part 4 step 5: the long north-south ledges on the west slope | removed in part 5 | no |
| "zones look like ripples" | Step 5: the teeth (A), still there | as above | yes |
| "do not match how the slopes are built in C3" | C3 thumbnail: a face that widens and narrows, spurs and broad hollows | face width 220 to 940 m (C3) against 200 to 600 m on a smooth trend (ours) | yes |

## Detail

Numbers from a scratch script (session-local), C3 and Seed 42 at 20 m. "Change" is the standard deviation after removing the straight north-south trend, as a share of the mean.

| Per east-west row | C3 change | Step 3 change | Step 5 change |
|---|---|---|---|
| Face width (crest to half-way down) | 42 % | 3 % | 23 % |
| Dip-slope width (crest to half-way down, west) | 19 % | 2 % | 22 % |
| Crest height above the floor | 18 % | 0.3 % | 3 % |
| Steepest face slope | 18 % | 2 % | 10 % |
| Apron toe distance | 12 % | 4 % | 11 % |

On the east face, C3's slope changes over 1 to 1.3 km along the ridge and its fall direction spreads widely (spurs and gullies face north-east and south-east). Ours changes every 400 m and always faces the same way (within about 15 deg).

## Your answers, round 1 (2026-11-20)

- "Too parallel" = both the teeth (A) and the same-shape rows (C).
- "No directional change on the y" = both: the crest and cliff should turn more (B), and the slope shape should change along the ridge (C).
- "Zones look like ripples" = the west-slope ledges in part 4's step 5. Part 5 removed them, so this phrase is done.
- This session fixes the east face first.

## Round 2: the fix

Real ground: C3's crest (red) and cliff top (cyan) against step 3's. D shows the cliff top's in-and-out along the ridge. The big swing at the top of D (north of 3.2 km) is the tracer jumping, not C3.

![C3's crest and cliff top against step 3](../Visuals/m03-relief6-cliff-line.jpg)

Invented sketch, not the generator: an apron 2 x 2 km seen from above, contours in blue. Left: today's rule, one apron width per row, changing every 400 m. Right: one option, a width that drifts slowly along the ridge, with rubble tongues only at the outer edge.

![Two apron rules, sketch](../Visuals/m03-relief6-apron-options.jpg)

Diagrams for Q6 to Q8. Q6: three east-west sections; the dashed grey line is today's one shape, the blue line one way it could drift (values invented, inside C3's ranges; which end is steeper is invented too). Q7: crest lines from above with the straight trend removed: C3 and today's Seed 42 are real traces; the blue option is a mock (today's wiggle scaled up). Q8: invented lines showing the cliff top moving in and out on its own; the grey band is the cliff.

![Q6 to Q8 diagrams](../Visuals/m03-relief6-fix-options.jpg)

## Your answers, round 2 (2026-11-20)

- Q7: yes, crest wander rescaled and set from C3 (about ±60 m).
- Q9: the north river stays broken this session; fixed after you sign off the shape.
- Q10: done = numbers first, then your look; the card stays `ready-to-test`.
- Q6: cliff share only (apron angle stays 12 deg). You asked whether the drift is layers of sine waves: see below.
- Q5 and Q8: you asked whether the apron's tongues come from erosion, and whether cliffs come from erosion or tectonics: see below.

### Is the drift layers of sine waves?

Layers, yes, but of random bumps, not sine waves. Today's lobes are one cosine wave, so every lobe is the same size and the same gap apart, which is why the face shows evenly spaced teeth. The drift would use the smooth noise the crest wander already uses: two layers of random bumps (gradient noise, also called Perlin noise), the second half the spacing and half the height. The sum never repeats. Illustration, not the generator's own draws:

![One cosine against layered noise](../Visuals/m03-relief6-noise-layers.jpg)

### Where do the cliff and the apron come from?

Both forces act, in order: tectonics sets the rock up, then erosion carves the cliff and builds the apron. Sources are the letters in `Resources/Docs/Research/m02-research-phase-2026-11-11--grampians-geology.md`.

```mermaid
flowchart TD
  T["Tectonics tilts the rock layers west"] -->|"so the hard sandstone's edge faces east"| W["Water wears the soft mudstone under it faster [B][C]"]
  W -->|"so the hard edge is left standing"| C["Steep east cliff: the cuesta"]
  C -->|"because sandstone cracks along joints and drops blocks [A][B]"| R["Cliff retreats unevenly: bays and buttresses (unverified for the Grampians)"]
  R -->|"so fallen blocks and washed sand pile up at the foot"| A["Apron, scree and fans [A][B]"]
  T -.->|"generator: base step"| G1["tilted layers plus a stand-in cliff and apron"]
  A -.->|"generator: erosion pass"| G2["talus slumping and gully deposits"]
```

Simplified: real cliff retreat runs over millions of years; the erosion pass runs a compressed clock (10,000 model years), which is why the base step pre-builds a stand-in cliff and apron.

I checked whether C3's cliff bays sit where the west-slope valleys head (which would tie bays to the weak zones). The test can't tell: C3 scores -0.43, and our step 5 scores -0.39 with no rule linking them.

## Agreed fix (round 3, 2026-11-20; not built yet, the author has more questions)

| # | Change | Value and source | Replaces |
|---|---|---|---|
| 1 | Remove the per-row rubble lobes; the apron stays smooth and its width follows the cliff | none | `lobe_spacing_m`, `lobe_share` [PH] (the draw is kept so other Seed draws don't move) |
| 2 | Cliff share drifts along the ridge with two layers of noise | bumps about 1.3 km apart, swinging 0.27 to 0.61 [C3]; own Seed stream | fixed 0.4 |
| 3 | Crest wander noise rescaled so the dial is its real size | `wander_m` 36 m standard deviation (about ±60 m) [C3] | 120 m [PH], which gave about ±17 m |
| 4 | Rubble tongues left to the erosion pass; C3 trace row 6 marked GAP if erosion doesn't make them | none | none |

Dropped: a separate in-and-out for the cliff (Q8, Q12). C3's cliff top sits 48 to 117 m east of its crest (5th to 95th percentile) and ours already 60 to 120 m, so most of C3's cliff wiggle is its crest wiggle, which change 3 covers. Re-measure after the build; add it only if the cliff wiggle still falls short.

Unchanged: north river stays broken this session (Q9). Done = no 400 m repeat on the face, row-to-row face change and crest and cliff wiggle near C3, then the author's look (Q10). The card stays `ready-to-test`.

Also found: the crest wander dial `wander_m` is 120 m [PH], but its noise rarely reaches full size, so Seed 42's crest moves only about ±17 m. The dial does not mean what its name says.

## Round 4: how the crest height should change (open, 2026-11-20)

You chose "add crest-height change in this pass". This round settles how. Measured 0.2 to 3.2 km north (C3's tracer jumps outside that), Seed 42 step 5 against C3, after taking out the steady southward fall:

| | C3 | Ours (step 5) |
|---|---|---|
| Crest height wobble (standard deviation) | 39 m (about -61 to +83 m) | 8 m |
| Slow part, waves longer than 1 km | 23 m | 2 m |
| Quick part, dips shorter than 1 km | 28 m | 8 m |
| Saddles (dips deeper than 15 m) | 6, depths 17 / 23 / 27 / 34 / 81 / 171 m (median about 30 m) | 4, depths 17 to 29 m |
| Same wobble 600 m east of the crest (correlation) | 0.02 (none) | 0.12 |

So C3 has both kinds in about equal parts: a slow rise and fall over about 1.5 km, and sharp saddles. Neither reaches the apron.

![Crest height options](../Visuals/m03-relief7-crest-height-options.jpg)

C3 on the left is real (traced). The three option lines are invented, sized from the C3 numbers above.

- **(a) Slow drift:** two layers of smooth noise, about 23 m standard deviation, bumps about 1.5 km apart [C3], own Seed stream.
- **(b) Deeper notches where weak zones cross the crest:** `joint_low_m` 20 m [PH] goes to about 30 m, C3's median saddle depth [C3]. It adds less than C3's quick part, because C3 also has two very deep saddles (81 and 171 m).
- **(c) Both.**

Where the extra height goes matters, because part 5's row wobble striped the apron. The plan puts the change into the cliff: a higher crest gets a taller cliff, and the apron top and the floor stay where they were. Invented values:

![Where the extra crest height goes](../Visuals/m03-relief7-crest-height-section.jpg)

## Round 5: where the cliff bays go (open, 2026-11-20)

A bay is a stretch where the cliff top is cut back west, toward the crest. You asked for bays drawn in the base step and sized from C3. One choice is left: where they go.

![Where cliff bays would go](../Visuals/m03-relief8-bay-placement.jpg)

Left is C3 (real). Middle and right are Seed 42 before this pass's fix; the middle shows today's weak zones (real field), the right shows invented bay places from a separate noise.

| Measured, 0.2 to 3.2 km north | C3 | Weak zones crossing our cliff |
|---|---|---|
| Cut-backs deeper than 40 m | 2, depths 46 and 67 m, 620 m apart | 6 crossings, 100 to 700 m apart |
| Cliff top east of the crest (5th to 95th percentile) | 48 to 117 m | ours 60 to 120 m (step 3) |

- **Own noise:** bays where a separate smooth noise dips, about 600 m apart and 45 to 70 m deep [C3]. The count matches C3; C3 has only two deep bays here, so the size is partly `unverified`.
- **At the weak zones:** a bay wherever a weak zone crosses the cliff. One crack system then makes both the west valleys and the east bays (cracks guide cliff retreat [geology doc A, B]; whether C3's bays follow them is `unverified`: the earlier test scored -0.43 on C3 and -0.39 on ours with no link, so it cannot tell). It gives 6 bays, three times C3's deep ones.

## Your answers, rounds 4 and 5 (2026-11-20)

- Round 4: (c) both. A slow crest-height drift (two noise layers, about 23 m, bumps about 1.5 km apart [C3], own Seed stream) and deeper weak-zone notches: `joint_low_m` 20 m [PH] goes to 30 m [C3 median saddle depth]. The extra height goes into the cliff; the apron top and the floor stay.
- Round 5: own noise. Bays where a separate smooth noise dips, about 600 m apart and 45 to 70 m deep [C3, partly `unverified`], own Seed stream. A bay widens the apron below it.

## Build result, part 8 (2026-11-20, Seed 42 only)

**Summary.** All five agreed changes are built: rubble lobes gone, cliff share drifting, crest wander at its real size, crest-height drift plus deeper weak-zone notches, and cliff bays. The 400 m teeth are gone, and the face now widens and narrows along the ridge (row-to-row change 34 %, C3 42 %, was 3 %). Three things fall short or broke. The crest and cliff top still wiggle less than C3's. The ridge's overall bearing (strike) now fails by about 1 deg. And the crest-height drift lifts the whole west dip slope with it, row by row, which shows as faint east-west bands west of the crest in step 3. So what for the Patch: the east face is no longer one shape slid along the ridge, but the west slope now is. Your look decides what comes next.

![Base steps after part 8](../Visuals/m03-relief8-base-steps.jpg)

![Erosion steps after part 8](../Visuals/m03-relief8-erosion-steps.jpg)

| Your phrase | Measured, 0.2 to 3.2 km north | C3 | Before (step 3) | Now (step 3) |
|---|---|---|---|---|
| "too parallel": teeth | strongest repeat on the face slope, 500 m east of the crest | 1333 m | 400 m | none at 400 m (1000 to 2000 m) |
| "too parallel": same-shape rows | face width change row to row | 42 % | 3 % | 34 % (step 5: 40 %) |
| | crest height above the floor, change row to row | 18 % | 0.3 % | 13 % |
| "no directional change on the y" | crest wiggle (std, m) | 36 | about 17 | 21 |
| | cliff-top wiggle (std, m) | 112 (about +-80) | 23 | 25 |
| | crest bearing N / mid / S (deg) | -16 / 13 / 7 | 6 / 6 / 4 | 5 / 9 / 4 |
| crest height | wobble (std, m) | 38 | 8 (step 5) | 42 (step 5: 44) |
| bays | cut-backs deeper than 40 m | 2 (46, 67 m) | none | 1 (45 m) |

How the noise is sized. C3's numbers were measured over 0.2 to 3.2 km after removing a straight line, and the straight part is already in the [C3] trend dials (crest height, crest fall, bend). So each new noise has its own straight line over the Patch removed and is scaled so a dial equals the spread C3 shows in that window. Without this, Seed 42's drift added its own slope and raised the median crest by about 50 m. The crest wiggle still reads 21 m, not 36: Seed 42's draw is smaller than average in this window, and the tracer smooths it. Not tuned.

Checks: `pytest relief` 35 passed, 3 xfailed, **1 failed**: `test_seed_42_shape_rows_pass`, strike 14.0 deg (C3 -1.2 to 12.8). With the cliff share held at 0.4 strike is 11.9; with no crest drift, 11.8. Report: 20 rows of 50 pass before erosion, 25 after. Erosion makes no rubble tongues (trace row 6 is now GAP).

### Open, for you
1. Strike fails by 1.2 deg because of the agreed drifts. Keep the test failing as a flag, mark it xfail with that reason, or change something?
2. The west dip slope rises and falls with the crest exactly (correlation 0.99 at 600 m west; C3 0.53). Is that the banding you would call a fault?
3. Cliff-top wiggle is still about a quarter of C3's. The plan said: add a separate cliff in-and-out only if it is still short. It is.
4. Your look: do the base steps still read as too parallel, and do the bays and the drifting face look right?
