# Review brief
You are the reviewer. You can only send back. Try to disprove the claim. You have no builder notes by design.
Reply with exactly one of: `send-back: <reasons, numbered>` or `no fault found`; then a section `What the author might rule the other way:` (one line each), then `Next prompt:` in five parts (what is wanted, where it was seen, what done looks like, what not to touch, how to prove it).

## Claim (the builder's one line)
Crest split: Tools/pgen/crest.py (crest line, peaks) and sweep.py (cross-section) are separate items; only the peaks' east side moves vs try 4 (west of crest: float-order 2e-13 m; east: up to 12-23 m within ~800 m), drawn from new stream crest.peak_east; locality and import checks pass on Seeds 42, 101, 202, 303.

## Criteria (as agreed at the go-ahead, verbatim)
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

## The author's words (typed text only; pasted text is the session's)
# Yardstick: the author's prompts, typed text only

Project D:\Unreal\Projects\PGenAusLandscape; window 2026-12-11 to now; 87 prompts. Pasted text is marked and not quoted here; a quote found only in pasted text is the session's words, not the author's.

## q-a3e22e | 2026-12-11T00:07:45Z | session 7afa2bf3 | typed
To the previous I e

## q-8bb5f1 | 2026-12-11T00:08:52Z | session 7afa2bf3 | typed
I'm still not sure about b as I want the agent to be able to check against my taste before presenting to catch anything obvious

## q-35cdd4 | 2026-12-11T00:10:56Z | session 7afa2bf3 | typed
If it's not named in the line, does it still get used? Rules are also often not read so how do we make sure the skill is used?

## q-d3598f | 2026-12-11T00:16:52Z | session 7afa2bf3 | typed
Yes

## q-255a8a | 2026-12-11T00:19:56Z | session 83016170 | typed
Are the generator tickets unblocked now?

## q-b38cba | 2026-12-11T00:21:59Z | session 83016170 | typed
Is anything still working on 21?

## q-e8a7f0 | 2026-12-11T00:22:06Z | session 7afa2bf3 | typed
Yes

## q-cea714 | 2026-12-11T00:22:59Z | session 83016170 | typed
We should finish 21 then.

## q-3c3a93 | 2026-12-11T00:24:59Z | session 83016170 | typed
I can't really judge whether the heightfields look correct taste wise. I can only point out perceived discrepancies

## q-e52d05 | 2026-12-11T00:25:39Z | session 83016170 | typed
Which I have done in the past and the changes have reflected that and got us closer to target

## q-6ddcd1 | 2026-12-11T00:26:52Z | session 83016170 | typed
Well this is why I've tried in the past to build a table of forms from C3 and its neighbours to compare against. But that method has not always worked

## q-df1486 | 2026-12-11T00:27:46Z | session 7afa2bf3 | typed
I need short actionable decision requests

## q-886182 | 2026-12-11T00:28:13Z | session 83016170 | typed
Yes

## q-21bc26 | 2026-12-11T00:28:46Z | session 7afa2bf3 | typed
Yes

## q-2fe0ac | 2026-12-11T00:30:02Z | session 7afa2bf3 | typed
! node "C:/Users/minion/.claude/bin/rule-apply.cjs" reject 4
! node "C:/Users/minion/.claude/bin/rule-apply.cjs" 6

## q-6abcf1 | 2026-12-11T00:30:45Z | session 7afa2bf3 | typed
! node "C:/Users/minion/.claude/bin/rule-apply.cjs" reject 4

## q-a22392 | 2026-12-11T00:31:12Z | session 7afa2bf3 | typed
I'm on my phone

## q-3e8cec | 2026-12-11T00:31:29Z | session 7afa2bf3 | typed
Run 4 and 6

## q-34e496 | 2026-12-11T00:33:42Z | session 83016170 | typed
Send it

## q-98c6cb | 2026-12-11T00:34:51Z | session 83016170 | typed
Is this session complete?

## q-89907c | 2026-12-11T00:35:08Z | session 7afa2bf3 | typed
Short actionable decisions

## q-999d63 | 2026-12-11T00:35:48Z | session 7afa2bf3 | typed
1 drop 2 yes

## q-fce815 | 2026-12-11T00:36:32Z | session 83016170 | typed
Prepare a prompt for the generator compare if it's unblocked. Allow it to run autonomously

