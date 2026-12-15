# Is there a natural structure? Skeleton → profile → forms → texture → water

> **Old engine, kept as reference (2026-12-11, clean-harness ticket 20).** This describes route C or an earlier M03 route, which is frozen: no more form tries under it (ruling 39). It is not instructions. The objective is `.scratch/clean-harness/assets/02-objective.md`; the next method comes from the comparison step. Read it to compare against the old engine.

**Summary.**
- Yes. The code already runs in this order, from big to small. But the order is only written down by file (macro, quilt, generator; ARCHITECTURE §1). Inside `macro.py` the tiers are mixed together.
- Five tiers: **skeleton** (where things are and how high) → **profile** (the shape between those points) → **named forms** (gorges, gullies, creek) → **real texture** (quilt) → **water and export**.
- Each tier should only refine what the tier above sets. A lower tier can't fix a fault in a higher one; it can only hide it.
- That is what happened with the west side. Its base level is a skeleton fact that was never declared. It sits inside the "floor" (apron plus valley slope, a profile detail). Weeks of tuning went into profile dials (dip power, scarp angle, flank ease, blur) to fix a skeleton gap (`m03-west-base-level.md`).
- Proposal: name the tiers in ARCHITECTURE and give each tier its own C3 measure. Sign off the tiers top-down: skeleton before profile, profile before forms.

```mermaid
flowchart TD
  R["Seed + recipe dials"] --> T1
  T1["1 SKELETON<br/>strike, crest line, crest heights and peaks,<br/>base levels (east valley; west missing), relief"]
  T1 -->|"heights at fixed points"| T2["2 PROFILE<br/>dip slope, scarp face, apron,<br/>east upland, outliers"]
  T2 -->|"smooth surface over 250 m"| T3["3 NAMED FORMS (§2.1)<br/>crisp lip, gorges, west gullies,<br/>trough and creek, bed steps, SE spurs"]
  T3 -->|"10 m macro grid"| T4["4 REAL TEXTURE<br/>quilt: Vicmap detail under 250 m (frozen)"]
  T4 -->|"10 m to 4 m"| T5["5 WATER AND EXPORT<br/>rills, 4-6 m pit breaching, PNG and masks"]
```

Simplified: arrows show what each tier hands down. Some links go sideways today (see "Where it leaks").

| Tier | Decides | Code today | Its C3 measure (sign-off) |
|---|---|---|---|
| 1 Skeleton | Where the crest runs, how high it is per third, the peaks and saddles, **the low ground on each side** | `_structure`, `_lobes` (`macro.py:157-280`) | Crest line and bearing; crest height per third; lowest ground west and east (**new**); crest rise-and-fall |
| 2 Profile | The cross-section between crest and low ground: dip slope, face, apron | `macro_parts` dip and `_scarp` (`:176-198`, `:363-368`), floor and apron in `_structure` (`:262-276`), `_outliers` | Profile bands per third (T1 in today's plan) |
| 3 Named forms | Shapes under 250 m that the author approved one by one | gorges and blur in `macro_parts` (`:370-381`), `_post` (`:310-347`) | West rings, gully count and spacing, gorge walls |
| 4 Real texture | Real detail under 250 m | `quilt.py` (frozen) | Gate Part A (texture, orientation-free) |
| 5 Water and export | Drainage and files | `generator.hybrid_parts`, `export` | Pit count, Unreal readback |

## Where it leaks today
1. **The skeleton is not its own step.** Base levels are worked out inside the floor/apron code (tier 2). The east base has a dial (`floor_elevation_m`); the west has none, so nobody saw it was missing.
2. **One flat dial list.** `GrampiansRecipe` mixes tiers: `crest_elevation_m` (skeleton) sits beside `creek_depth_m` (forms). Nothing tells you which dials can move which measures.
3. **Sideways links.** The crisp band that keeps the lip sharp (tier 3) is built from the east cliff mask (tier 2) only. That is why a west steep top would get blurred away. Flank ease tied the face angle (tier 2) to the saddles (tier 1). That is allowed, because it reads from above, but it hid the 30°-to-24° loss.
4. **Gates check the result, not the tier.** "One landform per run" (§5) doesn't say which tier goes first, so profile runs went ahead while the skeleton was unchecked.

## So what for the Patch
- The rule: **work top-down.** A tier is tuned only after the tier above passes its own C3 measure. A fault is fixed in the tier that owns it. If a measure at tier N fails, check the tiers above it first.
- Next step under this rule: tier 1 gets the west base level and a "lowest ground both sides" measure. Then tier 2 (the profile bands and the steep top), then A2.
- Cost: a small refactor. `_structure` returns the skeleton as named arrays (crest line, crest height, base level west and east), and the recipe dials are grouped by tier with comments. No change to quilt or the frozen measures.
- `unverified`: whether any other skeleton fact is missing. A skeleton census against C3 (crest, saddles, both base levels, the east ridge) would answer it in one pass.
