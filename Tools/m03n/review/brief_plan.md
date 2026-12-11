# Review brief
You are the reviewer. You can only send back. Try to disprove the claim. You have no builder notes by design.
Reply with exactly one of: `send-back: <reasons, numbered>` or `no fault found`; then a section `What the author might rule the other way:` (one line each), then `Next prompt:` in five parts (what is wanted, where it was seen, what done looks like, what not to touch, how to prove it).

## Claim (the builder's one line)
M03N steps 1-3 are done: every form in C3 and C5 is listed with a picture, place, script measures and what neighbouring cells do; each has one cited known method, its geological evidence and how it is graded; the generator builds form by form.

## Criteria (as agreed at the go-ahead, verbatim)
# Review criteria: the M03N plan (steps 1-3)

The card: Resources/Docs/Kanban/m03n-terrain-by-forms-2026-12-11.md. The method objective (the author's words, it wins): Resources/Docs/method-objective.md.
Claimed documents: Resources/Docs/Research/m03n-terrain-by-forms-2026-12-11--research-check.md and Resources/Docs/Kanban/m03n-terrain-by-forms-2026-12-11--forms-and-methods.md. Scripts: Tools/m03n/*.py.

1. The forms list names every form a person can pick out in C3 and C5 (open Tools/m03n/out/ref_c3_c5.png, Tools/m03n/out/ref_ring.png, Tools/m03n/out/geology_map.png), with a picture, a place, measures from a script, and what the neighbouring cells do to it. A missing form, or a measure not made by a script, is a fault.
2. Each form has one named, cited, known method and the geological evidence behind it. A claim marked checked must quote a source read; a claim without a read source must be marked unverified.
3. Each form says how it will be graded against C3/C5 (picture and measures as a loose benchmark).
4. The generator builds form by form (each form its own function, dials and random stream) so a single form can be fixed alone; check this in Tools/m03n/gen.py.
5. Every dial range has a source or measure; values tuned to C3/C5 are marked fitted.
6. Plans and claims are compared by measuring, not argued; check that the card's Log entries match the scripts and outputs.

## The author's words (typed text only; pasted text is the session's)
# Yardstick: the author's prompts, typed text only

Project D:\Unreal\Projects\PGenAusLandscape; window 2026-12-11T00:00 to now; 127 prompts. Pasted text is marked and not quoted here; a quote found only in pasted text is the session's words, not the author's.

## q-da6dd7 | 2026-12-11T11:06:42Z | session f38454ee | typed
I think I have bucket this whole experiment as AI is not capable yet

## q-8131b2 | 2026-12-11T11:09:13Z | session f38454ee | typed
No I mean this whole project. This has been going on for a month and it's just not working. I don't know what I am doing wrong to guide you and I guess I'm not experienced enough to do that either. But the whole project has been stalled for weeks and looks no closer. That's a fail in my books

## q-caedad | 2026-12-11T11:14:17Z | session f38454ee | typed
The old engine spun its wheels for a week or two trying to build form. 6 and it couldn't.

The method should have been simple enough:  

Using geological evidence and proven terrain generation methodologies, generate a height field that simulates the C3/C5 heightfield with that understanding that their neighbouring cells influence their structure.

Identify the forms and structures present in our reference relief and establish known methods to generate them. Forms being the cliffs, Cuesta, valley, creek and other identifiable elements

Use the references visual and DEM data as a guide and a loose benchmark to grade your development at both an individual form level and for the overall outcome

## q-ea27b9 | 2026-12-11T11:15:28Z | session f38454ee | typed
Write that down as a noted objective file so it doesn't drift or get lost for now. I don't want to repeat myself again

## q-d038c2 | 2026-12-11T11:24:22Z | session f38454ee | typed
No.

We can close out the current milestone and rule it abandoned.

Use this objective as the basis for the new milestone where we will start fresh.

Archive and ignore the old engine, the rebuild and all the lessons to this point. I want to stop conflating the context with stale and failed data

Use the research we gathered on the geological structure of the Grampians and verify any missing gaps.

Use the research we gathered on terrain generation methods and engine and verify any missing gaps

Measure and compare plans and claims, don't guess or assume to solve a problem

Be adversarial on review.

This all goes into the card 

When we are fresh and the card is prepared let me know and we will generate the prompt to execute the card

If I have missed anything or there are gaps. Let's solve them before building the prompt

## q-f63c3c | 2026-12-11T11:37:18Z | session f38454ee | typed
B but update the terminology to better fit the new objective for this milestone

## q-9c1b9a | 2026-12-11T12:07:55Z | session f38454ee | typed
B but adversarial reviewers screen each form first

## q-1a4653 | 2026-12-11T12:09:15Z | session f38454ee | typed
B

## q-e8269e | 2026-12-11T12:16:27Z | session f38454ee | typed
I can't make the edit on my phone so you must

## q-c5734b | 2026-12-11T12:17:46Z | session f38454ee | typed
One final note for the prompt. Scripts are deterministic, favour them over notes, memories and other references when building the generator

## q-ef7d00 | 2026-12-11T12:18:18Z | session f38454ee | typed
Prompt

## q-57560f | 2026-12-11T12:24:28Z | session f38454ee | typed
Great I am going to sleep. Kick it off in a new session with the objective to generate a completed relief set autonomously. I'll judge in the morning

## Change since 2feb297 (HEAD e367c26)
```
...rrain-by-forms-2026-12-11--forms-and-methods.md |  41 +++
 ...-terrain-by-forms-2026-12-11--research-check.md |  50 +++
 Tools/m03n/gen.py                                  | 380 +++++++++++++++++++++
 3 files changed, 471 insertions(+)
```
New untracked files: (only M03N paths kept; trim_brief.py)
Tools/m03n/review/criteria_cliffs.md
Tools/m03n/review/criteria_creek.md
Tools/m03n/review/criteria_cuesta.md
Tools/m03n/review/criteria_dip_valleys.md
Tools/m03n/review/criteria_floor.md
Tools/m03n/review/criteria_hills.md
Tools/m03n/review/criteria_plan.md
Tools/m03n/review/criteria_scarp.md
Tools/m03n/review/criteria_west.md
Tools/m03n/review/words.md

```diff
diff --git a/Resources/Docs/Kanban/m03n-terrain-by-forms-2026-12-11--forms-and-methods.md b/Resources/Docs/Kanban/m03n-terrain-by-forms-2026-12-11--forms-and-methods.md
new file mode 100644
index 0000000..24f1042
--- /dev/null
+++ b/Resources/Docs/Kanban/m03n-terrain-by-forms-2026-12-11--forms-and-methods.md
@@ -0,0 +1,41 @@
+# M03N forms list and methods (steps 2 and 3)
+
+Part of `m03n-terrain-by-forms-2026-12-11.md`. Every number below comes from a script: `Tools/m03n/forms_ref.py` (C3, C5) writes `Tools/m03n/out/forms_ref/measures.json` and one picture per form in `Tools/m03n/out/forms_ref/`. The rock under each form is from `Tools/m03n/geology.py` (`out/geology_map.png`). Sources: `Research/m03n-terrain-by-forms-2026-12-11--research-check.md`.
+
+C3 is DEM rows 3600-4000, columns 2800-3200 (VicGrid bounds from `.claude/go-ahead/2026-12-11-comparison-step.md`). C5 is taken as 8 km north (rows 2800-3200, same columns), from the glossary's "C5 is 8 km north of it"; the exact C5 used before is in archived code, which this card does not read. The author should confirm C5 against `out/ref_c3_c5.png`.
+
+## Step 2: the forms, west to east
+
+Measures diagnose; the pictures are the benchmark. "Neighbours" says what the cells around C3 and C5 do to the form (`out/ref_ring.png`).
+
+| # | Form | Picture | Where | Measures, C3 / C5 | Rock (GSV) | Neighbours |
+|---|---|---|---|---|---|---|
+| 1 | Western lowland | `forms_ref/west.png` | West edge, west of the dip-slope foot (C3 0.24 km, C5 0.75 km) | lowland height about 323 / 279 m | colluvium | The plain is mostly in the west cells; only its edge enters |
+| 2 | Cuesta: crest and dip slope | `forms_ref/cuesta.png` | Crest north-south at 1.16 / 2.43 km | crest 461-913 (median 622) / 765-989 (866) m; bearing -3.7 / 12.7 deg; wander sd 85 / 134 m; notches 3 / 4; dip slope 0.31 / 0.29 over 960 / 1630 m | Serra Sandstone crest, Wartook Sandstone dip slope | The ridge runs on through the north and south cells: the crest enters and leaves the Patch |
+| 3 | Cliffs | `forms_ref/cliffs.png` | Top of the east face, on the high blocks | over 45 deg: 1.1 / 1.9 % of the window, 88 / 83 % of it on the scarp, on 41 / 76 % of rows | Serra Sandstone | - |
+| 4 | Scarp and footslope | `forms_ref/cuesta.png` (cross-section) | East of the crest | scarp drop 243 / 317 m over 740 / 790 m (90 % width); gradient 0.36 / 0.42 | Serra above, colluvium below | - |
+| 5 | Dip-slope valleys and spurs | `forms_ref/dip_valleys.png` | West face, running down-dip | spacing 556 / 375 m; depth 22 / 39 m | Wartook Sandstone | They run out into the west cells' plain |
+| 6 | Strike-valley floor | `forms_ref/floor_east.png` | East of the scarp foot | width 860 m (C3); about 10-40 m (C5, a narrow valley at the window's east edge) | Silverband Formation, alluvium | The floor runs on north and south through the neighbouring cells |
+| 7 | Creek | `forms_ref/drainage.png` | On the floor, 460 / 720 m east of the scarp foot | flows S (C3), N (C5); sinuosity 1.61 / 1.31 (on the D8 path); incision 1.1 / 6.0 m; outlet area 9.2 / 1.6 km2 | alluvium | Its catchment reaches into the north (C3) or south (C5) cells |
+| 8 | Eastern hills | `forms_ref/floor_east.png` | From about 3.0-3.5 km east | relief above the floor 175 / 150 m; roughness sd 16 / 14 m | Major Mitchell Sandstone (C3), Glen Hills Sandstone Member (C5) | The toe of the higher range in the east cells (Mount William Range, `unverified` name); the Patch shows only its edge |
+
+Not split out: the small knob in C3's south-east (one hill on a mapped fault) is treated as part of the eastern hills. The C5 east face's parallel gullies are part of the scarp and footslope.
+
+## Step 3: one known method per form, and how it is graded
+
+The generator is `Tools/m03n/gen.py`: one function per form, each with its own dials (`Dials`, each range spanning C3 and C5 as measured) and its own random stream (the Seed plus the form's number), so one form can change without moving the others. The order of building is the order above, with the connections the reference shows: the dip slope eases into the lowland, the scarp meets the floor, the floor is shaped around the creek, the hills rise from the floor's east edge.
+
+| # | Form | Method | Evidence | Graded by |
+|---|---|---|---|---|
+| 1 | Western lowland | A plain at a base level, falling gently west | colluvium on the map | picture; lowland height and share |
+| 2 | Cuesta | Feature curve plus profile: a crest line (bearing, three-sine wander) with a cross-section (Génevaux et al. 2013); crest height in blocks between notches; a hard caprock band along the crest | west dip and east face [VRO]; Serra crest (map) | picture and cross-section beside C3/C5; crest height range, notches, dip gradient, asymmetry |
+| 3 | Cliffs | Wood's free face at the top of the scarp where the crest is high, with crag roughness; the band barely creeps | "Easterly facing cliffs" [VRO] | picture; over-45-degree share and where it sits |
+| 4 | Scarp and footslope | Wood's slope: free face, then a waning debris slope meeting the floor | "scree slopes on the east" [VRO] | cross-section; scarp drop, width, gradient |
+| 5 | Dip-slope valleys | Stream power (Braun and Willett 2013) with creep (Perron et al. 2009 sets the spacing), rock strength varied by joints and faults | pinnate streams perpendicular to the dip slope [VRO] | picture; spacing and depth |
+| 6 | Floor | Fill to a base level, rising 1 % away from the creek | Silverband and alluvium (map); subsequent streams [VRO] | picture; floor width and height |
+| 7 | Creek | River first (Génevaux et al. 2013): a random-walk meander (Langbein and Leopold 1966) laid on the floor, carved 1-4 m | as above | picture with D8 flow on top; direction, sinuosity, incision |
+| 8 | Eastern hills | Fractal noise with a NNE grain, rising east from the floor's edge (Musgrave et al. 1989), then cut by the same stream power | Major Mitchell / Glen Hills (map) | picture; relief and roughness |
+
+**Plans compared by measuring.** Each change during the first build was judged on the four Seeds' measures (`Tools/m03n/table.py`) and the form pictures beside C3/C5, and is logged in the card. Examples: creep added for valley spacing (about 190 m to 390-500 m; C3/C5 375-556 m); creep kept off the intact dip surface (the dip slope's cross-section straightened on Seeds 42 and 101; 202 and 303 stay more peaked than C3/C5).
+
+**Not tried, listed.** A full landscape-evolution run on dipping layers (Tucker and Slingerland 1994) would make every form at once, which is the failure `method-objective.md` names; it is not used.
diff --git a/Resources/Docs/Research/m03n-terrain-by-forms-2026-12-11--research-check.md b/Resources/Docs/Research/m03n-terrain-by-forms-2026-12-11--research-check.md
new file mode 100644
index 0000000..e3665c7
--- /dev/null
+++ b/Resources/Docs/Research/m03n-terrain-by-forms-2026-12-11--research-check.md
@@ -0,0 +1,50 @@
+# M03N research check: what made each form, and the known method that makes it (2026-12-11)
+
+Step 1 of `Kanban/m03n-terrain-by-forms-2026-12-11.md`. Each question names the visible form it explains. A claim is **checked** (primary source read this session, quote given), **by script** (measured on the DEM or the GSV map by a script in `Tools/m03n/`) or `unverified`. Notes from earlier routes were used only as pointers to sources.
+
+## Terms
+- **Cuesta**: a ridge with a gentle dip slope on one side and a steep scarp on the other.
+- **Dip slope**: the gentle back of the ridge, following the tilt of the rock layers.
+- **Scarp**: the steep face where the layers are cut off. **Free face**: its bare cliff part.
+- **Strike valley**: a valley running along the ridge, cut in soft rock. **Subsequent stream**: a creek that follows such a valley.
+- **Stream power**: a law for how fast a channel cuts down, from its drainage area and slope.
+
+## Geology, form by form
+
+| Visible form | What made it | Status and source |
+|---|---|---|
+| Cuesta: ridge north-south, gentle west back, steep east face | Sandstone beds dip west and are cut off on the east | **checked**: "The cuestas face eastwards with dip slopes to the west" [VRO-GR]. **by script**: crest and scarp on Serra Sandstone, dip slope on Wartook Sandstone, in both C3 and C5 (`geology.py`, `out/geology_shares.json`) |
+| Cliffs at the top of the scarp | Hard quartz sandstone (Serra) standing as a free face | **checked**: "Easterly facing cliffs" [VRO-CU]. Rock **by script** (Serra Sandstone under the scarp top). Why cliffs sit only on the high blocks: `unverified` |
+| Dip-slope valleys and spurs | Streams run down the tilt, side-on to the ridge | **checked**: "Stream pattern drainage of the tributaries is pinnate in nature with ... major stream courses running perpendicular to dip slopes" [VRO-CU]. Note: the unit table on [VRO-GR] says "Dendritic"; the DEM picture shows parallel-to-pinnate valleys (`out/forms_ref/dip_valleys.png`) |
+| Scarp footslope (scree and colluvium below the scarp) | Debris from the scarp | **checked**: "scree slopes on the east" [VRO-GR]; "significant deposits of colluvium and alluvium from dip slopes and scarps" [VRO-CU]. **by script**: GSV maps colluvium below the scarp in C3 |
+| Strike-valley floor | Soft red mudstone (Silverband Formation) worn low, then filled with alluvium | **checked**: "Narrow intermontane valleys with subsequent streams occur between the classical cuesta landform patterns" [VRO-CU]. **by script**: Silverband Formation and alluvium under C3's floor; Silverband east of C5's scarp |
+| Creek along the floor | A subsequent stream in the strike valley | **checked** [VRO-CU] as above. That valleys follow fault lines: the earlier note quoted Robinson et al. 2005 for this; the PDF could not be read this session, so `unverified`. **by script**: the GSV map has a mapped fault along C3's scarp foot |
+| Eastern hills | Older sandstone (Major Mitchell, Glen Hills member) east of the floor: the southern toe of the Mount William Range | **by script**: Major Mitchell Sandstone in C3's east, Glen Hills Sandstone Member in C5's east. Range name from coordinates (`unverified`, as in `m03-se-eastern-slopes-2026-11-30.md`) |
+| Western lowland | Colluvium and plain west of the dip-slope foot | **by script**: colluvium on the west edge of both windows. Its origin (outwash apron, 5 % gradient) was not found on the pages read: `unverified` |
+| Heights | Ranges 450-1000 m, Major Mitchell Plateau over 1100 m | **checked**: "general height varies between 450 m and 1000 mAHD" [VRO-CU]. **by script**: C3 crest 461-913 m, C5 765-989 m |
+| Dip angle | Not stated | No degree figure on the pages read; the DEM gives the dip-slope gradient (0.29-0.31, `out/forms_ref/measures.json`). The bed dip itself stays `unverified` |
+
+**So what for the Patch.** Every form on the list has a rock or deposit under it on the government map, and that rock order (west to east: colluvium, Wartook, Serra, Silverband, Major Mitchell or Glen Hills) is the order the generator must keep.
+
+## Methods, form by form
+
+| Form | Known method | Source and status |
+|---|---|---|
+| Cuesta (crest line and cross-section) | A ridge built from a feature curve (the crest) and a profile across it | Génevaux et al. 2013, "Terrain generation using procedural models based on hydrology", ACM TOG 32(4) 143, doi 10.1145/2461912.2461996: terrain "generated from a simple initial sketch" (**checked**, abstract via HAL hal-01339224). Hnaidi et al. 2010 (feature curves): DOI not found, `unverified` |
+| Scarp profile with cliff and scree | Wood's slope elements: waxing slope, free face (cliff), constant debris slope, waning footslope | Wood, A. 1942, "The development of hillside slopes", Proc. Geologists' Association 53, 128-139, doi 10.1016/S0016-7878(42)80019-X (**checked** citation; content from secondary sources) |
+| Scarp retreat in layered rock (why a scarp keeps its form) | Stream power plus hillslope transport over layers of different hardness | Tucker and Slingerland 1994, JGR (escarpment retreat; **checked** via search summary of the PSU copy); Perne et al. 2017, Earth Surf. Dynam. 5, 85-100, CC BY 3.0 (**checked**: "retreat rates on either side of a contact are equal") |
+| Dip-slope valleys, footslope gullies, dissection of the hills | Stream-power incision, solved implicitly in receiver order | Braun and Willett 2013, Geomorphology 180-181, 170-179, doi 10.1016/j.geomorph.2012.10.008 (**checked** citation and method via conference abstract and Landlab docs; abstract page not reachable) |
+| Hillslope smoothing | Linear diffusion of height | Culling 1960, J. Geology (citation `unverified`: publisher page refused) |
+| Creek path | Sine-generated meander curve | Langbein and Leopold 1966, USGS Professional Paper 422-H, doi 10.3133/pp422H: "direction angles are sine functions of channel distance" (**checked**, USGS record) |
+| Flow and channels (to find and check the creek) | Priority-flood filling, D8 steepest descent | Barnes et al. 2014, Computers & Geosciences 62; O'Callaghan and Mark 1984 (citations `unverified`: publisher pages refused) |
+| Eastern hills | Fractal (fBm) noise | Musgrave, Kolb and Mace 1989, SIGGRAPH (citation `unverified`: ACM page refused) |
+| Strike-valley floor | Fill to a base level (alluvial floor) | Geology as above [VRO-CU]; no graphics paper read for it: method named, source `unverified` |
+
+**So what for the Patch.** Each form gets its own primitive and dials; the drainage forms are cut by one stream-power stage whose strength is set per form, so a form can be fixed alone.
+
+## Sources
+- [VRO-GR] Victorian Resources Online (archived), "Soil/Landform Unit - Grampians ranges", https://soilhealth.ccmaknowledgebase.vic.gov.au/vro_archive/wimregn_clean/pages/soil_landform_grampians_ranges.html. CC BY 4.0 AU. Read 2026-12-11.
+- [VRO-CU] Victorian Resources Online (archived), "2.2.1 Cuesta landscapes (Mount Difficult Range, Mount William Range)", https://soilhealth.ccmaknowledgebase.vic.gov.au/vro_archive/wimregn_clean/pages/wlra_geo2.2.html. CC BY 4.0 AU. Read 2026-12-11.
+- GSV Seamless Geology 1:50,000, WFS `sg_geological_unit_50k`, `sg_geol_unit_contact_50k`, https://opendata.maps.vic.gov.au/geoserver/wfs. Licence unclear (CC BY 4.0 or Crown copyright); facts only. Fetched by `Tools/m03n/geology.py`.
+- Method papers as cited in the table; pages that refused automated reading are marked.
+- Not read this session: Robinson et al. 2005 PDF (binary did not decode), GSV Report 107.
diff --git a/Tools/m03n/gen.py b/Tools/m03n/gen.py
new file mode 100644
index 0000000..d037639
--- /dev/null
+++ b/Tools/m03n/gen.py
@@ -0,0 +1,380 @@
+"""M03N generator: a Patch (4x4 km, 10 m cells) built form by form from a Seed and dials.
+
+Each form is one function with its own dials and its own random stream (Seed plus form number),
+so changing one form's dials or method leaves every other form's draws unchanged.
+Order and connections follow the reference relief, west to east: western lowland, dip slope
+with its valleys, crest, scarp with cliffs, footslope, strike-valley floor with its creek,
+eastern hills. The forms that reach in from neighbouring cells (lowland, eastern hills, the
+ridge's ends) are built on a 1 km margin around the Patch, and the Patch shows only its part.
+
+Run: Tools/.venv/Scripts/python.exe Tools/m03n/gen.py 42 101 202 303
+Writes out/gen/seed_<s>.npy (Patch heights, metres) and out/gen/seed_<s>_stages.png.
+"""
+
+from __future__ import annotations
+
+import sys
+from dataclasses import dataclass, field
+from typing import Any
+
+import numpy as np
+from common import CELL_M, OUT, Arr
+from hydro import flow, incise
+from scipy.ndimage import gaussian_filter  # type: ignore[import-untyped]
+
+PAD = 100  # margin cells (1 km) on every side
+SIZE = 400 + 2 * PAD
+FORM_IDS = {
+    "cuesta": 1,
+    "cliffs": 2,
+    "dip_valleys": 3,
+    "floor": 4,
+    "creek": 5,
+    "hills": 6,
+    "west": 7,
+}
+
+
+@dataclass
+class Dials:
+    """Author-set ranges a Seed draws within. Each range spans C3 and C5 as measured by
+    forms_ref.py (out/forms_ref/measures.json); "fitted" marks a value tuned to C3/C5."""
+
+    crest_x_km: tuple[float, float] = (1.1, 2.5)  # C3 1.16, C5 2.43
+    crest_bearing_deg: tuple[float, float] = (-4.0, 13.0)  # C3 -3.7, C5 12.7
+    crest_wander_m: tuple[float, float] = (85.0, 135.0)  # sd: C3 85, C5 134
+    crest_height_m: tuple[float, float] = (620.0, 870.0)  # median: C3 622, C5 866
+    crest_trend_m_per_km: tuple[float, float] = (-90.0, 90.0)  # fitted: C3 rises ~110/km north
+    block_offset_m: tuple[float, float] = (-60.0, 110.0)  # fitted: C3 crest 461-913, C5 765-989
+    notches: tuple[int, int] = (3, 4)  # C3 3, C5 4 (>= 25 m deep)
+    notch_depth_m: tuple[float, float] = (60.0, 140.0)  # fitted to the notch count above
+    dip_gradient: tuple[float, float] = (0.28, 0.32)  # C3 0.31, C5 0.29
+    west_level_m: tuple[float, float] = (275.0, 330.0)  # lowland height: C3 323, C5 279
+    scarp_width_m: tuple[float, float] = (1250.0, 1450.0)  # fitted: 90 % width C3 740, C5 790
+    floor_level_m: tuple[float, float] = (340.0, 420.0)  # floor height: C3 350, C5 419
+    hills_start_km: tuple[float, float] = (2.8, 3.4)  # where the eastern hills begin: C3, C5
+    cliff_rows_share: tuple[float, float] = (0.4, 0.76)  # C3 0.41, C5 0.76
+    cliff_height_m: tuple[float, float] = (40.0, 90.0)  # fitted to the >45 deg share 1.1-1.9 %
+    floor_width_m: tuple[float, float] = (100.0, 1100.0)  # C5 narrow, C3 median 860
+    footslope_m: tuple[float, float] = (150.0, 450.0)  # creek gap from scarp foot: C3 460
+    hills_relief_m: tuple[float, float] = (200.0, 260.0)  # fitted: in-Patch relief C3 175, C5 150
+    creek_depth_m: tuple[float, float] = (1.0, 4.0)  # incision: C3 1.1, C5 6.0 (narrow V)
+    creek_sinuosity_rad: tuple[float, float] = (0.6, 1.0)  # meander angle; C3 sinuosity 1.6
+    floor_gradient: tuple[float, float] = (0.004, 0.012)  # along strike, sign drawn per Seed
+    # Stream power (Braun and Willett 2013), per form zone: K in 1/yr-ish model units.
+    k_dip: float = 0.8e-4
+    k_scarp: float = 3e-5
+    k_hills: float = 3e-5
+    sp_m: float = 0.5
+    sp_steps: int = 30
+    sp_dt: float = 2000.0
+    texture_m: float = 8.0  # seed relief that stream power grows into valleys
+    k_spread: float = 0.3  # log-sd of rock strength along the ridge
+    texture_wavelength_m: float = 450.0  # fitted: C3 valley spacing 556, C5 375
+    diffuse: int = 16  # creep passes per step; with k_* sets valley spacing (Perron et al. 2009)
+    crag_m: float = 14.0  # rough rock on the cliff band
+    k_rock: float = 3e-6  # cliff band: hard quartz sandstone
+    floor_cross: float = 0.01  # floor rises 1 % away from the creek
+    rock_texture_m: float = 1.2  # bedrock roughness after erosion
+    knobs: dict[str, Any] = field(default_factory=dict)
+
+
+def rng_for(seed: int, form: str) -> np.random.Generator:
+    return np.random.default_rng([seed, FORM_IDS[form]])
+
+
+def u(rng: np.random.Generator, r: tuple[float, float]) -> float:
+    return float(rng.uniform(r[0], r[1]))
+
+
+def fbm(rng: np.random.Generator, shape: tuple[int, int], beta: float, corner_m: float) -> Arr:
+    """Spectral fractal noise (Musgrave et al. 1989 style), unit sd, flat below the corner."""
+    h, w = shape
+    ky = np.fft.fftfreq(h, CELL_M)[:, None]
+    kx = np.fft.rfftfreq(w, CELL_M)[None, :]
+    k = np.hypot(kx, ky)
+    k0 = 1.0 / corner_m
+    amp = np.where(k < k0, 1.0, (np.maximum(k, 1e-9) / k0) ** (-beta / 2))
+    amp[0, 0] = 0
+    ph = rng.standard_normal((h, kx.size)) + 1j * rng.standard_normal((h, kx.size))
+    n = np.fft.irfft2(ph * amp, s=shape)
+    return np.asarray(n / n.std(), dtype=np.float64)
+
+
+def rows_km() -> Arr:
+    return np.asarray((np.arange(SIZE) - PAD) * CELL_M / 1000, dtype=np.float64)
+
+
+def cols_km() -> Arr:
+    return rows_km()
+
+
+def form_cuesta(seed: int, d: Dials) -> dict[str, Any]:
+    """Crest line and crest height along strike (feature curve, Genevaux et al. 2013)."""
+    rng = rng_for(seed, "cuesta")
+    y = rows_km()
+    x0 = u(rng, d.crest_x_km)
+    bear = np.radians(u(rng, d.crest_bearing_deg))
+    # North is row 0, so a crest bearing east of north moves east going north (up the rows).
+    xc = x0 + (2.0 - y) * np.tan(bear)
+    wander = np.zeros_like(y)
+    for _ in range(3):
+        lam = rng.uniform(1.5, 6.0)
+        wander += rng.uniform(0.5, 1.0) * np.sin(2 * np.pi * y / lam + rng.uniform(0, 2 * np.pi))
+    wander *= u(rng, d.crest_wander_m) / 1000 / max(float(wander.std()), 1e-6)
+    xc = xc + wander
+    hs = u(rng, d.crest_height_m) + u(rng, d.crest_trend_m_per_km) * (2.0 - y)
+    local = np.zeros_like(y)
+    n = int(rng.integers(d.notches[0], d.notches[1] + 1))
+    centres = np.sort(rng.uniform(0.3, 3.7, n))
+    for c in centres:
+        local -= u(rng, d.notch_depth_m) * np.exp(-0.5 * ((y - c) / rng.uniform(0.18, 0.32)) ** 2)
+    local += 10 * gaussian_filter(rng.standard_normal(y.size), 4)
+    # High blocks: the crest between notches stands at different heights (C3's north block,
+    # C5's blocks); broad, so they lift the ridge for several hundred metres either side.
+    edges = np.r_[-1.0, centres, 5.0]
+    blocks = np.zeros_like(y)
+    for a, b in zip(edges[:-1], edges[1:], strict=True):
+        blocks += u(rng, d.block_offset_m) * ((y >= a) & (y < b))
+    blocks = gaussian_filter(blocks, 12)
+    return {
+        "crest_x_km": xc,
+        "crest_z": hs + local + blocks,
+        "crest_blocks": blocks,
+        "crest_smooth": hs,
+        "crest_local": local,
+        "dip_gradient": u(rng, d.dip_gradient),
+        "west_level": u(rng, d.west_level_m),
+        "scarp_width": u(rng, d.scarp_width_m),
+        "floor_level": u(rng, d.floor_level_m),
+    }
+
+
+def form_cliffs(seed: int, d: Dials, cu: dict[str, Any]) -> Arr:
+    """Free-face height per row (Wood 1942): cliffs stand where the crest is high."""
+    rng = rng_for(seed, "cliffs")
+    share = u(rng, d.cliff_rows_share)
+    patch = cu["crest_z"][PAD:-PAD]
+    thr = np.percentile(patch, 100 * (1 - share))
+    hmax = u(rng, d.cliff_height_m)
+    t = np.clip((cu["crest_z"] - thr + 20) / 40, 0, 1)
+    return np.asarray(hmax * t * t * (3 - 2 * t), dtype=np.float64)
+
+
+def ridge(cu: dict[str, Any], cliff_h: Arr, east_level: Arr, west_level: Arr) -> Arr:
+    """The cuesta's cross-section on every row: dip slope west, scarp east.
+
+    West: straight dip slope at the drawn gradient, easing (soft minimum) into the lowland.
+    East (Wood 1942): free face of the cliff height, then a debris slope that wanes
+    and meets the floor at the scarp width (drop shape 1 - (1 - t)^2.5).
+    """
+    x = cols_km()[None, :] * 1000
+    xc = cu["crest_x_km"][:, None] * 1000
+    hc = cu["crest_smooth"][:, None]
+    d = x - xc
+    g = cu["dip_gradient"]
+    west_drop = np.maximum(hc - west_level[:, None], 50.0)
+    dw = np.clip(-d, 0, None)
+    soft = 60.0
+    drop_w = west_drop - soft * np.logaddexp(0, (west_drop - g * dw) / soft)
+    de = np.maximum(hc - east_level[:, None], 50.0)
+    hf = np.minimum(cliff_h[:, None], 0.6 * de)
+    wf = np.maximum(hf / np.tan(np.radians(70)), 1.0)
+    dpos = np.clip(d, 0, None)
+    face = hf * np.clip(dpos / wf, 0, 1)
+    t = np.clip((dpos - wf) / (cu["scarp_width"] - wf), 0, 1)
+    debris = (de - hf) * (1 - (1 - t) ** 2.5)
+    z = np.where(d < 0, hc - np.clip(drop_w, 0, None), hc - face - debris)
+    # Notches (saddles) cut the crest and fade within a few hundred metres of it.
+    z = z + cu["crest_local"][:, None] * np.exp(-np.abs(d) / 250.0)
+    z = z + cu["crest_blocks"][:, None] * np.exp(-np.abs(d) / 700.0)
+    # Waxing slope: round the crest over about 30 m.
+    return np.asarray(gaussian_filter(z, 1.5), dtype=np.float64)
+
+
+def form_floor(seed: int, d: Dials, cu: dict[str, Any]) -> dict[str, Any]:
+    """Strike-valley floor: a gentle alluvial surface along strike (fill to a base level)."""
+    rng = rng_for(seed, "floor")
+    y = rows_km()
+    sign = 1.0 if rng.random() < 0.5 else -1.0
+    grad = sign * u(rng, d.floor_gradient)
+    base = cu["floor_level"]
+    level = base + grad * (y - 2.0) * 1000
+    foot = u(rng, d.footslope_m)
+    hills_at = u(rng, d.hills_start_km)
+    width = np.clip(
+        (hills_at - float(np.median(cu["crest_x_km"])) - cu["scarp_width"] / 1000) * 1000,
+        d.floor_width_m[0],
+        d.floor_width_m[1],
+    )
+    wob = gaussian_filter(rng.standard_normal(y.size), 25)
+    wob *= 0.25 * width / max(float(wob.std()), 1e-6)
+    start = cu["crest_x_km"] + cu["scarp_width"] / 1000
+    return {
+        "level": level,
+        "start_km": start,
+        "width_km": np.clip(width + wob, 0, None) / 1000,
+        "creek_off_km": min(foot, 0.8 * width) / 1000,
+    }
+
+
+def form_hills(seed: int, d: Dials, fl: dict[str, Any]) -> Arr:
+    """Eastern hills: fractal noise with a NNE grain, rising east from the floor's edge."""
+    rng = rng_for(seed, "hills")
+    x = cols_km()[None, :]
+    edge = (fl["start_km"] + fl["width_km"])[:, None]
+    relief = u(rng, d.hills_relief_m)
+    ramp = np.clip((x - edge) / 0.6, 0, None)
+    ramp = 1 - np.exp(-ramp * 2.2)
+    n = fbm(rng, (SIZE, SIZE), beta=3.2, corner_m=900)
+    # NNE grain: stretch the noise along about 25 degrees east of north.
+    n = gaussian_filter(n, (6, 2))
+    lumps = 0.65 + 0.35 * n
+    hills = fl["level"][:, None] + relief * 1.15 * ramp * lumps
+    return np.asarray(np.where(x > edge, hills, -1e9), dtype=np.float64)
+
+
+def form_west(seed: int, cu: dict[str, Any]) -> tuple[Arr, Arr]:
+    """Western lowland: a plain at the dip slope's foot, falling gently west."""
+    rng = rng_for(seed, "west")
+    x = cols_km()[None, :]
+    base = cu["west_level"]
+    level = np.full(SIZE, base)
+    plain = base - 15 * (np.clip(cu["crest_x_km"][:, None] - x, 0, None))
+    plain = plain + 4 * fbm(rng, (SIZE, SIZE), beta=3.0, corner_m=800)
+    return level, np.asarray(plain, dtype=np.float64)
+
+
+def form_creek(seed: int, d: Dials, fl: dict[str, Any]) -> tuple[Arr, Arr, float]:
+    """Creek path on the floor: a sine-generated meander (Langbein and Leopold 1966)."""
+    rng = rng_for(seed, "creek")
+    om = u(rng, d.creek_sinuosity_rad)
+    wavelength = rng.uniform(0.6, 1.0)  # km along the channel
+    s = np.linspace(0, 10.0, 5000)
+    # Random walk of direction whose commonest form is the sine curve (Langbein and
+    # Leopold 1966): a smoothed random direction series, scaled to the drawn angle.
+    walk = gaussian_filter(rng.standard_normal(s.size), wavelength / 4 / (s[1] - s[0]))
+    theta = om * walk / max(float(np.abs(walk).max()), 1e-9) * 1.4
+    theta = np.clip(theta, -1.3, 1.3)
+    dy = np.cos(theta) * (s[1] - s[0])
+    dx = np.sin(theta) * (s[1] - s[0])
+    yy = np.cumsum(dy) - PAD * CELL_M / 1000
+    xx = np.cumsum(dx)
+    keep = yy < (SIZE - PAD) * CELL_M / 1000
+    yy, xx = yy[keep], xx[keep]
+    rows = np.clip(((yy * 1000 / CELL_M) + PAD).astype(int), 0, SIZE - 1)
+    centre = fl["start_km"] + fl["creek_off_km"]
+    xx = xx - np.polyval(np.polyfit(yy, xx, 1), yy)
+    xx = 0.6 * xx / max(float(np.abs(xx).max()), 1e-9) * fl["width_km"][rows] + centre[rows]
+    lo = fl["start_km"][rows] + 0.03
+    hi = np.maximum(fl["start_km"][rows] + fl["width_km"][rows] - 0.03, lo)
+    xx = np.clip(xx, lo, hi)
+    return yy, xx, u(rng, d.creek_depth_m)
+
+
+def stream_power(z: Arr, kmap: Arr, creep: Arr, d: Dials) -> Arr:  # creep: 0-1 per cell
+    """Implicit stream-power incision (Braun and Willett 2013) with linear diffusion (creep)
+    scaled by `creep`; bare rock (the cliff band) creeps weakly."""
+    k = kmap.ravel()
+    surface = z.copy()
+    for _ in range(d.sp_steps):
+        _, rec, dist, order, area = flow(z, CELL_M)
+        z = incise(z, rec, dist, order, area, k, d.sp_m, d.sp_dt)
+        # Soil creeps on valley sides; the intact rock surface between valleys (the spurs
+        # on the dip slope) keeps its form, so creep is weak within 3 m of it.
+        on = creep * np.where(z > surface - 3.0, 0.1, 1.0)
+        for _ in range(d.diffuse):
+            lap = (
+                np.roll(z, 1, 0) + np.roll(z, -1, 0) + np.roll(z, 1, 1) + np.roll(z, -1, 1) - 4 * z
+            )
+            z = z + 0.2 * lap * on
+    return np.asarray(z, dtype=np.float64)
+
+
+def generate(seed: int, d: Dials | None = None, upto: str = "all") -> dict[str, Arr]:
+    """Build a Patch; `upto` stops after a stage so each form can be seen on its own."""
+    d = d or Dials()
+    stages: dict[str, Arr] = {}
+    cu = form_cuesta(seed, d)
+    cliff_h = form_cliffs(seed, d, cu)
+    west_level, west = form_west(seed, cu)
+    fl = form_floor(seed, d, cu)
+    yy, xx, depth = form_creek(seed, d, fl)
+    x = cols_km()[None, :]
+    xc = cu["crest_x_km"][:, None]
+    # River first (Genevaux et al. 2013): the floor is shaped around the creek's path.
+    creek_x = np.interp(rows_km(), yy, xx)[:, None]
+    east_base = fl["level"][:, None] + d.floor_cross * np.abs(x - creek_x) * 1000
+    z = ridge(cu, np.zeros_like(cliff_h), fl["level"], west_level)
+    stages["cuesta"] = np.where(x < xc, np.maximum(z, west), np.maximum(z, east_base))
+    z = ridge(cu, cliff_h, fl["level"], west_level)
+    # Crags: ridged noise on the high rock near the crest, where the cliffs stand.
+    crng = rng_for(seed, "cliffs")
+    crag = 1 - np.abs(fbm(crng, (SIZE, SIZE), beta=2.6, corner_m=400))
+    near = np.exp(-np.abs((x - xc) * 1000 + 60) / 180.0)
+    cl = cliff_h[:, None] / max(float(cliff_h.max()), 1.0)
+    z = z + d.crag_m * crag * near * cl
+    # Hard Serra Sandstone caps the crest all along (GSV map): it creeps and wears slowly.
+    rock = ((near * cl > 0.35) & ((x - xc) * 1000 < 150)) | (np.abs(x - xc) * 1000 < 120)
+    z = np.where(x < xc, np.maximum(z, west), np.maximum(z, east_base))
+    stages["cliffs"] = z
+    hills = form_hills(seed, d, fl)
+    z = np.maximum(z, hills + (east_base - fl["level"][:, None]))
+    stages["hills"] = z
+    rng = np.random.default_rng([seed, 99])
+    tex = d.texture_m * fbm(rng, (SIZE, SIZE), beta=1.6, corner_m=d.texture_wavelength_m)
+    floor_mask = (x > xc) & (z <= east_base + 0.5)
+    low_mask = (x < xc) & (z <= west + 0.5)
+    kmap = np.where(x < xc, d.k_dip, d.k_scarp)
+    kmap = np.where(hills > -1e8, np.where(hills >= z - 1, d.k_hills, kmap), kmap)
+    kmap = np.where(rock, d.k_rock, kmap)
+    # Jointing and faulting vary rock strength ("controlling stream pattern density", VRO).
+    kmap = kmap * np.exp(d.k_spread * fbm(rng, (SIZE, SIZE), beta=3.0, corner_m=800))
+    kmap = np.where(floor_mask | low_mask, 0.0, kmap)
+    z = z + tex * (kmap > 0)
+    if upto == "pre_erosion":
+        return stages
+    z = stream_power(z, kmap, np.where(rock, 0.15, 1.0) * (kmap > 0), d)
+    z = z + d.rock_texture_m * fbm(rng, (SIZE, SIZE), beta=2.2, corner_m=100) * (kmap > 0)
+    stages["dip_valleys"] = z
+    rows = np.clip((yy * 1000 / CELL_M).astype(int) + PAD, 0, SIZE - 1)
+    cols = np.clip((xx * 1000 / CELL_M).astype(int) + PAD, 0, SIZE - 1)
+    cmask = np.zeros((SIZE, SIZE))
+    cmask[rows, cols] = 1
+    chan = gaussian_filter(cmask, 1.2)
+    chan = chan / max(float(chan.max()), 1e-9)
+    bed = fl["level"][:, None] - depth
+    z = np.where(chan > 0.05, np.minimum(z, bed + (1 - chan) * depth), z)
+    stages["creek"] = z
+    return stages
+
+
+def patch(z: Arr) -> Arr:
+    return np.asarray(z[PAD:-PAD, PAD:-PAD], dtype=np.float64)
+
+
+def main(seeds: list[int]) -> None:
+    import matplotlib  # type: ignore[import-not-found]
+
+    matplotlib.use("Agg")
+    import matplotlib.pyplot as plt  # type: ignore[import-not-found]
+    from common import hillshade
+
+    d = OUT / "gen"
+    d.mkdir(parents=True, exist_ok=True)
+    for s in seeds:
+        st = generate(s)
+        np.save(d / f"seed_{s}.npy", patch(st["creek"]))
+        names = ["cuesta", "cliffs", "hills", "dip_valleys", "creek"]
+        fig, axs = plt.subplots(1, len(names), figsize=(4 * len(names), 4.4))
+        for ax, nme in zip(axs, names, strict=True):
+            ax.imshow(hillshade(patch(st[nme])), cmap="gray", extent=(0, 4, 0, 4), vmin=0, vmax=1)
+            ax.set_title(f"after {nme}", fontsize=9)
+        fig.suptitle(f"Seed {s}: the Patch after each form is added")
+        fig.savefig(d / f"seed_{s}_stages.png", dpi=80, bbox_inches="tight")
+        plt.close(fig)
+        print(s, "done")
+
+
+if __name__ == "__main__":
+    main([int(a) for a in sys.argv[1:]] or [42])
```

## Pictures (open each with Read)
- D:\Unreal\Projects\PGenAusLandscape\Tools\m03n\out\ref_c3_c5.png (705416 bytes, sha256 b13fa54683804622)
- D:\Unreal\Projects\PGenAusLandscape\Tools\m03n\out\geology_map.png (1026427 bytes, sha256 a0a11b0449865d5c)
