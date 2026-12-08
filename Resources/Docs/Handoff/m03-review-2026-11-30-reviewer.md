# M03 three-Seed census: independent review (2026-11-30)

**Summary.** I checked the builder's 33 verdicts (forms 1-11 x Seeds 42, 101, 202) against the census crops, the whole-Patch relief and contour sheets, numbers.json and the two audit files. I re-measured crest position on the grids.
- I agree with 30 verdicts and disagree with 3: crest 42 (close -> partial), crest 101 (partial -> wrong), apron 101 (close -> partial).
- The crest numbers stop at 3200 N, so they miss the north 800 m. There C3's crest bends west and every Seed's bends east. At 3950 N, C3's crest is at 1040 E and Seed 42's at 1760 E, 720 m apart. You can see it at a glance in `crest.jpg`.
- Two Spread labels change. Form 1 goes from "42 only" to "fails all", because no Seed is close. Form 5 goes from "mixed" to "holds (partial)".
- Form 7: "two parallel channels in every Seed" is only true of Seed 42. In 101 and 202 the second channel joins the first about 0.5-1 km from the south edge (a Y-shaped junction). The wrong grade still stands: all three have sharp, straight, cut-in grooves where C3's floor is smooth with faint wandering lines (I checked on an exaggerated hillshade with no overlay).
- Form 3's and form 11's number cells leave out C3's own values. The audit gives C3 a cliff cover of 2.3 %, rim continuity of 0.54 and an outlier prominence of 53 m. Without them, the "C3 / 42 / 101 / 202" header makes the first Seed value read as C3. Every Seed has more cliff than C3.
- Revised tally (close / partial / wrong): Seed 42: 2 / 5 / 4. Seed 101: 0 / 5 / 6. Seed 202: 0 / 5 / 6.

Method: crops at 900 px; large shape judged on `contours_sheet.png`, surface on the hillshade crops. Re-measure: `relief.tracers.marks` on the 20 m grids, crest x and height at 3950 / 3600 / 3200 / 2000 / 800 / 200 / 50 m north.

