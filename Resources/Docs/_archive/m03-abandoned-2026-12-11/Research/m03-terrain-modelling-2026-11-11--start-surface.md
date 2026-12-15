# Start surface for the Patch's Landlab run

> **Research for a frozen route (2026-12-11, clean-harness ticket 20).** This fed an M03 route that has since been frozen (see `Resources/Docs/Retro/m03-lessons.md`). It stays as research, not as a plan.

Card: `m03-terrain-modelling-2026-11-11` (rule S4, start surface). Research only; nothing in the sim was changed or run.

## Summary

- **What we do now:** the run starts from random smooth hills (standard deviation 120 m, bumps about 100 m wide). That gives 382 m of relief before any erosion, the same as the real terrain. The number has no source.
- **What published models do:** every start surface I could read is flat or gently tilted, with random roughness of **0.001 to 1 m** added to each cell. Not one starts with hills. [L1][L2][M1][G1]
- **Why the roughness exists:** only to make water converge into channels. Landlab's own tutorial says it is "not strictly necessary" to run, but it lets flow converge and channels form. [L2]
- **Does it matter later:** yes, in layout. The channel pattern from the starting roughness stays "burned in" for the whole run (100 Myr in the study). Overall statistics such as relief spread and hypsometry (share of land at each height) stay predictable. [M1]
- **Scale check:** the Patch uplifts about 300 m in total (3e-5 m/yr x 10 Myr). 120 m of start noise is 40% of that. The studies use noise thousands of times smaller than the relief they grow. (My arithmetic.)
- **Grampians history:** the ranges are not new. The sources say they were mountains with strike ridges (ridges that follow the rock layers) long before 10 Ma, and today's valleys still follow that old pattern. [R1] So a 10 Myr run does not build the ridges from nothing. It reshapes ridges that already exist.
- **What I could not find:** how high the ranges stood at 10 Ma, and whether a flattened surface cut across them. Both are `unmeasured`. The adjacent Dundas Tableland is a documented low-relief weathered surface. [R1][J1]
- **Recommendation:** start from a nearly flat surface that cuts across the tilted rock layers, plus 0 to 1 m of random roughness per cell, no smoothing, pinned (not a dial). The Seed still varies the channel layout. This is a modelling choice, not a measured fact. The 1 m figure is borrowed from published practice and needs a quick sensitivity test.
- **Needs your call:** see "Open questions" at the end.

## Picture 1: Grampians history, as far as the sources go

```mermaid
timeline
    title Western Victoria and the Grampians, with the 10 Myr run window marked
    section Palaeozoic - ranges born
        ~500 Ma : Volcanic arc west of the future ranges [R1]
        ~430-400 Ma : Sand and mud fill a deep basin, then thrust, stack and tilt [R1][H1]
        ~400-170 Ma : Several km of rock stripped. Ranges stand as strike ridges with deep valleys [R1]
    section Mesozoic to Palaeogene - long quiet
        ~170 Ma : Australia and Antarctica begin to split [R1]
        Cretaceous to Palaeogene : Plateau-like palaeosurface erodes. Gravels now cap low hills at 220-290 m in the upper Wimmera [R1]
    section Neogene - the run window
        ~10 Ma : Sea retreats from the Murray Basin [R1]. Ranges possibly a headland or island [H1, unverified]
        ~6-5 Ma : Warm spell. Sea pushes into valleys of the old terrain [R1]. Dundas Tableland uplifted ~200 m [H1, unverified]
        Late Pliocene : Sea retreats south. Deep weathering on the Dundas Surface stops [J1]
        ~5 Ma on : Volcanoes erupt on the new plains [J1]
    section Now
        Today : Ranges are 450-1000 m, with sand aprons and plains around [R1]
```

Simplified: dates are rounded and several are "about"; the sources disagree on some (see Q3). The window marked "the run" is the Neogene block, which is my reading of "10 Myr", not something a source says. Nothing here says how high the Patch stood at any date.

## Q1. What start surfaces do models use?

**Term first.** *White noise* means every cell gets its own independent random number. *Smoothing* blurs that so neighbouring cells share similar values, giving hills. The sim now smooths (10 cells, about 100 m); every source below uses unsmoothed per-cell noise.

