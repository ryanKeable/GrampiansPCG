# M03 review: A2 redo, candidate `od_s35_lo30` (2026-11-28)

**Verdict: PASS WITH CONDITIONS.** The east face meets every pre-set criterion. The pass sits on band edges, though, and a second landform (the south-east outlier hill) still moves a little.

- Criterion 1 passes. East drop at 300 m: north 175 (band 148-180), middle 149 (band 143-175). With the baseline crest line held fixed it is 170 / 152, so the crest picker moving does not explain the gain.
- Criterion 3 passes. Part B is 12/14 (the same two rows fail as at L1), cliff band 120 m (limit 120), and audit 7a = 2 (pass).
- Criterion 4: the only new audit fail is 1b (re-steepening 2.1° against a limit of 1.06°). It is a real bump, but a small one: the slope goes from 15° to 17.5° at 320-340 m east of the crest, at the toe, and is not a bench. I judge it not a visible defect.
- The builder's pick is right under the criteria as written: no other try meets 1 and 3. `a3_s35_l32_h50` comes within 3 m (middle 140 vs 143) and is cleaner in every other respect. The author should see it as the alternative.
- Fragile: cliff band (120 at 120) and crest sharpness (105.0 at 105.0) both sit exactly on their band edges, and one degree more talus (`a3_s35_l31_h50`) fails two rows. These are the same values L1 has.
- New: the south-east outlier hill's summit moved about 230 m north-west and split in two (+79 m at one spot, 7a 1 → 2). It is much smaller than the 1.2 km² chain that failed the earlier review, but the outlier decouple holds only at the macro layer, not in the final field.
- The previous review's reasons: the cliff band fail and the 7a fail are gone, and the crest is no longer lowered. The south shortfall and the changes on the west side still stand (south is reported, not gated).

## Criteria (fixed on the card before the runs)

| # | Criterion | `od_s35_lo30` | Result | Evidence |
|---|---|---|---|---|
| 1 | East drop at 300 m within ±10 % of C3: N 148-180, M 143-175 | N 175 [123-215], M 149 [128-166] | **pass**, 5 m and 6 m inside the band edges | `a2_measure.py` re-run (via a wrapper, so no JSON was written into `relief_out`): same table as the card. On the L1 crest held fixed: N 170, M 152. |
| 2 | South reported, not gated | S 105 [92-136] (C3 136, L1 103) | reported | Unchanged from L1. The south face is still short of height, not angle. |
| 3 | Part B ≥ 12/14, `cliff_band_width_m` 80-120, 7a passes | B 12/14 (strike and against-dip median slope fail, as at L1); cliff 120.0; 7a = 2 | **pass, on the edge** | `validation.json` `['42']['gate']['B']`; bands from `Schemas/landforms/gate.json`: cliff [80, 120], crest sharpness [105, 112.5]. Gate A has no fails. |
| 4 | No audit row fails that passes at L1, except 1b, which the reviewer judges | New fail: 1b only (2.1 vs limit 1.06). 1, 5a, 6a, 6b, 7a pass; 5b and 7b fail as at L1 | **pass** (1b judged below) | `visual_audit_result.md` for both runs |
| 5 | Median east profile picture vs C3, per third | `Visuals/m03-a2-redo-profiles.png` | **pass** | I read the picture. The north and middle curves track C3 out to 800 m. The south is shallow from about 200 m. The picture agrees with the numbers in row 1. |

Measure script check: `a2_measure.py` uses `relief.measures.crest` (the tracked picker) and `measures.seed_grid`. Its drop is the height of a crest cell minus the cell 15 columns (300 m) east, as a median over the lines in each third, which matches criterion 1. It measures due east, not across strike; at a 7.8° strike that is under 1 % off. One flaw: it writes `<first folder>_a2_measure.json` into `relief_out` (stray files `l1_try3_a2_measure.json` and others are already there).

Sensitivity of the drop to the 300 m offset (±40 m): the middle third goes 131-168 m and the north 158-188 m. The candidate's margins (5-6 m) are smaller than this spread, so read criterion 1 as "about right", not as a clear win.

