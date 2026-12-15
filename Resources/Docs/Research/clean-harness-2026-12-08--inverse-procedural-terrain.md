# Prior art: recovering a procedural terrain model from a real heightfield

Ticket 03, clean review environment, 2026-12-08; revised the same day after the review in `out/03-review.md` failed the first version. I searched fresh first and read primary sources: author PDFs, downloaded and converted to text, plus project pages and code repos. Then I compared the results with the whole of the project's research folder and its retro. The revision added no new web research and re-fetched no citation. Anything I could not confirm in a primary source is marked `unverified`. Paths below are relative to `material/research/` unless they say otherwise.

## Summary

- **Closest: uplift inversion (Schott et al. 2023), which is route A again with a measured K.** Route A, a Landlab forward sim, was dropped on 11-23 after 12 rounds with a placeholder K: "Don't retry without a real K" (`Retro/m03-lessons.md:25`). Inverting C3 gives a U/K map, in effect the missing hardness pattern. It gives no cliffs, tors, steady-state check or Seed variation.
- **Chi (Perron and Royden 2013)** measures θ and ks on C3 and tests the steady state the inversion assumes.
- **Fitting a whole erosion model pins few dials (Barnhart et al. 2020).** The project's 72 runs against C3 stalled at 7 of 11 statistics. Fit scores (umami) are unsafe as the judge (route B).
- **Route C's quilt is patch synthesis (Zhou 2007).** StyleDEM (2023) could encode C3 at 5 m and replace the macro layer and quilt with one model; untested on cuestas.
- **Route C's layers:** the passed shapes of forms 1-5 stay as the reference, but stamping forms on layers is Open for ticket 04. The local quilt pick (still re-picks inside ~750 m-1.5 km) and the finishing step stay; form 6 changes. Both Deletes remove nothing live.
- **Next:** two proposed test tickets for ticket 04, each a one-day test judged by the picture.

## Map of the methods

```mermaid
flowchart LR
  DEM[C3 / Vicmap DEM] -->|invert| U[Uplift ÷ K map<br/>Schott 2023, chi]
  DEM -->|fit dials| P[Model parameters<br/>Barnhart 2020, chi]
  DEM -->|copy patches| Q[Patch synthesis<br/>Zhou 2007, route C quilt]
  DEM -->|train or encode| L[Learned generator<br/>Lochner 2023, StyleDEM]
  DEM -->|measure| M[Scores only<br/>orometry, geomorphons]
  U -->|forward erosion| T[New Patch]
  P -->|forward erosion| T
  Q --> T
  L -->|sample or edit latent| T
```

Simplified: the arrows show where the DEM enters each method, not how much work each step takes. The two "forward erosion" arrows are the family route A belonged to.

## Methods

### 1. Uplift inversion and stream-power regeneration (Schott et al. 2023)

