# Why nonlinear creep is slow: the edge cliff

**Summary.** Nonlinear creep (the slope-smoothing step that speeds up on steep slopes) splits each 500,000-year step into small steps. One link (the connection between two neighbouring cells) sets the size of those small steps for the whole grid: the steepest one. In a test run, that link was within 2 cells of the grid edge in 6,119 of 6,120 small steps. The edge cells never rise, while the cells next to them rise 15 m per step, so a cliff of about 75° builds there. That cliff sits in the ring (the 500 m buffer cut away before the Patch is saved), so it never shows in the terrain, but it makes the whole run slow.

So what for the Patch: the cost comes from the ring, not from the Patch. A fix inside the ring should leave the Patch nearly unchanged (`unverified` until tested).

```mermaid
flowchart LR
  A["Grid edge cells held at height 0"] -- "so" --> B["Cells next to them rise 15 m per step"]
  B -- "so" --> C["Cliff about 75° at the edge (slope 3.75)"]
  C -- "so" --> D["Steepest link on the grid sits in the ring"]
  D -- "so" --> E["Small step shrinks to about 500 years"]
  E -- "so" --> F["About 1,000 small steps per big step: 8 min run"]
```

Simplified: the chart shows one cause. Steep links inside the Patch also add cost, but they were the steepest in only 1 of 6,120 small steps.

## Measurements (2026-11-19)

| Run | Creep rate | Small steps | Run time |
|---|---|---|---|
| Best recipe so far | 0.005 | not counted | over 11 min, stopped |
| Same, creep rate lowered | 0.001 | 20,448 over 20 steps | 8.3 min (run alone) |
| Same, creep rate lowered | 0.0001 | not counted | 4.0 min (CPU shared with the 0.001 run) |
| Same, safety margin (`courant_factor`) 0.5 instead of 0.2 | 0.001 | failed after 571 | slopes ran to infinity: unstable |

Where the steepest link sat (6-step test run, creep rate 0.001): 0 cells from the edge in 153 small steps, 1-2 cells in 5,966, further in 1. Median steepest slope 3.75 (about 75°).

Tried and reverted (2026-11-19): ramping uplift from 0 at the grid edge to full at the Patch edge. At creep rate 0.0001 it still needed 4,899 small steps over 20 big steps, and it changed the Patch a lot: average height difference 58 m, relief p95-p5 went from 422 to 483 m. At 0.005 it was still running after 5.5 min, so it was stopped.

Source of the step-size rule: Landlab 2.11, `landlab/components/taylor_nonlinear_hillslope_flux/taylor_nonlinear_hillslope_flux.py`, lines 264-279 (step size) and 304-306 (the small-step loop).