## q-f05795 | 2026-12-11T00:37:59Z | session 7afa2bf3 | typed
I'm not a fan so far of the checks run. It's verbose and often reveals little of use. I have to sift through it to find what is important hence the request for short actionable decisoons

## q-949306 | 2026-12-11T00:39:09Z | session 7afa2bf3 | typed
Keep

## q-5cb595 | 2026-12-11T00:39:45Z | session 7afa2bf3 | typed
Run 7

## q-c05cb8 | 2026-12-11T00:51:02Z | session 83016170 | typed
That's fine. Kick off a new session with the prompt

## q-e494b1 | 2026-12-11T00:51:28Z | session 97b8c91b | typed
Read C:\Users\minion\AppData\Local\Temp\claude\s\470142819179\scratchpad\cmp-prompt.txt and follow it as your starting brief.

## q-24d409 | 2026-12-11T01:01:25Z | session d2f8b541 | typed
Stop

## q-d24252 | 2026-12-11T02:06:01Z | session 97b8c91b | typed
I can't load the images in the provided sheet.

This is a private case study so the stop is too strict.

I need distinct actionable items to rule on

## q-30a0f8 | 2026-12-11T02:12:09Z | session 97b8c91b | typed
1 recheck
2 why? We are trying to work out if the engine should change
3 amend
4 fix
5 fix

## q-7470e2 | 2026-12-11T02:33:21Z | session 97b8c91b | typed
I'm on my phone so I can't run that

## q-ff43ce | 2026-12-11T02:33:46Z | session 97b8c91b | typed
You have permission to run it

## q-ad7283 | 2026-12-11T03:01:05Z | session 97b8c91b | typed
At this point we need to go back to our objectives and asses which choices best get us there

## q-c33df7 | 2026-12-11T03:02:47Z | session 97b8c91b | typed
That mentioned snippet from our objective is abstract. 

What is the core objective of the height field?

## q-d63594 | 2026-12-11T03:04:21Z | session 97b8c91b | typed
5 doesn't have to be an S shaped creek, just can't be a linear creek.

Organic drifts from the laws are acceptable as long as their organic drift is founded in acceptable geological rulea

## q-0bebd9 | 2026-12-11T03:05:54Z | session 97b8c91b | typed
B it's the one thing we can check and evaluate- but it can be extended to the neighbours

## q-accd3c | 2026-12-11T03:06:35Z | session 97b8c91b | typed
Actually c. This gives us two vectors as a compromise

## q-a9e672 | 2026-12-11T03:08:41Z | session 97b8c91b | typed
As is

## q-591b86 | 2026-12-11T03:09:43Z | session 47b826b8 | typed
Read C:\Users\minion\AppData\Local\Temp\claude\s\396538907671\scratchpad\taste-prompt.txt and follow it as your starting brief.

## q-7001c9 | 2026-12-11T03:10:26Z | session 97b8c91b | typed
Crest

## q-b2c5d6 | 2026-12-11T03:10:48Z | session 105a46bb | typed
Read C:\Users\minion\AppData\Local\Temp\claude\s\396538907671\scratchpad\crest-prompt.txt and follow it as your starting brief.

## q-562e21 | 2026-12-11T03:10:48Z | session 97b8c91b | typed
Go

## q-8b09ed | 2026-12-11T03:10:48Z | session 97b8c91b | typed
Crest go

## q-01c22e | 2026-12-11T03:50:28Z | session 97b8c91b | typed
Anything left for this session?

## q-26cb22 | 2026-12-11T03:52:53Z | session 105a46bb | typed
Can the seam be smoothed out with a bit of blur? Especially if this form underpins the structure? Further erosion, gully, saddle forms and general terrain noise would hide this?

## q-230af0 | 2026-12-11T03:55:19Z | session 105a46bb | typed
Highlight the seam. We might be looking at different thinfs

## q-7be45d | 2026-12-11T03:56:23Z | session 105a46bb | typed
Fix it at the source in a sub agent and report back

## q-febde5 | 2026-12-11T03:56:24Z | session 105a46bb | typed
Oh I see the vertical seam at the bottom of the crest

## q-1a05dc | 2026-12-11T04:42:10Z | session 105a46bb | typed
So much information to parse 

Give me the shortest amount of information to make a decision on

## q-647446 | 2026-12-11T04:42:30Z | session 105a46bb | typed
Accept

## q-50b7cf | 2026-12-11T04:50:38Z | session 105a46bb | typed
Yes

