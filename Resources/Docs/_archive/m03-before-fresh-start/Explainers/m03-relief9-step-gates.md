# Gating base steps 1 to 4: one pass rule per step (relief part 9)

Written 2026-11-20. Seed 42 only. Grilled in three rounds and approved by the author (2026-11-20); the approved rules are at the end. Not yet built or run.

## Summary

- **Why:** steps 1 to 4 (ramp, bend and wander, fall and wobble, rounded) are the skeleton every later stage sits on. Until now no step had its own pass test. The "(13/50)" counts in the step labels were schema rows passing, which is not a pass. So each step gets a rule that tests only what that step is **for**, and the next step is not judged until the one before passes and you sign it off.
- **What each step is for:** step 1 draws one east-west section (the shape every row uses). Step 2 says where the crest line runs. Step 3 says how the section changes along the ridge. Step 4 rounds the crest without moving it.
- **Three things I found while drafting**, which the first questions settle:
  1. A single noise draw over C3's 3 km window comes out anywhere from half to twice its dial. C3 is one draw of nature too, so "within 25 % of C3" mostly tests luck (Q1).
  2. The two conflicting numbers for "does the ground 600 m east follow the crest" (0.02 and 0.68) are not two methods. Round 4's 0.02 came from measuring over the whole 4 km, including the north end, where the crest tracer jumps. Inside the 0.2 to 3.2 km window C3 reads 0.68 (Q2).
  3. Step 1's crest is 726 m, not `crest_m` 650 m. The step-1 picture uses the centre row's values, and Seed 42's crest-height drift is large there (Q3).
- **So what for the Patch:** a step that fails stops the run, and fixes start from the lowest failing step. Erosion, zones and detail wait.

I have not run the rules on today's build. They run after you approve them, step by step, stopping at the first failure.

## The steps, as they stand after part 8

![Base steps after part 8](../Visuals/m03-relief8-base-steps.jpg)

Steps 1 and 2 are picture stand-ins. The generator only computes step 3 directly. Step 1 is the real section drawing (`profile()`) fed one row's values, and step 2 adds the real crest line (`crest_line()`). So testing steps 1 and 2 tests those two parts on their own.

## Draft rules (to grill; tolerances are yours)

Measured over 0.2 to 3.2 km north unless stated, because C3's crest tracer jumps outside that band. **Wobble**: a number that comes from a Seed noise draw. **Trend**: a number set directly by a dial.

