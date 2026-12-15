# Review brief
You are the reviewer. You can only send back. Try to disprove the claim. You have no builder notes by design.
Reply with exactly one of: `send-back: <reasons, numbered>` or `no fault found`; then a section `What the author might rule the other way:` (one line each), then `Next prompt:` in five parts (what is wanted, where it was seen, what done looks like, what not to touch, how to prove it).

## Claim (the builder's one line)
Layer 2: Tools/pgen/valley.py draws the creek line (stream valley.line, bearing 15-25 deg, bends 75-140 m) and owns the long profile; the sweep reads it, holds the creek at the apron foot, and its apron now has the objective's length (450-650 m S, 1100-1600 m N). Try 3 of 3: no seams; locality and imports pass on 42, 101, 202, 303. Strip measure: .scratch/valley-line notes on the M03R card.

## Criteria (as agreed at the go-ahead, verbatim)
Approved: author, 2026-12-11, "Y" (to the page as shown). level: Engineer.

# Layer 2: the valley line

1. **Your words:** "I want to keep moving the code forward" (after the crest split; your marks: 42, 101, 202 ticked; 303 "lack[s] as many peaks in general. No matter.").
2. **Which layer, and stacked:** not asked; both follow from what you accepted. The engine plan ("As is", q-a9e672) puts the valley line in layer 1 with the crest ("a separate valley line at its own bearing, pulling away from the crest northward, with S-bends"), and `COMPOSITION.md` names it as the item that removes the last tie. It is stacked on the crest: the sweep needs both lines, so it can't be seen alone.
3. **Method:** the usual way is the one the crest used: a line drawn per Seed (start, bearing, a few long bends) from ranges measured on real ground, then swept. Route:
   - New item `valley.py`: the creek's line (x per row) and its long profile (the two dials, 372 m to 318 m, move here from the sweep). It reads only the Seed (new stream `valley.line`) and its dials, never the crest.
   - Ranges, measured on the 16 km strip's low line (`04-dem/steps4_lines.npz`, 4 km windows): C3's valley runs 24° east of north against its crest's 5°; the valid neighbour windows run parallel to their crests (within 3°), so the pull-away is fitted to C3 (`fit:`, bearing 15-25°). Bends: 75-139 m about a straight line across the windows; wavelengths long (2.5-6 km), so it can't become a seismograph (taste row 3) or a straight ravine (row 2).
   - The sweep reads the valley line in place of the fixed floor width (`ue`): the ground east of the apron falls to the creek and rises east of it (the east rise). Where the creek's line would run onto the apron, the sweep holds it at the apron's foot: in C3 that is the south, where "the creek follows the apron foot".
4. **Hypothesis:** a line at its own bearing, swept with the crest, gives C3's valley: pitching south, one bending creek pulling away from the crest northward, wide low ground south and narrow north. Wrong if the creek runs straight, hugs the cliff the whole way, or the low ground doesn't narrow north on most Seeds.
5. **Tries:** at most 3. Each is judged by the sheet's cyan low line on the four Seeds (bearing against the crest, bends, fall about 15 m/km), the locality test (a new valley stream moves the valley and the sweep only, never the peaks), the lint, then the sheet. Stop after 2 tries with no visible change.
6. **Who judges:** you, on the whole Patch. Try this: open `.scratch/valley-line/out/valley_plain.png` (rows: C3 and C5, the old engine, the new) and look east of the cliff: does a valley pitch south with one bending creek pulling away from the crest northward?
7. **level: Engineer** (on `crest-line`; no push).
8. **Out of scope:** the knob ridge, dip valleys, spur tips, texture, finish (layers 3-5); the east range; 303's few peaks; `Tools/relief/`, `Tools/compare/`; Unreal.
9. **Reviews:** one `claim-review` with the taste screen, then you. Departure: the project wants the DEM reading checked before this page; here the reviewer checks the strip measure at the claim review instead, to keep moving.
10. **Code:** this session, no subagent. Owns `Tools/pgen/valley.py` (new), `sweep.py`, `streams.py`, `__init__.py`, `test_items.py`, `COMPOSITION.md`, `.scratch/valley-line/` (new), the M03R card. Ponytail: on. Commits by path.

