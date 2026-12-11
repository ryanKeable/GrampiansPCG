---
id: "m03r-generator-rebuild-2026-12-11"
status: "in-progress"
priority: "high"
assignee: null
epic: null
dueDate: null
created: "2026-12-11T00:00:00.000Z"
modified: "2026-12-11T00:00:00.000Z"
completedAt: null
labels: ["m03r"]
judge: "author"
order: "a0"
---
# M03R - Generator rebuild (a new effort after M03's fail)

The author, 2026-12-11: "This is a new effort and should be tracked as much". M03 closed as a fail (`done/m03-terrain-modelling-2026-12-11.md`); Unreal import is cut to `backlog-unreal-import-2026-12-11`, so this effort ends at heights.

## Settled
- **What it must make:** `.scratch/clean-harness/assets/02-objective.md`, with its 2026-12-11 rulings (the creek may bend any way but not run straight; a drift is accepted when real ground (C3, C5 or the neighbours along the ridge) shows it, or a saved research note accounts for it).
- **Engine shape:** layers of feature lines (comparison step, q-a9e672 "As is"; confirmed by the crest test, accepted on try 4). Fixing route C in place was the option not taken.
- **First layer built:** the crest, in `Tools/pgen/` (66f7a29), heights unchanged on Seeds 42, 101, 202 and 303.

## Done (confirmed by the author, 2026-12-11: "A")
On at least 3 of Seeds 42, 101, 202 and 303, the author reads the whole Patch as C3's kind beside C3 and C5 at 20 m, and judges it at least as close as the old engine's best, side by side. The crest's leftovers (summit-row edge, hairlines where peaks sit close) count only if the author sees them on the whole Patch.

## Open decisions (asked one at a time)
1. What the rebuild carries across from `Tools/relief/` (5,395 lines); the old engine leaves the tree at this effort's close either way (git keeps it).
   - **(a) Rebuild everything.** Rills, pit filling, export and measures are rewritten too. Example: you judge the creek rills again. Weak spot: discards parts that passed and don't shape the ridge.
   - **(b) Rebuild the shapes; move the finishing steps and export unchanged** (rills, pit filling, export, measures), each checked for the same output as before, like the crest move. Example: the rills appear as they were. Weak spot: they were tuned on the old engine's ground and may need fixing on the new one.
   - **(c) As (b), plus forms 1-5's shape code as placed shapes.** Example: the passed shapes return without new tries. Weak spot: they sat on the old shared base shape, and forms 3 and 4 passed only after patches to it: the coupling the comparison step blamed for form 6.
2. The rebuild card's own two: which layer comes second; each layer alone first, or stacked on the crest.

## Cards
| Card | State | Note |
|---|---|---|
| `backlog-generator-rebuild-2026-12-11` | backlog | the main work |
| `backlog-generator-layout-2026-12-11` | part done | crest move done; left: T2 (what a line owns), T4-T6, S15 part 2, S23, old `Tools/` code |
| `backlog-generator-correctness-tests-2026-12-11` | part done | S17 done; S2 (same Seed, same bytes) and S4 (locality) are the tests that block a claim |
| `backlog-relief-compare-sheet-2026-12-11` | backlog | the sheet every layer step is judged on |

## Gaps that hinder it (found 2026-12-11)
- No saved yardstick: the old engine's output for the four Seeds at 20 m beside C3 and C5. It runs on `Tools/.venv` (NumPy 2.5.5); save it once and freeze it.
- No composition rule written: what each layer reads, and what "a form gets only its box" means for a line spanning the Patch (layout card T2). Needed before layer 2.
- The comparison sheet is made by hand per card (relief-compare card).
- The close steps (Journal, Autopsy, `.lint/trial-log.csv`, rule probe, memory prune) have no list or script; `ticket.py close-milestone` doesn't exist.

## Log
- 2026-12-11: card written when M03 closed as a fail.
- 2026-12-11, decision 1, the author: "A". Rebuild everything in `Tools/pgen/`: rills, pit filling, export and measures are rewritten too; nothing is moved from `Tools/relief/`. The old engine stays frozen as the yardstick and leaves the tree at this effort's close (git keeps it). This settles the layout card's "old `Tools/` code" item.
- 2026-12-11, done line, the author: "A" (at least 3 of the 4 Seeds, as written above).
- 2026-12-11, M03's Journal and Autopsy, the author: "C". None at M03's close; this effort's close writes them and covers M03 too.
- 2026-12-11, trials "to the milestone close" (`.lint/trial-log.csv`, D9, D12, D14-D16 in `.scratch/clean-harness/assets/recommendations.md`), the author: "A". They run on to this effort's close; the keep-or-drop review happens then.
- 2026-12-11, gap order, the author: "C" (both, one after the other).
  - Comparison sheet and yardstick: built (75418c7); the author: "Y" to the sheet. Card `backlog-relief-compare-sheet-2026-12-11` awaits the author's `verified`.
  - Composition rule: `Tools/pgen/COMPOSITION.md` (78af7cb). It found three ties in try 4's `crest.py` (the peaks read the cliff width; the peaks stand on the sweep's 20 m floor where it binds; the valley floor follows the apron's foot). So the next step is the crest split, a small visible change (the peaks' east side), before layer 2.
