# Why the direct-ridges Patch doesn't look like C3 (2026-11-19)

## Summary

- Iteration 10 passes all 12 checker numbers, but its hillshade doesn't read as C3. I measured both fields on things the checker doesn't look at, and they differ in six ways.
- **The Patch is too regular.** Its crest line wanders 40 m from a straight line; C3's wanders 128 m. C3 also carries a high block in the north (877 m against 515 m in the south).
- **The Patch combs where C3 branches.** 61 % of the Patch's stream cells run east-west, against 33 % in C3. That gives rows of parallel rills, not a few branching valleys.
- **The Patch has no laid-down ground.** C3 has truly flat floors (a tenth of its cells are under 1.9°; in the Patch they are under 4.9°), and its floors are smoother (5.4 m against 8.4 m of bumps).
- **The Patch is one smooth layer.** C3 shows up to 3 small ridges on one east-west line, crags at the crest, and more knobbly 50-200 m texture (3 times more, relative to its big shapes).
- **Proposed geological causes:** layers of hard and soft rock, fault blocks, cliffs falling back as rock falls, sand and gravel filling the valleys, and a long, slow drainage history. My model draws one smooth shape and only ever cuts, never fills. So it has none of these processes.
- **Why the numbers still passed:** the 12 attributes are medians and totals. They can't see pattern (parallel against branching), change along the ridge, or deposition. It is the same trap as `m03-research-to-model-drift.md`: fitting the end-state numbers without the processes.
- **So what for the Patch:** the next version needs layering, deposition and blocks as rules, plus checker attributes for the pattern, not more dial tuning.

## What differs, measured

Both fields at 20 m, measured by `diff.py` (scratch script, 2026-11-19), on iteration 10 (`Tools/data/ridges_out/best/`) and C3.

| What you see | C3 | Patch | Measure |
|---|---|---|---|
| Crest line bends and jogs | 128 m | 40 m | spread of the main crest about a straight line |
| Crest height changes along the ridge (north / middle / south) | 877 / 615 / 515 m | 688 / 679 / 528 m | mean crest height in each third |
| Secondary ridges and benches on the dip slope | 1 to 3 per line | 1 to 2 per line | crests over 15 m prominence on 6 east-west lines |
| Truly flat ground | 1.9° | 4.9° | slope of the flattest tenth of cells |
| Smooth floors | 5.4 m | 8.4 m | bumps on low ground (height minus its 300 m average) |
| Steep ground | 10 % | 16 % | cells steeper than 30° |
| Crags and knobs | 0.00087 | 0.00029 | power at 50-200 m over power at 200-1000 m |
| Parallel comb drainage | 33 % | 61 % | stream cells running within 22.5° of east-west |
| Streams on the floor | 83 % | 96 % | stream cells below median height |

Similar in both: stream cell count (1430 against 1553) and crest-top width (200 m against 140 m), which is partly why the checker passed.

## Causes, as a chain

```mermaid
flowchart LR
  L["Hard and soft layers"] -->|"so hard beds stand up"| B["Benches, second ridges, crags"]
  F["Fault blocks and folds"] -->|"so each block has its own height and line"| J["Crest bends, high north block"]
  R["Cliff rock fall"] -->|"so the cliff retreats and drops rock"| S["Scree and a broad smooth foot"]
  S -->|"washed out as"| A["Sand apron, under 5% slope"]
  A -->|"so valleys fill"| FL["Flat, smooth floors"]
  T["Long drainage history"] -->|"so streams join and follow soft rock"| D["Few branching valleys"]
  M["Model: one drawn shape, one K, cuts only, D8 grid"] -->|"has none of the above, so"| P["Patch: straight, combed, rough floors"]
```

Simplified: each process is shown with one effect; in reality they overlap (rock fall and layering both make the crags).

## Each cause in turn

