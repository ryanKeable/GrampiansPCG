# M03 plan, reconciled: narrow spine and sheer face first, then the peaks (2026-11-24)

**Summary.**
- The author says the scarp is not sheer enough and the slopes run on too far from the peaks. Cliffs are critical.
- **Both claims checked and confirmed** (section "Check of the author's reading"). The face's steepest *point* matches C3, but C3 keeps falling steeply for longer (154 m in the first 300 m; live Seeds 110–136 m). Form 2 made it worse.
- The other difference is width:
  - C3's high ground (above half height) is a **narrow spine about 660 m across**, with steep ground on both sides.
  - The Seeds carry a **broad block 800–1,400 m across**, mostly too wide on the west (dip-slope) side.
  - The peaks sit on that block, so their slopes spread out instead of dropping.
- Form 2 (the crest peaks) did what it set out to do: every Seed has a chain of summits. But it widened the block, and its riser easing softened the face.
- New order: **Form A, narrow spine and sheer face** (critical), then Form B, the peaks re-fitted on that spine, then the east floor, the west slope, the crest line, the masks.
- From now on every run is shown as a **heightmap with baked contours** (sample below), within minutes of the run.
- Three forks need the author before building (end of this doc). Nothing is built yet; `macro.py` still holds Form 2 try 2, uncommitted.

**Standing author rulings** (copied unchanged from the card):

> "looks like C3 to the author; geology is a source of ideas, not a test" (2026-11-21)
>
> "I asked for the independent review because I feel like this project needed a fresh start ... purge your notions that this project is working as intended or is close." (2026-11-23)
>
> "i dont want to have to keep babysitting the approach ... I want to have trust that the processes can match the brief." (2026-11-23)
>
> "all am i asking is you to take all information on board in your decision making process. I don't know if the information or the method is right, I only know that the output is slow to generate and too often incorrect or missing detail" (2026-11-23)
>
> "we should always be independently reviewing anything that requires validation" (2026-11-23)
>
> "yes and please add this context to the global calude rules" (2026-11-23)
>
> "Be guided by c3 - don't hard code values" (2026-11-24)
>
> "Keep c3 at 10m for the reference. If ours should be more noisy because of actual hydration tests then so be it." (2026-11-24)
>
> "We still need to make sure our crest is breaking up into multiple peaks like c3 and that that enforces the ranges, gullies and other features of the slopes" (2026-11-24)

**Author's last message (verbatim):** "The scarp is not sheer enough now as it was in C3. The flow on from the peaks is too much here compared to C3. This is critical as we need cliffs. Go back to the main plan and reconcile the peak adjustments we've made into it. Plan this out thoroughly and highlight any other discrepancies in the data or visuals. Work with height maps reliefs with baked in contours now. I want a plan first- we can grill it if necessary"

## The picture

![Heightmap with baked contours: C3 and four Seeds, scarp try 3 (top) and Form 2 try 2 (bottom)](../Visuals/m03-plan-heightmap-contours.png)

Bright = high, light from the north-west, red contours every 25 m (bold every 100 m), 10 m grid, north up. Top row: scarp try 3 (before Form 2). Bottom row: Form 2 try 2 (live now). Look at Seed 42 against C3: C3's bright ground is a thin wedge with contours packed on both sides; Seed 42's is a broad pale block with the summit rings sitting on top.

## What the measures say

Measured on the 10 m heightmaps, averaged to 20 m, along each across-strike line from the tracked crest (`visual_audit.crest`). Scripts: session scratchpad `hmap.py`, `spine.py`, `side.py` (to be moved into `Tools/relief/` at build start).

