# How the Grampians wore down, and which erosion method copies it

Written 2026-11-19 for the erosion card (`m03-terrain-modelling-2026-11-11--procgen-relief--erosion`). Answers the author's question: which erosion option is closest to how the Grampians formed, and does wind matter?

## Summary
- The Grampians are layers of hard sandstone with thin soft beds between them, laid down on a sea floor, then tilted and stacked by faults. Over a very long time, water wore away the soft beds faster than the hard ones. What is left is a row of ridges with a steep east face and a gentle west slope (a **cuesta**: a tilted hard layer over soft rock).
- So the main shaper is **water, over millions of years**: rivers cutting into rock, and the cliffs breaking off when the soft rock under them is worn away.
- **Wind is not a strong contributor to the ranges.** It moves sand on the plains to the north and west (dunes, and **lunettes**: crescent sand ridges beside lakes), but no source I found says it shapes the sandstone ridges. Leave it out.
- **Closest method:** the full research pipeline. Its **stream-power** step (rivers cut faster where there is more water and the bed is steeper) is the standard model for rivers cutting rock over millions of years. Its **hardness-aware slumping** step copies cliffs collapsing. The pipe and droplet methods copy storm runoff, which is quicker and shallower.
- **Risk:** stream power is the family that gave the straight, evenly spaced channels (comb) in round 2. The research suspects round 2's routing (all water sent to the single steepest neighbour) rather than the method itself; that is untested.

## Picture 1: the sequence (stages over time)

```mermaid
flowchart LR
  S1["1 Sea-floor sand and mud laid down (about 430 to 395 million years ago)"]
  S2["2 Layers folded, tilted west and stacked by thrust faults (date unverified)"]
  S3["3 Uplifted land wears away: soft beds go first, hard sandstone stays as ridges"]
  S4["4 Fast plateau erosion about 60 million years ago, very slow since about 50 million years ago (conference talk)"]
  S5["5 Today: rivers too small for their valleys, rare rockfall from east- and south-facing cliffs"]
  S1 -->|"buried and squeezed, so"| S2
  S2 -->|"hard and soft layers tilted to the surface, so"| S3
  S3 -->|"ridges and valleys set, then"| S4
  S4 -->|"slow wearing-back, so"| S5
```

Simplified: stages 3 and 4 overlap and ran for tens of millions of years each. Dates in stage 4 come from one conference talk.

## Picture 2: the cause-and-effect at one cliff

```mermaid
flowchart TD
  A["Hard sandstone cap over soft mudstone"] -->|"water and weathering wear the soft rock faster, so"| B["Soft rock under the cap is undercut"]
  B -->|"the cap loses support, so"| C["Blocks fall off the cliff edge"]
  C -->|"the cliff steps back but stays steep, because the cap is hard"| D["Cliff band and gentle back slope remain"]
```

The undercutting step comes from a study of sandstone over marl elsewhere, used as an analogue. It is not Grampians data.

## Which method copies which process

| Real process | How strong in the Grampians | Method that copies it | In which option |
|---|---|---|---|
| Rivers cutting rock over millions of years | Main shaper | Stream-power incision | Full research pipeline only |
| Cliff collapse from undercutting | Shapes the cliff band | Hardness-aware slumping (thermal) | All three options |
| Storm runoff carving gullies | Small-scale detail | Pipe model or droplets | All three options |
| Soil creeping downhill | Rounds slopes and crests | Slope smoothing (diffusion) | None yet (`unverified` whether needed) |
| Wind | Plains only, not the ridges | None | Left out |

## Sources
- Victorian Resources Online (archived), Wimmera land resources, geology section: the cuesta as the dominant landform, alternating hard and soft beds, rare rockfall on east- and south-facing scarps, thin soil on east-facing cliffs. https://soilhealth.ccmaknowledgebase.vic.gov.au/vro_archive/wimregn_clean/pages/wlra_geo2.2.html (Victorian Government; read through a search summary, not verbatim)
- Grampians land systems report: https://vro.agriculture.vic.gov.au/DPI/Vro/wimregn.nsf/pages/natres_landsystems_grampians_pdf/$FILE/grampians%20ranges%20ls.pdf (search summary only)
- Victorian government talk, 2025, on Permian and Paleocene-Eocene regolith (fast Paleocene plateau erosion, little since the Eocene, underfit rivers): https://resources.vic.gov.au/__data/assets/pdf_file/0004/1185304/Using-Permian-and-Paleocene-Eocene-Thermal-Maximum-regolith-to-constrain-uplift-history-and-landscape-evolution.pdf (conference presentation, not peer-reviewed; read through a search summary)
- Wimmera lunettes and dunes, wind erosion on plains: https://soilhealth.ccmaknowledgebase.vic.gov.au/vro_archive/wimregn_clean/pages/soil_landform_hindmarsh.html and https://soilhealth.ccmaknowledgebase.vic.gov.au/vro_archive/wimregn_clean/pages/soil_landform_big_desert_dense.html (search summaries)
- Ages of deposition (about 430 Ma, or about 395 Ma over about 50 Myr): book descriptions in search results, `unverified`; the sources disagree.
- No Grampians erosion rate was found. A cosmogenic rate from New South Wales (about 15 m per million years, Heimsath et al. 2001) is not Grampians data. https://researchportalplus.anu.edu.au/en/publications/late-quaternary-erosion-in-southeastern-australia-a-field-example/
- Methods: see `Resources/Docs/Research/m03-terrain-modelling-2026-11-11--procgen-relief-methods.md`.

`unverified`: everything above came from search summaries, not full reads. The process types are consistent across the sources. The dates and the 2025 talk's claims are not confirmed. The rule "approximate, don't chase precision" applies, so research stopped once each process type was cited.

## So what for the Patch
- **Terrain feature explained:** cuesta ridges, the cliff band and valley spacing all come from water acting on tilted hard and soft layers over a long time. Wind shapes none of them.
- **Generation rule it becomes:** erosion = stream-power valley cutting with hardness from `Tools/forces`, then hardness-aware slumping, then a short gully pass for detail. No wind step. Optional: a stronger early phase then a slow phase, to match stage 4 (placeholder, `unverified`).
