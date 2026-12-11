Approved: author, 2026-12-11, "Y" (to the page as shown, after the a-only edit). level: Engineer.

# The crest split: the crest line and the sweep become two items

1. **Your words:** the M03R card (2026-12-11): "the next step is the crest split, a small visible change (the peaks' east side), before layer 2." (from `Tools/pgen/COMPOSITION.md`, written on your "C" and "Y"). The brief for this session: "continue from" the board.
2. **Method:** the usual way to split a stage that does two jobs is to move each job into its own function behind a fixed interface, keep every random draw in place, and prove with a difference map that only the intended part moved (a golden-output refactor). Route: as `COMPOSITION.md` says:
   - `crest.py` keeps the **crest line** (planform, trend, peaks, saddle level `B`, the peaks' shape term). New `sweep.py` takes the **sweep** (dip slope, cliff, apron, valley floor, east rise). `generate()` adds them: sweep plus peak term.
   - **The peaks' east width** stops reading the cliff width (`Wc / 3`) and is drawn from a new stream, `crest.peak_east` (number 5). No other stream's draws move.
   - **The 20 m floor** belongs to the sweep (its least relief). It never binds on Seeds 42, 101, 202 or 303 with today's dials (smallest relief before the floor: 54 m), so this moves no heights there.
   - **The valley tie** (the valley floor follows the apron's foot) stays in the sweep until a valley line exists, as the page says.
   - **Carriers, built now:** a locality test (change one item's stream: only its own term and its dependents' change, on all four Seeds) and an import check (item modules don't import each other) in the same test file. No new package (Import Linter isn't installed; the check is a few lines of `ast`).
3. **Hypothesis:** the split moves only the peaks' east side. Wrong if any height west of the crest line changes (expected 0.0 m exactly), or if anything changes farther east than the peaks' shapes reach.
4. **Tries:** at most 2. Each is judged by the difference map (new vs try 4, all four Seeds), the locality test, the lint (ruff, mypy --strict, vulture), then the sheet.
5. **Looks open?** No. The east width is one south and one north width per Seed, in the ranges try 4 already gave (south 150-200 m, north 100-133 m): the same kind of width you accepted on try 4, drawn on its own. Weak spot: the bulge no longer follows the cliff, so where the cliff is narrow it reaches a little farther down it (at most 0.44 of the cliff's width, against 0.33 now). A width per peak would be a new look nobody asked for: listed on the board as an idea, not built.
6. **Who judges:** you. Try this: open `.scratch/crest-split/out/split_plain.png` (rows: C3 and C5, try 4, the split) and `split_diff.png` (where the heights moved); look along the cliff below each peak: does the crest still read as C3's kind?
7. **level: Engineer** (on `crest-line`; no push).
8. **Out of scope:** layer 2 and its two questions (yours, next); the valley tie; the summit-row edge and hairlines; `Tools/relief/` and `Tools/compare/` (the sheet tool is read, not edited: the split's sheet is a small script in `.scratch/crest-split/` that calls it); Unreal; other sessions' uncommitted files.
9. **Reviews:** one `claim-review` with the taste screen (`taste.md`), because the change is visible; then you.
10. **Code:** this session builds it, no subagent. It owns `Tools/pgen/crest.py`, `Tools/pgen/sweep.py` (new), `Tools/pgen/streams.py`, `Tools/pgen/__init__.py`, `Tools/pgen/test_items.py` (new), the "Where today's crest layer sits" part of `Tools/pgen/COMPOSITION.md`, `.scratch/crest-split/` (new), and the M03R and layout cards. `build()` stays as the name `.scratch/crest-line/scripts/crest.py` imports. Ponytail: on, switch off? Commits by path.

## Project
- Reading checked: no DEM read in the generator; the sheet reads C3 and C5 through `Tools/compare/` unchanged.
- Judge on the card: `judge: author` (the M03R card already says so).
- Seeds: all four, as above.
- m03 lessons: 13-15 (a shared base shape moved other forms) are the reason for the split; this try differs by removing the cross-item read instead of patching around it. 22 (prominence above the col): the peaks keep sizing by their own drop.
- Page hash: `tools/ticket.py` doesn't exist yet; the page is approved by your reply.
