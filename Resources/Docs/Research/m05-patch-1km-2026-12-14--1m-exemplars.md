# 1 m ground elsewhere: reference and technique for detail past 10 m (2026-12-15)

Card: `Kanban/backlog-research-1m-exemplars-2026-12-15.md`. Starting note: `m05-patch-1km-2026-12-14--fidelity-past-10m.md`. Visible feature: ground that reads as rock and soil at walking height (creek beds, gully walls, ledges, cliff bands) instead of 10 m facets.

## Why this note exists
- The author: "we cannot access finer detail so we are stuck with 10m as a base ... OR prove me wrong on that point and devise other ways to improve the fidelity".
- The starting note settled the first half: no open 1 m tile over the face area. This note looks at the other route the author asked for: "We can research B for techniques and references to plan and shape against" (B: borrow from open 1 m ground elsewhere, M05 map Q6).
- Rock placement, ground material and their shape stay out (the author: "should be derived in engine via mesh terrain and PCG (future milestone)"). Only noted where a reference would help that milestone later.

## How the terrain type was checked
- Each place was checked with Geoscience Australia's 1:1 million surface geology service (identify at a point, CC BY 4.0) or, outside Australia, the Macrostrat map API (CC BY 4.0). As a control, the face area (142.487 E, 37.254 S) returns "Grampians Group, sedimentary siliciclastic" in GA and "Grampians Group" in Macrostrat, matching the geology note.
- A 1:1 million map names the rock unit, not the landform. Landform words (cliff, escarpment, monocline) come from the page cited in each row.

## Candidates: open 1 m (or finer) ground
| Place | Terrain type (source) | Resolution | Licence as written | Use |
|---|---|---|---|---|
| Ararat, Vic (`ararat_2019sep12`, 142.86-143.01 E, 37.23-37.32 S, 102 km²) | Not sandstone range. GA: Warrak/Beaufort/Pyrenees Formations at the town, Deenicull Schist to the west, regolith (Shepparton Formation, colluvium) to the north and north-east | 1 m, vertical accuracy 0.1 m (footprint record) | "Open" (Vicmap footprint field); licence text not read | Poor fit. At most a check of how 1 m Victorian hill and plain ground looks; relief inside the tile unchecked |
| Horsham, Vic (`horsham_2019sep11`, 108 km²) | Not sandstone range. GA: Parilla Sand (regolith) | 1 m | "Open" (footprint field) | No fit: plain |
| Blue Mountains, NSW (Katoomba, Grose Valley) | Sandstone. GA: Narrabeen Group at Katoomba, Illawarra Coal Measures on the Grose Valley floor. NASA Earth Observatory: the Narrabeen Group is "very hard sandstone" that forms "the sheer cliffs that surround Grose Valley", "300-meter" cliffs; softer shales above and below mostly eroded away | 1 m or 2 m from LiDAR (NSW DEM dataset page); whether a 1 m tile covers Katoomba is `unverified` (seen only in a search summary of a NSW spec sheet; ELVIS index not reachable) | "Creative Commons Attribution" on data.nsw.gov.au, version not stated; the starting note's "CC BY 3.0 AU" has no named source there; where it came from is `unverified` | Best Australian match for the rock: reference picture and measured statistics of cliff bands, ledges and gully walls in hard sandstone. Difference: a dissected plateau, not a tilted cuesta (the tilt claim is `unverified` either way) |
| NSW state forests 2022-23 LiDAR (27 forests in Eden, Batemans Bay, Bulahdelah, Wauchope, Coffs Harbour, Styx River, Casino regions) | `unverified`: not checked against GA; none of these is named as sandstone range on the page | 1 m DEM | "Creative Commons Attribution" (data.nsw.gov.au) | Not a candidate until a forest on sandstone range is found |
| Capitol Reef, Utah, USA (Waterpocket Fold) | Sandstone in tilted layers. NPS: "nearly 100-mile long warp", a monocline that tilts the layers down to the east; "Hard sandstone layers, like the red Wingate and the white Navajo Sandstones, form cliffs"; "Softer mudstone layers ... form slopes and low hills". Macrostrat at 111.15 W, 38.25 N: Carmel, Entrada, Curtis, Summerville, Bluff (lith: sandstone) | 1 m (USGS 3DEP; the TNM API returns 1 m tiles for that point, project `UT_StatewideSouth_2020`) | The National Map FAQ: "free and in the public domain"; credit asked: "Data available from U.S. Geological Survey, National Geospatial Program". The FAQ does not name 3DEP | Closest match to the Grampians' process ("tilted hard and soft layers, then differential erosion", `m02-research-phase-2026-11-11--grampians-geology.md:13`): exemplar for amplification and measured statistics (scarp slope, dip-slope roughness, gully spacing). Difference: climate and cover; dry ground is `unverified` as a sourced claim |
| Stanage Edge, Peak District, England | Sandstone escarpment. Geological Society: the cliffs are "coarse grained sandstone ... called millstone grit"; the rock was domed, the top eroded, and the grit at the margin stands as an escarpment. Macrostrat: Millstone Grit Group (mudstone, siltstone and sandstone) under peat | 1 m (Environment Agency LIDAR Composite DTM) | DTM 2020 record: "Open Government Licence", attribution "© Environment Agency copyright and/or database right 2021. All rights reserved." The 2022 DTM record on the CKAN mirror reads "No Licence Provided"; the 2022 DSM page reads "Open Government Licence". OGL terms not read (page refused) | Reference picture and statistics for a single sandstone edge over softer ground: cliff height and ledge spacing. Small: one edge, not a range |


