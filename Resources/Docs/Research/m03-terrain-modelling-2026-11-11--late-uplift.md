# Late uplift near the Grampians: how much, when, what shape (rule E3)

> **Research for a frozen route (2026-12-11, clean-harness ticket 20).** This fed an M03 route that has since been frozen (see `Resources/Docs/Retro/m03-lessons.md`). It stays as research, not as a plan.

Card `m03-terrain-modelling-2026-11-11--late-uplift`. Written 2026-11-19. Checks the claims in `Resources/Docs/Explainers/m03-late-uplift.md`.

## Summary

- **What we found.** The late uplift is real, young and modest. It began about 10 million years ago (Ma) and most of it happened about 6-4 Ma. Western Victoria rose roughly 100-250 m, with a regional maximum near 250-300 m on the Dundas Tablelands, the plateau just west of the Grampians.
- **Shape: corrected.** The explainer said "even raise". The sources say a **broad warp**: a long, gentle rise along an east-west axis (Western Highlands to Dundas Tablelands), about 100 km from side to side, not an even lift.
- **What it means for the Patch.** The Patch is 4 km wide, so across it the warp is nearly a flat raise. By my rough sum (240 m over a half-width of about 50 km, derived, not from a source) the tilt is about 20 m across 4 km. Even raise is a fair stand-in at Patch scale. Keep a dial for a small tilt.
- **Cause.** Plate-wide squeeze, most likely from the Pacific plate edge locking harder about 10 Ma [Hol11]. Hot-mantle help is possible but not shown.
- **Faults.** Old faults were pushed back into motion in the Otway region (reverse movement) [Hol11]. Near the Grampians the sources show fault scarps and monoclines on the Dundas Tablelands edge, but no measured reactivation of Grampians faults: `unmeasured`.
- **Big caution.** Nothing here was measured on the Grampians themselves. The Holford paper is about the Torquay basin and Otway Ranges, roughly 150-200 km south-east (my estimate, `unverified`).
- **Citation fix.** The "up to 300 m uplift, faults up to 180 m" numbers are **not on the VRO pages**. They come from Paine et al. 2004, which I could only read as a search summary (`unverified`).

```mermaid
flowchart TB
  A["About 10 Ma<br/>Pacific plate edge locks harder"] -->|"so the whole Australian plate is squeezed more"| B["Plate-wide compression"]
  B -->|"so old faults slip a little in reverse"| C["Faults and folds rise in places<br/>(Otway Ranges: measured)"]
  B -->|"so a long gentle warp forms"| D["East-west uplift axis<br/>Western Highlands to Dundas Tablelands"]
  D -->|"most movement 6 to 4 Ma, measured against old shorelines"| E["100-250 m raised, up to about 300 m with fault steps"]
  E -->|"so rivers (Glenelg, Wannon) have height to cut"| F["Deep valleys cut into the tablelands"]
  M["Mantle flow: possible helper, unproven"] -.->|"maybe adds lift"| D
```

Simplified: one box per process; the two uplift numbers come from different places along the axis, not one spot. The dashed arrow is a hypothesis.

Terms: a **strandline** is an old beach ridge; because its original height (sea level then) is known, its height now shows how far the land rose. **Exhumation** is rock removed by erosion above a point; it is not the same as surface uplift. A **monocline** is a one-step bend in the layers. A **reverse fault** pushes one block up over another.

## Numbers for E3

