# Procedural relief: gaps for six visible forms

> **Research for a frozen route (2026-12-11, clean-harness ticket 20).** This fed an M03 route that has since been frozen (see `Resources/Docs/Retro/m03-lessons.md`). It stays as research, not as a plan.

Written 2026-11-22. Fills gaps in `m03-terrain-modelling-2026-11-11--procgen-relief-methods.md` (not repeated here). Primary sources only; anything I could not open is marked `unverified`.

## Summary

- **Tors (form 4):** tools make blocky knobs by thresholding cell noise (Voronoi/Worley) and masking it to the crest. Games put anything smaller than a few cells into meshes. At 20 m cells, a 100-300 m tor is 5-15 cells wide: the heightfield can hold the footprint and the lump; scattered meshes add the blocky detail.
- **Apron gullies (form 8):** the common route is a gully filter on top of the base surface, not a full simulation. runevision's erosion filter (MPL-2.0) draws stripes that follow the slope direction and branch by octave. It needs only height and slope. It does NOT merge streams on purpose.
- **Dip-slope valleys (form 9):** only two routes give real merging: a river network drawn first (Genevaux 2013, already covered) or a cheap flow-accumulation run. Warped noise and the erosion filter give wiggly grooves, not confluences. Dendry gives merging but is GPL-3.0 (read only).
- **Spur and crest lines (forms 10, 1):** every tool does it as "curve, then distance to curve, then a height profile". Smoothness comes from the curve type; variation from low-frequency noise added along the curve.
- **East upland and remnant hill (form 11):** a masked blend of two noise/erosion results. A lone hill is a masked blob with its own profile.
- **Cliff continuity (form 3):** terrace tools make level steps that break wherever the slope changes. Continuity along a ridge comes from tilting the strata with the dip, so the cap sits at one level below the surface.
- **Sources I could not open:** Howard 1967 (paper), World Machine Voronoi/Terrace pages, Houdini Heightfield Distort/Mask-by-Distance pages, Gaea Rivers/Slump pages, the HAL rocks paper. All `unverified`.

Terms, once each. **Cell noise (Worley/Voronoi)**: scatter points, then give each spot its distance to the nearest point; gives lumpy cells. **Domain warp**: bend the coordinates before sampling a noise so its pattern wanders. **Octave**: one layer of a stack, each smaller than the last. **Dendritic**: branching like a tree, where small streams join into bigger ones.

---

## Q1. Tors: blocky knobs 100-300 m across on the crest (form 4)

**Common route.** Make cell noise, keep only the high part (threshold), square it off, then multiply by a mask that limits it to the crest or cliff top.
- Houdini's heightfield boulder recipe: Cell Pattern (tiles, with Element Size, Jitter and Density to thin them out), Fractal Sample (copies at several sizes, blended by Maximum), then multiply by a Mask by Feature and add to the terrain. The doc says to use the mask "to keep boulders in believable places". Houdini's Heightfield Noise also lists Worley as a noise type.
- Gaea's Voronoi node: Scale (cell count), Jitter, a Form choice (cell height, ridge emphasis or isolated peaks), Gain, and a Warp. Gaea's Rockscape adds Size, Breakage, Clusters and a Stratified relief.
- World Machine: a tutorial mention says Voronoi suits peaks and sharp ridges; I could not open a device page (`unverified`).
- **Heightfield vs mesh.** Houdini's Heightfield Scatter places instanced meshes with masks. A SideFX forum suggestion for rocky terrain is noise layers in the heightfield plus scattered geometry rocks for the larger elements. A research paper says decorating a heightfield with meshes from an atlas is common in the entertainment industry (HAL rocks paper, could not open: `unverified`). The Houdini boulder page defines a boulder as about 25 cm and up, so it is a small-rock method. No source I opened names a size cut-off; the split below is my judgement.

**Precedents.**
- Houdini boulders workflow: https://www.sidefx.com/docs/houdini/heightfields_cop/boulders.html (proprietary docs, read only).
- Gaea Voronoi: https://docs.gaea.app/reference/nodes/primitive/voronoi (proprietary docs, read only).
- Gaea Rockscape: https://docs.gaea.app/reference/nodes/surface/rockscape (proprietary docs, read only).