| Measure (what you'd see) | C3 | Try 3 (42/101/202/303) | Form 2 try 2 (42/101/202/303) | Reading |
|---|---|---|---|---|
| Steepest slope within 200 m east of the crest | 38° | 40 / 45 / 41 / 43° | 38 / 41 / 39 / 41° | The steepest point matches; the face's *height* does not (see the check below) |
| High ground width, top half of the relief | **660 m** | 1200 / 730 / 1300 / 1170 | 1340 / 800 / 1400 / 1080 | Seeds 1.2–2.1× wider; **Form 2 widened 3 of 4** |
| …of which west of the crest | 340 m | — | 820 / 470 / 900 / 640 | West side is the main excess |
| …of which east of the crest | 280 m | — | 400 / 300 / 380 / 340 | East a little wide |
| Distance east of the crest to half the drop | **280 m** | 400 / 320 / 430 / 360 | 440 / 340 / 410 / 400 | "Flows on too much" |
| Distance to 90 % of the drop | 960 m | 1070 / 930 / 1210 / 1050 | 1280 / 950 / 1310 / 1160 | Long east ramp |
| Ground over 40°, whole Patch | 2.3 % | 2.7–3.8 % | 2.7–3.9 % | Seeds have enough steep ground, in the wrong places (west speckle) |

So: "not sheer enough" is two faults. **The face is too short**: it eases about 200 m out, where C3's keeps falling to about 300 m. And **the ridge behind it is too wide**. A 40° face below a 1 km-wide shoulder looks like a slope; below a 300 m spine it looks like a cliff. Seed 101 is the narrowest Seed and the one the author picked as closest; that fits (a check of the cause, not proof).

## Check of the author's reading (2026-11-24)
The author asked that their reading be checked, not taken at face value.

![Median profile across the range, C3 vs scarp try 3 vs Form 2 try 2, per Seed](../Visuals/m03-plan-check-profiles.png)

Each panel is the median height below the crest, west (left) and east (right). Each line is taken along an across-strike line, at 10 m (script: scratchpad `dropplot.py`).

| Claim | Measure | C3 | Try 3 (42/101/202/303) | Try 2, live (42/101/202/303) | Verdict |
|---|---|---|---|---|---|
| "The scarp is not sheer enough **now**" | Drop east of the crest in the first 200 / 300 m | 102 / 154 m | 93 / 128, 115 / 150, 88 / 120, 97 / 132 | 76 / 110, 93 / 136, 89 / 124, 93 / 133 | **Right.** All 4 live Seeds fall 18–44 m less than C3 by 300 m. Form 2 made Seeds 42 and 101 worse (-18, -14 m). |
| same | Height of continuous ground over 30° on the face (median) | 56 m | 50 / 75 / 59 / 64 | 42 / 51 / 42 / 59 | **Right** for the live Seeds; try 3 was at or above C3 |
| same | Steepest point of the median slope curve | 30° at 140 m out | 31–37° at 70–100 m | 25–31° at 90–110 m | C3's steepest ground sits further down the face, so its face is taller |
| "The flow on from the peaks is too much" | East: distance to 30 / 50 / 70 % of the drop | 180 / 280 / 500 m | — | 240/400/700, 200/320/520, 200/380/620, 220/380/620 | **Right** for 42, 202, 303 (100–200 m longer); Seed 101 close |
| same | West: drop in the first 300 / 600 m | 122 / 205 m | 66/104, 108/178, 45/96, 69/139 | 57/106, 95/176, 34/80, 82/149 | **Right**, strongly, for 42 and 202; 303 partly; 101 close |

What the check adds to the plan:
- C3's profile is a steep face to about 300 m with a sharp knee onto the floor. The Seeds match it for 200 m, then ease into a ramp. **Form A must make the face taller, not steeper**: carry the steep part down to about 300 m and end it in a knee.
- **Corrected 2026-11-24 (author caught it):** C3 is *not* symmetric. Only its total drop is similar within about 600–800 m (west 205 m by 600 m, east about 220 m). The shapes differ: the east is a steep face (about 155 m in 300 m) that ends in a knee near 340 m. **Re-corrected by the independent review (`m03-claims-review-2026-11-24.md`):** the west is *not* an even 17° slope. Its top 150–200 m is steep (up to about 30°), and then it settles to an even 15–16°. The 17° was an average over 800 m. The earlier "near-symmetric" line compared 600 m west with 500 m east. The Seeds' west side is too shallow near the crest (about 105 m by 600 m against C3's 205 m): that is the "broad block". The fix is a steeper, straight west slope, not a mirror of the east face. Read from `m03-plan-check-profiles.png`; the profile stops at 800 m, so the west slope further out is not checked.
- Possible bias: the Seeds are averaged from 4 m to 10 m (a 5 m blur), which softens them slightly. C3 is interpolated from contours, which softens it more. So the gap is not an artefact of the averaging (`unverified` beyond this reasoning).
- Not checked: whether "flow on from the peaks" means something along the crest (between peaks) rather than across it. This check reads it as across-strike only.

`unverified`: why the Seeds are wide. Suspects in `macro.py`:
- `dip_slope_power` 1.3 over `ridge_spacing_m` 2300: the west dip slope stays high near the crest.
- Form 2's `SADDLE_LIFT` raises the peaks between saddles, which raises their whole flank.
- `FLANK_EASE_MIN` 0.75 eases the riser wherever the lip slopes along strike. That softens the face beside every peak.

Form A starts with a one-dial cause check on each before fitting anything.

## The reconciled route

```mermaid
flowchart LR
  A["Form A: narrow spine, sheer face<br/>(critical)"] --> B["Form B: peaks on the spine<br/>(Form 2 re-fitted)"]
  B --> C["Form C: east floor<br/>(run-out to the valley)"]
  C --> D["Form D: west slope<br/>(spurs, specks)"]
  D --> E["Form E: crest line<br/>(bearing, bow)"]
  E --> F["Form F: masks<br/>(cliff band)"]
```

