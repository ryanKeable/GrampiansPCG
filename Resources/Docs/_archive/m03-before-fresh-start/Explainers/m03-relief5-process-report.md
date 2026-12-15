# Relief part 5: weak zones instead of ripples (Seed 42)

Written 2026-11-20. Seed 42 only. Follows `m03-relief5-slope-build.md` (what C3's slopes are built from, and your four choices).

## Summary

- **What changed:** the row wobble (stripes) and the ledge beds (ripples) are gone. In their place are **weak zones**: snaking cracks in the rock, roughly at right angles to the crest. They are soft and start 20 m low, so erosion cuts along them. The crest also moved to C3's position (1240 m E at the centre, bend 2 to 7 deg).
- **What matches C3 now:** crest position (1340 / 1220 / 1100 m E against C3's 1340 / 1240 / 1080). Strike passes for the first time. Spurs near the crest are about 560 m apart (C3: 460 to 580). Valley direction spread is close (34 % of length turned more than 30 deg; C3 41 %). Stripes 600 m east of the crest are halved (0.35 correlation; was 0.68; C3 0.0).
- **What doesn't match (my look at the picture):** the weak zones come out as **narrow sharp grooves**, like scratches on a smooth slope. C3 has **broad hollows between fat, rounded spurs**, with V-shaped contours and a ragged crest. Erosion barely widens our grooves (median lowering 2 m). The crest is now too smooth (height wobble 13 m; C3 55 m), and only 1 of 8 crest saddles sits at a valley head (C3: 6 of 7).
- **Two older faults found:** a 5 km-high wall in the south margin (fixed), and the apron's fan lobes still make stripes on the east face (not fixed; outside this part).
- **One new fault:** with the crest moved, the north river now leaves off the north edge after 3 cells, so erosion cuts no meander. This needs your call (end of this report).
- **So what for the Patch:** the weak-zone rule puts valleys in the right places and directions, but not at the right width or depth. I stopped rather than tune the [PH] width and depth dials. Options are at the end.

## Pictures

West half up close: C3 (left) against Seed 42 after erosion (right), same scale, 25 m contours. Look for: C3's broad hollows and fat spurs, against our thin grooves. Our grooves also carry on east across the cliff (x about 1300 to 1600).

![C3 and Seed 42 west half, after erosion](../Visuals/m03-relief5-west-half-pair.jpg)

Final field beside C3 (whole Patch). The diagonal stripes on the east face (right of the crest) are the fan lobes.

![Final field, Seed 42, beside C3](../Visuals/m03-relief5-finals.jpg)

Base steps 1 to 6 before erosion. Step 3 has no row wobble now, but the fan-lobe stripes on the east face remain. Step 5 has no ledge lines.

![Base steps, Seed 42](../Visuals/m03-relief5-base-steps.jpg)

## What the new rule does

```mermaid
flowchart LR
  A["2 bend (now 2 to 7 deg, crest at 1240 m E)"] -->|"then"| B["3 crest falls south (no row wobble)"]
  B -->|"then"| C[4 rounded]
  C -->|"then"| D["5 zones: weak zones, 20 m low and soft (no ledges)"]
  D -->|"soft rock steers"| E[erosion]
  E -->|"should cut"| F["valleys and spurs ~500 m apart"]
```

Simplified: steps 1, 4 and 6 are unchanged; the zones step still adds the spur, tors, upland and hill.

In plain words: each weak zone is a snaking line, drawn in the crest's own directions, so it turns with the bend. Each line runs about twice as long across the crest as along it, which gives C3's spread of valley directions. The lines are strongest at the crest and fade out 1.2 km west and 0.5 km east [C3]. Where a line crosses the crest it lowers it a little (the notch).

## Numbers: C3 against Seed 42

Measured with the same scratch scripts as the slope-build explainer (thresholds mine, rough).

| What | C3 | Seed 42 before erosion | Seed 42 after erosion |
|---|---|---|---|
| Crest position, N / mid / S (m east) | 1340 / 1240 / 1080 | 1340 / 1220 / 1100 | same |
| Crest bump still felt 600 m east (correlation; 0 = gone) | 0.0 | 0.39 | 0.35 |
| Crest bump still felt 300 m west (1 = same bump) | 0.86 | -0.08 | -0.10 |
| Crest height wobble (m, standard deviation) | 55 | 13 | 13 |
| Spurs 200 m west of the crest: count, spacing, height | 7, 580 m, 42 m | 5, 740 m, 24 m | 8, 560 m, 31 m |
| Spurs 400 m west | 7, 460 m, 29 m | 5, 590 m, 21 m | 7, 580 m, 23 m |
| Spurs 700 m west (C3's merge to fewer, wider) | 3, 830 m | 4, 540 m | 5, 520 m |
| Crest saddles at a west valley head | 6 of 7 | 2 of 7 | 1 of 8 |
| Valley direction, 10th to 90th percentile off a right angle (deg) | -54 to +41 | -59 to +21 | -64 to +26 |
| Share of valley length more than 30 deg off | 41 % | 26 % | 34 % |
| Dip-slope steps, longest along the crest | 140 m | 620 m | 500 m (was 1460) |
| Height range along a line 500 m west of the crest (m) | 133 | 58 | 59 |

Schema rows: 26 of 50 pass before erosion and 26 after (part 4, Seed 42: 26 before, 23 after). The E1 strike row now passes (10.4 deg; C3 -1 to 13). Crest height median is 706 m against C3's 599 to 691, a near miss after the wobble went; not refitted.

## Faults found on the way

1. **South-margin wall (fixed).** About 2.8 km south of the Patch centre, the crest falls below the valley floor. The apron formula then had a negative drop, so it climbed east to about 5 km high. This was already there in part 4 (checked with the old crest settings). It blocked drainage south. Fix: the apron's drop can't go below zero. The Patch itself never had it; the margin did.
2. **North river leaves at once (new, open).** The north inflow enters at the lowest cell between the crest and the apron toe. With the crest at C3's spot, that is the toe. There the floor runs diagonally (the face widens north), so the steepest step is off the north edge. Before the move, the entry was pinned to the east side of the grid and the trunk crossed the Patch (234 cells on the test grid). The meander test is now an expected failure with this reason.
3. **Fan-lobe stripes (old, open).** The apron's width is set once per east-west row (lobes), so the east face shows diagonal stripes, the same kind of fault as the row wobble. Not part of the approved fix.

## Choices for you (next part)

The groove problem: the weak zones are 80 to 160 m wide along the crest (measured 300 m west of it) but only their middle is cut, 20 m deep [PH] with sharp sides, and our erosion is too weak to round them into hollows. C3's hollow width is not measured yet; half the spur spacing (about 250 m) is a rough guess. Options, smallest first:

1. **Wide soft zones, recommended.** Same lines, but lowered as a smooth trough across a hollow width measured on C3 first, rather than a slot. The depth comes from C3's spur height (30 to 40 m) [C3], not a placeholder.
2. **Stronger erosion on soft rock.** Leave the zones thin and let erosion widen them. This is the research route, but our erosion has stayed weak since part 3.
3. **Both.**

The north river needs a rule for where it enters: pinned to a point measured on C3's north edge (not measured yet; the ring survey gives only the south exit, about 1800 E), or kept as "lowest cell" but forbidden to step back off the edge it came in from.

## Checks

- `pytest relief`: `36 passed, 3 xfailed` (xfails: crest minimum as before; crest median 706 m; north-river meander).
- Held-out grep `rg -n "check.json|C2|C4|C5|C6|window_a" Tools/relief`: prints nothing.
- Pictures: I looked at the base steps, the finals and the west-half pair. The groove finding above is from that look. Look and feel is your call.
- `unverified`: whether the weak zones are geologically joints or faults in this part of the Grampians (the kind of process is cited; their direction and spacing come from C3, not geology).
- Part 4's report output is backed up at `Tools/data/relief_out/report_part4_backup/`.

## Autopsy

- **Process:** the numbers (spacing, direction) passed before I looked, and the look showed they hid the main fault (width). For terrain shape, the picture check has to come before any "it matches" claim. I also lost time to two faults outside the plan (the margin wall, the trunk), found only because a test failed.
- **Outcome:** stripes and ripples are gone, and the crest position and strike now match C3. The dip slope still doesn't look like C3: thin grooves, not hollows and spurs.