| Source | Shape | Random roughness added | Cell size | Why they say |
|---|---|---|---|---|
| Landlab SPACE tutorial [L2] | Plane tilted to one corner, gradient 1e-5 | uniform 0 to 0.001 m | 100 m | "to force flow convergence and channelization" |
| Landlab smooth-threshold eroder tutorial [L3] | Ramp, gradient 0.001 | 0.1 x rand, so 0 to 0.1 m | 100 m | steady-state test |
| Landlab PriorityFlood tutorial [L4] | Flat | rand, 0 to 1 m (core nodes) | 10 m | none given |
| Landlab Lithology tutorial [L5] | Flat | 0.01 x normal random (about 0.01 m) | tutorial grid | none given |
| Landlab ErosionDeposition shared-stream-power tutorial [L6] | Flat | rand/1000, 0 to 0.001 m | tutorial grid | none given |
| Landlab docstrings (installed 2.11): ErosionDeposition, LateralEroder [L7] | Plane tilted up to the upper right | 0 to 0.1 m | 10 m | tiny test grids |
| Gasparini, Forte and Barnhart 2024 [G1] | random surface, 0 to 1 m | 0 to 1 m | 100 m, 20 x 20 km | "creates more realistic looking drainage networks"; run 100 Myr first |
| Morris and Roberts 2025 [M1] | surface plus white noise | "0 <= z <= 1 m" (also red and blue noise tested) | 1 km, 100 x 100 km | "to enable realistic drainage networks to form"; run 100 Myr, uplift 0.2 m per kyr |
| Perron and Fagherazzi 2012 [P1] | "low-relief surface decorated with random noise" (from citing papers, amplitude not read) | not read | not read | initial conditions can explain variation between landforms |
| FastScapelib examples [F1] | A 1000 m or 100 m high plateau (examples) | not stated | not stated | no reason given |

What this says: nobody I read uses hills as a start. The two real-surface-like starts (FastScapelib plateaus) are demonstrations of erosion and deposition, not terrain imitations, and give no reason.

Two quotes worth keeping:
- Landlab: roughness is "not strictly necessary" to run, but "allows flow convergence, channelization, and the development of realistic landscapes". [L2]
- Gasparini: "random elevation initial surface was used because it creates more realistic looking drainage networks". [G1]

**So what for the Patch:** the Patch's start noise is 120 m, about 100 to 100,000 times larger than any published start roughness here (0.001 to 1 m). Rule S4 becomes: nearly flat surface plus tiny per-cell roughness, not smoothed hills.

## Q2. How much does the start noise matter, and when is it forgotten?

Why before how: if the start decides the result, the Seed (which makes the noise) controls the layout, and the author needs to know whether that is the wanted behaviour.

- **Layout is remembered, not forgotten.** Morris and Roberts: planforms (the map pattern of ridges and channels) from noisy starts tend to be "burned" into the landscape for the whole 100 Myr run, because steady uplift does not erase the early pattern. [M1, section 2.5]
- **Even tiny noise changes layout.** Noise under 1% of cumulative uplift was enough to push recovered tectonic rates outside a factor of two. [M1, abstract]
- **Statistics are steadier than layout.** Hypsometry and length-area relationships "appear predictable"; individual shapes vary. They recommend ensembles of hundreds to thousands of runs. [M1, abstract]
- **Perron and Fagherazzi 2012** argue that variation between landforms can come purely from different starting conditions, with the same physics. [P1, abstract only] A citing paper says channel spacing is "not sensitive to small perturbations" in the start. That is second-hand: `unverified`.
- **Is it only to give water a direction?** Close, but not exactly. The sources say roughness lets flow converge and form channels, and gives more realistic drainage maps. They do not say the run fails without it. [L2][G1][M1]
- **How long until the Patch forgets it?** `unmeasured`. No source gives a forgetting time. To measure: run the same Seed at three noise sizes (for example 0.1, 1 and 10 m) and a few Seeds each, and compare the 11 calibration statistics. If statistics barely move with amplitude but the drainage map moves with Seed, noise can be pinned.

Scale comparison (noise against total uplift in the run; ratios are my arithmetic):