## q-20b240 | 2026-12-11T05:54:53Z | session 105a46bb | typed
Keep

## q-f57871 | 2026-12-11T06:04:24Z | session 105a46bb | typed
What's next for the generator or anything else?

## q-60187f | 2026-12-11T06:07:22Z | session 105a46bb | typed
Open the taste screen gate in another session.

Close the comparison card here and move the code out

Second layer sounds like the process of rebuilding the generator, which should be a new effort in of itself, graded against the old one - doesn't a seperate card hold this already?

## q-dbaf72 | 2026-12-11T06:07:44Z | session 2fe63f23 | typed
Read C:\Users\minion\AppData\Local\Temp\claude\s\412550158460\scratchpad\gate-prompt.txt and follow it as your starting brief.

## q-83925b | 2026-12-11T06:10:55Z | session 105a46bb | typed
Yes

## q-a1d837 | 2026-12-11T06:14:51Z | session 105a46bb | typed
Env

## q-378f8f | 2026-12-11T06:17:22Z | session 105a46bb | typed
Yes

## q-2bef73 | 2026-12-11T06:21:08Z | session 105a46bb | typed
So no card already exists?

## q-d7d1ca | 2026-12-11T06:21:53Z | session 105a46bb | typed
I'll start fresh in a new session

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

## q-7c7d76 | 2026-12-11T06:52:15Z | session 79739f44 | typed
Y

## q-11a28d | 2026-12-11T06:57:03Z | session 79739f44 | typed
Y

## q-ac8fb2 | 2026-12-11T07:31:27Z | session 2fe63f23 | typed
Y

## q-a1bc91 | 2026-12-11T07:33:19Z | session 79739f44 | typed
Recommendation?

## q-452cce | 2026-12-11T07:33:29Z | session 79739f44 | typed
A

## q-c2fbbc | 2026-12-11T07:34:02Z | session 97b8c91b | typed
Tidy if still relevant or else close

## q-773500 | 2026-12-11T08:17:35Z | session 2fe63f23 | typed
Visible only

## q-8645d1 | 2026-12-11T08:21:18Z | session 2fe63f23 | typed
A

## q-e44975 | 2026-12-11T08:21:54Z | session 2fe63f23 | typed
Y

## q-116caf | 2026-12-11T08:29:26Z | session 2fe63f23 | typed
Well if they can get through what makes it work as we would intend? You always give me 3 choices but never explain to me which one would work and expect me to guess

## q-8e5d6a | 2026-12-11T08:31:57Z | session 2fe63f23 | typed
Why would I want to visibly review a code change though? That's the incremental efforts we want to avoid

## q-01a80b | 2026-12-11T08:32:20Z | session 2fe63f23 | typed
Do it

## q-355eb6 | 2026-12-11T08:34:56Z | session 2fe63f23 | typed
And we still have not actually built anything for the generator after all this deliberation?

## q-4d425b | 2026-12-11T08:36:41Z | session 2fe63f23 | typed
Start it

## q-80b87c | 2026-12-11T08:36:53Z | session d8e7b40a | typed
Read C:\Users\minion\AppData\Local\Temp\claude\s\156255539155\scratchpad\rebuild-prompt.txt and follow it as your starting brief.

## q-06c884 | 2026-12-11T08:37:30Z | session 2fe63f23 | typed
Yes to both

## q-553977 | 2026-12-11T08:40:58Z | session d8e7b40a | typed
Am I to guess?

## q-0d1455 | 2026-12-11T08:43:31Z | session d8e7b40a | typed
Y