## 1b: real defect or noise?

What 1b measures: the median across-strike slope curve from the crest out to 400 m. It finds the steepest point within 200 m (the lip), then the largest rise from any later minimum. A bench followed by a riser shows up as a rise.

| Field | Median slope curve, 260-380 m (°) | 1b | 1b out to 320 m only |
|---|---|---|---|
| C3 | 22.9 19.5 17.3 15.1 13.9 13.5 | 0.00 | 0.00 |
| od_l1 | 19.4 18.5 17.5 16.3 16.0 16.2 | 0.18 | 0.00 |
| **od_s35_lo30** | 18.5 16.6 15.4 **17.5** 16.7 13.9 | **2.10** | **0.00** |
| a3_s35_l32_h50 | 21.7 21.4 19.6 18.6 17.9 18.2 | 0.30 | 0.00 |

- **It is not sampling noise.** Even rows only give 2.00, odd rows 1.62, and dropping 5 % of lines at either end gives 1.75-1.78. All of these are over the limit.
- **It is not a bench.** The whole rise is one 20 m step at 320-340 m east of the crest. That is past the talus, at the toe of the face. The face above it (0-320 m) only eases, with no step. The definition itself warns that past about 380 m the metric reads the apron, and this bump sits just inside that limit.
- **Per third:** north 2.55 (the same 320-340 m toe bump), middle 0.61, south 3.92 (the apron goes from 7° to 11° at 260-320 m). For comparison, **L1's own north third scores 3.77**, from a real mid-face step at 140-200 m (29° → 21° → 24°), yet its whole-Patch median scores 0.18. The whole-Patch 1b swings with where along the line the bumps fall.
- **Picture:** neither the profile picture nor the contour pair shows a bench line or a second riser on the face.
- **Judgement:** a small toe bump of about 2° on a 15° slope. It is not the bench-and-riser defect that 1b guards against. Accept.

## Pick among the tries