| Run | Start noise | Total uplift in run | Noise as share of uplift |
|---|---|---|---|
| Morris and Roberts [M1] | up to 1 m | 0.2 m/kyr x 100 Myr = 20,000 m | 0.005% |
| Patch now | 120 m std, 382 m relief | 3e-5 m/yr x 10 Myr = 300 m | 40% |
| Patch at 1 m (proposed) | 1 m | 300 m | 0.33% |

**So what for the Patch:** the Seed's job is to decide the channel layout, and a 1 m start does that (it is above zero and under the 1% line where [M1] says layout already shifts). 120 m instead pre-builds the hills, so erosion only reshapes them.

## Q3. Which moment in Grampians history, and what did the surface look like?

**Terms.** *Strike ridge*: a ridge that runs along the direction of tilted rock layers, because hard layers wear slowly. *Palaeosurface*: an ancient land surface, now partly buried or eroded. *Planation surface* (peneplain): a worn-down, nearly flat surface cut across rock of different hardness.

What the sources say, in order of strength:

1. **The ranges were already ridges long before 10 Ma.** The Wimmera land assessment says the Grampians "are likely to have existed as a large mountain range rising thousands of metres", "strongly controlled as strike ridges with deep valleys", and "current day valleys assimilate prehistoric conditions with minor modifications", calling these "extremely old landscapes and well preserved". [R1, section 2.1, Episode 1] It also says several km of rock were stripped between the late Palaeozoic and Jurassic. [R1, Episode 3] This is an official report summarising other authors (Morand et al. 2003, Cayley and Taylor 2001); I did not read those.
2. **A broad, plateau-like surface existed further out.** "Plateau-like remnants of the Mesozoic palaeosurface" eroded after the Gondwana break-up; gravels from it now sit at 220 to 290 m on hillslopes in the upper Wimmera catchment. [R1, Episode 3] That is a different part of the region than the Grampians, so it does not date the ranges' relief.
3. **The Dundas Tableland next door is a low-relief surface.** It is described as a "peneplain" with deep lateritic weathering, domally uplifted, with rivers (Glenelg, Wannon) cutting narrow valleys into it since the Neogene. [R1, 2.3] Its deep weathering stopped developing around the late Pliocene. [J1] That is the nearest documented flattened surface, but it is a tableland, not the sandstone ranges.
4. **The sea.** A marine incursion 5 to 6 Ma pushed into the drainage networks of the old terrane, then retreated, leaving Parilla Sand beach dunes. [R1, Episode 4] By the end of the Pliocene the sea "had been close to the southern edge of the Western Uplands" before retreating south. [J1] Search summaries of strandline papers say the oldest strandlines near the Dundas Tablelands reflect uplift while the shore retreated; I could not open those papers: `unverified`.
5. **Headland or island, and 200 m uplift.** The 2018 Hamilton Field Naturalists excursion notes (Ross Cayley's tour) say the Grampians area was "uplifted some 200 m, appearing as an island in a shallow sea", and that the Dundas Tableland "arose some 6 mya when the block was uplifted 200 m". [H1] These are club notes of a talk: `unverified`. They mix the Grampians and the Dundas Tableland. I found no primary source for the 200 m figure. (Worth noting: 200 m over 6 Myr is about 3.3e-5 m/yr, close to the sim's 3e-5. That agreement is mine, not a source's.)

What is **not** answered:
- Whether the Grampians were planed flat at about 10 Ma, or already high. No source I read says. `unmeasured`.
- The relief at 10 Ma. `unmeasured`. Would be measured by fission-track or helium dating of the ranges (how fast and when they cooled as rock was removed), cosmogenic erosion rates on the ridges, and heights of dated palaeosurface remnants and Pliocene shorelines. The search for such Grampians data returned nothing usable.
- The sources disagree on the setting: the 5 to 6 Ma sea is dated to a warm spell in [R1]; the ranges-as-island claim comes only from [H1]. Also [R1] says "little structural uplift" since the White Hills Gravel in the upper Wimmera, while [R1] 2.3 and [H1] describe Neogene uplift of the tablelands. Different places, but not reconciled.

So which moment? The best-supported statement is that a 10 Myr window covers the Neogene: sea retreating, tablelands rising, ranges already standing as strike ridges. The ridges are inherited, not built in the window.

**So what for the Patch:** the real 10 Ma surface was not "flat plus hills". It was old ridges and valleys on the tilted rock stack, with a lower, flatter surface beyond. The ridges are the rock stack (S1) being exposed. The start surface should therefore not carry its own relief; the hard and soft layers should. If the author wants inherited relief, its size is `unmeasured` and needs one of the measurements above before it is a rule.

## Q4. Recommendation

| Choice | Recommendation | Basis |
|---|---|---|
| Shape | Nearly flat surface cutting across the tilted rock stack, no designed relief | Published starts are flat or gently tilted [L2-L7][G1][M1]. Relief should come from hard and soft layers exposing under uplift. The geology argues for old ridges, but their size is `unmeasured`, so no number goes in. |
| Regional tilt | None for now. Every outer edge is already an outlet, so water has somewhere to go | Landlab tilts for a single outlet corner [L2][L3]. Mean slope of the Patch: `unmeasured`, measurable from the Vicmap DEM (M05). |
| Roughness amplitude | 0 to 1 m uniform per cell (about 0.33% of the 300 m total uplift) | Same as Gasparini [G1] and Morris and Roberts [M1], inside Landlab's 0.001 to 1 m range. Borrowed convention, not derived for 10 m cells: `unverified` for this grid. |
| Smoothing | None (per-cell white noise). Set the smoothing constant to 0 | All sources use per-cell noise. Smoothing makes hills, which is the current problem. |
| Dial or pinned | Pinned. Seed is the only randomness | Fits "dials are not random". Amplitude is not the lever that varies the landscape; arrangement is, and that is what the Seed controls [M1]. The author can overrule. |
| Check before trusting | 3 amplitudes (0.1, 1, 10 m) x 3 Seeds, compare the calibration statistics | Turns the borrowed number into a measured one. |

Effect to expect (my reading, `unverified` until run): with a near-flat start the tuner can no longer raise relief by raising noise, so it must use uplift, rock hardness and the step size instead. That is the point.

**So what for the Patch:** rule S4 becomes "near-flat surface cutting across the tilted rock stack, plus 0 to 1 m per-cell roughness from the Seed". The existing `noiseAmplitude` dial (schema `x-unmeasured`) becomes a pinned constant, and `NOISE_SIGMA_CELLS` becomes 0. Both still need the sensitivity check above.

## Open questions for the author

1. Is the start allowed to be flat, with the ridges coming only from the hard and soft layers? Or do you want "inherited relief" (old ridges already standing)? The second needs a measurement we do not have.
2. Pin the roughness, or keep one dial? I recommend pinned.
3. Run window: the sources support about 6 Myr of documented Dundas uplift (a club-notes claim) and a sea until about 5 Ma. Is 10 Myr still the right length, or should it be 6?
4. Is a 3-amplitude by 3-Seed sensitivity test worth running before S4 is rewritten?

## Not verified

- Perron and Fagherazzi 2012 beyond the abstract and citing papers' summaries.
- Braun and Willett 2013 (cited only as the Fastscape reference; I did not find its start surface).
- Any Murray Basin strandline paper (abstracts only through search summaries).
- The 200 m uplift figure and the "island in a sea" claim (club notes only).
- Licences for [R1], [J1], [H1]: none stated in the files.

## Sources

| ID | Source | Licence | What I read |
|---|---|---|---|
| L1 | Landlab 2.11.0 installed in `Tools/.venv/Lib/site-packages/landlab`: `components/hack_calculator/hack_calculator.py` line 109, `components/drainage_density/drainage_density.py` lines 69-70, `components/concentration_tracker/concentration_tracker_for_space.py` lines 160-163 (docstring tests adding rand or randn noise to flat or near-flat starts) | MIT (package metadata, `License-Expression: MIT`) | Code lines |
| L2 | Landlab tutorial, SPACE large-scale eroder: https://github.com/landlab/landlab/blob/master/docs/source/tutorials/landscape_evolution/space/SPACE_large_scale_eroder_user_guide_and_examples.ipynb | MIT | Full notebook text, cells on grid and initial condition |
| L3 | Landlab tutorial, smooth threshold eroder: https://github.com/landlab/landlab/blob/master/docs/source/tutorials/landscape_evolution/smooth_threshold_eroder/stream_power_smooth_threshold_eroder.ipynb | MIT | Full notebook text |
| L4 | Landlab tutorial, PriorityFlood landscape evolution model: https://github.com/landlab/landlab/blob/master/docs/source/tutorials/flow_direction_and_accumulation/PriorityFlood_LandscapeEvolutionModel.ipynb | MIT | Full notebook text |
| L5 | Landlab tutorial, Lithology and LithoLayers: https://github.com/landlab/landlab/blob/master/docs/source/tutorials/lithology/lithology_and_litholayers.ipynb | MIT | Full notebook text |
| L6 | Landlab tutorial, shared stream power: https://github.com/landlab/landlab/blob/master/docs/source/tutorials/landscape_evolution/erosion_deposition/shared_stream_power.ipynb | MIT | Full notebook text |
| L7 | Landlab installed source docstrings: `components/erosion_deposition/erosion_deposition.py` lines 93-110, `components/erosion_deposition/shared_stream_power.py` line 100, `components/lateral_erosion/lateral_erosion.py` lines 43-63 | MIT | Code lines |
| M1 | Morris, M. J. and Roberts, G. G. (2025), Impact of noise on landscapes and metrics generated with stream power models, Earth Surf. Dynam. 13, 1003-1038. https://esurf.copernicus.org/articles/13/1003/2025/ | CC BY 4.0 (stated on page) | Full text via a fetch tool's summary: abstract, sections 2.1, 2.2.2, 2.3, 2.5. Discussion and conclusion sections were cut off, so I did not read them |
| G1 | Gasparini, N. M., Forte, A. M. and Barnhart, K. R. (2024), Numerically simulated time to steady state is not a reliable measure of landscape response time, Earth Surf. Dynam. 12, 1227. Read preprint: https://esurf.copernicus.org/preprints/esurf-2023-17/esurf-2023-17-manuscript-version5.pdf. Published: https://esurf.copernicus.org/articles/12/1227/2024/ | Licence line not found in my extract; ESurf is normally CC BY, `unverified` | Preprint text, experiment set-up section |
| P1 | Perron, J. T. and Fagherazzi, S. (2012), The legacy of initial conditions in landscape evolution, Earth Surf. Process. Landforms 37, 52-63, doi 10.1002/esp.2205. https://onlinelibrary.wiley.com/doi/abs/10.1002/esp.2205 | Publisher copyright (paywalled) | Abstract only, through search summaries. The Wiley page returned 403. Statements about noise from citing papers are second-hand |
| F1 | FastScapelib-Fortran documentation: https://fastscape.org/fastscapelib-fortran/ | Not stated on the page | Page text: initial-topography functions and the Fan and test examples |
| R1 | Martin, Rowan, Joyce, Rees, Robinson et al. (2005), Wimmera Land Resource Assessment, ch. 2 Geomorphology of the Wimmera, DPI Victoria. https://soilhealth.ccmaknowledgebase.vic.gov.au/vro_archive/assets/regions/wimmera/pages/soil_landform_mapping_pdf_docs/$file/wlra%202%20geomorphology%20of%20wimmera.pdf (this is source [B] in the geology doc) | Not stated in the file, `unverified` | Text-extracted; read section 2.1 Episodes 1 to 5 in full, plus the Western Uplands intro and sections 2.2 and 2.3 by search |
| J1 | Joyce, E. B. (2003), Western Volcanic Plains, Victoria, CRC LEME. https://crcleme.org.au/RegLandEvol/WVicPlains.pdf. Corroboration: Joyce, A new regolith landform map of the Western Victorian Volcanic Plains, https://crcleme.org.au/Pubs/Monographs/regolith98/10-joyce.pdf | "© CRC LEME 2003", no licence stated | Full 5-page text (WVicPlains); one passage of the 10-page map paper |
| H1 | Hamilton Field Naturalists Club, Grampians region geology excursion with Ross Cayley, 17 Nov 2018 (source [D] in the geology doc). https://hamilton-field-naturalists-club-victoria.org.au/images/downloads/publications/excursions-projects-reports/excursion-reports/2018-11-excursion-grampians-region-geology.pdf | Not stated | Full text, second-hand notes |

Method note: the PDFs were read by extracting text with the `pypdf` library installed into a temporary folder outside the project. Nothing in the project was changed except this file.
