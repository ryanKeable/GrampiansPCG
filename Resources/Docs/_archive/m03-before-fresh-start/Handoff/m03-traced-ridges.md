# Handoff: trace C3's ridge lines, match them before erosion (2026-11-19)

## What the author wants
The Patch's ridge lines should match C3's **before any erosion**. Trace C3's crest lines, keep their big bends, and let the Seed add the small wander back. Tune the wander until the crest comparison matches C3. Then the author looks. The erosion pass comes after the author signs off the ridges, not in this session.

## Why
Iteration 10 of the direct-ridges card passed all 12 checker numbers, but its hillshade doesn't look like C3. It has straight crests, comb-like parallel rills and rough floors. Measured causes and tests: `Resources/Docs/Explainers/m03-direct-ridges-relief-gap.md`. Running our erosion on C3 itself kept C3's branching drainage, so the fault is in the drawn surface, not the erosion. The ridge lines get fixed first.

## Author rulings (2026-11-19, after iteration 10)
1. **Ridge lines:** trace C3's crest lines, smooth them to a few control points (their big bends), then add Seed wobble to the line's position and height. Ridges sit where C3's do.
2. **Which crests:** all crests C3 shows with at least 20 m prominence, using the checker's crest rule (`Tools/landforms/measure.py` `trace_crests`). That means the main ridge plus the smaller ridges and benches (the hard-rock groups).
3. **Match test:** numbers first, then the author's look (thresholds below are placeholders, mine, not sourced).
4. **No single K:** "one K everywhere" is withdrawn; it is inaccurate. The erosion pass will use K by rock. *Where* the rock map comes from (the `Tools/forces` stack, or hard and soft bands drawn with the ridges) is **not decided**. Ask the author when erosion starts. Don't do erosion in this session.
5. **Fresh session** for this loop, so each picture can be looked at.

Still in force from the first handoff (`m03-direct-ridges.md`):
- C3 measurements stand in for citations on this card.
- Tuning to C3 is allowed; log every change.
- Seed 42 only.
- Don't open the held-out windows (`check.json`, A, C2, C4, C5, C6).
- Don't commit, and leave other sessions' files alone.

## Method
1. **Trace C3:** run `trace_crests` on C3 at 20 m (`ridges.c3ref.load_c3`, row 0 = north). For each crest, keep its cells and heights.
2. **Smooth:** fit each crest's position across the strike, and its height, against distance along the strike, with a few control points (start about one per km; that is a placeholder). Extend each line past its ends so the 1 km padded margin has ridges too (`Tools/ridges/model.py` pads and crops).
3. **Draw:** the cuesta cross-section from `model.py` (steep east face, concave foot, dip slope west) around each line, with heights from the traced line. Smaller crests get their own smaller heights and widths. The Seed adds wobble to position and height along each line.
4. **Tune the wobble** (amplitude and length) until the match test passes. Change the smoothing only if the big bends are wrong.

## Match test (before erosion)
Measure C3 and the drawn Patch with the same script; the scratch `diff.py` measures are a starting point.

| Measure | Target | Pass |
|---|---|---|
| Crest-line position against C3's traced line | 0 | median distance at most 60 m |
| Big-bend wander (main crest about a straight line) | C3: 128 m | within 25 % |
| Small wander (crest about its own smoothed line) | measure C3 first | within 25 % |
| Crest height by thirds, north / middle / south | C3: 877 / 615 / 515 m | each within 50 m |
| Crests per east-west line, 6 lines | C3: 1, 1, 2, 3, 1, 1 (15 m prominence, `diff.py` rule) | equal on at least 5 of 6 |

Report the 12 checker numbers too, but don't gate on them: before erosion, the drainage numbers mean little.

Then **stop and show the author**:
- the side-by-side picture;
- the crest-map picture;
- the numbers.

The card stays `in-progress` until the author rules on the ridges.

**Cap:** 20 iterations, carried over from the first handoff. Ask the author whether they want a different cap. Announce any run over 1 minute.

## Pictures each iteration
Write them to `Tools/data/ridges_out/traced_<i>/`: JPEG at most 480 px wide and under 60 KB, with the PNG beside it.
- `1_crests.jpg`: C3's hillshade with its traced crest lines, beside the drawn Patch's hillshade with its crest lines, at the same scale and sun.
- `2_heights.jpg`: crest height along the main ridge, C3 against the Patch.
- `3_compare.jpg`: side-by-side hillshades plus an east-west cross-section, as before (`Tools/ridges/pictures.py`).

Add rows to `Tools/data/ridges_out/log.md` under a new heading, "Round 2: traced ridges".

## Where things are
- Code: `Tools/ridges/`: `model.py` (drawing, padding, erosion), `pictures.py`, `run.py`, `sweep.py`, `tests/`.
- Checker: `Tools/landforms/measure.py`, `check.py` (`check.check_field`; `run.py` moves its JSON into the iteration folder).
- Round 1 results: `Tools/data/ridges_out/iter_1` to `iter_10`, `best/`, `log.md`.
- Card: `Resources/Docs/Kanban/m03-terrain-modelling-2026-11-11--direct-ridges.md`.
- Owns: `Tools/ridges/`, `Tools/data/ridges_out/`, that card. Read only: `Tools/landforms/`, `Tools/erosion/`, `Tools/forces/`, `Tools/dem_stats.py`.
- Tests: `Tools/.venv/Scripts/python.exe -m pytest Tools/ridges/tests -q`. Add a test that the smoothed C3 lines come out the same twice and that Seed 42 gives the same field twice.

## Report to the author
Give the path to the last `3_compare.jpg` and `1_crests.jpg`, the match table, the iteration count, and the dials tuned. Use plain language. Say plainly what you looked at and what is `unverified`.
