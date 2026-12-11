# Review brief
You are the reviewer. You can only send back. Try to disprove the claim. You have no builder notes by design.
Reply with exactly one of: `send-back: <reasons, numbered>` or `no fault found`; then a section `What the author might rule the other way:` (one line each), then `Next prompt:` in five parts (what is wanted, where it was seen, what done looks like, what not to touch, how to prove it).

## Claim (the builder's one line)
Tools/compare/ draws one sheet (plain, highlighted, contours) of C3, C5, the old engine's Seeds 42/101/202/303 and the new engine's crest try 4; C3 and every Seed panel are north up (C5 reported only); the old engine's heights are saved as a fixed yardstick (two runs, same heights); at 560 px the plain panels equal the crest card's try 4 sheet.

## Criteria (as agreed at the go-ahead, verbatim)
Approved: author, 2026-12-11, "Y" (to the page as shown). level: Engineer.

# The comparison sheet, with the old engine saved as the yardstick

1. **Your words:** "C" (to "which gap first: (a) the comparison sheet plus the old engine's saved output for the four Seeds, (b) the composition rule, (c) both, one after the other"). This page is (a); (b) gets its own page after.
2. **Method:** the usual way is a fixed contact sheet: the same crops, scale, light and blur every time, real ground beside the candidates, made by one script so nobody hand-picks the view. The crest card already does this by hand (`.scratch/crest-line/scripts/sheet.py`), and so did the old engine's `Tools/relief/tests/gate_sheet.py`. Route: one new script, `Tools/compare/`, that reads any heights (old engine, new engine, a layer step) and draws one sheet: **row 1** C3 and C5, **row 2** the old engine's Seeds 42, 101, 202 and 303, **row 3** the new engine's same Seeds. 20 m block mean hillshade, the same sun. Three versions: plain; highlighted (crest line with peaks and saddles, valley low line); and contours. Dip valleys, the apron foot and the geomorphon map get added when their layers are built (the card's full list), not now. Nothing on the sheet ranks or scores.
   - **The yardstick:** run `Tools/relief/` as frozen (its git commit recorded) for the four Seeds in its own `Tools/.venv`, twice. Save the heights (git-ignored, `Tools/data/yardstick/`) and a small tracked record of each Seed's hash, commit and NumPy version. The run time per Seed is unknown; I'll say how long after the first one.
3. **Hypothesis:** one script can put old, new and real ground side by side, the right way round, with the old engine's output fixed for good. It's wrong if: the two old-engine runs give different bytes; a panel is mirrored or flipped (the old engine stores south as row 0, the new one north as row 0; checked by C3's summit, and each Seed's crest summit, landing in the north on every panel); or the crest sheet's try 4 panels drawn by the new script differ from the crest card's own picture.
4. **Tries:** at most 2. Checks: same bytes on both old-engine runs; the orientation check above; try 4's crest panels match the crest card's sheet by eye (and by pixel difference after the same blur). Second try only if one check fails with a new cause.
5. **Who judges:** you, on whether the sheet shows what you need. **Try this:** open the plain and highlighted sheets; look for whether you can compare the old and the new Seed for Seed against C3 and C5, and whether anything you'd want to see is missing or too small to read. The checks above are the script's part.
6. **level: Engineer** (on the `crest-line` branch; no push).
7. **Out of scope:** the generator's shapes (`Tools/pgen/crest.py`); `Tools/relief/` (run, never edited); the measures skill (`backlog-terrain-measures-skill`); the composition rule (gap b); Unreal; the dip-valley, apron and geomorphon highlights.
8. **Looks open?** The layout is fixed by the card and 02 (C3 and C5 beside the Seeds, 20 m, plain and highlighted, contours). One thing open: panel size. The 60 KB image hook made 300 px sheets once (lesson 29); this sheet is for your eye, so panels are full size (D8: the hook must not cap your sheets).
9. **Reviews:** a fresh `claim-review` with the taste screen before you see it, because it's a picture you judge. The byte and orientation checks need no reviewer.
10. **Code:** this session builds it, no subagent. It owns `Tools/compare/` (new) and `Tools/data/yardstick/` (git-ignored output), and adds `Tools/compare` to the commit lint's scope. It runs `Tools/relief/` without editing it. Ponytail: on, switch off? Commits by path.