## Project
- Judge on the card: `judge: author` (M03R). Seeds: all four.
- m03 lessons: worked 7 warns against this step: forms that reshape shared ground took 4-7 tries, and the valley reshapes all the ground east of the cliff; 3 tries may not be enough (the stop then comes to you). The author's "go on, with the diagonal valley as its own item" (04) is the basis. Failed 13-15 (coupling): the valley line reads nothing, only the sweep joins it to the crest; 22: no height read from the ground.
- Page hash: `tools/ticket.py` doesn't exist yet; approved by your reply.

## The author's words (typed text only; pasted text is the session's)
# Yardstick: the author's prompts, typed text only

Project D:\Unreal\Projects\PGenAusLandscape; window 2026-12-11 to now; 90 prompts. Pasted text is marked and not quoted here; a quote found only in pasted text is the session's words, not the author's.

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

## q-3299ec | 2026-12-11T08:51:27Z | session d8e7b40a | typed
It's so hard to tell without the rest of the process in place but I think I agree on these points

## q-e5803a | 2026-12-11T08:55:15Z | session d8e7b40a | typed
303 appears to lack as many peaks in general. No matter. 

I want to keep moving rhe code forward

## q-988f9f | 2026-12-11T08:57:49Z | session d8e7b40a | typed
Y

## Change since HEAD (HEAD e6e9a57)
```
Tools/pgen/COMPOSITION.md |  4 ++-
 Tools/pgen/__init__.py    | 14 ++++++----
 Tools/pgen/streams.py     |  1 +
 Tools/pgen/sweep.py       | 70 +++++++++++++++++++++++++++++------------------
 Tools/pgen/test_items.py  | 14 ++++++----
 5 files changed, 65 insertions(+), 38 deletions(-)
```
New untracked files:
.claude/go-ahead/2026-12-10-rule-reject.md
.claude/go-ahead/2026-12-11-pgen-env.md
.claude/go-ahead/2026-12-11-valley-line.md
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
.scratch/crest-split/out/split/seed101.json
.scratch/crest-split/out/split/seed101.npz
.scratch/crest-split/out/split/seed202.json
.scratch/crest-split/out/split/seed202.npz
.scratch/crest-split/out/split/seed303.json
.scratch/crest-split/out/split/seed303.npz
.scratch/crest-split/out/split/seed42.json
.scratch/crest-split/out/split/seed42.npz
.scratch/crest-split/out/try4/seed101.npz
.scratch/crest-split/out/try4/seed202.npz
.scratch/crest-split/out/try4/seed303.npz
.scratch/crest-split/out/try4/seed42.npz
.scratch/crest-split/out/zoom303.png
.scratch/crest-split/review/words.md
.scratch/crest-split/review/words.md.json
.scratch/valley-line/out/try1/measure.json
.scratch/valley-line/out/try1/seed101.json
.scratch/valley-line/out/try1/seed101.npz
.scratch/valley-line/out/try1/seed202.json
.scratch/valley-line/out/try1/seed202.npz
.scratch/valley-line/out/try1/seed303.json
.scratch/valley-line/out/try1/seed303.npz
.scratch/valley-line/out/try1/seed42.json
.scratch/valley-line/out/try1/seed42.npz
.scratch/valley-line/out/try2/measure.json
.scratch/valley-line/out/try2/seed101.json
.scratch/valley-line/out/try2/seed101.npz
.scratch/valley-line/out/try2/seed202.json
.scratch/valley-line/out/try2/seed202.npz
.scratch/valley-line/out/try2/seed303.json
.scratch/valley-line/out/try2/seed303.npz
.scratch/valley-line/out/try2/seed42.json
.scratch/valley-line/out/try2/seed42.npz
.scratch/valley-line/out/try3/measure.json
.scratch/valley-line/out/try3/seed101.json
.scratch/valley-line/out/try3/seed101.npz
.scratch/valley-line/out/try3/seed202.json
.scratch/valley-line/out/try3/seed202.npz
.scratch/valley-line/out/try3/seed303.json
.scratch/valley-line/out/try3/seed303.npz
.scratch/valley-line/out/try3/seed42.json
.scratch/valley-line/out/try3/seed42.npz
.scratch/valley-line/out/valley_try1_contours.png
.scratch/valley-line/out/valley_try1_highlight.png
.scratch/valley-line/out/valley_try1_orientation.json
.scratch/valley-line/out/valley_try1_plain.png
.scratch/valley-line/out/valley_try2_contours.png
.scratch/valley-line/out/valley_try2_highlight.png
.scratch/valley-line/out/valley_try2_orientation.json
.scratch/valley-line/out/valley_try2_plain.png
.scratch/valley-line/out/valley_try3_contours.png
.scratch/valley-line/out/valley_try3_highlight.png
.scratch/valley-line/out/valley_try3_orientation.json
.scratch/valley-line/out/valley_try3_plain.png
.scratch/valley-line/review/words.md
.scratch/valley-line/review/words.md.json
.scratch/valley-line/run.py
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
Tools/pgen/valley.py

