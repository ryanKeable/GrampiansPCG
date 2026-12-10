# Review: C3 reference reading (2026-11-30)

**Summary.** Reviewed `Explainers/m03-c3-reading.md`, trying to disprove it, using my own DEM pictures and measurements (plain hillshade 315/45, vert_exag 2, C3 at 20 m block mean, 12x12 km ring).
- **Verdict: PASS with corrections.** 10 of 13 shapes are confirmed. Shapes 11, 13 and 5 need corrections, and shape 1 needs one addition. Fix 11 before the reading is used as the checklist.
- **11 is wrong as written.** C3 has one rounded hill. The other two "knobs" are bumps only 13-19 m above their surroundings, sitting on the east rise. Rule 11, "not a lone hill", contradicts the author's ruling and would fail a correct Patch.
- **13 spacing is too tight.** Along the range edge at 20 m, spur and valley gaps are ~600-1,400 m, median ~900 m. The earlier measure (660-1,350, median ~900) is closer than the reading's 550-850.
- **5 floor width.** The flat floor is 0.5-1.2 km wide, not 0.8-1.5 km. The narrowest stretch (~0.5-0.7 km) is in the north, at y 2200-3000.

Method: scripts and pictures are in the session scratchpad (`lib.py`, `m1.py`-`m9.py`, `c3_20_plain.jpg`, `c3e.jpg`, `sez.jpg`, `ring.jpg`, `cmp.jpg`). Positions are in Patch metres from the C3 SW corner.

## Per shape

| # | Shape | Verdict | Note |
|---|---|---|---|
| 1 | Main ridge | corrected | Positions and heights are confirmed: crest x≈1020 in the south, 1340 mid, ~2000 at the N edge; crest knobs 581 and 639 m; saddles at y≈600 (462 m) and y≈1000-1070 (487-507 m). **Add a third saddle at y≈2100: 567 m at x≈1300**, about 50 m below the crest on either side, where the crest jogs east. |
| 2 | Summit block | confirmed | Highest point 913 m at (1335,3445). Above 750 m the high ground spans ~700 x 700 m (x 1000-1700, y 3200-3900), larger than the 500 m given. It includes a western shoulder of 806-848 m at (1000-1100, 3700-3800). |
| 3 | East cliff | confirmed | 873 → 607 m over 400 m at y 3500. |
| 4 | Apron | confirmed | At 20 m its tone band and toe line are the strongest mid-C3 feature. |
| 5 | Valley floor | corrected | Measured on 20 m rows, as ground within 15 m of the row minimum (slope <3° gives similar runs): 760-940 m wide at y 200-1400, ~1,000 m at y 1800, then **520-680 m at y 2200-3800**. Correct the width to **0.5-1.2 km, narrowest in the north**. North of y≈2200 the east rise (2-4°) merges with the floor, which is probably where the old "1.5-2 km" came from. Confirmed: 317 → 373 m, draining south, and 19.9% of C3 below 3° and 400 m. |
| 6 | Creek line | confirmed | The lowest point on each row follows x 1860 → 2240 (y 1800) → 3060 (y 3000), along the apron toe. |
| 7 | Dip slope | confirmed | West edge in the south half is 305-364 m; the north row is 390-535 m. |
| 8 | Dip valleys | confirmed, with a note | Along x=1000 the valley floors are at y 110, 590, 1030, 1630, 2130, 2870, with gaps of 440-740 m. There may be one extra short valley at y≈600-750 in the south. The 500-900 m range is fine; the lower end is nearer 450 m. |
| 9 | Benches | confirmed | Both show as dark streaks at 20 m. Heights are still `unverified`. |
| 10 | West lowland | confirmed | |
| 11 | Knob chain | **corrected (rewrite)** | See below. |
| 12 | East rise | confirmed | 359-444 m (the 444 is the bump); median slope 2.6°. |
| 13 | SE spur tips | corrected | Spurs reach C3 near x≈3600-4000 at y≈100 (514 m knob at (3750,230)) and y≈1000 (the spur from the 705 m crest). Valleys between them sit at y≈-60, 520-720 and 1580-1700, so **in C3 the spurs are ~900-1,000 m apart (2 spurs plus the hill at y≈2000)**. Along N-S lines x 3600-4400 (20 m, valleys ≥10 m deep), valley gaps are 500-1,440 m and crest gaps 240-1,500 m. On lines at bearing 345° (x 3800-6000), the median gap is 890 m (IQR 575-1,310). Correct the spacing to **~600-1,400 m, median ~900, irregular**. The lumpy, WSW, no-stripes description is confirmed. |

### Shape 11 in detail (author: "there is one rounded hill")
| Feature | Top | Prominence (to its key col) | Above floor (~360 m) | Footprint above its col |
|---|---|---|---|---|
| Hill (3650,2010) | 498 m | 53 m (col 446 m, to the S, joining the SE spur) | ~135 m | 420 x 480 m, NE-elongated |
| Bump (3730,2430) | 444 m | 13 m | ~60-70 m, but it sits on the 2-4° rise | 80 x 120 m |
| Bump (3950,2790) | 437 m | 19 m | ~55-70 m, also on the rise | 140 x 100 m |
| Off-edge hill (4490,3270) | 552 m | 86 m | — | 500 x 800 m |

At 20 m the two bumps show only as dots. They are not forms comparable to the hill. The next comparable form is the off-edge hill, ~1.5 km NNE (bearing ~34°), not ~800 m away. **Correction:** "One rounded hill (498 m, ~135 m above the floor, ~0.4 x 0.5 km), joined by a 446 m col to the SE spur. Two tiny bumps (13-19 m) sit NNE of it on the east rise and are optional. A larger hill sits 1.5 km NNE, off the edge." **Rule 11 becomes:** "one rounded hill on the floor's east margin, tied to the eastern range; not a chain of equal knobs."

## Missing shapes
- The crest saddle at y≈2100 (see 1). No other form visible at 20 m is missing.
- A short straight E-W step on the apron and floor at y≈1300 (x 1500-1800). It is probably artificial (a dam bank or track, `unverified`); leave it out.
- Nothing listed is invisible at 20 m.

## Neighbour claims and comparison boxes
- A (ridge through the middle column), B (floor running the whole ring) and C (eastern range) are confirmed on the ring picture. For D, the off-edge 552 m hill is confirmed as a real hill. I did not check the hills NNE of it out to (6200,7400) one by one.
- C2 `1500,0,4000,1000` and `2000,0,4000,700`: flat lowland below an escarpment, the same kind. Confirmed.
- C4 `2000,0,4000,1500`: lumpy hill foot, 321-703 m, median slope 12.8°. Confirmed.
- C5 ridge and cliff boxes (`2300/2500,0,3000,4000`): right for y 0-2800 only. **Above y≈3000 the C5 crest swings west to x≈1850-2000**, so the boxes miss it there. Cap them at y 2800 or shift them west in the north. The cliff-band slope is confirmed (box median 26.8°).
- C5 knob `250,1350,450,1550`: a 313-361 m knob on low ground. It matches the corrected hill as a kind, though it is smaller.
- C6 is linked as a comparison picture, but no shape uses a C6 box. Harmless.

Positions I checked (summit, hill, bumps, crest, saddles, creek) are all within ±200 m. Not checked: the bench heights, the apron lineations and the C5 bench comparison (still `unverified`).