- **What it is.** Terrain is authored in the "uplift domain": the user paints how fast the ground rises, and stream-power erosion computes the relief interactively. The abstract says the method "lends itself to inverse procedural modeling by reconstructing the uplift from an input digital elevation model". It also covers hydrologically consistent blending between terrain patches ([project page](https://aparis69.github.io/public_html/projects/schott2023_Uplift.html), [ACM DOI](https://doi.org/10.1145/3592787)).
- **Input.** One DEM. The forward model also needs erodibility and the stream-power exponents.
- **How it measures fit.** `unverified`. The preprint ([HAL](https://hal.science/hal-04049125/)) and the ACM PDF both refused automated download, so I have neither the inversion algorithm nor an error metric. My reading of the steady-state stream-power law, which Perron and Royden (2013) confirm (see 2): at steady state, channel slope fixes U/K. So inverting a steady-state DEM gives an uplift ÷ erodibility map, and it cannot tell fast uplift from hard rock. That is my inference, not the paper's statement.
- **Cost.** The forward model runs at interactive speed ([project page](https://aparis69.github.io/public_html/projects/schott2023_Uplift.html)). Inversion time is `unverified`.
- **Code.** [H-Schott/StreamPowerErosion](https://github.com/H-Schott/StreamPowerErosion), MIT, C++. From the README: "The user paints an uplift map". The file list shows nothing named for the inversion, so whether the release includes it is `unverified`.
- **Visible feature it explains.** The crest line and the branching dip-slope valleys: where U/K is high, ridges stand up and the drainage organises around them. For C3 that means the cuesta crest falling south and the dendritic valleys on the west slope. It does not explain the cliff band or the tors: stream power does not make vertical faces.
- **Related forward models.** Cordonnier et al. 2016 introduced the painted-uplift-plus-stream-power approach. They use n = 1, m = 0.5 and report convergence "in less than two minutes" ([PDF](https://www.cs.purdue.edu/homes/bbenes/papers/Cordonier16CGF.pdf)). Tzathas et al. 2024 solve the stream-power law analytically, so time becomes a slider, and they add landslides and hillslopes ([Eurographics record](https://diglib.eg.org/handle/10.1111/cgf15033)). Whether Tzathas offers an inverse, and the paper's timings, are `unverified`: its PDF refused download.

**This is route A again.** Route A (11-17 to 11-23) was a Landlab forward sim: stream power with per-layer K over a Seeded start surface (`Research/m03-...--calibration-report.md:11`; `Explainers/m03-sim-diagnosis.md:11,112`), tuned in 12 calibration rounds (`Retro/m03-2026-12-08/01-commits.md:22`). It made "no tors, cliffs or branching valleys on Seed 42" and the author dropped it on 11-23 (`01-commits.md:7,36`). The recorded lesson is "Landlab forward sim: 12 rounds with a placeholder K gave no tors, cliffs or branching valleys. Don't retry without a real K" (`Retro/m03-lessons.md:25`). An inversion-then-forward route is the same forward model, so it should be judged as a second try at route A, not as a new idea.

What the inversion supplies that route A lacked:

- **A K pattern measured from C3, not chosen.** Route A's K was a placeholder: round 1's values were about 100 times too weak (`Research/m03-...--calibration-report.md:11`), the tuned values were fitted to one window and "not independently sourced" (`calibration-report.md:62`), and no sandstone K was found in the literature (`Research/m03-...--sandstone-erodibility-k.md:8`). The inversion gives U/K per cell. The late uplift is "nearly a flat raise" across a 4 km Patch, about 20 m of tilt by that doc's own rough sum, "derived, not from a source" and marked `unverified` (`Research/m03-...--late-uplift.md:9,43`), so U is close to one number and the U/K map is in effect a map of 1/K: the hardness pattern route A had to invent. This is my inference from the steady-state law; it holds only if C3 is near steady state.
- **Measured exponents.** Chi analysis on C3 (method 2) gives θ = m/n, which route A pinned from the literature (m = 0.5, n = 1; `Research/m03-...--landscape-evolution-models.md:50`).
- **Drainage that already fits C3, if the round trip works.** Route A grew its drainage from a Seeded start surface, and the start-surface research found the layout is "burned in" by that start (`Research/m03-...--start-surface.md:10`). An inverted map encodes C3's own valleys. Whether a forward run rebuilds them at 10 m is the first thing to test.

What it still does not supply:

- **Absolute K and U separately.** Only their ratio. That is enough for a steady-state forward run, not for a time-limited one.
- **Evidence that C3 is at steady state.** The Grampians relief is old, mostly differential erosion of deformed layers (`Research/m03-...--deformation-research.md:10`; `start-surface.md:12`), and the start-surface research lists a study whose title says numerically simulated time to steady state "is not a reliable measure of landscape response time" (`start-surface.md:149`). That is a caution about measuring response time in models; it does not show whether C3 is at steady state either way. If C3 is not near steady state, the U/K map is distorted. A chi test on C3 can check this first.
- **Cliffs, rockfall, tors and valley-floor deposits.** These are missing from stream power itself, not from route A's dials (`Explainers/m03-sim-diagnosis.md:12,109-112`). Route A's cliff band was also flattened by its slope cap (`m03-sim-diagnosis.md:8`), which an inversion does not touch.
- **A solver that settles at 10 m.** Route A's result changed with step size, 257 m against 384 m of relief for the same 10 million years (`m03-sim-diagnosis.md:10`). Schott's solver is different, and whether it holds at 10 m cells is `unverified` (M02 reports 80 to 600 m cells, also `unverified`).
- **A way to vary it from the Seed.** Inverting C3 and running forward unchanged returns C3 at best. Every variation (warping, recombining or perturbing the map) is untested, and it is where a result could slide back to route A's look.
- **A fit measure that sees shape.** Route A was tuned on 11 histogram statistics that "cannot see shape or texture" (`m03-sim-diagnosis.md:11`). The inversion adds no measure; the picture still has to judge.

### 2. Chi analysis of river profiles (Perron and Royden 2013)

- **What it is.** Integrating the steady-state stream-power equation along each channel gives a transformed distance, χ. Elevation plotted against χ is a straight line whose slope relates to U/K. Trying a range of concavities θ and keeping the most linear fit constrains both θ and the steepness ks ([MIT DSpace record](https://dspace.mit.edu/handle/1721.1/75359), ESPL 38:570-576, doi:10.1002/esp.3302).
- **Input.** A DEM, a flow-routing step and channel heads.
- **How it measures fit.** Linearity of the χ-z plot, in effect a regression residual. ks uncertainty is underestimated because the residuals along a profile are serially correlated (reported in the search summary of a follow-up study; that paper's text is `unverified`).
- **Cost.** Seconds on a 400 × 400 DEM (`unverified`; it is a single pass over the flow network). Code: [chi_analysis_tools](https://csdms.colorado.edu/wiki/Model:Chi_analysis_tools), GPL v2. It is fine to use as an analysis tool, but don't ship it.
- **Visible feature it explains.** Long-profile shape of the dip-slope streams: how concave they are, and whether a stream steepens where it crosses hard sandstone, which shows as a knickpoint at the cliff band.
- **Use here.** Run it on C3 before any inversion: a straight χ-z line on the dip-slope streams is the steady-state check method 1 needs, and its θ replaces the pinned m/n.
- **Geomorphology inversions on the same law.** Goren, Fox and Willett 2014 invert river long profiles for uplift history ([record](https://cris.bgu.ac.il/en/publications/tectonics-from-fluvial-topography-using-formal-linear-inversion-t-2/)). Petit, Jourdon and Coltice 2025 use an adjoint inversion of stream power plus diffusion ([ESurf](https://esurf.copernicus.org/articles/13/1263/2025/)). Both recover uplift history, which the Patch doesn't need. I list them so nobody mistakes them for a gap.

### 3. Calibrating a landscape evolution model to a DEM (Barnhart et al. 2020; umami)

- **What it is.** A formal multi-model study: 37 terrainbento/Landlab models, from stream power plus linear diffusion upwards, run against one real catchment. The streams there have incised up to 50 m since 13 ka into a glacial till plateau ([Part 1, JGR-ES 125, e2018JF004961](https://par.nsf.gov/biblio/10169527-inverting-topography-landscape-evolution-model-process-representation-conceptualization-sensitivity-analysis); I read the full PDF).
- **Input.** A DEM, a known initial surface (the till plateau) and a known 13 ka run time.
- **How it measures fit.** Two kinds of output: "a collection of topographic metrics", and "an objective function based on a topographic difference" (cell by cell). The metrics live in [umami](https://umami.readthedocs.io/en/latest/umami.calculations.html): `chi_intercept`/`chi_gradient`, `hypsometric_integral`, `watershed_aggregate`, `discretized_misfit`, `joint_density_misfit` and `kstest`, with output for Sandia's Dakota optimiser ([umami JOSS paper](https://par.nsf.gov/servlets/purl/10128632)).
- **Cost.** The sensitivity analysis "required 30,000 model evaluations, with an average run time of 30 min each" (Part 1 PDF).
- **Finding.** "Only a few parameters are identified as important… Parameters that control channel erosion are consistently important, while hillslope diffusivity is important for only select model outputs. Uncertainty in initial and boundary conditions is associated with low sensitivity" (Part 1 abstract).
- **The project already ran this experiment, small.** Route A's calibration made 72 Landlab runs against C3 (12 rounds of 6) and stalled at 7 of 11 statistics. Relief and steep-slope statistics fit; height p75, median slope, slope p10 and the hypsometric integral did not. The report found the plateau "not a smooth optimum" (`Research/m03-...--calibration-report.md:8-9,56`). Its author read the failures as the rock stack's structure more than the dials, marked "My reading, `unverified`", and its limits say they "may be limited by structure the dials cannot change" (`calibration-report.md:10,63`). That is Barnhart's result found first-hand: the channel-and-relief dials were pinned, the rest were not identifiable from those statistics. Two more differences make a full Barnhart-style calibration weaker here: it relied on a known starting surface, which the Patch lacks (`start-surface.md:13`), and the project's hypsometry measure is itself suspect (`Retro/m03-lessons.md:56`).
- **On umami as the judge.** Route B built a score from texture, layout and form statistics plus an automatic search. The score ranked a known-bad field above real windows (margin −1.21), and the lesson was "Don't build a search on it" (`Retro/m03-lessons.md:29`). Box-median statistics also matched while the picture was wrong (`m03-lessons.md:32`). umami's metrics are the same kind of thing, so use them as diagnostics only; the fresh visual gate decides (`m03-lessons.md:13`).
- **Visible feature it explains.** Valley depth and incision pattern across the catchment. It is not designed to reproduce specific landforms; it scores the whole landscape.

### 4. Patch-based synthesis from DEM exemplars (Zhou et al. 2007; image quilting)

- **What it is.** It copies patches from real DEMs into a new heightfield, guided by a user-sketched feature map of ridges and valleys. Ridge and valley axes are extracted from the exemplar with profile recognition and polygon breaking (PPA). Patches are placed along a feature tree, then joined with graph cuts and Poisson editing ([PDF](https://faculty.cc.gatech.edu/~turk/my_papers/terrain_synth_tvcg.pdf)). The underlying idea is image quilting: stitching overlapping blocks ([Efros and Freeman 2001](https://people.eecs.berkeley.edu/~efros/research/quilting.html)).
- **Input.** USGS DEMs at 10 m and 30 m (1200² to 4097² samples), 80 × 80 pixel patches, and the user's sketch.
- **How it measures fit.** Sum of squared differences on feature profiles and on patch overlaps, plus the graph-cut seam cost. There is no global statistic.
- **Cost.** "approximately 5 to 6 minutes on an Intel P4 2.0 Ghz" (2007 hardware).
- **Visible feature it explains.** Local relief texture: the real look of small ridges, gully heads and rock benches. Large features appear only where the sketch puts them.
- **Relation to route C.** Route C's quilt layer belongs to this family: real Vicmap detail from about 4 to 250 m, laid over a macro layer that never reads the DEM (`Explainers/m03-generator-layers.md:4-7`). The 2007 paper shows the family's division of labour: local realism comes from the exemplar, and global layout from a separate guide. In route C that guide is the macro layer. The retro blames the stamped look on analytic primitives with sharp edges or flat tops placed in the macro layer (`Retro/m03-2026-12-08/02-handoffs.md:159`; `06-clean-rules-experiment.md:38`), not on the quilt, so this doc does not link the two.

### 5. Sparse dictionary inverse procedural modelling (Guérin et al. 2016; Argudo et al. 2017)

- **What it is.** It represents a terrain as a sparse blend of "atoms", which are small terrain patches or procedural noise functions. A K-SVD-learned dictionary and orthogonal matching pursuit (OMP) find the weights. For inverse procedural modelling, the dictionary holds sampled ridged-noise functions, so the fitted terrain becomes a procedural model ([PDF](https://perso.liris.cnrs.fr/eguerin/download/eg2016.pdf)). Argudo 2017 extends the dictionary to several layers: elevation, vegetation, irradiance and drainage area ([PDF](https://perso.liris.cnrs.fr/egalin/Articles/2017-landscape-synthesis.pdf)).
- **Input.** A DEM, or a low-resolution sketch to amplify, plus exemplar DEMs for the dictionary.
- **How it measures fit.** Reconstruction PSNR. Fitting one terrain gave 20.0 dB with a Perlin dictionary against 24.9 dB with a ridged one: "the ridged noise better preserves the pikes and sharp ridges" (Fig. 8).
- **Cost.** Seconds; 1 m output "in a few seconds" (the paper).
- **Visible feature it explains.** Sharp ridge crests. This is evidence that ridged noise, not Perlin, is the right noise family for crests. It recovers no geology or drainage.

### 6. Orometry: peaks, saddles and the Divide Tree (Argudo et al. 2019)

- **What it is.** It analyses peak prominence, dominance and isolation, plus the Divide Tree that links peaks through key saddles. It then synthesises a new Divide Tree that follows a range's orometric distribution and expands it into a heightfield with a river network ([PDF](https://people.cs.uct.ac.za/~jgain/wp-content/papercite-data/pdf/argudo2019.pdf)).
- **Input.** Regional DEMs (SRTM 30 m) and a coarse elevation control map.
- **How it measures fit.** A random forest classifier on orometric histograms. Accuracy was 75.3 % over 50 regions with 50 km disks, falling at smaller disks. The authors also ran a perceptual study.
- **Cost.** It scales with the number of peaks.
- **Visible feature it explains.** Peak spacing and relative height along a crest, which bears on the crest-peaks ruling. The scale doesn't fit, though: 10 to 50 km disks, against a 4 km Patch with a handful of peaks. Use its prominence measure, if anything, as a crest diagnostic, not as a generator. Route C's form 5 already found that prominence above the col works where a height dial did not (`Retro/m03-lessons.md:46`).

### 7. Learned generators trained on real DEMs (Guérin 2017; Lochner 2023; StyleDEM 2023; Goslin 2025)

These skip reverse engineering. The "model" is a network trained on real terrain, so nobody has to state the structure.

| Method | Training data and scale | Input at use | Fit or quality measure | Cost | Code |
|---|---|---|---|---|---|
| [Guérin et al. 2017](https://www.cs.purdue.edu/homes/bbenes/papers/Guerin17ToG.pdf), cGAN | Real terrains paired with sketches "extract[ed] automatically" from them | Sketch: ridges, rivers, level sets | Adversarial loss; user study | "a few milliseconds" per terrain | `unverified` |
| [Lochner et al. 2023](https://pubs.cs.uct.ac.za/id/eprint/1583/), diffusion | 3.84 million tiles (1.44 million km²); tiles of about **4.9 × 4.9 km at 19.1 m** (256²) | Ridge/valley sketch, style, or an existing terrain to edit; super-resolution "up to the limits of the source", down to 2.39 m | Drainage simulation (breaching volume); user study on perceived realism | A100 training; RTX 3090 inference (time `unverified`) | "full source code, blender add-on, and pre-trained models" released; the repo URL I tried returned 404, so its licence is `unverified` |
| [StyleDEM, Perche et al. 2023](https://arxiv.org/abs/2304.09626), StyleGAN2 | IGN RGE ALTI France, 5 m, 5 × 5 km patches (1,760); SRTM 30 m (1,900) | Sketch, low-res DEM, **or a real DEM through an encoder** into W+ latents; style mixing | Breaching volume (generator 117, SRTM 57, Zhou 2007 440); user study (33 people) | 37 ms encode + generate (RTX 3090); training 35 to 75 h on 4 V100s | Code and Blender add-on released; code licence `unverified` |
| [Goslin 2025, InfiniteDiffusion](https://arxiv.org/html/2512.08309v3) | MERIT 90 m plus ETOPO and WorldClim; 30 m model also released | Coarse map (procedural or drawn), seed, climate | FID-50k 14.78 | Real-time streaming on a consumer GPU | [MIT](https://github.com/xandergos/terrain-diffusion) |

- **Visible feature they explain.** The overall look learned from real terrain: drainage that branches and joins plausibly, and gully texture on slopes. They don't explain the cuesta asymmetry unless the training data or style includes it. At 19 m (Lochner) or 30 m and coarser, the cliff band (a few cells high at 10 m) and the tors fall below the resolution. StyleDEM's 5 m model is the only one at the right resolution.
- **Fit to the project's goal.** StyleDEM can encode C3, so a seed can move it in latent space or mix in C2–C6 styles. That gives "new formations that belong to the place, without copying it" with no reverse engineering. Whether a France-trained model holds Grampians sandstone cuestas is `unverified` and is the first thing a test would show.

### 8. Sketch, feature and contour authoring (no DEM fitting)

These are listed because the ticket names "terrain from sketches". None of them fits a DEM.

- **Terrain Sketching** (Gain, Marais and Straßer 2009): silhouette, spine and boundary curves deform a base terrain, with wavelet-noise detail ([PDF](https://pubs.cs.uct.ac.za/id/eprint/516/1/terrsketch.pdf)). Visible feature: a ridge silhouette seen from one viewpoint.
- **Hydrology-first** (Génevaux et al. 2013): builds the river graph first, then terrain around it from a construction tree ([PDF](https://www.cs.purdue.edu/homes/bbenes/papers/Genevaux13ToG.pdf)). Visible feature: a branching river network and a trunk river with an outlet.
- **Iso-contours** (Huftier et al. 2026): grows nested contours with Open Eden Growth and meshes them as a TIN ([Eurographics](https://diglib.eg.org/items/03667fca-b56b-4359-a879-0f8476c55195)). Visible feature: contour-level shape. The input is the same picture the author reviews from (contour sheets). Details beyond the abstract are `unverified`.

### 9. Measures only (no generator)

- **Geomorphons** (Jasiewicz and Stepinski 2013): 498 ternary patterns mapped to 10 landform types, at adaptive scale ([Esri doc](https://doc.esri.com/en/arcgis-online/latest/analyze/how-geomorphon-landforms-works.html), doi:10.1016/j.geomorph.2012.11.005). The project already uses it.
- **Spectral characteristic scales.** The project's valley-spacing measure follows Perron, Kirchner and Dietrich; the project's own research cites the 2008 JGR paper and the 2009 Nature paper (`Research/m03-...--network-first-terrain.md:164,174`). I did not reach either paper in this ticket.

## Comparison table

| Method | Recovers | Input | Fit measure | Cost | Explains (visible) | Licence / code | Patch scale (4 km, 10 m)? |
|---|---|---|---|---|---|---|---|
| Uplift inversion (Schott 2023) | U/K map (my inference) | 1 DEM | `unverified` | Interactive forward | Crest line, branching dip-slope valleys | MIT; inversion in code `unverified` | Yes, if the solver holds at 10 m (`unverified`) |
| Chi (Perron and Royden 2013) | θ, ks; steady-state check | DEM, channels | χ-z linearity | Seconds (`unverified`) | Stream long profiles, knickpoints at hard rock | GPL v2 (analysis only) | Yes, with few channels |
| LEM calibration (Barnhart 2020) | Process laws and parameters | DEM + known start + time | Metrics or cell difference (umami) | 30,000 × 30 min | Valley depth and incision | terrainbento/Landlab MIT (`unverified` here) | Tried as route A: 72 runs, 7 of 11 statistics; no known start surface |
| Patch synthesis (Zhou 2007) / quilt | Nothing (copies) | DEM exemplars + sketch | SSD on profiles and overlaps | Minutes | Local texture; layout from the sketch | Idea | Yes (route C's quilt) |
| Sparse dictionary (Guérin 2016) | Noise-atom weights | DEM | PSNR (20.0 vs 24.9 dB) | Seconds | Sharp crests (ridged noise) | `unverified` | Yes, but no geology |
| Orometry (Argudo 2019) | Peak/saddle distribution | Regional DEMs | Classifier accuracy (75 %) | Scales with peaks | Peak spacing on crests | `unverified` | No: 10 to 50 km |
| Learned generators | Latent code (StyleDEM) or nothing | Training DEMs + sketch, low-res map or DEM | Breaching volume, FID, user study | ms to s at use; days to train | Drainage, slope texture | Goslin MIT; others `unverified` | Lochner 4.9 km at 19 m; StyleDEM 5 m |
| Sketch / hydrology / contours | Nothing | Curves | None vs data | Interactive | Silhouette, river graph, contours | Idea | Yes |

## Do any of these make route C obsolete?

Route C, as the project's notes describe it: a Seeded **macro layer** builds every landform over about 250 m at 10 m cells and never reads the DEM; a **quilt** adds real Vicmap detail from about 4 to 250 m; a **finishing step** upsamples to 4 m, cuts creek rills on the valley-floor trunk and breaches small pits (`Explainers/m03-generator-layers.md:4-8,44-54`; `Retro/m03-2026-12-08/01-commits.md:7`; `Retro/m03-lessons.md:5`). The cliff and bench are shaped in the macro layer (`m03-generator-layers.md:47`). That explainer lists no hardness, thermal or joint stage in route C; the record of those stages is in the table below.

Two candidates could replace parts of it, and neither is shown to work:

1. **Route A again, with a measured K.** Invert C3 (and C2–C6) into U/K maps, vary them from the Seed, and run forward stream power with the MIT code. This would replace the macro layer's crest, dip slope and valleys with one erosion pass. Method 1 above sets out what the inversion adds to route A and what it still lacks.
2. **StyleDEM on C3.** Encode C3 with the 5 m model and sample nearby latents. This replaces the macro layer and the quilt together. The risk is that the training data (France) lacks cuestas.

Using C3 directly, as a crop of the real DEM, is the zero-research baseline. The goal says "without copying it", so it fails by definition. It is still worth showing next to every candidate as the ceiling.

### Route C's layers: keep, change or delete

Each line needs evidence. "No paper replaces it" does not count.

| Layer | Keep / Change / Delete / Open | Evidence | Which method from this doc bears on it |
|---|---|---|---|
| Macro layer, forms 1-5: the passed shapes (cuesta, dip slope and valleys, west lowland, SE spurs, east hill) | **Keep, as the reference** | Forms 1-5 passed the fresh visual gate (`Retro/m03-lessons.md:5,12`; `01-commits.md:8,46`), using "soft, single, Seed-placed shapes" (`m03-lessons.md:17`). The gate is the project's own and part of the process under review; the record supports it (`m03-lessons.md:13`). What is kept is the shapes as the target any method must reach, not the way they are built (next row) | Uplift inversion (1) and StyleDEM (7) would have to reach the same shapes another way; neither is tested |
| Macro layer, method: forms stamped one at a time onto the shared macro layer | **Open, for ticket 04** | Against: each form "is a new piece added onto the existing shape, so each one risks seams", which matches the author's "repeatedly applying stamped fixes on top of existing layers" (`Retro/m03-2026-12-08/06-clean-rules-experiment.md:38`); forms that reshape shared ground took 4-7 tries, against 1-2 for local add-ons (`m03-lessons.md:18`); the author expects that "the form may fail as the generation engine may be set up wrong" (`map/map.md:21`); ticket 04 asks whether "the current route stamps forms on layers" should continue (`map/issues/04-reverse-engineering-plan.md:9`). For: only the gate passes in the row above, which show the shapes can be reached this way, not that this is the way to build them | Uplift inversion (1) grows the forms from one erosion pass; StyleDEM (7) is a single model; both are the proposed test tickets |
| Macro layer, crest and summit (form 6) | **Change** | Four methods failed (rulings 35-38, `m03-lessons.md:47`); ruling 39 stops further tries under the current process (`map/map.md:20`). The stamped look comes from analytic primitives with sharp edges or a flat top (`02-handoffs.md:159`; `06-clean-rules-experiment.md:38`). How to change it is `Open` | Uplift inversion (1) grows the crest from erosion instead of placing it; orometry (6) and Guérin 2016 ridged noise (5) as crest diagnostics |
| Quilt, local pick | **Keep, with Change open: still re-picks inside ~750 m-1.5 km** | For: the local quilt pick passed (`m03-lessons.md:12`); it cut the far reach of a macro change from up to 85 m Patch-wide to about 1.5 km (`m03-lessons.md:39`; `01-commits.md:64`), and the global pick and the frozen pick both failed (`m03-lessons.md:38-39`). Against: the same line goes on "but still re-picks inside it" (`m03-lessons.md:39`), and the handoffs give the "quilt reach still ~750 m-1.5 km" (`02-handoffs.md:158`); W1 is parked because "the quilt re-pick moved the crest" (`m03-lessons.md:37`); the explainer calls the pick workaround "a hack that keeps growing" and proposes a pick keyed to the Seed, the tile's position and a coarse ground class (`Explainers/m03-generator-layers.md:9-10,56-72`). These sources disagree on whether ruling 31 fixed the root cause, so the Keep is better than the old picks, not a fix | Patch synthesis (4) is the same family; learned generators (7) could supply the same detail from a model |
| Quilt, texture level | **Open** | One global roughness gives mottle or an airbrushed look; deferred to `quilt-roughness` (`02-handoffs.md:161`) | None found that sets it |
| Finishing step (upsample, trunk rills, pit breaching) | **Keep** for the rills and pit breaching; the 4 m upsample has no cited result (**Open**) | Form 2a's trunk-only rills passed (`01-commits.md:53,59`). No line in the record reports a result for the 4 m upsample itself; the explainer only describes it (`m03-generator-layers.md:7`) | Hydrology-first (8) if valleys are ever drawn as a network |
| Hardness stages | **Delete** | The Landlab hardness stages 1 and 4 failed: the reviewer rejected the cuesta pass as a flat-top artefact (`01-commits.md:42`; `m03-lessons.md:30`). The code is already gone (`01-commits.md:42`), and route C's layer list has no hardness stage (`m03-generator-layers.md:4-8`). So this Delete removes nothing live in route C; it records that the stages must not come back as they were. A hardness map could only come back as candidate 1's measured U/K map, and that test must check for the same flat top before anything else | Uplift inversion (1) and chi (2) measure the hardness pattern instead of authoring it |
| Thermal stage as a separate slope cap | **Delete** | In route A the cap "shovels" the scarp into a 31-degree ramp with grid stripes (`m03-sim-diagnosis.md:8`). The cap was route A's stage; route C's layer list has none (`m03-generator-layers.md:4-8`), so this Delete removes nothing live either | Tzathas 2024 (1, related) puts hillslope processes in the solver; Barnhart (3) found diffusivity weakly identified |
| Thermal as creep inside an erosion loop | **Open** | Recommended as step 1 of the sim fixes (`m03-sim-diagnosis.md:136`); no cited line shows whether it ran before route A was dropped | Only matters if candidate 1 goes ahead |
| Joint stage | **Open** | Weak zones along joints existed in an earlier generator (`Research/m03-...--rock-noise-layers.md:10,112`). Cell-noise cracks made no cliff bays there, and cells "do not match the joint sets" (`rock-noise-layers.md:10,54`). A "round-3 generator" was deleted in fa808c8, "`unverified` that it is the same code" (`01-commits.md:45`). No evidence either way for route C | None of the methods here models joints; ridged noise (5) only for crests |

Macro forms 1-5: I split the row (the audit's option b) rather than argue the Keep, because the only evidence for the stamping method is the gate passes, which the process under review produced, and ticket 04 already owns the question.

Read together, the table changes less of route C than its Delete column suggests. Both Deletes target parts that were already gone or were never in route C. Every live layer is a Keep, or Open, apart from form 6, which ruling 39 had already stopped (`map/map.md:20`). The live part this doc puts at risk is the stamping method, and it hands that to ticket 04 rather than deciding it.

## Six-causes check

One line per cause from `map/assets/peer-inputs-07.md` §3.

1. **The yardstick was the system under review.** Fell in: the first version took route C from `ARCHITECTURE.md` (a harness file) and sized the candidates against its code files. Changed: route C is now described by its layers from the Retro and Explainers. Still falls in, in part: every Keep (the passed macro shapes, the quilt's local pick, the finishing step's rills) rests on the project's own fresh visual gate, and that gate is part of the process under review. The record supports the gate: it decided every pass from 11-30 on and no later run reversed it (`Retro/m03-lessons.md:13`). So the Keeps stand, but as the gate's verdicts, not independent ones, and the proposed test tickets are judged by the same gate.
2. **Existing process counted as credit without evidence.** Fell in: "the quilt is sound" and "the hardness, thermal and joint stages stay" were kept only because no paper replaced them. Changed: each Keep cites a result, and the quilt Keep now also cites the evidence against it (it still re-picks inside ~750 m-1.5 km; the explainer calls the workaround a growing hack), so its verdict is "Keep, with Change open". Joints became Open. The hardness stages and the slope cap are marked Delete, but they were already gone (cause 4), so that is not credit taken away from anything live.
3. **The status quo was shielded.** Fell in, and the first revision missed it: it gave a Keep to the method ticket 04 asks about (forms stamped on layers) on gate passes alone, and left the author's own doubt uncited. Changed: that method is now Open for ticket 04, with the evidence against it in the table; only the passed shapes are kept, as the reference. The 72-run calibration and route B's failed score are used against the project's own past methods. Still falls in, in part: every other live layer is a Keep, and none of them was tested against an alternative.
4. **Adding beat deleting.** Fell in, and the first revision overstated the fix: neither Delete removes anything live in route C. The hardness code was already deleted (`01-commits.md:42`) and route C's layer list never had it; the slope cap belonged to route A (route C's layer list above, and the table's two Delete rows). As the first revision stood, every live layer of route C was a Keep, apart from form 6, which ruling 39 had already stopped, so its real additions were the two proposed test tickets plus a Keep on every live layer. After this round they are the test tickets, Keeps on the passed shapes, the quilt pick and the rills, and Open on the stamping method and the upsample. Still falls in: yes, nothing live is deleted. The test tickets each have a stop rule, and the one live part put at risk, the stamping method, is handed to ticket 04 rather than deleted here. Two of the first version's corrections were withdrawn.
5. **Ponytail was on.** Not applicable: Ponytail is off for this effort (`map/map.md:17`) and this clean session does not load it. The pull it caused (keep what exists) showed up anyway as cause 2.
6. **A written warning didn't stop it.** Fell in: the map says to ignore the current code (`map/map.md:12`), and the first version cited code files all the same. Changed: the report now has a step in which a different clean session audits these fixes against the review before the ticket closes, because this list of causes is prose too.

## Compared with the existing research

I checked the whole of `Research/` (41 files; the YouTube transcripts, the Unreal and PCG docs and the M01 setup docs don't bear on this question), plus the Explainers and the Retro. The main docs that bear on it: M02 `terrain-generation-techniques` and `dependencies-research`; M03 `procgen-relief-methods` and its plan-gaps file, `landscape-evolution-models`, `calibration-report`, `start-surface`, `deformation-research`, `sandstone-erodibility-k`, `late-uplift`, `network-first-terrain` and `rock-noise-layers`; `Explainers/m03-terrain-approaches.md` and `m03-sim-diagnosis.md`; `Retro/m03-lessons.md`.

**Wrong**
- M02 rejects machine learning: "Needs training data and has little control" (`m02-...--dependencies-research.md:94`; also the GAN row in `m02-...--terrain-generation-techniques.md`). The sketch-, style- and DEM-conditioned generators in method 7 show the control claim is out of date for terrain since 2017. Lochner 2023 and StyleDEM 2023 released pretrained models, so "needs training data" applies only to fine-tuning.

**Incomplete**
- **Schott's inversion is named but never followed up.** `m03-...--deformation-research.md:101` says "Schott can also recover uplift from a DEM", marked "idea only". No doc links it to route A's missing K or to route C's macro layer. Schott's inversion method itself is still `unverified` here.
- **Barnhart's identifiability result is missing.** `m03-...--landscape-evolution-models.md:36` cites Barnhart 2020 only as the Landlab toolkit, and line 88 recommends tuning K and U against the DEM. The project did that: `m03-...--calibration-report.md` records 72 runs that stalled at 7 of 11 statistics, with the failures blamed on the rock stack rather than the dials. Barnhart's finding (only a few parameters, mainly the channel-erosion ones, are well identified) explains that stall. Barnhart's study used a known start surface, but found low sensitivity to initial and boundary conditions, so it does not show that one is needed; `start-surface.md:13` records that the Patch has none.
- **umami and Dakota are missing, and they should not be adopted as the judge.** No doc covers them. The project's own evidence against statistic-based fit scores is strong: route B's score ranked a known-bad field above real terrain (`Retro/m03-lessons.md:29`), box-median statistics matched a wrong picture (`m03-lessons.md:32`), and histogram tuning hid missing physics (`Explainers/m03-sim-diagnosis.md:11`). The first version's line that the calibration loop is "a home-grown version of what umami and Dakota already structure" is withdrawn as a recommendation.
- **Chi is covered as a check, not as a measurement.** `landscape-evolution-models.md:69-70` describes chi analysis (Perron and Royden 2013) and slope-area fitting as validation. Missing: using chi on C3 to measure θ and ks before any fit, and as the steady-state test the inversion depends on.
- **Example-based synthesis is covered only in part.** Guérin 2017's cGAN appears in `deformation-research.md:106` (rejected as the core because no rule traces to a source), and example-based synthesis is family 4 in `Explainers/m03-terrain-approaches.md` (from memory, `unverified` there). Missing: patch synthesis (Zhou 2007) as the published form of route C's quilt, and the post-2017 DEM-conditioned generators (Lochner, StyleDEM, Goslin).
- **M02's "no data file at launch" framing** ("None of them needs a data file at launch") was a scope choice for M02, not a research error. It left DEM-driven methods unsurveyed; route C later used the DEM, and this doc fills that gap. (Moved here from "Wrong" in the first version.)
- **M02 says Schott uses "80 to 600 m cells"** (`m02-...--terrain-generation-techniques.md:67,103`). I could not confirm this (`unverified` both ways). If true, the inversion at 10 m needs a test.

**Already covered (agrees)**
- Stream power as the forward model for branching valleys, and Génevaux 2013 as river-first (M02).
- Landlab's per-layer K for hard-over-soft cuestas (`landscape-evolution-models.md:63`), and no published sandstone K (`sandstone-erodibility-k.md:8`).
- The start surface is unknown and the ranges are old (`start-surface.md:12-13`); this doc adds that Barnhart's study had a known start, though it found the result had low sensitivity to it.
- Tzathas 2024 as the analytical solver; M02 found no code, and I found none either (`unverified`).
- Geomorphons as the shape measure, through PTRM (M03).
- Valley spacing after Perron et al. (`network-first-terrain.md`).
- Ridged noise for crests (M02 table), now backed by Guérin 2016's PSNR comparison.

## Pointers

- **Engine shape.** These findings bear on the map's "Not yet specified: the engine shape a reverse-engineered model implies" (`map/map.md:31`). StyleDEM would be a single-model engine: one network replaces the macro layer and the quilt, and a Seed is a point in latent space. The uplift-map route is a layered engine: a measured U/K map, then a forward erosion pass, then detail and finishing on top, with the Seed varying the map.
- **Proposed test tickets that feed ticket 04.** Ticket 04 asks which model families to try, how a fit is judged and what would prove the assumption wrong (`map/issues/04-reverse-engineering-plan.md`). Both tickets are type test, judged by the picture (the fresh visual gate, 20 m block-mean hillshade, blurred against blurred; `Retro/m03-lessons.md:13`), and both stop after the first day if it fails.
  1. **Route A with a measured K (uplift inversion).** First one-day test: run chi on C3's dip-slope streams. If the χ-z lines are far from straight, C3 is not near steady state; stop, and record that the inversion has no sound basis here. If they are straight, invert C3 into a U/K map at 10 m (with Schott's code if the release includes the inversion, otherwise from the steady-state law), run forward from a nearly flat start, and compare hillshades with C3. Pass: branching dip-slope valleys and the crest line come back, with no flat top on the cuesta. Fail: route A's lesson stands; stop. Only a pass earns a second day: perturb the map from a Seed.
  2. **StyleDEM on C3 (single model).** First check the code and model licences; stop if they don't allow use. First one-day test: encode C3 with the 5 m model, decode it, and compare hillshades with C3. Pass: the cuesta asymmetry, the cliff band and the dip-slope valleys survive the round trip. Fail: stop. Only a pass earns a second day: perturb or style-mix the latents from a Seed and check the result still reads as Grampians.

## Not done

- I could not read the Schott 2023 full text or the Tzathas 2024 PDF (bot protection and HTTP 403). The inversion method, its error metric and its cost remain `unverified`.
- Barnhart Part 2 (calibration results) was not read; only Part 1 and the umami paper.
- I did not check code licences for Guérin 2017, Lochner 2023 or StyleDEM, or the Hugging Face model licences.
- I ran no tests: this ticket was research only.
- The revision did no new web research and re-fetched no citation.

## Sources

- Schott et al. 2023: https://aparis69.github.io/public_html/projects/schott2023_Uplift.html ; https://doi.org/10.1145/3592787 ; https://github.com/H-Schott/StreamPowerErosion
- Cordonnier et al. 2016: https://www.cs.purdue.edu/homes/bbenes/papers/Cordonier16CGF.pdf
- Tzathas et al. 2024: https://diglib.eg.org/handle/10.1111/cgf15033
- Perron and Royden 2013: https://dspace.mit.edu/handle/1721.1/75359 ; https://csdms.colorado.edu/wiki/Model:Chi_analysis_tools
- Goren, Fox and Willett 2014: https://cris.bgu.ac.il/en/publications/tectonics-from-fluvial-topography-using-formal-linear-inversion-t-2/
- Petit, Jourdon and Coltice 2025: https://esurf.copernicus.org/articles/13/1263/2025/
- Barnhart et al. 2020 Part 1: https://par.nsf.gov/biblio/10169527-inverting-topography-landscape-evolution-model-process-representation-conceptualization-sensitivity-analysis
- umami: https://umami.readthedocs.io/en/latest/umami.calculations.html ; https://par.nsf.gov/servlets/purl/10128632
- Zhou et al. 2007: https://faculty.cc.gatech.edu/~turk/my_papers/terrain_synth_tvcg.pdf
- Efros and Freeman 2001: https://people.eecs.berkeley.edu/~efros/research/quilting.html
- Guérin et al. 2016: https://perso.liris.cnrs.fr/eguerin/download/eg2016.pdf
- Argudo et al. 2017: https://perso.liris.cnrs.fr/egalin/Articles/2017-landscape-synthesis.pdf
- Argudo et al. 2019: https://people.cs.uct.ac.za/~jgain/wp-content/papercite-data/pdf/argudo2019.pdf
- Guérin et al. 2017: https://www.cs.purdue.edu/homes/bbenes/papers/Guerin17ToG.pdf
- Lochner et al. 2023: https://pubs.cs.uct.ac.za/id/eprint/1583/
- Perche et al. 2023 (StyleDEM): https://arxiv.org/abs/2304.09626
- Goslin 2025: https://arxiv.org/html/2512.08309v3 ; https://github.com/xandergos/terrain-diffusion
- Gain, Marais and Straßer 2009: https://pubs.cs.uct.ac.za/id/eprint/516/1/terrsketch.pdf
- Génevaux et al. 2013: https://www.cs.purdue.edu/homes/bbenes/papers/Genevaux13ToG.pdf
- Huftier et al. 2026: https://diglib.eg.org/items/03667fca-b56b-4359-a879-0f8476c55195
- Jasiewicz and Stepinski 2013: https://doc.esri.com/en/arcgis-online/latest/analyze/how-geomorphon-landforms-works.html
- Project material (not web): `material/research/Research/`, `Explainers/`, `Retro/`, and `material/map/`, cited inline by path and line.