| # | Form | Seed | Builder | Reviewer | Evidence |
|---|---|---|---|---|---|
| 1 | Crest line | 42 | close | **partial** | Crest x at 3950 / 3200 N: C3 1040 / 1340 (bends W); 42 1760 / 1340 (bends E 420 m). South end 452 m vs C3 553 m (contour sheet: 42's ridge closes at about 0.7 km N) |
| 1 | Crest line | 101 | partial | **wrong** | Straight diagonal from 980 E (50 N) to 2000 E (3950 N); the builder's own description is the same as for 202. C3 stays within 1020-1340 E |
| 1 | Crest line | 202 | wrong | wrong | 400 -> 2220 E diagonal; agree |
| 2 | East face width | 42 | close | close | 1690 / 774 vs 1736 / 642; the face crop matches |
| 2 | East face width | 101 | partial | partial | North 1386 vs 1736 (-20 %) |
| 2 | East face width | 202 | partial | partial | South 911 vs 642 (+42 %) |
| 3 | Cliff band | 42 | close | close | Face crop: a chain of small patches along the whole crest, as in C3 |
| 3 | Cliff band | 101 | partial | partial | Face crop: 3-4 big blocks; cover 4.49 % (FAIL) vs C3 2.3 % |
| 3 | Cliff band | 202 | partial | partial | Face crop: big north block, then a chain; rim 0.64 |
| 4 | Tors | 42 | partial | partial | Tors crop: lacy, with a hole and notches, but softer than C3's knobs |
| 4 | Tors | 101 | wrong | wrong | Tors crop: two solid slabs |
| 4 | Tors | 202 | wrong | wrong | Tors crop: one smooth block plus a strip |
| 5 | Apron | 42 | partial | partial | Jagged cliff foot in the north; the outer edge is a straight diagonal (C3's runs N-S, then bends SW at about 1.6 km N) |
| 5 | Apron | 101 | close | **partial** | Same straight outer edge as 42 and 202, so C3's bend is missing. Widths are no closer than 42's (N -11 %, S +24 %; audit 7c 760 vs C3 920). Grooves cross the apron |
| 5 | Apron | 202 | partial | partial | South 765 vs 512 |
| 6 | Flat floor | 42 | partial | partial | Floor crop: flat band present; its east side breaks into rough knobs (C3: a smooth hill) |
| 6 | Flat floor | 101 | partial | partial | Share 0.33 vs 0.21; same east-side knobs |
| 6 | Flat floor | 202 | partial | partial | Same; floor narrows south (1225 -> 1003) where C3 widens |
| 7 | Trunk and meanders | 42 | wrong | wrong | Two parallel cut-in channels to the south edge; no meanders |
| 7 | Trunk and meanders | 101 | wrong | wrong | Grade holds, but the second channel joins the trunk at about 0.6 km N (Y-shaped), not parallel |
| 7 | Trunk and meanders | 202 | wrong | wrong | Grade holds; channels meet at about 0.9 km N (Y-shaped) |
| 8 | Apron gullies | 42 | partial | partial | The traced lines match. The hillshade does show SE grooves, but they are longer than C3's and run onto the floor (not "few grooves"). Low confidence |
| 8 | Apron gullies | 101 | partial | partial | As 42; the bend near the trunk is 25 deg vs C3 8.9 deg |
| 8 | Apron gullies | 202 | partial | partial | As 42 |
| 9 | Dip-slope valleys | 42 | wrong | wrong | Dip crop: a comb of parallel W-E lines on a mottled slope; no broad hollows |
| 9 | Dip-slope valleys | 101 | wrong | wrong | Smooth slope with W-E striping |
| 9 | Dip-slope valleys | 202 | wrong | wrong | Least wrong: one broad hollow at about (1.2, 1.7) km. Still mostly a comb |
| 10 | Second spur line | 42 | wrong | wrong | Contour sheet: west contours are straight bands |
| 10 | Second spur line | 101 | wrong | wrong | Same |
| 10 | Second spur line | 202 | wrong | wrong | Its west-side knobs sit on the crest trace (720 E at 800 N), not 550 m west of it |
| 11 | East upland and hill | 42 | wrong | wrong | Upland crop: rough knob patch in the SE, no smooth NW-SE hill. (The audit counts 1 outlier hill, 27 m vs C3's 53 m; it is not visible as a lone hill) |
| 11 | East upland and hill | 101 | wrong | wrong | Same |
| 11 | East upland and hill | 202 | wrong | wrong | Same |

Spread labels: form 1 "42 only" -> **fails all**; form 5 "mixed" -> **holds (partial)**. The other nine stand.

## Misquoted or misleading numbers
- Form 3: "cliff cover 3.9 / 4.5 FAIL / 3.5 %" and "rim continuity 0.79 / 0.84 / 0.64" are the three Seeds' values; C3's are missing (2.32 % and 0.54, `visual_audit_result.json` "vs"). Under the "C3 / 42 / 101 / 202" header, 3.9 reads as C3.
- Form 11: "outlier hills 1 / 0 / 0, prominence 27 / 17 / 21 m (both FAIL)" leaves out C3 (1 hill, 53 m). The hill count passes for Seed 42 (7a = 1, pass), so "both FAIL" is wrong for 42.
- Form 1: the swing numbers (353 / 259 / 693 / 1227) match numbers.json. They cover only 200-3200 N, so they hide the north-end bend described above.
- Form 7: "every Seed has two parallel channels" is true only of 42 (see the table).
- Checked and correct: forms 2, 5, 6, 7 (angles) and 11 (relief 103 / 69 / 75 / 74; 68.5 rounds to 69); strike 4.8 / 14.7 / 24.7; the crest-profile south end (Seeds 444-456 m, C3 553-580 m); the builder's tally arithmetic.
