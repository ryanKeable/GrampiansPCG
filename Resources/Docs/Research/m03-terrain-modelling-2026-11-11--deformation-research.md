# Base, forces and erosion: research for the three-stage model

> **Research for a frozen route (2026-12-11, clean-harness ticket 20).** This fed an M03 route that has since been frozen (see `Resources/Docs/Retro/m03-lessons.md`). It stays as research, not as a plan.

Card `m03-terrain-modelling-2026-11-11--deformation-research`. Written 2026-11-19. Reads the M02 geology doc (IDs [A]-[I]), `forces-to-fields` (IDs [G][T][S1]-[S4][R1][D1]), `terrain-rules` and `landscape-evolution-models`. Why this card exists: `Resources/Docs/Explainers/m03-research-to-model-drift.md`.

## Summary

- **What we found.** The Grampians story has three stages and the sources back all three: (1) river-laid flat layers, (2) a sideways squeeze that stacked slabs on thrust faults and then folded and tilted them west, (3) a very long erosion that left hard sandstone as ridges.
- **Stage 1 is citable.** Three layer packages, bottom to top: sandstone and conglomerate (Red Man Bluff Subgroup), red mudstone (Silverband Formation, about 750 m), quartz sandstone (Mount Difficult Subgroup). Minimum total thickness 3700 m [T][B].
- **Stage 2 is citable in kind, thin on numbers.** The thrusts run along the layers (low angle), repeat the layer sequence at three known levels, and came before the folds. Counts, slips, fold sizes and dips per block are `unmeasured` until GSV Report 107 or the Vicmap DEM is read.
- **The big finding on timing.** The squeeze (about 410-400 Ma) and today's uplift (about 12-6 Ma, a few hundred metres) are about 390 million years apart. Volcanic rock laid on the Grampians Group in the Early Devonian already sits on deformed **and eroded** layers [GSAv], so the old mountain belt was worn down early. The relief you see now is mostly **differential erosion of the deformed layers**, helped by late, modest uplift. So stage 2 should deform the layers, not raise a big mountain belt.
- **Question 2 (geometry).** Recommend a small home-made set of geometric operations (repeat the stack on a thrust, fold, tilt) with readable dials, run as an "undo the deformation, then look up the rock" lookup. Libraries (LoopStructural MIT, GemPy EUPL) are good offline cross-checks, too heavy to ship.
- **Question 3 (erosion).** Keep a stream-power run with a different erodibility per rock for stage 3. Epic's Mesh Terrain slope-erode brush and PCG erosion node exist in 5.8 but have no rock-hardness input that I could see, so use them only as a final detail pass. Example-based (trained) terrain is not recommended as the core.
- **Trace.** Every M02 and `forces-to-fields` stage maps to a rule or a proposed omission below (author to approve).
- Little here is measured: see the unverified list at the end.

```mermaid
flowchart LR
  B["STAGE 1 Base<br/>flat river-laid layers<br/>sandstone / mudstone / sandstone"] -->|"sideways squeeze from the east"| F["STAGE 2 Forces<br/>F1 thrusts stack slabs westward<br/>F2 folds<br/>F3 tilt down to the west<br/>F4 granite body"]
  F -->|"layers are now repeated, bent and tilted"| E["STAGE 3 Erosion<br/>rivers cut soft rock faster<br/>modest late uplift<br/>scree and apron"]
  E -->|"hard sandstone left standing"| P["Patch: north-south ridges,<br/>steep east face, gentle west slope"]
```

Simplified: three boxes stand for hundreds of millions of years; the time between stages 2 and 3 is not drawn to scale (see Q1 timing). Granite is shown inside stage 2 because it came just after the squeeze [forces-to-fields].

---

## Q1. What the Grampians sources say

Terms (one clause each): a **thrust fault** is a low-angle crack where one slab rides over another; a **fold** is a layer bent into a wave; a **dip** is the angle a layer tilts down from flat; a **strike** is the compass direction the tilted layer runs along (the ridge line); a **decollement** is the flat fault a whole stack of layers slides on.

