# Why the sim's result changes with step size

**Summary.** We ran the same recipe, the same Seed and the same 10 million years five times, cutting time into 20, 50, 100, 200 and 400 steps. The result should not depend on how finely time is cut. It does: the finer the steps, the more the land is worn down. The highest point drops from +232 m (20 steps) to -272 m (400 steps), and relief (highest minus lowest) shrinks from 501 m to 142 m. It has not settled by 400 steps. My first guess, that the single lowest cell was throwing the height statistics off, is ruled out: measuring from the 1st-percentile height instead gives the same drift. So the change is real, and the step length cannot be fixed yet.

**So what for the Patch:** until the result stops changing with step size, a tuned recipe tunes the step size as much as the geology. The step count has to be settled before re-tuning.

![Five runs, same recipe, only the step size changes](../Visuals/m03-step-convergence.png)

Picture: top row, hillshades of the final Patch (light from the north-west, vertical x2 at 20 m cells); the red ring marks the lowest cell. Bottom left, the height profile of the whole Patch for each run. Bottom right, height percentiles against step count. Data: `Tools/data/sim_out/converge/n*` (recipe `Tools/calibrate/best_so_far_recipe.json`, Seed 42, start noise 120 m).

## What the numbers show

| Steps | Step length | Highest (m) | Lowest (m) | Relief (m) | Hypsometric integral, from lowest cell | Same, from 1st percentile |
|---|---|---|---|---|---|---|
| 20 | 500 kyr | 232 | -269 | 501 | 0.25 | 0.24 |
| 50 | 200 kyr | 70 | -322 | 392 | 0.24 | 0.19 |
| 100 | 100 kyr | -44 | -349 | 305 | 0.24 | 0.19 |
| 200 | 50 kyr | -93 | -387 | 294 | 0.29 | 0.16 |
| 400 | 25 kyr | -273 | -414 | 142 | 0.43 | 0.34 |

The hypsometric integral is the share of the height range that the average point sits at (low = mostly lowland, high = mostly upland).

- The lowest cell always sits on the Patch edge, next to the ring.
- The coarse runs keep large smooth hills from the start noise. The fine runs wear them down and show more fine valleys.

## Possible causes (all `unverified`, not yet tested)

1. **Long steps under-erode.** The river-erosion solver stays stable at any step length, but stable is not the same as accurate: a long step may remove less rock than many short steps would.
2. **The run never settles.** The relief left at the end is mostly what remains of the 120 m start noise as it wears away. Its size then depends on how fast the solver wears it, not on a balance between uplift and erosion. The flat start (card start-surface) removes that noise, so the check has to be re-run on it.

Simplified: the hillshades hide absolute height, and the table carries it.
