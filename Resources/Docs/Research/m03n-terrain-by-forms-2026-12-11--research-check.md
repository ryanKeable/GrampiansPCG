# M03N research check: what made each form, and the known method that makes it (2026-12-11)

Step 1 of `Kanban/m03n-terrain-by-forms-2026-12-11.md`. Each question names the visible form it explains. A claim is **checked** (primary source read this session, quote given), **by script** (measured on the DEM or the GSV map by a script in `Tools/m03n/`) or `unverified`. Notes from earlier routes were used only as pointers to sources.

## Terms
- **Cuesta**: a ridge with a gentle dip slope on one side and a steep scarp on the other.
- **Dip slope**: the gentle back of the ridge, following the tilt of the rock layers.
- **Scarp**: the steep face where the layers are cut off. **Free face**: its bare cliff part.
- **Strike valley**: a valley running along the ridge, cut in soft rock. **Subsequent stream**: a creek that follows such a valley.
- **Stream power**: a law for how fast a channel cuts down, from its drainage area and slope.

## Geology, form by form

| Visible form | What made it | Status and source |
|---|---|---|
| Cuesta: ridge north-south, gentle west back, steep east face | Sandstone beds dip west and are cut off on the east | **checked**: "The cuestas face eastwards with dip slopes to the west" [VRO-GR]. **by script**: crest and scarp on Serra Sandstone, dip slope on Wartook Sandstone, in both C3 and C5 (`geology.py`, `out/geology_shares.json`) |
| Cliffs at the top of the scarp | Hard quartz sandstone (Serra) standing as a free face | **checked**: "Easterly facing cliffs" [VRO-CU]. Rock **by script** (Serra Sandstone under the scarp top). Why cliffs sit only on the high blocks: `unverified` |
| Dip-slope valleys and spurs | Streams run down the tilt, side-on to the ridge | **checked**: "Stream pattern drainage of the tributaries is pinnate in nature with ... major stream courses running perpendicular to dip slopes" [VRO-CU]. Note: the unit table on [VRO-GR] says "Dendritic"; the DEM picture shows parallel-to-pinnate valleys (`out/forms_ref/dip_valleys.png`) |
| Scarp footslope (scree and colluvium below the scarp) | Debris from the scarp | **checked**: "scree slopes on the east" [VRO-GR]; "significant deposits of colluvium and alluvium from dip slopes and scarps" [VRO-CU]. **by script**: GSV maps colluvium below the scarp in C3 |
| Strike-valley floor | Soft red mudstone (Silverband Formation) worn low, then filled with alluvium | **checked**: "Narrow intermontane valleys with subsequent streams occur between the classical cuesta landform patterns" [VRO-CU]. **by script**: Silverband Formation and alluvium under C3's floor; Silverband east of C5's scarp |
| Creek along the floor | A subsequent stream in the strike valley | **checked** [VRO-CU] as above. That valleys follow fault lines: the earlier note quoted Robinson et al. 2005 for this; the PDF could not be read this session, so `unverified`. **by script**: the GSV map has a mapped fault along C3's scarp foot |
| Eastern hills | Older sandstone (Major Mitchell, Glen Hills member) east of the floor: the southern toe of the Mount William Range | **by script**: Major Mitchell Sandstone in C3's east, Glen Hills Sandstone Member in C5's east. Range name from coordinates (`unverified`, as in `m03-se-eastern-slopes-2026-11-30.md`) |
| Western lowland | Colluvium and plain west of the dip-slope foot | **by script**: colluvium on the west edge of both windows. Its origin (outwash apron, 5 % gradient) was not found on the pages read: `unverified` |
| Heights | Ranges 450-1000 m, Major Mitchell Plateau over 1100 m | **checked**: "general height varies between 450 m and 1000 mAHD" [VRO-CU]. **by script**: C3 crest 461-913 m, C5 765-989 m |
| Dip angle | Not stated | No degree figure on the pages read; the DEM gives the dip-slope gradient (0.29-0.31, `out/forms_ref/measures.json`). The bed dip itself stays `unverified` |

**So what for the Patch.** Every form on the list has a rock or deposit under it on the government map, and that rock order (west to east: colluvium, Wartook, Serra, Silverband, Major Mitchell or Glen Hills) is the order the generator must keep.

## Methods, form by form