| Topic | What the source says | Source and licence | Status |
|---|---|---|---|
| Layer order, bottom to top | Red Man Bluff Subgroup (quartzo-feldspathic to micaceous sandstone, conglomerate at the base), then Silverband Formation (thin red mudstone, 750 m), then Mount Difficult Subgroup (quartz sandstone). Conformable (no gap) | [T] Cameron 2013 thesis table adapted from Cayley and Taylor 1997. Licence not stated, `unverified`; facts only | cited, secondary |
| Thickness | Silverband 750 m; Serra Sandstone 350-500 m; Moora Moora 200-500 m; Wartook 250+ m; Major Mitchell 300-450 m; Kalymna Falls 450 m; Murray Hill 300 m; Watgania Gap 200 m; Gariwerd 300 m. Minimum total 3700 m | [T] table (text extraction scrambles the row alignment, so the unit-to-number pairing is `unverified`; the 3700 m total agrees with [B]) | cited, pairing `unverified` |
| How it was laid | Quartz-rich sand carried by rivers east into a basin; "fluvial to shallow-marine"; one study argues mostly non-marine | [T], citing Cayley and Taylor 1997 and Gouramanis et al. 2003 | cited; environment not settled (also see M02 conflicts) |
| Thrust style | Bedding-parallel thrusts (run along the layers) marked by crushed zones where porphyry dykes later intruded. Contraction NW-SE caused thin-skinned deformation (only the top skin of the crust, sliding on a flat fault); thickening by thrust stacking, then folding | [T] | cited, secondary |
| Thrust levels | The sequence is repeated at three levels: low in Red Man Bluff (Thermopylae Fault), high in Red Man Bluff (Salamis Fault), inside the Silverband (Leuctra Fault). "Most other numerous faults" belong to one of these | [T] | cited |
| Thrust direction and distance | Slabs moved west; one fault moved a block "30 km or more" west. Regional shortening E-W | [HFNC] club report of a lecture by R. Cayley (GSV), second-hand, licence not stated; E-W from [G] GSA Victoria page, licence not stated | `unverified` as a number |
| Thrust spacing on the map | Not given | none | `unmeasured` |
| Thrust dip | Bedding-parallel, so about the same as bed dip (low) | [T] (inference from "bedding parallel", mine) | `unverified` |
| Fold generations | Folds mostly after the thrusts, each generation overprinting the last: small reclined folds beside thrusts; the large Wartook Syncline; warp folds; drag folds | [T] | cited |
| Fold shape | Wartook Syncline: axis sinuous, NW to NE heading south, gentle south plunge, refolded by the south-plunging Asses Ears Anticline | [T] | cited |
| Fold wavelength, amplitude | Not given | none | `unmeasured` |
| Bed dip | West-dipping; back slopes "less than 45 degrees"; near-vertical hogbacks exist; one 60 degrees west reading | [T] (<45); 60 and hogbacks from M02-geo [H] video pointer and [S4] search summary | <45 cited; rest `unverified` |
| Timing of squeeze | Late Silurian onset of thrust-and-fold belt [G][GSAv]; Benambran 440-420 Ma, Bindian 418-410 Ma (mainly strike-slip), Tabberabberan 385-380 Ma [G]. Earlier project docs say about 410-400 Ma [D][V1] | [G] GSA Victoria, licence not stated | Late Silurian onset cited; exact ages disagree, see Conflicts |
| Early erosion | Early Devonian Rocklands Volcanics "deposited over the Grampians Group after it had been deformed and eroded" | [GSAv] GSA Victoria geology update (c) 2021 GSA Victoria, no licence stated | cited |
| Timing of present uplift | Region rose about 200 m (club report), 120 m at the Dundas Tableland to about 250 m maximum (search summaries), mostly Pliocene to Late Miocene, around 12-3 Ma | [HFNC]; [R1][S3] from earlier docs | `unverified` (snippets) |
| Where relief comes from | "Accepted that differential weathering is the process responsible" for ranges about 700 m above the surrounding tablelands; the Grampians were "a definite topographic feature" only by late Mesozoic to early Tertiary (Spencer-Jones 1965 as quoted) | [T] citing Cayley and Taylor 1997, Joyce et al. 2003, Spencer-Jones 1965 | cited, secondary |
| Decollement | The Marathon Fault is the proposed flat base under the Grampians Group; the Group is "allochthonous" (moved in from elsewhere) | [T] | cited |

