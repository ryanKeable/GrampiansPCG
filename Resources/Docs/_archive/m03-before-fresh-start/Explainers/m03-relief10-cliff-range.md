# Step 1 stop: which C3 range for the cliff slope (relief part 10)

Written 2026-11-20. Seed 42. Question for the author; nothing fixed yet.

## Summary

- **What the gate checks at step 1:** the one east-west slice the generator draws, before anything else is added. One of its rules is the cliff, the steep rock band just east of the crest. Its slope must fall inside the range of cliff slopes that C3 (the real ground) shows.
- **Our cliff:** 31.9 deg (the dial says 32).
- **The catch:** C3 has no single cliff slope. Walk north along C3 and cut an east-west slice every 20 m. Each slice has its own cliff, mostly between 31 and 38 deg, with a few steeper ones. So "C3's range" depends on how those slices are boiled down to two numbers.
- **The three ways** give 29 to 34, 33.0 to 33.4, or 30.7 to 37.8. Ours passes the first and third and fails the second. Whether step 1 fails comes down to this choice, not to the terrain.
- **So what for the Patch:** the choice also sets step 4's "cliff stays steep" rule. Under A or C the gate moves on to step 2 (where the crest runs). Under B it stays on step 1, and the fix gets grilled first.

## The picture

![Which C3 range for the cliff](../Visuals/m03-relief10-cliff-range.jpg)

How to read it:
- **Grey bars:** C3's slices in the 0.2 to 3.2 km window. A bar's height is how many slices have that cliff slope. Most sit between 31 and 38 deg.
- **Red line:** our step-1 cliff, 31.9 deg.
- **Coloured bars:** the three candidate ranges. To pass, the red line has to fall inside the chosen bar.

| Option | How it is worked out from C3 | Range | Step 1 |
|---|---|---|---|
| A | The number written down in part 4; its script is gone, and I could not recreate it | 29 to 34 deg | pass |
| B | What I built: cut C3 into 5 north-south strips, take each strip's typical (median) slope, then the lowest to highest of those 5 | 33.0 to 33.4 deg | **fail** |
| C | The middle 80 % of all slices: the project's usual rule for things that occur many times (erosion grill Q6) | 30.7 to 37.8 deg | pass |

B is very narrow because taking each strip's typical value smooths away how much real slices differ. Even C3's own middle slice (32.2 deg) falls outside it.

**Recommendation: C.** It is the rule the project already uses, it keeps C3's real spread, and it can be recomputed from C3 at any time. The apron's range under C is 7.5 to 15.3 deg (ours 12.0, passes).

Simplified: each slice's cliff is measured as the drop over the width of its steeper-than-30-deg cells, so a slice whose cliff is broken by a ledge reads gentler than it looks.

## Your answer (2026-11-20)

C, but narrower: the **middle 50 %** of C3's slices (p25 to p75). Cliff 31.7 to 34.3 deg, apron 8.0 to 13.1 deg. Step 1 passes (cliff 31.9, apron 12.0). The same range is used for step 4's cliff band.

![Option C, narrowed](../Visuals/m03-relief10-cliff-range-narrow.jpg)