**So what for the Patch.** Rule: a tor is a cell-noise lump (cells about 150-250 m, thresholded, jittered, warped) multiplied by a crest-and-cliff-top mask, added to the heightfield. Fine blockiness (under about 60 m, i.e. 3 cells) goes to scattered meshes, not the grid. Cell noise is simple to write ourselves; no licence issue.

## Q2. Apron gullies: short, straight, parallel, bending near the river (form 8)

**Common route.** Not a full simulation. Three routes:
1. **Gully filter on top of the surface.** runevision's "Fast and Gorgeous Erosion Filter" (Mar 2026). I read it in full.
   - **Inputs:** the base height and its slope (gradient). Water is assumed to run down the slope. A "fade target" from -1 (valleys) to 1 (peaks) says where gullies fade out; the author suggests deriving it from altitude. Other dials: octave count, gully weight, detail, lacunarity (size ratio between octaves, about half), rounding.
   - **How stripes align:** each gully is a stripe (a sine wave stretched along the slope direction). One stripe pattern rotated to follow a varying slope goes chaotic, so the pattern is split into grid cells, each with a randomly placed pivot, and neighbours are blended. Cell size matters: too big distorts, too small is grainy.
   - **Octaves:** each octave adds stripes along the slopes made by the previous one, at a smaller scale, so gullies branch off at angles. Later octaves are restricted to steep ground.
   - **Straightness:** an option makes gullies run straight rather than curl at the ends. This matches our "short, straight, parallel" apron.
   - **Merging and rivers:** branching comes from octaves, not from flow. The post says "there is no explicit merging". Gullies stop where slope goes flat, so they will not reach a river by themselves.
   - **Bend near the river:** the stripes follow the slope direction, so if the base surface already tilts toward the river near the foot, the gullies bend with it. This is my reading, not stated in the post (`unverified` as a claim; testable).
   - The filter is built on the "phacelle noise" function (Jan 2026 post): it takes a direction at each point and outputs stripes that follow it. Simple version: one direction input per pixel. Sampled version: 16 samples per pixel, no direction input. The post gives no licence for Phacelle itself; the erosion filter is MPL-2.0.
2. **World Machine Erosion, Channeled mode:** carves extra gullies and ridges, with Channel Depth and a post-channel erosion percentage. Uses its Erosion (Legacy) page. Hardness can be set not to limit depth.
3. **Gaea Directed Erosion (2018) Gullies tool:** hand-painted gentle flowing gullies, with Size, Duration, Power and Flow Distance. The article says it is "not fully production ready" and may be out of date.

**Why parallel on a plain slope (geomorphology).** Secondary summaries of Howard (1967, "Drainage analysis in geologic interpretation", AAPG Bulletin 51) say a broad regional tilt on uniform rock gives a parallel pattern, and steeper slopes push drainage from dendritic toward parallel. I could not open the paper itself, so this is `unverified` against the primary source. Read it as: one smooth slope, one direction, so every gully takes the same line.

**Precedents.**
- runevision erosion filter: https://blog.runevision.com/2026/03/fast-and-gorgeous-erosion-filter.html (code on Shadertoy, MPL-2.0; reusable with MPL file-level terms).
- runevision Phacelle noise: https://blog.runevision.com/2026/01/ (licence not stated; treat as unverified before reuse).
- World Machine Erosion (Legacy): https://help.world-machine.com/topic/device-erosion/ (proprietary docs, read only).

**So what for the Patch.** Rule: apron gullies are a stripe filter run only on the apron mask, with the stripe direction taken from the slope of the smooth apron surface; the apron surface is tilted toward the river near its foot so the gullies bend. No simulation needed. Keep octaves to 1-2 (gullies are short). Test: do the gullies bend, or do they only fade? If they only fade, tilt the apron base more.

## Q3. Dip-slope valleys: broad hollows and spurs, snaking and merging west (form 9)

**Common route.** Games and tools get "valleys that merge" from one of four places. Only two really merge.
| Route | Gives merging? | Notes |
|---|---|---|
| Domain-warped noise (billow or ridged) | No. Wiggly parallel grooves. | Cheap; even spacing is the failure we want to avoid. |
| Erosion filter with octaves (runevision) | Branching, not merging. | Fine detail; post says there is no explicit merging. |
| River network first, terrain around it (Genevaux 2013, already covered) | Yes | Draw the tree, then build height from it. |
| Cheap stream-power run (flow accumulation, then cut) | Yes | Needs a start surface with enough room; see the earlier doc's scale warning. |
| Dendry (Gaillard 2019) | Yes (a branching tree of distance values, with branching level, angle range, smoothing and seed as controls) | Computed locally. Repo mgaillard/Noise is GPL-3.0. |