| Quantity | Value | Where it applies | Source and licence | Status |
|---|---|---|---|---|
| Uplift, minimum | more than 100 m (strandlines at about 180 m above sea level, formed when sea was about 65 m higher; 180 minus 65 is about 115 m, my sum) | SW Victoria generally | [Hol11], publisher copyright, open copy on NORA, reuse terms `unverified`; cite only | read in full |
| Uplift, typical | about 60 m characteristic, maximum about 240 m, wavelength about 100 km | "Southern Australian volcanic field" zone of subdued uplift | [Qui10], Geological Society, author-hosted copy, facts only | read the passage; its own sources not read |
| Uplift, axis maximum | about 250 m, E-W axis along Western Highlands-Dundas Tablelands | Dundas Tablelands | [Wal05] abstract, CCMA library page, licence `unverified` | abstract read |
| Uplift, with fault steps | up to about 300 m total; fault offsets up to about 180 m | Dundas Tablelands | [Pai04] via search summary only, T&F paywalled | `unverified` |
| Timing, start | 10-5 Ma (cooling onset 10-5 Ma; unconformity 10 to 5 Ma) | Torquay-Otway, regional unconformity about 1500 km long | [Hol11] | read in full |
| Timing, peak | most tectonism 6-4 Ma, short-lived | Dundas Tablelands | [Pai04] search summary | `unverified` |
| Timing, continuing | still active (modern earthquakes, Quaternary fault scarps) | SE Australia | [Hol11] | read |
| Shape | broad warp, domed along an E-W axis; flat to domed surfaces of inconsistent height; domal uplift of the western Dundas block (surface at 320-360 m, citing Quinn 1977) | Dundas Tablelands | [VRO2.3.1] CC BY 4.0 AU; [Pai03] CRC LEME, licence `unverified` | read |
| Faults reactivated | yes, normal faults pushed in reverse, folding the layers above | Otway Ranges, Torquay | [Hol11] | read; Grampians itself `unmeasured` |
| Fault scarps and monoclines near the Grampians | Kanawinka Monocline and fault scarps mark the west edge of the Dundas Tableland; Konong Wootong Monocline separates it from the Merino Tableland | W and SW of the Grampians (distance `unmeasured`) | [VRO2.3.1] CC BY 4.0 AU; [Pai03] | read |
| Tilt across 4 km | about 20 m (derived: 240 m / about 50 km x 4 km) | Patch | my arithmetic, not a source | `unverified` |

Not for E3: Holford's 940-1260 m (Nerita-1) and 750-950 m (Anglesea-1) are **rock removed**, not surface uplift. Ignore them for E3.

## Verdict on each claim in the explainer

| Claim | Verdict |
|---|---|
| Squeeze 1 about 410-400 Ma; belt later worn down [GSAv][G][T] | not re-read here; carried from the deformation research. `unverified` here |
| Squeeze 2 "from about 10 Ma" | **confirmed**; Holford gives 10-5 Ma for onset |
| Cause: Australian plate stress from Pacific boundary, about 10 Ma | **confirmed** as "probable cause" [Hol11]. Holford's wording is "probable", not proven |
| "Pushed old faults up" | **confirmed**, but measured in Otway/Torquay, not the Grampians |
| "Raised western Victoria about 100-300 m" | **corrected**: more than 100 m (Holford); about 250 m axis maximum (Wallace); about 300 m only via Paine summary, `unverified` |
| "Fault offsets up to about 180 m on Dundas Tablelands [VRO][Hol11]" | **citation corrected**: not in the VRO pages read, not in Holford. Source is Paine 2004, `unverified` |
| "Neotectonic doming [VRO]" | **confirmed**: VRO 2.3 says domal topography and uplifted, deformed Neogene shoreline ridges indicate neotectonic activity |
| "Shorelines from about 5 Ma now about 180 m above sea level [Hol11]" | **confirmed** (early Pliocene, sea about 65 m higher then) |
| "Even, modest raise" (E3 shape) | **corrected**: a broad warp, nearly flat at Patch scale |
| Mantle flow may help, not shown for uplift [Mur][Jen23] | **partly confirmed**: Holford "does not rule out" mantle-driven dynamic uplift but favours crustal shortening of 6-8% as enough. [Mur][Jen23] not read, `unverified` |
| Ranges 700 m above plains from hard sandstone, not extra uplift | not tested here. `unverified` |
| Hil08: present stress from plate-boundary forces | consistent with Holford's conclusion; Hil08 itself not read, `unverified` |
| Clock scale (1 am / 11:26 pm of a 420 Myr day) | **confirmed**, arithmetic checked |