Only `od_s35_lo30` passes both criterion 1 and criterion 3 (I reproduced every row of the card's table). Near misses:

| Run | Drop N / M (own crest) | Drop N / M (L1 crest held) | Part B / cliff / crest sharpness | Audit vs L1 | South-east hill change |
|---|---|---|---|---|---|
| **od_s35_lo30** | 175 / 149 | 170 / 152 | 12 / 120 / 105.0 (on the edge) | 1b fails | summit moved, +79 m |
| a3_s35_l32_h50 | 174 / **140** (3 m short) | 173 / 159 | 12 / 120 / 107.5 (inside the band) | none | max +44 m |
| a3_s37_l32_h50 | 173 / 169 | n/a | 10 / **140** | none | n/a |
| a3_s38_l30_h60 | 177 / 150 | n/a | 11 (crest sharpness 95) | none | n/a |

`a3_s35_l32_h50` misses criterion 1 by 3 m on its own crest, which is less than the measure's noise. Held on the L1 crest it matches C3's middle exactly (159). It has no new audit fail, its crest sharpness is inside the band rather than on the edge, its south drop is closer to C3 (123 vs 105), and it moves the outlier hill less. The builder applied the criteria correctly. I flag this try as an alternative the author may prefer, not as a miss.

## Contour pair vs L1: new features

Method: a height-difference map (candidate minus `od_l1`, on the 20 m grid), plus crops of the two `contours_vs_c3.png` pictures side by side.

1. **South-east outlier hill reshaped** (E 3.2-3.6 km, N 0.4-0.8 km). The summit moved from (3.52 E, 0.46 N; 485 m) to (3.38 E, 0.64 N; 482 m). The old summit spot dropped to 462 m. Over 0.061 km² the ground rose up to 79 m. Hill prominences went from 29 / 13 m to 36 / 33 m, so 7a counts 2 hills. 7a still passes, but this is a second landform moving in a face run. The likely cause is the quilt layer re-picking its patches when the face changes (`unverified`). The card says the macro hills are bit-identical, so the change comes after the macro layer. `od_c40_h65_l28` and `a3_s33_l30_h50` show the same knob (467 m and 475 m).
2. **North end** (around E 1.9-2.05, N 3.4-3.9): the ground east of the toe is up to 65 m lower over 0.48 km². This leaves a deeper V-shaped notch in the bold contour and a small new closed contour (a knob) near the north edge. The profile picture shows the lowered ground moving *toward* C3, so I read it as the intended face change. The knob is minor; the author should look at it.
3. **South tip of the crest** (E 1.45-1.55, N 0.3-0.5): a small knob with a closed contour, cut off from the crest by a col, with a cove coming in from the east. L1 has a different knob layout here, and `a3_s35_l32_h50`'s tip is smoother. Minor.
4. **West side:** 22 % of ground west of the crest moved more than 10 m (5th-95th percentile -10 to +18 m). `a3_s35_l32_h50` is similar (26 %), so every A2 try does this. This carries over from issue 5 of the earlier review.
5. **No new artefact on the face itself:** the contours are tighter, with no terrace lines and no stair-step.

## Robustness

- Cliff band 120 m exactly at the 120 limit. It is measured in 20 m steps, so one step wider (140) fails, as it does in 4 of the 10 tries.
- Crest sharpness 105.0 exactly at the 105.0 lower edge. 7 of the 10 tries fail this row.
- L1 has the same two edge values (120 / 105.0), so the candidate is no more fragile than the signed-off baseline on these rows.
- Neighbouring dials: one degree more talus (`a3_s35_l31_h50`) fails crest sharpness and 7a (0 hills). Share 0.53 (`a3_s35_l32_h53`) does the same. The pass belongs to this exact dial point, not to a region of dials.
- Only Seed 42 was run (standing rule). How it behaves on other Seeds is `unverified`.

## Conditions for the pass

1. The author looks at the south-east outlier hill (E 3.2-3.6, N 0.4-0.8) and the two small knobs (north end, south tip) on the contour pair, and accepts or rejects them.
2. Log on the card that the pass sits on two band edges (cliff band, crest sharpness) and that ±1° talus flips gate rows. Any later run that touches the face should expect these rows to flip.
3. Offer `a3_s35_l32_h50` to the author as the alternative: no 1b fail, smaller side effects, and 3 m short on the middle drop.
4. Fix `a2_measure.py` so it does not write its JSON into `relief_out` (it is housekeeping, not a gate issue).

## Previous review (`m03-review-2026-11-28-a2-east-face.md`): do its reasons still hold?

| Earlier issue | Now |
|---|---|
| 1. Outlier hills grew 1.17 km², up to +135 m; 7a 3 FAIL | Mostly fixed. 7a = 2 pass; the largest outlier change is 0.061 km², +79 m (one hill reshaped). |
| 2. Cliff band 140 FAIL | Fixed. 120 pass, at the edge. |
| 3. South short (height, not angle) | Still holds; reported, not gated (criterion 2). |
| 4. Crest lowered 9-20 m | Gone. Crest per third 783 / 678 / 498 vs L1 781 / 660 / 496. |
| 5. West side changed | Still holds (22 % over 10 m). |
| 6. Talus re-steepening at 240-300 m in the middle third | Gone in the middle (0.61). 1b now fails on a toe bump at 320-340 m instead (judged above). |

## Checks run

- `a2_measure.py` through a scratch wrapper on all 14 folders plus C3. The output matches the card's table row for row.
- Gate B rows and bands (`validation.json`, `Schemas/landforms/gate.json`); audit rows (`visual_audit_result.md`) for all runs.
- 1b slope curves per third, odd and even rows, trimmed ends and shortened windows (`visual_audit.scarp_profile` and `resteepen`, frozen code, called directly).
- Drop with the crest held fixed and an offset sweep (260-340 m); crest heights per third with `measures.skeleton`.
- Difference maps (candidate and `a3_s35_l32_h50`, each minus `od_l1`); contour crops of the north end, south tip and south-east corner. I read all crops at 480-600 px. They were saved in the scratchpad only, not in `Visuals/`.
- Not checked: Seeds 101/202/303, the 5-panel sheet, pytest, and the mechanism that moves the outlier hill (`unverified`).