**Precedents.**
- Dendry paper: https://doi.org/10.1145/3306131.3317020 (paper, cite only).
- Dendry code: https://github.com/mgaillard/Noise (GPL-3.0; **read only, we cannot reuse it**). The paper describes the method, so we could write our own from the paper (the paper is not the code; check the paper's terms before copying text or figures).
- Genevaux 2013, already in the earlier doc.

**So what for the Patch.** Rule: spacing near the crest is set by a small number of channel starts about 500 m apart; merging comes from a tree, not a noise. Smallest route to try first: a river-network-first tree of 4-6 channels from the crest to the valley floor, with a broad profile cut around each (wide hollow, spur between). If a tree is too much, a cheap flow run is the fallback. Do not rely on warped billow noise for merging.

## Q4. Crest line (form 1) and lesser parallel spur line (form 10)

**Common route.** Draw a curve, measure distance to it, map distance to height with a profile curve.
- **Houdini:** curves are brought into a heightfield through a mask by distance (Mask by Distance / Project nodes). I could not open the Mask by Distance page (`unverified`); the SideFX heightfield index lists the nodes.
- **World Machine:** Layout Generator (renamed Shapes), vector tools for terrain areas, roads, rivers and masks, so a ridge is a shape with a height profile (official help; I did not read the shape parameters).
- **Unreal Landscape splines:** a spline deforms the landscape by raising or lowering to the spline height, with a Half-Width and Side Falloff on each point and a cosine-blended falloff on either side. Each control point's tangent length and rotation shape the curve; the docs mention no noise. So variation has to be added by us.
- **Gaea:** the Ridge node makes ridges as a terrain base (name only; I could not open the page).
- **Kink-free ridge line:** use a smooth curve type (Catmull-Rom or Bezier-style splines, which Unreal landscape splines are via tangents), then add variation as a low-frequency 1D noise along the curve (sideways offset and height). Both parts are common practice; I found no source naming this recipe, so the pairing is my judgement.

**Precedents.**
- Unreal landscape splines: https://dev.epicgames.com/documentation/en-us/unreal-engine/landscape-splines-in-unreal-engine (Epic docs, read only).
- World Machine Layout Generator: https://help.world-machine.com/ (proprietary docs, read only).
- Houdini heightfields: https://www.sidefx.com/docs/houdini/heightfields/index.html (proprietary docs, read only).

**So what for the Patch.** Rule: crest and spur are each one smooth curve (control points about 500-1000 m apart) with 1D noise of wavelength over 400 m on offset and height. Height from distance uses one profile for the crest and a lower, narrower one for the spur. Check "no kinks" by looking at the curve's curvature plot before it is turned into height.

## Q5. East upland block and lone remnant hill (form 11)

**Common route.** Blend two terrains by a mask. The block is a dissected terrain (noise or eroded ridges on one grain) shown only where the mask is set; the remnant hill is a mask blob with a rounded profile, plus a little noise.
- Houdini's terrace workflow explicitly says to apply a mask to restrict an effect to certain areas and to stack nodes with different masks. Mask-limited erosion and noise are routine in all four tools; I found no page that is specifically about "remnant hill".
- Gaea Mountain and Rockscape nodes (Rockscape clusters: Large "massifs") are examples of base shapes you would mask in; I could not open Mountain (`unverified`).
- "One grain": stretch the noise along one axis (Gaea Voronoi has Scale X and Y for stretching), so valleys run one way.

**Precedents.**
- Houdini terracing workflow (masking and stacking): https://www.sidefx.com/docs/houdini/heightfields/terracing.html (proprietary docs, read only).
- Gaea Voronoi (stretch X/Y): https://docs.gaea.app/reference/nodes/primitive/voronoi (proprietary docs, read only).

**So what for the Patch.** Rule: upland = stretched ridged noise, grain pointing along the valley, times an upland mask; remnant hill = one smooth blob in the valley floor, with its own height, rounded edge and a little noise. Both added to the base before any gully filter.