- Licensed Dunkeld 2016 was option C, not picked (the author chose B, open ground elsewhere: M05 map, Q6); its row is for comparison only.

| Place | Terrain type (source) | Resolution | Licence as written | Use |
|---|---|---|---|---|
| Dunkeld, Vic (`dunkeld_2016mar15`, 142.304-142.372 E, 37.589-37.684 S, bounds from the starting note's footprint query) | Partly Grampians range. GA 1:1 million, eight points sampled 2026-12-15: Grampians Group (sedimentary siliciclastic) at 142.36 E 37.60 S and 142.35 E 37.62 S; alluvium and colluvium on the north-west edge; Newer Volcanic Group (basalt plain) across the south half. Which peaks the tile reaches is `unverified` | 1 m (footprint record) | "Licensed" (footprint field, per the starting note); cost and terms not read | Would be the only exemplar of real Grampians range ground; not pursued (option C) |
- Not searched: Queensland and Tasmanian sandstone ranges, and European open LiDAR other than England (for example Saxon Switzerland). Each could hold a fit; nothing is claimed about them.

## Techniques: from a 1 m exemplar to detail on a 10 m base
| Technique | Input | Gives | Code and licence | Fit for sandstone ground |
|---|---|---|---|---|
| Example-based amplification (Guérin, Digne, Galin, Peytavie 2016, "Sparse representation of terrains for procedural modeling", CGF 35(2); paper opened) | One high-resolution exemplar and the low-resolution terrain. Paper: "the exemplar E and the terrain T should be consistent, i.e. the data should represent similar terrains". Their table shows 32 x 32 amplified to 8192 x 8192 | A high-resolution terrain that keeps the coarse shape and borrows landforms from the exemplar; the paper reports building large terrains "at a very high resolution (one meter) in a few seconds" | `eric-guerin/terrain-amplification`, MATLAB. `LICENSE.txt` read: MIT, "Copyright (c) 2017 Eric Guérin". Needs the ompbox and ksvdbox toolboxes (their licences not read) and MATLAB (paid; Octave not checked) | Fits only with a sandstone exemplar (Capitol Reef or Blue Mountains, above). Paper's limits: "cannot guarantee that the generated terrains will be geomorphologically consistent"; "cannot handle terrains with cliffs or overhangs" |
| Learned 10 m to 1 m super-resolution, modified RCAN (Helmy, Mandanici, Vittuari, Bitelli, Remote Sensing 18(1) 20, published Dec 2025; page opened) | Pairs of 10 m and 1 m DEM; trained on 568 tiles of 1 km² of Italian LiDAR (flat plains, rolling hills, steep mountains) | 1 m DEM from a 10 m DEM; reported RMSE about 1.1 m | No code release stated. Paper: Creative Commons Attribution (CC BY). LiDAR "available upon request from the data provider" (MASE) | Weak without retraining on sandstone ground: "The model may also exhibit reduced reliability in terrain types absent from the training dataset" |
| D-SRGAN (Demiray, Sit, Demir 2020, arXiv 2004.04788; HTML version opened) | Low- and high-resolution DEM pairs; 50 ft to 3 ft DEMs over Wake and Guilford counties, North Carolina (732 km²) | Higher-resolution DEM; beats bicubic by about 10% in MSE; better on flat than steep ground | No code link or statement in the paper; GitHub search for "D-SRGAN DEM" (2026-12-15) found no repo. arXiv non-exclusive distribution licence (paper only) | Weak: trained on low-relief ground (terrain type of the counties `unverified`), and does worse on steep ground |
| StyleDEM (Perche, Peytavie, Benes, Galin, Guérin 2023, arXiv 2304.09626; PDF opened) | Trained networks per resolution: one on IGN RGE ALTI 5 m tiles of France, one on SRTM 30 m of Europe | Terrain synthesis and super-resolution with style mixing; finest model 5 m | No code link found on the arXiv page; GitHub search for "StyleDEM" (2026-12-15) found no repo; the paper's comparison table has a code column but the marks did not survive text extraction (`unverified`). Paper: CC BY 4.0 | Does not reach 1 m as published. Paper: "A specific encoder and generator need to be trained for every resolution". Fit to sandstone `unverified`: the note reports no sandstone-specific result from the paper |

- Not added: Argudo, Chica, Andujar 2018 (terrain super-resolution from DEM plus aerial photos, CGF): page refused (403); seen only in a search summary.
- No invented method: each row is the paper's own claim. Measured statistics (slope, gully spacing, relief per 100 m) are a reading of a DEM, not a technique; how to feed them to the dials is not covered by any source read here.

## So what for the Patch
- The author is right that there is no open 1 m Grampians range ground (starting note, Vicmap footprint query: the only 1 m tile touching the ranges is licensed Dunkeld). But open 1 m sandstone ground exists elsewhere: Capitol Reef (tilted hard and soft layers; public domain per The National Map FAQ, which does not name 3DEP: `unverified`), the Blue Mountains (hard sandstone cliffs; "Creative Commons Attribution", version `unverified`; 1 m coverage at Katoomba `unverified`) and Stanage Edge (one sandstone escarpment; OGL on the 2020 record, "No Licence Provided" on the 2022 one, OGL terms not read: `unverified`). The Victorian open tiles near the Grampians (Ararat, Horsham) are not sandstone range.
- The established technique that fits best is Guérin 2016 amplification: open MIT code, needs one consistent exemplar, which only a sandstone candidate gives. Its own limit is cliffs, which is the Patch's weak point at 10 m (two of the six 10 m issues on the M05 map grill log: "cliffs understated", "cliff band and tors below resolution"); that part stays with rock meshes (the future Mesh Terrain and PCG milestone).
- Learned super-resolution needs training on sandstone 1 m ground; the published models are trained on other ground and say so.
- For the future rock milestone: Stanage and the Blue Mountains are the reference pictures for cliff band height and ledges; Capitol Reef for how a tilted sandstone scarp meets the softer slope below.
- Ideas, listed not built: measure slope, gully spacing and relief per 100 m on one Capitol Reef or Blue Mountains 1 m tile and compare them with C3 at 10 m; trial Guérin's code on a 1 km piece of C3 with a Capitol Reef exemplar.

## What was opened, and what only seen in search summaries
- Opened: Guérin 2016 PDF (full text) and the repo's `LICENSE.txt`; RCAN 2025 article page (including its licence footer); D-SRGAN HTML (ar5iv) and arXiv page; StyleDEM PDF (full text) and arXiv page; Vicmap 1 m DEM footprints WFS (all 322 records); GA Surface Geology identify; Macrostrat map API; USGS TNM API; The National Map licensing FAQ; NPS Capitol Reef geology page; Geological Society Stanage Edge page; NASA Earth Observatory Blue Mountains page; data.nsw.gov.au NSW DEM dataset page and the 2022-23 state forests page; Environment Agency DSM 2022 page, DTM 2020 record and DTM 2022 CKAN mirror.
- Search summaries only: NSW 1 m location list naming Katoomba (the only basis for 1 m at Katoomba, hence `unverified`); Argudo 2018; D-SRGAN's journal version (SN Computer Science 2021).
- Run by this session: GA Surface Geology identify at eight points in the Dunkeld tile (2026-12-15).
- Refused or not reachable: UNESCO Blue Mountains page (403), Argudo 2018 on the Eurographics library (403), OGL v3 text (403), NSW spec PDFs (served HTML), ELVIS tile index (no public endpoint found).

## Unverified
- 1 m coverage at Katoomba or the Grose Valley.
- Which Grampians peaks the Dunkeld tile reaches.
- Terrain type of the NSW state forests.
- The OGL v3 terms and whether the 2022 EA DTM carries OGL (records disagree).
- Whether The National Map public-domain statement names 3DEP (it covers data downloaded from The National Map; 3DEP is not named).
- The NSW CC BY version (page says "Creative Commons Attribution" only), and where the starting note's "CC BY 3.0 AU" came from.
- StyleDEM's fit to sandstone ground.
- Relief inside the Ararat tile.
- Capitol Reef's dry climate and bare ground as a sourced claim; Blue Mountains bedding being flat rather than tilted.
- Licences of ompbox and ksvdbox; whether Guérin's code runs in Octave.
- StyleDEM code and model release.
- D-SRGAN's scale factor (my reading of the paper gave two figures) and the terrain type of its study counties.

## Sources
- [Vicmap Elevation 1 m DEM footprints (WFS)](https://opendata.maps.vic.gov.au/geoserver/wfs), layer `open-data-platform:vicmap_elevation_1m_dem_footprints`, queried 2026-12-15
- [Geoscience Australia Surface Geology service](https://services.ga.gov.au/gis/rest/services/GA_Surface_Geology/MapServer) (CC BY 4.0)
- [Macrostrat map API](https://macrostrat.org/api/v2/geologic_units/map) (CC BY 4.0)
- [NSW Foundation Spatial Data Framework DEM](https://data.nsw.gov.au/data/dataset/nsw-foundation-spatial-data-framework-elevation-and-depth-digital-elevation-model); [NSW 2022-23 state forests LiDAR](https://data.nsw.gov.au/data/dataset/92323017-3834-4055-85dc-e542cb074600); [ELVIS](https://elevation.fsdf.org.au/)
- [NASA Earth Observatory, The Blue Mountains, Australia](https://science.nasa.gov/earth/earth-observatory/the-blue-mountains-australia-51889)
- [USGS TNM Access API](https://tnmaccess.nationalmap.gov/api/v1/products); [The National Map licensing FAQ](https://www.usgs.gov/faqs/what-are-terms-uselicensing-map-services-and-data-national-map); [NPS Capitol Reef geology](https://www.nps.gov/care/learn/nature/geology.htm)
- [Geological Society, Stanage Edge](https://www.geolsoc.org.uk/science-and-policy/plate-tectonic-stories/stanage-edge/); [EA LIDAR Composite DTM 2020 record](https://ckan.publishing.service.gov.uk/api/2/rest/harvestobject/900e8c6d-e0b7-4bef-92d8-8fe8df333ad0/html); [EA LIDAR Composite DTM 1m (CKAN)](https://ckan.publishing.service.gov.uk/dataset/01b3ee39-da3f-47b6-83da-dc98e73a461f); [EA LIDAR Composite DSM 1m](https://environment.data.gov.uk/dataset/9ba4d5ac-d596-445a-9056-dae3ddec0178)
- [Guérin et al. 2016, paper](https://perso.liris.cnrs.fr/eguerin/download/eg2016.pdf); [code and LICENSE.txt](https://github.com/eric-guerin/terrain-amplification)
- [Helmy et al., modified RCAN, Remote Sensing 2025](https://www.mdpi.com/2072-4292/18/1/20); [D-SRGAN](https://arxiv.org/abs/2004.04788); [StyleDEM](https://arxiv.org/abs/2304.09626)
