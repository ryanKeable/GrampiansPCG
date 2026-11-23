# How C3's slopes are built, and why steps 3 and 5 look like ripples (relief part 5)

Written 2026-11-20. Seed 42 only. Your review of the base steps: "the fall, wobble pass is too parallel, there is no directional change on the y during the process. the zones look like ripples and do not match how the slopes are built in c3".

## Summary

- **C3's west slope is a comb of spurs, not a set of steps.** Spurs (short ridges) run down the dip slope at right angles to the crest, about 450-600 m apart near the crest. Valleys between them merge going west (Y shapes), so 700 m out there are fewer, wider spurs (about 830 m apart). They fade into the plain about 1-1.2 km west of the crest.
- **The crest's ups and downs are the valley heads.** 6 of C3's 7 crest saddles sit within 60 m of a west valley head. So the crest's height wobble is local: it carries down the spurs to the west, and dies out about 500 m east of the crest, on the apron.
- **Our step 3 does the opposite.** Its wobble raises or lowers a whole east-west row, so each bump runs right across the face and apron as an E-W stripe (still 0.68 correlated 600 m east of the crest; C3: 0.0).
- **Our step 5 adds lines C3 doesn't have.** The ledges are steps parallel to the crest, one of them 1460 m long. C3's steep steps on the dip slope are short (at most 140 m along the crest) and are mostly the side walls of spurs.
- **Fall lines turn with the bend in C3.** The west slope falls WSW in the north and W in the south; the face falls at right angles to the crest (within 0-11 deg). Ours is 10-24 deg off.
- **So what for the Patch:** the dip slope needs a rule that cuts valleys down it, at right angles to the bending crest, with their heads notching the crest. That one rule replaces both the row wobble and the ledge stripes. Built on 2026-11-20 as snaking weak zones; the result is in `m03-relief5-process-report.md`.

## Pictures

Your review picture: Seed 42 base steps (rows: C3, then steps 1 to 6).

![Base steps, Seed 42](../Visuals/m03-relief4-1-base-steps.jpg)

C3's west half up close (10 m DEM, 0-2800 m east, whole north-south height, 25 m contours). This is the real ground, not simplified. Look for: the dark fingers running west off the crest (spurs, with steep side walls), the V-shaped contours pointing east into the crest (valley heads), and the smooth, evenly spaced contours on the east side (the apron).

![C3 west half, 10 m hillshade and contours](../Visuals/m03-relief5-c3-west-half.jpg)

## What C3 is built from, against Seed 42

Measured on C3 at 20 m and on Seed 42's base steps (scratch scripts, numbers only). N, mid and S are the thirds of the window, north to south.

| What | C3 | Seed 42, step 3 (fall, wobble) | Seed 42, step 5 (zones) |
|---|---|---|---|
| West-slope fall direction, N / mid / S (deg, 270 = due west) | 252 / 259 / 270 | 276 / 277 / 254 | 273 / 275 / 251 |
| Face fall direction minus the crest's right angle, N / mid / S (deg) | +11 / +9 / 0 | +16 / +10 / +24 | about the same |
| Crest bump still felt 600 m east of the crest (correlation, 1 = the same bump) | 0.0 | 0.68 | 0.52 |
| Crest bump still felt 1 km west of the crest | 0.8 | 0.94 | 0.3 |
| Crest height wobble, after removing the fall (m, standard deviation) | 55 | 22 | 23 |
| Height range along a line 500 m west of the crest (m) | 133 | 29 | 74 |
| Dip-slope ridges and hollows running down-dip (share E-W) | about 60 % | 100 % (3 long stripes) | 22-33 % |
| Spurs near the crest: spacing, height above the valleys | 460-580 m, 30-40 m | none | none |
| Dip-slope steps: longest along the crest | 140 m | none | 1460 m |
| Crest saddles that sit at a west valley head | 6 of 7 | n/a | n/a |
| Crest position, N / mid / S (m east) | 1340 / 1240 / 1080 | 2020 / 1740 / 1540 | same |

Simplified: "spur", "valley" and "step" are found by thresholds I chose (plan curvature above the 85th percentile, peaks over 15 m, slope over 1.4 x the row median). The numbers are rough. Why the valleys formed (water cutting along joints in the hard cap) is my reading, `unverified`.

## Section shapes

- Averaged along the crest, C3's and Seed 42's E-W sections are close (for example, 600 m west of the crest: C3 -208 / -218 / -165 m, Seed 42 -307 / -196 / -110 m below the crest, N / mid / S). So the "tent" look in single sections is not the average shape. It is that each of our rows is smooth, while each C3 row crosses spurs and valleys, so it climbs in steps.
- C3's N-S lines vary 79-140 m along strike; ours 8-84 m. Same cause: no spurs and valleys to cross.

## Directions, in pictures (your question 2)

![How directions reach the slopes: now against C3](../Visuals/m03-relief5-slope-directions.svg)

Top-down sketches, north up, west on the left. Simplified: the crest, stripes, ledges and valleys are drawn to show the idea, not traced from the data; counts and spacings are invented for clarity.

