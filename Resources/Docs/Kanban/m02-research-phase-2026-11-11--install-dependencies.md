---
id: "m02-research-phase-2026-11-11--install-dependencies"
status: "verified"
priority: "medium"
assignee: null
epic: "m02-research-phase-2026-11-11"
dueDate: null
created: "2026-11-13T00:00:00.000Z"
modified: "2026-11-13T00:00:00.000Z"
labels: ["m02", "wayfinder:task"]
order: "a0Vh"
---
# Install dependencies

Blocked by: [Dependencies research](m02-research-phase-2026-11-11--dependencies-research.md)

Install the dependencies the research card recommends. The list is not fixed up front. It is decided by a short grill with the author on that card's recommendations, as `pcg-install` did in M01.

## Test & pass requirements

Written after the grill, when the install list is known. Each requirement names the dependency, the install check from the research card, and the expected result. Always included:

1. **List agreed.** Check: Build notes hold the final install list with a one-line reason each, agreed with the author. Expected: present.
2. **Installed and working.** Check: each item's install check from the research card. Expected: all pass.
3. **Licences recorded.** Check: each installed item's licence is noted where attribution must ship. Expected: present.

## Build notes

**Grill with the author, 2026-11-17.** Decisions: scripts in `Tools/`, venv `Tools/.venv/` git-ignored, try Python 3.14 first; QGIS yes; Landlab yes (prototype erosion in Python); Biome Core stays on until the Stage 0 spike (M04); Unreal engine plugins count as free; MIT and MPL 2.0 code both acceptable ("nothing ships, this is a personal research project", author's words). Window: author wants the most dramatic rock faces, cliffs or canyons. Research numbers (30 m SRTM, smooths cliffs) make A (Mount William ridge) the steepest. 10 m Vicmap confirmed A (2026-11-17); author chose A.

**Final install list**

| Item | Reason | Licence | Install check | Result |
|---|---|---|---|---|
| rasterio 1.5.2 (GDAL 3.12.2) | Read DEM GeoTIFF, slope stats | BSD-style | `python -I -c "import rasterio"` | pass |
| numpy 2.5.5 | Array maths | BSD | import prints version | pass |
| geopandas 1.2.0 | Read EVC layer | BSD 3-Clause | import prints version | pass |
| Landlab 2.11.0 | Prototype erosion in Python | MIT | import prints version | pass |
| QGIS 4.2.3 (winget `OSGeo.QGIS`) | View DEM and EVC as maps | GPL-2, viewer only | `winget list --id OSGeo.QGIS` shows 4.2.3; program folder exists | installed; author opened the clip and ran Hillshade 2026-11-17: shows a hillshade (pass) |

All in a venv on Python 3.14.0, run with the venv's `python.exe`. This answers the open question: wheels exist for 3.14 on Windows, so no 3.11/3.12 fallback was needed.

**Not installed, on purpose:** Vicmap DEM and EVC data (waits for the window choice), Poly Haven (M06), FastNoiseLite, runevision filter, fastscapelib (GPL-3, rejected).

**Req 3 (licences recorded):** licences are in the table above. Credits-screen wording is for M09; the author said nothing ships, so it is not written yet.

**Passed 2026-11-17:** `rasterio.open` on the Vicmap 10 m DEM: EPSG:3111, 10 m cells, nodata -3.4028235e38, real heights (clip spans 166-1,167 m). **EVC check passed 2026-11-17:** DataVic Native Vegetation Modelled 2005 EVC layer (CC BY 4.0) pulled from the open WFS (`opendata.maps.vic.gov.au`, layer `nv2005_evcbcs`) for the clip area (142.17-142.74 E, 37.44-36.99 S), 31,659 features (matches the server count), saved as `Tools/data/evc_grampians_clip.gpkg` (git-ignored). `geopandas.read_file` returns rows with an EVC name column (`x_evcname`). All requirement-2 checks now pass.
