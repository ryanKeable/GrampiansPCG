---
id: "m03-terrain-modelling-2026-11-11--calibration-method"
status: "ready-to-test"
priority: "medium"
assignee: null
epic: "m03-terrain-modelling-2026-11-11"
dueDate: null
created: "2026-11-18T00:00:00.000Z"
modified: "2026-11-18T01:33:50.248Z"
completedAt: null
labels: ["m03", "wayfinder:grill", "needs-grill"]
order: "a0V"
---
# Calibration method (grill)

Blocked by: [terrain-rules](m03-terrain-modelling-2026-11-11--terrain-rules.md), [dem-stats](m03-terrain-modelling-2026-11-11--dem-stats.md)

Plan.md lists this as open: which DEM statistics tune the simulation, which are held back to check it, and the pass tolerance. Decided with the author on 2026-11-18: this is its own grill card, so nothing is guessed. Run with `mattpocock-skills:grilling` once its blockers are done, so the questions use the real measured numbers.

Options already raised (for the grill, not decided): split by statistic (tune on some statistics, hold others back), split by area (tune on window A, check on a second Grampians window), or both.

Output: the decision recorded in this card's Build notes, then a proposed edit to the Plan.md "Open questions" and "Real-data pipeline" text. Plan.md is changed only after the author approves the wording.

## Test & pass requirements

1. **Grill held.** Check: the author answered each question; none were settled by assumption. Expected: Build notes list each question and the answer.
2. **Tuning set named.** Check: the statistics the simulation is tuned against are listed by name, taken from the `dem-stats` output. Expected: present.
3. **Check set named and kept apart.** Check: the held-back statistics or area are listed, and the tuning step never reads them. Expected: present, and how the separation is enforced (script input, not discipline) is stated.
4. **Pass tolerance.** Check: a number or rule per checked statistic, with the author's reason. Expected: present, or recorded as the author's call with what would change it.
5. **Plan.md edit proposed.** Check: the edit text is in Build notes, with the author's approval recorded before it is applied. Expected: present.

## Build notes

Grill held with the author on 2026-11-18, three rounds. Picture of the loop: `Resources/Docs/Explainers/m03-calibration-loop.md`.

### Questions and answers

| # | Question | Author's answer |
|---|---|---|
| 1 | How are tuning and check data kept apart? | Both: by statistic and by area (second Grampians window B) |
| 2 | Tuning set | Height percentiles and relief; slope distribution; hypsometry (15 bins). Share over 45 degrees was also ticked, then moved to check (Q5) |
| 3 | Check set | Ridge spacing; drainage density; share over 45 degrees |
| 4 | Tolerance basis | Natural variation band: the same statistic measured on several other 4x4 km Grampians windows; the simulated value passes if inside the spread |
| 5 | Share over 45 degrees was in both sets | Check only |
| 6 | How is window B chosen? | I measure 3 to 5 candidate windows with the same script and show a table; the author picks B; the rest form the variation band |
| 7 | What is scored on B | The check set only |
| 8 | How is separation enforced? | Two JSON files (see below) |
| 9 | If a check fails, may rules or dials change and tuning rerun? | First answer: "I want to understand and pin down how the simulations will be run and calibrated. It cannot be a black box that runs and self validates. I want generated data visually, and a comparison table of results vs rules." I wrote the loop picture and asked again: **yes, logged** |
| 10 | Overall pass | Majority in band |
| 11 | Ridge bearing (63.4 degrees) | Input, not a score: the squeeze bearing dial is set from the tuning window (C3 since 2026-11-18; was A). Ridge spacing alone is scored |
| 12 | Who changes the dials between runs | **The author approves each round** (a batch of runs, a table and pictures, the author picks the next dial settings) |
| 13 | Pictures after each batch | All four: real vs simulated height map, overlaid histograms, dial sweep chart, shaded relief |
| 14 | Seeds scored | One Seed only for now ("we only need one seed to match to verify our calculations and methods are correct") |

### Decision

**Tuning set (window C3 since 2026-11-18, was A; from `window_c3_stats.json` / `tuning.json`):** height min/max/mean and p5/p25/p50/p75/p95; relief (max minus min, p95 minus p5); slope median and p10/p50/p90/p99 percentiles; hypsometry (15 bins, integral).

