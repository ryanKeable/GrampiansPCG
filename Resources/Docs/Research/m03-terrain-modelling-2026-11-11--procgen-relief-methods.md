# Procedural relief: how others build it and check it

Research card: `m03-terrain-modelling-2026-11-11--procgen-relief--research`. Written 2026-11-19. Brief: `Resources/Docs/_archive/handoff/m03-procgen-relief.md`. Method: primary sources only where I could open them; anything I could not open is marked `unverified`.

## Summary

- Every terrain tool I checked (Gaea, World Machine, Houdini, World Creator) builds mountains in the same order: **a base shape, then noise detail, then layered-rock steps, then erosion (water first, then slumping rock), then checks**. The erosion comes last and works on a surface that already has the right large shape. Our round 2 failed at exactly this point: the surface was too smooth for the erosion to work on.
- **Layered rock is a normal input.** Houdini's water-erosion node has a "strata erodability" ramp (hardness by depth below a reference surface). World Machine's Erosion has a Hardness Mask. A 2011 GPU paper has a "local hardness factor". So "hard cap over soft rock makes the cliff" is standard practice, and no one draws the cliff profile by hand.
- **Our `Tools/forces` layer stack can act as the hardness map, partly.** It gives hard or soft at any point of an east-west cross-section. It must be re-read at the current ground height as erosion lowers the surface, it has no north-south variation, and its thicknesses are placeholders. Details in the gap list (Q2).
- **Scale.** Houdini sets erosion size in metres and says the smallest feature is 3 cells (60 m for us). Our 200 x 200 grid holds about one or two ridge spacings, so the erosion has little room to branch. A 2019 paper shows that the water-routing rule changes valley spacing with grid size. This is a likely cause of our comb, and it is untested here.
- **Checking.** The only published test that links a statistic to what people see is PTRM (2019): a histogram of 10 landform classes called **geomorphons**. It found that synthetic terrain lacks valleys, ridges and hollows. Its weights were fitted on 200 m cells, not our 20 m, so we reuse the idea (histogram distance to C3), not the numbers.
- **Portable choices.** Noise (FastNoiseLite, MIT), droplet erosion (Lague, MIT), per-cell grid erosion and talus slumping (a few hundred lines of C++), and a gully filter (runevision, MPL-2.0). Avoid GPL code (fastscapelib is GPL-3.0; read only).
- **What I could not open:** Galin 2019 review, Cordonnier 2016 and 2017, Mei 2007, Musgrave 1989 and Braun-Willett 2013 were blocked or paywalled. Claims from them are `unverified`.

Terms, once each. **Heightfield**: a grid of heights; here 200 x 200 cells of 20 m. **Hydraulic erosion**: running water cutting and carrying soil. **Thermal erosion (talus slumping)**: loose rock sliding down until it rests at its **angle of repose** (steepest stable pile). **Stream-power incision**: the rule that a river cuts down faster where there is more water and a steeper bed. **Flow routing**: choosing which neighbour a cell's water goes to; **D8** sends it all to the one steepest neighbour, **multiple flow direction** (MFD) splits it. **Comb channels**: evenly spaced straight parallel gullies, like comb teeth. **Hardness map**: a number per place saying how hard the rock is to erode. **Strata**: stacked rock layers. **Cuesta**: a hard layer tilted over soft rock, steep on one side. **Geomorphon**: one of 10 landform labels (peak, ridge, shoulder, spur, slope, hollow, footslope, valley, pit, flat) given to each cell by comparing it with its neighbours in 8 directions.

## Pipeline table: tools and studios by step

Cells say what the source documents. "Not read" means I did not find or open that page, so no claim is made.