## Change since HEAD (HEAD 333b8ee)
```
Tools/pgen/__init__.py |  35 ++++++++---
 Tools/pgen/crest.py    | 167 +++++++++++++++----------------------------------
 Tools/pgen/streams.py  |   3 +-
 3 files changed, 78 insertions(+), 127 deletions(-)
```
New untracked files:
.claude/go-ahead/2026-12-10-rule-reject.md
.claude/go-ahead/2026-12-11-crest-split.md
.claude/go-ahead/2026-12-11-pgen-env.md
.scratch/clean-harness/assets/08-brief-check.md
.scratch/clean-harness/assets/recommendations.md
.scratch/clean-harness/issues/17-reddit-and-talk-ideas.md
.scratch/compare-sheet/review/words.md
.scratch/compare-sheet/review/words.md.json
.scratch/composition-rule/words.md
.scratch/composition-rule/words.md.json
.scratch/crest-line/out/try4_saved/seed101.json
.scratch/crest-line/out/try4_saved/seed101.npz
.scratch/crest-line/out/try4_saved/seed202.json
.scratch/crest-line/out/try4_saved/seed202.npz
.scratch/crest-line/out/try4_saved/seed303.json
.scratch/crest-line/out/try4_saved/seed303.npz
.scratch/crest-line/out/try4_saved/seed42.json
.scratch/crest-line/out/try4_saved/seed42.npz
.scratch/crest-split/diff.py
.scratch/crest-split/out/diff.json
.scratch/crest-split/out/split/seed101.json
.scratch/crest-split/out/split/seed101.npz
.scratch/crest-split/out/split/seed202.json
.scratch/crest-split/out/split/seed202.npz
.scratch/crest-split/out/split/seed303.json
.scratch/crest-split/out/split/seed303.npz
.scratch/crest-split/out/split/seed42.json
.scratch/crest-split/out/split/seed42.npz
.scratch/crest-split/out/split_diff.png
.scratch/crest-split/out/split_highlight.png
.scratch/crest-split/out/split_plain.png
.scratch/crest-split/out/try4/seed101.npz
.scratch/crest-split/out/try4/seed202.npz
.scratch/crest-split/out/try4/seed303.npz
.scratch/crest-split/out/try4/seed42.npz
.scratch/crest-split/review/words.md
.scratch/crest-split/review/words.md.json
.scratch/crest-split/sheet.py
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
Tools/pgen/shape.py
Tools/pgen/sweep.py
Tools/pgen/test_items.py

