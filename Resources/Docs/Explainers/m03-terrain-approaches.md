# How procedural terrain usually meets a reference target

> **Note (2026-12-11, clean-harness ticket 20).** The section "Where we are against this" is 2026-11-23 history: route C replaced family 5, and route C is frozen too. For sourced prior art see `Resources/Docs/Research/clean-harness-2026-12-08--inverse-procedural-terrain.md`.

**Summary.** There are roughly five ways people make terrain that looks like a real place. Games and film mostly use the fast ones: sculpted noise plus a quick erosion pass tuned by eye, or the real elevation data itself with procedural detail added. Methods that learn from real elevation data ("example-based") match a reference most directly. A physics simulation of tectonics and erosion over millions of years, which is what we built, is mainly a research method. It is slow to tune, and graphics papers that use it aim for "plausible", not "matches the statistics of one real place". We picked the hardest, least-travelled route. And the step everything needs (heights into Mesh Terrain in Unreal) is still untested.

**So what for the Patch:** the generator can probably be a faster, more common method that uses the Vicmap DEM directly, while the Unreal import route gets proven in parallel, since every method needs it.

All named tools and papers below are from memory and `unverified`; a research doc should confirm them before any decision rests on them.

## The five families

| Family | How the reference is used | Speed | Matches a real place? | Seed and dials? | Used by (`unverified`) |
|---|---|---|---|---|---|
| 1. Noise and shaping (layered noise, ridges, terraces, warping) | Tuned by eye against photos | Instant | Loosely, by hand | Yes, natural fit | Most games |
| 2. Noise plus erosion pass (water droplets, rock slumping) | Tuned by eye; height and slope charts at best | Seconds (GPU) | Looks eroded, not place-specific | Yes | World Machine, Gaea, Houdini terrain tools |
| 3. Real elevation data plus detail | The DEM is the base shape; procedural detail adds the small scale | Fast | Exactly, for the real area | Seed only varies detail | Flight sims and open-world games built on real places |
| 4. Example-based synthesis (stitch or learn from real DEM patches) | Real DEM patches are the building blocks, or the training data | Fast to moderate | Yes in character, new layout each Seed | Yes | Terrain-synthesis papers (patch-based, learned models) |
| 5. Physical landscape evolution (uplift plus river erosion over time) | Dials calibrated against DEM statistics | Slow, and hard to tune | Only if calibration succeeds | Yes | Research (Landlab, Fastscape); some graphics papers, aiming for plausibility |

Simplified: real pipelines mix these. Family 2 is often run on top of family 1, and family 3 often borrows family 2 for detail.

## A typical production pipeline for a real place

```mermaid
flowchart LR
  DEM["Real DEM (Vicmap 10 m)"] -->|base shape or examples| G["Generator (family 3 or 4)"]
  S["Seed + dials"] -->|"variation, detail amount"| G
  G -->|heightfield| E["Quick erosion and detail pass (family 2)"]
  E -->|"heights + masks (rock, flow)"| U["Unreal: import into Mesh Terrain"]
  U -->|surface| P["PCG: materials and scatter"]
  CHK["Checks: landform schema + author's eye"] -.->|"pass or fail"| E
```

Simplified: one possible arrangement; the masks and checks are our project's additions.

## Where we are against this

- We built family 5, the slowest to tune, and the only one that needs a convergence and calibration loop.
- Run time is no longer the main problem: a run now takes 20 to 140 s. The problem is that the result does not settle with step size, and that 13 statistics have to be hit by tuning dials.
- Every family ends at the same Unreal step (heights into Mesh Terrain), and that step is untested.
