# Creek beds: where they start and how they grow downhill (2026-12-15)

Question (M05 element dials, Q4): where does a creek bed start, and how does its depth change downhill? Visible feature: the V-bottomed creek line a walker follows down a gully onto the floor.

Sources read through web search summaries only (no paper opened); facts only, publisher copyright.

## Found
- **Standard DEM method:** fill sinks, D8 flow direction (each cell drains to its steepest of 8 neighbours), flow accumulation (how many cells drain through each cell), then a stream starts where accumulation reaches a threshold and is traced downstream (O'Callaghan and Mark 1984; GRASS `r.stream.extract`; Tarboton). A single threshold gives one even drainage density everywhere; density-based work argues it should vary by region.
- **Where channels begin in the field:** Montgomery and Dietrich 1988 ("Where do channels begin?", Nature): the draining area above a channel head shrinks as the valley gets steeper (slopes 5-45 deg, Oregon and California), with wide scatter. Channel head (1989): the upslope limit of flow concentrated between steepened banks. Channel heads act at metre scale, so a 30 m DEM places them with error (our 10 m grid too, by the same reasoning: assumption).
- **Size downstream:** Leopold and Maddock 1953 (USGS PP 252): width, depth and velocity grow with discharge downstream; averages often cited width ~ Q^0.5, depth ~ Q^0.4, velocity ~ Q^0.1 (secondary sources; exponents vary between rivers).
- **Not found:** a source for the unchanneled hollow above the channel head (searched once); the discharge-to-drainage-area link (Klein 1981 named, not read). Using drainage area for discharge is an assumption.

## Valley floor width (Q7, 2026-12-15; search summaries only)
- Valley floor width grows with draining area as a power law, W = Kv A^c, c about 0.3 (Appalachian Plateau) and 0.3-0.4 (an Alpine study); Kv depends on the rock (ESurf preprint esurf-2022-2; a 2026 EGU preprint, egusphere-2026-3145, finds draining area the main control on width).
- Finding valley bottoms on a DEM: MRVBF (Gallant and Dowling 2003, flatness and lowness at several scales; GRASS `r.valley.bottom`); V-BET sets a maximum width by draining-area class.
- DEM methods miss floors narrower than about 2-3 cells (20-30 m on a 10 m DEM; USFS Valley Confinement Algorithm).
- So what: a valley dial can be Kv, the width at a given draining area: floors widen down the larger creeks. Using it to flatten the ground to the creek's level across that width is my reading, not a sourced method.

## Where spurs meet a widened floor (Q8, 2026-12-15; search summaries only)
- **Buried (fill):** around the Grampians, archived Victorian Resources Online land pages describe colluvial slopes in the Victoria Valley, alluvial plains whose alluvium came from colluvium and mountain deposits, and thick colluvial fans in the Fyans Creek valley (20-50 m in places). Elsewhere, valley fills form when rivers switch from cutting to filling (Scherler et al. 2016). Landlab has deposition components (`erosion_deposition`, `space`; checked in `Tools/.venv`).
- **Cut back (lateral erosion):** modelled by Hancock and Anderson 2002 (widening scales with stream power) and Langston and Tucker 2018 (2-D, Landlab's `lateral_erosion`, checked in `Tools/.venv`); wide bedrock valleys go with weak rock. No source found on fluvial truncated spurs.
- So what: for Grampians valleys the local evidence is fill (colluvial fans, alluvial plains), which points to buried spur toes; cut-back is a modelled process, mostly in weak rock. Whether the face area's floor is fill is `unverified` (the pages do not map it).

## So what for the Patch
- The standard answer to Q4 is "lower part only, deepening downhill": no V above a draining-area threshold, then a V whose depth grows with draining area. The repo already does the first steps: pit fill by priority flood in `Tools/c3patch/gully_dial.py`.
- No new code library needed: `Tools/.venv` already holds Landlab 2.11 and RichDEM 2.2 (checked by listing site-packages), both with flow routing and accumulation; `Tools/m03n/hydro.py` is earlier drainage code (not read this session; `_archive` rules do not cover it).
- The threshold cannot be measured at 10 m; it is a dial, set by eye or fitted to C3's own creek lines (project rule: a dial may be fitted to C3, noted in the card).

## Sources
- [Montgomery and Dietrich 1988, Nature 336:232](https://www.nature.com/articles/336232a0.pdf)
- [Leopold and Maddock 1953, USGS PP 252](https://pubs.usgs.gov/publication/pp252)
- [GRASS r.stream.extract manual](https://manpages.debian.org/unstable/grass-doc/r.stream.extract.1grass.en.html)
- [Tarboton, ESRI paper](https://hydrology.usu.edu/dtarb/ESRI_paper_6_03.pdf)
- [Ghandehari and Buttenfield, density-based stream extraction](https://www.colorado.edu/program/hydrosciences/2018/08/13/density-based-stream-network-extraction-digital-elevation-models)
- [ESurf preprint esurf-2022-2](https://esurf.copernicus.org/preprints/esurf-2022-2/esurf-2022-2-ATC1.pdf); [EGU preprint 2026-3145](https://egusphere.copernicus.org/preprints/2026/egusphere-2026-3145/egusphere-2026-3145.pdf); [GRASS r.valley.bottom (MRVBF)](https://grass.osgeo.org/grass84/manuals/addons/r.valley.bottom.html); [USFS VCA addendum](https://www.fs.usda.gov/rm/boise/AWAE/projects/valley_confinement/downloads/RMRS-GTR-321_AddendumForUsingNHDPlusV2.pdf)
- [VRO archive, Grampians colluvial](https://soilhealth.ccmaknowledgebase.vic.gov.au/vro_archive/glenregn_clean/pages/glenelg_lra_lud_grampians_colluvial.html); [VRO archive, Grampians alluvial](https://soilhealth.ccmaknowledgebase.vic.gov.au/vro_archive/glenregn_clean/pages/glenelg_lra_lud_grampians_alluvial.html); [VRO archive, Grampians outwash](https://soilhealth.ccmaknowledgebase.vic.gov.au/vro_archive/wimregn_clean/pages/soil_landform_grampians_outwash.html); [Langston and Tucker 2018](https://esurf.copernicus.org/articles/6/1/2018/); [Scherler et al. 2016](https://lamb.caltech.edu/documents/19659/Scherler_etal_GSAB_2016.pdf)