Simplified: the outliers (east ridge, check 7) stay read-only, as in the old route; pits and drainage come after Form F.

What changed from the old route (`m03-visual-audit-review.md` §4: scarp, lobes/gorges, west slope, crest bow, masks):
- **The scarp form becomes "spine and face".** Form 1 fitted the face's *angle* to C3 and passed check 1, but never measured the ridge's *width*. The width is what the author sees.
- **Form 2 folds in as Form B,** after the spine, and keeps its ideas: Seed-drawn saddles at C3's 280–920 m spacing, gullies heading at the saddles, crest rise-and-fall std fitted to C3's 42 m. It is re-fitted because a narrower spine changes how deep the saddles must cut. `FLANK_EASE_MIN` is dropped unless Form A shows it is needed.
- **The east floor gets its own form (C).** The old route had no form for it, and the audit's apron checks are info-only.

| Form | What the author should see | Measure the builder fits (C3, band ±25 %) | Dials (macro.py only) |
|---|---|---|---|
| A spine and face | Thin bright spine, contours packed on both sides, face reads as a cliff | East drop in the first 300 m: 154 m (116–192), with a knee onto the floor; top-half width 660 m (495–825), west 340, east 280; check 1 still passes | `dip_slope_power`, the west flank shape, `FLANK_EASE_MIN`; face angle only if the forks allow |
| B peaks | Chain of summit rings along the spine; slopes drop from each peak, not spread | Crest std 42 m (31.5–52.5); spine width held from A | Form 2 dials: `ridge_pinch_strength`, `SADDLE_LIFT`, `SADDLE_DEPTH` |
| C east floor | Lines stop about 300–400 m past the face; flat valley floor | Half-drop distance 280 m (210–350) | apron shape, `apron_width_*` |
| D west slope | Few long spurs, no speckle | Specks count (closed rings < 250 m) vs C3; west link ≥ 0.5 | `west_gully_*`, spur shape |
| E crest line | One straight NNE crest | Checks 5a/5b | `macro_warp_*`, `_structure` warp |
| F masks | Cliff band on the face only | Checks 6a/6b; gate cliff band | `generator.masks` |

Every form: at most 3 tries, stall rule (two tries with no visible change: stop). The guard stays: Part A 12/12, no Part B row that passed at c41975e fails, and no judged audit check that passes now fails. **Fork 2 below asks whether some Part B rows may move.**

How each run goes (the speed rule):
1. Run 4 Seeds (about 3 min).
2. Render the heightmap sheet (C3 + 4 Seeds) and send it, within minutes.
3. Print the form's measure and the guard in one line per Seed.
4. Next try, or stop.
- One fresh opus reviewer at the end of a form, not per try. Commit on a pass only.
- Split: none. All forms are coupled in `macro.py`, so one builder at a time.

## Discrepancies found

### In the data
| # | Discrepancy | Effect | Plan |
|---|---|---|---|
| 1 | C3 is interpolated from 10–20 m contours (Vicmap DEM spec). A true cliff of a few tens of metres falls between two contours, so C3 shows it as a steep slope. | Every "fitted to C3" slope band understates real cliffs. Check 1 rewards a 30° face. | Fork 1 |
| 2 | No measure covers ridge width, the fault the author sees. | Form 1 passed every check and still looks wrong. | Form A measures it; Fork 3 asks whether it joins the frozen audit |
| 3 | Gate rows tied to the broad cuesta: crest heights, dip-slope areas, cliff band 120–180 m. | Narrowing the spine will move them; the "no Part B regression" guard would block Form A. | Fork 2 |
| 4 | The gate cliff band fails Seed 101 (135 m at try 3), the author's closest Seed; Seed 303 at 180 m on try 2. | The gate and the author's eye disagree. | Fork 2 |
| 5 | Form 2 try 2 broke Part A stream bearing on Seed 202 (88.7 vs 84.8) and audit checks 1 (S42), 1b (S202/S303), 7a/7b (S42). | Try 2 cannot be committed as it stands. | Form B re-fits after A |
| 6 | Pits: Seeds 88–108, C3 1 (C3 is drained by design). The 4–6 m breach notches partly refill at 20 m. | Ragged contours. | After Form F (author: drainage noise is fine, pits are not) |
| 7 | Audit blind spots: 1b sees only 0–400 m; 5a accepts a NNW strike; 7a/7b bands rest on C3 alone; 7c/7d info-only. | An east ramp or a far bench passes unseen. | Form C measures the run-out directly |
| 8 | `test_macro_never_reads_a_dem_and_is_smooth` fails (0.0595 > 0.05); it already failed at try 3. | A red test in the suite. | Fix or re-baseline in Form A, with the reviewer |
| 9 | `Tools/data/relief_out/grampians/` holds try 3 output, not the live try 2. | A sheet made from it would show the wrong terrain. | Re-run before the first Form A picture |