**Thickness correction (orchestrator, 2026-11-19).** A layout-preserving re-extraction of [T] Table 3.1 resolves the pairing. Mount Difficult Subgroup: Wartook 250+ m, Moora Moora 200-500 m, Serra 350-500 m (total 800-1250+ m). Silverband 750 m. Red Man Bluff Subgroup: Major Mitchell 300-450, Kalymna Falls 450, Murray Hill 300, Watgania Gap 200, Gariwerd 300, Thermopylae Conglomerate 300 m (total 1850-2000 m). Range midpoints (1925 / 750 / 1025 m) sum to the stated 3700 m minimum, which cross-checks the pairing. Members (Daahl, Teddy Bear, Glen Hills, Wannon, Pohlner) sit inside their formations.

**Answer to the timing question (table above, rows "Early erosion", "Timing of present uplift", "Where relief comes from").** The ground raised about 400 Ma was worn down long before today: the Rocklands Volcanics sit on an already eroded surface [GSAv], and the club report says "a new mountain range had been created from older mountains, now gone" [HFNC]. Today's ridges stand because hard quartz sandstone resists weathering and soft mudstone does not [T]. Late uplift of a few hundred metres lets rivers cut again. So the relief is **differential erosion of deformed layers after late uplift**. This agrees with the drift note's worry that "raise the ground" was wrong. Caveat: the 12-3 Ma numbers are search-summary level.

**Conflicts to carry.**
- Squeeze direction: E-W [G] against NW-SE [T]. Keep as the existing bearing range.
- Timing of folding: Late Silurian [G][GSAv] against 410-400 Ma [D][V1] against Bindian (mainly strike-slip) [G]. The model only needs the **order** (deposit, thrust, fold, erode), not the exact age.
- Environment: river or tidal. Does not change geometry.
- GSV Report 107 (Cayley and Taylor 1997), the primary source, is **not read** (sold by Earth Resources Victoria; licence not stated; web page would not load). All thrust and fold facts above are second-hand from [T] and [HFNC].

**So what for the Patch.** Stage 1 becomes a flat stack of three packages with the thicknesses above (hard-soft-hard). Stage 2 repeats and bends that stack; no large "raise the belt" step. Stage 3 does the shaping. Every Stage 2 number is a placeholder until GSV Report 107 or the DEM supplies it.

---

## Q2. Geometric fold-and-thrust methods

The author wants geometry with readable dials, not a physics simulation. Terms: **kink-band folding** bends layers at sharp hinges and keeps layer thickness the same; **fault-bend folding** is the layers bending as they ride over a bend in a thrust (Suppe 1983); **trishear** is a fault-tip model with a triangular zone of distributed shear that gives smooth curved folds (Erslev 1991); **implicit modelling** means the rock layer is a function of position, so the program answers "which rock is at this point?" without drawing surfaces.

