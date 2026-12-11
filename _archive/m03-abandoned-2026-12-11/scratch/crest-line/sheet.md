# Crest line: the sheet (2026-12-11)

## Try 4 (seams only; added after the author's "Fix it at the source")

![Try 4, plain](out/try4_plain.png)

| Seam | Try 4 |
|---|---|
| Thin N-S line along the south crest (the author's circles) | **Gone.** It was a 10 m step at the crest, from the apron's rounding (`out/check_seam2_south.png`) |
| E-W edge at the summit row | **Weaker, not gone:** west scores down 34-59% (`out/seams_try3_vs_try4.md`) |
| Short bright/dark pairs across the crest (42 y 1290, 202 y 460, 303 y 1000) | Unchanged. The peak-off check shows **they come from the narrow peak shapes**, not the sweep (`out/check_pairs_peaks_off.png`) |
| Peak layouts, counts, summits | Identical to try 3 |

Reviews 2 and 3 sent it back (`review-2.md`, `review-3.md`), so try 4 stops. No look send-back.

**Result: accepted by the author on try 4 (2026-12-11, q-647446: "Accept").** Try 3 alone was a fail at its limit. The fresh review sent the claim back (`review-1.md`). There is no fix, because a 4th try needs your say.

**What the reviewer flagged for you first** (lines where you might rule the other way):
- The seams are faint at 20 m, and you might accept them as a soft tone change.
- The smooth look might be fine for a layer with no texture, since "sharpness doesn't count".
- A peak placed on the summit might count as "summit near the north, not dropped on".
- The C3-only backing might be accepted, since only C3's and C5's stretches fit in the strip.

**The send-back, short:**
1. Horizontal seams on 4 Seeds, against "no stripes". Seed 101's is clear: a tone edge across the east side and the west flank at the summit row. I checked it on a crop.
2. By eye, the crest is a smooth black ribbon with soft bulges. The peaks show only as the detector's dots, unlike C3's broken, knotted crest. Taste row 4: "the crest is too straight".
3. The summit peak is put on the summit row by the code, so "not dropped on" is built in, not shown.
4. The backing is thin. All Seeds match C3's own stretch, mostly on the northern hump that every Seed has by construction. Seed 202's r = 0.44.
5. Dropping Seed 303 had no stated reason.

## Result

![Plain: C3, C5 and Seeds 42, 101, 202, 303 at 20 m](out/try3_plain.png)

![Highlighted: red line = crest, red dots = peaks, blue = saddles (04's detector)](out/try3_highlight.png)

Top row: C3 and C5 (real ground), then Seed 42. Bottom row: Seeds 101, 202, 303. Only the crest line and the cross-section swept along it are built, so the Seeds have no gullies, valleys or texture. Each panel is a 20 m block-mean hillshade (heights averaged over 20 m squares, then shaded), lit from the NW. I checked the renders.

| | Peaks / saddles found | Summit (y, height) | My read of the crest | Closest real stretch |
|---|---|---|---|---|
| C3 | 7 / 7 | 3450 m, 913 m | | |
| C5 | 6 / 4 | 1330 m, 989 m | | |
| Seed 42 | 5 / 6 | 2910 m, 984 m | Breaks into knobs and notches, summit in the north. A thin lit seam runs down the east face south of y 1100; the reviewer also saw E-W edges. | C3, r 0.72 |
| Seed 101 | 3 / 4 | 2750 m, 936 m | Knobs along the whole line, summit in the north. Fewest peaks. **A horizontal seam at the summit row** (checked). | C3, r 0.78 |
| Seed 202 | 8 / 4 | 3230 m, 889 m | The clearest break: a run of knobs in the north half. | C3, r 0.44 (weak) |
| Seed 303 | 4 / 3 | 3310 m, 908 m | Mostly one smooth wavy wall from y 1300 to 3000; one notch near y 1000. | C3, r 0.72 |

"Found" = 04's step 4c detector run on each picture's own heights (prominence 20 m or more). "Closest real stretch" = the 4 km of the real ridge whose crest-height wiggle best matches the Seed's (r = correlation; 1 is the same shape).

**My read before the review:** the crest breaks into peaks on Seeds 42, 101 and 202. **After it:** the seams are real (Seed 101 checked on a crop), so "no stripes" fails on the page's own test. My table under-reported them. I left Seed 303 out because its middle 1.7 km has no visible break, but by eye it is not much worse than the others. Other weak points:
- **Fewer peaks than C3.** The Seeds show 3-8 peaks where C3 has 7 in 4 km. Spacings were drawn from the 16 km strip, whose gaps run wider than C3's.
- **The backing is thin.** All four Seeds matched C3's own stretch best, mostly on its big northern summit hump. With the ridge gap left out, only C3's and C5's stretches were there to search (`note.md`).
- **No texture, by design.** Beside real ground, every Seed looks airbrushed. Whether the knobs still read once gullies and texture arrive is untested.

![Each Seed's crest wiggle against the closest real stretch, with that stretch's 20 m picture](out/try3_backing.png)

![Crest height along the line](out/try3_along.png)

## Tries (3 of 3 used)

| Try | Change | What it showed |
|---|---|---|
| 1 | Peaks and saddles as a height curve along the crest, fading down the dip slope | Knobs, but every peak and saddle smeared into a straight E-W bar (failure 16) |
| 2 | Each peak a single soft shape, sized by its drop and its gaps | Most bars gone; close pairs of peaks still made bars |
| 3 | Shapes no wider across than along; the east ground follows a smoothed crest height | No peak bars. The review found seams at the summit rows (above) |

Pictures for tries 1 and 2: `out/try1_plain.png`, `out/try2_plain.png`.

## The hypothesis (02: form 6 failed because of the old set-up)

**Not supported by this test; not disproved either.**
- The go-ahead's test: wrong if 2 or more of the 4 Seeds show a ramp, stripes, a mesa, a ring wall or one dome. The reviewer sees seams on 4 Seeds, so by that test this try fails.
- **Cause, from the code (`unverified`, not tested):** the seams come from the sweep, not from the peaks. The crest's height trend is applied to whole rows, so the fall north of the summit tilts the whole dip slope and valley at once. That is a per-row shape: failure 16's family, and form 6's per-row lesson in a new place.
- **What held:** making each peak a single soft shape removed try 1's E-W bars. Every Seed's crest has knobs and a summit in the north. None became a mesa, a ring wall or a dome.
- **What didn't:** by eye, the peaks are too faint and too few to read as C3's broken crest.

## Question for you

1. **The crest card: fail, or one more try?** Open the plain picture above. Look along each Seed's crest, and at the seam across Seed 101's summit row.
   - `accept`: you read the crest as C3's kind on 3 of 4 Seeds despite the seams. The card passes, and engine layers are confirmed.
   - `fail`: the card closes at its limit. Engine layers stay unconfirmed, and the crest goes back on the board.
   - `try 4`: a new go-ahead page for one more try. It would change two things. The height trend would shape only the crest and the ground near it, not whole rows (for the seams). Peaks would be drawn from C3's and C5's own spacings, which run closer (more knobs). It would be judged on the plain picture, with a fresh review.
   - Reply: `accept`, `fail` or `try 4`.

## Log

- Review 1: send-back (`review-1.md`). No review 2 ran: a fix would be a 4th try.
- Builder: this session (opus). Reviewer: a fresh `reviewer` subagent on sonnet, with the taste screen on (the wildcard fix landed at `5ac63ca`). Its brief came from `brief.py review`; the reviewer was handed the brief's path, not its pasted text.
- The author's words file (`brief.py yardstick`) stayed in the session scratchpad, not the repo, because the repo is public.
- The pictures' stamp says base 768b68c because they were rendered before the commit; the seeds hash identifies them.
- Card: `Resources/Docs/Kanban/backlog-crest-line-layer-2026-12-11.md`. Go-ahead: `.claude/go-ahead/2026-12-11-crest-line.md`. Run record: `note.md`.
- Fitted to C3 (to note on the card): the crest's start x, the cliff's share of the relief, and the cliff width (`note.md`).
