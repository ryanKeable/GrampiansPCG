# Contour comparison: C3 vs current reliefs (scarp try 3)

> **Old engine, kept as reference (2026-12-11, clean-harness ticket 20).** This describes route C or an earlier M03 route, which is frozen: no more form tries under it (ruling 39). It is not instructions. The objective is `.scratch/clean-harness/assets/02-objective.md`; the next method comes from the comparison step. Read it to compare against the old engine.

**Summary.** This compares the five fields using the contour lines alone: real C3 and Seeds 42, 101, 202 and 303 from the current `macro.py` (try 3, a 30° face with no bench). Each row is one feature you can see in the contours. The verdict marks whether the Seed reads like C3. These are readings by eye from the picture, not measurements.

- The scarp face is in the right place on every Seed.
- **The biggest difference is east of the face.** C3 drops quickly onto a flat valley floor. Every Seed instead has a long, even ramp of parallel lines running 1–1.5 km down to the south-east.
- The west slope is too speckled on every Seed. C3's west side is a few long, smooth spurs.
- The crest line breaks or bends on 3 of the 4 Seeds.
- C3's second ridge in the east third, with closed hills, is missing or reduced on every Seed.

Scope: only the contours below were used. The hillshade, gate and audit numbers are left out on purpose.

![Contours only, C3 and four Seeds](../Visuals/m03-visual-audit-scarp-try3-contours.png)

## Table

✓ reads like C3 · ~ partly · ✗ does not

| Feature (what to look at) | C3 | Seed 42 | Seed 101 | Seed 202 | Seed 303 |
|---|---|---|---|---|---|
| **Crest line** (the chain of closed rings on the main range) | One continuous beaded ridge, south edge to north, NNE | ✗ Bends: runs N, then NNW in the north half | ✓ Continuous beads, x 1500–1700, close to N | ~ Rings only in the north; south half is a face with no crest rings | ✗ Two blocks (north and around y 1000) with a saddle at y ≈ 2000 |
| **Range shape** (outline of the high ground) | Wedge, narrow in the south, wide fan in the north-west | ~ Wedge, but the west fan is ragged | ✓ Wedge, narrow south, wider north | ~ Wide in the north, thin strip in the south | ~ Wedge broken by the saddle |
| **Scarp face** (bunched lines on the east side of the range) | Moderate bunching on a fairly straight NE line, about 300–500 m wide | ~ Very tight bunching at x ≈ 1600, y 1000–2000 | ✓ Even band in the right place | ~ Tight bunching around y 1200–2000 | ✓ In the right place, moderate |
| **East of the face** (spacing below the face) | Lines stop at about 400 m; flat valley floor, x 2000–3200, almost no lines | ✗ Long, even, parallel NE lines to x ≈ 2800; no floor | ✗ Long, even ramp to x ≈ 3000; no floor | ✗ Long, even ramp to the south-east; no floor | ✗ Long, even ramp; no floor |
| **West slope** (shape of the lines west of the crest) | Long, smooth spurs reaching west (e.g. y ≈ 1800, out to x 400), widely spaced | ✗ Ragged lines and many small closed specks below y 1500 | ~ Smooth, but lines run straight E–W (a south-facing tilt), not spurs | ✗ Wiggly lines, specks, a broad shelf | ✗ Many small specks and ragged lines |
| **East ridge** (high ground in the east third) | Second ridge rising NE from (3200, 0), with closed hills at about (3600, 2000) and (3900, 1100) | ~ Narrow N–S ridge at x 3300–3700, with a closed hill at (3550, 2050) | ✗ Only edge fragments | ~ Blocky, speckled ground in the south-east corner | ~ Rough patch in the south-east corner |
| **Small specks** (tiny closed rings, i.e. noise) | Very few | ✗ Many, in the west | ~ A few | ✗ Many, in the west and south-east | ✗ Many, in the west and south-east |

## So what for the Patch
- **East of the face (all Seeds ✗):** the slope below the scarp needs to flatten onto a valley floor within about 500 m of the crest, as C3's does. At the moment it runs on as a 1–1.5 km ramp.
  - Fix in `macro.py`: the shape of the lower slope and apron, not the face angle.
  - The audit's apron checks (7c/7d) are info-only, so no judged check catches this today.
- **West slope and specks (3 of 4 Seeds ✗):** this matches the lobes and west-slope forms, which are still to come. The specks are below 250 m in size, so they likely come from the quilt detail (`unverified`).
- **Crest breaks and bends (42, 202, 303):** this matches the bow and bearing checks (5a/5b) failing on those Seeds.
- **East ridge:** this matches the outlier checks (7a/7b) failing on 101, 202 and 303.

Source: `Tools/data/relief_out/form1_try3` (exports from the live try 3 settings). C3 is Vicmap Elevation 10 m, CC BY 4.0.

## Author's reading (2026-11-24) and what it maps to
> "To my eye the countours in c3 are far cleaner and that their shape from the peaks, ridges and valleys in a flowing motion"

![Raw, smoothed and pit-filled contours, C3 and Seed 42](../Visuals/m03-contour-clean-diagnosis.png)

Checks, on 20 m fields (scripts in the session scratchpad, not kept):

| Phrase | Candidate cause | Seeds | Real windows (C3) | Separates? | Moves the picture? |
|---|---|---|---|---|---|
| "cleaner" | Amount of detail under 250 m | 10.1–11.0 m | 10.0–15.9 m (C3 10.0) | No | — |
| "cleaner" | Closed hollows (pits), count | 88–108 (21–29 deeper than 6 m, up to 44 m) | 0–6 (C3 1) | **Yes** | A little: filling them removes some rings; the west lines stay ragged (Seed 42) |
| "cleaner" | Detail on flat ground (0–4°), std | 5.5–8.4 m | 3.7–15 m (C3 3.7, over 25 % of its area) | Against C3 only | Unverified |
| "flowing" | Detail lined up with the slope (along/down ratio) | 1.01–1.10 | 1.01–1.34 (C3 1.17) | No (overlaps) | — |
| "flowing" | Layout once smoothed | Broad wedge, long east ramp | Narrow ridge, rings nested from the summit, flat floor | Yes, by eye | Yes: with the 100 m blur both flow; only the layout differs |

Note: the generator breaches pits of 4–6 m only (author ruling, Run 1b). Its ~12 m-wide notches partly fill again at 20 m, so some of the pits seen at 20 m may come from the averaging (`unverified`).

## Is C3 smoothed? (author question, 2026-11-24)
> "Is c3 set at its current level of smoothness or can that have its fidelity increased"

![C3 and Seed 42, at 20 m and at full resolution](../Visuals/m03-contour-resolution-check.png)

- The comparisons average C3 to 20 m. At its full 10 m, C3 looks almost the same: it is clean at the source, not because we averaged it.
- Source (Vicmap Elevation DEM 10 m product spec, in `Tools/data/vmelev_dem10m_Geotiff_GDA94_VicGrid/`):
  - Built mainly from the statewide 10–20 m contours and spot heights, with LiDAR where projects exist.
  - "Hydrologically enforced": it is built so water drains everywhere. That is why the real windows have 0–6 pits and the Seeds 88–108.
  - Accuracy: horizontal 12.5 m, vertical 5 m or better.
- The LiDAR projects named in the spec cover floodplains and river corridors, including in the Wimmera and Glenelg Hopkins catchments. Whether any covers the Grampians ranges is `unverified`.
- So what for the Patch: C3's clean, flowing look is partly how it was made, interpolated from contours and drained by design. A finer source may well look rougher. The Seeds can reach C3's look by being drained and smooth in the same way, without finer data.
