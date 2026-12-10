# Landform elements (draft)

> **Old engine, kept as reference (2026-12-11, clean-harness ticket 20).** This describes route C or an earlier M03 route, which is frozen: no more form tries under it (ruling 39). It is not instructions. The objective is `.scratch/clean-harness/assets/02-objective.md`; the next method comes from the comparison step. Read it to compare against the old engine. These elements were the pass/fail list; numbers now only diagnose (ticket 13).

Card `m03-terrain-modelling-2026-11-11--landform-list`. Draft 2026-11-19. Ranges are all `unmeasured` until the checker card measures them on the tuning windows (the check window is held out until the end).

## Summary

**Revised 2026-11-19 (author, round 3):** E1 strike (gradient structure tensor), the E1 scarp, dip-slope and asymmetry rows (slope and area share by facing direction on each sub-window) and E2 band spacing (zero-padded spectrum peak) changed as marked in the table. Other rows are unchanged.

- A **landform element** is one named piece of the Grampians shape that a script can find in a heightfield and measure. A **heightfield** is a grid of heights; here one number every 10 m (the Vicmap DEM grid).
- The list has 9 elements, taken from the M02 geology "So what for the Patch" rows: cuesta ridge, ridge-and-valley bands, hogback, granite basin, notch, outwash apron, scree, dip-slope stream, broad high ground.
- Each element has attributes (size, angle, spacing, share) and each attribute names one measurement. Most reuse what `Tools/dem_stats.py` already does (Horn slope, ridge spacing from the power spectrum, drainage density, relief percentiles, hypsometry).
- Several measurements are new and are marked **new**: finding scarp and dip-slope faces, ridge crest tracing, basin and notch detection, the scree zone, and the plateau mask. They are not built yet.
- Every range reads `unmeasured`. The published numbers in M02 (for example the 5% apron) are shown beside it as context, with their source; they are not DEM values and are not treated as targets.
- Rows for dykes, sills, wind, volcanic rock, fracture-surface types and the like are named omissions, approved by the author on 2026-11-19 (round 3 Q2). Rock-fall ledges (Balconies-style) are omitted as too fine for a 10 m grid (author, 2026-11-19). They come back only if the Patch window includes them.
- So what for the Patch: these elements are the pass/fail list. Stage 3 makes heights; the checker then finds each element and compares its attributes to the ranges from the tuning windows.

```mermaid
flowchart TB
  Band["E2 ridge-and-valley bands"] -->|"each hard band is a"| Cuesta["E1 cuesta ridge"]
  Cuesta -->|"steep east face drops to"| Scree["E7 scree at scarp foot"]
  Scree -->|"flattens into"| Apron["E6 outwash apron"]
  Cuesta -->|"gentle west face sheds"| Stream["E8 dip-slope streams"]
  Cuesta -->|"a few blocks tilt near-vertical"| Hog["E3 hogback"]
  Cuesta -->|"cut across by faults"| Notch["E5 notch"]
  Band -->|"granite areas sit low inside"| Basin["E4 granite basin"]
  Band -->|"flat or domed tops stand above"| High["E9 broad high ground"]
```

Simplified: the arrows show how the elements sit together, not a build order. Invented: the "so" wording on the arrows is my reading of the M02 rows.

## Elements

Measurement names: **dem_stats** means the method is already in `Tools/dem_stats.py` (`horn_slope_percent`, `ridge_spacing`, `drainage_density`, `measure` for height, relief and hypsometry). **new** means no code yet. Percent slope is rise over run times 100. M02 geology rows are quoted from its "So what for the Patch" table, in the order listed in the trace below (G1 to G11). Topography rows (T1 to T7) are from the landform table in `m02-research-phase-2026-11-11--grampians-topography-biomes.md`.

