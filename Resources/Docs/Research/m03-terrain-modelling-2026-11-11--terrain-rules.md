# Terrain rules: one rule per force

> **Research for a frozen route (2026-12-11, clean-harness ticket 20).** This fed an M03 route that has since been frozen (see `Resources/Docs/Retro/m03-lessons.md`). It stays as research, not as a plan.

Card `m03-terrain-modelling-2026-11-11--terrain-rules`. Written 2026-11-18. Reads `forces-to-fields` (IDs [G][T][B][A][V1][S1][R1][S3][D1]), `landscape-evolution-models` and `sandstone-erodibility-k`. Design settled with the author in a grill on 2026-11-18 (decisions at the end).

## Summary

- A **rule** here is one instruction the simulation applies, one per geological force. A **dial** is a setting the author chooses. The **Seed** is the random starting detail.
- The simulation runs in three phases. **Setup** (once) builds a hidden 3D stack of tilted hard and soft rock layers, optionally folded, with one granite body, on a flat start surface with a ring of extra land around the Patch.
- **Loop** (many times) then repeats: route rain downhill, cut rivers (soft rock wears faster), creep hillslopes smooth, and raise the land.
- **Finish** (once) caps slopes, adds scree and a sandy apron, and crops the ring off to leave the 4x4 km Patch.
- Ridges and cliffs are meant to come from the **rock stack**, not from uplift: the land rises evenly and the tilted hard layers stand up as the soft ones wear away (the setup in Ward 2019).
- Water also flows **in** from the ring and **out** through every outer edge.
- Almost every number is `unmeasured` or an `unverified` placeholder. The Grampians have no measured sandstone erodibility (K) that I found. The calibration cards set real values.
- The Seed touches only start noise, the granite edge position, and dials the author chose to range. The rock map, exponents, loop count and step order are pinned.
- For the Patch: this is the rule list `python-sim` builds and the dial list `schemas-extend` turns into schemas.

```mermaid
flowchart LR
  S["SETUP, once<br/>S1 squeeze: layer stack<br/>S2 folding: wave<br/>S3 granite body<br/>S4 start surface + ring"] -->|"rock stack, K per rock, start heights"| L["LOOP, every time step<br/>L1 route rain, drainage area<br/>L2 river cutting, K per rock<br/>L3 hillslope creep<br/>L4 uplift, layers rise"]
  L -->|"final heights"| F["FINISH, once<br/>F1 slope cap, scree, outwash<br/>then crop ring"]
```

Simplified: pit filling sits inside L1. The M02 steps 5 to 7 (fine-detail filter, write to Mesh Terrain, export) are outside the simulation. Picture of the rock stack: `Resources/Docs/Visuals/terrain-rules-rock-stack.svg` (invented layout, not a map).

## Rule table

Seed column: **pinned** = the Seed never touches it. **ranged** = the author may give a range and the Seed picks inside it. Dial status: E = already in the pilot schemas, N = new.

| Step | Rule | Field it uses | Dial it exposes | Seed | Source and licence |
|---|---|---|---|---|---|
| S1 | Squeeze: build a 3D stack of hard sandstone and soft mudstone bands. Strike (ridge line) at right angles to the bearing; dip (tilt) down toward the side the slabs moved to | strike, dip, dip direction, rock hardness | bearing (E), intensity (E), layer thickness (N, `unmeasured`) | ranged. The stack layout itself is pinned | [G][T][S4] facts only, licences `unverified`; layered K from Landlab Lithology (MIT) |
| S2 | Folding: bend the layer surfaces into a gentle wave along strike | fold axis, dip | fold amplitude (N), fold wavelength (N). Both `unmeasured`. Default off | ranged | [T] Wartook Syncline example; numbers none |
| S3 | Granite: one low-hardness body per Patch with a Seed-placed edge. A creative dome layer stays default off | granite footprint | granite share of Patch (N, default 0), dome count, position, radius, height (E, creative) | edge position and ranged dials | [S1][B][V1] for existence; size from VRO search summaries `unverified` (see Handed on) |
| S4 | Start surface = flat plus Seed noise. Add a buffer ring of extra land; every outer edge is an outlet | start heights | start noise amplitude (N, wide range, default placeholder), ring width (N, placeholder) | noise | Own design, no source. Placeholders |
| L1 | Equal rain on every cell. Water runs to the steepest downhill neighbour, hollows are filled, drainage area is rain weighted | drainage area | rainfall (N, default 860 mm/yr) | ranged | [A] CC BY 4.0 AU, Grampians Ranges unit; outwash 815 mm/yr. Landlab runoff input `unverified` |
| L2 | River cutting: `E = K A^m S^n`, K from the rock at each cell. m = 0.5, n = 1 pinned. Hard rock wears slowly, soft rock fast | rock hardness, erosion rate | K cap, K base (N; ratio 30) | ranged. Hardness map and exponents pinned | Placeholders from `sandstone-erodibility-k`: cap 1e-8, base 3e-7, `unverified`. m, n from Whipple and Tucker 1999 via Harel 2016 summary |
| L3 | Hillslope creep: linear diffusion each step | none | D diffusivity (N) | ranged | Range 1e-7 to 1e-1 m²/yr compilations, Roering 1999 summary; `unverified` |
| L4 | Uplift: even rate plus Seed noise along the ridge direction. Layers rise with the land | uplift amount | uplift rate (N), along-ridge uplift noise (N, default 0) | noise, ranged | 1e-5 to 1e-4 m/yr Ward 2019; own arithmetic about 2e-5 from [R1][S3]. Both `unverified` |
| F1 | Cap slopes at the critical slope. Add scree at scarp feet and a sandy apron. Crop the ring | scree and outwash zone | critical slope (N), outwash gradient cap (N), scree amount (N, `unmeasured`) | ranged | Critical slope 0.6 to 1.4 compilations (summary); apron up to about 5% [A]; fan 20 to 50 m [B] |

