# How the generator's layers fit together

The rule every layer of `Tools/pgen/` follows. It is written from the comparison step's recommendation (`.scratch/comparison-step/analysis/recommendation.md`) and the objective (`.scratch/clean-harness/assets/02-objective.md`). Go-ahead: `.claude/go-ahead/2026-12-11-composition-rule.md`.

**Why it exists:** the old engine tied the crest's peaks, the detail and the valley to one shared base shape, so fixing one form moved another. Lessons 13-15 record it: the quilt re-pick moved the crest, described ground that no longer existed, and moved detail by up to 85 m across the Patch (`Resources/Docs/Retro/m03-lessons.md`). The comparison step's analysis names that coupling (rulings 35-36, the quilt re-picks) as the cause of form 6's failures (lesson 23). This rule keeps the tie from coming back.

## The items, in the order they run

| # | Kind | Items | Makes |
|---|---|---|---|
| 1 | Lines | the crest line; the valley line (its own bearing and bends); the east range (off the Patch) | a position per row; a height profile along the line where it has one. The crest line also owns its peaks and saddles (the recommendation puts them in layer 1): their positions, their heights, and the soft peak shapes drawn on the line |
| 2 | Sweep | the cross-section: dip slope, cliff, apron, valley floor, east rise | the base surface over the whole Patch. Its shape strengths are drawn inside the neighbours' range (the recommendation) |
| 3 | Placed shapes | dip valleys; the knob ridge; spur tips | one height term each, over its own footprint (a ridge adds, a valley cuts) |
| 4 | Texture | small detail | one height term over the Patch |
| 5 | Finish | rills, pit filling | the final heights |

The heights are: the sweep, plus the crest line's peak term, plus every placed shape's term, plus the texture, then the finish.

## What each item may read

| Item | May read | Never reads |
|---|---|---|
| A line | the Seed (its own streams) and its own dials | other lines; the sweep; any other term |
| The sweep | every line's geometry and height profile (for the crest: its planform and its whole trend less the saddle level, which the swept ridge runs at); its own dials. Where two lines would clash (say the valley line drawn onto the apron), the sweep resolves it, because it is the one item that reads both | the crest's peak term, placed shapes, texture |
| A placed shape | the lines, for its position only | any height; the sweep; other placed shapes; texture |
| Texture | the Seed and the position only (its own stream, `texture`) | any shape, line or height (lessons 14-15) |
| Finish | the summed heights | nothing it then changes elsewhere: its edits stay where the water runs |

**Sizing by prominence without reading the ground** (lesson 22: "one dial can't fit every Seed. Prominence above the col works"): a term is added to the ground under it, so its own amplitude is its prominence above that ground. A placed shape draws that amplitude from its own stream and never reads the sweep. The crest's peaks get the same result inside one item: the crest line draws its saddle level and each peak's drop to its saddles itself, so "the summit stays highest" is a rule within the crest line, not a read across items. If a later layer can't do without reading a height, it comes to the author as a question, not as an exception written here.

## What each item owns

- Its own term, and nothing else. No item edits, clamps or patches another item's term (the old engine's "a layer may not fix another layer's faults", kept).
- Its own random streams, named in `streams.py`, keyed by name. Items never share a stream; a stream's number is never reused. An item may hold several streams (the crest line holds three today), so adding a draw to one part moves no other part's numbers; this widens the go-ahead page's "one named random stream per item", on purpose.
- A Seed moves positions within the spread in C3, its ring and C5; it never changes which items exist (02, Q2 b). Dials are author-set, never random.
- **Dials today:** only two exist, `base_south` and `base_north` (the valley low line's height at the south and north edges). They are the valley line's, used by the sweep until a valley line item exists. Every other range is a literal in the code. Some are fitted to C3 or C5 (marked `fit:`) or taken from the objective or the measured strip; others have no recorded source: `wN` and `q` (lines 89-90), `B`'s 0.4-0.6 (line 127), `past` (line 136), and the fixed 500 m smoothing, 30 m crest rounding, 400 m trend fade and 15 m and 60 m corner roundings (lines 60, 162, 166, 174, 176). They become dials or get a source when their item is split out.

## The check this rule implies

**Locality:** change one item's dials or stream, and the only terms that change are its own and those of the items that read it (its dependents, from the "may read" table), plus the finish. Every other term is equal to the last bit. So: a placed shape or the texture changes only itself (and the finish); the sweep changes only itself (and the finish); a line changes itself, the sweep, and the placed shapes it positions. This widens the go-ahead page's "changes only that item's term" on purpose: an item that others read can't move without moving them. It replaces "a form gets only its box" (the layout card's T2): a line or the sweep spans the Patch, so its "box" is the whole Patch, but what it may move is still named.

## Where the crest layer sits

**Split, 2026-12-11** (go-ahead `.claude/go-ahead/2026-12-11-crest-split.md`): the crest line is `crest.py` (`line()`, `peaks()`), the sweep is `sweep.py` (`sweep()`, which owns the 20 m floor and, for now, the valley tie and the two dials); `generate()` adds the sweep and the peaks' term. The peaks' east width is drawn from `crest.peak_east`, so the `Wc` tie is gone; the 20 m floor never binds on the four Seeds (smallest relief before it: 54 m), so that tie moved no heights. The record below is the state before the split.

