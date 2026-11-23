# Can noise, layers and masks place hard and weak rock? (relief part 6)

Written 2026-11-20 in answer to the author's question.

## Summary

- **Yes, and the generator already does it, in three layers.** Hardness (how fast rock wears away; hard = 1, soft = 0.25) is decided per cell by: (1) the tilted rock stack from `Tools/forces` (hard sandstone, soft Silverband, hard sandstone), (2) weak zones drawn with ridged Perlin noise, and (3) masks that say where each layer may act (a fade near the crest; the east upland block).
- **Terrain tools work the same way.** World Machine has a hardness mask, Houdini a per-cell erodability mask and a strata (rock-layer) ramp, and Gaea's Stratify breaks rock layers in local zones (procgen-relief research, `Resources/Docs/Research/m03-terrain-modelling-2026-11-11--procgen-relief-methods.md`).
- **The rule that matters: structure first, noise second.** Big rock patterns come from geology (tilted layers, joints, faults). Noise only varies them locally. Pure random hard and soft blobs would make a lumpy hill, not a cuesta (a ridge with a gentle back slope and a steep cliff face).
- **The gap noise could fill:** the rock stack is one east-west slice copied north, so the rock never changes along the ridge (research gap D). A slow noise on layer thickness would vary it, and that is the rock-side version of the cliff-share drift we just agreed.
- **So what for the Patch:** hard and weak rock decide where erosion cuts valleys, where cliffs stand and where bays form. Every new noise layer needs a cited source and must change a landform you can see.

## How hardness is built today

```mermaid
flowchart LR
  S["1 Rock stack: tilted hard / soft / hard layers (Tools/forces)"] -->|"hard or soft per cell, read at its height"| H["Hardness map"]
  J["2 Weak zones: ridged Perlin noise lines across the crest"] -->|"cut by the threshold joint_cut"| M1["Mask: fade 1.2 km west, 0.5 km east of the crest"]
  M1 -->|"set to soft"| H
  U["3 East upland block and remnant hill"] -->|"mask: set to hard"| H
  H -->|"how fast rivers cut"| E["Erosion pass"]
  H -->|"how steep rubble can rest (talus angle)"| E
```

Simplified: the tors (rock stacks on the crest) also use a noise, cell noise, but they shape the surface, not the hardness.

## Kinds of noise and the rock pattern each could make

| Noise | What it looks like | Rock pattern it could stand for | In the generator? |
|---|---|---|---|
| Perlin, smooth (layers of random bumps) | soft hills and hollows | layer thickness changing along the ridge; patchy hardness inside one layer | crest wander only (1-D) |
| Ridged Perlin | thin sharp lines that snake | joints and fracture zones (weak lines) | yes: weak zones |
| Cell (Worley) noise | polygons, like cracked mud | joint blocks: hard blocks with weak cracks between | yes: tors (surface only) |
| Domain warp (noise bending another noise) | stretched, swirled shapes | folded or wavy layer boundaries | yes: surface detail only |
| Threshold plus mask | yes/no zones with set edges | where a rule may act: only near the crest, only on the cap | yes: weak-zone fade, upland |

## Options, not decided

1. **Layer thickness drifts along the ridge** (smooth Perlin, 1-D). Gives the rock a north-south change, closing research gap D. It overlaps the agreed cliff-share drift: here the rock drives the cliff instead of a shape dial. Source for the idea: Gaea Stratify, layers that vary by zone. A thickness range for the Grampians is `unmeasured`.
2. **Soft joints inside the hard cap** (cell noise as hardness, not only as surface). Erosion would then cut bays where cracks run. The geology research says the sandstone "cracks along joints, drops blocks" [A][B]. Linking bays to joints in C3 is `unverified` (my test this session could not tell).
3. **Patchy hardness inside a layer** (smooth Perlin, 2-D). No source yet ties it to a landform you would see in C3. Under the "approximate, don't chase precision" rule it should stay out.