## Project
- **Reading checked:** the sheet crops C3 and C5 from the DEM at the crest card's positions; it writes no new reading or "keeps" list, so the reviewer's DEM check has nothing new to check. The valley low line drawn on C3 and C5 is a detector, not a reading; it's shown, not checked against words.
- **Judge on the card:** `judge: author` (already on `backlog-relief-compare-sheet-2026-12-11`).
- **Criteria linked:** same bytes (check: two-run hash compare); orientation (check: summit-in-north per panel); try 4 match (check: pixel difference); "shows what you need" (no check: your eye).
- **Seeds:** all four, both engines.
- **m03 lessons:** 2 (the 20 m blurred visual sheet decided passes: kept), 29 (the 300 px sheets hid detail under 10-15 m: panels full size), 8 and 25 (numbers matched while the picture was wrong: the sheet shows no score). This sheet differs from `gate_sheet` by carrying the old engine as its own row.
- **Common route:** `Resources/Docs/Explainers/m03-terrain-approaches.md` (generation route; this page is the viewer, not a route).
- **Page hash:** `tools/ticket.py` doesn't exist yet; the page is approved by your reply.
- **Taste file:** `claim-review --taste` as above.

## The author's words (typed text only; pasted text is the session's)
# Yardstick: the author's prompts, typed text only

Project D:\Unreal\Projects\PGenAusLandscape; window start to now; 8 prompts. Pasted text is marked and not quoted here; a quote found only in pasted text is the session's words, not the author's.

## q-c9912f | 2026-12-11T06:27:56Z | session 79739f44 | typed
We have rebuilt the harness and we have evaluated the generator including A/B testing, reverse engineering and establishing a new crest method and acceptable drifts/rules

We now need to decide what to do with the existing engine - whether to discard and rebuild or modify

And we need to decide what done looks like to finish m03

We also need to close any other open gaps that hinder this process, including a tracking card

## q-af225c | 2026-12-11T06:30:38Z | session 79739f44 | typed
While the history in m03 may be insightful. I think it should be closed as a fail with the unreal import cut to another card.

This is a new effort and should be tracked as much

## q-26858d | 2026-12-11T06:32:58Z | session 79739f44 | typed
A

## q-c1da7c | 2026-12-11T06:33:26Z | session 79739f44 | typed
A

## q-0a9340 | 2026-12-11T06:33:54Z | session 79739f44 | typed
C

## q-2b6037 | 2026-12-11T06:34:18Z | session 79739f44 | typed
A

## q-225b16 | 2026-12-11T06:35:23Z | session 79739f44 | typed
C

## q-21e19f | 2026-12-11T06:37:57Z | session 79739f44 | typed
Y

## Change since HEAD (HEAD be65775)
```
(no tracked changes)
```
New untracked files:
.claude/go-ahead/2026-12-10-rule-reject.md
.claude/go-ahead/2026-12-11-compare-sheet.md
.claude/go-ahead/2026-12-11-pgen-env.md
.claude/go-ahead/2026-12-11-taste-screen-gate-try2.md
.scratch/clean-harness/assets/08-brief-check.md
.scratch/clean-harness/assets/recommendations.md
.scratch/clean-harness/issues/17-reddit-and-talk-ideas.md
.scratch/compare-sheet/check_try4.py
.scratch/compare-sheet/check_try4.txt
.scratch/compare-sheet/out/first_contours.png
.scratch/compare-sheet/out/first_highlight.png
.scratch/compare-sheet/out/first_orientation.json
.scratch/compare-sheet/out/first_plain.png
.scratch/compare-sheet/review/brief-1.md
.scratch/compare-sheet/review/words.md
.scratch/compare-sheet/review/words.md.json
.scratch/crest-line/out/try4_saved/seed101.json
.scratch/crest-line/out/try4_saved/seed101.npz
.scratch/crest-line/out/try4_saved/seed202.json
.scratch/crest-line/out/try4_saved/seed202.npz
.scratch/crest-line/out/try4_saved/seed303.json
.scratch/crest-line/out/try4_saved/seed303.npz
.scratch/crest-line/out/try4_saved/seed42.json
.scratch/crest-line/out/try4_saved/seed42.npz
Resources/Docs/Explainers/clean-harness-08-at-a-glance.md
Resources/Docs/Handoff/process-review-2026-12-08-ai-gamedev-reddit.md
Resources/Docs/Handoff/process-review-2026-12-08-spec-driven-development.md
Resources/Docs/Handoff/process-review-2026-12-10-claude-md-rules.md
Resources/Docs/Handoff/skill-adoption-2026-12-08.md
Resources/Docs/Handoff/skill-adoption-2026-12-08/terrain-measures-draft-SKILL.md
Resources/Docs/Handoff/skill-adoption-2026-12-08/test-design-and-verdicts.md
Resources/Docs/Handoff/skill-adoption-2026-12-08/test-run-measure.py
Resources/Docs/Handoff/skill-adoption-2026-12-08/test-run-result.md
Resources/Docs/Kanban/backlog-unreal-import-2026-12-11.md
Resources/Docs/Kanban/done/m03-terrain-modelling-2026-11-11--grampians-generator--visual-audit.md
Resources/Docs/Kanban/done/m03-terrain-modelling-2026-12-11.md
Resources/Docs/Kanban/m03r-generator-rebuild-2026-12-11.md
Resources/Docs/Visuals/clean-harness-06-checks.svg
Resources/Docs/Visuals/clean-harness-08-loop.svg
Resources/Docs/Visuals/clean-harness-08-where.svg
Tools/compare/__init__.py
Tools/compare/sheet.py
Tools/compare/yardstick.json
Tools/compare/yardstick.py

