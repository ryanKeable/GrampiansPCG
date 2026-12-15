# Dependencies research

Card: `m02-research-phase-2026-11-11--dependencies-research`. Written 2026-11-13. Recommendation only: nothing was installed. Card 8 installs after the author's grill.

## Summary

- We need very little new software. The only real new thing is a small **offline toolchain** (runs on the dev PC, never ships): Python plus rasterio, numpy and geopandas. It turns the Vicmap height map and the EVC plant map into rule numbers.
- All of it is free and open source (MIT, BSD or PSF licences). None of it goes in the game.
- QGIS (a free map viewer) is optional and handy for looking at data. Its licence is GPL-2, which is fine because we only use it, we never ship or link it.
- For Unreal there is **nothing new to install**. The 12 plugins already on are enough. The deferred plugins (water, Niagara, FastGeo, Instanced Actors, Nanite Assemblies) stay deferred.
- Terrain code: copy no GPL code. fastscapelib (GPL-3) is out. We reimplement stream power ourselves, using the MIT code of Schott (a 2023 paper) as a guide.
- Free models: Poly Haven (CC0) for trees and rocks. Megascans is left out until Epic's licence is read.
- Biome Core is **not recommended**. It is already switched on in the project, so the author must decide whether to switch it off.
- Big catch: Mesh Terrain may not be creatable in a Shipping build. If so we switch to Option A (terrain built in our own C++). Then four Mesh Partition plugins become dead weight and our terrain code replaces them. No new dependency is needed either way.
- Several things are `unverified`: whether rasterio installs on Python 3.14, and what the Unreal licence says about plugins.
- The author has 8 questions to answer before card 8 (bottom of this doc).

## What feeds what

```mermaid
flowchart LR
    DEM["Vicmap 10 m DEM<br/>(CC BY, data)"] -->|read by| PY["Python: rasterio, numpy, geopandas<br/>AUTHORING ONLY"]
    EVC["EVC map<br/>(CC BY, data)"] -->|read by| PY
    QG["QGIS<br/>AUTHORING ONLY, optional"] -.->|look at maps| PY
    PY -->|rule numbers table| RN["Rule numbers<br/>SHIPS"]
    RN -->|M03, M05 terrain rules| TG["Terrain code: our own C++<br/>SHIPS"]
    RN -->|M06 scatter rules| SG["PCG scatter graph<br/>SHIPS"]
    NS["MIT reference code: Schott, FastNoiseLite<br/>idea only, not linked"] -.->|guides| TG
    PH["Poly Haven models, CC0<br/>SHIPS as assets"] -->|M06 meshes| SG
    TG --> P["Patch"]
    SG --> P
    CR["Credits screen<br/>SHIPS"] -->|M09 attribution| P
```

Solid arrows ship or feed what ships. Dotted arrows are optional or idea-only. Simplified: no Unreal plugin appears because none is new.

## What each doc flagged, and the verdict

| Doc | Flagged | Verdict |
|---|---|---|
| Geology | Vicmap DEM to measure the real dip angle; GSV Report 107 (not read); source licences mostly unstated | DEM accepted. Report 107 deferred. Facts only from unlicensed PDFs |
| Topography | Vicmap DEM, DataVic EVC, SRTM first look, EVC benchmark PDF (non-commercial), VRO pages (CC BY 4.0 AU), Wikipedia (CC BY-SA) | DEM and EVC accepted. SRTM rejected as a rule source (rough 30 m). Benchmark PDF: read for facts, never copy or ship |
| Data sources | Vicmap DEM, EVC, Seamless Geology, GA 5 m DEM, ELVIS LiDAR, OSM | See table 2 |
| Terrain techniques | FastNoiseLite, Lague, McDonald, dandrino, Schott, fastscapelib, Landlab, terrainHydrology, runevision filter | See table 2 |
| PCG Mesh Terrain engine | Mesh Partition plugins, PCGToolset, PythonInterop, GeometryScript interop, a possible editor C++ toolset | See table 2 and "If Option A" |
| PCG biome techniques | Biome Core, Poly Haven, Megascans, Nanite Foliage and Assemblies | See table 2 |

## Table 1: recommended (accepted)

All rows pass the brief's rule: free or open source, nothing editor-only ships. Licences were read on the owner's page unless noted.

