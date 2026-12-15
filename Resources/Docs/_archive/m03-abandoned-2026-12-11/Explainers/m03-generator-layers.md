# How the generator builds and layers each feature of the Patch (2026-12-02)

> **Old engine, kept as reference (2026-12-11, clean-harness ticket 20).** This describes route C or an earlier M03 route, which is frozen: no more form tries under it (ruling 39). It is not instructions. The objective is `.scratch/clean-harness/assets/02-objective.md`; the next method comes from the comparison step. Read it to compare against the old engine.

**Summary.**
- The Patch is built in three layers. Each later layer adds to what the earlier one made:
  - **macro**: the large shapes at 10 m, with no real elevation data;
  - **quilt**: 4-250 m detail copied from real Vicmap tiles;
  - **generator**: upsamples to 4 m, cuts the creek rills and opens the small pits.
- Every landform lives in macro. It is built either before the 120 m blur (broad shapes) or after it (crisp named forms).
- The quilt picks each detail patch by matching the shape it is laid on. A small macro change can therefore swap picks across the whole Patch. Since R1, each form has worked around this by hiding its change from the quilt: the "old pick".
- That workaround is now 5 dials deep, with 3 extra local picks blended in. It is a hack that keeps growing (verdict below).
- Simplified: the cycles, lobes, warp, scarp and bench maths are folded into single boxes.

## The pipeline, feature by feature

```mermaid
flowchart TD
  S[Seed + recipe dials] --> ST

  subgraph M["macro.py: 10 m grid, no real data"]
    ST["_structure: warp, strata, main crest + lobes,<br/>scarp face, dip slope, thalweg line,<br/>east range + SE spur tongues (form 1)"]
    ST -->|"120 m blur<br/>(scarp, outliers exempt)"| BL[blurred base]
    BL --> PO["_post: trough + creek, apron steps,<br/>west gullies / dip valleys (form 3),<br/>dip reach + west lowland (form 4),<br/>spur sharpening, east hill (form 5)"]
  end

  PO -->|"full macro: z10"| ADD
  S -.->|"same Seed"| OLD

  subgraph Q["quilt.py: frozen, real Vicmap detail"]
    OLD["old macro: form dials off<br/>(straight thalweg, no east range,<br/>no valleys, no reach, no hill)"] --> PK["pick patches that match<br/>old macro's slope"]
    PK -->|"detail = quilt - old"| D0[base detail]
    D0 --> BLD["local re-picks blended in:<br/>west slope (form 4), hill (form 5);<br/>valley floors calmed (form 3)"]
  end

  BLD -->|"detail added"| ADD[macro + detail]

  subgraph G["generator.py: 4 m"]
    ADD -->|"cubic upsample"| UP[1001 x 1001 grid]
    UP --> RI["rills on the floor trunk only (form 2a)"]
    RI --> BR["breach pits 4-6 m deep"]
    BR --> EX["export: 16-bit heightmap + PCG masks"]
  end
```

| Feature on the Patch (reading #) | Built in | Step |
|---|---|---|
| Main ridge and crest (1), summit (2) | macro | `_structure`, before blur |
| Cliff (3), bench (9) | macro | `_scarp`, kept crisp past the blur |
| Apron (4), its bed steps | macro | `_structure` + `_post` |
| Floor (5), creek (6) | macro trough + generator rills | `_post`, `_rills` |
| Dip slope (7), west lowland (10) | macro | `_west_reach`, `_dip_width` |
| Dip valleys (8) | macro | `_dip_valleys` in `_post` |
| Hill (11) | macro | `_east_hill` in `_post` (form 5, in progress) |
| East rise (12), SE spurs (13) | macro | `_structure` east range, `_east_spurs` |
| Everything's 4-250 m texture | quilt | the pick + local re-picks |

## Is the "old pick" a hack? Yes

**What it is.** The quilt chooses each real-data patch by how well it fits the shape underneath. Change one valley, and the choice can cascade: the whole Patch's texture reshuffles (the W1 lesson). So `generator.hybrid_parts` builds a second macro, with every new form switched off, and picks the texture from that. The texture is then laid on the real macro.

**Why it smells:**
- It grows by one dial per form. `old` now switches off 5 forms. Each form whose ground needs texture to match then adds its own extra quilt run and blend: the west slope (form 4) and the hill (form 5, try 2). Form 3's floor calm is a third patch on top.
- The texture no longer belongs to the ground it lies on. The old pick saw a flat apron where form 4's slope now is, which gave a smooth ramp, and it saw no hill, which gave a smooth dome. Each fault was fixed with another local pick.
- Every run builds the macro 3-5 times.

**Root cause.** The quilt's choices depend on the whole input. A good tiler should be *local*: changing a shape in one place should only re-pick the patches it touches.

**Common route.** Texture synthesis for terrain usually keys each tile's pick to the Seed plus that tile's own position and a coarse ground class (for example floor, slope, cliff or crest), not to the exact heights of its neighbours. A change then only re-picks the tiles whose class changed. Detail is scaled by the true local slope after the pick, so a hill or a valley gets matching texture with no special case.

**Cost of fixing.** `quilt.py` is frozen (ARCHITECTURE §3.4, author sign-off needed). Changing the pick changes every Seed's texture once, so forms 1-4's visual passes would need a re-gate. That fix is the author's call; it is not part of the form 5 loop.