1. **Step 2 already turns with the bend.** The profile is drawn by east-west distance from the bent crest, so every contour is a copy of the crest line. Water runs at right angles to the contours, so the fall lines turn with the bend. I measured this on step 2: within 0.5 deg of a right angle to the crest. So "whole profile in crest directions" would change almost nothing, and I've dropped it.
2. **Step 3 is where the direction goes.** The wobble is one number per east-west row, so each crest bump becomes a stripe running due east-west across the face and apron, whatever the bend. That's the "no directional change on the y" you saw.
3. **Step 5 adds lines in one direction only.** The ledges are unbroken lines parallel to the crest.
4. **C3 does neither.** Its valleys run at right angles to the crest, so they turn with the bend (WSW in the north, W in the south). They notch the crest at their heads, merge going west, and are short on the east side.

One smaller difference, not part of this fix: our face's fall lines lean 10-24 deg south of the right angle (C3: 0-11 deg), because the crest's fall to the south is applied to the whole row. I'd leave it until the slope rule is in.

## What the proc-gen research says (your question 1)

From `Resources/Docs/Research/m03-terrain-modelling-2026-11-11--procgen-relief-methods.md`:

- **No tool draws the valleys.** Gaea, World Machine, Houdini and World Creator all build a base shape, add noise detail, add rock hardness, then let erosion cut the valleys. Our generator card says the same: the detail should give "faces spurs and hollows for erosion to follow".
- **Valley spacing comes out of erosion.** It depends on slope length and the balance of erosion processes (Perron 2009, via the earlier research card). It is not a number you set.
- **Evenly spaced straight gullies ("comb channels") are a known failure.** That was iteration 10. So whatever we add must branch, as C3's valleys do. This is also why "spur comb" was a bad name for my first proposal.
- **One drawn method exists:** the runevision gully filter (MPL-2.0) makes stripes that follow the slope direction, point by point. The research places it as optional fine texture after erosion, under 60 m. C3's valleys are about 500 m apart, so it's the wrong scale for them.

**So what for the Patch:** the research route is to give erosion a start surface that already leans the right way: detail stretched down the fall line, in the crest's own directions, strongest near the crest and fading out about 1.2 km west and 0.5 km east. Erosion then cuts the valleys. The row wobble and the ledges go. The risk is that our erosion has been weak (part 3), so the check after erosion has to look for the spurs, not just the before picture.

## Do the valleys follow weak rock? (your follow-up to question 2)

You're right that they don't run straight. On C3's dip slope I traced every channel draining more than 0.02 km2 (smoothed over 140 m):

| Valley direction against a right angle to the crest | C3 |
|---|---|
| Middle value | 7 deg (so on average they do cross at about a right angle) |
| Typical turn either way (median, ignoring sign) | 22 deg |
| Share of valley length turned more than 30 deg off | 41 % |
| 10th to 90th percentile | 54 deg one way to 41 deg the other |

So each valley crosses the slope roughly at right angles overall, but snakes along the way, and almost half its length is well off that line.

What the research says about why:

- **Grampians geology (M02, `m02-research-phase-2026-11-11--grampians-geology.md`):** the quartz sandstone "cracks along joints, drops blocks" [A, B]; "ranges cut by valleys along faults" [B]. Joints are cracks in the rock; a fault is a crack the rock has slipped along. So the kind of process, valleys cutting along cracks and weak zones, is cited.
- **Our relief gap doc (`m03-direct-ridges-relief-gap.md`):** over a long drainage history "streams join into a few branching valleys that follow soft rock and faults" (its reading of the same sources).
- **Proc-gen research:** the tools make erosion follow weak rock with a hardness mask: World Machine's Hardness Mask, Houdini's per-point Erodability mask, Gaea's Stratify (broken rock in local zones). That's the standard way to steer valleys.
- **Not researched:** the direction and spacing of the Grampians' joints themselves. By the precision rule I wouldn't research them further: the kind of process is cited, so the numbers come from C3 (the valley directions above) as rough values.

**So what for the Patch:** the start surface gets snaking weak zones (joints and fracture zones), roughly across the crest but wandering by C3's spread. They are soft in the hardness map, and a little low in height, so erosion finds them and cuts the valleys along them. Weak zones that cross the crest notch it, which gives the saddles.

## Decision and result

You chose (2026-11-20): snaking weak zones, detail down the fall line, drop the ledge beds, and re-read the crest position and bend from C3. Built and run on Seed 42. Result, pictures and next choices: `m03-relief5-process-report.md`.

```mermaid
flowchart LR
  A[2 bend, wander] -->|"then"| B[3 crest falls south, no row wobble]
  B -->|"then"| C[4 rounded]
  C -->|"then"| D["5 weak zones: soft, a little low"]
  D -->|"erosion cuts along them"| E[valleys and spurs]
  D -->|"where they cross the crest"| F[crest notches]
  D -->|"replaces"| G[ledge stripes]
```

Simplified: the zones step keeps the tors, upland and remnant hill.