| Form | Known method | Source and status |
|---|---|---|
| Cuesta (crest line and cross-section) | A ridge built from a feature curve (the crest) and a profile across it | Génevaux et al. 2013, "Terrain generation using procedural models based on hydrology", ACM TOG 32(4) 143, doi 10.1145/2461912.2461996: citation **checked** (HAL hal-01339224); the abstract read says terrain is "generated from a simple initial sketch" and does not itself describe feature curves or a river-first order, so those method details are `unverified`. Hnaidi et al. 2010 (feature curves): DOI not found, `unverified` |
| Scarp profile with cliff and scree | Wood's slope elements: waxing slope, free face (cliff), constant debris slope, waning footslope | Wood, A. 1942, "The development of hillside slopes", Proc. Geologists' Association 53, 128-139, doi 10.1016/S0016-7878(42)80019-X (citation **checked**; the paper was not read, so the slope elements as used here are `unverified`) |
| Scarp retreat in layered rock (why a scarp keeps its form) | Stream power plus hillslope transport over layers of different hardness | Tucker and Slingerland 1994, JGR (escarpment retreat; `unverified`: only a search summary was seen, no quote read); Perne et al. 2017, Earth Surf. Dynam. 5, 85-100, CC BY 3.0 (**checked**: "retreat rates on either side of a contact are equal") |
| Dip-slope valleys, footslope gullies, dissection of the hills | Stream-power incision, solved implicitly in receiver order | Braun and Willett 2013, Geomorphology 180-181, 170-179, doi 10.1016/j.geomorph.2012.10.008 (citation `unverified` in this session: the abstract page was not reachable and no quote was read; the method as coded follows the paper's implicit receiver-order scheme as commonly described) |
| Valley spacing on the dip slope | Creep against stream power sets a characteristic valley spacing | Perron, Kirchner and Dietrich 2009, "Formation of evenly spaced ridges and valleys", Nature 460, 502-505 (citation `unverified`: not read this session) |
| Hillslope smoothing | Linear diffusion of height | Culling 1960, J. Geology (citation `unverified`: publisher page refused) |
| Creek path | Sine-generated meander curve | Langbein and Leopold 1966, USGS Professional Paper 422-H, doi 10.3133/pp422H: "direction angles are sine functions of channel distance" (**checked**, USGS record) |
| Flow and channels (to find and check the creek) | Priority-flood filling, D8 steepest descent | Barnes et al. 2014, Computers & Geosciences 62; O'Callaghan and Mark 1984 (citations `unverified`: publisher pages refused) |
| Eastern hills | Fractal (fBm) noise | Musgrave, Kolb and Mace 1989, SIGGRAPH (citation `unverified`: ACM page refused) |
| Strike-valley floor | Fill to a base level (alluvial floor) | Geology as above [VRO-CU]; no graphics paper read for it: method named, source `unverified` |
| Western lowland | A plain at a base level west of the dip-slope foot | Geology (colluvium, by script); no method source read: `unverified` |

**So what for the Patch.** Each form gets its own primitive and dials; the drainage forms are cut by one stream-power stage whose strength is set per form, so a form can be fixed alone.

## Sources
- [VRO-GR] Victorian Resources Online (archived), "Soil/Landform Unit - Grampians ranges", https://soilhealth.ccmaknowledgebase.vic.gov.au/vro_archive/wimregn_clean/pages/soil_landform_grampians_ranges.html. CC BY 4.0 AU. Read 2026-12-11.
- [VRO-CU] Victorian Resources Online (archived), "2.2.1 Cuesta landscapes (Mount Difficult Range, Mount William Range)", https://soilhealth.ccmaknowledgebase.vic.gov.au/vro_archive/wimregn_clean/pages/wlra_geo2.2.html. CC BY 4.0 AU. Read 2026-12-11.
- GSV Seamless Geology 1:50,000, WFS `sg_geological_unit_50k`, `sg_geol_unit_contact_50k`, https://opendata.maps.vic.gov.au/geoserver/wfs. Licence unclear (CC BY 4.0 or Crown copyright); facts only. Fetched by `Tools/m03n/geology.py`.
- Method papers as cited in the table; pages that refused automated reading are marked.
- Not read this session: Robinson et al. 2005 PDF (binary did not decode), GSV Report 107.