| Cause | What it does to C3 | Why the Patch lacks it | Source |
|---|---|---|---|
| **Hard and soft layers** | Hard sandstone beds stand up as the crest crags and as small ridges and benches down the dip slope; soft beds wear into the gaps between them | The brief asked for one K and no rock lookup, and I drew a single smooth cross-section | geology row "Hard and soft layers" [A][B]. That *these* benches are separate beds: `unverified` |
| **Fault blocks and folds** | The crest bends, jogs and changes height block by block; the north end stands about 360 m above the south | I gave the crest a smooth random wander (200 m) and a straight-line fall south | geology rows "Tilt varies by fault block" [H] and "Fault stacking" [B]. That the north block in C3 is a separate fault block or a dome: `unverified` |
| **Cliff rock fall** | The east face goes back as rock falls, leaving crags on top and a broad, smooth, concave foot of scree below (C3's cliff-plus-foot is 840 m wide) | My erosion only cuts by streams and creep; nothing falls or piles up. The drawn foot is 40 m high | geology row "Cliff rock fall" [H]; landform E7 scree (`elements.md`, deferred to the fine-detail pass) |
| **Sand apron and valley fill** | Sand and gravel washed off the ranges fill the valleys, making flat smooth floors | Landlab's FastscapeEroder only removes material, so every valley floor gets cut into rills instead of filled | geology row "Outwash", apron up to about 5% slope [A]. That C3's floor is fill and not just soft rock: `unverified` |
| **Long drainage history** | Over a long time streams join into a few branching valleys that follow soft rock and faults | A short run (0.7 Myr of tuning time) on even noise: every bump starts its own rill, and D8 routing (water sent to one of 8 neighbours) on a slope facing due west draws them as straight parallel lines along the grid | geology row "Water erosion" [B]. The D8 grid effect is a model cause, not geology |
| **Fracturing** | Parts of the dip slope are smooth, parts cut up, parts covered in loose rock | One roughness everywhere, scaled only by slope | geology row "Fracturing" [A] (moved to rock-materials work, `elements.md` G3) |

Source letters are those in `Resources/Docs/Research/m02-research-phase-2026-11-11--grampians-geology.md`, "So what for the Patch".

## Why the checker passed anyway

The 12 attributes are medians, totals and one direction. A comb of parallel rills and a few branching valleys can have the same stream length per km². A straight ridge and a bent one can have the same mean direction. Rough floors and smooth floors can share a median slope under 8°. Tuning found a setting that hits every median without any of the shapes behind them. That is the trap the 2026-11-19 trace rule in `CLAUDE.md` was written for.

## So what for the Patch

- **Terrain features:** crags and benches (layers), bent crest lines and stepped heights (blocks), a broad scree foot and flat floors (rock fall and fill), branching drainage (history).
- **Rules they would become** (candidates, not decided):
  1. A layered rock column with hard and soft beds, eroded with K by rock.
  2. Crest blocks with their own offsets and heights.
  3. A fill step that lets valleys collect sediment.
  4. Scree below steep faces.
  5. Multi-direction flow routing, or ridges not lined up with the grid, to break the comb.
- **Checker gaps:** add attributes that see pattern:
  1. Share of streams parallel to each other.
  2. Crest-line wander.
  3. Share of flat ground.
  4. Crest height along the ridge.
- Rules 1 and 3 are where the parked geology simulator (cards 18 and 19) was heading. Whether to go back to it, or draw these features directly, is the author's call.

## Will the missing processes fix the comb? (tested 2026-11-19)

Two experiments, numbers only, Seed 42, the iteration 10 erosion settings:

| Test | Stream cells within 22.5° of the dip direction | Reading |
|---|---|---|
| C3 as it is | 33 % | the real network branches |
| C3 eroded by our settings (same D8 routing, K, creep, time) | 35 % | the erosion method doesn't make a comb on a surface with structure |
| Patch, ridges at 4.7° (dip faces due west, along a grid axis) | 61 % (61 % of all stream cells point due east-west) | comb, drawn as dead-straight grid rows |
| Patch, ridges turned to 35° | 28 % (36 % point E-W and 28 % point SE-NW, the two grid directions either side of the dip) | still parallel, but zigzagging between grid directions |

- **Parallel rills come from the surface**, not the eroder: a long, smooth slope that faces one way everywhere and has the same small bumps everywhere. Hard and soft groups, folds and thrusts break that up, so they address most of it.
- **The grid only sharpens the look.** D8 routing allows 8 directions. When the slope faces exactly along one (C3's strike is 4.7°, so the dip faces almost due west), each rill is a dead-straight row. Otherwise the rills zigzag. Wherever the new surface still has a long, smooth, uniform slope, the comb will come back.
- **No multi-direction fix with this eroder:** Landlab 2.11's FastscapeEroder refuses route-to-multiple flow directors (message in its source). Whether other Landlab erosion components accept them: `unverified`.

## Not done

- No cross-section sketch: this session's image-read limit is used up, so an SVG couldn't be render-checked. The measured table stands in for it.
- Numbers come from one Seed (42) and one window (C3).
