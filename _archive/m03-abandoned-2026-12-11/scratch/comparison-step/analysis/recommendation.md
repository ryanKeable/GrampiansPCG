# Engine shape: the recommendation (nothing built; the author decides)

**Recommended: a layered engine of feature lines, not one model.**

| Layer | What it makes | Seed varies (02's "varies" list) | From |
|---|---|---|---|
| 1. Lines | A crest line, with peaks and saddles placed irregularly along it and the summit near the north. A separate valley line at its own bearing, pulling away from the crest northward, with S-bends. The off-Patch east range | Where the crest runs and bends, where the peaks, saddles and summit sit, the creek's bends, the valley's width | 04 rows "crest", "valley"; lesson 6 |
| 2. Sweeps | The cuesta cross-section (dip slope, cliff, apron, east rise) swept along the crest line. Its shape strengths are drawn inside the neighbours' range. The apron's width is set by the cliff above it | Shape strengths within the neighbours' range | 04's D1; failure 22 (size from the Seed's own ground) |
| 3. Placed shapes | Dip valleys (minimum gap, splayed), the knob ridge, the spur tips. Each one is soft and single, sized by prominence | Spacing, splay, length; where the ridge sits; which spur tips enter | Lessons 6, 7; failures 16, 22 |
| 4. Texture | Small detail not picked from the shape (spectrum-matched noise, or a quilt keyed only to Seed and position) | Its own stream | 04's texture check; failures 13-15 (against: failure 20, below) |
| 5. Finish | Upsample, trunk rills, pit breaching (route C's, kept) | none | 03's "Keep" row |

**How Seeds vary:** each layer has its own named stream, and a Seed moves positions within the spread in C3, its ring and C5, never the kinds (02, Q2 b).

**What it changes about "a form": yes, it reopens it.** A form today is a shape stamped on the shared macro and judged in its own box. Here the build units are a line, a sweep, a placed shape or the texture. A line spans the whole Patch, so "a form gets only its box" can't hold for layer 1.

**The case against:**
- The crest breaking into peaks is untested in any engine. Layer 1 is form 6's shape again, and the one test of it (P1) wasn't run. Building layer 1 is a seventh go at that shape, under a new process; ruling 39 makes that the author's call.
- "Low rank is cheap" (04): the sweep can express C3, but nothing shows a Seed's random draw will look like C3.
- Noise texture may lose what the quilt gave: "C3's blotchiness is shape at 100-300 m" (failure 20). That band sits between layers 3 and 4, and no layer here owns it.
- C3's drainage is fully joined. Composition leaves hollows, and pit breaching only handles 4-6 m.
- Route C already passed forms 1-5. A new engine has to earn those passes again; the old passes don't carry over.
- One model (StyleDEM) was tested after the licence ruling: from its code alone it lost the cliff and the dip valleys, and the version that kept them was a near copy of C3. That counts against a single model as the engine. It is one model and one test, though.

**What the generator-layout card would need:**
- "A form gets only its box" (its T1-T6 list) redefined: a line owns its own term over the Patch, and a placed shape owns its footprint. The locality check becomes "a change to one item changes only that item's term".
- "One random stream per form keyed by name": becomes one stream per line, sweep, placed shape and texture.
- A composition rule, written down: how the terms add (order, and what reads what). The texture reads no shape. Placed shapes read the lines only for position.
- "Failed methods deleted": the forces strata lookup is the only failed-route code the old engine runs. The new one doesn't need it.
- The learned-model line (torch in the Seed ban) only if the author lifts test 16's licence stop.