| Element | Attribute | How a script measures it on the 10 m heightfield | Traces to | Range |
|---|---|---|---|---|
| **E1 Cuesta ridge** (lopsided strike ridge: steep east scarp, gentle west dip slope) | Strike (ridge-line bearing) | Per sub-window: dominant gradient axis from the gradient structure tensor (mean of the Horn east and north gradient products), strike = that across-ridge bearing minus 90 degrees. **Revised 2026-11-19 (author, round 3)**, was the 2D power spectrum peak | G1, T1 | unmeasured (published context: ridges run about north-south, source B, licence not stated) |
| | Slope facing against the dip (east in C3) | Per sub-window: median Horn slope, and area share, of cells whose downslope direction is within 45 degrees of the up-dip direction (dip direction = the across-strike direction pointing west). **Revised 2026-11-19 (author, round 3)**, was a 40 to 80 m crest band from crest tracing | G1, T3 | unmeasured (published context: steep mountain slope 45%, range 25 to 70%, source A, licence not stated) |
| | Slope facing with the dip (west in C3) | Same per sub-window measure for cells facing within 45 degrees of the dip direction. **Revised 2026-11-19 (author, round 3)** | G1, T2 | unmeasured (source A gives no west-face figure; the M02 doc says take it from the DEM) |
| | Asymmetry | Against-dip median slope divided by with-dip median slope, per sub-window. Derived from the two rows above. **Revised 2026-11-19 (author, round 3)** | G1 | unmeasured |
| | Crest height range | Elevation of traced crest cells, min, median, max. Crest tracing: **new**; heights: dem_stats `measure` | G2 | unmeasured (published context: ridges 450 to 1000 m, peak 1167 m, source A and C; the M02 doc marks the 1167 m figure `unverified`) |
| **E2 Ridge-and-valley bands** (alternating hard ridge and soft valley strips) | Band spacing | Dominant wavelength of the plane-removed, Hann-windowed power spectrum, zero-padded to 4 times the window width before taking the peak (range 100 to 2000 m as in dem_stats). **Revised 2026-11-19 (author, round 3)**, was `ridge_spacing` without padding | G2, T1 | unmeasured |
| | Local relief | p95 minus p5 height, dem_stats `measure` relief | G2 | unmeasured (published context: over 300 m valley to ridge top, source A) |
| | Valley-floor slope | Median Horn slope of cells below the window's median height. dem_stats slope, plus a height mask | G2, T6 | unmeasured (published context: moderate slopes 3 to 25%, source A) |
| | Height distribution | Hypsometric integral and area-share histogram, dem_stats `measure` hypsometry | G2 | unmeasured |
| **E3 Hogback** (near-vertical, knife-edge ridge block) | Hogback share | Area share of the window where Horn slope is over 45 degrees, dem_stats `share_over_45_deg_percent` (a proxy: cliffs also exceed 45 degrees, so the checker must separate crest-parallel steep bands from scarps) | G4, T4 | unmeasured |
| | Crest sharpness | Median across-ridge width of the zone within 20 m of crest height, along traced crests. **new** | G4, T4 | unmeasured |
| | Block tilt contrast | Spread (p10 to p90) of dip-slope angle between ridges in one window. Uses the E1 measure per ridge | G4 | unmeasured |
| **E4 Granite basin** (low ground inside the ranges, e.g. Victoria Valley) | Basin floor level | Median height of a flat low area enclosed by higher ground. Basin finding by filling pits and thresholding low-slope area below the ridge-foot height: **new** | G7, T6 | unmeasured |
| | Basin area share | Area of basin cells divided by window area. **new** | G7 | unmeasured |
| | Basin floor slope | Median Horn slope inside the basin. dem_stats slope | G7 | unmeasured (published context: valley floors 3 to 8%, source A, licence not stated) |
| **E5 Notch** (straight gap across a ridge, along a fault) | Notch frequency | Count of crest-line breaks per km of traced crest, where crest height drops below the ridge's own lower quartile for a short run. **new** | G6, T7 | unmeasured |
| | Notch depth | Crest height minus notch-floor height. **new** | G6 | unmeasured |
| | Notch width | Width of the gap at half depth, measured along the crest. **new** | G6 | unmeasured |
| **E6 Outwash apron** (gentle sand skirt below the scarp) | Apron gradient | Median and p95 Horn slope on cells below scarp foot with slope under 15%. dem_stats slope plus mask | G9 | unmeasured (published context: gradient up to about 5%, source A, licence not stated) |
| | Apron width | Distance from scarp foot to where slope drops below 2%, along the across-ridge bearing. **new** | G9 | unmeasured |
| **E7 Scree** (loose rock at the foot of scarps) | Scree slope | Median Horn slope in a band below scarp foot, between the scarp (E1) and the apron (E6). dem_stats slope plus mask | G5, T5 | unmeasured (published context: scree slope 25%, range 10 to 50%, source A, licence not stated) |
| | Scree share | Area of that band divided by window area. **new** | G5, T5 | unmeasured (published context: scree is 15% of the ranges land unit, source A) |
| **E8 Dip-slope stream** (streams running off the west face, side-on to the ridge) | Drainage density | km of stream per km2, dem_stats `drainage_density` (Landlab D8, pits filled) | G8, T-drainage | unmeasured (published context: 1.1 km per km2, source A, licence not stated) |
| | Stream bearing vs strike | Mean flow direction of stream cells (from the D8 routing) compared to strike; the M02 claim is "side-on", so near 90 degrees. Flow direction from D8: dem_stats routing; the comparison: **new** | G8 | unmeasured |
| | Headwater position | Share of stream-source cells (flow accumulation just above a threshold) that lie on cells above the window's median height. **new** | G8 | unmeasured |
| **E9 Broad high ground** (plateaus such as Major Mitchell, and upfolded domes such as Wonderland and Mt Difficult) | Top slope | Median Horn slope on the high-ground mask. dem_stats slope plus mask; mask (connected area above a height threshold with low slope): **new** | G4, T7 | unmeasured |
| | Area share | Mask area divided by window area. **new** | G4, T7 | unmeasured |