**Check set (never read by tuning):** ridge spacing (1,789 m on A), drainage density (1.93 km/km2 on A), share over 45 degrees (3.8% on A). Ridge bearing is a dial input, not a score.

**Separation, in script inputs:** `dem_stats.py` is extended to write `tuning.json` and `check.json` separately (window A and window B). The tuning step's only DEM input is `tuning.json`; it takes no path to `check.json` or to window B. A separate scoring script reads `check.json` and runs only after a tuned recipe is saved. Not built yet: this is what `calibration-run` implements.

**Tolerance:** per check statistic, the band is the spread of that statistic across the candidate real windows (min to max, number of windows set when they are measured; `unmeasured` until then). Reason (author): an honest answer to "what counts as Grampians-like". A miss is reported as a fail, not hidden by widening the band.

**Pass:** majority in band, that is 2 of the 3 check statistics.

**Seed:** tune and score on one Seed (42). Seed-to-Seed spread is not measured; this is a recorded limit.

**Process (author's requirement: not a black box):** the author approves each round. After each batch, the report shows a comparison table (real vs simulated vs gap, per tuning statistic, next to the rule and dial that governs it) and four pictures. Check-set numbers are not shown until the final scoring run. If a check fails, rules or dials may change with the author and tuning is rerun; the report logs every dial setting and how many times the check set was scored.

### Author approval

Plan.md wording approved 2026-11-18 and applied. The 2-of-3 reading below was part of that approval. Card left `ready-to-test`; the author sets `verified`.

### Reading I made (approved with the wording)

1. "Majority in band" is read as 2 of 3 check statistics, each judged against the band from real windows. Real windows A and B sit inside their own band by construction, so the simulated value is what is tested against it. "Check set on A and B" from the earlier option is therefore kept only as: statistics are measured on both windows, and both feed the band.
2. Window B and the extra band windows are not chosen yet. This needs a candidate table (a follow-up before `calibration-run`).

### Follow-ups this creates

- Extend `Tools/dem_stats.py` to measure several windows and write `tuning.json` / `check.json` (owner: `calibration-run` or a small new task; not done here).
- Candidate-windows table for the author to pick B.

### Proposed Plan.md edit (NOT applied; waiting for the author's approval of the wording)

Replace, in "Real-data pipeline", the last paragraph with:

> The DEM is both the **calibration target** and the **check**, kept apart by script inputs. The simulation is tuned on window C3's height, slope and hypsometry statistics only. It is scored once the tuned recipe is saved, on ridge spacing, drainage density and the share of ground over 45 degrees, against the spread of those statistics across several real 4x4 km Grampians windows (A, C2, C4, C5 = window B, C6). A majority (2 of 3) in band passes. The author approves each tuning round; a check failure is reported and may lead to changed rules and a logged rerun. One Seed is used; Seed-to-Seed spread is not measured. See `calibration-method` Build notes.

Replace, in "Open questions", the "Calibration method" bullet with:

> - Calibration windows: chosen 2026-11-18. Tuning window C3; window B = C5; pass band = A, C2, C4, C5, C6.


### Update 2026-11-18: tuning window moved from A to C3

Author's call: C3 has a valley floor as well as cliffs, so a wider height range and more than one biome zone. Effects: `tuning.json` is now C3's numbers; A joins the check band and C3 leaves it (band = A, C2, C4, C5, C6; window B stays C5; pass rule stays 2 of 3). Side effect: A's 3.8% over 45 degrees is now inside the band, which removes the earlier finding that it sat above every candidate. The earlier ridge-bearing 63.4 was A's; the C3 value is pending the author's confirmation (see `python-sim`).

## Checks run

- Req 1: every question and answer is in the table above; the one non-option answer (Q9) was asked again, not assumed.
- Req 2: tuning set named from the `window_a_stats.json` keys.
- Req 3: check set named; enforcement is two JSON files and a separate scorer (design, built in `calibration-run`).
- Req 4: rule and reason recorded; the numeric band is `unmeasured` until windows are measured.
- Req 5: edit text above; not applied, no approval yet.

Not verified: that ridge spacing and drainage density are stable enough across windows to give a useful band (the dem-stats doc calls both rough placeholders); that the tuning set can separate rainfall from K (terrain-rules flags this).