| Dependency | Purpose | Licence | Free / open | Editor-only or ships | Install method | Milestone | Install check |
|---|---|---|---|---|---|---|---|
| Python (already on PC: 3.14.0, checked) | Runs the offline scripts | PSF License v2 ([docs.python.org](https://docs.python.org/3/license.html)) | Open source | Offline, not shipped | Already installed | M03 | `python --version` prints 3.x |
| rasterio | Reads GeoTIFF height maps, gives slope and height stats | BSD-style, Mapbox (LICENSE.txt on [GitHub](https://github.com/rasterio/rasterio)) | Open source | Offline, not shipped | `pip install rasterio` into a venv (a private Python folder). Wheel for 3.14: `unverified` | M03, M05 | `python -I -c "import rasterio; print(rasterio.__version__, rasterio.__gdal_version__)"` prints two versions, no error |
| GDAL (comes bundled inside the rasterio wheel) | Underlying raster and vector reader | MIT-style ([LICENSE.TXT](https://github.com/OSGeo/gdal)) | Open source | Offline, not shipped | Via rasterio. Separate install only if needed | M03, M05 | Printed `__gdal_version__` above |
| numpy | Array maths for slope and band stats | BSD (3-clause by structure; heading not named on the page) | Open source | Offline | `pip install numpy` (rasterio pulls it) | M03, M05 | `python -I -c "import numpy; print(numpy.__version__)"` prints a version |
| geopandas | Reads the EVC shapefile or GDB, summarises by class | BSD 3-Clause ([GitHub](https://github.com/geopandas/geopandas)) | Open source | Offline | `pip install geopandas` | M05, M06 | `python -I -c "import geopandas; print(geopandas.__version__)"` prints a version |
| Vicmap Elevation 10 m DEM (data) | Slope, height, ridge spacing numbers | CC BY 4.0 ([DataVic](https://discover.data.vic.gov.au/dataset/e28c6ecb-b2f7-4fe1-99df-e1d7e89d0dc0)) | Free | Raw data never ships; only numbers | Download GeoTIFF from DataVic | M03, M05 | `rasterio.open(path)` shows a CRS and a 10 m cell size over the chosen window |
| EVC layer (data) | Plant mix per height and slope band | CC BY 4.0 ([DataVic](https://discover.data.vic.gov.au/dataset/native-vegetation-modelled-2005-ecological-vegetation-classes-with-bioregional-conservation-sta)) | Free | Numbers only ship | Download SHP or GDB from DataVic | M05, M06 | `geopandas.read_file(path)` returns rows with an EVC name column |
| Terrain C++ (our own, MIT ideas) | Stream power, thermal erosion, noise at launch | Our code. Ideas from Schott's repo (MIT, per terrain doc, not re-read) | Yes | Ships | Written in `Source/`; no install | M03, M04 | `LiveCodingToolset.CompileLiveCoding` succeeds; MIT notice in the credits file |
| Poly Haven models and textures | Nanite trees and rocks | CC0 ([polyhaven.com/license](https://polyhaven.com/license), read by the biome doc) | Free | Ships as assets | Download glTF or FBX, import in the editor | M06 | Asset imports; Nanite box ticked; licence page saved to `Resources/References/` |
| QGIS (optional) | See maps and sanity-check numbers | GPL-2 ([qgis.org/license](https://qgis.org/license/)) | Open source | Offline, never linked or shipped | Windows installer from qgis.org | M03 (optional) | Opens the DEM and shows a hillshade |

Rule check per row: free or open yes; nothing editor-only ships; GPL appears once (QGIS) and only as a viewer, so nothing shipped inherits it.

## Table 2: rejected or deferred

| Dependency | Flagged by | Licence | Ships? | Verdict | Reason |
|---|---|---|---|---|---|
| fastscapelib | terrain | GPL-3.0 ([GitHub](https://github.com/fastscape-lem/fastscapelib)) | would ship | **Rejected** | Linking would force the whole app open under GPL. Reimplement from the paper |
| McDonald SimpleErosion, bmelaiths terrainHydrology | terrain | No licence file | would ship | **Rejected** | No licence means all rights reserved. Read the blog only |
| Landlab (Python) | terrain | MIT ([GitHub](https://github.com/landlab/landlab)) | Offline | **Deferred** | Useful only if we prototype the simulation in Python first. Author decides |
| FastNoiseLite | terrain | MIT (per terrain doc) | Ships if used | **Deferred** | PCG already has noise nodes. Add only if M03 finds them lacking |
| Lague Hydraulic-Erosion, dandrino | terrain | MIT (per terrain doc) | Ideas | **Accepted as reading** | Reference only, nothing to install |
| runevision erosion filter | terrain | MPL 2.0 (per the post) | Ships if used | **Deferred** | Author must accept MPL 2.0 first |
| Mesh Partition, MeshTerrainMode, PCGMeshPartitionInterop(+Editor), PCGPrimitives_MeshPartitionInterop | engine | Engine plugins, UE licence (`unverified`) | Runtime ones ship | **Accepted for now, conditional** | Already on. Dropped if Option A |
| PCGToolset, PCGPythonInterop | engine | UE licence (`unverified`) | Editor only | **Accepted as authoring-only** | Already on; no change |
| PCGGeometryScriptInterop, GeometryScripting | engine | UE licence (`unverified`) | Module type `unverified` | **Accepted** | Already on; needed if terrain becomes a runtime mesh |
| PCGBiomeCore (+Sample) | biome | UE licence; Experimental | Core ships | **Rejected** | Plain scatter does the job; Biome Core's filters have no slope. Already enabled, so disabling is the author's call |
| PCGFastGeoInterop | pcg-install | `unverified` (not read this session) | `unverified` | **Deferred** | Reconsider only if runtime spawning needs it, e.g. Option A |
| PCGWaterInterop / MeshPartitionWater | pcg-install | `unverified` | `unverified` | **Deferred to M10** | Forum says water does not work with Mesh Terrain (unverified) |
| PCGNiagaraInterop | pcg-install | `unverified` | `unverified` | **Deferred to M11** | Fauna and FX are Nice tier |
| PCGInstancedActorsInterop | pcg-install | `unverified` | `unverified` | **Deferred** | No need found |
| PCGNaniteAssembliesInterop | biome | Editor module only | Authoring only | **Deferred** | Experimental; optional upgrade after the M09 benchmark |
| Nanite Foliage setting, Procedural Vegetation Editor | biome | Engine, Experimental | Setting ships | **Deferred** | Epic says take care shipping Nanite Foliage |
| Megascans (Fab) | biome | Epic terms not read | Would ship | **Deferred** | Licence unconfirmed; Poly Haven covers us |
| Seamless Geology 1:250,000 | data | CC BY 4.0 on DataVic, but the metadata asks for a licence agreement | Reference | **Deferred** | Conflict unresolved; ask the Geological Survey |
| GA 5 m DEM | data | CC BY 4.0 (GA record) | Reference | **Deferred** | Grampians coverage `unverified` |
| ELVIS LiDAR | data | Per tile; some non-commercial | Reference | **Rejected** | Look only, never ship |
| OpenStreetMap | data | ODbL, share-alike | Would ship | **Rejected** | The Patch is invented terrain; ODbL rules for apps are unclear |
| SRTM 30 m | topography | Public domain (`unverified`) | Reference | **Rejected as a rule source** | Rough; Vicmap 10 m replaces it |
| EVC benchmark PDF (DSE 2004) | topography | Non-commercial only | Facts only | **Rejected for reuse** | Breaks the free rule if copied |
| Machine-learning terrain (GAN) | terrain | n/a | n/a | **Rejected** | Needs training data, little control |

## If Mesh Terrain fails in a Shipping build (Option A)

```mermaid
flowchart LR
    X["M04 spike: runtime Mesh Terrain fails"] -->|so| A["Option A: terrain built in our C++"]
    A -->|no longer needed| D["Disable: MeshPartition, MeshTerrainMode,<br/>PCGMeshPartitionInterop, PCGPrimitives_MeshPartitionInterop"]
    A -->|still used| K["Keep: PCG, GeometryScripting, PCGGeometryScriptInterop"]
    A -->|new work, no new install| C["Our terrain code writes a Landscape or dynamic mesh"]
    A -->|toolchain unchanged| O["Offline Python rule numbers"]
```

- Disable the four Mesh Partition plugins so no experimental runtime module ships for nothing.
- The M06 scatter spike moves to a Landscape. Surface Sampler reading a Landscape is standard PCG, but I have not tested it (`unverified`).
- The DEM importer in Mesh Partition is editor-only anyway, so we lose nothing. We feed heights from our code.
- Biome Core would become usable (it likes a Landscape). Still not recommended.
- PCGFastGeoInterop gets a second look. Nothing else changes.

## Questions for the author's grill before card 8

1. Where do the offline scripts live (for example `Tools/` in the repo) and may the venv sit there, git-ignored?
2. If rasterio has no Python 3.14 wheel: install Python 3.12 beside it, or use conda? (Not yet checked.)
3. Is QGIS wanted, or is Python enough?
4. Do we install Landlab to prototype the simulation, or go straight to C++?
5. Is MPL 2.0 (runevision filter) acceptable? Is MIT code reuse fine if the credits list it?
6. Biome Core is already enabled: disable it now, or leave it until the Stage 0 spike result?
7. Does the author accept Unreal's own licence as "free" for engine plugins? (I could not read Epic's licence page; it returned a 403.)
8. Which Grampians window (A, B or C from the topography doc), so the DEM download covers the right area?

## Open questions (placeholders, nothing guessed)

- Do rasterio and geopandas install cleanly on Python 3.14 on Windows? `unverified`.
- Licences and module types for PCGFastGeoInterop, Water, Niagara, InstancedActors interop: not read this session. `unverified`.
- Module type of PCGGeometryScriptInterop: `unverified` (engine doc).
- Is the Geology layer cleared to use? Waiting on the Geological Survey.
- Megascans licence: Epic's text not read.
- Does Surface Sampler read Mesh Terrain? Spike needed.

## Detail

### Sources used

- The six M02 docs in `Resources/Docs/Research/` (geology, topography-biomes, data-sources, terrain-generation-techniques, pcg-meshterrain-engine, pcg-biome-techniques), plus ProjectBrief, Scope, Plan, GLOSSARY, `pcg-install` card (deferred list) and project CLAUDE.md. All read in full.
- Licences fetched from owner pages on 2026-11-13: GDAL, rasterio, numpy, geopandas, scipy, Landlab (raw LICENSE files on GitHub), Python (docs.python.org), QGIS (qgis.org/license), fastscapelib (GitHub). The numpy, geopandas and scipy files do not name their licence; BSD 3-clause is read from the text structure.
- Licences for FastNoiseLite, Lague, dandrino, Schott, runevision, Poly Haven, DataVic data, GA, OSM are copied from the terrain, biome and data-sources docs, not re-fetched here.
- scipy (BSD) was fetched but not recommended: numpy is enough for slope and band stats.

### Offline toolchain: what it does

1. Read the DEM window with rasterio. Compute slope per cell with numpy (rise over run from neighbouring heights).
2. Summarise: height range, slope distribution, ridge spacing, steepest-tenth slope. These are the terrain rule numbers.
3. Read the EVC layer with geopandas. Cut to the same window. Count area per EVC class by height and slope band. These are the scatter rule numbers.
4. Save as a small table (CSV or JSON) in the repo. Each number carries its source and licence (CLAUDE.md rule).
- CRS note: Vicmap is a projected grid in metres; check units when reading. `unverified` for the specific files.

### Fallback tools if Python is blocked

- GDAL command-line tools via OSGeo4W (MIT-style GDAL) or QGIS's bundled Python. Not tested here.

### Terrain-method code

- Terrain doc recommends a coarse stream power step at launch, then thermal erosion and the erosion filter. All of it is ours to write in C++.
- Licence conflicts flagged: fastscapelib GPL-3.0 (do not link); McDonald SimpleErosion and terrainHydrology (no licence, no code); runevision filter MPL 2.0 (keep changed files separate and published).
- Papers are idea-only. Reimplementing from a paper is allowed; copying code needs a licence.
- MIT code we copy or port needs its notice in the shipped credits (M09).

### Proposed edits (not made)

- Plan.md "Tool and plugin implications": add the offline toolchain (Python, rasterio, numpy, geopandas, optional QGIS) as the offline step; note Biome Core is not recommended; note the Option A plugin change above.
- Plan.md "Real-data pipeline": add Geology, GA 5 m and ELVIS rows, and change the OSM row (already proposed in the data-sources doc).
- GLOSSARY: **Offline toolchain** ("Scripts and tools that run on the dev PC to reduce real data to rule numbers; never shipped"), **Authoring-only** ("Works in the editor or on the dev PC; absent from a Shipping build"), **venv** ("A private folder of Python packages for one project").