Row IDs: G1 to G11 are the "So what for the Patch" table rows in `m02-research-phase-2026-11-11--grampians-geology.md`, top to bottom. T1 to T7 are the landform rows in the topography doc (strike ridge, dip slope, scarp, hogback, plateau, narrow valley, scree, top to bottom as T1 to T7; the topography doc's "Drainage pattern" row is cited as T-drainage). Source letters A and B are the M02 land-systems survey and the Wimmera geomorphology report; both list licence as not stated.

Fan thickness (published 20 to 50 m, source B) is not checkable on a surface heightfield, so it is not an E6 attribute.

Held-out rule (round 2 Q3): ranges come from the tuning windows only; the check window is scored once at the end. Hardness note: `check_stats` in dem_stats already holds back ridge spacing, drainage density and the over-45-degree share, so E2 spacing, E8 density and E3 share are the three checks that must not be tuned against.

## Trace: M02 rule rows to element or omission

| Row | M02 process and feature | Maps to | Note |
|---|---|---|---|
| G1 | Tilting west: cuesta ridges, steep east scarp, gentle west dip slope | E1 | |
| G2 | Hard and soft layers: ridge and valley strips | E2 (and E1 crest height) | Ridge height range is published, unmeasured here |
| G3 | Fracturing: smooth, dissected and colluvial dip-slope surfaces | **Omission**: fracture-surface types move to rock-materials work (round 3 Q2) | Surface type is a tag, not a height feature |
| G4 | Tilt varies by fault block: gentle ridges beside near-vertical hogbacks; domes | E3 (hogbacks); E9 (upfolded domes) | |
| G5 | Cliff rock fall: scree at scarp foot, undercut ledges such as Balconies | E7 (scree). Undercut ledges: **omission**, "too fine for a 10 m grid" (author, 2026-11-19) | |
| G6 | Fault stacking: gaps or notches across ridges | E5 | Granted to F5 later; list only now (round 4 Q2) |
| G7 | Granite: low basins; ledge lines on scarps | E4 (basin). Ledge lines: **omission** "dykes, sills and ledge lines" (round 3 Q2) | F4 is out of slice 1 (round 4 Q2) |
| G8 | Water erosion: streams off the dip slope; headwaters | E8 | |
| G9 | Outwash: sand apron, gradient up to about 5%, fan 20 to 50 m | E6 (fan thickness listed not checkable) | |
| G10 | Wind: dunes and lunettes | **Omission**: wind and dunes (round 3 Q2) | |
| G11 | Old volcanoes and basalt: low hills, flat plains | **Omission**: Stavely arc and andesite, young basalt plains (round 3 Q2) | |

Topography doc landform rows (supplement, so no height feature is left unmapped):

| Row | Landform | Maps to |
|---|---|---|
| T1 | Strike ridge | E1, E2 |
| T2 | Dip slope | E1 |
| T3 | Scarp or escarpment | E1 |
| T4 | Hogback | E3 |
| T5 | Scree | E7 |
| T6 | Narrow valley | E2 (valley-floor slope), E4 (basin) |
| T7 | Plateau (Major Mitchell, above Zumsteins) | E9 |

## Open questions

1. **Published numbers.** Sources A and B state no licence. The card rule "range cites a source" is met only with `licence not stated`; real ranges will come from the DEM tuning windows (Vicmap, licence in `Research/m02-research-phase-2026-11-11--grampians-data-sources.md`).
2. **Hogback share proxy.** The over-45-degree share also counts scarps, so E3 may need the **new** crest-sharpness measure before it can be checked.
