Approved: author, 2026-12-11, "Fix it at the source in a sub agent and report back" and "Oh I see the vertical seam at the bottom of the crest", after the seam picture (`.scratch/crest-line/out/seams_try3.png`) and the options `accept` / `fail` / `try 4`. Read as `try 4`, limited to the seams: the author didn't take up the closer peak spacing. level: Director.

# Crest line, try 4: remove the seams at the source

1. **Your words:** "Fix it at the source in a sub agent and report back." "Oh I see the vertical seam at the bottom of the crest."
2. **Method:** fix the cross-section sweep (`crest.py`) where each seam is made, rather than blurring or covering it with later layers (blur check: `out/blur_check_seed101.png`).
   - **E-W seams** (yellow in `seams_try3.png`): the crest's height trend sets the whole row's relief, so the fall north of the summit tilts the whole dip slope at once. Fix: the trend shapes the crest and the ground near it; the dip slope's far part and the valley follow a smooth, slowly varying level.
   - **N-S seam at the bottom of the crest.** The author circled it (picture sent in chat, 2026-12-11): the south part of the crest, from about y 1800-2100 to the south edge, on all four Seeds. A thin bright N-S line runs along the west edge of the dark face, so the crest looks doubled there. The cause isn't known yet; the builder shows it on one Seed before fixing. (My first reading, a level bench along the cliff's foot, is fixed only if a check shows it is real and visible.)
3. **Hypothesis:** both seams come from the sweep's construction, not from the peaks. Wrong if, after the fix, the seams are still there, or the knobs and the summit are lost.
4. **Tries:** at most 2. Each one is checked with the 20 m plain picture and the seam marks (`seams.py`), and every change is checked first: show the seam is gone on one Seed before running all four.
5. **Who judges:** the author. A fresh `claim-review` with the taste screen comes first.
   `Try this:` open `.scratch/crest-line/out/try4_plain.png` beside `try3_plain.png`, and look for the summit-row edge and the line along the foot of the crest.
6. **level: Director.**
7. **Out of scope:** peak placement and spacing (streams 1 and 2 stay as they are, so the layouts match try 3); the faint-peaks point from review 1; `Tools/relief/`; other cards; Unreal; no push.
8. **Looks open?** No.
9. **Reviews:** one `claim-review --taste` (reviewer on sonnet). A send-back: fix once if a try is left; a second send-back stops.
10. **Code:** one builder subagent (fresh, general-purpose, opus) owns `.scratch/crest-line/scripts/crest.py`, `seams.py` (output name only) and `out/try4_*`, `out/seams_try4.png`, `out/crest_try3.py.txt`. Ponytail: on. The builder doesn't commit; this session commits by path. The brief carries facts and says "report even if unfinished".
