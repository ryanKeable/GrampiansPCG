# Landscape evolution models: the maths and the order of steps

Research for M03 terrain modelling. Written 2026-11-16. Extends `m02-research-phase-2026-11-11--terrain-generation-techniques.md` (which already picks stream power) and uses the fields in `m03-terrain-modelling-2026-11-11--forces-to-fields.md`.

## Summary

- A **landscape evolution model** is a program that steps a heightfield forward in time with three forces: the land is pushed up, rivers cut down, and hillslopes smooth out. Every model I checked uses this same trio.
- **Stream power** means river cutting speed grows with how much water arrives (drainage area, the land upstream that drains to a point) and how steep the river bed is. It is the river-cutting term in all of them.
- **Order in one time step** (Landlab's own example loop): work out where water flows, add up drainage area, cut rivers, smooth hillslopes, then raise the land. Our pipeline can copy this order.
- **Erodibility** (how easily a rock wears away, called K) is the term that matters for the Grampians. A hard sandstone cap over soft rock is modelled by giving each layer its own K. Published models do this and get escarpments that retreat (Ward 2019, Forte 2016).
- Real K varies over orders of magnitude by rock type. I found published K for granite, volcanic and mudstone (Stock and Montgomery 1999) but **no sandstone K**, so the Patch's hard-versus-soft ratio stays a placeholder. Ward 2019 used a cap 200 times harder than its base, as one example ratio.
- Most "real" values are tuned against real terrain, not measured directly. That is how we should treat ours.
- For the Patch: copy the step order, keep K as a per-rock map, tune K and uplift against the Vicmap DEM (CC BY 4.0). Flexure (the crust bending under load) acts over tens of km, so I recommend skipping it at 4 km (my reasoning, `unverified`).

## One time step

```mermaid
flowchart TD
  A[Heights from last step] -->|which way does water run downhill| B[Flow routing]
  B -->|add up land draining to each cell| C[Drainage area]
  C -->|area and slope give cutting speed| D[River incision]
  D -->|lowered heights| E[Hillslope diffusion]
  E -->|smoothed heights| F[Uplift]
  F -->|raised heights; layers move with the rock| G[Update rock layers and K]
  G -->|next time step| A
```

Simplified: Landlab's lithology tutorial loop runs flow accumulation, erosion, then uplift, with diffusion added in its third example (read in full). Where diffusion sits varies by model, and Theodoratos 2018 writes the three terms as one sum (incision, diffusion, uplift). Real models also fill pits and handle lakes, and some add deposition; I left those out. Order inside a step matters less than keeping steps small (Landlab warns that long steps can still go unstable).

## Models and experiments

| Model or experiment | What it does | Key math | Licence | Useful for us |
|---|---|---|---|---|
| Stream power with diffusion (Howard 1994, Whipple and Tucker 1999) | The base recipe all the others use | `dz/dt = U - K A^m S^n + D lap(z)` (A area, S slope) | Papers | The equation we map below |
| CHILD (Tucker et al. 2001) | Triangular-mesh model with rainfall events, detachment-limited incision | Same form | Not checked (`unverified`) | Origin of the Forte caprock work |
| Landlab (Barnhart et al. 2020) | Python toolkit of swappable parts: flow, FastscapeEroder, LinearDiffuser, Lithology | Same form, threshold term optional | MIT (README) | Offline prototype and tuning; reference for step order |
| FastScape (Braun and Willett 2013) | Fast implicit solver for stream power, order N, stable at large steps | Implicit scheme on the same equation | Paper; fastscapelib is GPL-3.0 (m02 doc) | Idea to reimplement; do not link the library |
| TTLEM (Campforts et al. 2017) | MATLAB model that avoids numerical blurring of knickpoints | Higher-order finite volume for stream power, plus slope-dependent diffusion with a threshold slope | Paper CC BY 3.0 (read); code licence not read | Why the solver choice matters for sharp cliffs |
| Forte et al. 2016 (CHILD variant) | Layered rock strength | Per-layer K | Paper | Hard-over-soft behaviour |
| Ward 2019 | Cap rock in dipping strata | Per-layer K, dip 3.4 degrees | Paper | Tilted resistant layer forming cuestas (tilted ridges with one steep face) and cliff bands |
| Sandbox rain-and-uplift tanks (Hasbargen and Paola 2000; Graveleau et al. 2012 review) | Silt in a tank, artificial rain, outlet lowered to mimic uplift | Not equation-based | Papers | Shows the landscape settles to an uplift-erosion balance (steady state) |

## Terms mapped onto our parameters

| Term (plain meaning) | Our parameter or algorithm | Units | Typical range (source) | Seed effect |
|---|---|---|---|---|
| U, uplift: how fast the land rises | Uplift map (pipeline step 1), field "uplift amount" | m per year (model time) | Baseline 1e-4 m/yr "typical" (Theodoratos 2018). Ward 2019: 1e-5 to 1e-4 m/yr. Our own arithmetic: 120 m over 6 Ma is about 20 m/Ma = 2e-5 m/yr (inputs from forces-to-fields, regional, not Patch) | Noise shapes the map; bearing and intensity parameters steer it |
| K, erodibility: how fast rock wears under flow | Rock-hardness layer, inverted (step 2); field "rock hardness" and parameter "hard-vs-soft ratio" | m^(1-2m) per year | Stock and Montgomery 1999, m=0.4: granite/metamorphic 1e-7 to 1e-6; volcaniclastic 1e-5 to 1e-4; mudstone 1e-4 to 1e-2. Sandstone not found. Ward 2019 ratio: cap 200 times harder than base | None directly; hardness map comes from rule numbers and block layout. Seed only via ranged parameters |
| A, drainage area | Flow routing and accumulation (step 3 input) | m2 | Computed, not set | None (derived from heights) |
| m, n, exponents | Two constants in the stream power step | none | m=0.5, n=1 from the "unit stream power" case (Whipple and Tucker 1999, via Harel 2016 summary); m/n commonly 0.4 to 0.6, with n at or above 1 (Harel 2016, summary) | None; pin them |
| Threshold: cutting only starts above a flow-and-slope limit | Optional subtract in the stream power step | same as E | Landlab default 0 (docs); real values `unmeasured` | None; leave at 0 first |
| D, diffusivity: how fast loose soil creeps downhill | Hillslope smoothing; our "thermal erosion" pass is the nearest relative | m2 per year | Baseline 1e-2 m2/yr (Theodoratos 2018). Compilations 1e-7 to 1e-1; Oregon Coast Range 3.2e-3 to 5.3e-3 (Roering 1999, summary) | None; pin it, or range-and-Seed |
| Critical slope Sc | Slope cap in thermal erosion (our "outwash gradient cap" is a separate thing) | m/m | 0.6 to 1.4 in compilations; 1.25 at Oregon site (summary) | None |
| Flexural isostasy (crust bends when material is removed) | Not mapped; skip | | Whole-crust scale, tens of km (`unverified` for our case) | None |
| Time and steady state | Number of model steps to run (step 3) | years (model) | Steady slope: `S = (U / (K A^m))^(1/n)` (follows from the equation; Perron and Royden 2013 use the U/K ratio) | None; fixed count |

Australian numbers I found: Stock and Montgomery 1999 fitted Australian rivers with stable base level to `K A^0.3 to 0.5 S^1` (abstract, via search summary). Southeastern Highlands bedrock incision averages 9 m/Ma (Heimsath, summary), and Flinders/Barrier Range gorges incise 0.9 to 4.7 m/Ma (Jansen 2006, summary). Escarpment retreat in SE Australia is about 2 km/Myr (search summary of a knickpoint study, authors not read). None is Grampians-specific.

Do not copy the Landlab tutorial values (K 3e-4 and 1e-4, D 0.4 and 0.001). They are toy numbers for a demonstration (tutorial read in full).

## Which models handle rock layers

- Best: **Landlab Lithology/LithoLayers**. Each layer carries its own K and D, the exposed rock sets K at each cell, and layers move as erosion and uplift act (tutorial, read in full).
- **Forte et al. 2016** and **Ward 2019** show the result: a cap rock exhumed by uplift forms an escarpment that then retreats; erosion can be above or below the uplift rate (search summaries; papers not read).
- The simple stream power with one K everywhere cannot do this. Our m02 table already marks "rock layers" as needed.

## Validation

- Chi analysis (Perron and Royden 2013) rescales a river profile so a steady-state river becomes a straight line whose slope is the U/K ratio. It flags rivers still adjusting. Used on real DEMs (summary).
- Slope-area plots compare slope against drainage area and give the m/n ratio (Harel 2016 fitted it across 59 areas, summary).
- Forward-modelling: Stock and Montgomery matched modelled paleo-profiles to observed ones to fit K.
- Cosmogenic dating (ages from nuclides built up in exposed rock) gives erosion rates to compare with model output (Heimsath, Jansen, summaries).
- Analytical solutions test the solver: TTLEM checked its numerics against one (abstract).
- Sandbox tanks give a steady-state check but cannot be scaled directly to nature ("Macroscale dynamics of experimental landscapes", summary).

## So what for the Patch

Terrain features and the rules they become. Order copies the model step.

| Feature | Cause in the models | Generation rule |
|---|---|---|
| Parallel ridges, tilted slabs | Uplift pattern plus dipping layers (Ward 2019) | 1. Uplift map from noise, aligned to the squeeze bearing |
| Steep scarp on a hard cap, gentle dip slope | Hard layer high-K contrast, retreat as the base wears | 2. Per-cell K from layered rock; ratio is an author parameter |
| Branching valleys, ridge spacing | Area-and-slope cutting | 3. Loop: route flow, accumulate area, cut by `K A^m S^n`, smooth, raise, repeat |
| Rubble aprons | Hillslope diffusion and slope cap | 4. Smoothing with D and a slope cap each step, then a final thermal pass |
| Fine gullies | Not in these models | 5. Erosion filter from the m02 doc, after the loop |

Recommended tuning: run an offline Landlab prototype (MIT) against the DEM to find K, U and D ranges, then ship only our own C++ loop.

## Open questions (none guessed)

- Sandstone K, and the Grampians hard-to-soft ratio: not found. Needs a primary source or DEM calibration (M05).
- How many steps and what grid size fit a launch? Needs a timing test.
- Is skipping flexure acceptable? Author to confirm; reasoning is mine.
- Is deposition (sediment filling valleys) needed? Not mapped here.
- CHILD and TTLEM code licences: not checked.

## Sources and licences

| Source | Read | Licence |
|---|---|---|
| [Landlab README](https://github.com/landlab/landlab) | Licence line only | MIT |
| [Landlab lithology tutorial](https://landlab.readthedocs.io/en/latest/tutorials/lithology/lithology_and_litholayers.html) | Full (via summary fetch) | Landlab docs, MIT repo |
| [Landlab FastscapeEroder docs](https://landlab.readthedocs.io/en/latest/generated/api/landlab.components.stream_power.fastscape_stream_power.html) | Full | MIT repo |
| [Theodoratos et al. 2018, ESurf 6:779](https://esurf.copernicus.org/articles/6/779/2018/) | Partial, chars 0 to 100000 of 145760 | Open access, ESurf (licence not stated in the fetch; CC BY expected, `unverified`) |
| [Campforts et al. 2017, TTLEM](https://esurf.copernicus.org/articles/5/47/2017/) | Abstract only (PDF over size limit) | CC BY 3.0 (stated on page) |
| [Braun and Willett 2013](https://www.sciencedirect.com/science/article/abs/pii/S0169555X12004618) | Abstract via search; page 403 | Publisher copyright; idea only |
| [Stock and Montgomery 1999](https://agupubs.onlinelibrary.wiley.com/doi/10.1029/98JB02139) | Abstract via search; page 403 | Publisher copyright; facts only |
| [Harel et al. 2016](https://www.sciencedirect.com/science/article/abs/pii/S0169555X16303907) | Search summary only | Publisher copyright |
| [Ward 2019, Lithosphere](https://pubs.geoscienceworld.org/gsw/lithosphere/article/11/5/697/572976/) and [Forte et al. 2016](https://repository.lsu.edu/geo_pubs/1266/) | Search summary only | Not checked |
| [Perron and Royden 2013](https://onlinelibrary.wiley.com/doi/abs/10.1002/esp.3302) | Search summary only | Publisher copyright |
| Roering et al. 1999; Hasbargen and Paola 2000; Graveleau et al. 2012; Heimsath (SE Australia); [Jansen 2006](https://eprints.gla.ac.uk/3399/1/Jansen_2006_preprint.pdf); CHILD (Tucker et al. 2001) | Search summaries only. Jansen PDF fetch returned binary, unread | Not checked |

Not verified: every number marked "summary" comes from a search-engine summary, not the paper text. Whipple and Tucker 1999 could not be fetched. Check numbers against the papers before a rule cites them.