### In the pictures
| # | Discrepancy (bottom row vs C3) | Form |
|---|---|---|
| 10 | Broad pale block under the peaks; C3 is a thin wedge (Seeds 42, 202 worst; 101 closest) | A |
| 11 | East slope runs on as an even ramp; C3 drops onto a flat floor | A, C |
| 12 | Summit rings sit on a plateau instead of on a ridge line; Seed 101's rings are rounder than C3's long rings | B |
| 13 | West slope speckled with small closed rings; C3 has a few long spurs | D |
| 14 | Crest bends NNW in the north (42), breaks into blocks (303) | E |
| 15 | C3's second ridge in the east third, with closed hills, is weak or missing | Outliers (read-only for now) |
| 16 | The old pictures (hillshade, contours alone) hid the width; the heightmap sheet shows it | This plan |

## Forks for the author

1. **How sheer?** C3 can't show a true cliff (data #1).
   - (a) Fit to C3 only. The face stays about 38–45° at 10 m, and narrowing the spine is what makes it read as a cliff.
   - (b) Allow a steeper band at the top of the face than C3 shows, up to vertical rock, sized from photos or research. That breaks "guided by C3" for this one feature.
   - Recommend (a) first, then judge the picture. Open (b) only if the narrow spine still doesn't read as a cliff.
2. **May gate rows tied to the old broad shape move?** These are crest heights, dip-slope areas and the cliff band (data #3, #4).
   - (a) Keep the guard as is. Form A may stall on it.
   - (b) Let those named rows move in Form A, with the reviewer confirming each move comes from the narrower spine. Every other row still holds. The gate files stay frozen; only the regression guard is relaxed for those rows.
   - Recommend (b).
3. **Does the spine-width measure join the frozen audit?**
   - (a) Builder's guide only; the author's picture is the pass.
   - (b) Add it as a judged check. That needs a reviewer and a re-freeze (about one hour).
   - Recommend (a) for speed, given the author's "This process should not take this long".

Out of this plan: Unreal import and scatter.

## Independent review (2026-11-24): both PASS WITH CONDITIONS
Two fresh opus reviewers. Plan and measures: `m03-review-2026-11-24-plan.md`. All generator scripts: `m03-review-2026-11-24-code.md`. The orchestrator spot-checked the main findings against the files; they hold.

The author's claims: **both confirmed** with independent code (east drop in the first 300 m: C3 159 m, live Seeds 112–140 m; west side: C3 117 m, Seeds 34–98 m).

What the plan must change before building:
1. **The band can't see the fault.** The ±25 % face band (116–192 m) already contains 3 of 4 live Seeds. Use a tighter band or a profile-shape measure.
2. **Wrong dials.** One-dial runs on Seed 42 show that none of the three suspects fixes the face:
   - The short face sits in the macro scarp itself: the 30° dial builds about a 24° face (C3 31°). Only a steeper face dial moved the drop (35° 133 m, 40° 141 m).
   - Width is set by `dip_slope_power` and `DIP_SLOPE_SHARE`; even at power 4.0 it is 1.7 × C3. Also missing from the plan: `bench_height_share` and `scarp_lower_deg`.
3. **Form A is two landforms** (scarp face and dip slope). Split it into A1 (face) and A2 (west back slope), per ARCHITECTURE §3 rule 6.
4. **The model premise.** C3 reads as a near-symmetric ridge in every 500 m band. `macro.py` builds a cuesta with a ~1.5 km dip slope. Dial fitting may stall: this is a fork for the author.
5. **Fork 1 already has an author ruling.** ARCHITECTURE.md §5 sets a two-tier cliff, ~90–120 m of > 30° plus ~90–110 m of talus. The later "guided by C3" ruling may supersede it: the author to confirm.
6. The width blame on Form 2 is overstated: it was 1,300–1,360 m at c41975e already; Form 2 added about 100 m.

Other findings (code):
- The uncommitted `macro.py` mixes two forms (scarp try 3 and Form 2).
- The smoothness test fails because of those edits (HEAD 0.0427, live 0.0595).
- Check 6a audits a 10 m copy of the cliff mask. The shipped 4 m mask is out of band on Seed 42 (4.42 % vs ≤ 4.23 %).
- `gen.score_test` fails (margin −1.48): the score printed on the sheets can't tell good terrain from bad.
- The west-gully warp is Seeded noise at 150/75 m, against §3 rule 3 (pre-existing, author round 4; needs a ruling).
- Discrepancy #9 is corrected: `grampians/` holds Form 2 try 3, not scarp try 3.
- Suite: 1 failed, 94 passed, 6 skipped, 8 xfailed.