```diff

```

## Pictures (open each with Read)
- D:\Unreal\Projects\PGenAusLandscape\.scratch\compare-sheet\out\first_plain.png (837055 bytes, sha256 f469a832f21d9ff7)
- D:\Unreal\Projects\PGenAusLandscape\.scratch\compare-sheet\out\first_highlight.png (871807 bytes, sha256 f79ef4e05bc40a02)
- D:\Unreal\Projects\PGenAusLandscape\.scratch\compare-sheet\out\first_contours.png (273271 bytes, sha256 2319ae9e1117a731)

## Taste record (the author's past rulings, verbatim)
Screen is ON: you may send back on look. Each look reason names the taste row or reference picture the work breaks. The author still signs every pass; list each look send-back with its picture.

# Taste record

The author's past rulings on how the Patch looks. The reviewer screens a claimed pass against it before the author sees it, and the author still signs every visible pass (ledger D14, amended 2026-12-11: "Claude screens; you still sign").

screen: on (trial to the milestone close, from 2026-12-11)

- **Who reads it:** the `claim-review` reviewer only, passed in with `brief.py review --taste`. It never goes in a builder's brief, because examples narrow what a builder tries.
- **Fail trigger:** the author sees a look send-back on a sheet and says they'd have accepted it. Then this line becomes `screen: off (<date>, <try>)`, and the author sees every try again.
- **Adding a row:** the author's words verbatim, found in the prompt log (`brief.py yardstick`), with the prompt id. Nothing else: no restatement, no verdict label, no reading. Claude's own readings never go in this file.

## Reference picture

- C3 plain hillshade, 20 m: `Resources/Docs/Visuals/m03-reading/c3_20m_plain.jpg`

## Rulings

| # | Date, prompt | The author's words (verbatim, the whole record) | Picture |
|---|---|---|---|
| 1 | 2026-12-08, q-d32ed4 | "X is better" | `D:/clean-vs-harness-sealed/seed42_whole_C3_X_Y.jpg`, `D:/clean-vs-harness-sealed/seed42_se_C3_X_Y.jpg` |
| 2 | 2026-11-28, q-91d507 | "this is being way to fiddly trying to exactly match c3." … "the only issue i see by eye is the ravine: its too straight in bearing and not squigly enough along its shape" | none |
| 3 | 2026-11-28, q-01904a | "Apron looos good. Creek looks like seismograph. The amplitude is too big" | none |
| 4 | 2026-11-20, q-2aed90 | "to my eye the output in step three shows too little amplitude in its waves (the crest is too straight)" | none |

Notes (provenance only; how to read the words is the reviewer's job):
- Row 1 picture file names: `seed42_*_C3_X_Y.jpg`, Seed 42, plain hillshade, 20 m.
- Rows 2-4 name no picture: the logs don't record which file the author was looking at.
- Cut 2026-12-11 (author: "cut"): three rulings on how to compare (blur vs blur, compare images before presenting, "not a visual check"), because they aren't about look.

## Not added

- **Forms 1-5 as accepted shapes.** The map treats them as passed. `Tools/relief/ARCHITECTURE.md` §2.1 marks forms 3, 4, 5 and E1 "**needs author sign-off**", and no sign-off was found in the prompt log. The author, 2026-12-11 (closing ticket 21): "I can't really judge whether the heightfields look correct taste wise. I can only point out perceived discrepancies", then "Which I have done in the past and the changes have reflected that and got us closer to target". So they don't go in as accepted shapes: a signed pass means no discrepancy seen, not correct. The discrepancies the author named are the rows above.

Reference pictures (open each with Read):
- D:\Unreal\Projects\PGenAusLandscape\Resources\Docs\Visuals\m03-reading\c3_20m_plain.jpg (sha256 a7e30a52c5c15e61)
- D:\clean-vs-harness-sealed\seed42_whole_C3_X_Y.jpg (sha256 54e6bc28a67e198b)
- D:\clean-vs-harness-sealed\seed42_se_C3_X_Y.jpg (sha256 7791afb78e291e7c)