| Option | Idea | Dials the author sees | Fit for a fast seeded generator | Source and licence | Status |
|---|---|---|---|---|---|
| A. Fault-bend / kink-band | Layers bend at fixed angles where a thrust steps over a ramp; closed-form geometry | ramp angle, slip, number of thrusts, level of each | Fast, no iteration, dials readable. Naturally 2D (a cross-section), extruded along strike. Matches "slabs stacked westward" | Suppe 1983, *American Journal of Science* 283(7):684-721, doi 10.2475/ajs.283.7.684 (publisher copyright, idea only). Programs: Allmendinger FaultFold, desktop, no licence stated | citation checked by search; not read |
| B. Trishear | Smooth fold ahead of a thrust tip, solved in small steps | ramp angle, trishear angle, propagation-to-slip ratio, slip | Smoother folds but needs stepping; more dials with no Grampians value | Erslev 1991, *Geology* 19(6):617-620 (publisher copyright, idea only) | not read |
| C. Implicit modelling libraries | Rock is a scalar field over space; faults add displacement; folds use a fold coordinate frame | fault displacement, fold frame axes, interpolation settings | Python, built to fit measured data points, not to be driven by dials; heavy for launch use. Good offline cross-check | LoopStructural: MIT (GitHub page checked); GemPy: EUPL-1.2 (GitHub page checked, legacy version LGPL) | licences checked |
| D. Home-made inverse lookup (recommended) | For each point in the 3D stack, undo tilt, undo folds, undo each thrust slip, and read the stratigraphic height; look up the rock. The thrust "repeat" is just an offset in layer height | bearing, intensity, thrust count/levels/slip, fold amplitude/wavelength/trend/plunge, west dip and block spread | Cheap, deterministic, same code in Python sim and C++; every dial maps to a cited feature | Own design (Option A's geometry is the model; no code copied) | design is mine, `unverified` as to matching the real shapes |

**Recommendation Q2: Option D**, using fault-bend/kink geometry (Option A) for thrust-over-ramp shapes and a plain wave for folds. Use LoopStructural offline only if a shape needs a second opinion. Trishear is a later add if folds look too angular. This keeps the thrusts a real step (the research named three at known levels [T]) and keeps folding default off until numbers exist, as in terrain-rules S2.

Proposed Stage 2 dials (all new dials need the author's pick; defaults are not invented):

| Dial | Meaning | Default and source |
|---|---|---|
| Squeeze bearing (existing) | direction the slabs move, ridges run at right angles | range E-W to NW-SE [G][T] |
| Thrust count and level | how many repeats, at which layer boundary | 3 known levels [T]; how many fall in the Patch `unmeasured` |
| Thrust slip | distance a slab rides over the next | `unmeasured`; 30 km+ for one fault is club-report level, bigger than the Patch |
| Fold amplitude, wavelength, axis trend, plunge | size and heading of the wave | `unmeasured`; Wartook Syncline gentle south plunge [T]; folds follow thrusts [T] |
| West dip and per-block spread | tilt down to the west; share of near-vertical blocks | under 45 degrees [T]; others `unmeasured` |
| Squeeze intensity (existing) | proposed: scales slip and dip together | `unmeasured` |

**So what for the Patch.** Stage 2 becomes a few cheap geometric operations on the flat stack, in the order thrust, fold, tilt, so repeated ridge sets, west dip and (if switched on) a Wartook-style fold come from stated dials.

---

## Q3. Fast erosion and example-based options (stage 3)

Speed is `unmeasured` for every option here (no timing test yet; terrain-rules lists it as open).

| Option | What it does | Rock layers? | Runs where | Source and licence | Status |
|---|---|---|---|---|---|
| A. Own stream-power loop with per-rock K (current plan) | Rivers cut at a rate that depends on water arriving and slope; soft rock wears faster | Yes, per-cell K from the stack | Offline sim, baked | Landlab MIT (README); equation from papers | in plan; K values placeholders |
| B. Implicit fast solver (Fastscape idea) | Same equation solved in big stable steps | Same as A | Offline | Fastscapelib is GPL-3.0 (GitHub page checked): do not link; reimplement the idea | licence checked |
| C. Uplift-driven terrain papers (Cordonnier 2016, Schott 2023) | Terrain is the answer of stream-power erosion to an uplift map; Schott can also recover uplift from a DEM | Cordonnier 2018 "Sculpting Mountains" uses subsurface layers [title and abstract-level summary only] | Offline | CGF 35(2):165-175 doi 10.1111/cgf.12820; ACM TOG 42(5) art. 162; code licences not checked | idea only, `unverified` details |
| D. Particle or GPU hydraulic erosion | Simulated raindrops carry soil downhill | Generally no | Fast, GPU | Mei et al. (GPU paper title seen in search), not read | `unverified` |
| E. UE 5.8 Mesh Terrain "Slope Erode" sculpt brush | Local smoothing and sloping by iterations; properties: Strength, Iterations, SlopeThreshold, ErodeStrength, SmoothingBlend | No rock input in the properties I read | Editor tool; Mesh Terrain only reads baked sections at runtime [m02 pcg-meshterrain-engine] | `Engine/Plugins/Experimental/MeshPartition/.../Sculpting/HeightBrushes.h` lines 61-97 and 281-292 read in the 5.8 install; Epic EULA | verified in header |
| F. UE 5.8 PCG `Transform_MeshTerrain_Erosion` and `MeshTerrain_Erosion` examples | PCG node and examples that erode Mesh Terrain points | Unknown | Editor PCG | Exist as .uasset files in `PCGPrimitives_MeshPartitionInterop/Content`; contents are binary and not read | exists; behaviour `unverified` |
| G. Landmass erosion brush | Blueprint brush for Landscape | Not for Mesh Terrain (class derives from `ALandscapeBlueprintBrushBase`) | Landscape only | `Landmass/Source/Editor/Public/LandmassErosionBrushBase.h` | verified in header |
| H. Example-based (cGAN, Guérin 2017) | A neural network trained on real DEMs turns sketches into terrain | No | Offline training; pre-trained net at run | ACM TOG 36(6) art. 228; a third-party implementation exists on GitHub; licences not checked | `unverified` |

**Recommendation Q3: Option A for stage 3**, because it is the only one that knows hard from soft rock and so can show stage 2's geometry in the result. Use E or F only as a final detail pass after the sim (terrain-rules step "fine gullies"), and only after reading F's graph in the editor (not done here). Do not use H as the core: it learns from images, so no rule traces to a source, which breaks the project's cite-every-rule law; it could later add fine surface detail. Check with the DEM (Vicmap 10 m, CC BY 4.0) when M05 arrives.

**So what for the Patch.** Stage 3 stays the existing loop (route rain, cut rivers by rock, creep, small uplift) fed by stage 2's rock stack. The Mesh Terrain brush is a polish tool, not the engine.

---

## Trace table

Proposed rules: **B1** flat layer stack, **B2** start surface; **F1** thrust stack, **F2** folds, **F3** west tilt, **F4** granite body, **F5** notch gaps along thrusts; **E1** river cutting by rock, **E2** creep, **E3** late modest uplift, **E4** slope cap, scree and apron. "OMIT" = proposed omission for the author to approve.

| Source item | Maps to | Note |
|---|---|---|
| M02 stage 1: ~500 Ma volcanic arc (Stavely) | OMIT | Lies beside the ranges, not in them; not in the Patch unless it holds the edge [M02] |
| M02 stage 2: 440-400 Ma basin fills | B1 | Flat layers, thicknesses from Q1 |
| M02 stage 3: squash and stack, fold, tilt | F1 + F2 + F3 | The stage the old model dropped |
| M02 stage 4: granite 410-380 Ma | F4 | One body, Seed edge (terrain-rules S3) |
| M02 stage 5: stripping, erosion 400-170 Ma | E1 + E2 | Loop time is a stand-in for the span |
| M02 stage 6: rifting from ~170 Ma | OMIT | Only sets regional base level; no landform at 4 km |
| M02 stage 7: ~10-5 Ma sea, headland | OMIT | No coast in the Patch |
| M02 stage 8: ~6 Ma uplift, rivers, wind | E3 + E1 (wind: OMIT) | Uplift modest and late (Q1) |
| Rock: quartz sandstone / feldspar-mica sandstone / mudstone / conglomerate | B1 (K per rock in E1) | Hardness ranking only; K placeholders |
| Rock: granite, dykes, sills | F4 (dykes and sills: OMIT) | Too thin for the grid (terrain-rules) |
| Rock: Stavely andesite, Newer Volcanics basalt | OMIT | Beside the ranges |
| Rock: loose sand and gravel | E4 | Apron up to ~5% [A] |
| M02 rule: tilting west, cuesta | F3 | Steep east face emerges from E1 |
| M02 rule: hard and soft layers | B1 + E1 | |
| M02 rule: fracturing, three dip-slope surfaces | OMIT from terrain | Surface look for the Rock Materials card, not height |
| M02 rule: tilt varies by fault block, hogbacks | F3 (per-block dip, hogback share) | Needs an open source; `unmeasured` |
| M02 rule: cliff rock fall, scree | E4 | |
| M02 rule: fault stacking, notches across ridges | F1 + F5 | F5 frequency `unmeasured` |
| M02 rule: granite lowlands and ledges | F4 | Ledge lines OMIT (too fine) |
| M02 rule: water erosion, headwaters | E1 | Rivers from ring inflow (terrain-rules L1) |
| M02 rule: outwash | E4 | |
| M02 rule: wind, dunes | OMIT | Plains only |
| M02 rule: old volcanoes and basalt | OMIT | |
| f2f force: west-directed thrust squeeze | F1 (bearing, intensity dials) | |
| f2f force: folding and doming by squeeze | F2 | Default off until numbers |
| f2f force: granite intrusion | F4 | |
| f2f force: uplift of the land | E3 | Reframed: late and small |
| f2f force: differential erosion | E1 | |
| f2f force: outwash and scree | E4 | |
| f2f field: squeeze azimuth, slip direction | F1 dial (bearing) | |
| f2f field: strike, dip angle, dip direction | F3 | |
| f2f field: fold axis trend and plunge | F2 | |
| f2f field: rock hardness | B1 + E1 | |
| f2f field: granite footprint | F4 | |
| f2f field: uplift amount, erosion rate | E3, E1 | |
| f2f field: scree and outwash zone | E4 | |
| f2f creative layer: dome bump (laccolith) | Keep default off (F4 extra) | "Not seen in the Grampians" |
| f2f: eruption and magma pressure | OMIT | Nothing erupted in the ranges |
| f2f rock moves: cliff blocks down, sand away from range | E4, E1 | |
| f2f rock moves: plains sand east by wind | OMIT | |
| f2f/terrain-rules skipped: flexure, deposition, lakes | OMIT (author confirm) | |
| New, no source row: thrust-stacking repeat | F1 | The step that was missing from terrain-rules |

## Open questions for the author

1. Approve reframing "raise the ground" as a **modest late uplift only** (E3), with no big belt-raising step?
2. Approve the OMIT rows above?
3. Is a 2D geometry extruded along strike (with fold plunge and per-block dip varying) acceptable for stage 2?
4. Default squeeze direction, E-W or NW-SE? (Sources disagree.)
5. Should GSV Report 107 be obtained (not open; Earth Resources Victoria sale) or do you want the dials filled from the DEM in M05?
6. Which Patch window? It decides how many of the three thrusts appear.

## Not verified

- GSV Report 107 and Cayley and Taylor 1997 (primary) not read; all Grampians structure facts are from [T] (thesis summary) and [HFNC] (club report).
- Row-to-number pairing of the thickness table; Thermopylae Conglomerate thickness unreadable in the extracted text.
- Uplift ages and sizes (12-3 Ma; 120-250 m) are search-summary level.
- Suppe 1983, Erslev 1991, Cordonnier 2016/2018, Schott 2023, Guérin 2017: citations and titles confirmed by search results; abstracts partly seen; none read in full; licences for the papers and their code not checked.
- Allmendinger FaultFold: no licence stated on the page.
- `Transform_MeshTerrain_Erosion` internals (binary asset) and whether it uses rock data.
- Run time of any erosion option.
- Option D "matches real shapes" is my design reasoning.

## Sources

| ID | Source | Licence / status |
|---|---|---|
| T | Cameron 2013, "Landslide mapping and processes in the Grampians, Victoria", honours thesis, `cerdi.edu.au/resources/Landslide_Mapping_and_Processes_in_the_Grampians_Victoria_James_Cameron.pdf` (chapter 3 read in full via text extraction); summarises Cayley and Taylor 1997 | Not stated, `unverified`; facts only |
| GSAv | GSA Victoria, "VIC Geology update" `gsavic.org/vic-geology-update.html` (fetched) and "VIC Geology" `gsavic.org/vic-geology.html` [G] | (c) 2021 GSA Victoria, no licence stated |
| HFNC | Hamilton Field Naturalists Club, report of Cayley excursion 17 Nov 2018 (PDF text extracted) | Not stated; second-hand |
| LoopStructural | `github.com/Loop3D/LoopStructural` | MIT (page checked) |
| GemPy | `github.com/gempy-project/gempy` | EUPL-1.2 (page checked) |
| Fastscapelib | `github.com/fastscape-lem/fastscapelib` | GPL-3.0 (page checked) |
| FaultFold | `rickallmendinger.net/faultfold` | "(c) Richard W. Allmendinger"; no licence stated |
| UE 5.8 headers | `HeightBrushes.h`, `LandmassErosionBrushBase.h`, `MeshTerrainMode.uplugin` | Epic EULA; read locally |
| Papers | Suppe 1983; Erslev 1991; Cordonnier et al. 2016 and 2018; Schott et al. 2023; Guérin et al. 2017 | Publisher copyright; citations from search results |

Extra notes: `Resources/References/deformation/sources.md`.
