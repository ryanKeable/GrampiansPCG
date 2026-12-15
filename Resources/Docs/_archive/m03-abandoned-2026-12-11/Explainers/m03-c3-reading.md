# C3 and its ring: the reference reading (2026-11-30)

> **Superseded reading (2026-12-11, clean-harness ticket 20).** Ticket 02 checked the C3 reading on the DEM and found errors in kind (the "flat floor" is a valley pitching south whose sides meet at an S-shaped creek; also the "rounded hill" and the "west lowland"). Use the corrected keeps list in `.scratch/clean-harness/assets/02-objective.md`. This doc is history, not a checklist. Shapes 4, 5, 6, 10 and 11 are the ones the DEM contradicts (02's table, row R1).

**Summary.** This is what the real terrain in C3 looks like, shape by shape, read from plain hillshades of the Vicmap 10 m DEM. It is the checklist a reviewer uses to judge a generated Patch.
- C3 is cut by one long ridge running NNE, about a quarter of the way in from the west. Its east side is a cliff; its west side is a long gentle slope (a **dip slope**: the slope that follows the tilt of the rock layers).
- The crest climbs from ~550 m in the south to 913 m near the north edge, with dips (saddles) along the way.
- Below the cliff, a smooth apron of debris slopes down east to a flat valley floor, 0.5-1.2 km wide (narrowest in the north), that runs NNE and drains south.
- East of the floor: one rounded hill tied to the eastern range, a gentle rise, and in the SE corner the lumpy tips of spurs from a big range east of C3.
- The ridge, cliff, floor and eastern range all carry on into the neighbouring cells. Only the hill and some dip-slope details are small enough to sit wholly inside C3.
- Real repeats are irregular: valley spacing on the dip slope runs 500-900 m, lengths vary 3x, directions splay. Evenly spaced, parallel, same-length repeats are a generator tell.
- Everything listed is still visible at 20 m blur unless the entry says otherwise. Positions are by eye, ±200 m.

![C3 numbered](../Visuals/m03-reading/c3_annotated.jpg)

![C3 ring, neighbour structures lettered](../Visuals/m03-reading/ring_3x3_annotated.jpg)

Judging pictures (plain, no overlays): [ring 12x12 km](../Visuals/m03-reading/ring_3x3_plain.jpg), [C3 10 m](../Visuals/m03-reading/c3_10m_plain.jpg), [C3 20 m block mean](../Visuals/m03-reading/c3_20m_plain.jpg).
Position pictures: [ring, 50 m contours](../Visuals/m03-reading/ring_3x3_grid.jpg), [C3, 25 m contours](../Visuals/m03-reading/c3_10m_grid.jpg), comparison windows [C2](../Visuals/m03-reading/c2_grid.jpg), [C4](../Visuals/m03-reading/c4_grid.jpg), [C5](../Visuals/m03-reading/c5_grid.jpg), [C6](../Visuals/m03-reading/c6_grid.jpg).
Scripts: `Visuals/m03-reading/pictures.py`, `measures.py` (crest, cliff, floor and valley numbers quoted below), `annotate.py`.

Frame: Patch metres, origin C3 SW corner, x east, y north. Boxes are `x0,y0,x1,y1`. Bearings 0 = north. Heights from the DEM; positions ±200 m by eye. Comparison boxes are in that window's own metres from its SW corner.

## Names

Place names are `unverified`. The research doc `Research/m03-se-eastern-slopes-2026-11-30.md` maps the crest rock as Serra Sandstone and infers the eastern range is the Mount William Range; it found no map label at C3. I use plain names below.

## The shapes

**1. Main ridge (cuesta crest).** A cuesta is a ridge with a gentle slope on one side and a cliff on the other.
- Where: `900,0,2100,4000`. Crest line x≈1030 (south) → 1350 (y 2300-3000) → leaves the north edge at x≈1500-2100.
- Size: ~4 km long in C3, crest band 200-400 m wide.
- Plan: linear, gently curved; bearing ~5° in the south, ~15° mid, bends to ~40° in the last 500 m north.
- Steep side: east (cliff, 3). West is gentle (7).
- Height: crest 460-913 m. Not a smooth climb: saddles at y≈600 (462 m), y≈1000-1070 (487-507 m) and y≈2100 (567-572 m at x≈1300, where the crest jogs east; ~50 m below the crest either side); crest knobs at (1030,270) 581 m and (1170,1790) 639 m.
- Outside the Patch: yes. Ring letter A. One ridge runs through all three cells of the middle column: south of C3 at x≈0.8-1.1 km, crest 510-600 m; north at x≈2.1-2.7 km, crest 770-830 m.
- At 20 m: obvious.
- Compare: C5 `2300,0,3000,2800` (the same ridge 8 km further north, crest 830-990 m; north of y≈3000 the C5 crest swings west to x≈1850-2000, so the box stops at 2800; same structure, so it widens bands only a little).

**2. Summit block.**
- Where: `1000,3200,1700,3900`. Highest point 913 m at (1330,3450).
- Size: ~700 x 700 m above 750 m, including a western shoulder of 806-848 m at (1000-1100, 3700-3800).
- Plan: rounded-blocky; ragged bluffs around the top.
- Steep side: east and north-east (cliff faces), plus a notch on its north.
- Height: ~800-913 m.
- Outside the Patch: part of A; the crest drops to ~750 m at the north edge, then rises again to ~820 m 400 m north of C3.
- At 20 m: visible as the darkest, roughest patch.
- Compare: none.

**3. East cliff (escarpment).**
- Where: a band 150-400 m wide along the east side of 1: `1050,0,2100,4000`.
- Size: ~4 km long. Drop ~100 m in the south to ~250 m in the north (e.g. 842 → 600 m over 500 m at y 3200).
- Plan: linear, ragged. In the north half (y 2300-3700) it is broken into buttresses and gullies at irregular 150-300 m spacing; the south half is smoother and lower.
- Steep side: faces ESE. Slopes over 35° are common here.
- Height: 450-900 m at the top, 330-600 m at the foot.
- Outside the Patch: yes, A; continuous N and S through the ring.
- At 20 m: visible; buttress rhythm still visible in the north half, softer.
- Compare: C5 `2500,0,3000,2800` (the same cliff further north, valid for y 0-2800 only; median slope 27° vs C3's cliff band 21°).

**4. Footslope apron.**
- Where: `1300,0,3000,4000`, between the cliff foot and the floor.
- Size: a wedge, ~300 m wide in the south, ~1,100 m wide in the north.
- Plan: linear wedge; its east edge is a lobed, scalloped toe line running NNE.
- Steep side: none; even east-facing slope ~7-10° (e.g. 545 → 363 m over 1.1 km at y 3200).
- Height: 360-600 m.
- Fine straight lines running ~30° cross it: they could be bedding, fences or tracks (`unverified`).
- At 20 m: the lines fade out; the apron's tone band and toe line stay visible.
- Outside the Patch: yes, A; the apron runs along the cliff foot in the north and south cells.
- Compare: none. C5's slope below the cliff is twice as steep (median 17°), so it is not the same kind.

**5. Valley floor.**
- Where: `1700,0,3300,4000`. Axis bearing ~17°.
- Size: 0.5-1.2 km wide (ground within 15 m of the row's lowest point): 760-1,000 m at y 200-1800, narrowest 520-680 m at y 2200-3800. North of y≈2200 the east rise (12) merges with it, which makes it look wider. 4 km long in C3.
- Plan: linear strip, narrowing north.
- Steep side: none (mostly under 3°). ~20% of C3 is under 3° and below 400 m.
- Height: 317 m (south edge) to 375 m (north edge); drains south.
- Fine branching rills come off the east side onto the floor.
- At 20 m: the floor is obvious; the rills are faint.
- Outside the Patch: yes, ring letter B; the same floor runs the full 12 km of the ring, between ridge A and range C.
- Compare: C2 `1500,0,4000,1000` (flat lowland below an escarpment, 258-358 m, median slope 3°).

**6. Floor creek line.**
- Where: the lowest line of the floor, along the apron toe: (1900,0) → (2500,2000) → (3100,4000).
- Size: ~4.2 km long; shallow channels, no deep incision.
- Plan: linear, slightly wandering; small braided channels near (1900-2000, 300-700).
- Steep side: none.
- Height: 317-375 m.
- Outside the Patch: yes; it enters from the north cell and leaves south.
- At 20 m: the line is visible as the boundary between apron and floor; the channels themselves are faint.
- Compare: none.

**7. West dip slope.**
- Where: `0,0,1300,4000`.
- Size: ~1-1.3 km wide, 4 km long.
- Plan: a broad plane tilted west, cut by valleys (8).
- Steep side: none overall (faces W, typical 10-20°); steeper in the north where it is higher.
- Height: from the crest down to 306-393 m at the west edge (lowest in the south-west).
- Outside the Patch: yes, A; the dip slope runs on N and S. In the north cell it is cut by a much bigger valley that heads NW out to the plain.
- At 20 m: visible.
- Compare: C5 `0,0,2500,4000`.

**8. Dip-slope valleys and spurs.**
- Where: `0,0,1200,3700`. Valley floors at y≈100, 1000, 1650, 2170, 2930, 3450 (read along x=800).
- Size: 300-1,300 m long. The northern two (y≈2930, 3450) are the longest and deepest, cut back to the crest; the southern ones are short.
- Plan: V-shaped valleys with rounded spurs between, mostly unbranched, some with one side branch.
- Repeat: spacing 520-900 m, irregular (gaps 900, 650, 520, 760, 520). Directions splay: the northern valleys run SW (~240°), the southern ones W (~270-280°). Not parallel, not evenly spaced, not equal length.
- Steep side: the valley wall facing SE is steeper in the north (dark in the hillshade).
- Height: 320-850 m.
- Outside the Patch: the set continues N and S along A; the valley at y≈3450 is the largest in C3.
- At 20 m: all six visible; side branches fade.
- Compare: C5 `0,0,2500,4000` (W/WSW valleys on the same dip slope, by eye 400-700 m apart).

**9. Dip-slope benches (small scarps).**
- Where: two short steps: `550,3150,850,3600` and `800,2300,1050,2750`.
- Size: 300-450 m long each; ~50 m tall (by eye from contours, `unverified`).
- Plan: short linear steps, roughly parallel to the crest (N-S to NNE).
- Steep side: east / south-east, the same way as the main cliff.
- Height: 500-700 m.
- Outside the Patch: no.
- At 20 m: visible as dark streaks.
- Compare: C5 `1500,1000,2300,1500` (a similar step on the dip slope; by eye, unsure).

**10. West edge lowland.**
- Where: `0,0,350,2300`.
- Size: a strip ~300 m wide in the south half only; in the north the dip slope runs straight off the west edge (393-550 m at x 0-300, y 4000).
- Plan: linear edge strip, the dip slope's toe.
- Steep side: none (~5°).
- Height: 306-360 m.
- Outside the Patch: yes, ring letter E; the western plain (230-300 m) fills the west cells. The SW hill massif (F) does not reach C3.
- At 20 m: visible.
- Compare: C2 `2000,0,4000,700` (flat plain, 259-328 m, median slope 2°).

**11. Rounded hill on the floor's east margin.**
- Where: `3400,1700,3850,2200`. Top 498 m at (3650,2010).
- Size: ~420 x 480 m above its col; ~135 m above the floor (~360 m); prominence 53 m.
- Plan: rounded, slightly NE-elongated. A col at ~446 m joins it to the SE spur block (13) to its south.
- Steep side: east, by eye.
- Height: ~360-498 m.
- Not shapes at 20 m: two tiny bumps NNE of it on the east rise, (3730,2430) 444 m and (3950,2790) 437 m, only 13-19 m above their surroundings and 80-140 m across. They show as dots at most; optional.
- Outside the Patch: yes, tied to the eastern range (C). The next comparable hill (552 m, 500 x 800 m, prominence 86 m) is ~1.5 km NNE at (4490,3270), outside C3 (ring letter D).
- At 20 m: clear.
- Compare: C5 `250,1350,450,1550` (a small knob on low ground, 313-361 m; same kind, smaller).

**12. East gentle rise.**
- Where: `3000,2300,4000,4000`.
- Size: ~1 x 1.7 km.
- Plan: an even slope rising east from the floor, with small W-draining gullies.
- Steep side: none (~2-4°).
- Height: 360-415 m.
- Outside the Patch: yes; the lower slope of the eastern range (C), which climbs steeply only 1-2 km further east.
- At 20 m: smooth; the gullies are faint.
- Compare: none.

**13. SE spur tips of the eastern range.**
- Where: `3000,0,4000,1700`, plus a knob at (3750,400).
- Size: ~1 x 1.7 km in C3.
- Plan: lumpy. Spurs come in from the east running WSW (~240-260°), with V valleys between. There is no single ridge and no stripes.
- Repeat: in C3 two spurs (y≈100, with a 514 m knob at (3750,230), and y≈1000, from the 705 m crest) plus the hill (11) at y≈2000, ~900-1,000 m apart. Along the range edge outside, spur and valley gaps are ~600-1,400 m, median ~900 m; irregular. (My first figure, 550-850 m, came from two N-S lines only; the reviewer's lines at bearing 345° are the better measure.)
- Steep side: the spur flanks (N- and S-facing) and their west-pointing noses.
- Height: 355-590 m in C3. The spur crest rises to 705 m at (4310,970), just off the east edge.
- Outside the Patch: yes, ring letter C. This is the western foot of the eastern range (Mount William Range per the research doc, `unverified`). Its body rises east to ~1100 m; its southern lobe (680 m at (3650,-430)) sits just south of C3.
- At 20 m: visible as rough ground; the spur and valley pattern holds.
- Compare: C4 `2000,0,4000,1500` (lumpy hill foot, 321-703 m, median slope 13° vs 13° here).

### Re-check of `m03-se-neighbours.md`
Its six items hold. Two corrections:
- Its "one rounded hill" (its 3) holds (11); a col joins it to the eastern range's foot. The small hills just off the east edge at ~3 km N are one larger hill ~1.5 km NNE, not spur tips.
- The floor is narrower than its "~1.5-2 km": 0.5-1.2 km of truly flat ground, with the apron (4) on its west side.

## Repeats (direction and spacing)

| Shape | Repeat bearing | Spacing | Pattern |
|---|---|---|---|
| 3 cliff buttresses/gullies | along ~15° | 150-300 m | irregular; north half only |
| 8 dip-slope valleys | valleys run 240-280° (splayed); repeat along ~0-15° | 520-900 m | irregular gaps, lengths 300-1,300 m |
| 9 benches | along ~10° | 2 only | not a series |
| 11 hill | — | one hill; next comparable one ~1.5 km NNE (~34°), off the edge | not a series in C3 |
| 13 eastern spurs | spurs run 240-260°; repeat along ~345° | ~600-1,400 m, median ~900 | irregular, varied length |

Real-vs-fake tells: real valleys and spurs are irregular in spacing, splay in direction, and differ in length and depth (the deepest is next to the highest crest). Fakes show equal spacing, parallel lines, equal lengths, or stripes that run across the floor.

## So what for the Patch

| # | Shape | Rule it suggests |
|---|---|---|
| 1 | Main ridge | One continuous cuesta through the Patch, off both N and S edges, crest rising north with 3 saddles at irregular spacing (one where the crest jogs); not a ridge that starts or ends inside. |
| 2 | Summit block | Highest point sits on the crest near the north end, rough and blocky. |
| 3 | East cliff | Cliff on the ridge's east side the full length; height grows north; ragged buttresses where it is tallest. |
| 4 | Apron | A smooth debris apron at the cliff foot that widens with cliff height, ending in a lobed toe. |
| 5 | Floor | A flat strip off both N and S edges, axis NNE, 0.5-1.2 km wide and narrowest in the north, falling south gently; no stripes or ridges on it. |
| 6 | Creek line | Main drainage runs along the apron toe (west side of the floor), not in the middle. |
| 7 | Dip slope | West side is a broad tilted plane reaching down to the west edge. |
| 8 | Dip valleys | Valleys downslope with irregular spacing (~500-900 m), splayed direction, varied length; the deepest are below the highest crest. |
| 9 | Benches | 1-2 short minor steps on the dip slope, facing the same way as the cliff; optional at Patch scale. |
| 10 | West lowland | The dip slope ends in a flat edge strip only where the crest is low (south). |
| 11 | Hill | One rounded hill on the floor's east margin, tied by a col to the eastern range; not a chain of equal knobs. |
| 12 | East rise | Where no spurs enter, the floor rises evenly east toward an off-Patch range. |
| 13 | SE spur tips | An off-Patch range to the east whose WSW spurs reach in only at the SE corner, lumpy, with irregular valleys; not a block or ramp inside the Patch. |

## Corrections after review (2026-11-30)
Per `_archive/handoff/m03-review-2026-11-30-reading.md`, each re-checked on the 20 m DEM: 11 rewritten as one hill (my re-check: ~400 x 460 m above 446 m, agrees); 13 spacing now ~600-1,400 m, median ~900; 5 width now 0.5-1.2 km (my rows: 760-1,000 m at y 200-1800, 520-680 m at y 2200-3800, agrees); 1 gains the y≈2100 saddle (572 m at x 1320, agrees); 2 enlarged to ~700 m; C5 ridge and cliff boxes capped at y 2800. No disagreements left.

## Checks run
- All 13 shapes have every field (where, size, plan, steep side, height, outside, 20 m, compare); 8 and 13 also have their repeat.
- I read every picture above (at reduced size; at 480 px for the contour sheets, as crops) before writing about it. Crest, cliff, floor, valley-spacing and knob numbers come from `measures.py` and one-off DEM queries; comparison boxes were checked for height and slope range.
- `unverified`: all positions (±200 m by eye), place names, the bench heights, what the apron lineations are, and the C5 bench comparison.