```diff
diff --git a/Tools/pgen/COMPOSITION.md b/Tools/pgen/COMPOSITION.md
index cc308f2..fb972e5 100644
--- a/Tools/pgen/COMPOSITION.md
+++ b/Tools/pgen/COMPOSITION.md
@@ -41,7 +41,9 @@ The heights are: the sweep, plus the crest line's peak term, plus every placed s
 
 ## Where the crest layer sits
 
-**Split, 2026-12-11** (go-ahead `.claude/go-ahead/2026-12-11-crest-split.md`): the crest line is `crest.py` (`line()`, `peaks()`), the sweep is `sweep.py` (`sweep()`, which owns the 20 m floor and, for now, the valley tie and the two dials); `generate()` adds the sweep and the peaks' term. The peaks' east width is drawn from `crest.peak_east`, so the `Wc` tie is gone; the 20 m floor never binds on the four Seeds (smallest relief before it: 54 m), so that tie moved no heights. The valley tie is the one left. The record below is the state before the split.
+**Split, 2026-12-11** (go-ahead `.claude/go-ahead/2026-12-11-crest-split.md`): the crest line is `crest.py` (`line()`, `peaks()`), the sweep is `sweep.py` (`sweep()`, which owns the 20 m floor and, for now, the valley tie and the two dials); `generate()` adds the sweep and the peaks' term. The peaks' east width is drawn from `crest.peak_east`, so the `Wc` tie is gone; the 20 m floor never binds on the four Seeds (smallest relief before it: 54 m), so that tie moved no heights. The record below is the state before the split.
+
+**Layer 2, 2026-12-11** (go-ahead `.claude/go-ahead/2026-12-11-valley-line.md`): the valley line is `valley.py` (`line()`: the creek's x per row from stream `valley.line`, and its long profile from the two dials, which moved here from the sweep). The sweep reads it in place of the fixed floor width, so the valley tie is gone: no cross-item tie is left. The one place the two lines meet is in the sweep, as this page says: where the creek's line would run onto the apron or the cliff, the sweep holds the creek at the apron's foot. In the same step the sweep's apron changed: its length is drawn from the objective (450-650 m south, 1100-1600 m north) and its height is length times slope, softly capped at 0.6 of the relief; try 4's apron (half the relief, none where the crest is low) was 0-300 m long.
 
 Before the split, `crest.py` (try 4) made two items at once: the crest line (planform, trend, peaks and saddles, the peak shapes) and the sweep (the whole cross-section). Within the crest line, the trend and the peaks read each other (the summit's trend height is set from its peak's drop, line 100; the other peaks are capped below the trend, line 110): that is inside one item and is allowed. Every read across the two items:
 
diff --git a/Tools/pgen/__init__.py b/Tools/pgen/__init__.py
index 45204db..1c2a3e7 100644
--- a/Tools/pgen/__init__.py
+++ b/Tools/pgen/__init__.py
@@ -1,14 +1,15 @@
 """The Patch generator: layers of feature lines (the comparison step, 2026-12-11).
 
-One pure entry: generate(seed, dials) -> heights. Items today: the crest line (crest.py) and the
-sweep (sweep.py). This is the only place items are put together (COMPOSITION.md).
+One pure entry: generate(seed, dials) -> heights. Items today: the crest line (crest.py), the
+valley line (valley.py) and the sweep (sweep.py). This is the only place items are put together
+(COMPOSITION.md).
 """
 
 from typing import Any, NamedTuple
 
-from . import crest, sweep
+from . import crest, sweep, valley
 from .shape import F, Y
-from .sweep import Dials
+from .valley import Dials
 
 __all__ = ["Crest", "Dials", "build", "generate"]
 
@@ -22,14 +23,15 @@ class Crest(NamedTuple):
 
 def build(seed: int, dials: Dials | None = None) -> Crest:
     ln = crest.line(seed)
+    vl = valley.line(seed, dials or Dials())
 
     def ridge(v: F) -> F:
         out: F = ln.trend(v) - ln.B
         return out
 
-    zs, info = sweep.sweep(seed, dials or Dials(), ln.xc, ridge)
+    zs, info = sweep.sweep(seed, ln.xc, ridge, vl.xv, vl.low)
     z = zs + crest.peaks(ln)
-    return Crest(z, ln.xc, ln.trend(Y), {"seed": seed, **ln.info, **info})
+    return Crest(z, ln.xc, ln.trend(Y), {"seed": seed, **ln.info, **vl.info, **info})
 
 
 def generate(seed: int, dials: Dials | None = None) -> F:
diff --git a/Tools/pgen/streams.py b/Tools/pgen/streams.py
index bb74a1f..07e0242 100644
--- a/Tools/pgen/streams.py
+++ b/Tools/pgen/streams.py
@@ -12,6 +12,7 @@ STREAMS = {
     "crest.section": 3,  # the cross-section swept along the crest
     "crest.peak_shapes": 4,  # the saddle level (first draw), then each peak's width west
     "crest.peak_east": 5,  # the peaks' width down the cliff, south and north
+    "valley.line": 6,  # the creek's line: start, bearing, bends
 }
 
 
diff --git a/Tools/pgen/sweep.py b/Tools/pgen/sweep.py
index 97bbb1f..5abffa1 100644
--- a/Tools/pgen/sweep.py
+++ b/Tools/pgen/sweep.py
@@ -1,9 +1,11 @@
 """The sweep item: the cuesta cross-section (dip slope, cliff, apron, valley floor, east rise)
 swept along the crest line. From the crest test's try 4, split from the crest line on 2026-12-11
-(COMPOSITION.md).
+(COMPOSITION.md); the valley floor follows the valley line from layer 2 (2026-12-11).
 
-Reads the crest line's planform `xc` and its trend less the saddle level (`ridge`), its own
-stream crest.section and the dials. Never reads the peaks' term.
+Reads the crest line's planform `xc` and its trend less the saddle level (`ridge`), the valley
+line's creek `xv` and long profile `low`, and its own stream crest.section. Never reads the peaks'
+term. Where the creek's line would run onto the apron, the sweep holds the creek at the apron's
+foot: the one place the two lines meet.
 
 The trend (summit, fall north of it) shapes the crest and the ground within a few hundred metres
 of it; the far dip slope and the ground east of the cliff follow a slow level (the relief
@@ -11,7 +13,6 @@ smoothed along y), so the summit can't tilt whole rows.
 """
 
 from collections.abc import Callable
-from dataclasses import dataclass
 from typing import Any
 
 import numpy as np
@@ -20,22 +21,13 @@ from .shape import SIZE, F, X, Y, slow, softplus
 from .streams import stream
 
 
-@dataclass(frozen=True)
-class Dials:
-    """Author-set, not random. The valley line's, used by the sweep until a valley line exists."""
-
-    base_south: float = 372.0  # objective: the valley low line, m, at the south edge
-    base_north: float = 318.0  # and at the north edge
-
-
-def sweep(seed: int, dials: Dials, xc: F, ridge: Callable[[F], F]) -> tuple[F, dict[str, Any]]:
-    """The base surface over the Patch. `ridge(y)` is the crest's height at saddle level."""
+def sweep(
+    seed: int, xc: F, ridge: Callable[[F], F], xv: F, low: Callable[[F], F]
+) -> tuple[F, dict[str, Any]]:
+    """The base surface over the Patch. `ridge(y)` is the crest's height at saddle level; `low(y)`
+    the creek's height."""
     r = stream(seed, "crest.section")
-    fall = dials.base_south - dials.base_north
-
-    def base_at(v: F) -> F:
-        return dials.base_south - fall * v / SIZE
-
+    base_at = low
     base = base_at(Y)
     k = r.uniform(0.3, 2.5)  # dip slope: 0.3 ~ plane (C5), 2.5 concave (C3)
     past = r.uniform(0, 300)  # dip slope meets base level at or past the west edge
@@ -43,6 +35,8 @@ def sweep(seed: int, dials: Dials, xc: F, ridge: Callable[[F], F]) -> tuple[F, d
     ap_s, ap_n = r.uniform(5, 9), r.uniform(11, 15)  # apron slope, deg (objective 7 / 13)
     fl_s, fl_n = r.uniform(300, 600), r.uniform(50, 150)  # valley floor width
     rise = np.tan(np.radians(r.uniform(2, 3)))  # east rise
+    sw = np.tan(np.radians(r.uniform(0.5, 1.5)))  # low ground falling to the creek: "nearly level"
+    la_s, la_n = r.uniform(450, 650), r.uniform(1100, 1600)  # apron length (objective 540 / 1360)
     f = Y / SIZE
     Wc = wc_s + (wc_n - wc_s) * f
     tap = np.tan(np.radians(ap_s + (ap_n - ap_s) * f))
@@ -60,8 +54,13 @@ def sweep(seed: int, dials: Dials, xc: F, ridge: Callable[[F], F]) -> tuple[F, d
     # smoothed along y (Gaussian, sigma 500 m). With each row's whole relief (try 3), the fall
     # north of the summit tilted the whole slope at once and drew E-W seams.
     rel_s = slow(relief_at)
-    north_part = np.clip((rel_s + base - 550) / 350, 0, 1)
-    apron_h = np.minimum(rel_s * 0.5 * north_part, rel_s - 20)  # fit: C3 S/N
+    # The apron's height is its length times its slope (02: about 7 deg over 540 m in the south,
+    # 13 deg over 1360 m in the north), at most 0.6 of the relief so a cliff stands above it. Try
+    # 4's apron (half the relief, none where the crest is low) was 0-300 m long against C3's
+    # 540-1360 m.
+    La = la_s + (la_n - la_s) * f
+    # A soft minimum (over ~20 m): a hard one drew E-W seams where it switched (try 2).
+    apron_h = -softplus(-tap * La + 0.6 * rel_s, 20) + 0.6 * rel_s
     cliff = relief - apron_h
 
     u = X[None, :] - xc[:, None]  # metres east of the crest
@@ -74,20 +73,39 @@ def sweep(seed: int, dials: Dials, xc: F, ridge: Callable[[F], F]) -> tuple[F, d
     tc = np.clip(uc / Wc[:, None], 0, 1)
     s = tc * tc * (3 - 2 * tc)
     apron = apron_h[:, None]
-    ua = np.maximum(uc - Wc[:, None], 0)
+    # Metres past the cliff's foot, rounded over ~40 m so the apron starts falling before the
+    # cliff flattens out: a hard start left a flat bench that drew a bright N-S line (try 2).
+    ua = softplus(uc - Wc[:, None], 40)
     # Scaled so it starts at exactly the apron height: unscaled, softplus added 15*ln2 = 10 m
     # where the apron is low (the south), a step that drew a thin lit N-S line along the crest.
     za = softplus(apron - tap[:, None] * ua, 15) * apron / softplus(apron, 15)
     lenA = apron / tap[:, None]
-    # The valley floor sits a fixed distance east of the apron's foot: the valley tie, kept until
-    # a valley line item exists (COMPOSITION.md).
-    ue = softplus(ua - lenA - Fl[:, None], 60)
-    ze = base[:, None] + cliff[:, None] * (1 - s) + za + rise * ue
+    d = np.maximum(ua - lenA, 0)  # metres east of the apron's foot
+    # The creek, in metres east of the apron's foot; held at the foot (softly, over ~100 m) where
+    # its line would run onto the apron or the cliff.
+    c = softplus(np.sqrt((xv - xc) ** 2 + 30.0**2) - 30.0 - Wc - apron_h / tap, 100)[:, None]
+
+    def valley(dd: F) -> F:
+        """From the apron's foot: down to the creek at sw, up at sw for Fl past it (the nearly
+        level low ground; dead level put the lowest point at its east end), then the rise."""
+        e = softplus(dd - c - Fl[:, None], 60)
+        out: F = -sw * dd + 2 * sw * softplus(dd - c, 60) + (rise - sw) * e
+        return out
+
+    # The apron's foot stands lift above the creek, so the low ground falls to the creek; the
+    # cliff is shortened by the same, so the crest keeps its height.
+    lift = sw * c
+    ze = (
+        base[:, None] + lift + (cliff[:, None] - lift) * (1 - s) + za
+        + valley(d) - valley(np.zeros_like(d))
+    )  # fmt: skip
     z: F = np.where(u < 0, zw, ze)
     info = {
         "dip_k": k,
         "dip_past_west_edge": past,
         "cliff_width_s_n": [wc_s, wc_n],
         "apron_deg_s_n": [ap_s, ap_n],
+        "low_ground_deg": np.degrees(np.arctan(sw)),
+        "apron_length_s_n": [la_s, la_n],
     }
     return z, info
diff --git a/Tools/pgen/test_items.py b/Tools/pgen/test_items.py
index fd3b0e1..1048fa9 100644
--- a/Tools/pgen/test_items.py
+++ b/Tools/pgen/test_items.py
@@ -7,24 +7,25 @@ from pathlib import Path
 
 import numpy as np
 
-from . import crest, streams, sweep
+from . import crest, streams, sweep, valley
 from .shape import F
-from .sweep import Dials
+from .valley import Dials
 
 SEEDS = (42, 101, 202, 303)
-ITEMS = ("crest", "sweep")
+ITEMS = ("crest", "sweep", "valley")
 SHARED = {"shape", "streams"}
 
 
 def terms(seed: int, dials: Dials) -> tuple[F, F]:
     """(the sweep's term, the peaks' term), as generate() puts them together."""
     ln = crest.line(seed)
+    vl = valley.line(seed, dials)
 
     def ridge(v: F) -> F:
         out: F = ln.trend(v) - ln.B
         return out
 
-    return sweep.sweep(seed, dials, ln.xc, ridge)[0], crest.peaks(ln)
+    return sweep.sweep(seed, ln.xc, ridge, vl.xv, vl.low)[0], crest.peaks(ln)
 
 
 def with_stream(name: str, seed: int, dials: Dials) -> tuple[F, F]:
@@ -40,7 +41,8 @@ def with_stream(name: str, seed: int, dials: Dials) -> tuple[F, F]:
 def test_locality() -> None:
     """A changed stream or dial moves its own item's term and its dependents' only. The sweep
     reads the crest line, so a crest stream may move it; but the sweep never reads the peaks'
-    east width, so crest.peak_east moves the peaks' term alone."""
+    east width, so crest.peak_east moves the peaks' term alone. The valley line's stream and dials
+    move the sweep only."""
     for seed in SEEDS:
         d = Dials()
         s0, p0 = terms(seed, d)
@@ -48,6 +50,8 @@ def test_locality() -> None:
         assert np.array_equal(p0, p1) and not np.array_equal(s0, s1), seed
         s1, p1 = with_stream("crest.peak_east", seed, d)
         assert np.array_equal(s0, s1) and not np.array_equal(p0, p1), seed
+        s1, p1 = with_stream("valley.line", seed, d)
+        assert np.array_equal(p0, p1) and not np.array_equal(s0, s1), seed
         s1, p1 = terms(seed, Dials(base_south=360.0, base_north=300.0))
         assert np.array_equal(p0, p1) and not np.array_equal(s0, s1), seed
```

## Pictures (open each with Read)
- D:\Unreal\Projects\PGenAusLandscape\.scratch\valley-line\out\valley_try3_plain.png (840693 bytes, sha256 58fe0d42329b169b)
- D:\Unreal\Projects\PGenAusLandscape\.scratch\valley-line\out\valley_try3_highlight.png (876104 bytes, sha256 e785cee9928d7091)
- D:\Unreal\Projects\PGenAusLandscape\.scratch\valley-line\out\valley_try2_highlight.png (878575 bytes, sha256 df30d4c49f340f75)
- D:\Unreal\Projects\PGenAusLandscape\.scratch\valley-line\out\valley_try1_plain.png (837460 bytes, sha256 8325982ab3ae0476)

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
