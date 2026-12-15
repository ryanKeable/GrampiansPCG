# Fidelity past the 10 m base: data and established methods (2026-12-15)

Question (M05 element dials, after Q5): the author: "we cannot access finer detail so we are stuck with 10m as a base ... OR prove me wrong on that point and devise other ways to improve the fidelity". Visible feature: ground that reads as rock and soil at walking height (creek beds, gully walls, ledges) instead of 10 m facets.

## Finer data over the ranges (checked)
Vicmap Elevation 1 m DEM footprints (WFS `open-data-platform:vicmap_elevation_1m_dem_footprints`, layer_update 20250610, queried 2026-12-15 with a lon/lat bbox; the 2026-12-14 check in `patch-1km-2026-12-14--condensing-c3.md` covered C3 only):
- **Face area** (walk test's usable ground, lon 142.464-142.530, lat -37.296 to -37.227; face pick 1 142.481-142.493, -37.259 to -37.249): no tile.
- **Grampians box** (142.0-142.8 E, 36.8-37.8 S): 9 tiles, all "Licensed". Only `dunkeld_2016mar15` (142.304-142.372 E, 37.589-37.684 S) sits at the ranges, at their south end; whether its ground is sandstone range or plain is unchecked. Others are lowland (Hamilton 2022, Glenthompson 2016, WCMA/GHCMA/NCCMA 2011, Lower Mt Emu Creek 2024).
- **Open** 1 m nearby: `ararat_2019sep12` only (102 km², via ELVIS); its terrain type is unchecked.
- So: on open data, no 1 m Grampians range ground. The author is right for the Grampians' own heights. Licensed Dunkeld: cost and terms not read.

## Established methods that add detail to a coarse DEM
1. **Hydrology on a finer grid** (the creek-bed note: `m05-patch-1km-2026-12-14--creek-beds-hydrology.md`): resample the 10 m ground smoothly to a finer grid, then cut creek beds sized by draining area (Leopold and Maddock: width and depth grow with discharge). No outside data needed.
2. **Example-based amplification** (Guérin, Digne, Galin, Peytavie 2016, "Sparse representation of terrains for procedural modeling", CGF 35(2)): learns a dictionary of landform pieces from a high-resolution exemplar and rebuilds a low-resolution terrain at high resolution. MATLAB code on GitHub (`eric-guerin/terrain-amplification`; licence not read). Needs a 1 m exemplar.
3. **Learned super-resolution** (e.g. a 2025 Remote Sensing paper, modified RCAN, 10 m to 1 m, trained on 568 km² of LiDAR, RMSE about 1.1 m; D-SRGAN 2020): needs LiDAR training ground; the authors note such models generalise poorly across terrain types. StyleDEM (Perche et al. 2023) is already in `clean-harness-2026-12-08--inverse-procedural-terrain.md`.
4. **Rock placed as meshes** (cliffs, ledges, tors, scree): the walk test already chose exposed rock placed by choice; standard practice in games (unverified as a sourced claim).

Read from search summaries only; no paper opened.

## So what for the Patch
- The 10 m base stays the base for the forms. Detail can still come from 1 m ground elsewhere (methods 2-3) if a usable exemplar exists: open candidates are Ararat 2019 (Victoria, terrain unchecked) and NSW 1 m DEMs through ELVIS (CC BY 3.0 AU or CC BY per dataset page; which sandstone country they cover is unchecked). Licensed Dunkeld 2016 is the only real Grampians range ground, if its tiles reach the peaks.
- Method 1 needs nothing new and follows from Q4.

## Sources
- [Vicmap Elevation 1 m DEM](https://land.vic.gov.au/maps-and-spatial/spatial-data/vicmap-catalogue/vicmap-elevation/1m-dem)
- [ELVIS](https://elevation.fsdf.org.au/)
- [Guérin et al. 2016, paper](https://perso.liris.cnrs.fr/eguerin/download/eg2016.pdf); [code, via 80.lv](https://80.lv/articles/terrain-amplification-method-available-on-github/)
- [10 m to 1 m RCAN, Remote Sensing 2025](https://www.mdpi.com/2072-4292/18/1/20); [D-SRGAN](https://arxiv.org/abs/2004.04788); [StyleDEM](https://arxiv.org/pdf/2304.09626v1.pdf)
- [NSW 2022-23 state forests LiDAR and 1 m DEM](https://data.nsw.gov.au/data/en/dataset/92323017-3834-4055-85dc-e542cb074600)
