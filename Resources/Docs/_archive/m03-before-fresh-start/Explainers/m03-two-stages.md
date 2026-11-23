# The research's three stages against what our sim does

**Summary.** The research tells the story in three stages. (1) **Base:** flat-lying layers of sandstone, siltstone, mudstone and some conglomerate, laid down by rivers (the Grampians Group). (2) **Forces:** compression from the east crumples, folds and thrust-faults those layers, shoving them up and westward into a mountain belt. (3) **Erosion:** rain and wind wear the belt down over a very long time. Our sim skips the process in stage 2. It starts from layers that are *already tilted* by a formula, under a *flat* ground surface, with no folding (the dial was off), no thrust faults and no raised mountain belt. All relief then comes from erosion of an even, steady uplift. So the author is right: the model does not follow the research's sequence.

**Correction (same day):** "raise the ground" may be wrong. The research records that today's uplift is late and small, and the old belt was likely worn away long before; see `m03-research-to-model-drift.md`, "A nuance the research adds".

**So what for the Patch:** the forces stage should deform the layers (thrusts, folds, tilt) before erosion starts; whether it should also raise the ground is open. That is a modelling change to stage 2 of the story, separate from the question of how to make erosion fast.

```mermaid
flowchart TB
  subgraph RES["Research (M02 + author's source)"]
    R1["1 Base: flat river-laid layers"] -->|"compression from the east"| R2["2 Forces: fold + thrust, layers stacked, ground raised into a belt"]
    R2 -->|"rain and wind, very long time"| R3["3 Erosion: soft rock removed, hard sandstone left as ridges"]
  end
  subgraph SIM["Our sim today"]
    S1["Layers already tilted by a formula, flat ground"] -->|"no deformation step"| S2["Even uplift added every step"]
    S2 -->|"same loop"| S3["River erosion + creep"]
  end
  R1 -.->|"missing: flat start of layers"| S1
  R2 -.->|"missing: fold, thrust, raised belt"| S2
  R3 -.->|"matches in kind"| S3
```

Simplified: granite, scree and the outwash apron are left out of both columns.

## Gaps, one by one

| Research says | Sim does | Gap |
|---|---|---|
| Layers start flat | Layers start tilted (formula) | No base stage |
| Compression from the east | Squeeze bearing 90 sets tilt direction only | Direction right, process missing |
| Layers folded | Fold dial exists, off in recent runs | Folding not used |
| Thrust faults stack slices westward | None | Missing |
| Ground thrust up into a belt | Ground flat; even uplift during erosion | Relief source differs |
| Long erosion | Uplift + river erosion + creep, 10 Myr | Same kind; time span is a stand-in |

## Source caveats (`unverified` until checked)

- The quoted passage is a video transcript, which the M02 geology doc lists as source [H], "pointer only, no cited sources". The project's real-data rule needs a citable source (for example Geological Survey of Victoria) before it becomes a generation rule.
- The transcript's "Currian" is probably "Silurian", and "Lachlanderogyny" the Lachlan Orogen. Its "thousands of years" of erosion is very likely far longer, as the Lachlan deformation is hundreds of millions of years old.