| Step | What it is for | Draft rule | C3 | Kind |
|---|---|---|---|---|
| 1 ramp | the east-west section | crest at `crest_x_m` (1240 m E), within 1 cell | 1240 (dial) | trend |
| 1 | | crest height: see Q3 | 650 (`crest_m`) | trend |
| 1 | | face steeper than the dip slope: see Q4 | | trend |
| 2 bend and wander | where the crest runs | crest x per third (N, mid, S), wander switched off | 1340 / 1140 / 1100 m | trend |
| 2 | | crest wiggle (standard deviation off a straight line) | 36 m (about -64 to +52) | wobble |
| 2 | | bearing per third: **draft drops it** (over 1 km it is mostly wiggle; C3's -16 deg was the tracer jumping; in the window C3 reads 2.6 / 12.1 / 9.9 deg) | | |
| 3 fall and wobble | how the section changes along the ridge | strike (schema row) | -1.2 to 12.8 deg | trend |
| 3 | | face width change, row to row | 42 % | wobble |
| 3 | | crest height above the floor, change row to row | 18 % | wobble |
| 3 | | crest height wobble (step 3 has only the slow drift; saddles come in step 5) | 39 m total; slow part 10 or 23 m, depending on the smoothing (see below) | wobble |
| 3 | | no repeat in the face slope shorter than 1 km | strongest repeat 1000 to 1333 m | wobble |
| 3 | | cliff top east of the crest | 48 to 117 m (5th to 95th percentile) | trend |
| 3 | | cliff-top wiggle | std 112 m, but 5th to 95th percentile only -79 to +82 m (a few tracer outliers inflate the std) | wobble |
| 3 | | bays deeper than 40 m | 2 (46, 67 m) | wobble |
| 3 | | west dip slope 600 m from the crest follows the crest height no more than C3's does | Q2 picks the measure | wobble |
| 4 rounded | round the crest without moving it | crest height drop from step 3 | limit to ask | trend |
| 4 | | crest position move | limit to ask | trend |
| 4 | | cliff band stays steeper than 30 deg | C3 keeps a 30 deg cliff where it is 50 m high | trend |

Not settled yet (round 2): the step 3 tolerances, the cliff-top measure, the slow-part smoothing, and whether the schema's crest-height rows belong to step 3 or stay on the whole field. Step 4 limits and the test layout come in round 3.

## Round 1 questions

### Q1: what does "near C3" mean for a wobble?

![One noise draw's spread](../Visuals/m03-relief9-draw-spread.jpg)

Real numbers: 400 draws of the generator's own noise, bumps about 1.5 km apart, measured the way C3 was. The red lines are Seed 42's two draws at this spacing. Also found: the average draw comes out 1.19 times its dial, not 1.0, a small bias in how the noise is scaled. Flagged, not chased.

### Q2: which measure for "the ground beside the crest follows it"?

![C3 measured three ways](../Visuals/m03-relief9-measure-conflict.jpg)

All C3 and all real. The left group is round 4's measure. Its +600 m bar (0.02) is low because the tracer jumps at the north end. The middle group is the measure part 8's `m8_stripe.py` used. The right group also removes the slow rise and fall before comparing.

### Q3 and Q4: what step 1 shows and tests

![Step 1 section](../Visuals/m03-relief9-step1-section.jpg)

Black is today's step 1. The blue dashed line is an option: the same drawing fed only the recipe's trend values (`crest_m`, the middle cliff share 0.44, no bay, no drift). It changes the step-1 picture only; the generated field is unchanged.

## Your answers, round 1 (2026-11-20)

- Q1: **plausible draw.** A wobble passes if Seed 42's number sits inside the 90 % band that one draw of the noise gives at the C3-sized dial, worked out per measure from 400 draws.
- Q3: **trend values only.** Step 1 is drawn from the recipe's trend dials (`crest_m` 650, cliff share 0.44, no bay, no drift). Rule: crest 650 m at 1240 m E. The picture changes; the field does not.
- Q4: **C3's band slopes.** On the step-1 section: cliff 29 to 34 deg, apron 9 to 17 deg, dip-slope median 3.7 to 15.7 deg.
- Q2: you asked what the numbers mean. See below.

### Q2 again: what "the ground follows the crest" means

![Crest height and the ground 600 m west](../Visuals/m03-relief9-link-explained.jpg)

Both panels are real. Walk north along the crest (black), then along a path 600 m west of it on the dip slope (blue). Each line is drawn as up or down from its own straight trend. On C3 the slope path shares some of the crest's bumps but not all (link 0.53). On step 3 the crest has one big hump, from the crest-height drift, and the slope path copies it at a smaller size (link 0.99). That copy is the faint east-west banding west of the crest in the step-3 picture.

The choice is what to compare:
- **Line off:** compare the whole up and down, as drawn above. C3: 0.53 west, 0.68 east.
- **Slow part off:** first remove the long humps (over about 1 km), then compare only the short bumps. C3: 0.20 west, 0.42 east.

Step 3's fault is a long hump, so only "line off" can see it.

## Round 2 questions

### Q5: step 2, where the crest runs

![C3's crest per third](../Visuals/m03-relief9-step2-thirds.jpg)

Real C3. Draft: with the Seed's wander switched off, our crest's middle place in each third must sit inside C3's own wiggle band around C3's (1340 / 1140 / 1100 m E). The wander is tested on its own by the plausible-draw rule (C3 36 m). Bearings per third are dropped, because over 1 km they mostly measure the wiggle.

### Q6: step 3, the cliff top

![C3's crest and cliff top against step 3 (part 6)](../Visuals/m03-relief6-cliff-line.jpg)

From part 6, before the part 8 fix. C3's cliff-top wiggle has a standard deviation of 112 m, but 90 % of it lies within -79 to +82 m: a few tracer outliers inflate the standard deviation. The draft uses the 5th to 95th percentile spread (about ±80 m) instead.

### Q7: step 3, crest heights

![Crest height options (round 4)](../Visuals/m03-relief7-crest-height-options.jpg)

From round 4. Step 3 has only the slow crest-height drift; the saddles come in step 5. C3's slow part reads 23 m with round 4's smoothing (the measure that set `crest_drift_m`) and 10 m with part 8's. One deep saddle (171 m) gets smeared into the "slow" part, so the split is fragile. Flagged, not chased.

## Your answers, round 2 (2026-11-20)

- Q2: "whichever function better matches the undulation in C3". My reading: **line off**, because it keeps all of C3's ups and downs, while "slow part off" throws away C3's long humps. Confirmed in round 3.
- Q5: **all three.** Each third gets its own bearing test against C3's (2.6 / 12.1 / 9.9 deg). The whole line also keeps a master bearing (C3 7.8 deg over the window). And the crest's middle place per third must sit inside C3's wiggle band (wander off). Bearing tolerances follow the plausible-draw rule: the spread one wander draw gives, from 400 draws.
- Q6: **spread and median.** Cliff-top wiggle as half the 5th-to-95th percentile spread (C3 about 80 m), plausible-draw rule; our median distance east of the crest inside C3's 48 to 117 m.
- Q7: **slow drift, median and max.** Slow crest-height drift against 23 m (round 4's smoothing), plausible-draw rule; the schema's crest median (599 to 691 m) and max (747 to 913 m) at step 3. Crest min stays an xfail on the whole field.

## Round 3 questions

### Q8: step 4, rounding

![Step 3 against step 4](../Visuals/m03-relief9-step4-section.jpg)

Real, Seed 42, middle row. Rounding is there "so crests are round, not a knife edge" (`round_m` 40 [PH]). C3 has a measure of exactly that: the schema's crest sharpness, 98 to 134 m. Step 6's detail changes sharpness again later.

## Your answers, round 3 (2026-11-20)

- Q2: **line off**, confirmed.
- Q8: **sharpness and stays put.**
- Q9: **red until fixed.** One test per rule, no xfail; the strike test stays red as part of step 3.
- Handoff: this session writes the rules into the generator card; a new session builds the tests and runs the gate.

## Approved rules (2026-11-20)

All on Seed 42, measured over 0.2 to 3.2 km north, with part 8's tracers (crest: highest point, smoothed; cliff top: first cell east of the crest steeper than 30 deg).

**Plausible-draw band (Q1)**, for every wobble. Redraw the step's noise 400 times with the recipe's dials (Seeds other than 42, used only to size the band, not judged). From those draws take the 5th and 95th percentile and the mean, and move that spread onto C3's number:
- for sizes (spreads, percentages): C3 x (p5 / mean) to C3 x (p95 / mean);
- for angles, links and counts: C3 + (p5 - mean) to C3 + (p95 - mean).

Seed 42 passes if it sits inside. This is my reading of "0.5x to 2x C3" for measures that are not a dial themselves. The author can still change it.

| Step | Rule | C3 / limit | Kind |
|---|---|---|---|
| 1 ramp | Picture drawn from the trend dials only (`crest_m`, cliff share 0.44, no bay, no drift) | | change to the picture |
| 1 | crest at `crest_x_m` 1240 m E (within 1 cell), height `crest_m` 650 m (within 1 m) | dial | trend |
| 1 | cliff slope / apron slope / dip-slope median, on the section | 29-34 / 9-17 / 3.7-15.7 deg | trend |
| 2 bend and wander | crest's middle place per third, wander off | inside 1340 / 1140 / 1100 m E, -64 to +52 m | trend |
| 2 | crest wiggle (standard deviation off a line) | 36 m, band | wobble |
| 2 | bearing per third | 2.6 / 12.1 / 9.9 deg, band | wobble |
| 2 | master bearing, whole window | 7.8 deg, band | wobble |
| 3 fall and wobble | strike (schema row; existing test) | -1.2 to 12.8 deg | trend |
| 3 | crest median and max (schema rows) | 599-691 m, 747-913 m | trend |
| 3 | face width change row to row | 42 %, band | wobble |
| 3 | crest height above the floor, change row to row | 18 %, band | wobble |
| 3 | slow crest-height drift (round 4's smoothing: 400 m Gaussian) | 23 m, band | wobble |
| 3 | strongest repeat of the face slope at 150, 300, 500 and 800 m east of the crest | 1000 m or longer | wobble |
| 3 | cliff top east of the crest, median | 48-117 m | trend |
| 3 | cliff-top wiggle, half the 5th-95th percentile spread off a line | 80 m, band | wobble |
| 3 | bays deeper than 40 m | 2, band | wobble |
| 3 | link of the ground 600 m west of the crest to the crest height, line off | at most the top of the band around 0.53 | wobble |
| 4 rounded | crest sharpness (schema E3) | 98-134 m | trend |
| 4 | crest moves from step 3 (per-row median) / median height drop | at most 1 cell (20 m) / at most 20 m [PH] | trend |
| 4 | cliff-band median slope | 29-34 deg | trend |

**The gate.** Steps run in order. The first step with a failing rule stops the run: report its numbers, then show the author that step's picture. Each step needs the author's sign-off on its picture before the next step is judged. Steps 5 (zones), 6 (detail) and erosion are not touched until steps 1 to 4 are signed off. Every fix is grilled first, and fixes go from the lowest failing step upward. No fudge dials: a [PH] or [C3] value is never tuned to pass a rule.

Unchanged and still open from part 8: rubble tongues (trace row 6 GAP), the north river (row 9), the `_window_std` bias (an average draw comes out 1.19 times its dial).