**Layer 2, 2026-12-11** (go-ahead `.claude/go-ahead/2026-12-11-valley-line.md`): the valley line is `valley.py` (`line()`: the creek's x per row from stream `valley.line`, and its long profile from the two dials, which moved here from the sweep). The sweep reads it in place of the fixed floor width, so the valley tie is gone: no cross-item tie is left. The one place the two lines meet is in the sweep, as this page says: where the creek's line would run onto the apron or the cliff, the sweep holds the creek at the apron's foot. In the same step the sweep's apron changed (go-ahead `2026-12-11-apron-fit.md`): it holds a drawn share of the relief (0.45-0.6) and its slope falls as the cliff above it grows (fit: C3, slope = 14.3 - 0.0173 x cliff height), so its width is height over slope; its foot is then smoothed along the range (500 m, fit: the strip's bends) and the slope set from the smoothed foot, which leaves a steep south-edge apron on some Seeds (logged on the M03R card); try 4's apron (half the relief, none where the crest is low) was 0-300 m long.

**Layer 3, item 1, 2026-12-11** (go-ahead `.claude/go-ahead/2026-12-11-dip-valleys.md`): the dip-slope valleys are `dips.py` (`term()`), from stream `dip.place`. One soft hollow per crest saddle (half-way between neighbouring peaks; heads under 250 m apart thinned), each with its own depth, width, length, splay and snake. It reads the crest line's x and the peaks' y, never a height. Where two hollows meet, the deeper one wins (a soft max), so a crossing is never doubled.

Before the split, `crest.py` (try 4) made two items at once: the crest line (planform, trend, peaks and saddles, the peak shapes) and the sweep (the whole cross-section). Within the crest line, the trend and the peaks read each other (the summit's trend height is set from its peak's drop, line 100; the other peaks are capped below the trend, line 110): that is inside one item and is allowed. Every read across the two items:

| Read in `crest.py` (try 4) | Under the rule |
|---|---|
| The sweep reads the crest's trend less the saddle level (`relief_at`, line 147; used at lines 150, 155-158 and 167) and the crest's planform `xc` (lines 161, 163) | allowed: the sweep reads a line's geometry and height profile |
| The saddle level `B` is drawn from `crest.peak_shapes` (line 127), first, before that stream's per-peak width draws (`sw`, line 189); the sweep runs at it (line 147) and the peaks stand on it (line 192) | allowed: `B` is part of the crest line's height profile, and `crest.peak_shapes` is a crest-line stream. `streams.py` calls that stream "the width of each peak's shape"; it also holds `B`, and the split keeps `B` first in it so no draw moves |
| The peaks are placed by the crest's planform (`u = X - xc`, line 161, used at line 192) | allowed: inside the crest line |
| The peaks add onto the sweep's height at the crest, which is the saddle level only while the sweep's 20 m least relief (`max(..., 20)`, line 147) doesn't bind | a tie, hidden: where the floor binds, the peaks stand on the sweep's height, not the crest line's saddle level. The split must define that floor in one item |
| The peaks' east width is the cliff width over 3 (`se = Wc / 3`, line 190), and `Wc` is drawn from `crest.section` | a tie: the crest line's peak term reads the sweep |
| The valley floor sits a fixed distance east of the apron's foot (`ue`, line 176) | a tie: the valley follows the crest, the crest-to-valley tie the comparison step found in the old engine. In C3 the valley line runs at its own bearing, pulling away from the crest northward |

The streams already match the items: `crest.line`, `crest.height` and `crest.peak_shapes` are the crest line's; `crest.section` is the sweep's.

**What the split must change:** the crest line and the sweep become two functions, and the 20 m floor gets one owner. The peaks' east width stops reading `Wc` and is drawn from a new stream of the crest line's (`crest.peak_east`), so no other stream's draws move. Only the peaks' east side changes on every Seed, plus the crest wherever the 20 m floor binds. So the split is not a 0 m move like the crest move was: it is a small visible change, shown on the comparison sheet (`Tools/compare/`) beside try 4 for the author to look at. The valley tie goes only when a valley line exists; until then the sweep keeps it and it stays on this list. Every line number here is from try 4's `crest.py` (66f7a29).

**What it means for layer 2:** the crest split comes first, as its own step, so layer 2 starts from items that follow this rule. Layer 2 may use the crest line's geometry and height profile (as any line or sweep may) and must not read the sweep's internals (`Wc`, the apron) or the crest's peak term. If layer 2 is the valley line, it also removes the last tie: the sweep reads the valley line in place of `ue`, the two dials move to it, and the ground east of the cliff changes on every Seed. Which layer is second stays the author's question.

## Not settled here

- **The 100-300 m band:** C3's blotchiness is shape at 100-300 m (lesson 20). It sits between placed shapes and texture, and no item here owns it yet. Whoever builds the texture decides, and says which item owns it.
- **Joined drainage:** C3's drainage is fully joined. Adding terms leaves hollows, and pit filling handles only shallow ones. The finish may not be enough; the sheet will show it.
- **Which layer is second, and whether each is tested alone or stacked:** the author's questions on the rebuild card.

## What carries it in code (built with the split)

- Each item is a function that takes the Seed, its dials and only the inputs in its "may read" row, and returns its geometry or term. `generate()` is the only place items are put together.
- Import contracts (layout card S15 part 2): item modules don't import each other; they share only `streams.py` and plain shape helpers.
- The locality test, per item, on Seeds 42, 101, 202 and 303.

All three are in `test_items.py` (run from `Tools/`: `python -m pgen.test_items`). The import contract is an `ast` check, not Import Linter (not installed).