| Source | Base shape and noise | Layered rock (strata, terraces, hardness) | Hydraulic erosion | Thermal erosion | Scale and failure notes |
|---|---|---|---|---|---|
| [Gaea](https://docs.gaea.app/using/using-gaea/understanding-erosion/erosion_2/index.html) (commercial) | Not read | [Stratify](https://docs.quadspinner.com/Reference/Erosion/Stratify.html): broken rock layers in local zones, each independent; [Terraces](https://docs.gaea.app/reference/nodes/surface/terraces): stepped terraces. Neither page says hardness changes the erosion | Erosion_2: Duration, Downcutting, Erosion Scale (largest gully size), three sediment loads | Linked from Stratify; not read | Run larger Erosion Scale before smaller; several short runs keep shape better than one long run; heavy bed load swamps fine detail |
| [World Machine](https://help.world-machine.com/topic/device-erosion/) (commercial) | Not read | Erosion has a **Hardness Mask** (1.0 = current hardness, 0.0 = lowest) | Standard (no deep gullies) or Channeled (extra gullies); "Geological-time" mode adds Uplift; "Faster" mode shows axis-aligned artifacts | [Thermal Erosion](https://help.world-machine.com/topic/device-thermalerosion/): talus, Repose Angle (real talus about 30 to 40 degrees), a talus production mask | Erosion is among the slowest devices; tiled builds can differ from single builds |
| [Houdini HeightField Erode](https://www.sidefx.com/docs/houdini/nodes/sop/heightfield_erode.html) and [Hydro](https://www.sidefx.com/docs/houdini/nodes/sop/heightfield_erode_hydro.html) (commercial) | Not read | Hydro node: bedrock reference layer, per-point Erodability mask (0 = granite-like, 1 = loose dirt) and a **Strata Erodability ramp** (hardness by depth below bedrock) | Erode: hydro plus thermal in one node; Erosion Feature Size in metres; sediment, debris and flow layers | Weathering Force, Cut Angle, Repose Angle | Smallest feature is 3 x cell size; results "very similar" if input resolution changes; high Bank Angle looks jagged |
| [World Creator](https://docs.world-creator.com/reference/terrain/biome/filters/advanced-erosion/hydraulic-sediment) (commercial) | Not read | Hydraulic Sediment filter has sediment layers with varying erodability (search snippet only, `unverified`) | Hydraulic plus thermal in one filter | Combined with hydraulic | Not read |
| [runevision gully filter](https://blog.runevision.com/2026/03/fast-and-gorgeous-erosion-filter.html) (code MPL-2.0) | Works on any height function that also gives its gradient | None | Not a simulation: stripes follow the slope direction and repeat over octaves | None | Per-point, chunk-friendly. Artifacts: loops where ridges join, drainage lines that stop part-way; altitude is a weak guide for "valley or peak" |
| [Jakó and Tóth 2011](https://old.cescg.org/CESCG-2011/papers/TUBudapest-Jako-Balazs.pdf) (paper, non-peer-reviewed) | Diamond-square start terrain | Local hardness factor R(x,y) changes the thermal talus angle | Grid "virtual pipe" water model after Mei 2007 (Mei itself not opened) | Talus angle per neighbour, moves material to lower neighbours | Designed for parallel hardware; stability fixes added |
| [Lague droplet erosion](https://github.com/SebLague/Hydraulic-Erosion) (MIT) | Not included | None | Iterative erosion (droplets per Beyer's thesis, `unverified`) | None | Not read |
| [Génevaux 2013](https://perso.liris.cnrs.fr/eric.galin/Articles/2013-river-networks.pdf) and [Kelley 1988](https://courses.cs.duke.edu/cps124/fall02/resources/p263-kelley.pdf) (papers, read in the earlier card) | Draw the river tree first, then fill heights | None | None (rule-based tree) | None | See `m03-terrain-modelling-2026-11-11--network-first-terrain.md` |

## Recommended pipeline

Each step names the method it comes from. All numbers (sizes, counts, angles) are placeholders to be set from C3 statistics, not from these sources.

```mermaid
flowchart TB
  subgraph R1 ["Build the start surface"]
    direction LR
    A["1 Layered base"] -->|"bedrock + hardness"| B["2 Pre-erosion detail"]
  end
  subgraph R2 ["Erode, large to small"]
    direction LR
    C["3 Valley cutting"] -->|"valleys cut"| D["4 Gully pass"] -->|"gullies on walls"| E["5 Slumping"]
  end
  subgraph R3 ["Finish and check"]
    direction LR
    F["6 Gully texture, optional"] -->|"final heightfield"| G["7 Check against C3"]
  end
  R1 -->|"rough surface"| R2
  R2 -->|"cliffs steep, soft bands relaxed"| R3
  R3 -.->|"fail"| H(["Change dials, not the check;<br/>rerun from step 2"])
```

| # | Step | What it does | Method |
|---|---|---|---|
| 1 | Layered base | Tilted hard-soft stack gives bedrock height | Hardness by depth (Houdini strata ramp; Tools/forces lookup) |
| 2 | Pre-erosion detail | Ridged fractal noise plus domain warp, sized in metres | FastNoiseLite (MIT), Musgrave ridged noise (unverified) |
| 3 | Valley cutting | Stream-power incision with uplift, multiple-flow-direction routing, K from the hardness map | Cordonnier 2016 (unverified), ESurf 2019 routing |
| 4 | Gully pass | Grid pipe-model water erosion, feature size at least 3 cells | Mei 2007 via Jako 2011, Houdini feature-size rule |
| 5 | Slumping | Talus angle varies with hardness | Jako 2011 hardness factor, World Machine thermal repose |
| 6 | Gully texture, optional | Per-point filter at load time; the final heightfield is also written as a 16-bit PNG | runevision filter (MPL-2.0) |
| 7 | Check against C3 | Geomorphon histogram plus the existing band, slope and spacing numbers. On a fail, change dials, not the check, and rerun from step 2 | Jasiewicz and Stepinski, PTRM |

Simplified: step 3 is the part most likely to be replaced (see gap list Q3). Invented: the order of 3, 4 and 5 is my reading of Gaea's "larger scale first" advice and the tools' hydro-then-thermal order; no source gives it for a 4 km window. Steps 3 to 5 may run in short alternating rounds (Gaea: several short runs keep shape better than one long run).

Why each step, in one line each:
1. Cliffs and benches come from rock hardness, not from a drawn profile (Houdini strata ramp, World Machine hardness mask, Jakó hardness factor).
2. Round 2 failed because the start surface was too smooth. Noise at every size gives the erosion something to organise (Perron 2009, read in the earlier card, links evenly spaced valleys to the slope length and erosion balance; that no tool doc says "add noise first" is itself a gap, B below).
3. Water routing that splits flow (MFD) made valley spacing steadier across grid sizes in [ESurf 2019](https://esurf.copernicus.org/articles/7/67/2019/esurf-7-67-2019.html), while single-direction routing made it change with resolution. Which routing our Landlab run used, and whether it explains the comb, is `unverified`.
4. Houdini says the smallest erodable feature is 3 cells, so gullies below 60 m are not worth simulating; use step 6 or noise for finer texture.
5. Without hardness-aware slumping, soft and hard bands relax to the same angle and the cliff band is lost.
6. Needs only height and gradient, so it can run per chunk in PCG at load time (Nice tier).
7. See Q4 below.

## Gap list

Gaps 1 to 5 are carried from the brief. A to M are new from this research. Each is tagged with the question (Q1 to Q5) it answers.

**From the brief (kept)**
1. **Schema is blind** (Q4). Rows needed: detail by feature size, crest notches and knobs, branching vs comb, cliff band and plateau, lowland cut. Each row must separate C3 from iteration 10. Research adds rows A and B below.
2. **Cliffs from layered rock** (Q2). Answered in part: standard practice; see D to F.
3. **Scale** (Q3). See G to I.
4. **Overfitting** (Q4). PTRM validated its weights by five random 80:20 splits ([PTRM section 6](https://arxiv.org/pdf/1909.04610), `unverified` section number). We have no such split inside C3, so Seeds 1337 and 2026 stay the test.
5. **Portability** (Q5). See K to M.

**New, by question**

*Q1 pipelines*
- **A. No source gives a step order or numbers for a 4 km, 20 m window.** Tool docs describe knobs and one rule (Gaea: bigger scale first). Our order in the pipeline is a hypothesis; the tune card should test two orders, not tune one.
- **B. Base shape and noise pages for Gaea, World Machine, Houdini and World Creator were not read**, so "noise types and warp" in the table is blank for them. FastNoiseLite ([MIT](https://github.com/Auburn/FastNoiseLite); Perlin, OpenSimplex2, cellular, value; ridged fractal; two domain-warp types) covers the need, but which noise gives C3-like crest notches is untested.

*Q2 layered rock*
- **C. Can `Tools/forces` be the hardness map? Partly (answer to Q2).** Read: `Tools/forces/model.py` stores three packages (Red Man Bluff 1925 m hard, Silverband 750 m soft, Mount Difficult 1025 m hard) and `lookup(d, x, y)` returns the package at a cross-section point after undoing thrusts, fold and tilt. Yes: the three tools that take hardness (Houdini strata ramp, World Machine hardness mask, Jakó's factor) need exactly "hardness at this place and depth", which `lookup` gives. Limits:
  - D. **It is a 2D section extruded north.** No hardness change along strike (north-south), so no fault offsets or plunging ridges. Fine for a first cuesta, wrong for features that change northward.
  - E. **It answers by height, so it must be called with the current ground height each round.** Houdini does this with depth below a bedrock reference. We need a bedrock-reference surface and a depth value per cell; not yet built.
  - F. **Thicknesses, ramp angles and slip are placeholders** in the file's own comments. Hard-soft contrast (how much slower soft rock erodes) has no cited number; it must be a flagged placeholder. Whether a 750 m soft band leaves a cliff, not just a slope break, at 20 m is untested.
  - Also: the hardness must feed the slumping step too (Jakó), or the cliff relaxes.

*Q3 scale*
- **G. Two ridge spacings fit in the window** (C3 spacing is about 3000 m in the ridges log). Slope length is then about 1 km. Whether that is long enough to branch rather than comb depends on first-order valley spacing, which is not measured for C3 (Perron 2009, earlier card).
- **H. Comb cause is unproven.** Candidate causes: single-direction routing (ESurf 2019 shows resolution-dependent spacing for it), slope too short, or creep too weak. Check them one at a time before changing the method.
- **I. Droplet methods tune in cells, not metres.** Brush radius and inertia are per-cell settings in common code; I did not verify this for Lague's repo. Houdini and Gaea use metres. Use metres in our dials.

*Q4 validation*
- **J. No published pass/fail threshold.** PTRM gives a score from a regression (example: a real terrain 0.76, a thermal-erosion-only synthetic 0.51, [PTRM Fig. 1 text](https://arxiv.org/pdf/1909.04610)) but was fitted on 200 m cells. For us: histogram distance to C3 per geomorphon class, with the distance for iteration 10 as the number to beat. Needs a test that the distance separates C3 from iteration 10 (`unverified` until run).
- **J2. Geomorphon scale.** The [GRASS manual](https://grass.osgeo.org/grass-stable/manuals/r.geomorphon.html) example uses search 11 cells on a 25 m DEM; flatness default 1 degree. For 20 m cells try about 10 to 15 and report two values. A smaller radius splits big landforms; a larger one misses small ones.
- **What separates good from bad by eye:** PTRM reports that real terrain has strong valleys, ridges and hollows that synthetic terrain lacks (geomorphon share). The other statistics (slope-area, band spectrum, drainage density) are in `Tools/dem_stats.py` and the elements file already; I found no source that says which of those a viewer notices, so keep them as secondary `unverified`.

*Q5 portability*
- **K. Port map.** Per-cell grid erosion and talus slumping are plain loops (Jakó describes them for parallel hardware). Noise: FastNoiseLite has C++98 and C99. Gully filter: runevision, MPL-2.0 (file-level share-alike; keep the file separate). Droplet: Lague, MIT.
- **L. Licences to avoid copying:** fastscapelib is GPL-3.0 and GRASS `r.geomorphon` licence not confirmed (assume GPL; reading only). Implement the geomorphon test from the paper's line-of-sight idea instead.
- **M. Determinism.** Seeded noise and seeded droplet order are deterministic in one thread; cross-machine floating-point identity is `unverified` (project rule). Parallel or GPU erosion (Jakó, Mei) may reorder sums and break identical results. Keep the generator single-threaded until a test says otherwise.

## Sources and licences

Opened and read (WebFetch summary or text extracted; claims in the doc come from these):
- Houdini HeightField Erode: https://www.sidefx.com/docs/houdini/nodes/sop/heightfield_erode.html and Hydro: https://www.sidefx.com/docs/houdini/nodes/sop/heightfield_erode_hydro.html (commercial documentation, no code)
- Gaea Erosion_2: https://docs.gaea.app/using/using-gaea/understanding-erosion/erosion_2/index.html ; Stratify: https://docs.quadspinner.com/Reference/Erosion/Stratify.html ; Terraces: https://docs.gaea.app/reference/nodes/surface/terraces (commercial documentation)
- World Machine Erosion: https://help.world-machine.com/topic/device-erosion/ ; Thermal Erosion: https://help.world-machine.com/topic/device-thermalerosion/ (commercial documentation)
- World Creator Hydraulic Sediment: https://docs.world-creator.com/reference/terrain/biome/filters/advanced-erosion/hydraulic-sediment (search snippet only; page redirected and was not read)
- runevision, Fast and Gorgeous Erosion Filter, 2026: https://blog.runevision.com/2026/03/fast-and-gorgeous-erosion-filter.html (code **MPL-2.0**, author's statement)
- Rajasekaran, Kang, Benes, Cadik, Galin, Guerin, Peytavie, Slavik, "PTRM: Perceived Terrain Realism Metrics": https://arxiv.org/abs/1909.04610 (PDF read; paper licence not checked)
- Stepinski and Jasiewicz 2011, "Geomorphons - a new approach to classification of landforms": https://www.geomorphometry.org/uploads/pdf/pdf2011/StepinskiJasiewicz2011geomorphometry.pdf (paper; licence not checked). Journal version: Jasiewicz and Stepinski 2013, Geomorphology 182, https://www.sciencedirect.com/science/article/abs/pii/S0169555X12005028 (not opened)
- GRASS GIS r.geomorphon manual: https://grass.osgeo.org/grass-stable/manuals/r.geomorphon.html (manual only; software licence not stated on the page)
- Jakó and Tóth, "Fast Hydraulic and Thermal Erosion on the GPU", CESCG 2011: https://old.cescg.org/CESCG-2011/papers/TUBudapest-Jako-Balazs.pdf (paper; no code)
- Author not confirmed, "Short communication: flow as distributed lines within the landscape", Earth Surface Dynamics 7, 2019: https://esurf.copernicus.org/articles/7/67/2019/esurf-7-67-2019.html (page read through a summary)
- Code pages: FastNoiseLite **MIT** https://github.com/Auburn/FastNoiseLite ; Lague Hydraulic-Erosion **MIT** https://github.com/SebLague/Hydraulic-Erosion ; fastscapelib **GPL-3.0** (reading only, do not reuse) https://github.com/fastscape-lem/fastscapelib ; Landlab **MIT** https://github.com/landlab/landlab (from the earlier card; Python, not portable)
- Earlier card, same project: `Resources/Docs/Research/m03-terrain-modelling-2026-11-11--network-first-terrain.md` (Perron 2009 https://www.nature.com/articles/nature08174 ; Génevaux, Kelley, Dendry GPL-3.0 and others with their licences)
- Local reads: `Tools/forces/model.py`, `Tools/data/ridges_out/log.md`, `Resources/Schemas/landforms/elements.md`

Found but not opened (`unverified`; paywalled, blocked or timed out):
- Galin et al. 2019, A Review of Digital Terrain Modeling, https://doi.org/10.1111/cgf.13657
- Cordonnier et al. 2016, Large Scale Terrain Generation from Tectonic Uplift and Fluvial Erosion, https://onlinelibrary.wiley.com/doi/10.1111/cgf.12820
- Cordonnier et al. 2017, Sculpting Mountains, https://doi.org/10.1109/tvcg.2017.2689022 (listed by search as layered subsurface geology; not read)
- Mei, Decaudin, Hu 2007, Fast Hydraulic Erosion Simulation and Visualization on GPU, https://dl.acm.org/doi/10.1109/PG.2007.27 (seen only through Jakó's description)
- Schott et al. 2023, https://dl.acm.org/doi/10.1145/3592787 ; Braun and Willett 2013 (O(n) stream power); Musgrave 1989 and ridged multifractal; Beyer 2015 droplet thesis; Perron 2008 https://doi.org/10.1029/2007JF000977

## So what for the Patch

- **Terrain feature explained:** the cuesta cliff band is a hardness effect. A hard cap and soft rock under it erode at different rates, so the cap stays steep.
- **Generation rule it becomes:** run steps 1 to 5 above in the generator, with a hardness lookup from `Tools/forces` feeding both the water step and the slumping step; test two step orders; check with a geomorphon histogram distance to C3 (iteration 10 must score worse).
- **Do first:** measure C3's first-order valley spacing and test D8 vs split-flow routing on the existing Landlab setup before dropping it (gap H).
- **Skipped visual:** the pipeline flowchart carries the picture. A cross-section sketch of the hardness lookup would help, but it needs a file outside this card's owned list; ask if wanted.
