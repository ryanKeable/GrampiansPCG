---
id: "backlog-relief-compare-sheet-2026-12-11"
status: "ready-to-test"
review: "run 1: send-back (review 1: unsaved pixel result, C5 orientation unexplained, yardstick.json from an older script, C5 edge line), fixed; review 2: no fault found, taste screen on. Files: .scratch/compare-sheet/review/"
priority: "medium"
assignee: null
epic: "m03r-generator-rebuild-2026-12-11"
dueDate: null
created: "2026-12-11T00:00:00.000Z"
modified: "2026-12-11T00:00:00.000Z"
completedAt: null
labels: ["backlog"]
judge: "author"
order: "c3"
---
# relief-compare: the sheet the author judges

Moved here from clean-harness ticket 19 (the lint base, 2026-12-11): it needs the generator layout or measure scripts, so it isn't a commit-time lint. Rows S1-S23 and T1-T6 are from 06's standard (`C:\clean-review-06\out\06-standard.md`); ledger rows in `.scratch/clean-harness/assets/recommendations.md` (untracked, not linked).

## Scope

08 Part B: write our own. One script builds one sheet at 20 m: C3, C5 and the Seeds side by side, plain hillshade; the same sheet highlighted (crest, saddles, valley low line, dip valleys, apron foot, geomorphon map); the contour pair. A short skill says when to make it, and that the sheet, not a ranked list of numbers, goes to the author. Merge with 06's claimed-pass sheet rather than build both. `judge: author`: the author says whether the sheet shows what they need.

## Run 1 (2026-12-11, M03R): the sheet and the yardstick
Go-ahead `.claude/go-ahead/2026-12-11-compare-sheet.md` (author: "Y"). Built `Tools/compare/`: `yardstick.py` (runs `Tools/relief/` unedited, default recipe: forms 1-5 on, form 6 off) and `sheet.py` (rows: C3 and C5; the old engine's Seeds; the new engine's Seeds; plain, highlighted and contour sheets, 20 m, north up). Output of this run: `.scratch/compare-sheet/out/first_*.png`, with the new row showing the crest layer's try 4.
- Same bytes: two old-engine runs (`run1`, `run2`) give the same heights on all four Seeds (`Tools/compare/yardstick.json`, commit 88d3545 of `Tools/relief/`, NumPy 2.5.5). About 20-25 s a Seed. Heights in `Tools/data/yardstick/` (git-ignored).
- Orientation: summit in the north half and crest in the west half on C3 and all eight Seed panels. C5 fails this check because its real summit is in its south half (y 1330 m, the same as the crest card's own numbers) and its crest lies east of the middle: the check fits C3 and the Seeds, not C5. C5 comes from the same DEM array as C3, so it isn't flipped.
- Try 4 match: the plain panels for C3, C5 and the four Seeds equal the crest card's `try4_plain.png` pixel for pixel (largest difference 0; `.scratch/compare-sheet/check_try4.py`).
- Lint: ruff, ruff-format, mypy --strict and vulture pass on `Tools/compare/`. Flag: Pillow is not in the generator's lock, so `sheet.py` marks its Pillow import `type: ignore[import-not-found]` and mypy reads Pillow as untyped.
- Seen on the render (not a fault in the heights): on C5 the valley low line runs along the east edge, because the lowest ground east of C5's crest is the crop's edge. The 100 m contours are only a little darker than the 20 m ones.

### Review (2026-12-11)
**What the author might rule the other way** (review 2, shown first): C5 is report-only for the orientation check (its own flags read false); the try 4 pixel match was proved at 560 px while the delivered panels are 520 px (same drawing code); row 1 has empty space right of C3 and C5; the valley low line is jagged on the new row.
- Review 1 sent back four faults, all fixed: the pixel result is now saved (`.scratch/compare-sheet/check_try4.txt`, 0 on all six panels, at 560 px, stated); C5 is reported only, with the reason in `first_orientation.json` (`orientation_ok: true` on C3 and the eight Seeds); `yardstick.json` rewritten by the current script (run2 rerun, same heights); the valley line is left out where its lowest ground is the crop's edge (within 100 m) and in pieces under 300 m, which removed C5's edge line.
- Review 2: no fault found. Not checked by it: npz file bytes (the record hashes the heights in memory); a deliberately flipped panel failing the check. Noted, not faults: the contour sheet's header names the light; the old grid drops its last 4 m node row and column.
- Awaiting the author's look: `.scratch/compare-sheet/out/first_plain.png`, `first_highlight.png`, `first_contours.png`.
- **The author, 2026-12-11: "Y"** to "Does the sheet show what you need?", after seeing the three sheets. The status moves to `verified` by the author's hand (the gate allows only the author).
