# Terrain generation techniques

Research card: `m02-research-phase-2026-11-11--terrain-generation-techniques`. Written 2026-11-13.

## Summary

- A heightfield is a grid of ground heights, one number per spot. The Patch is one of these, 4×4 km.
- Every technique here is a way to fill that grid from a Seed. None of them needs a data file at launch.
- Noise (smooth random bumps layered at different sizes) makes the rough shape. Erosion makes it look like water and gravity shaped it.
- Hydraulic erosion means simulated water carving the ground. Thermal erosion means loose rock sliding down steep slopes.
- The best fit for the Grampians is not droplet erosion. It is a stream power model: push the land up, let rivers cut it down, stop when they balance. That gives branching valleys and ridges. This is how the 2016 Cordonnier paper and the 2023 Schott paper work.
- A newer trick (2026) fakes erosion detail per point, with no simulation. It is cheap and chunk-friendly.
- Free code exists with MIT licences (Schott, noise, droplet erosion). Two things to avoid: fastscapelib is GPL-3.0, and two repos have no licence, so their code is off limits.
- Prales (the author's reference) has no public write-up or repo that I could find. Only the Reddit post and trailer.
- Recommendation for the author: run a coarse stream power simulation at launch, then add noise and cheap erosion detail. Use offline runs only to tune numbers. Details below.
- Nothing about the same Seed giving the same terrain on every machine is confirmed. It is `unverified` throughout.

## Pipeline picture

```mermaid
flowchart LR
    S[Seed] -->|only randomness| N[Noise: rough hills and uplift map]
    R[Rule numbers from real data] -->|set heights, rock hardness| U[Uplift and hardness map]
    N --> U
    U -->|where the land rises| SP[Stream power: rivers cut valleys]
    SP -->|valleys and ridges| TH[Thermal erosion: steep slopes slump]
    TH -->|softened slopes| DT[Erosion filter: gullies and fine detail]
    DT -->|final heights| H[Heightfield 4x4 km]
    H -->|elevation, slope, flow| SC[Scatter rules for plants and rocks]
```

Simplified: the real graph will have more steps. The order is a candidate, not decided.

## The techniques

Cost is rough and comes from the sources named. Determinism is what the method allows in theory. `unverified` means nobody has tested it in this project.

| Technique | What it does | Landform it makes | Cost | Same Seed, same result? | Fit for Grampians sandstone |
|---|---|---|---|---|---|
| Layered noise (fBm, ridged) | Adds smooth random bumps at many sizes | Hills, rough ridgelines | Very cheap, per point | Yes if the only input is the Seed. Float maths across machines `unverified` | Good as a starting shape and for uplift. Looks natural but has no rivers |
| Droplet hydraulic erosion | Drops thousands of virtual raindrops that pick up and drop sediment | Gullies, softened slopes | 10 to 100 microseconds per droplet; 200,000 droplets took 10 to 20 s on one CPU thread (Nick McDonald) | Yes if one thread and a Seed-driven random source. Multithreading `unverified` | Medium. Makes slopes look worn, but does not form large river systems |
| Grid hydraulic erosion (Mei 2007) | Simulates water flow and sediment on the whole grid, on the GPU | Valleys, deposits | Fast on GPU; needs many steps | `unverified` (GPU maths can differ by machine) | Medium. Heavier to build than droplets |
| Thermal erosion | Loose material slides down slopes past a steep angle | Scree slopes, cliff-foot aprons | Cheap, a few passes | Yes, no randomness needed (`unverified`: not checked against a source) | Good. Sandstone cliffs shed rubble. Add after valleys form |
| Stream power uplift model | Land rises where an uplift map says; rivers cut down at a rate set by flow and slope; run until they balance | Branching valleys, sharp ridges, drainage that makes sense | Linear in grid size in the FastScape method (cost grows only in step with the grid) (Braun and Willett 2013). Drainage area is the costly step (Schott) | Yes in principle; serial order matters. `unverified` | Best. Ridges follow the uplift map, so tilted sandstone ranges can be painted in |
| River-first (Genevaux 2013) | Builds the river network first, then raises terrain around it | Valleys that always run downhill, lakes | Between simulation and noise; one write-up gives O(N² log N) (Fraser) | Yes if the random picks come from the Seed. `unverified` | Good for valleys. Weaker at sharp escarpments. This is the approach Prales describes |
| Analytical erosion (Tzathas 2024) | Solves the stream power maths directly instead of stepping through time | Same as stream power, faster | Faster than a simulation (the paper's claim; I read only the abstract) | `unverified` | Good, but I found no released code |
| Erosion filter (runevision 2026) | A noise-like filter that adds branching gullies to any heightfield, point by point | Gullies, ridges on slopes | Cheap and GPU friendly; no benchmark published | Yes: each point stands alone (`unverified`: not checked against a source) | Good for detail only. Needs a height grid under it |
| Rock layers (hard cap, soft base) | Make the erodibility differ by height or layer, so hard layers stand as cliffs | Escarpments, benches, mesas | Almost free on top of stream power | Yes | Very good, but this is my own idea for the Patch. No paper checked. `unverified` |
| Machine learning (GAN) | A trained image generator makes elevation maps | Realistic looking terrain | Training takes days (Fraser) | `unverified` | Rejected. Needs training data and has little control |

## Sources and licences

"Paper" means I can read and reimplement the idea. Reimplementing is allowed; copying code is not unless the licence says so.

| Source | What | Licence | Ship in the app? |
|---|---|---|---|
| [FastNoiseLite](https://github.com/Auburn/FastNoiseLite) | Noise library, C++ among others | MIT | Yes |
| [Sebastian Lague, Hydraulic-Erosion](https://github.com/SebLague/Hydraulic-Erosion) | Droplet erosion, Unity C# | MIT | Yes (port the idea to C++) |
| [Nick McDonald, SimpleErosion](https://github.com/weigert/SimpleErosion) and [blog post](https://nickmcd.me/2020/04/10/simple-particle-based-hydraulic-erosion/) | Particle erosion | No licence file on GitHub, so all rights reserved | No code. The blog explanation is fine to learn from |
| [dandrino, terrain-erosion-3-ways](https://github.com/dandrino/terrain-erosion-3-ways) | Compares simulation, river network and GAN | MIT | Yes |
| [H-Schott, StreamPowerErosion](https://github.com/H-Schott/StreamPowerErosion) | Code for the Schott 2023 paper | MIT | Yes |
| [fastscapelib](https://github.com/fastscape-lem/fastscapelib) | C++ landscape evolution library | GPL-3.0 | **Conflict.** GPL-3.0 would force the whole app open under GPL. Do not link it. Reimplementing from the paper is fine |
| [Landlab](https://github.com/landlab/landlab) | Python earth surface modelling | MIT | Offline tuning only (Python) |
| [bmelaiths, terrainHydrology](https://github.com/bmelaiths/terrainHydrology) | Python take on Genevaux 2013 | No licence file | No code |
| [runevision, erosion filter](https://blog.runevision.com/2026/03/fast-and-gorgeous-erosion-filter.html) | Shader filter | MPL 2.0 (stated in the post) | Yes, but MPL covers changes to those files, so keep them separate and published. Check before use |
| [Cordonnier 2016](https://inria.hal.science/hal-01262376) | Uplift plus river paper | Paper, no code found | Idea only |
| [Schott 2023](https://dl.acm.org/doi/10.1145/3592787) | Same idea, interactive, 80 to 600 m cells | Paper; code above | Idea and MIT code |
| [Genevaux 2013](https://dl.acm.org/doi/10.1145/2461912.2461996) | River-first terrain | Paper | Idea only |
| [Braun and Willett 2013](https://www.sciencedirect.com/science/article/abs/pii/S0169555X12004618) | The fast stream power solver (FastScape) | Paper | Idea only |
| [Mei, Decaudin, Hu 2007](http://www-evasion.imag.fr/Publications/2007/MDH07/) | GPU hydraulic erosion | Paper | Idea only |
| [Tzathas 2024](https://hal.science/hal-04525371) | Analytical erosion | Paper; no code found | Idea only |
| [Musgrave 1989](https://dl.acm.org/doi/10.1145/74333.74337) | Eroded fractal terrain, thermal erosion | Paper | Idea only |
| [Jako 2011](https://old.cescg.org/CESCG-2011/papers/TUBudapest-Jako-Balazs.pdf) | GPU hydraulic and thermal erosion | Paper (title read, page not loaded) | Idea only |

Paper licences were not checked line by line. I treat them as read-and-reimplement only.

## Project Prales (the author's reference)

- The Reddit post and the trailer title ("A Wilderness Generated from a Seed") are all I found. I searched for a repo, devlog or write-up and found none. The creator says there is no public build.
- I did not read the YouTube description (the fetch returned only page chrome), so a link there is `unverified`.
- What the creator says in the comments: a large-scale elevation pattern first, then hydrology from elevation and drainage flow, small streams merge into rivers, cliffs from steep jumps, a grid-based system, plants placed with coordinate-hashed randomness (the position itself is the random input), and "start with procedural terrain generation and hydraulic erosion".
- Useful for us: coordinate hashing is a clean way to get Seed-only randomness. Each point's random value depends only on the Seed and its position, not on the order things run in. This is `unverified` as a determinism guarantee.
- Prales is forest country with rivers. It does not describe sandstone escarpments.

## Offline or at launch?

Plan.md leaves this open. Scope.md says generation runs at launch with no load limit, and 60 fps is measured after loading.

| | Run the M03 simulation offline, ship rule numbers | Run it at launch, drive the terrain |
|---|---|---|
| What ships | A few tuned numbers | The sim code and the numbers |
| Fits "generation at launch" (Scope.md) | Only for the noise and filter part | Yes |
| Fits 60 fps | Yes, nothing runs during play | Yes, it runs before play. Scope.md measures after loading |
| Seed changes the whole terrain | No, only noise varies, the big shape is fixed by the numbers | Yes |
| Licence risk | Low (offline tools can be GPL or Python) | Must be our own code or MIT/MPL |
| Seed determinism | Easier to test, run once | Needs a determinism test (Nice tier) |
| Risk | Terrain feels samey between Seeds | Launch cost and threading bugs. Grid size needs a test |

**Recommendation (for the author to decide):** a hybrid.
- At launch, run a coarse stream power step (uplift map from Seed noise) on a modest grid, then thermal erosion and the erosion filter for detail.
- Offline, use the Victorian DEM (CC BY 4.0, from Plan.md) only to tune the numbers: ridge spacing, slopes, rock hardness.
- Why: Scope.md allows slow launches, the Seed then changes the actual shape of the Patch, and the offline step stays small and safe.
- Not measured: how long the launch step takes at the Patch's grid size. `unverified`. Schott's 80 to 600 m cells are coarser than a 10 m DEM, so the grid choice needs a test.

## Seed discipline

- Draw only from the Seed: noise, the uplift map, any random river or ridge picks, droplet starts.
- No randomness needed: thermal erosion, the erosion filter (position-driven), the stream power step itself.
- Risks: multithreading and GPU maths can change the order of float sums. `unverified`.
- Scatter may use its own random source (Scope.md). This doc does not cover scatter.

## So what for the Patch

Formation link: tilted sandstone ranges, ridges and escarpments, river valleys. The facts about how the Grampians formed are on the geology card. I use them here as `unverified` placeholders.

| Formation process (Grampians, `unverified` here) | Technique |
|---|---|
| Land pushed up into ranges | Uplift map from ridged noise, painted into tilted bands |
| Rivers cutting valleys between ranges | Stream power model |
| Hard sandstone cap over softer rock leaves cliffs | Rock layers (hardness varies by height) |
| Rubble below cliffs | Thermal erosion |
| Gullies and weathered faces | Erosion filter |

**Candidate M03 pipeline** (a proposal, not a decision):
1. Seed makes the uplift map from noise, shaped by rule numbers (range direction, spacing, heights).
2. Add a rock-hardness layer so cliffs form.
3. Run stream power on a coarse grid until the ridges and rivers settle.
4. Thermal erosion pass.
5. Upsample and add the erosion filter and fine noise.
6. Write heights to Mesh Terrain (still unproven at runtime, see Plan.md).
7. Export slope and flow for scatter rules.

## Open questions (placeholders, none guessed)

- What grid size and launch time are acceptable? Needs a test, not a guess.
- Does a coarse sim plus filter hold the sandstone cliff look, or does it need layered rock? Author's call after Review shots.
- Should the Nice-tier determinism test cover GPU steps? Deferred.
- Is MPL 2.0 acceptable for the erosion filter? Author to decide.
- Where does Mesh Terrain take height data? Open in Plan.md.
- Does the Prales YouTube description link a write-up? Not read.
- Grampians-specific numbers (ridge spacing, tilt, rock hardness) are waiting on the geology and data-source cards.