Pinned run settings, not Seed: loop count and time step (placeholders until a timing test), exponents, step order.

## Skipped physics (author to confirm; all reasoning is mine, `unverified`)

| Left out | Reason |
|---|---|
| Flexure (crust bends under load) | Acts over tens of km, bigger than the Patch |
| Deposition (sediment fills valleys) | Not in the base stream-power recipe. Most likely to come back if valley floors look wrong |
| Lakes | Hollows are filled so water always drains |
| Dykes and sills | Too thin for the grid size |

## Handed on

**Dial list for `schemas-extend`.** Existing: bearing, intensity, dome count, position, radius, height. New: layer thickness, fold amplitude, fold wavelength, granite share, start noise amplitude, ring width, rainfall, K cap, K base (or hard-to-soft ratio), D, uplift rate, along-ridge uplift noise, critical slope, outwash gradient cap, scree amount, loop count, time step. The pilot's `x-read-by` numbers 1 to 7 map to the S/L/F labels here and need remapping.

**To `editor-module`:** how the C++ port stores the rock stack (3D texture, point cloud or PCG points) is open.

**To `calibration-method`:** rainfall and K act together in stream power, so heights alone may not tell them apart (my reasoning, `unverified`).

## Open questions (none guessed)

- Granite K. Stock and Montgomery 1999 give granite a low K (hard to erode), yet Grampians granite forms low ground [V1][B]. Placeholder until measured.
- Granite size. A search summary of archived VRO pages gives the Victoria Valley body as about 20 x 11 km and "granitic intrusions at Mt William". Not read in full, `unverified`; follow-up needed. Other granite distributions (formation rules or noise) are to be investigated later.
- Numeric ranges for the squeeze bearing, layer thickness, fold dials, scree amount, ring width and start noise: `unmeasured`.
- Loop count and time step: need a timing test.
- Whether Landlab's runoff input handles rain as designed: check in the installed version.
- Inflow by buffer ring is my design, not from the research.

## Decisions (author, 2026-11-18)

- Window A is a rough guide to the terrain kind, not a map to copy.
- Rock map is a 3D stack built before the loop; storage form deferred.
- Granite starts as one body with an edge; revisit distributions later.
- Buffer ring for inflow; all outer edges are outlets.
- Rain is a dial, default from research; equal on every cell.
- Loop count and step pinned. Labels S/L/F.
- Uplift even, plus noise along the ridge direction with intensity dial default 0.
- Start surface flat plus noise; intensity is a range so big hills are allowed.
- Layers rise with the land; folding is a default-off wave; creep in the loop, slope cap at the finish.
- Skip flexure, deposition and lakes (to confirm).

## Sources

IDs as in `forces-to-fields` Sources table; Ward 2019, Stock and Montgomery 1999, Roering 1999, Harel 2016 and Landlab as in `landscape-evolution-models`; sandstone K as in `sandstone-erodibility-k`. Licences and `unverified` marks are carried over from those docs. VRO granite pages: `soilhealth.ccmaknowledgebase.vic.gov.au/vro_archive/glenregn_clean/pages/glenelg_lra_lud_grampians_granite.html`, search summary only, licence `unverified`.