## Q6. Cliff band continuity (form 3)

**Common route.** Terrace and strata nodes cut levels at fixed heights, so a cliff band appears wherever the surface passes through a level and breaks where the surface is flat or dips away.
- Houdini Terrace: levels are always horizontal and at fixed heights; no random step heights. To tilt them, subtract a pattern first, terrace, then add the pattern back. Outputs `mesa` and `cliffs` layers usable as masks, with Cliff Min Slope to refine.
- Gaea Terraces: Terraces (count), Uniformity, Steepness, Intensity. Gaea Stratify: Spacing, Octaves, Intensity, Shape, Tilt Amount and Direction; layers are built per local zone. The doc does not say whether layers stay continuous (`unverified`).
- World Machine Terrace: not opened (`unverified`).

**Precedents.**
- Houdini terracing (tilt trick): https://www.sidefx.com/docs/houdini/heightfields/terracing.html (proprietary docs, read only).
- Gaea Stratify: https://docs.gaea.app/reference/nodes/surface/stratify (proprietary docs, read only).
- Gaea Terraces: https://docs.gaea.app/reference/nodes/surface/terraces (proprietary docs, read only).

**So what for the Patch.** Rule: do the cliff as a cap-rock surface that follows the dip (the "subtract, terrace, add back" idea), so the cap stays at one depth below the crest along the whole ridge. Vary height by varying the cap thickness with low-frequency noise, not by moving the terrace level. Then the cliff is continuous by construction.

---

## Sources and licences

| Source | Link | Licence / status |
|---|---|---|
| runevision, Fast and Gorgeous Erosion Filter (2026) | https://blog.runevision.com/2026/03/fast-and-gorgeous-erosion-filter.html | Code MPL-2.0 (stated in post). Opened. |
| runevision, Phacelle noise (2026) | https://blog.runevision.com/2026/01/ | No licence stated. Opened. |
| Dendry paper (Gaillard et al., I3D 2019) | https://doi.org/10.1145/3306131.3317020 | Paper; not opened in full (`unverified` detail). |
| Dendry code, mgaillard/Noise | https://github.com/mgaillard/Noise | GPL-3.0. Read only; cannot reuse. Opened. |
| Houdini Heightfield Noise | https://www.sidefx.com/docs/houdini/nodes/sop/heightfield_noise.html | Proprietary docs. Read first 100k of 243k characters. |
| Houdini Heightfield Terrace | https://www.sidefx.com/docs/houdini/nodes/sop/heightfield_terrace.html | Proprietary docs. Opened. |
| Houdini terracing workflow | https://www.sidefx.com/docs/houdini/heightfields/terracing.html | Proprietary docs. Opened. |
| Houdini boulders (Copernicus) | https://www.sidefx.com/docs/houdini/heightfields_cop/boulders.html | Proprietary docs. Opened. |
| Gaea Voronoi, Rockscape, Stratify, Terraces | https://docs.gaea.app/reference/nodes/ (pages above) | Proprietary docs. Opened. |
| Gaea Directed Erosion (80.lv, 2018) | https://80.lv/articles/gaea-introducing-directed-erosion | Article. Opened. |
| World Machine Erosion (Legacy) | https://help.world-machine.com/topic/device-erosion/ | Proprietary docs. Opened. |
| World Machine Layout Generator | https://help.world-machine.com/ | Via search result only (`unverified` detail). |
| Unreal landscape splines | https://dev.epicgames.com/documentation/en-us/unreal-engine/landscape-splines-in-unreal-engine | Epic docs. Opened. |
| Howard 1967, AAPG Bulletin 51 | not opened | `unverified`; second-hand summary only. |
| Britannica, valley / structure | https://www.britannica.com/science/valley/Influence-of-structure | Returned 403; `unverified`. |
| HAL rocks paper (2020) | https://hal.archives-ouvertes.fr/hal-02926218v2/file/2020-rocks-author.pdf | Blocked; `unverified`. |
| Genevaux 2013 | covered in the earlier doc | Cite only. |

Not opened and not used for claims: Houdini Heightfield Distort by Noise (404), Mask by Distance (404), Gaea Mountain and Ridge (404), World Machine Voronoi and Terrace device pages.
