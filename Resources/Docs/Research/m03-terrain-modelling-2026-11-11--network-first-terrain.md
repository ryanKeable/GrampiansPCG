# Network-first terrain: can a branching network grow down from our crest line?

Research card: `m03-terrain-modelling-2026-11-11`. Written 2026-11-19. Question and scope from the author's brief (reference window C3 only).

## Summary

- A **network-first** method draws the river or ridge network first (a tree of branches) and then works out the heights from it. Most terrain methods do it the other way round: heights first, rivers last.
- I found six real network-first or near-network-first methods with a primary source. The two best matches for us are a **river tree grown by rules** (Kelley 1988, Génevaux 2013) and **Dendry** (Gaillard 2019), a branching-pattern function that takes a rough height map as its guide.
- None of them grows a network *down from a fixed crest line* as written. All of them grow the network from the low end (river mouths) up towards the crest, and the ridges fall out between the branches. Ridge and river networks mirror each other (a "dual" pair: every spur sits between two gullies), so growing up from the foot and drawing down from the crest give the same picture. Kelley 1988 does start from a user-drawn basin outline, which is the closest to "the crest is the boundary".
- Every network-first method has dials we can measure on C3: branch spacing, the share of branches at each size (Horton-Strahler counts), junction angle, and the slope-versus-catchment-size curve (Flint's law).
- Geomorphology (Perron 2009) gives a likely reason for our comb: the erosion model makes evenly spaced, unbranched valleys when the slope is only a few valley-spacings long. Branching appears only when the slope is much longer than that spacing, or when creep is weak against stream cutting. This is the first thing to check, before any new method.
- Code licences matter: the Dendry code is GPL-3.0 (do not copy; re-implement from the paper). The Génevaux re-implementation has no licence (do not copy). The ridge-first orometry code is MIT, but it targets whole mountain ranges, not a 4 km patch.
- A cheap Python version on 201 x 201 cells at 20 m is realistic: the tree has hundreds of nodes, not 40,000. It has never been tried here, so run time and look are `unverified`.
- Which first: a Kelley/Génevaux-style tree with the crest as a hard upper boundary, then carve it into our smooth surface. Details in "So what for the Patch".

Terms used once: **tributary** = a small stream that joins a bigger one. **Spur** = a ridge arm running down a hillside between two gullies. **Gully** = a small steep channel. **Drainage density** = total channel length per unit of area. **Strahler order** = a branch-size label: the smallest twigs are 1; two order-1 branches meeting make a 2, and so on. **Creep** = soil slowly sliding downhill, which rounds the ground. **Incision** = running water cutting down into the ground. **DEM** = digital elevation model, a grid of real heights.

## How the methods compare

"Family" uses the five families in `Resources/Docs/Explainers/m03-terrain-approaches.md`. Network-first methods are not one of those five; I place each by what does the work. None of the network-first methods uses a physics simulation, so they sit next to family 1 (rules and shaping), with family 4 (statistics from a real DEM) where a method measures a DEM.

| Method | Built first | How heights are filled in | Seeded? | Branching control | Speed (as reported) | Code and licence | Family |
|---|---|---|---|---|---|---|---|
| [Kelley, Malin, Nielson 1988](https://courses.cs.duke.edu/cps124/fall02/resources/p263-kelley.pdf) | Stream tree inside a user-drawn basin outline, with a main trunk | Surface "under tension" fitted through the network (a spline-like sheet) | Random numbers in junction placement | Channel-maintenance constant A/L (basin area over channel length, the inverse of drainage density); junction position and spread; junction angle from Howard's model | "Many hours" is how the paper describes the slow alternatives; its own timing not read (scanned PDF) | None found | 1 (rules) using empirical hydrology laws |
| [Génevaux et al. 2013](https://perso.liris.cnrs.fr/eric.galin/Articles/2013-river-networks.pdf) | River tree grown from mouths on the domain contour; ridges and watersheds derived after | Ridge heights from river heights plus a terrain-slope map; then blended and carved terrain primitives | Yes, probabilistic growth (seeding details not read) | Probabilities Pc, Ps, Pa of grow, symmetric and asymmetric Horton-Strahler junctions; edge length; minimum gap between branches; river slope map | Graph 0.1 to 5.3 s, tree 1.8 to 4.9 s, mesh about 1 s (Table 2, several hundred km2) | No official code found. [terrainHydrology](https://github.com/bmelaiths/terrainHydrology) is a Python re-take with no licence file | 1 (rules), hydrology-inspired |
| [Hnaidi et al. 2010](https://perso.liris.cnrs.fr/eric.galin/Articles/2010-terrain.pdf) | Hand-drawn feature curves (ridge lines, riverbeds, cliffs) with height, slope and roughness attached | Multigrid diffusion (smoothly filling in between constraints), then noise scaled by a roughness map | Noise only | You draw the branches; the method does not invent them | 0.17 to 0.81 s for 512 to 2048 squared grids (Table 2; hardware not checked) | None found | 1 (sketch and shaping) |
| [Dendry, Gaillard et al. 2019](https://perso.liris.cnrs.fr/eric.galin/Articles/2019-branching.pdf) | Branching tree, built implicitly per point, guided by a coarse height map ("control function") | Heights from distance to the tree, a minimum river slope from Flint's law, constant-height blobs between rivers | Yes (random seeding parameter) | Branching level, smoothing, local disturbance, branching-angle range; junction angle from slopes (Howard); grid cell size sets branch density | About 10 s for 512 x 512 on a 4-core CPU (C++) | [mgaillard/Noise](https://github.com/mgaillard/Noise), **GPL-3.0** | 1 (rules), guided by a rough surface |
| [Orometry, Argudo et al. 2019](https://dl.acm.org/doi/10.1145/3355089.3356535) | Ridge network first: peaks joined by saddles in a "Divide Tree"; river network follows as its dual (the abstract-level account; I did not read the paper text) | Peak and saddle heights tuned to match peak-prominence statistics, then converted to a height grid | Yes (Poisson-disc peak sampling in the code) | Peak density map and the target distribution of peak prominence (height above the lowest saddle to a higher peak) | Not found | [oargudo/orometry-terrains](https://github.com/oargudo/orometry-terrains), Python, **MIT** | 4 (statistics from real DEMs) plus 1 |
| [Fischer et al. 2022](https://cgvr.cs.uni-bremen.de/papers/cgi22/CGI22.pdf) | Rivers and lakes from artificial drainage basins; terrain "grown" outwards from the water | Not read beyond the abstract | Not read | Region marking, basin layout | "Vast landscapes in under half a minute" (abstract) | Not checked | 1 (rules) |
| For contrast: [Perron et al. 2009](https://www.nature.com/articles/nature08174) in [Landlab](https://github.com/landlab/landlab) (not network-first) | Nothing; the network emerges from erosion on a rough start surface | Erosion itself | Rough start surface | Balance of stream cutting and creep sets valley spacing | Our runs: 20 to 140 s (from the approaches doc) | Landlab, **MIT** | 5 |
| For contrast: [runevision erosion filter 2026](https://blog.runevision.com/2026/03/fast-and-gorgeous-erosion-filter.html) (not network-first) | Nothing; gullies follow the slope of whatever height grid you give it | Stripes along the downhill direction; each smaller octave branches off the last | Yes | Cell size, octaves, lacunarity, a "detail" exponent; no explicit angle | "Fast", no benchmark published | **MPL-2.0** (stated in the post) | 2 |

Not read, only noted: optimal channel networks (OCN), which find a tree that minimises energy use; Fischer et al. cite them as a standard river-network model, and a search snippet gives Rinaldo, Rodriguez-Iturbe et al., *Water Resources Research* 28(9), 1992. I did not open it, so treat it as `unverified`.

## The most promising pipeline

A Kelley/Génevaux-style tree with the crest as a hard upper boundary, written as our own Python (not the paper's code). Parts marked "adapted" are my adaptation, not something either paper does.

```mermaid
flowchart TD
  C3["C3 crest polyline + smooth surface"] -->|"crest = hard upper boundary"| B["Domain: crest above, cliff foot and dip-slope base below"]
  S["Seed + spacing dial"] -->|"random picks only"| M["Outlet points along the base, spaced by target spacing"]
  B -->|"where outlets may sit"| M
  M -->|"grow branches upslope, rules for Pc Ps Pa"| T["Branch tree"]
  B -->|"stop a branch at the crest (adapted)"| T
  T -->|"each node gets a height above its downstream node, minimum slope from Flint's law"| H["Channel heights along the tree"]
  H -->|"carve channels, side slopes rise to the smooth surface"| G["Branching surface"]
  C3 -->|"smooth surface is the ceiling"| G
  G -->|"short Landlab creep + erosion pass to soften"| F["Final heights"]
  F -->|"measure spacing, branch counts, junction angle vs C3"| CHK["Compare with C3 numbers"]
  CHK -.->|"adjust spacing and probabilities"| S
```

Simplified: the carve step and the crest-boundary step are not described in any paper I read. Génevaux builds ridge heights from river heights and a slope map, so using our measured crest profile as a ceiling is a change to the method. The soften pass is optional.

## The methods

### Kelley, Malin, Nielson 1988 (the first network-first terrain)
- **What it does.** The user gives the outline of one drainage basin and the line of the main trunk stream. The program adds tributaries one at a time. A candidate branch is added where its "channel maintenance" (basin area divided by channel length) is above the basin mean. ([paper](https://courses.cs.duke.edu/cps124/fall02/resources/p263-kelley.pdf), sections 3.1 and 3.2)
- **Branching.** Junction position along the parent is random around a mean; which side a tributary sits on follows field rules (more likely on the outside of bends low down, alternating in the middle reaches); junction angle comes from Howard's geometric model, which uses the slopes of the streams involved.
- **Heights.** Interpolated through the network as a surface under tension. Valley profiles are shaped by a tension number chosen from network features.
- **Control.** The paper quotes a very large gap in the channel-maintenance constant between sandstone and clay in a humid-temperate climate (sandstone far larger, meaning fewer channels). The units are not clear in the scan, so I do not quote the numbers; `unverified`.
- **Fit.** The "user draws the basin outline" input is the nearest thing in the literature to starting from a given crest. No code.

### Génevaux et al. 2013 (river first, ridges derived)
- **What it does.** From a domain contour and optional sketched rivers it grows a hierarchical river tree, splits the domain into cells (Voronoi cells around the nodes), and reads ridges off the cell edges between different watersheds. ([paper](https://perso.liris.cnrs.fr/eric.galin/Articles/2013-river-networks.pdf), sections 3 to 5)
- **Branching.** Growth is a rewriting process: a branch continues (Pc), splits into two equal-size branches (Ps), or splits unequally (Pa). The paper compares two settings. With Pc 0.2, Ps 0.7, Pa 0.1 more than 75% of branches are Strahler order 1 and watersheds are very curved. With Pc 0.2, Ps 0.1, Pa 0.7 the main rivers run long and watersheds are similar in size. Spacing is set by a minimum gap between edges, which grows with branch size, so big rivers stay apart. Their value was 1500 m with edges of a few km, at the scale of hundreds of km2.
- **Order of growth.** The next node to expand is chosen by elevation and priority; the lowest candidates go first, so lowlands fill before uplands. Each new node must sit higher than its parent and obey a maximum local slope.
- **Heights.** Ridge heights come from river heights plus a user "terrain slope" map. The final terrain is a construction tree of hill, mountain, valley and river primitives, blended and carved. The authors say the rules need "a certain level of experimentation" to find well-behaved values.
- **Code.** No official release found. [terrainHydrology](https://github.com/bmelaiths/terrainHydrology) is a Python version inspired by the paper (inputs: shoreline image, river slope map, terrain slope map; no licence file). Do not copy it.

### Hnaidi et al. 2010 (you draw the network, it fills the heights)
- **What it does.** Curves for ridges, riverbeds and cliffs carry height, slope and roughness numbers. The grid is filled by diffusion, then noise is added in proportion to the diffused roughness. ([paper](https://perso.liris.cnrs.fr/eric.galin/Articles/2010-terrain.pdf))
- **Fit.** The branching must come from somewhere else (a Kelley or Génevaux tree could supply the curves). It matters because it gives a cheap way to turn a network into heights that keeps a fixed crest: the crest curve is simply one more constraint. The cost is that diffusion alone gives smooth surfaces, which is why the paper adds noise.

### Dendry, Gaillard et al. 2019 (branching as a function)
- **What it does.** For any point, it returns the distance to a branching tree that is built implicitly and locally, so no whole-map tree is stored. ([paper](https://perso.liris.cnrs.fr/eric.galin/Articles/2019-branching.pdf))
- **Guide.** A "control function" (an image, or a procedural height map) sets the overall shape; the branching tends to migrate to lower areas of it. For terrain, a coarse height field is used as the control function (section 5). This is why it is the best match to our "smooth surface that is right at large scale".
- **Branching.** Level of subdivision, smoothing, random seed, local disturbance (an amount times the segment length, at most 0.08 in their runs), and a range of branching angles. Junction angle follows Howard's relation. Branch density is fixed by the grid cell size; the authors list this as a limitation, plus crossing segments when parameters are high.
- **Heights.** A minimum river slope per branch level from Flint's law (slope falls with catchment size, exponent about -0.6 in their text), then constant-height blobs on a finer grid weighted by distance, a method they credit to Génevaux.
- **Code.** GPL-3.0 (read from the LICENSE file). Using it would pull the app under GPL; re-implement from the paper instead, or use it only offline for comparison, which still needs a licence decision by the author.

### Orometry-based synthesis, Argudo et al. 2019 (ridge first)
- **What it does.** Builds a peak-and-saddle tree (Divide Tree) to match a target distribution of peak prominence from a coarse height map and a peak-density map, then turns it into terrain. A later survey says the river network is derived as its dual before the valleys are shaped. I read the repository README and a search summary, not the paper. ([code](https://github.com/oargudo/orometry-terrains))
- **Fit.** Ridge-first is what the author's wording suggests, but the unit is a mountain, not a spur. A 4 km patch has one crest and a few secondary summits, so the peak-prominence statistics are too few to match. Useful idea: a **measurable ridge statistic** exists (peak prominence histograms). `unverified` for our scale.
- **Code.** Python, MIT. The Divide Tree extraction uses a modified third-party prominence program (original author: Andrew Kirmse); I did not check that program's licence.

### Fischer et al. 2022 (water first, terrain grown from it)
Abstract only: rivers and lakes from artificial drainage basins, terrain grown from the water, under half a minute for vast landscapes. I could not read the method text (compressed PDF) or find code, so it is a pointer, not a candidate. [paper](https://cgvr.cs.uni-bremen.de/papers/cgi22/CGI22.pdf)

## What sets branch spacing and angle, and what we can measure

| Quantity | Network-first dial that sets it | How to measure it on C3's DEM | Source |
|---|---|---|---|
| Spur or gully spacing across the hillside | Minimum gap between branches (Génevaux), grid cell size (Dendry), channel-maintenance constant (Kelley) | Peak of the 2D Fourier spectrum of the slope, as Perron did; or count valleys along a contour | [Perron 2009](https://www.nature.com/articles/nature08174) |
| Share of branches at each size | Pc, Ps, Pa (Génevaux) | Strahler-order counts on a flow network drawn from the DEM | [Génevaux 2013](https://perso.liris.cnrs.fr/eric.galin/Articles/2013-river-networks.pdf), Fig. 8 |
| Junction angle | Howard relation from the slopes of the joining streams (Kelley, Dendry) | Angle at each junction of the extracted network | [Kelley 1988](https://courses.cs.duke.edu/cps124/fall02/resources/p263-kelley.pdf), [Dendry](https://perso.liris.cnrs.fr/eric.galin/Articles/2019-branching.pdf) |
| Channel slope against catchment size | Flint's law minimum slope (Dendry) | Slope against drainage area on the DEM; Landlab has `SteepnessFinder`, `ChiFinder` | [Dendry](https://perso.liris.cnrs.fr/eric.galin/Articles/2019-branching.pdf), [Landlab component list](https://landlab.readthedocs.io/en/latest/user_guide/component_list.html) |
| Drainage density, Hack's exponent | Channel-maintenance constant (Kelley) | Landlab `DrainageDensity`, `HackCalculator` | [Landlab component list](https://landlab.readthedocs.io/en/latest/user_guide/component_list.html) |
| Ridge branching | Peak density and prominence (Argudo) | Ridge-line network degree distribution: a power law with exponent about 1.6 to 1.7 in SRTM data for many ranges | [Rak et al.](https://arxiv.org/abs/1804.03457) (abstract read; not tested at 4 km) |
| Hillslope length | Not an explicit dial; set by spacing | Crest-to-channel distance on the DEM | see geomorphology below |

Horton ratios (typical bifurcation ratio 3 to 5, length ratio about 1.5 to 3.5) came only from search-result summaries of secondary sources, so `unverified`. Kirchner 1993 argues Horton-type ratios arise even from random networks, which would make them a weak test; I could not open that paper, so `unverified`. Spacing and the slope-area curve are the more informative checks.

## Geomorphology: what sets spacing (short)

Source: [Perron, Kirchner, Dietrich 2009, Nature 460](https://www.nature.com/articles/nature08174) (full text read); the 2008 JGR companion ([doi 10.1029/2007JF000977](https://doi.org/10.1029/2007JF000977)) and [Tucker and Bras 1998](https://doi.org/10.1029/98WR01474) were read as abstracts and search summaries only.

- Stream incision and creep compete. Where creep dominates, the slope is smooth with no valleys. Where incision dominates, it forms networks of branching valleys.
- Their length scale Lc is where the timescales of creep and incision are equal. Valley spacing in the model sits between about 6.4 and 12.7 times Lc, and which value depends on slope length (Fig. 2 caption). The model's slope length was set by varying grid width across the main ridgeline.
- Slopes that are too long get cut by branching valleys; slopes that are too short stay smooth.
- The model started from a randomly rough flat surface; irregular early valleys compete for drainage area until spacing evens out (Perron 2009 text).
- Field example: Gabilan Mesa, a Mediterranean-climate soft sandstone and conglomerate site, has valley spacing of 163 +/- 11 m. Five sites in total were checked; the others I did not tabulate.
- **My inference, not in the paper (`unverified`):** a comb of evenly spaced, unbranched, parallel channels is what this regime predicts for a single smooth slope of moderate length. Our Landlab run on a smooth surface looks like exactly that. To get spurs that branch, the slope must be long relative to Lc, which means a lower Lc. In Landlab terms that is stronger incision or weaker creep, within the project's no-fudge-dials rule: flag it as a placeholder dial. Tucker and Bras (abstract only) say the hillslope process law also changes drainage density and basin shape.

Grampians sandstone numbers for Lc or spacing: none researched, `unverified`. Measure spacing on C3 itself.

## Pitfalls

- **Wrong direction.** Papers grow networks from the outlets upward and read ridges off the gaps. Forcing a growth that starts at the crest is our adaptation. Because ridges and rivers are duals, a tree grown up to a stop line at the crest should look equivalent, but no paper tests that. `unverified`
- **Scale mismatch.** Génevaux works in hundreds of km2 with edges of kilometres. Our patch is 4 km across. All spacing values must be re-set from C3 measurements, not copied.
- **Resolution.** At 20 m cells, a gully narrower than about three cells (60 m) is not resolved. Perron's soft-rock example spacing, 163 m, is about eight cells. A sandstone cuesta may have tighter or wider spacing; measure it.
- **D8 grid bias (Landlab).** D8 routing moves water along eight directions, so channels line up with the grid. This is a plausible part of the comb look; I did not verify it from a primary source. `unverified`
- **Fixed branch density (Dendry).** Grid cell size fixes the number of branches; real hillsides vary. The authors list this as a limitation.
- **Crossing branches.** Dendry's authors report segments can cross when disturbance parameters are too high. A grown tree needs a minimum-gap test (Génevaux does this).
- **Smooth heights from diffusion.** Hnaidi-style filling gives smooth surfaces; the paper adds noise. Our smoothness complaint could return.
- **Rules need tuning.** Génevaux says the probabilities need "a certain level of experimentation". Treat them as flagged placeholders, tuned only against C3 statistics, never against the look.
- **Licences.** Dendry code GPL-3.0; terrainHydrology no licence; fastscapelib GPL-3.0 (from the earlier doc). Orometry and Landlab are MIT. runevision is MPL-2.0. Papers are read-and-reimplement only.
- **Cliff.** None of these papers handle a one-sided cliff. A cuesta's steep face is a lithology effect (hard cap over soft rock), not a drainage effect. The tree can add spurs and gullies but should not be asked to make the cliff.
- **Python speed.** A tree with a few hundred nodes is cheap, but any per-cell Python loop over 40,401 cells repeated many times is not; vectorise with numpy or scipy.ndimage (distance transforms, sparse solves). Unmeasured, `unverified`.

## So what for the Patch

**Try first, in this order:**

0. **A check, not a method (about an hour).** Measure C3's actual ridge-to-valley spacing and slope length from the DEM. Compare slope length with the Landlab run's comb spacing. If C3's slope length is several times its valley spacing and our run's slope length is not, the comb is a slope-length-to-Lc issue (Perron's regime), and the fix may be a dial change plus a small random start surface, not a new method. Use the same 13-statistics loop already built.
1. **Kelley/Génevaux-style tree with the crest as the upper boundary.**
   - Outlets along the cliff foot and dip-slope base, spaced from C3's measured spacing.
   - Grow branches upslope with Pc, Ps, Pa probabilities and a minimum gap; stop at the crest line; each node higher than its parent, with a minimum slope from Flint's law (the exponent -0.6 as quoted in the Dendry paper).
   - Carve into the smooth surface, then a short creep pass.
   - Why this first: the tree is explicit, so spacing, Strahler counts and junction angles can be compared with C3 directly; the seed only picks outlets and random choices (matches the project's Seed rule, and a placeholder dial list stays short); it does not fight our existing smooth surface; the code is a few hundred lines of our own.
2. **Dendry-style function, re-implemented from the paper**, using the current smooth surface as the control function. Better for local, chunked evaluation later (nice tier), but fixed branch density and the GPL licence on the reference code make it second.
3. **Hnaidi-style diffusion** only as the height-filling step if carving looks poor.

**What it would take.** Extract C3's flow network and spacing statistics (Landlab `DrainageDensity`, `ChannelProfiler`; Fourier spectrum for spacing), write the tree grower (numpy and scipy), carve, run the existing statistics, compare. The author's judgement of look and feel stays with the author, not the statistics.

**Generation-rule citations needed.** Branch spacing from Perron 2009 plus a C3 measurement; Strahler probabilities from Génevaux 2013 as starting placeholders; Flint exponent from the Dendry text citing Flint 1974 (not read directly). Every one is a flagged placeholder until checked against C3.

**Unverified in this doc.**
- That a crest-bounded upslope tree matches what the author imagines as "growing down from the ridge".
- Run time of any Python version.
- Whether Génevaux's probabilities give C3-like Strahler counts at 4 km.
- The D8 comb cause, Horton ratios, Kirchner 1993, OCN details, Fischer 2022 details, Orometry paper text.
- Same Seed giving the same result on every machine (still unverified project-wide).
- Grampians sandstone spacing and Lc.

## Sources

Read in full or in the relevant sections:
- Kelley, Malin, Nielson 1988, "Terrain simulation using a model of stream erosion", SIGGRAPH '88 Computer Graphics 22(4): https://courses.cs.duke.edu/cps124/fall02/resources/p263-kelley.pdf
- Génevaux, Galin, Guérin, Peytavie, Benes 2013, "Terrain generation using procedural models based on hydrology", ACM TOG 32(4), art. 143: https://perso.liris.cnrs.fr/eric.galin/Articles/2013-river-networks.pdf (DOI https://doi.org/10.1145/2461912.2461996)
- Hnaidi, Guérin, Akkouche, Peytavie, Galin 2010, "Feature based terrain generation using diffusion equation", Computer Graphics Forum 29(7): https://perso.liris.cnrs.fr/eric.galin/Articles/2010-terrain.pdf
- Gaillard, Benes, Guérin, Galin, Rohmer, Cani 2019, "Dendry: a procedural model for dendritic patterns", I3D '19: https://perso.liris.cnrs.fr/eric.galin/Articles/2019-branching.pdf (DOI https://doi.org/10.1145/3306131.3317020); code https://github.com/mgaillard/Noise (GPL-3.0, LICENSE file read)
- Perron, Kirchner, Dietrich 2009, "Formation of evenly spaced ridges and valleys", Nature 460: https://www.nature.com/articles/nature08174 (text read from a publisher-hosted preprint copy)
- Rak, Kwapien, Oswiecimka, Zieba, Drozdz, "Universal features of mountain ridge networks on Earth": https://arxiv.org/abs/1804.03457 (abstract and introduction read)
- Fischer, Boeckers, Zachmann 2022, "Procedural generation of landscapes with water bodies using artificial drainage basins": https://cgvr.cs.uni-bremen.de/papers/cgi22/CGI22.pdf (abstract and introduction)
- Landlab, MIT licence (LICENSE.md read): https://github.com/landlab/landlab ; components: https://landlab.readthedocs.io/en/latest/user_guide/component_list.html
- Argudo et al. 2019 orometry code, MIT (LICENSE read): https://github.com/oargudo/orometry-terrains ; paper DOI https://doi.org/10.1145/3355089.3356535 (paper text not read)
- terrainHydrology, no licence file: https://github.com/bmelaiths/terrainHydrology
- runevision erosion filter, MPL-2.0: https://blog.runevision.com/2026/03/fast-and-gorgeous-erosion-filter.html
- Project docs: `Resources/Docs/Explainers/m03-terrain-approaches.md`, `Resources/Docs/Research/m02-research-phase-2026-11-11--terrain-generation-techniques.md`

Seen only as search summaries or abstracts (treat as `unverified`):
- Perron, Dietrich, Kirchner 2008, JGR Earth Surface 113, F04016: https://doi.org/10.1029/2007JF000977
- Tucker and Bras 1998, Water Resources Research 34(10): https://doi.org/10.1029/98WR01474
- Argudo et al. 2025, "Terrain descriptors for landscape synthesis, analysis and simulation", Computer Graphics Forum: https://onlinelibrary.wiley.com/doi/10.1111/cgf.70080
- Rinaldo, Rodriguez-Iturbe et al. 1992 (optimal channel networks) and Horton-ratio ranges: search summaries only; no link opened.
