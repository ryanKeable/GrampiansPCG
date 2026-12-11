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