```diff
diff --git a/Tools/pgen/__init__.py b/Tools/pgen/__init__.py
index 48747c2..45204db 100644
--- a/Tools/pgen/__init__.py
+++ b/Tools/pgen/__init__.py
@@ -1,18 +1,37 @@
 """The Patch generator: layers of feature lines (the comparison step, 2026-12-11).
 
-One pure entry: generate(seed, dials) -> heights. Today the only layer is the crest.
+One pure entry: generate(seed, dials) -> heights. Items today: the crest line (crest.py) and the
+sweep (sweep.py). This is the only place items are put together (COMPOSITION.md).
 """
 
-from typing import Any
+from typing import Any, NamedTuple
 
-import numpy as np
-from numpy.typing import NDArray
+from . import crest, sweep
+from .shape import F, Y
+from .sweep import Dials
 
-from .crest import Dials, build
+__all__ = ["Crest", "Dials", "build", "generate"]
 
-__all__ = ["Dials", "build", "generate"]
 
+class Crest(NamedTuple):
+    z: F  # heights, m, N x N
+    xc: F  # the crest's x per row, m
+    h: F  # the trend along the crest per row, m
+    info: dict[str, Any]  # every drawn value
 
-def generate(seed: int, dials: Dials | None = None) -> NDArray[np.floating[Any]]:
+
+def build(seed: int, dials: Dials | None = None) -> Crest:
+    ln = crest.line(seed)
+
+    def ridge(v: F) -> F:
+        out: F = ln.trend(v) - ln.B
+        return out
+
+    zs, info = sweep.sweep(seed, dials or Dials(), ln.xc, ridge)
+    z = zs + crest.peaks(ln)
+    return Crest(z, ln.xc, ln.trend(Y), {"seed": seed, **ln.info, **info})
+
+
+def generate(seed: int, dials: Dials | None = None) -> F:
     """Heights in metres, row 0 at the north edge, 10 m a cell."""
-    return build(seed, dials or Dials()).z
+    return build(seed, dials).z
diff --git a/Tools/pgen/crest.py b/Tools/pgen/crest.py
index 7019bbd..78a418b 100644
--- a/Tools/pgen/crest.py
+++ b/Tools/pgen/crest.py
@@ -1,27 +1,20 @@
-"""The crest layer: a Seeded crest line with peaks and saddles, and a cuesta cross-section swept
-along it. Moved unchanged from the crest test's try 4 (.scratch/crest-line/scripts/crest.py,
-accepted by the author 2026-12-11; card done/backlog-crest-line-layer-2026-12-11.md).
+"""The crest line item: a Seeded crest line, the height trend along it, its peaks and saddles, and
+the peaks' shape term. From the crest test's try 4 (accepted by the author 2026-12-11; card
+done/backlog-crest-line-layer-2026-12-11.md), split from the sweep on 2026-12-11 (COMPOSITION.md).
 
-The height trend along the crest (summit, fall north of it) shapes the crest and the ground
-within a few hundred metres of it; the far dip slope and the ground east of the cliff follow a
-slow level (the relief smoothed along y), so the summit can't tilt whole rows.
-
-Patch frame: x east, y north, metres from the SW corner; array row 0 is the north edge.
+Reads only the Seed (its streams crest.line, crest.height, crest.peak_shapes, crest.peak_east).
+The sweep reads its planform `xc` and its trend less the saddle level `B`.
 Values fitted to C3 or C5 are marked "fit:".
 """
 
 from collections.abc import Callable
-from dataclasses import dataclass
 from typing import Any, NamedTuple
 
 import numpy as np
-from numpy.typing import NDArray
 
+from .shape import SIZE, F, X, Y
 from .streams import stream
 
-F = NDArray[np.floating[Any]]
-N, CELL, SIZE = 400, 10.0, 4000.0
-
 # Measured on the real 16 km strip (crest test, .scratch/crest-line/out/measure.json, 04's
 # step 4c detector): spacings between neighbouring peaks, and drops from a peak to its saddle.
 PEAK_SPACING_M = [
@@ -36,36 +29,17 @@ SPACINGS = np.array([s for s in PEAK_SPACING_M if s >= 200.0])  # minimum gap 20
 DROPS = np.array([d for d in PEAK_SADDLE_DROP_M if d >= 20.0])  # the detector's floor
 
 
-@dataclass(frozen=True)
-class Dials:
-    """Author-set, not random."""
-
-    base_south: float = 372.0  # objective: the valley low line, m, at the south edge
-    base_north: float = 318.0  # and at the north edge
-
-
-class Crest(NamedTuple):
-    z: F  # heights, m, N x N
+class Line(NamedTuple):
     xc: F  # the crest's x per row, m
-    h: F  # the trend along the crest per row, m
+    trend: Callable[[F], F]  # the trend along the crest, m, at any y
+    B: float  # the saddle level below the trend, m
+    pk: F  # the peaks' y, m (some past the Patch edges)
+    a: F  # each peak's half-drop to its saddles, m
+    sw: F  # each peak's width down the dip slope (west), m
+    se: F  # the peaks' width down the cliff (east), m, per row
     info: dict[str, Any]  # every drawn value
 
 
-def softplus(v: F, w: float) -> F:
-    """max(v, 0) with the corner rounded over about w metres."""
-    out: F = w * np.logaddexp(0, v / w)
-    return out
-
-
-def slow(f: Callable[[F], F], sigma: float = 500.0) -> F:
-    """f(y) smoothed along y with a Gaussian (sigma in metres), at the Patch rows. f is evaluated
-    past both edges first, so the edges are not bent by padding."""
-    pad = int(np.ceil(3 * sigma / CELL))
-    ye = SIZE - (np.arange(-pad, N + pad) + 0.5) * CELL
-    g = np.exp(-0.5 * (np.arange(-pad, pad + 1) * CELL / sigma) ** 2)
-    return np.convolve(f(ye), g / g.sum(), mode="valid")
-
-
 def crest_line(seed: int, y: F) -> tuple[F, dict[str, float]]:
     r = stream(seed, "crest.line")
     x0 = r.uniform(900, 1500)  # fit: C3 1031 m; C5 1760-2500 m
@@ -80,7 +54,7 @@ def crest_line(seed: int, y: F) -> tuple[F, dict[str, float]]:
 
 def crest_height(seed: int) -> tuple[Callable[[F], F], F, F, dict[str, Any]]:
     """Trend rising to a summit in the north third, and the peaks along it (peaks are placed as
-    single soft shapes in build(); saddles are the low ground between them)."""
+    single soft shapes in peaks(); saddles are the low ground between them)."""
     r = stream(seed, "crest.height")
     ys = r.uniform(2600, 3700)  # objective: summit near the north
     H = r.uniform(860, 990)  # C3 913 m, C5 989 m
@@ -118,86 +92,43 @@ def crest_height(seed: int) -> tuple[Callable[[F], F], F, F, dict[str, Any]]:
     return trend, pk, a, info
 
 
-def build(seed: int, dials: Dials) -> Crest:
-    y = SIZE - (np.arange(N) + 0.5) * CELL  # row 0 = north edge
-    x = (np.arange(N) + 0.5) * CELL
-    xc, i1 = crest_line(seed, y)
+def gaps(pk: F, i: int) -> tuple[float, float]:
+    """A peak's gaps to its south and north neighbours, m (600 m past the last one)."""
+    gl = pk[i] - pk[i - 1] if i > 0 else 600.0
+    gr = pk[i + 1] - pk[i] if i + 1 < len(pk) else 600.0
+    return float(gl), float(gr)
+
+
+def line(seed: int) -> Line:
+    xc, i1 = crest_line(seed, Y)
     trend, pk, a, i2 = crest_height(seed)
     rm = stream(seed, "crest.peak_shapes")
-    B = rm.uniform(0.4, 0.6) * np.median(DROPS)  # saddle level below the trend
-    r = stream(seed, "crest.section")
-    fall = dials.base_south - dials.base_north
-
-    def base_at(v: F) -> F:
-        return dials.base_south - fall * v / SIZE
-
-    base = base_at(y)
-    k = r.uniform(0.3, 2.5)  # dip slope: 0.3 ~ plane (C5), 2.5 concave (C3)
-    past = r.uniform(0, 300)  # dip slope meets base level at or past the west edge
-    wc_s, wc_n = r.uniform(450, 600), r.uniform(300, 400)  # cliff width, south/north (fit: C3)
-    ap_s, ap_n = r.uniform(5, 9), r.uniform(11, 15)  # apron slope, deg (objective 7 / 13)
-    fl_s, fl_n = r.uniform(300, 600), r.uniform(50, 150)  # valley floor width
-    rise = np.tan(np.radians(r.uniform(2, 3)))  # east rise
-    f = y / SIZE
-    Wc = wc_s + (wc_n - wc_s) * f
-    tap = np.tan(np.radians(ap_s + (ap_n - ap_s) * f))
-    Fl = fl_s + (fl_n - fl_s) * f
-
-    def relief_at(v: F) -> F:
-        out: F = np.maximum(trend(v) - B - base_at(v), 20)  # the swept ridge runs at saddle level
-        return out
-
-    relief = relief_at(y)
-    # The trend (the summit and the fall north of it) shapes only the crest and the ground near
-    # it. The far dip slope, the apron and everything east of it follow a slow level: the relief
-    # smoothed along y (Gaussian, sigma 500 m). With each row's whole relief (try 3), the fall
-    # north of the summit tilted the whole slope at once and drew E-W seams.
-    rel_s = slow(relief_at)
-    north_part = np.clip((rel_s + base - 550) / 350, 0, 1)
-    apron_h = np.minimum(rel_s * 0.5 * north_part, rel_s - 20)  # fit: C3 S/N
-    cliff = relief - apron_h
-
-    X = x[None, :]
-    u = X - xc[:, None]  # metres east of the crest
-    uc = np.sqrt(u**2 + 30.0**2) - 30.0  # rounds the crest over ~30 m
-    Dw = (xc + past)[:, None]
-    tw = np.clip(uc / Dw, 0, 1)
-    gw = (np.exp(-k * tw) - np.exp(-k)) / (1 - np.exp(-k))
-    near = np.exp(-((uc / 400.0) ** 2))  # the trend's own shape fades over ~400 m
-    zw = base[:, None] + (rel_s[:, None] + (relief - rel_s)[:, None] * near) * gw
-    tc = np.clip(uc / Wc[:, None], 0, 1)
-    s = tc * tc * (3 - 2 * tc)
-    apron = apron_h[:, None]
-    ua = np.maximum(uc - Wc[:, None], 0)
-    # Scaled so it starts at exactly the apron height: unscaled, softplus added 15*ln2 = 10 m
-    # where the apron is low (the south), a step that drew a thin lit N-S line along the crest.
-    za = softplus(apron - tap[:, None] * ua, 15) * apron / softplus(apron, 15)
-    lenA = apron / tap[:, None]
-    ue = softplus(ua - lenA - Fl[:, None], 60)
-    ze = base[:, None] + cliff[:, None] * (1 - s) + za + rise * ue
-    z = np.where(u < 0, zw, ze)
-    # Each peak is one soft shape on the crest line, sized by its drop to the saddles
-    # (prominence) and by its gaps to its neighbours; it bulges a little down the dip slope.
-    Y = y[:, None]
-    for i, yp in enumerate(pk):
-        gl = yp - pk[i - 1] if i > 0 else 600.0
-        gr = pk[i + 1] - yp if i + 1 < len(pk) else 600.0
+    B = rm.uniform(0.4, 0.6) * np.median(DROPS)  # first draw: the saddle level below the trend
+    sw = np.array(
+        [rm.uniform(0.7, 1.0) * max(0.3 * min(gaps(pk, i)), 60.0) for i in range(len(pk))]
+    )
+    # The width down the cliff, south and north: the ranges try 4 gave as a third of the cliff's
+    # width (450-600 m south, 300-400 m north), now drawn by the crest line itself.
+    re = stream(seed, "crest.peak_east")
+    se_s, se_n = re.uniform(150, 200), re.uniform(100, 400 / 3)
+    se = se_s + (se_n - se_s) * Y / SIZE
+    info = {**i1, **i2, "saddle_level_below_trend": B, "peak_east_s_n": [se_s, se_n]}
+    return Line(xc, trend, float(B), pk, a, sw, se, info)
+
+
+def peaks(ln: Line) -> F:
+    """The peaks' term: each peak is one soft shape on the crest line, sized by its drop to the
+    saddles (prominence) and by its gaps to its neighbours; it bulges a little down the dip slope
+    and down the cliff. Added onto the ground under it, so its amplitude is its prominence."""
+    Yc = Y[:, None]
+    u = X[None, :] - ln.xc[:, None]  # metres east of the crest
+    z: F = np.zeros_like(u)
+    for i, yp in enumerate(ln.pk):
+        gl, gr = gaps(ln.pk, i)
         # The side with the longer gap is at most twice the shorter, and the shape is no wider
         # across the crest than along it, so a close pair of peaks can't make an E-W bar.
         g0 = min(gl, gr)
-        sy = np.where(Y < yp, 0.3 * min(gl, 2 * g0), 0.3 * min(gr, 2 * g0))
-        sw = rm.uniform(0.7, 1.0) * max(0.3 * g0, 60.0)
-        se = Wc[:, None] / 3
-        su = np.where(u < 0, sw, se)
-        z += (a[i] + B) * np.exp(-0.5 * ((Y - yp) / sy) ** 2 - 0.5 * (u / su) ** 2)
-    info = {
-        "seed": seed,
-        **i1,
-        **i2,
-        "saddle_level_below_trend": B,
-        "dip_k": k,
-        "dip_past_west_edge": past,
-        "cliff_width_s_n": [wc_s, wc_n],
-        "apron_deg_s_n": [ap_s, ap_n],
-    }
-    return Crest(z, xc, trend(y), info)
+        sy = np.where(Yc < yp, 0.3 * min(gl, 2 * g0), 0.3 * min(gr, 2 * g0))
+        su = np.where(u < 0, ln.sw[i], ln.se[:, None])
+        z += (ln.a[i] + ln.B) * np.exp(-0.5 * ((Yc - yp) / sy) ** 2 - 0.5 * (u / su) ** 2)
+    return z
diff --git a/Tools/pgen/streams.py b/Tools/pgen/streams.py
index e325e2b..bb74a1f 100644
--- a/Tools/pgen/streams.py
+++ b/Tools/pgen/streams.py
@@ -10,7 +10,8 @@ STREAMS = {
     "crest.line": 1,  # the crest's planform
     "crest.height": 2,  # the trend along the crest and the peaks on it
     "crest.section": 3,  # the cross-section swept along the crest
-    "crest.peak_shapes": 4,  # the width of each peak's shape
+    "crest.peak_shapes": 4,  # the saddle level (first draw), then each peak's width west
+    "crest.peak_east": 5,  # the peaks' width down the cliff, south and north
 }
```

## Pictures (open each with Read)
- D:\Unreal\Projects\PGenAusLandscape\.scratch\crest-split\out\split_plain.png (462368 bytes, sha256 25903c3c89d457ca)
- D:\Unreal\Projects\PGenAusLandscape\.scratch\crest-split\out\split_highlight.png (491416 bytes, sha256 05735ed4cad738fe)
- D:\Unreal\Projects\PGenAusLandscape\.scratch\crest-split\out\split_diff.png (194838 bytes, sha256 fe8729cc0d3e1f0a)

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
