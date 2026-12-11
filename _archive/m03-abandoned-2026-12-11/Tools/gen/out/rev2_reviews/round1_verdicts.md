# Revising round 2: round-1 review verdicts (fresh opus reviewers, told to disprove)

| Fix | Builder | Reviewer | Why it failed |
|---|---|---|---|
| 7a north cliff push | pass | **FAIL** | `debris_weight` read the push per row, not at the crest point: a straight NE line over 45 deg along the cliff foot (north box 66 to 106 cells). Crest at 3900 N rose 771 to 796 (C3 758); crest rms 11 to 18 |
| 8 dip-shape pins | pass | **FAIL** | South pins under the old trend lifted 0-400 N (rms 25.5 to 30.3); steep west cells 25 to 35 (C3 28); step under crest grew; foot trough at 2200 N 2.3 to 12.2 m |
| 9 cliff-share scale | pass | **FAIL** | Removed steep ground instead of reshaping it (140-260 m east of the crest 18.5 deg, C3 26.3); band misplaced (1000-1200 N too narrow, 1400-1600 N still twice C3) |

Full reviews: `Tools/data/rev2_review/` (gitignored scratch). A disagreement counts as a fail, so all three went to round 2.
