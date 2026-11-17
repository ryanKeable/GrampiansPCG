# M02: Research phase

Learning how the Grampians formed and what data and tools can rebuild them. Eleven research and install cards are done; no landscape yet. Wording approved by the author, 2026-11-17.

### What was found

- **How the Grampians formed.** Geology, topography, plant communities (EVCs) and rock looks were researched and written up, each with sources.
- **The Patch window.** The author chose window A, the Mount William ridge, after measuring a 10 m height map (DEM) of the Grampians. The measuring script and output were not saved.
- **Data and licences.** Open data was found for heights (Vicmap 10 m) and plant communities (DataVic EVC). Geoscience Australia's 5 m DEM has no Grampians coverage. How that was tested was not recorded.
- **Plants.** Each EVC now has big, medium and small species tiers. The author accepted the source's non-commercial-only licence because this is a personal research project.
- **Photos.** 83 reference photos are filed in `Resources/References/`. The author skimmed the first 48 and signed off the card.
- **Engine limits.** The Unreal 5.8 PCG and Mesh Terrain research found that the app cannot build terrain at launch in a Shipping build.

### Decisions

- **Terrain is simulated, then calibrated.** M03 simulates tectonics, tilting and erosion offline, tunes it against the real height map, then ships the baked result. Rules read straight from the height map were set aside.
- **Launch-time generation is Nice tier.** The app ships a few baked recipes first.
- **A landscape is a recipe.** A Seed plus author-set dials such as erosion amount and rock hardness.
- **Tools installed.** A Python environment (rasterio, geopandas, Landlab) and QGIS, checked by the author seeing a hillshade of the clip.

### What went well and badly

- Went well: the research covers what M03 needs, and decisions are written down.
- Went badly: no card has a recorded independent review, and several measured results exist only as a sentence. Documents lagged behind decisions, so some still said the window was undecided until the fact-check caught them.

### Still open

- `reference-gaps` stays `ready-to-test`; its own card says it does not block M02.
- Four stale lines in `Plan.md` and the M04 card were fixed at close.