- 2026-12-11, crest split: go-ahead page `.claude/go-ahead/2026-12-11-crest-split.md` written, awaiting the author. The author, to the a-or-b question: "Am I to guess?" Option (a) followed from try 4's accepted look, so it wasn't the author's to choose; the page now holds (a) only. Idea (not built): a per-peak east width.
- 2026-12-11, crest split built (author: "Y"), commit e6e9a57. `crest.py` = crest line and peaks' term; `sweep.py` = cross-section (owns the 20 m floor, the valley tie, the two dials); `shape.py` = shared helpers (not on the page's file list; needed so items don't import each other); `test_items.py` = locality and import checks, pass on all four Seeds. Difference vs try 4 (`.scratch/crest-split/out/diff.json`): west of the crest 2.3e-13 m on every Seed (float order of adding the terms; the page said "0.0 m exactly", so this is a departure in wording, not in shape); east up to 12.6 / 17.9 / 22.6 / 11.9 m (Seeds 42 / 101 / 202 / 303), reaching about 800 m east (the 4-sigma tail of a 200 m width). Lint passes (commit hook). review: agent-a34815493097ccc32, no fault found (brief `.scratch/crest-split/review/brief-1.md`, taste screen on). Its "might rule the other way": the 2e-13 m against "exactly 0.0"; the locality test doesn't renumber `crest.line` or `crest.height` (left: everything may move under the rule, so the test would assert nothing); the import check missed absolute imports (fixed); COMPOSITION.md was stale (fixed). Not run: `.scratch/crest-line/scripts/crest.py` (it needs Pillow and would overwrite the crest card's outputs). Awaiting the author's look: `.scratch/crest-split/out/split_plain.png`, `split_diff.png`.
- 2026-12-11, the author on the split sheet: ticks on 42, 101, 202 (202's mark read as a tick), a cross on 303; then "303 appears to lack as many peaks in general. No matter. I want to keep moving the code forward". Split stands; 303's few peaks go on the crest leftovers. Also the author: "It's so hard to tell without the rest of the process in place" (queued for rule-carrier: code-only steps get a check; the author judges whole-Patch sheets).
- 2026-12-11, rebuild card's two questions settled from the accepted engine plan, not asked: layer 2 is the valley line, stacked on the crest. Go-ahead page `.claude/go-ahead/2026-12-11-valley-line.md`. Strip measure (`04-dem/steps4_lines.npz`, low line median-filtered over 15 rows, 4 km windows): C3 valley bearing +23.6 deg against crest +5.0; valid neighbour windows (rows 0-200, 500-700, 600-800) within 3 deg of their crests; windows 100-500 jump across the ridge gap (row jumps 2.5-2.8 km), not used. Bend std 75-139 m. Checked first: the 20 m floor never binds on Seeds 42, 101, 202, 303 (smallest relief before it: 54 m), so its owner moves no heights.
- Gaps left: the milestone-close steps list; `Tools/pgen/`'s lock lacks Pillow (the sheet's import is typed as missing).
- 2026-12-11, layer 2 (valley line), tries 1-3, stopped at the try limit after a send-back. Built: `Tools/pgen/valley.py` (stream `valley.line` = 6; the dials moved here); the sweep reads the creek line, holds it at the apron's foot where it would run onto the apron, and slopes the low ground to it. Try 1: the apron was 0-300 m long (try 4's formula), so the low ground widened northward to 0.7-1.9 km, against C3's narrowing. Try 2: apron length drawn from the objective (450-650 m S, 1100-1600 m N), height = length x slope capped at 0.6 of the relief; fixed a floor bug (dead-level ground east of the creek put the lowest point up to 600 m east of it); showed E-W seams (hard min) and a bright line at the cliff foot. Try 3: soft min and a rounded cliff foot; seams gone. Locality, imports, same-Seed-same-heights and lint pass. Sheets: `.scratch/valley-line/out/valley_try{1,2,3}_{plain,highlight,contours}.png`; measures `out/try{1,2,3}/measure.json`.
- Review (agent-a88d9ec2a24f4e5fe): **send-back**. (1) Measured pull-away against the crest 8.1 / 12.7 / 4.5 / 6.1 deg (42 / 101 / 202 / 303) against C3's 18.6; only 101 matches. (2) 42's bends 150 m, above the stated 75-139. (3) 42 and 202 run near-straight in the north half (taste row 2); 303 one large S (row 3, flagged as amplitude, a long bend). (4) Fall 13.6-13.9 m/km against "about 15" (the dials give 13.5). (5) The strip measure gives no basis for the 2.5-6 km wavelengths; only 3 neighbour windows; the preregistered 4b verdict was "swept", reinterpreted without saying so; the pull-away fitted to C3 alone. (7) The creek can leave the Patch north (not hit on the four Seeds). Its "might rule the other way": the drawn line is in range and the hold bends it; 13.8 counts as about 15; the author signs.
- Cause checked (after the review): the creek is held at the apron's foot on 94 / 2 / 100 / 90 % of rows (42 / 101 / 202 / 303), so on three Seeds it follows the apron, which follows the crest. The north apron reaches 947 / 635 / 880 / 776 m of its drawn 1168 / 1248 / 1278 / 1196 m: the 0.6-of-relief cap binds where the crest is low. In C3 the creek also runs at the apron's foot (02: gap 850 m S = cliff ~400 + apron 540; ~1760 m N = cliff ~350 + apron 1360), so C3's pull-away comes from the apron widening north. Not measured row by row on the DEM: where along C3 the 1360 m apron stands and how tall its relief is there.
- Stopped: the author decides (try limit reached).
- 2026-12-11, the author: "Which one matches the geology?", then "Ok if B was right all along why was I asked?" The saved research (`Resources/Docs/Research/m02-research-phase-2026-11-11--grampians-geology.md`: the apron is debris shed from the range) and 04's measure (apron widens with cliff height, rho 0.60) settled it before the question; it wasn't checked. Second such correction this session (after "Am I to guess?"). Fault found: the "Works:" per-option hook (`decision-length.cjs`, taste-screen-gate card, 333b8ee) didn't fire on options written "**(a)**" or "- **(b)**". Queued for rule-carrier: widen that hook's option pattern; and when the evidence makes one option work, build it and say why instead of asking.