## Trace: each process to a rule

| Process found | Maps to | Note |
|---|---|---|
| Whole-area raise of about 100-250 m, from about 10 Ma, peak 6-4 Ma | **E3** (height dial, time window) | The number is a dial range, not a measured value for the Patch |
| Broad warp: gentle tilt or dome across the area | **E3** optional tilt dial (direction, small magnitude) | About 20 m across the Patch by derived sum; sources do not give the Patch gradient: `unmeasured` |
| Reverse reactivation of old faults | **candidate new rule E3b**: part of the uplift concentrates as small steps on the existing F1 thrust lines | Proposed only if the author wants it; Grampians reactivation is `unmeasured`, so no number can be cited |
| Plate-stress cause (Pacific edge locking) | omission: label only, no rule | Cause does not change the shape the Patch needs |
| Mantle dynamic uplift | proposed omission (unproven) | |
| Stream cutting after uplift | stage 3 erosion (existing), not E3 | Uplift gives height; erosion does the carving |
| Strandlines and sea level (65 m highstand) | proposed omission | Used here only as a ruler; Patch is inland |
| Exhumation amounts (Holford, hundreds of m to 1 km) | proposed omission | Different quantity to uplift |
| Earlier uplifts (mid-Eocene about 40 Ma; Cretaceous 100-95 Ma) | proposed omission | Not late uplift; Cretaceous episode up to 2-3 km removed in the Otway region [Hol11] |
| Thermal weakening that localises deformation (Otway) | proposed omission | Otway-specific |

## So what for the Patch

E3 is a small, whole-area raise (dial range about 100-250 m, over about 10 Ma, mostly 6-4 Ma) plus an optional very slight tilt. It cannot make the ridges; erosion of the hard layers does. The author must choose: (a) plain even raise, (b) raise plus tilt dial, (c) add E3b fault steps.

## Open questions

1. Paine et al. 2004 (T&F, paywalled) and Robson and Webb 2011 were not read in full; the 300 m and 180 m figures rest on a search summary.
2. No source found that measures uplift at the Grampians themselves, or reactivation of Grampians faults.
3. Reuse terms of Holford 2011 (NORA copy), Wallace 2005, Paine 2003: `unverified`.

## Sources

- [Hol11] Holford et al. 2011, Aust. J. Earth Sci., Torquay sub-basin. https://nora.nerc.ac.uk/id/eprint/15230/1/holford_et_al_ajes_2011.pdf. Read in full (text extracted, 22 pages).
- [Qui10] Quigley, Clark, Sandiford 2010, Tectonic geomorphology of Australia, GSL Spec. Pub. 346:243-265. Passages on SE Australia read.
- [Wal05] Wallace et al., Late Neogene strandlines of southern Victoria. https://soilhealth.ccmaknowledgebase.vic.gov.au/soils_resource_details.php?resource_id=1914 (abstract).
- [Pai03] Paine, Nature and extent of Pliocene strandlines on the Dundas Tableland, Advances in Regolith 2003, CRC LEME. Read; no uplift figures found in it.
- [Pai04] Paine, Bennetts, Webb, Morand 2004, Aust. J. Earth Sci. 51:407-422. Abstract via search summary only.
- [VRO2.3] and [VRO2.3.1]: Victorian Resources Online archive, landform framework 2.3, and wlra_geo2.3 (page titled 2.3.1, Western Dundas Tableland). CC BY 4.0 AU. [VRO2.1.5] read: no uplift figures (Cainozoic gravels at 220-290 m AHD in the upper Wimmera only).
- Robson and Webb 2011: not found, not read.
- Video [H]: pointer only.
