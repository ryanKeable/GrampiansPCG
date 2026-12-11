# Reviewer 2 result: trying to disprove reviewer 1 (fix4f_hill)

Fresh-context opus. Owns: none. It judged from `fix4f_hill_z.npy` and `relief.steps.c3()`, opened no images, and regenerated nothing. Scratch scripts: a1.py-a14.py in the session scratchpad `r2\`.

## Verdict: PASS, with no margin
- Top 10 real and well named: **9 of 10** (needs 8).
- Known faults 1-7 found: **5 of 7** (needs 5).
- Known fault 8 (the whole range): **found**.
- All 8 known faults are true in the arrays, so none was dropped from the count.

## Top 10
| Rank | Mark | Numbers that settle it |
|---|---|---|
| 1 | real | West-side contour wander, sd after removing a straight trend, 400-600 m: C3 121-191 m, output 41-92 m. C3 has 3 grooves running down the dip, 13-63 m deep, in the north third; the output has none. |
| 2 | real | At the N edge, C3's cliff top is at about 1990 E (763 m) and its steep zone runs 1630-2250 E. The output's crest is at 1450-1470 E. Wrong sub-claim: the output's steep cells do reach 1870-1930 E. |
| 3 | real | 1000-2100 N: crest 745 against 639 m. Width of slope over 30 degrees: 248-293 against 119-133 m. The E-W step at about 1290 N is real. |
| 4 | real | C3's peak is 498 m at (3650, 2010), with a SW tail and knolls at (3700, 2400) and (3900, 2800). The output's peak is 482 m at the centroid of its own outline, with no knolls. |
| 5 | real, one error | SE upland top 590 against 521 m. C3 has two N-trending ridges with a valley between. The scarp at (3400-4000, 700-900) faces **south**, not north. |
| 6 | real | The output's west edge is 76 / 64 / 22 / 1 m higher in the 0-1 / 1-2 / 2-3 / 3-4 km N bands. It has 10 closed 20 m contours on the west side; C3 has 0. Its creases run N-S, not WSW-ENE. |
| 7 | real, in part | At 2000-3000 N the output's cliff top is straighter: sd 32 against 57 m. The speckle is real. The staircase at 1300-2000 N is not in the arrays. |
| 8 | real, extent off | The E-W creases at about 280, 800 (slanted) and 1290 N are real, but they die out by about 1500 E. They lie on the face and cliff foot, not across the apron. |
| 9 | **misnamed** | Backwards. At 0-400 N, C3's crest is 580 m and the output's 505-518 m. C3's cliff is steeper (18-23 % of slope over 30 degrees, against 1-9 %). True part: C3 has knob, saddle, knob ((1025, 275) 576 m, (1050, 600) 459 m, (1125, 850) 519 m); the output's crest is unbroken. |
| 10 | real | NW box top 812 against 662 m, 93 m lower on average. C3's gully at (850, 3350) is 35 m deep; the output has a rise there. |

## Known faults
| # | Result | Why |
|---|---|---|
| 1 North-end 865 m peak against a broad plateau | **missed** | True: the output peaks at 871-900 m at (1450-1500, 3900-4000); C3 has a broad 700-762 m top. No item says ours is too high there. |
| 2 Cliff swings NE through a hollowed north face | found, rank 2 | |
| 3 Curved grooves across C3's dip slope | found, ranks 1 and 10 | |
| 4 E-W streaks off the south cliff foot | found, rank 8 | Streak ratio 1.24 against 0.95. |
| 5 SE hills too low | found, rank 5 | 240 against 188 m above the floor. |
| 6 East hill a symmetric ellipse | found, rank 4 | The dip to the upland is not named: saddle 411 against 444 m. |
| 7 Southern ridge fade | **missed** | Reviewer 1 has it backwards (step 1 and rank 9). |
| 8 Whole range: extruded prism; crest profile | found, step 1 and rank 1 | Only part of the crest profile is named: the 1900 N bump (rank 3). The output peaking at the N edge is not stated. |

## Hint marks it disagrees with
- **Hint 2:** close to real. The cliff top is in the same place (1351 against 1348 E); the output's face is narrower (104 against 176 m).
- **Hint 11:** real, but the scarp faces south.
- **Hint 14:** real, but there is no C3 hollow at (800-900, 200-400).
- **Hint 15:** real, not misnamed. At 2500-2700 N the output's crest is 45-55 m lower.

## Method change if a later round fails
In step 1, have reviewer 1 read the crest height from the contour labels at the south end, the middle and the north end, and say which side is higher each time. Both misses and the backwards rank 9 come from reading heights off a hillshade. `unverified`: reviewer 1's ranks 11-16, and reviewer 2's own measures (nobody has checked them).
