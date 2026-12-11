# Review brief
You are the reviewer. You can only send back. Try to disprove the claim. You have no builder notes by design.
Reply with exactly one of: `send-back: <reasons, numbered>` or `no fault found`; then a section `What the author might rule the other way:` (one line each), then `Next prompt:` in five parts (what is wanted, where it was seen, what done looks like, what not to touch, how to prove it).

## Claim (the builder's one line)
Dip valleys try 3 of 3: length fitted to C3 (read 600/800/800/800 m, C3 600). Check 3 (measure.json): CV null/0.41/null/null, 2-4 valleys at 600 m; heads CV 0.21/0.17/0.28/0.21: below C3's 0.28-0.51 on 3 Seeds (heads sit at saddles). Pits: none on heights; dips alone 80 m/km plane 0-0.44, 20 m/km 9-20, flat 27-40 m. Locality, imports, lint pass.

## Criteria (as agreed at the go-ahead, verbatim)
# Layer 3, item 1: the dip-slope valleys

1. **Your words:** "2" (move on to layer 3); "I want to keep moving the code forward". The objective: "Dip-slope valleys that are irregularly spaced, splayed and of varied length, heading below the crest's peaks (crest-peaks ruling)". C3 reading 9, wrong on the old Seed 42: "narrow grooves at an even spacing; C3's are broad, uneven hollows".
2. **Method:** the usual way is a set of placed valley shapes, each cut along its own path (explainer `Resources/Docs/Explainers/m03-terrain-approaches.md`). That's what this is, and what `COMPOSITION.md` already gives layer 3. Each valley is one soft hollow, broad and with a rounded cross-section. Its head sits at a saddle of the crest line. It runs west, about square to the crest, with its own drawn turn off square (splay), one slow snake, a length and a depth, and fades out westward. Heads closer than 250 m are thinned out (04's check c: C3's gaps are 220-1520 m, uneven, never rhythmic). New file `Tools/pgen/dips.py`, stream `dip.place`. It reads the crest line for positions only and never reads a height.
3. **Hypothesis:** soft, single, placed hollows at the saddles give C3's broad, uneven dip-slope valleys without grooves or a rhythm. Shown wrong if the sheet shows grooves, an even comb, or closed pits.
4. **Tries:** at most 3. New checks: (1) the sheet; (2) a pit check: no closed hollow deeper than 1 m; (3) the spacing of the cut valleys 600 m west of the crest, measured with 04's check c (CV above 0.25, like C3's 0.28-0.51).
5. **Who judges:** you, on the whole-Patch sheet. Try this: open `.scratch/dip-valleys/out/dips_plain.png` and look west of the crest. Are there broad, uneven hollows like C3's, with no grooves?
6. **level:** Engineer (works on branch crest-line, commits by path, no push).
7. **Out of scope:** the crest, the valley line, the sweep (the steep south-edge apron stays logged); the knob ridge and spur tips (later layer 3 items); texture and finish; Unreal. Depth is drawn per valley, not scaled from crest height: the composition rule lets a placed shape read lines for position only. "The deepest valleys sit below the highest crest" is listed, not built.
8. **Looks open?** No. C3 reading 9 sets the look.
9. **Reviews:** one `claim-review` with the taste screen before you see the sheet. It checks the depth and width fitted to C3 against the DEM, because that is the one new reading.
10. **Code build:** one builder (this session). It owns `Tools/pgen/dips.py`, `streams.py`, `__init__.py`, `test_items.py`, `COMPOSITION.md` and `.scratch/dip-valleys/`. Ponytail: on. Locality test: `dip.place` moves only the dips term.

**m03 lessons:** 6 and 40 (soft, single, Seed-placed shapes passed; periodic shapes failed): followed. 19 (analytic V cuts gave ribs and grooves): this differs with a broad, rounded cross-section, one per saddle, not a field. 21 (gully fade made closed basins): the pit check covers it.
**Criteria and checks:** broad and uneven: the sheet (author). Not rhythmic: spacing CV (check 3). No pits: the pit check. Heads at saddles: no check (by construction).

## The author's words (typed text only; pasted text is the session's)
# Yardstick: the author's prompts, typed text only

Project D:\Unreal\Projects\PGenAusLandscape; window 2026-12-11 to now; 100 prompts. Pasted text is marked and not quoted here; a quote found only in pasted text is the session's words, not the author's.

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

## q-3785b9 | 2026-12-11T09:07:07Z | session d8e7b40a | typed
Which one matches the geology?

## q-65b7b5 | 2026-12-11T09:10:32Z | session d8e7b40a | typed
Ok if B was right all along why was I asked?

## q-fcb561 | 2026-12-11T09:11:10Z | session 2fe63f23 | typed
Anything else?

## q-27852d | 2026-12-11T09:11:42Z | session 2fe63f23 | typed
Movw and close this session

## q-81bb1e | 2026-12-11T09:11:56Z | session 79739f44 | typed
Yes

## q-4b0276 | 2026-12-11T09:12:25Z | session d8e7b40a | typed
B and note the mistakes for review at close of session

## q-60b68d | 2026-12-11T09:18:53Z | session d8e7b40a | typed
Y

## q-c6e22f | 2026-12-11T09:40:55Z | session d8e7b40a | typed
Why do we need a new plan? Where is my short actionable decisions ?

## q-3b7e7d | 2026-12-11T09:41:14Z | session d8e7b40a | typed
2

## q-d645e1 | 2026-12-11T09:43:59Z | session d8e7b40a | typed
Y

## Change since dd39602 (HEAD eff897b)
```
.scratch/dip-valleys/measure.py                    |   87 +
 .scratch/dip-valleys/out/dips_try1_contours.png    |    3 +
 .scratch/dip-valleys/out/dips_try1_highlight.png   |    3 +
 .../dip-valleys/out/dips_try1_orientation.json     |  126 +
 .scratch/dip-valleys/out/dips_try1_plain.png       |    3 +
 .scratch/dip-valleys/out/dips_try2_contours.png    |    3 +
 .scratch/dip-valleys/out/dips_try2_highlight.png   |    3 +
 .../dip-valleys/out/dips_try2_orientation.json     |  126 +
 .scratch/dip-valleys/out/dips_try2_plain.png       |    3 +
 .scratch/dip-valleys/out/dips_try3_contours.png    |    3 +
 .scratch/dip-valleys/out/dips_try3_highlight.png   |    3 +
 .../dip-valleys/out/dips_try3_orientation.json     |  126 +
 .scratch/dip-valleys/out/dips_try3_plain.png       |    3 +
 .scratch/dip-valleys/out/try1/measure.json         |   95 +
 .scratch/dip-valleys/out/try1/read.json            |  238 ++
 .scratch/dip-valleys/out/try2/measure.json         |   95 +
 .scratch/dip-valleys/out/try2/read.json            |  222 ++
 .scratch/dip-valleys/out/try3/measure.json         |  104 +
 .scratch/dip-valleys/out/try3/read.json            |  206 ++
 .scratch/dip-valleys/out/valleys.json              |  126 +
 .scratch/dip-valleys/read_built.py                 |   22 +
 .scratch/dip-valleys/review/brief-claim-1.md       | 1292 ++++++++
 .scratch/dip-valleys/review/brief-claim-2.md       | 3382 ++++++++++++++++++++
 .scratch/dip-valleys/run.py                        |   84 +
 Tools/pgen/COMPOSITION.md                          |    2 +
 Tools/pgen/__init__.py                             |   11 +-
 Tools/pgen/dips.py                                 |   60 +
 Tools/pgen/streams.py                              |    1 +
 Tools/pgen/test_items.py                           |   41 +-
 29 files changed, 6452 insertions(+), 21 deletions(-)
```
New untracked files:
.claude/go-ahead/2026-12-10-rule-reject.md
.claude/go-ahead/2026-12-11-pgen-env.md
.scratch/apron-fit/out/rows.json
.scratch/apron-fit/review/brief-claim-3.md
.scratch/apron-fit/review/words.md
.scratch/apron-fit/review/words.md.json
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
.scratch/dip-valleys/out/try1/seed101.json
.scratch/dip-valleys/out/try1/seed101.npz
.scratch/dip-valleys/out/try1/seed202.json
.scratch/dip-valleys/out/try1/seed202.npz
.scratch/dip-valleys/out/try1/seed303.json
.scratch/dip-valleys/out/try1/seed303.npz
.scratch/dip-valleys/out/try1/seed42.json
.scratch/dip-valleys/out/try1/seed42.npz
.scratch/dip-valleys/out/try2/seed101.json
.scratch/dip-valleys/out/try2/seed101.npz
.scratch/dip-valleys/out/try2/seed202.json
.scratch/dip-valleys/out/try2/seed202.npz
.scratch/dip-valleys/out/try2/seed303.json
.scratch/dip-valleys/out/try2/seed303.npz
.scratch/dip-valleys/out/try2/seed42.json
.scratch/dip-valleys/out/try2/seed42.npz
.scratch/dip-valleys/out/try3/seed101.json
.scratch/dip-valleys/out/try3/seed101.npz
.scratch/dip-valleys/out/try3/seed202.json
.scratch/dip-valleys/out/try3/seed202.npz
.scratch/dip-valleys/out/try3/seed303.json
.scratch/dip-valleys/out/try3/seed303.npz
.scratch/dip-valleys/out/try3/seed42.json
.scratch/dip-valleys/out/try3/seed42.npz
.scratch/dip-valleys/review/words.md
.scratch/dip-valleys/review/words.md.json
.scratch/valley-line/out/apron1/seed101.json
.scratch/valley-line/out/apron1/seed101.npz
.scratch/valley-line/out/apron1/seed202.json
.scratch/valley-line/out/apron1/seed202.npz
.scratch/valley-line/out/apron1/seed303.json
.scratch/valley-line/out/apron1/seed303.npz
.scratch/valley-line/out/apron1/seed42.json
.scratch/valley-line/out/apron1/seed42.npz
.scratch/valley-line/out/apron2/seed101.json
.scratch/valley-line/out/apron2/seed101.npz
.scratch/valley-line/out/apron2/seed202.json
.scratch/valley-line/out/apron2/seed202.npz
.scratch/valley-line/out/apron2/seed303.json
.scratch/valley-line/out/apron2/seed303.npz
.scratch/valley-line/out/apron2/seed42.json
.scratch/valley-line/out/apron2/seed42.npz
.scratch/valley-line/out/apron3/seed101.json
.scratch/valley-line/out/apron3/seed101.npz
.scratch/valley-line/out/apron3/seed202.json
.scratch/valley-line/out/apron3/seed202.npz
.scratch/valley-line/out/apron3/seed303.json
.scratch/valley-line/out/apron3/seed303.npz
.scratch/valley-line/out/apron3/seed42.json
.scratch/valley-line/out/apron3/seed42.npz
.scratch/valley-line/out/try1/seed101.json
.scratch/valley-line/out/try1/seed101.npz
.scratch/valley-line/out/try1/seed202.json
.scratch/valley-line/out/try1/seed202.npz
.scratch/valley-line/out/try1/seed303.json
.scratch/valley-line/out/try1/seed303.npz
.scratch/valley-line/out/try1/seed42.json
.scratch/valley-line/out/try1/seed42.npz
.scratch/valley-line/out/try2/seed101.json
.scratch/valley-line/out/try2/seed101.npz
.scratch/valley-line/out/try2/seed202.json
.scratch/valley-line/out/try2/seed202.npz
.scratch/valley-line/out/try2/seed303.json
.scratch/valley-line/out/try2/seed303.npz
.scratch/valley-line/out/try2/seed42.json
.scratch/valley-line/out/try2/seed42.npz
.scratch/valley-line/out/try3/seed101.json
.scratch/valley-line/out/try3/seed101.npz
.scratch/valley-line/out/try3/seed202.json
.scratch/valley-line/out/try3/seed202.npz
.scratch/valley-line/out/try3/seed303.json
.scratch/valley-line/out/try3/seed303.npz
.scratch/valley-line/out/try3/seed42.json
.scratch/valley-line/out/try3/seed42.npz
.scratch/valley-line/review/words.md
.scratch/valley-line/review/words.md.json
Resources/Docs/Explainers/clean-harness-08-at-a-glance.md
Resources/Docs/Handoff/process-review-2026-12-08-ai-gamedev-reddit.md
Resources/Docs/Handoff/process-review-2026-12-08-spec-driven-development.md
Resources/Docs/Handoff/process-review-2026-12-10-claude-md-rules.md
Resources/Docs/Handoff/skill-adoption-2026-12-08.md
Resources/Docs/Handoff/skill-adoption-2026-12-08/terrain-measures-draft-SKILL.md
Resources/Docs/Handoff/skill-adoption-2026-12-08/test-design-and-verdicts.md
Resources/Docs/Handoff/skill-adoption-2026-12-08/test-run-measure.py
Resources/Docs/Handoff/skill-adoption-2026-12-08/test-run-result.md
Resources/Docs/Visuals/clean-harness-06-checks.svg
Resources/Docs/Visuals/clean-harness-08-loop.svg
Resources/Docs/Visuals/clean-harness-08-where.svg

```diff
diff --git a/.scratch/dip-valleys/measure.py b/.scratch/dip-valleys/measure.py
new file mode 100644
index 0000000..3e5a8c5
--- /dev/null
+++ b/.scratch/dip-valleys/measure.py
@@ -0,0 +1,87 @@
+"""Dip-slope valleys on C3 (and C5), read-only. 20 m panels from Tools/compare (north up).
+Method (04's check c, extended): along lines parallel to the crest at 200, 400, ... 1400 m west of
+it, the profile along y (blur sigma 40 m, minus a 1 km running mean); valleys = minima that are the
+lowest point within +-150 m and at least 10 m below the lower flanking maximum. Minima are linked
+across offsets when within 160 m in y, giving each valley's length (west from the crest), its
+splay (change of y per km west, i.e. its bearing off due west), its depth and width at 600 m.
+Run from Tools/: .venv/Scripts/python.exe ../.scratch/dip-valleys/measure.py  -> out/valleys.json"""
+import json
+import sys
+from pathlib import Path
+
+import numpy as np
+
+sys.path.insert(0, str(Path.cwd()))
+from compare.sheet import blur, crest_line, load_real  # noqa: E402
+
+OUT = Path(__file__).resolve().parent / "out"
+C = 20.0
+OFFS = list(range(200, 1601, 200))
+
+
+def minima(prof):
+    found = []
+    for i in range(8, len(prof) - 8):
+        w = prof[max(0, i - 8): i + 9]
+        if prof[i] != w.min():
+            continue
+        left, right = prof[:i], prof[i + 1:]
+        lo = max(0, i - 40)
+        lm, rm = prof[lo:i].max() if i > lo else prof[i], prof[i + 1:i + 41].max() if i + 1 < len(prof) else prof[i]
+        depth = min(lm, rm) - prof[i]
+        if depth >= 10:
+            li = lo + int(np.argmax(prof[lo:i])); ri = i + 1 + int(np.argmax(prof[i + 1:i + 41]))
+            found.append((i, depth, (ri - li) * C))
+    return found
+
+
+def read(z):
+    """The valleys on one 20 m panel (200 x 200, row 0 north), crest found by 04's tracker."""
+    zb = blur(z, 2.0)
+    cf = crest_line(z)  # crest column per row
+    rows = np.arange(z.shape[0])
+    per = {}
+    for off in OFFS:
+        cols = np.clip(np.round(cf - off / C).astype(int), 0, z.shape[1] - 1)
+        ok = (cf - off / C) >= 0
+        prof = zb[rows, cols]
+        k = 50
+        trend = np.convolve(np.pad(prof, k, mode="edge"), np.ones(2 * k + 1) / (2 * k + 1), mode="valid")
+        p = prof - trend
+        per[off] = [(r, d, w) for r, d, w in minima(p) if ok[r]]
+    # link across offsets starting from 200 m
+    valleys = []
+    for r0, d0, w0 in per[OFFS[0]] + per[OFFS[1]]:
+        if any(abs(v["rows"][0] - r0) < 8 for v in valleys):
+            continue
+        track = [(OFFS[0] if (r0, d0, w0) in per[OFFS[0]] else OFFS[1], r0, d0, w0)]
+        for off in OFFS[OFFS.index(track[0][0]) + 1:]:
+            cand = [m for m in per[off] if abs(m[0] - track[-1][1]) * C <= 160]
+            if not cand:
+                break
+            m = min(cand, key=lambda m: abs(m[0] - track[-1][1]))
+            track.append((off, *m))
+        if len(track) < 2:
+            continue
+        offs = np.array([t[0] for t in track]); ys = (z.shape[0] - np.array([t[1] for t in track]) - 0.5) * C
+        splay = np.polyfit(offs, ys, 1)[0] * 1000 if len(track) > 2 else float((ys[-1] - ys[0]) / (offs[-1] - offs[0]) * 1000)
+        at600 = [t for t in track if t[0] == 600]
+        valleys.append({"y_head_m": round(float(ys[0])), "rows": [int(t[1]) for t in track],
+                        "length_m": int(offs[-1] - track[0][0] + 200), "splay_m_per_km": round(float(splay)),
+                        "depth_m": round(float(at600[0][2] if at600 else track[0][2]), 1),
+                        "width_m": round(float(at600[0][3] if at600 else track[0][3]))})
+    valleys.sort(key=lambda v: v["y_head_m"])
+    ys = np.array([v["y_head_m"] for v in valleys])
+    return {"count": len(valleys), "valleys": [{k: v for k, v in x.items() if k != "rows"} for x in valleys],
+                 "spacing_m": np.diff(ys).round().tolist(),
+                 "length_m_p10_50_90": np.percentile([v["length_m"] for v in valleys], [10, 50, 90]).round().tolist(),
+                 "depth_m_p10_50_90": np.percentile([v["depth_m"] for v in valleys], [10, 50, 90]).round(1).tolist(),
+                 "width_m_p10_50_90": np.percentile([v["width_m"] for v in valleys], [10, 50, 90]).round().tolist(),
+                 "splay_m_per_km_p10_50_90": np.percentile([v["splay_m_per_km"] for v in valleys], [10, 50, 90]).round().tolist()}
+
+
+if __name__ == "__main__":
+    res = {name: read(z) for name, z in load_real().items()}
+    (OUT / "valleys.json").write_text(json.dumps(res, indent=1))
+    for n, r in res.items():
+        print(n, {k: v for k, v in r.items() if k != "valleys"})
diff --git a/.scratch/dip-valleys/out/dips_try1_contours.png b/.scratch/dip-valleys/out/dips_try1_contours.png
new file mode 100644
index 0000000..28ffbae
--- /dev/null
+++ b/.scratch/dip-valleys/out/dips_try1_contours.png
@@ -0,0 +1,3 @@
+version https://git-lfs.github.com/spec/v1
+oid sha256:cc8484f3148a338adf4cb03c736fbd29022bcabf9f0b01ae9358a6fda484863a
+size 280440
diff --git a/.scratch/dip-valleys/out/dips_try1_highlight.png b/.scratch/dip-valleys/out/dips_try1_highlight.png
new file mode 100644
index 0000000..4b85d09
--- /dev/null
+++ b/.scratch/dip-valleys/out/dips_try1_highlight.png
@@ -0,0 +1,3 @@
+version https://git-lfs.github.com/spec/v1
+oid sha256:b03a0e4c0af0991f5bb589e38667e1dc373f31d1a4eb886c2daf86c99ee61796
+size 896829
diff --git a/.scratch/dip-valleys/out/dips_try1_orientation.json b/.scratch/dip-valleys/out/dips_try1_orientation.json
new file mode 100644
index 0000000..b67ddae
--- /dev/null
+++ b/.scratch/dip-valleys/out/dips_try1_orientation.json
@@ -0,0 +1,126 @@
+{
+ "stamp": "repo dd39602; old run1 85fb800428; new 27b2a2dc67; 20 m block mean, light NW 45 deg",
+ "orientation_ok": true,
+ "panels": {
+  "C3": {
+   "summit_y_m": 3450,
+   "summit_m": 913,
+   "crest_north_third_m": 815,
+   "crest_south_third_m": 530,
+   "crest_mean_x_m": 1190,
+   "summit_in_north": true,
+   "crest_in_west_half": true,
+   "ok": true,
+   "peaks": 6,
+   "saddles": 7
+  },
+  "C5": {
+   "summit_y_m": 1330,
+   "summit_m": 989,
+   "crest_north_third_m": 822,
+   "crest_south_third_m": 898,
+   "crest_mean_x_m": 2287,
+   "summit_in_north": false,
+   "crest_in_west_half": false,
+   "ok": "report only: real ground from the same DEM array as C3",
+   "peaks": 6,
+   "saddles": 4
+  },
+  "Old 42": {
+   "summit_y_m": 3930,
+   "summit_m": 916,
+   "crest_north_third_m": 804,
+   "crest_south_third_m": 506,
+   "crest_mean_x_m": 1268,
+   "summit_in_north": true,
+   "crest_in_west_half": true,
+   "ok": true,
+   "peaks": 4,
+   "saddles": 6
+  },
+  "Old 101": {
+   "summit_y_m": 3990,
+   "summit_m": 913,
+   "crest_north_third_m": 772,
+   "crest_south_third_m": 507,
+   "crest_mean_x_m": 1440,
+   "summit_in_north": true,
+   "crest_in_west_half": true,
+   "ok": true,
+   "peaks": 6,
+   "saddles": 6
+  },
+  "Old 202": {
+   "summit_y_m": 3970,
+   "summit_m": 896,
+   "crest_north_third_m": 773,
+   "crest_south_third_m": 512,
+   "crest_mean_x_m": 1269,
+   "summit_in_north": true,
+   "crest_in_west_half": true,
+   "ok": true,
+   "peaks": 5,
+   "saddles": 6
+  },
+  "Old 303": {
+   "summit_y_m": 3950,
+   "summit_m": 881,
+   "crest_north_third_m": 793,
+   "crest_south_third_m": 510,
+   "crest_mean_x_m": 1335,
+   "summit_in_north": true,
+   "crest_in_west_half": true,
+   "ok": true,
+   "peaks": 5,
+   "saddles": 6
+  },
+  "New 42": {
+   "summit_y_m": 2910,
+   "summit_m": 984,
+   "crest_north_third_m": 848,
+   "crest_south_third_m": 532,
+   "crest_mean_x_m": 1503,
+   "summit_in_north": true,
+   "crest_in_west_half": true,
+   "ok": true,
+   "peaks": 5,
+   "saddles": 6
+  },
+  "New 101": {
+   "summit_y_m": 2750,
+   "summit_m": 936,
+   "crest_north_third_m": 747,
+   "crest_south_third_m": 627,
+   "crest_mean_x_m": 1114,
+   "summit_in_north": true,
+   "crest_in_west_half": true,
+   "ok": true,
+   "peaks": 3,
+   "saddles": 4
+  },
+  "New 202": {
+   "summit_y_m": 3230,
+   "summit_m": 889,
+   "crest_north_third_m": 804,
+   "crest_south_third_m": 562,
+   "crest_mean_x_m": 1626,
+   "summit_in_north": true,
+   "crest_in_west_half": true,
+   "ok": true,
+   "peaks": 8,
+   "saddles": 4
+  },
+  "New 303": {
+   "summit_y_m": 3310,
+   "summit_m": 908,
+   "crest_north_third_m": 820,
+   "crest_south_third_m": 605,
+   "crest_mean_x_m": 1494,
+   "summit_in_north": true,
+   "crest_in_west_half": true,
+   "ok": true,
+   "peaks": 4,
+   "saddles": 3
+  }
+ }
+}
diff --git a/.scratch/dip-valleys/out/dips_try1_plain.png b/.scratch/dip-valleys/out/dips_try1_plain.png
new file mode 100644
index 0000000..cce6fce
--- /dev/null
+++ b/.scratch/dip-valleys/out/dips_try1_plain.png
@@ -0,0 +1,3 @@
+version https://git-lfs.github.com/spec/v1
+oid sha256:7d4d872cc0f522ded82bd2c18168ad33d83f0ec09cb42dd11a08bdbbed715cad
+size 860821
diff --git a/.scratch/dip-valleys/out/dips_try2_contours.png b/.scratch/dip-valleys/out/dips_try2_contours.png
new file mode 100644
index 0000000..9df26c4
--- /dev/null
+++ b/.scratch/dip-valleys/out/dips_try2_contours.png
@@ -0,0 +1,3 @@
+version https://git-lfs.github.com/spec/v1
+oid sha256:db28aaa77edee6f14ba0487f083130d7264f9b16c2a44e21a696f1c2f00011b6
+size 282754
diff --git a/.scratch/dip-valleys/out/dips_try2_highlight.png b/.scratch/dip-valleys/out/dips_try2_highlight.png
new file mode 100644
index 0000000..ba7f529
--- /dev/null
+++ b/.scratch/dip-valleys/out/dips_try2_highlight.png
@@ -0,0 +1,3 @@
+version https://git-lfs.github.com/spec/v1
+oid sha256:eaad279637f6d4ad67e35a54047488feecc758e723aaae65fe33da7faca46f38
+size 899731
diff --git a/.scratch/dip-valleys/out/dips_try2_orientation.json b/.scratch/dip-valleys/out/dips_try2_orientation.json
new file mode 100644
index 0000000..4a90850
--- /dev/null
+++ b/.scratch/dip-valleys/out/dips_try2_orientation.json
@@ -0,0 +1,126 @@
+{
+ "stamp": "repo 4d6d7a6; old run1 85fb800428; new 7be8cc09db; 20 m block mean, light NW 45 deg",
+ "orientation_ok": true,
+ "panels": {
+  "C3": {
+   "summit_y_m": 3450,
+   "summit_m": 913,
+   "crest_north_third_m": 815,
+   "crest_south_third_m": 530,
+   "crest_mean_x_m": 1190,
+   "summit_in_north": true,
+   "crest_in_west_half": true,
+   "ok": true,
+   "peaks": 6,
+   "saddles": 7
+  },
+  "C5": {
+   "summit_y_m": 1330,
+   "summit_m": 989,
+   "crest_north_third_m": 822,
+   "crest_south_third_m": 898,
+   "crest_mean_x_m": 2287,
+   "summit_in_north": false,
+   "crest_in_west_half": false,
+   "ok": "report only: real ground from the same DEM array as C3",
+   "peaks": 6,
+   "saddles": 4
+  },
+  "Old 42": {
+   "summit_y_m": 3930,
+   "summit_m": 916,
+   "crest_north_third_m": 804,
+   "crest_south_third_m": 506,
+   "crest_mean_x_m": 1268,
+   "summit_in_north": true,
+   "crest_in_west_half": true,
+   "ok": true,
+   "peaks": 4,
+   "saddles": 6
+  },
+  "Old 101": {
+   "summit_y_m": 3990,
+   "summit_m": 913,
+   "crest_north_third_m": 772,
+   "crest_south_third_m": 507,
+   "crest_mean_x_m": 1440,
+   "summit_in_north": true,
+   "crest_in_west_half": true,
+   "ok": true,
+   "peaks": 6,
+   "saddles": 6
+  },
+  "Old 202": {
+   "summit_y_m": 3970,
+   "summit_m": 896,
+   "crest_north_third_m": 773,
+   "crest_south_third_m": 512,
+   "crest_mean_x_m": 1269,
+   "summit_in_north": true,
+   "crest_in_west_half": true,
+   "ok": true,
+   "peaks": 5,
+   "saddles": 6
+  },
+  "Old 303": {
+   "summit_y_m": 3950,
+   "summit_m": 881,
+   "crest_north_third_m": 793,
+   "crest_south_third_m": 510,
+   "crest_mean_x_m": 1335,
+   "summit_in_north": true,
+   "crest_in_west_half": true,
+   "ok": true,
+   "peaks": 5,
+   "saddles": 6
+  },
+  "New 42": {
+   "summit_y_m": 2910,
+   "summit_m": 984,
+   "crest_north_third_m": 848,
+   "crest_south_third_m": 532,
+   "crest_mean_x_m": 1504,
+   "summit_in_north": true,
+   "crest_in_west_half": true,
+   "ok": true,
+   "peaks": 5,
+   "saddles": 6
+  },
+  "New 101": {
+   "summit_y_m": 2750,
+   "summit_m": 936,
+   "crest_north_third_m": 747,
+   "crest_south_third_m": 627,
+   "crest_mean_x_m": 1115,
+   "summit_in_north": true,
+   "crest_in_west_half": true,
+   "ok": true,
+   "peaks": 3,
+   "saddles": 4
+  },
+  "New 202": {
+   "summit_y_m": 3230,
+   "summit_m": 889,
+   "crest_north_third_m": 804,
+   "crest_south_third_m": 562,
+   "crest_mean_x_m": 1627,
+   "summit_in_north": true,
+   "crest_in_west_half": true,
+   "ok": true,
+   "peaks": 8,
+   "saddles": 4
+  },
+  "New 303": {
+   "summit_y_m": 3310,
+   "summit_m": 908,
+   "crest_north_third_m": 820,
+   "crest_south_third_m": 605,
+   "crest_mean_x_m": 1495,
+   "summit_in_north": true,
+   "crest_in_west_half": true,
+   "ok": true,
+   "peaks": 4,
+   "saddles": 3
+  }
+ }
+}
diff --git a/.scratch/dip-valleys/out/dips_try2_plain.png b/.scratch/dip-valleys/out/dips_try2_plain.png
new file mode 100644
index 0000000..4d9609d
--- /dev/null
+++ b/.scratch/dip-valleys/out/dips_try2_plain.png
@@ -0,0 +1,3 @@
+version https://git-lfs.github.com/spec/v1
+oid sha256:69638543e9348bfa88add9901355908a184fb818869ba58370f2c8bc1655e496
+size 863800
diff --git a/.scratch/dip-valleys/out/dips_try3_contours.png b/.scratch/dip-valleys/out/dips_try3_contours.png
new file mode 100644
index 0000000..e9b087b
--- /dev/null
+++ b/.scratch/dip-valleys/out/dips_try3_contours.png
@@ -0,0 +1,3 @@
+version https://git-lfs.github.com/spec/v1
+oid sha256:f754e4407419056f16de172253f9177de4179062f516c1e20bbd3c6a28bd3bba
+size 278741
diff --git a/.scratch/dip-valleys/out/dips_try3_highlight.png b/.scratch/dip-valleys/out/dips_try3_highlight.png
new file mode 100644
index 0000000..af9faec
--- /dev/null
+++ b/.scratch/dip-valleys/out/dips_try3_highlight.png
@@ -0,0 +1,3 @@
+version https://git-lfs.github.com/spec/v1
+oid sha256:a28ada2e04fde70037d1fdb47d25745e63e9fe0b80a9c637b29c459d001bb28c
+size 893558
diff --git a/.scratch/dip-valleys/out/dips_try3_orientation.json b/.scratch/dip-valleys/out/dips_try3_orientation.json
new file mode 100644
index 0000000..faa747f
--- /dev/null
+++ b/.scratch/dip-valleys/out/dips_try3_orientation.json
@@ -0,0 +1,126 @@
+{
+ "stamp": "repo 3d6487c; old run1 85fb800428; new a8aadf88af; 20 m block mean, light NW 45 deg",
+ "orientation_ok": true,
+ "panels": {
+  "C3": {
+   "summit_y_m": 3450,
+   "summit_m": 913,
+   "crest_north_third_m": 815,
+   "crest_south_third_m": 530,
+   "crest_mean_x_m": 1190,
+   "summit_in_north": true,
+   "crest_in_west_half": true,
+   "ok": true,
+   "peaks": 6,
+   "saddles": 7
+  },
+  "C5": {
+   "summit_y_m": 1330,
+   "summit_m": 989,
+   "crest_north_third_m": 822,
+   "crest_south_third_m": 898,
+   "crest_mean_x_m": 2287,
+   "summit_in_north": false,
+   "crest_in_west_half": false,
+   "ok": "report only: real ground from the same DEM array as C3",
+   "peaks": 6,
+   "saddles": 4
+  },
+  "Old 42": {
+   "summit_y_m": 3930,
+   "summit_m": 916,
+   "crest_north_third_m": 804,
+   "crest_south_third_m": 506,
+   "crest_mean_x_m": 1268,
+   "summit_in_north": true,
+   "crest_in_west_half": true,
+   "ok": true,
+   "peaks": 4,
+   "saddles": 6
+  },
+  "Old 101": {
+   "summit_y_m": 3990,
+   "summit_m": 913,
+   "crest_north_third_m": 772,
+   "crest_south_third_m": 507,
+   "crest_mean_x_m": 1440,
+   "summit_in_north": true,
+   "crest_in_west_half": true,
+   "ok": true,
+   "peaks": 6,
+   "saddles": 6
+  },
+  "Old 202": {
+   "summit_y_m": 3970,
+   "summit_m": 896,
+   "crest_north_third_m": 773,
+   "crest_south_third_m": 512,
+   "crest_mean_x_m": 1269,
+   "summit_in_north": true,
+   "crest_in_west_half": true,
+   "ok": true,
+   "peaks": 5,
+   "saddles": 6
+  },
+  "Old 303": {
+   "summit_y_m": 3950,
+   "summit_m": 881,
+   "crest_north_third_m": 793,
+   "crest_south_third_m": 510,
+   "crest_mean_x_m": 1335,
+   "summit_in_north": true,
+   "crest_in_west_half": true,
+   "ok": true,
+   "peaks": 5,
+   "saddles": 6
+  },
+  "New 42": {
+   "summit_y_m": 2910,
+   "summit_m": 984,
+   "crest_north_third_m": 848,
+   "crest_south_third_m": 532,
+   "crest_mean_x_m": 1504,
+   "summit_in_north": true,
+   "crest_in_west_half": true,
+   "ok": true,
+   "peaks": 5,
+   "saddles": 6
+  },
+  "New 101": {
+   "summit_y_m": 2750,
+   "summit_m": 936,
+   "crest_north_third_m": 747,
+   "crest_south_third_m": 627,
+   "crest_mean_x_m": 1115,
+   "summit_in_north": true,
+   "crest_in_west_half": true,
+   "ok": true,
+   "peaks": 3,
+   "saddles": 4
+  },
+  "New 202": {
+   "summit_y_m": 3230,
+   "summit_m": 889,
+   "crest_north_third_m": 804,
+   "crest_south_third_m": 562,
+   "crest_mean_x_m": 1627,
+   "summit_in_north": true,
+   "crest_in_west_half": true,
+   "ok": true,
+   "peaks": 8,
+   "saddles": 4
+  },
+  "New 303": {
+   "summit_y_m": 3310,
+   "summit_m": 908,
+   "crest_north_third_m": 820,
+   "crest_south_third_m": 605,
+   "crest_mean_x_m": 1495,
+   "summit_in_north": true,
+   "crest_in_west_half": true,
+   "ok": true,
+   "peaks": 4,
+   "saddles": 3
+  }
+ }
+}
diff --git a/.scratch/dip-valleys/out/dips_try3_plain.png b/.scratch/dip-valleys/out/dips_try3_plain.png
new file mode 100644
index 0000000..deb454d
--- /dev/null
+++ b/.scratch/dip-valleys/out/dips_try3_plain.png
@@ -0,0 +1,3 @@
+version https://git-lfs.github.com/spec/v1
+oid sha256:20e29c748e389166c2a0ed7dfa8fb51327ce12fc6c4816cdd8997b958a2b6de8
+size 857795
diff --git a/.scratch/dip-valleys/out/try1/measure.json b/.scratch/dip-valleys/out/try1/measure.json
new file mode 100644
index 0000000..b128291
--- /dev/null
+++ b/.scratch/dip-valleys/out/try1/measure.json
@@ -0,0 +1,95 @@
+{
+ "42": {
+  "heads_y": [
+   16.0,
+   594.0,
+   1148.0,
+   1680.0,
+   2496.0,
+   3250.0,
+   3700.0
+  ],
+  "deepest_cut_m": 53.9,
+  "pit_max_m_with": 0.0,
+  "pit_max_m_without": 0.0,
+  "pit_area_over_1m_ha_with": 0.0,
+  "pit_area_over_1m_ha_without": 0.0,
+  "pit_max_m_dips_on_plane": 0.0,
+  "valleys_600m_west_y": [
+   3690.0,
+   2870.0,
+   2290.0,
+   1110.0,
+   150.0
+  ],
+  "spacing_cv": 0.25
+ },
+ "101": {
+  "heads_y": [
+   -350.0,
+   301.0,
+   1165.0,
+   1896.0,
+   2515.0,
+   3028.0,
+   3724.0
+  ],
+  "deepest_cut_m": 41.8,
+  "pit_max_m_with": 0.0,
+  "pit_max_m_without": 0.0,
+  "pit_area_over_1m_ha_with": 0.0,
+  "pit_area_over_1m_ha_without": 0.0,
+  "pit_max_m_dips_on_plane": 0.0,
+  "valleys_600m_west_y": [
+   3590.0,
+   2590.0,
+   2250.0,
+   1410.0
+  ],
+  "spacing_cv": 0.39
+ },
+ "202": {
+  "heads_y": [
+   57.0,
+   649.0,
+   1462.0,
+   2299.0,
+   2876.0,
+   3409.0,
+   3737.0
+  ],
+  "deepest_cut_m": 45.4,
+  "pit_max_m_with": 0.0,
+  "pit_max_m_without": 0.0,
+  "pit_area_over_1m_ha_with": 0.0,
+  "pit_area_over_1m_ha_without": 0.0,
+  "pit_max_m_dips_on_plane": 0.0,
+  "valleys_600m_west_y": [
+   2850.0,
+   1590.0,
+   690.0
+  ],
+  "spacing_cv": null
+ },
+ "303": {
+  "heads_y": [
+   30.0,
+   746.0,
+   1580.0,
+   2739.0,
+   4006.0
+  ],
+  "deepest_cut_m": 56.8,
+  "pit_max_m_with": 0.0,
+  "pit_max_m_without": 0.0,
+  "pit_area_over_1m_ha_with": 0.0,
+  "pit_area_over_1m_ha_without": 0.0,
+  "pit_max_m_dips_on_plane": 0.0,
+  "valleys_600m_west_y": [
+   2970.0,
+   1490.0,
+   550.0
+  ],
+  "spacing_cv": null
+ }
+}
\ No newline at end of file
diff --git a/.scratch/dip-valleys/out/try1/read.json b/.scratch/dip-valleys/out/try1/read.json
new file mode 100644
index 0000000..6bfc05d
--- /dev/null
+++ b/.scratch/dip-valleys/out/try1/read.json
@@ -0,0 +1,238 @@
+{
+ "42": {
+  "count": 4,
+  "valleys": [
+   {
+    "y_head_m": 1150,
+    "length_m": 1400,
+    "splay_m_per_km": -39,
+    "depth_m": 28.7,
+    "width_m": 1460
+   },
+   {
+    "y_head_m": 1970,
+    "length_m": 1400,
+    "splay_m_per_km": 318,
+    "depth_m": 31.3,
+    "width_m": 660
+   },
+   {
+    "y_head_m": 2610,
+    "length_m": 1200,
+    "splay_m_per_km": 0,
+    "depth_m": 18.5,
+    "width_m": 560
+   },
+   {
+    "y_head_m": 3570,
+    "length_m": 800,
+    "splay_m_per_km": 270,
+    "depth_m": 12.1,
+    "width_m": 1040
+   }
+  ],
+  "spacing_m": [
+   820,
+   640,
+   960
+  ],
+  "length_m_p10_50_90": [
+   920.0,
+   1300.0,
+   1400.0
+  ],
+  "depth_m_p10_50_90": [
+   14.0,
+   23.6,
+   30.5
+  ],
+  "width_m_p10_50_90": [
+   590.0,
+   850.0,
+   1334.0
+  ],
+  "splay_m_per_km_p10_50_90": [
+   -27.0,
+   135.0,
+   304.0
+  ],
+  "spacing_cv": 0.16
+ },
+ "101": {
+  "count": 4,
+  "valleys": [
+   {
+    "y_head_m": 1210,
+    "length_m": 1000,
+    "splay_m_per_km": 250,
+    "depth_m": 26.0,
+    "width_m": 1160
+   },
+   {
+    "y_head_m": 1890,
+    "length_m": 1000,
+    "splay_m_per_km": 200,
+    "depth_m": 21.6,
+    "width_m": 1000
+   },
+   {
+    "y_head_m": 2050,
+    "length_m": 800,
+    "splay_m_per_km": 60,
+    "depth_m": 21.6,
+    "width_m": 1000
+   },
+   {
+    "y_head_m": 3670,
+    "length_m": 1200,
+    "splay_m_per_km": -91,
+    "depth_m": 25.4,
+    "width_m": 1120
+   }
+  ],
+  "spacing_m": [
+   680,
+   160,
+   1620
+  ],
+  "length_m_p10_50_90": [
+   860.0,
+   1000.0,
+   1140.0
+  ],
+  "depth_m_p10_50_90": [
+   21.6,
+   23.5,
+   25.8
+  ],
+  "width_m_p10_50_90": [
+   1000.0,
+   1060.0,
+   1148.0
+  ],
+  "splay_m_per_km_p10_50_90": [
+   -46.0,
+   130.0,
+   235.0
+  ],
+  "spacing_cv": 0.74
+ },
+ "202": {
+  "count": 5,
+  "valleys": [
+   {
+    "y_head_m": 410,
+    "length_m": 600,
+    "splay_m_per_km": 50,
+    "depth_m": 29.3,
+    "width_m": 1080
+   },
+   {
+    "y_head_m": 630,
+    "length_m": 1000,
+    "splay_m_per_km": 0,
+    "depth_m": 21.9,
+    "width_m": 1080
+   },
+   {
+    "y_head_m": 1410,
+    "length_m": 1400,
+    "splay_m_per_km": 296,
+    "depth_m": 32.4,
+    "width_m": 1020
+   },
+   {
+    "y_head_m": 2350,
+    "length_m": 800,
+    "splay_m_per_km": 250,
+    "depth_m": 23.5,
+    "width_m": 1160
+   },
+   {
+    "y_head_m": 2750,
+    "length_m": 1600,
+    "splay_m_per_km": -67,
+    "depth_m": 27.0,
+    "width_m": 1160
+   }
+  ],
+  "spacing_m": [
+   220,
+   780,
+   940,
+   400
+  ],
+  "length_m_p10_50_90": [
+   680.0,
+   1000.0,
+   1520.0
+  ],
+  "depth_m_p10_50_90": [
+   22.5,
+   27.0,
+   31.2
+  ],
+  "width_m_p10_50_90": [
+   1044.0,
+   1080.0,
+   1160.0
+  ],
+  "splay_m_per_km_p10_50_90": [
+   -40.0,
+   50.0,
+   278.0
+  ],
+  "spacing_cv": 0.49
+ },
+ "303": {
+  "count": 3,
+  "valleys": [
+   {
+    "y_head_m": 630,
+    "length_m": 1200,
+    "splay_m_per_km": -17,
+    "depth_m": 41.0,
+    "width_m": 1000
+   },
+   {
+    "y_head_m": 1530,
+    "length_m": 1400,
+    "splay_m_per_km": 143,
+    "depth_m": 42.5,
+    "width_m": 1240
+   },
+   {
+    "y_head_m": 2690,
+    "length_m": 600,
+    "splay_m_per_km": 250,
+    "depth_m": 16.0,
+    "width_m": 920
+   }
+  ],
+  "spacing_m": [
+   900,
+   1160
+  ],
+  "length_m_p10_50_90": [
+   720.0,
+   1200.0,
+   1360.0
+  ],
+  "depth_m_p10_50_90": [
+   21.0,
+   41.0,
+   42.2
+  ],
+  "width_m_p10_50_90": [
+   936.0,
+   1000.0,
+   1192.0
+  ],
+  "splay_m_per_km_p10_50_90": [
+   15.0,
+   143.0,
+   229.0
+  ],
+  "spacing_cv": 0.13
+ }
+}
\ No newline at end of file
diff --git a/.scratch/dip-valleys/out/try2/measure.json b/.scratch/dip-valleys/out/try2/measure.json
new file mode 100644
index 0000000..b128291
--- /dev/null
+++ b/.scratch/dip-valleys/out/try2/measure.json
@@ -0,0 +1,95 @@
+{
+ "42": {
+  "heads_y": [
+   16.0,
+   594.0,
+   1148.0,
+   1680.0,
+   2496.0,
+   3250.0,
+   3700.0
+  ],
+  "deepest_cut_m": 53.9,
+  "pit_max_m_with": 0.0,
+  "pit_max_m_without": 0.0,
+  "pit_area_over_1m_ha_with": 0.0,
+  "pit_area_over_1m_ha_without": 0.0,
+  "pit_max_m_dips_on_plane": 0.0,
+  "valleys_600m_west_y": [
+   3690.0,
+   2870.0,
+   2290.0,
+   1110.0,
+   150.0
+  ],
+  "spacing_cv": 0.25
+ },
+ "101": {
+  "heads_y": [
+   -350.0,
+   301.0,
+   1165.0,
+   1896.0,
+   2515.0,
+   3028.0,
+   3724.0
+  ],
+  "deepest_cut_m": 41.8,
+  "pit_max_m_with": 0.0,
+  "pit_max_m_without": 0.0,
+  "pit_area_over_1m_ha_with": 0.0,
+  "pit_area_over_1m_ha_without": 0.0,
+  "pit_max_m_dips_on_plane": 0.0,
+  "valleys_600m_west_y": [
+   3590.0,
+   2590.0,
+   2250.0,
+   1410.0
+  ],
+  "spacing_cv": 0.39
+ },
+ "202": {
+  "heads_y": [
+   57.0,
+   649.0,
+   1462.0,
+   2299.0,
+   2876.0,
+   3409.0,
+   3737.0
+  ],
+  "deepest_cut_m": 45.4,
+  "pit_max_m_with": 0.0,
+  "pit_max_m_without": 0.0,
+  "pit_area_over_1m_ha_with": 0.0,
+  "pit_area_over_1m_ha_without": 0.0,
+  "pit_max_m_dips_on_plane": 0.0,
+  "valleys_600m_west_y": [
+   2850.0,
+   1590.0,
+   690.0
+  ],
+  "spacing_cv": null
+ },
+ "303": {
+  "heads_y": [
+   30.0,
+   746.0,
+   1580.0,
+   2739.0,
+   4006.0
+  ],
+  "deepest_cut_m": 56.8,
+  "pit_max_m_with": 0.0,
+  "pit_max_m_without": 0.0,
+  "pit_area_over_1m_ha_with": 0.0,
+  "pit_area_over_1m_ha_without": 0.0,
+  "pit_max_m_dips_on_plane": 0.0,
+  "valleys_600m_west_y": [
+   2970.0,
+   1490.0,
+   550.0
+  ],
+  "spacing_cv": null
+ }
+}
\ No newline at end of file
diff --git a/.scratch/dip-valleys/out/try2/read.json b/.scratch/dip-valleys/out/try2/read.json
new file mode 100644
index 0000000..5f48a47
--- /dev/null
+++ b/.scratch/dip-valleys/out/try2/read.json
@@ -0,0 +1,222 @@
+{
+ "42": {
+  "count": 4,
+  "valleys": [
+   {
+    "y_head_m": 590,
+    "length_m": 400,
+    "splay_m_per_km": -200,
+    "depth_m": 14.5,
+    "width_m": 640
+   },
+   {
+    "y_head_m": 1150,
+    "length_m": 1400,
+    "splay_m_per_km": 168,
+    "depth_m": 33.9,
+    "width_m": 1100
+   },
+   {
+    "y_head_m": 2630,
+    "length_m": 1200,
+    "splay_m_per_km": 303,
+    "depth_m": 18.8,
+    "width_m": 500
+   },
+   {
+    "y_head_m": 3670,
+    "length_m": 600,
+    "splay_m_per_km": 50,
+    "depth_m": 14.8,
+    "width_m": 920
+   }
+  ],
+  "spacing_m": [
+   560,
+   1480,
+   1040
+  ],
+  "length_m_p10_50_90": [
+   460.0,
+   900.0,
+   1340.0
+  ],
+  "depth_m_p10_50_90": [
+   14.6,
+   16.8,
+   29.4
+  ],
+  "width_m_p10_50_90": [
+   542.0,
+   780.0,
+   1046.0
+  ],
+  "splay_m_per_km_p10_50_90": [
+   -125.0,
+   109.0,
+   262.0
+  ],
+  "spacing_cv": 0.37
+ },
+ "101": {
+  "count": 3,
+  "valleys": [
+   {
+    "y_head_m": 1190,
+    "length_m": 1000,
+    "splay_m_per_km": 520,
+    "depth_m": 31.3,
+    "width_m": 1160
+   },
+   {
+    "y_head_m": 2050,
+    "length_m": 1000,
+    "splay_m_per_km": 410,
+    "depth_m": 33.7,
+    "width_m": 1080
+   },
+   {
+    "y_head_m": 3650,
+    "length_m": 1200,
+    "splay_m_per_km": 83,
+    "depth_m": 30.4,
+    "width_m": 1060
+   }
+  ],
+  "spacing_m": [
+   860,
+   1600
+  ],
+  "length_m_p10_50_90": [
+   1000.0,
+   1000.0,
+   1160.0
+  ],
+  "depth_m_p10_50_90": [
+   30.6,
+   31.3,
+   33.2
+  ],
+  "width_m_p10_50_90": [
+   1064.0,
+   1080.0,
+   1144.0
+  ],
+  "splay_m_per_km_p10_50_90": [
+   148.0,
+   410.0,
+   498.0
+  ],
+  "spacing_cv": 0.3
+ },
+ "202": {
+  "count": 3,
+  "valleys": [
+   {
+    "y_head_m": 650,
+    "length_m": 1000,
+    "splay_m_per_km": 220,
+    "depth_m": 33.9,
+    "width_m": 1220
+   },
+   {
+    "y_head_m": 1450,
+    "length_m": 600,
+    "splay_m_per_km": 300,
+    "depth_m": 33.6,
+    "width_m": 1000
+   },
+   {
+    "y_head_m": 2750,
+    "length_m": 1400,
+    "splay_m_per_km": 154,
+    "depth_m": 39.2,
+    "width_m": 1040
+   }
+  ],
+  "spacing_m": [
+   800,
+   1300
+  ],
+  "length_m_p10_50_90": [
+   680.0,
+   1000.0,
+   1320.0
+  ],
+  "depth_m_p10_50_90": [
+   33.7,
+   33.9,
+   38.1
+  ],
+  "width_m_p10_50_90": [
+   1008.0,
+   1040.0,
+   1184.0
+  ],
+  "splay_m_per_km_p10_50_90": [
+   167.0,
+   220.0,
+   284.0
+  ],
+  "spacing_cv": 0.24
+ },
+ "303": {
+  "count": 4,
+  "valleys": [
+   {
+    "y_head_m": 730,
+    "length_m": 1200,
+    "splay_m_per_km": 129,
+    "depth_m": 50.6,
+    "width_m": 1040
+   },
+   {
+    "y_head_m": 1530,
+    "length_m": 800,
+    "splay_m_per_km": 0,
+    "depth_m": 51.0,
+    "width_m": 1200
+   },
+   {
+    "y_head_m": 2710,
+    "length_m": 800,
+    "splay_m_per_km": 800,
+    "depth_m": 20.2,
+    "width_m": 800
+   },
+   {
+    "y_head_m": 2870,
+    "length_m": 600,
+    "splay_m_per_km": 800,
+    "depth_m": 20.2,
+    "width_m": 800
+   }
+  ],
+  "spacing_m": [
+   800,
+   1180,
+   160
+  ],
+  "length_m_p10_50_90": [
+   660.0,
+   800.0,
+   1080.0
+  ],
+  "depth_m_p10_50_90": [
+   20.2,
+   35.4,
+   50.9
+  ],
+  "width_m_p10_50_90": [
+   800.0,
+   920.0,
+   1152.0
+  ],
+  "splay_m_per_km_p10_50_90": [
+   39.0,
+   464.0,
+   800.0
+  ],
+  "spacing_cv": 0.59
+ }
+}
\ No newline at end of file
diff --git a/.scratch/dip-valleys/out/try3/measure.json b/.scratch/dip-valleys/out/try3/measure.json
new file mode 100644
index 0000000..3e7b2b2
--- /dev/null
+++ b/.scratch/dip-valleys/out/try3/measure.json
@@ -0,0 +1,104 @@
+{
+ "42": {
+  "heads_y": [
+   16.0,
+   594.0,
+   1148.0,
+   1680.0,
+   2496.0,
+   3250.0,
+   3700.0
+  ],
+  "deepest_cut_m": 50.7,
+  "pit_max_m_with": 0.0,
+  "pit_max_m_without": 0.0,
+  "pit_area_over_1m_ha_with": 0.0,
+  "pit_area_over_1m_ha_without": 0.0,
+  "pit_max_m_dips_on_plane": 0.0,
+  "pit_max_m_dips_on_20m_per_km_plane": 15.52,
+  "pit_max_m_dips_on_flat": 35.8,
+  "heads_in_patch_spacing_cv": 0.21,
+  "valleys_600m_west_y": [
+   3690.0,
+   2290.0,
+   1110.0
+  ],
+  "spacing_cv": null
+ },
+ "101": {
+  "heads_y": [
+   -350.0,
+   301.0,
+   1165.0,
+   1896.0,
+   2515.0,
+   3028.0,
+   3724.0
+  ],
+  "deepest_cut_m": 36.7,
+  "pit_max_m_with": 0.0,
+  "pit_max_m_without": 0.0,
+  "pit_area_over_1m_ha_with": 0.0,
+  "pit_area_over_1m_ha_without": 0.0,
+  "pit_max_m_dips_on_plane": 0.0,
+  "pit_max_m_dips_on_20m_per_km_plane": 8.91,
+  "pit_max_m_dips_on_flat": 26.74,
+  "heads_in_patch_spacing_cv": 0.17,
+  "valleys_600m_west_y": [
+   3590.0,
+   2570.0,
+   2250.0,
+   1410.0
+  ],
+  "spacing_cv": 0.41
+ },
+ "202": {
+  "heads_y": [
+   57.0,
+   649.0,
+   1462.0,
+   2299.0,
+   2876.0,
+   3409.0,
+   3737.0
+  ],
+  "deepest_cut_m": 42.9,
+  "pit_max_m_with": 0.0,
+  "pit_max_m_without": 0.0,
+  "pit_area_over_1m_ha_with": 0.0,
+  "pit_area_over_1m_ha_without": 0.0,
+  "pit_max_m_dips_on_plane": 0.44,
+  "pit_max_m_dips_on_20m_per_km_plane": 12.77,
+  "pit_max_m_dips_on_flat": 33.75,
+  "heads_in_patch_spacing_cv": 0.28,
+  "valleys_600m_west_y": [
+   2850.0,
+   1590.0,
+   690.0
+  ],
+  "spacing_cv": null
+ },
+ "303": {
+  "heads_y": [
+   30.0,
+   746.0,
+   1580.0,
+   2739.0,
+   4006.0
+  ],
+  "deepest_cut_m": 53.6,
+  "pit_max_m_with": 0.0,
+  "pit_max_m_without": 0.0,
+  "pit_area_over_1m_ha_with": 0.0,
+  "pit_area_over_1m_ha_without": 0.0,
+  "pit_max_m_dips_on_plane": 0.0,
+  "pit_max_m_dips_on_20m_per_km_plane": 20.44,
+  "pit_max_m_dips_on_flat": 39.86,
+  "heads_in_patch_spacing_cv": 0.21,
+  "valleys_600m_west_y": [
+   1490.0,
+   550.0
+  ],
+  "spacing_cv": null
+ }
+}
\ No newline at end of file
diff --git a/.scratch/dip-valleys/out/try3/read.json b/.scratch/dip-valleys/out/try3/read.json
new file mode 100644
index 0000000..3922e39
--- /dev/null
+++ b/.scratch/dip-valleys/out/try3/read.json
@@ -0,0 +1,206 @@
+{
+ "42": {
+  "count": 3,
+  "valleys": [
+   {
+    "y_head_m": 1150,
+    "length_m": 1400,
+    "splay_m_per_km": 168,
+    "depth_m": 26.5,
+    "width_m": 1100
+   },
+   {
+    "y_head_m": 2630,
+    "length_m": 600,
+    "splay_m_per_km": 550,
+    "depth_m": 11.1,
+    "width_m": 500
+   },
+   {
+    "y_head_m": 3670,
+    "length_m": 600,
+    "splay_m_per_km": 100,
+    "depth_m": 10.8,
+    "width_m": 920
+   }
+  ],
+  "spacing_m": [
+   1480,
+   1040
+  ],
+  "length_m_p10_50_90": [
+   600.0,
+   600.0,
+   1240.0
+  ],
+  "depth_m_p10_50_90": [
+   10.9,
+   11.1,
+   23.4
+  ],
+  "width_m_p10_50_90": [
+   584.0,
+   920.0,
+   1064.0
+  ],
+  "splay_m_per_km_p10_50_90": [
+   114.0,
+   168.0,
+   474.0
+  ],
+  "spacing_cv": 0.17
+ },
+ "101": {
+  "count": 3,
+  "valleys": [
+   {
+    "y_head_m": 1190,
+    "length_m": 1000,
+    "splay_m_per_km": 530,
+    "depth_m": 24.7,
+    "width_m": 1080
+   },
+   {
+    "y_head_m": 2050,
+    "length_m": 800,
+    "splay_m_per_km": 420,
+    "depth_m": 23.1,
+    "width_m": 1080
+   },
+   {
+    "y_head_m": 3650,
+    "length_m": 800,
+    "splay_m_per_km": -90,
+    "depth_m": 23.2,
+    "width_m": 1060
+   }
+  ],
+  "spacing_m": [
+   860,
+   1600
+  ],
+  "length_m_p10_50_90": [
+   800.0,
+   800.0,
+   960.0
+  ],
+  "depth_m_p10_50_90": [
+   23.1,
+   23.2,
+   24.4
+  ],
+  "width_m_p10_50_90": [
+   1064.0,
+   1080.0,
+   1080.0
+  ],
+  "splay_m_per_km_p10_50_90": [
+   12.0,
+   420.0,
+   508.0
+  ],
+  "spacing_cv": 0.3
+ },
+ "202": {
+  "count": 3,
+  "valleys": [
+   {
+    "y_head_m": 650,
+    "length_m": 800,
+    "splay_m_per_km": 110,
+    "depth_m": 25.7,
+    "width_m": 1200
+   },
+   {
+    "y_head_m": 1450,
+    "length_m": 800,
+    "splay_m_per_km": 480,
+    "depth_m": 30.9,
+    "width_m": 1020
+   },
+   {
+    "y_head_m": 2750,
+    "length_m": 1000,
+    "splay_m_per_km": 410,
+    "depth_m": 35.0,
+    "width_m": 1040
+   }
+  ],
+  "spacing_m": [
+   800,
+   1300
+  ],
+  "length_m_p10_50_90": [
+   800.0,
+   800.0,
+   960.0
+  ],
+  "depth_m_p10_50_90": [
+   26.7,
+   30.9,
+   34.2
+  ],
+  "width_m_p10_50_90": [
+   1024.0,
+   1040.0,
+   1168.0
+  ],
+  "splay_m_per_km_p10_50_90": [
+   170.0,
+   410.0,
+   466.0
+  ],
+  "spacing_cv": 0.24
+ },
+ "303": {
+  "count": 3,
+  "valleys": [
+   {
+    "y_head_m": 730,
+    "length_m": 1200,
+    "splay_m_per_km": 129,
+    "depth_m": 45.1,
+    "width_m": 1040
+   },
+   {
+    "y_head_m": 1530,
+    "length_m": 800,
+    "splay_m_per_km": 10,
+    "depth_m": 43.2,
+    "width_m": 1200
+   },
+   {
+    "y_head_m": 2790,
+    "length_m": 400,
+    "splay_m_per_km": 0,
+    "depth_m": 58.6,
+    "width_m": 1160
+   }
+  ],
+  "spacing_m": [
+   800,
+   1260
+  ],
+  "length_m_p10_50_90": [
+   480.0,
+   800.0,
+   1120.0
+  ],
+  "depth_m_p10_50_90": [
+   43.6,
+   45.1,
+   55.9
+  ],
+  "width_m_p10_50_90": [
+   1064.0,
+   1160.0,
+   1192.0
+  ],
+  "splay_m_per_km_p10_50_90": [
+   2.0,
+   10.0,
+   105.0
+  ],
+  "spacing_cv": 0.22
+ }
+}
\ No newline at end of file
diff --git a/.scratch/dip-valleys/out/valleys.json b/.scratch/dip-valleys/out/valleys.json
new file mode 100644
index 0000000..6e0d4b2
--- /dev/null
+++ b/.scratch/dip-valleys/out/valleys.json
@@ -0,0 +1,126 @@
+{
+ "C3": {
+  "count": 5,
+  "valleys": [
+   {
+    "y_head_m": 790,
+    "length_m": 600,
+    "splay_m_per_km": 0,
+    "depth_m": 24.5,
+    "width_m": 1440
+   },
+   {
+    "y_head_m": 1670,
+    "length_m": 600,
+    "splay_m_per_km": 700,
+    "depth_m": 36.4,
+    "width_m": 1080
+   },
+   {
+    "y_head_m": 1830,
+    "length_m": 400,
+    "splay_m_per_km": 600,
+    "depth_m": 36.4,
+    "width_m": 1080
+   },
+   {
+    "y_head_m": 2170,
+    "length_m": 600,
+    "splay_m_per_km": 0,
+    "depth_m": 34.0,
+    "width_m": 1080
+   },
+   {
+    "y_head_m": 2890,
+    "length_m": 600,
+    "splay_m_per_km": 200,
+    "depth_m": 52.3,
+    "width_m": 860
+   }
+  ],
+  "spacing_m": [
+   880,
+   160,
+   340,
+   720
+  ],
+  "length_m_p10_50_90": [
+   480.0,
+   600.0,
+   600.0
+  ],
+  "depth_m_p10_50_90": [
+   28.3,
+   36.4,
+   45.9
+  ],
+  "width_m_p10_50_90": [
+   948.0,
+   1080.0,
+   1296.0
+  ],
+  "splay_m_per_km_p10_50_90": [
+   0.0,
+   200.0,
+   660.0
+  ]
+ },
+ "C5": {
+  "count": 4,
+  "valleys": [
+   {
+    "y_head_m": 810,
+    "length_m": 800,
+    "splay_m_per_km": -170,
+    "depth_m": 31.2,
+    "width_m": 920
+   },
+   {
+    "y_head_m": 1890,
+    "length_m": 800,
+    "splay_m_per_km": 200,
+    "depth_m": 103.4,
+    "width_m": 1020
+   },
+   {
+    "y_head_m": 3170,
+    "length_m": 1600,
+    "splay_m_per_km": -50,
+    "depth_m": 155.6,
+    "width_m": 1300
+   },
+   {
+    "y_head_m": 3410,
+    "length_m": 1400,
+    "splay_m_per_km": -218,
+    "depth_m": 155.6,
+    "width_m": 1300
+   }
+  ],
+  "spacing_m": [
+   1080,
+   1280,
+   240
+  ],
+  "length_m_p10_50_90": [
+   800.0,
+   1100.0,
+   1540.0
+  ],
+  "depth_m_p10_50_90": [
+   52.9,
+   129.5,
+   155.6
+  ],
+  "width_m_p10_50_90": [
+   950.0,
+   1160.0,
+   1300.0
+  ],
+  "splay_m_per_km_p10_50_90": [
+   -204.0,
+   -110.0,
+   125.0
+  ]
+ }
+}
\ No newline at end of file
diff --git a/.scratch/dip-valleys/read_built.py b/.scratch/dip-valleys/read_built.py
new file mode 100644
index 0000000..cd5aa88
--- /dev/null
+++ b/.scratch/dip-valleys/read_built.py
@@ -0,0 +1,22 @@
+"""The built valleys read exactly as C3's (measure.read on the 20 m block mean, 04's crest tracker).
+Run from Tools/: .venv/Scripts/python.exe ../.scratch/dip-valleys/read_built.py <tag> -> out/<tag>/read.json"""
+import json
+import sys
+from pathlib import Path
+
+import numpy as np
+
+sys.path.insert(0, str(Path(__file__).resolve().parent))
+sys.path.insert(0, str(Path.cwd()))
+from measure import read  # noqa: E402
+
+D = Path(__file__).resolve().parent / "out" / sys.argv[1]
+res = {}
+for s in (42, 101, 202, 303):
+    z = np.load(D / f"seed{s}.npz")["z"]
+    r = read(z.reshape(200, 2, 200, 2).mean(axis=(1, 3)))
+    sp = np.array(r["spacing_m"])
+    r["spacing_cv"] = round(float(sp.std() / sp.mean()), 2) if len(sp) > 1 else None
+    res[s] = r
+    print(s, {k: v for k, v in r.items() if k != "valleys"})
+(D / "read.json").write_text(json.dumps(res, indent=1))
diff --git a/.scratch/dip-valleys/review/brief-claim-1.md b/.scratch/dip-valleys/review/brief-claim-1.md
new file mode 100644
index 0000000..3f920a1
--- /dev/null
+++ b/.scratch/dip-valleys/review/brief-claim-1.md
@@ -0,0 +1,1292 @@
+# Review brief
+You are the reviewer. You can only send back. Try to disprove the claim. You have no builder notes by design.
+Reply with exactly one of: `send-back: <reasons, numbered>` or `no fault found`; then a section `What the author might rule the other way:` (one line each), then `Next prompt:` in five parts (what is wanted, where it was seen, what done looks like, what not to touch, how to prove it).
+
+## Claim (the builder's one line)
+Dip valleys try 1 (4d6d7a6): one soft hollow per crest saddle (dips.py, stream dip.place), depth 25-50 m, sigma 100-160 m widening west, length 1-2.5 km, splay -0.3..0.5, one snake. try1/measure.json: no closed pits over 1 m on any Seed; spacing CV 600 m west 0.22/0.29/0.45/none (42/101/202/303; 303 has 3 valleys). Locality, imports, lint pass.
+
+## Criteria (as agreed at the go-ahead, verbatim)
+# Layer 3, item 1: the dip-slope valleys
+
+1. **Your words:** "2" (move on to layer 3); "I want to keep moving the code forward". The objective: "Dip-slope valleys that are irregularly spaced, splayed and of varied length, heading below the crest's peaks (crest-peaks ruling)". C3 reading 9, wrong on the old Seed 42: "narrow grooves at an even spacing; C3's are broad, uneven hollows".
+2. **Method:** the usual way is a set of placed valley shapes, each cut along its own path (explainer `Resources/Docs/Explainers/m03-terrain-approaches.md`). That's what this is, and what `COMPOSITION.md` already gives layer 3. Each valley is one soft hollow, broad and with a rounded cross-section. Its head sits at a saddle of the crest line. It runs west, about square to the crest, with its own drawn turn off square (splay), one slow snake, a length and a depth, and fades out westward. Heads closer than 250 m are thinned out (04's check c: C3's gaps are 220-1520 m, uneven, never rhythmic). New file `Tools/pgen/dips.py`, stream `dip.place`. It reads the crest line for positions only and never reads a height.
+3. **Hypothesis:** soft, single, placed hollows at the saddles give C3's broad, uneven dip-slope valleys without grooves or a rhythm. Shown wrong if the sheet shows grooves, an even comb, or closed pits.
+4. **Tries:** at most 3. New checks: (1) the sheet; (2) a pit check: no closed hollow deeper than 1 m; (3) the spacing of the cut valleys 600 m west of the crest, measured with 04's check c (CV above 0.25, like C3's 0.28-0.51).
+5. **Who judges:** you, on the whole-Patch sheet. Try this: open `.scratch/dip-valleys/out/dips_plain.png` and look west of the crest. Are there broad, uneven hollows like C3's, with no grooves?
+6. **level:** Engineer (works on branch crest-line, commits by path, no push).
+7. **Out of scope:** the crest, the valley line, the sweep (the steep south-edge apron stays logged); the knob ridge and spur tips (later layer 3 items); texture and finish; Unreal. Depth is drawn per valley, not scaled from crest height: the composition rule lets a placed shape read lines for position only. "The deepest valleys sit below the highest crest" is listed, not built.
+8. **Looks open?** No. C3 reading 9 sets the look.
+9. **Reviews:** one `claim-review` with the taste screen before you see the sheet. It checks the depth and width fitted to C3 against the DEM, because that is the one new reading.
+10. **Code build:** one builder (this session). It owns `Tools/pgen/dips.py`, `streams.py`, `__init__.py`, `test_items.py`, `COMPOSITION.md` and `.scratch/dip-valleys/`. Ponytail: on. Locality test: `dip.place` moves only the dips term.
+
+**m03 lessons:** 6 and 40 (soft, single, Seed-placed shapes passed; periodic shapes failed): followed. 19 (analytic V cuts gave ribs and grooves): this differs with a broad, rounded cross-section, one per saddle, not a field. 21 (gully fade made closed basins): the pit check covers it.
+**Criteria and checks:** broad and uneven: the sheet (author). Not rhythmic: spacing CV (check 3). No pits: the pit check. Heads at saddles: no check (by construction).
+
+## The author's words (typed text only; pasted text is the session's)
+# Yardstick: the author's prompts, typed text only
+
+Project D:\Unreal\Projects\PGenAusLandscape; window 2026-12-11 to now; 100 prompts. Pasted text is marked and not quoted here; a quote found only in pasted text is the session's words, not the author's.
+
+## q-a3e22e | 2026-12-11T00:07:45Z | session 7afa2bf3 | typed
+To the previous I e
+
+## q-8bb5f1 | 2026-12-11T00:08:52Z | session 7afa2bf3 | typed
+I'm still not sure about b as I want the agent to be able to check against my taste before presenting to catch anything obvious
+
+## q-35cdd4 | 2026-12-11T00:10:56Z | session 7afa2bf3 | typed
+If it's not named in the line, does it still get used? Rules are also often not read so how do we make sure the skill is used?
+
+## q-d3598f | 2026-12-11T00:16:52Z | session 7afa2bf3 | typed
+Yes
+
+## q-255a8a | 2026-12-11T00:19:56Z | session 83016170 | typed
+Are the generator tickets unblocked now?
+
+## q-b38cba | 2026-12-11T00:21:59Z | session 83016170 | typed
+Is anything still working on 21?
+
+## q-e8a7f0 | 2026-12-11T00:22:06Z | session 7afa2bf3 | typed
+Yes
+
+## q-cea714 | 2026-12-11T00:22:59Z | session 83016170 | typed
+We should finish 21 then.
+
+## q-3c3a93 | 2026-12-11T00:24:59Z | session 83016170 | typed
+I can't really judge whether the heightfields look correct taste wise. I can only point out perceived discrepancies
+
+## q-e52d05 | 2026-12-11T00:25:39Z | session 83016170 | typed
+Which I have done in the past and the changes have reflected that and got us closer to target
+
+## q-6ddcd1 | 2026-12-11T00:26:52Z | session 83016170 | typed
+Well this is why I've tried in the past to build a table of forms from C3 and its neighbours to compare against. But that method has not always worked
+
+## q-df1486 | 2026-12-11T00:27:46Z | session 7afa2bf3 | typed
+I need short actionable decision requests
+
+## q-886182 | 2026-12-11T00:28:13Z | session 83016170 | typed
+Yes
+
+## q-21bc26 | 2026-12-11T00:28:46Z | session 7afa2bf3 | typed
+Yes
+
+## q-2fe0ac | 2026-12-11T00:30:02Z | session 7afa2bf3 | typed
+! node "C:/Users/minion/.claude/bin/rule-apply.cjs" reject 4
+! node "C:/Users/minion/.claude/bin/rule-apply.cjs" 6
+
+## q-6abcf1 | 2026-12-11T00:30:45Z | session 7afa2bf3 | typed
+! node "C:/Users/minion/.claude/bin/rule-apply.cjs" reject 4
+
+## q-a22392 | 2026-12-11T00:31:12Z | session 7afa2bf3 | typed
+I'm on my phone
+
+## q-3e8cec | 2026-12-11T00:31:29Z | session 7afa2bf3 | typed
+Run 4 and 6
+
+## q-34e496 | 2026-12-11T00:33:42Z | session 83016170 | typed
+Send it
+
+## q-98c6cb | 2026-12-11T00:34:51Z | session 83016170 | typed
+Is this session complete?
+
+## q-89907c | 2026-12-11T00:35:08Z | session 7afa2bf3 | typed
+Short actionable decisions
+
+## q-999d63 | 2026-12-11T00:35:48Z | session 7afa2bf3 | typed
+1 drop 2 yes
+
+## q-fce815 | 2026-12-11T00:36:32Z | session 83016170 | typed
+Prepare a prompt for the generator compare if it's unblocked. Allow it to run autonomously
+
+## q-f05795 | 2026-12-11T00:37:59Z | session 7afa2bf3 | typed
+I'm not a fan so far of the checks run. It's verbose and often reveals little of use. I have to sift through it to find what is important hence the request for short actionable decisoons
+
+## q-949306 | 2026-12-11T00:39:09Z | session 7afa2bf3 | typed
+Keep
+
+## q-5cb595 | 2026-12-11T00:39:45Z | session 7afa2bf3 | typed
+Run 7
+
+## q-c05cb8 | 2026-12-11T00:51:02Z | session 83016170 | typed
+That's fine. Kick off a new session with the prompt
+
+## q-e494b1 | 2026-12-11T00:51:28Z | session 97b8c91b | typed
+Read C:\Users\minion\AppData\Local\Temp\claude\s\470142819179\scratchpad\cmp-prompt.txt and follow it as your starting brief.
+
+## q-24d409 | 2026-12-11T01:01:25Z | session d2f8b541 | typed
+Stop
+
+## q-d24252 | 2026-12-11T02:06:01Z | session 97b8c91b | typed
+I can't load the images in the provided sheet.
+
+This is a private case study so the stop is too strict.
+
+I need distinct actionable items to rule on
+
+## q-30a0f8 | 2026-12-11T02:12:09Z | session 97b8c91b | typed
+1 recheck
+2 why? We are trying to work out if the engine should change
+3 amend
+4 fix
+5 fix
+
+## q-7470e2 | 2026-12-11T02:33:21Z | session 97b8c91b | typed
+I'm on my phone so I can't run that
+
+## q-ff43ce | 2026-12-11T02:33:46Z | session 97b8c91b | typed
+You have permission to run it
+
+## q-ad7283 | 2026-12-11T03:01:05Z | session 97b8c91b | typed
+At this point we need to go back to our objectives and asses which choices best get us there
+
+## q-c33df7 | 2026-12-11T03:02:47Z | session 97b8c91b | typed
+That mentioned snippet from our objective is abstract. 
+
+What is the core objective of the height field?
+
+## q-d63594 | 2026-12-11T03:04:21Z | session 97b8c91b | typed
+5 doesn't have to be an S shaped creek, just can't be a linear creek.
+
+Organic drifts from the laws are acceptable as long as their organic drift is founded in acceptable geological rulea
+
+## q-0bebd9 | 2026-12-11T03:05:54Z | session 97b8c91b | typed
+B it's the one thing we can check and evaluate- but it can be extended to the neighbours
+
+## q-accd3c | 2026-12-11T03:06:35Z | session 97b8c91b | typed
+Actually c. This gives us two vectors as a compromise
+
+## q-a9e672 | 2026-12-11T03:08:41Z | session 97b8c91b | typed
+As is
+
+## q-591b86 | 2026-12-11T03:09:43Z | session 47b826b8 | typed
+Read C:\Users\minion\AppData\Local\Temp\claude\s\396538907671\scratchpad\taste-prompt.txt and follow it as your starting brief.
+
+## q-7001c9 | 2026-12-11T03:10:26Z | session 97b8c91b | typed
+Crest
+
+## q-b2c5d6 | 2026-12-11T03:10:48Z | session 105a46bb | typed
+Read C:\Users\minion\AppData\Local\Temp\claude\s\396538907671\scratchpad\crest-prompt.txt and follow it as your starting brief.
+
+## q-562e21 | 2026-12-11T03:10:48Z | session 97b8c91b | typed
+Go
+
+## q-8b09ed | 2026-12-11T03:10:48Z | session 97b8c91b | typed
+Crest go
+
+## q-01c22e | 2026-12-11T03:50:28Z | session 97b8c91b | typed
+Anything left for this session?
+
+## q-26cb22 | 2026-12-11T03:52:53Z | session 105a46bb | typed
+Can the seam be smoothed out with a bit of blur? Especially if this form underpins the structure? Further erosion, gully, saddle forms and general terrain noise would hide this?
+
+## q-230af0 | 2026-12-11T03:55:19Z | session 105a46bb | typed
+Highlight the seam. We might be looking at different thinfs
+
+## q-7be45d | 2026-12-11T03:56:23Z | session 105a46bb | typed
+Fix it at the source in a sub agent and report back
+
+## q-febde5 | 2026-12-11T03:56:24Z | session 105a46bb | typed
+Oh I see the vertical seam at the bottom of the crest
+
+## q-1a05dc | 2026-12-11T04:42:10Z | session 105a46bb | typed
+So much information to parse 
+
+Give me the shortest amount of information to make a decision on
+
+## q-647446 | 2026-12-11T04:42:30Z | session 105a46bb | typed
+Accept
+
+## q-50b7cf | 2026-12-11T04:50:38Z | session 105a46bb | typed
+Yes
+
+## q-20b240 | 2026-12-11T05:54:53Z | session 105a46bb | typed
+Keep
+
+## q-f57871 | 2026-12-11T06:04:24Z | session 105a46bb | typed
+What's next for the generator or anything else?
+
+## q-60187f | 2026-12-11T06:07:22Z | session 105a46bb | typed
+Open the taste screen gate in another session.
+
+Close the comparison card here and move the code out
+
+Second layer sounds like the process of rebuilding the generator, which should be a new effort in of itself, graded against the old one - doesn't a seperate card hold this already?
+
+## q-dbaf72 | 2026-12-11T06:07:44Z | session 2fe63f23 | typed
+Read C:\Users\minion\AppData\Local\Temp\claude\s\412550158460\scratchpad\gate-prompt.txt and follow it as your starting brief.
+
+## q-83925b | 2026-12-11T06:10:55Z | session 105a46bb | typed
+Yes
+
+## q-a1d837 | 2026-12-11T06:14:51Z | session 105a46bb | typed
+Env
+
+## q-378f8f | 2026-12-11T06:17:22Z | session 105a46bb | typed
+Yes
+
+## q-2bef73 | 2026-12-11T06:21:08Z | session 105a46bb | typed
+So no card already exists?
+
+## q-d7d1ca | 2026-12-11T06:21:53Z | session 105a46bb | typed
+I'll start fresh in a new session
+
+## q-c9912f | 2026-12-11T06:27:56Z | session 79739f44 | typed
+We have rebuilt the harness and we have evaluated the generator including A/B testing, reverse engineering and establishing a new crest method and acceptable drifts/rules
+
+We now need to decide what to do with the existing engine - whether to discard and rebuild or modify
+
+And we need to decide what done looks like to finish m03
+
+We also need to close any other open gaps that hinder this process, including a tracking card
+
+## q-af225c | 2026-12-11T06:30:38Z | session 79739f44 | typed
+While the history in m03 may be insightful. I think it should be closed as a fail with the unreal import cut to another card.
+
+This is a new effort and should be tracked as much
+
+## q-26858d | 2026-12-11T06:32:58Z | session 79739f44 | typed
+A
+
+## q-c1da7c | 2026-12-11T06:33:26Z | session 79739f44 | typed
+A
+
+## q-0a9340 | 2026-12-11T06:33:54Z | session 79739f44 | typed
+C
+
+## q-2b6037 | 2026-12-11T06:34:18Z | session 79739f44 | typed
+A
+
+## q-225b16 | 2026-12-11T06:35:23Z | session 79739f44 | typed
+C
+
+## q-21e19f | 2026-12-11T06:37:57Z | session 79739f44 | typed
+Y
+
+## q-7c7d76 | 2026-12-11T06:52:15Z | session 79739f44 | typed
+Y
+
+## q-11a28d | 2026-12-11T06:57:03Z | session 79739f44 | typed
+Y
+
+## q-ac8fb2 | 2026-12-11T07:31:27Z | session 2fe63f23 | typed
+Y
+
+## q-a1bc91 | 2026-12-11T07:33:19Z | session 79739f44 | typed
+Recommendation?
+
+## q-452cce | 2026-12-11T07:33:29Z | session 79739f44 | typed
+A
+
+## q-c2fbbc | 2026-12-11T07:34:02Z | session 97b8c91b | typed
+Tidy if still relevant or else close
+
+## q-773500 | 2026-12-11T08:17:35Z | session 2fe63f23 | typed
+Visible only
+
+## q-8645d1 | 2026-12-11T08:21:18Z | session 2fe63f23 | typed
+A
+
+## q-e44975 | 2026-12-11T08:21:54Z | session 2fe63f23 | typed
+Y
+
+## q-116caf | 2026-12-11T08:29:26Z | session 2fe63f23 | typed
+Well if they can get through what makes it work as we would intend? You always give me 3 choices but never explain to me which one would work and expect me to guess
+
+## q-8e5d6a | 2026-12-11T08:31:57Z | session 2fe63f23 | typed
+Why would I want to visibly review a code change though? That's the incremental efforts we want to avoid
+
+## q-01a80b | 2026-12-11T08:32:20Z | session 2fe63f23 | typed
+Do it
+
+## q-355eb6 | 2026-12-11T08:34:56Z | session 2fe63f23 | typed
+And we still have not actually built anything for the generator after all this deliberation?
+
+## q-4d425b | 2026-12-11T08:36:41Z | session 2fe63f23 | typed
+Start it
+
+## q-80b87c | 2026-12-11T08:36:53Z | session d8e7b40a | typed
+Read C:\Users\minion\AppData\Local\Temp\claude\s\156255539155\scratchpad\rebuild-prompt.txt and follow it as your starting brief.
+
+## q-06c884 | 2026-12-11T08:37:30Z | session 2fe63f23 | typed
+Yes to both
+
+## q-553977 | 2026-12-11T08:40:58Z | session d8e7b40a | typed
+Am I to guess?
+
+## q-0d1455 | 2026-12-11T08:43:31Z | session d8e7b40a | typed
+Y
+
+## q-3299ec | 2026-12-11T08:51:27Z | session d8e7b40a | typed
+It's so hard to tell without the rest of the process in place but I think I agree on these points
+
+## q-e5803a | 2026-12-11T08:55:15Z | session d8e7b40a | typed
+303 appears to lack as many peaks in general. No matter. 
+
+I want to keep moving rhe code forward
+
+## q-988f9f | 2026-12-11T08:57:49Z | session d8e7b40a | typed
+Y
+
+## q-3785b9 | 2026-12-11T09:07:07Z | session d8e7b40a | typed
+Which one matches the geology?
+
+## q-65b7b5 | 2026-12-11T09:10:32Z | session d8e7b40a | typed
+Ok if B was right all along why was I asked?
+
+## q-fcb561 | 2026-12-11T09:11:10Z | session 2fe63f23 | typed
+Anything else?
+
+## q-27852d | 2026-12-11T09:11:42Z | session 2fe63f23 | typed
+Movw and close this session
+
+## q-81bb1e | 2026-12-11T09:11:56Z | session 79739f44 | typed
+Yes
+
+## q-4b0276 | 2026-12-11T09:12:25Z | session d8e7b40a | typed
+B and note the mistakes for review at close of session
+
+## q-60b68d | 2026-12-11T09:18:53Z | session d8e7b40a | typed
+Y
+
+## q-c6e22f | 2026-12-11T09:40:55Z | session d8e7b40a | typed
+Why do we need a new plan? Where is my short actionable decisions ?
+
+## q-3b7e7d | 2026-12-11T09:41:14Z | session d8e7b40a | typed
+2
+
+## q-d645e1 | 2026-12-11T09:43:59Z | session d8e7b40a | typed
+Y
+
+## Change since dd39602 (HEAD 4d6d7a6)
+```
+.scratch/dip-valleys/measure.py                    |  83 ++++++++++++++
+ .scratch/dip-valleys/out/dips_try1_contours.png    |   3 +
+ .scratch/dip-valleys/out/dips_try1_highlight.png   |   3 +
+ .../dip-valleys/out/dips_try1_orientation.json     | 126 +++++++++++++++++++++
+ .scratch/dip-valleys/out/dips_try1_plain.png       |   3 +
+ .scratch/dip-valleys/out/try1/measure.json         |  93 +++++++++++++++
+ .scratch/dip-valleys/out/valleys.json              | 126 +++++++++++++++++++++
+ .scratch/dip-valleys/run.py                        |  75 ++++++++++++
+ Tools/pgen/COMPOSITION.md                          |   2 +
+ Tools/pgen/__init__.py                             |  11 +-
+ Tools/pgen/dips.py                                 |  58 ++++++++++
+ Tools/pgen/streams.py                              |   1 +
+ Tools/pgen/test_items.py                           |  41 ++++---
+ 13 files changed, 604 insertions(+), 21 deletions(-)
+```
+New untracked files:
+.claude/go-ahead/2026-12-10-rule-reject.md
+.claude/go-ahead/2026-12-11-pgen-env.md
+.scratch/apron-fit/out/rows.json
+.scratch/apron-fit/review/brief-claim-3.md
+.scratch/apron-fit/review/words.md
+.scratch/apron-fit/review/words.md.json
+.scratch/clean-harness/assets/08-brief-check.md
+.scratch/clean-harness/assets/recommendations.md
+.scratch/clean-harness/issues/17-reddit-and-talk-ideas.md
+.scratch/compare-sheet/review/words.md
+.scratch/compare-sheet/review/words.md.json
+.scratch/composition-rule/words.md
+.scratch/composition-rule/words.md.json
+.scratch/crest-line/out/try4_saved/seed101.json
+.scratch/crest-line/out/try4_saved/seed101.npz
+.scratch/crest-line/out/try4_saved/seed202.json
+.scratch/crest-line/out/try4_saved/seed202.npz
+.scratch/crest-line/out/try4_saved/seed303.json
+.scratch/crest-line/out/try4_saved/seed303.npz
+.scratch/crest-line/out/try4_saved/seed42.json
+.scratch/crest-line/out/try4_saved/seed42.npz
+.scratch/crest-split/out/split/seed101.json
+.scratch/crest-split/out/split/seed101.npz
+.scratch/crest-split/out/split/seed202.json
+.scratch/crest-split/out/split/seed202.npz
+.scratch/crest-split/out/split/seed303.json
+.scratch/crest-split/out/split/seed303.npz
+.scratch/crest-split/out/split/seed42.json
+.scratch/crest-split/out/split/seed42.npz
+.scratch/crest-split/out/try4/seed101.npz
+.scratch/crest-split/out/try4/seed202.npz
+.scratch/crest-split/out/try4/seed303.npz
+.scratch/crest-split/out/try4/seed42.npz
+.scratch/crest-split/out/zoom303.png
+.scratch/crest-split/review/words.md
+.scratch/crest-split/review/words.md.json
+.scratch/dip-valleys/out/try1/seed101.json
+.scratch/dip-valleys/out/try1/seed101.npz
+.scratch/dip-valleys/out/try1/seed202.json
+.scratch/dip-valleys/out/try1/seed202.npz
+.scratch/dip-valleys/out/try1/seed303.json
+.scratch/dip-valleys/out/try1/seed303.npz
+.scratch/dip-valleys/out/try1/seed42.json
+.scratch/dip-valleys/out/try1/seed42.npz
+.scratch/dip-valleys/review/words.md
+.scratch/dip-valleys/review/words.md.json
+.scratch/valley-line/out/apron1/seed101.json
+.scratch/valley-line/out/apron1/seed101.npz
+.scratch/valley-line/out/apron1/seed202.json
+.scratch/valley-line/out/apron1/seed202.npz
+.scratch/valley-line/out/apron1/seed303.json
+.scratch/valley-line/out/apron1/seed303.npz
+.scratch/valley-line/out/apron1/seed42.json
+.scratch/valley-line/out/apron1/seed42.npz
+.scratch/valley-line/out/apron2/seed101.json
+.scratch/valley-line/out/apron2/seed101.npz
+.scratch/valley-line/out/apron2/seed202.json
+.scratch/valley-line/out/apron2/seed202.npz
+.scratch/valley-line/out/apron2/seed303.json
+.scratch/valley-line/out/apron2/seed303.npz
+.scratch/valley-line/out/apron2/seed42.json
+.scratch/valley-line/out/apron2/seed42.npz
+.scratch/valley-line/out/apron3/seed101.json
+.scratch/valley-line/out/apron3/seed101.npz
+.scratch/valley-line/out/apron3/seed202.json
+.scratch/valley-line/out/apron3/seed202.npz
+.scratch/valley-line/out/apron3/seed303.json
+.scratch/valley-line/out/apron3/seed303.npz
+.scratch/valley-line/out/apron3/seed42.json
+.scratch/valley-line/out/apron3/seed42.npz
+.scratch/valley-line/out/try1/seed101.json
+.scratch/valley-line/out/try1/seed101.npz
+.scratch/valley-line/out/try1/seed202.json
+.scratch/valley-line/out/try1/seed202.npz
+.scratch/valley-line/out/try1/seed303.json
+.scratch/valley-line/out/try1/seed303.npz
+.scratch/valley-line/out/try1/seed42.json
+.scratch/valley-line/out/try1/seed42.npz
+.scratch/valley-line/out/try2/seed101.json
+.scratch/valley-line/out/try2/seed101.npz
+.scratch/valley-line/out/try2/seed202.json
+.scratch/valley-line/out/try2/seed202.npz
+.scratch/valley-line/out/try2/seed303.json
+.scratch/valley-line/out/try2/seed303.npz
+.scratch/valley-line/out/try2/seed42.json
+.scratch/valley-line/out/try2/seed42.npz
+.scratch/valley-line/out/try3/seed101.json
+.scratch/valley-line/out/try3/seed101.npz
+.scratch/valley-line/out/try3/seed202.json
+.scratch/valley-line/out/try3/seed202.npz
+.scratch/valley-line/out/try3/seed303.json
+.scratch/valley-line/out/try3/seed303.npz
+.scratch/valley-line/out/try3/seed42.json
+.scratch/valley-line/out/try3/seed42.npz
+.scratch/valley-line/review/words.md
+.scratch/valley-line/review/words.md.json
+Resources/Docs/Explainers/clean-harness-08-at-a-glance.md
+Resources/Docs/Handoff/process-review-2026-12-08-ai-gamedev-reddit.md
+Resources/Docs/Handoff/process-review-2026-12-08-spec-driven-development.md
+Resources/Docs/Handoff/process-review-2026-12-10-claude-md-rules.md
+Resources/Docs/Handoff/skill-adoption-2026-12-08.md
+Resources/Docs/Handoff/skill-adoption-2026-12-08/terrain-measures-draft-SKILL.md
+Resources/Docs/Handoff/skill-adoption-2026-12-08/test-design-and-verdicts.md
+Resources/Docs/Handoff/skill-adoption-2026-12-08/test-run-measure.py
+Resources/Docs/Handoff/skill-adoption-2026-12-08/test-run-result.md
+Resources/Docs/Visuals/clean-harness-06-checks.svg
+Resources/Docs/Visuals/clean-harness-08-loop.svg
+Resources/Docs/Visuals/clean-harness-08-where.svg
+
+```diff
+diff --git a/.scratch/dip-valleys/measure.py b/.scratch/dip-valleys/measure.py
+new file mode 100644
+index 0000000..661ab66
+--- /dev/null
++++ b/.scratch/dip-valleys/measure.py
+@@ -0,0 +1,83 @@
++"""Dip-slope valleys on C3 (and C5), read-only. 20 m panels from Tools/compare (north up).
++Method (04's check c, extended): along lines parallel to the crest at 200, 400, ... 1400 m west of
++it, the profile along y (blur sigma 40 m, minus a 1 km running mean); valleys = minima that are the
++lowest point within +-150 m and at least 10 m below the lower flanking maximum. Minima are linked
++across offsets when within 160 m in y, giving each valley's length (west from the crest), its
++splay (change of y per km west, i.e. its bearing off due west), its depth and width at 600 m.
++Run from Tools/: .venv/Scripts/python.exe ../.scratch/dip-valleys/measure.py  -> out/valleys.json"""
++import json
++import sys
++from pathlib import Path
++
++import numpy as np
++
++sys.path.insert(0, str(Path.cwd()))
++from compare.sheet import blur, crest_line, load_real  # noqa: E402
++
++OUT = Path(__file__).resolve().parent / "out"
++C = 20.0
++OFFS = list(range(200, 1601, 200))
++
++
++def minima(prof):
++    found = []
++    for i in range(8, len(prof) - 8):
++        w = prof[max(0, i - 8): i + 9]
++        if prof[i] != w.min():
++            continue
++        left, right = prof[:i], prof[i + 1:]
++        lo = max(0, i - 40)
++        lm, rm = prof[lo:i].max() if i > lo else prof[i], prof[i + 1:i + 41].max() if i + 1 < len(prof) else prof[i]
++        depth = min(lm, rm) - prof[i]
++        if depth >= 10:
++            li = lo + int(np.argmax(prof[lo:i])); ri = i + 1 + int(np.argmax(prof[i + 1:i + 41]))
++            found.append((i, depth, (ri - li) * C))
++    return found
++
++
++res = {}
++for name, z in load_real().items():
++    zb = blur(z, 2.0)
++    cf = crest_line(z)  # crest column per row
++    rows = np.arange(z.shape[0])
++    per = {}
++    for off in OFFS:
++        cols = np.clip(np.round(cf - off / C).astype(int), 0, z.shape[1] - 1)
++        ok = (cf - off / C) >= 0
++        prof = zb[rows, cols]
++        k = 50
++        trend = np.convolve(np.pad(prof, k, mode="edge"), np.ones(2 * k + 1) / (2 * k + 1), mode="valid")
++        p = prof - trend
++        per[off] = [(r, d, w) for r, d, w in minima(p) if ok[r]]
++    # link across offsets starting from 200 m
++    valleys = []
++    for r0, d0, w0 in per[OFFS[0]] + per[OFFS[1]]:
++        if any(abs(v["rows"][0] - r0) < 8 for v in valleys):
++            continue
++        track = [(OFFS[0] if (r0, d0, w0) in per[OFFS[0]] else OFFS[1], r0, d0, w0)]
++        for off in OFFS[OFFS.index(track[0][0]) + 1:]:
++            cand = [m for m in per[off] if abs(m[0] - track[-1][1]) * C <= 160]
++            if not cand:
++                break
++            m = min(cand, key=lambda m: abs(m[0] - track[-1][1]))
++            track.append((off, *m))
++        if len(track) < 2:
++            continue
++        offs = np.array([t[0] for t in track]); ys = (z.shape[0] - np.array([t[1] for t in track]) - 0.5) * C
++        splay = np.polyfit(offs, ys, 1)[0] * 1000 if len(track) > 2 else float((ys[-1] - ys[0]) / (offs[-1] - offs[0]) * 1000)
++        at600 = [t for t in track if t[0] == 600]
++        valleys.append({"y_head_m": round(float(ys[0])), "rows": [int(t[1]) for t in track],
++                        "length_m": int(offs[-1] - track[0][0] + 200), "splay_m_per_km": round(float(splay)),
++                        "depth_m": round(float(at600[0][2] if at600 else track[0][2]), 1),
++                        "width_m": round(float(at600[0][3] if at600 else track[0][3]))})
++    valleys.sort(key=lambda v: v["y_head_m"])
++    ys = np.array([v["y_head_m"] for v in valleys])
++    res[name] = {"count": len(valleys), "valleys": [{k: v for k, v in x.items() if k != "rows"} for x in valleys],
++                 "spacing_m": np.diff(ys).round().tolist(),
++                 "length_m_p10_50_90": np.percentile([v["length_m"] for v in valleys], [10, 50, 90]).round().tolist(),
++                 "depth_m_p10_50_90": np.percentile([v["depth_m"] for v in valleys], [10, 50, 90]).round(1).tolist(),
++                 "width_m_p10_50_90": np.percentile([v["width_m"] for v in valleys], [10, 50, 90]).round().tolist(),
++                 "splay_m_per_km_p10_50_90": np.percentile([v["splay_m_per_km"] for v in valleys], [10, 50, 90]).round().tolist()}
++(OUT / "valleys.json").write_text(json.dumps(res, indent=1))
++for n, r in res.items():
++    print(n, {k: v for k, v in r.items() if k != "valleys"})
+diff --git a/.scratch/dip-valleys/out/dips_try1_contours.png b/.scratch/dip-valleys/out/dips_try1_contours.png
+new file mode 100644
+index 0000000..28ffbae
+--- /dev/null
++++ b/.scratch/dip-valleys/out/dips_try1_contours.png
+@@ -0,0 +1,3 @@
++version https://git-lfs.github.com/spec/v1
++oid sha256:cc8484f3148a338adf4cb03c736fbd29022bcabf9f0b01ae9358a6fda484863a
++size 280440
+diff --git a/.scratch/dip-valleys/out/dips_try1_highlight.png b/.scratch/dip-valleys/out/dips_try1_highlight.png
+new file mode 100644
+index 0000000..4b85d09
+--- /dev/null
++++ b/.scratch/dip-valleys/out/dips_try1_highlight.png
+@@ -0,0 +1,3 @@
++version https://git-lfs.github.com/spec/v1
++oid sha256:b03a0e4c0af0991f5bb589e38667e1dc373f31d1a4eb886c2daf86c99ee61796
++size 896829
+diff --git a/.scratch/dip-valleys/out/dips_try1_orientation.json b/.scratch/dip-valleys/out/dips_try1_orientation.json
+new file mode 100644
+index 0000000..b67ddae
+--- /dev/null
++++ b/.scratch/dip-valleys/out/dips_try1_orientation.json
+@@ -0,0 +1,126 @@
++{
++ "stamp": "repo dd39602; old run1 85fb800428; new 27b2a2dc67; 20 m block mean, light NW 45 deg",
++ "orientation_ok": true,
++ "panels": {
++  "C3": {
++   "summit_y_m": 3450,
++   "summit_m": 913,
++   "crest_north_third_m": 815,
++   "crest_south_third_m": 530,
++   "crest_mean_x_m": 1190,
++   "summit_in_north": true,
++   "crest_in_west_half": true,
++   "ok": true,
++   "peaks": 6,
++   "saddles": 7
++  },
++  "C5": {
++   "summit_y_m": 1330,
++   "summit_m": 989,
++   "crest_north_third_m": 822,
++   "crest_south_third_m": 898,
++   "crest_mean_x_m": 2287,
++   "summit_in_north": false,
++   "crest_in_west_half": false,
++   "ok": "report only: real ground from the same DEM array as C3",
++   "peaks": 6,
++   "saddles": 4
++  },
++  "Old 42": {
++   "summit_y_m": 3930,
++   "summit_m": 916,
++   "crest_north_third_m": 804,
++   "crest_south_third_m": 506,
++   "crest_mean_x_m": 1268,
++   "summit_in_north": true,
++   "crest_in_west_half": true,
++   "ok": true,
++   "peaks": 4,
++   "saddles": 6
++  },
++  "Old 101": {
++   "summit_y_m": 3990,
++   "summit_m": 913,
++   "crest_north_third_m": 772,
++   "crest_south_third_m": 507,
++   "crest_mean_x_m": 1440,
++   "summit_in_north": true,
++   "crest_in_west_half": true,
++   "ok": true,
++   "peaks": 6,
++   "saddles": 6
++  },
++  "Old 202": {
++   "summit_y_m": 3970,
++   "summit_m": 896,
++   "crest_north_third_m": 773,
++   "crest_south_third_m": 512,
++   "crest_mean_x_m": 1269,
++   "summit_in_north": true,
++   "crest_in_west_half": true,
++   "ok": true,
++   "peaks": 5,
++   "saddles": 6
++  },
++  "Old 303": {
++   "summit_y_m": 3950,
++   "summit_m": 881,
++   "crest_north_third_m": 793,
++   "crest_south_third_m": 510,
++   "crest_mean_x_m": 1335,
++   "summit_in_north": true,
++   "crest_in_west_half": true,
++   "ok": true,
++   "peaks": 5,
++   "saddles": 6
++  },
++  "New 42": {
++   "summit_y_m": 2910,
++   "summit_m": 984,
++   "crest_north_third_m": 848,
++   "crest_south_third_m": 532,
++   "crest_mean_x_m": 1503,
++   "summit_in_north": true,
++   "crest_in_west_half": true,
++   "ok": true,
++   "peaks": 5,
++   "saddles": 6
++  },
++  "New 101": {
++   "summit_y_m": 2750,
++   "summit_m": 936,
++   "crest_north_third_m": 747,
++   "crest_south_third_m": 627,
++   "crest_mean_x_m": 1114,
++   "summit_in_north": true,
++   "crest_in_west_half": true,
++   "ok": true,
++   "peaks": 3,
++   "saddles": 4
++  },
++  "New 202": {
++   "summit_y_m": 3230,
++   "summit_m": 889,
++   "crest_north_third_m": 804,
++   "crest_south_third_m": 562,
++   "crest_mean_x_m": 1626,
++   "summit_in_north": true,
++   "crest_in_west_half": true,
++   "ok": true,
++   "peaks": 8,
++   "saddles": 4
++  },
++  "New 303": {
++   "summit_y_m": 3310,
++   "summit_m": 908,
++   "crest_north_third_m": 820,
++   "crest_south_third_m": 605,
++   "crest_mean_x_m": 1494,
++   "summit_in_north": true,
++   "crest_in_west_half": true,
++   "ok": true,
++   "peaks": 4,
++   "saddles": 3
++  }
++ }
++}
+diff --git a/.scratch/dip-valleys/out/dips_try1_plain.png b/.scratch/dip-valleys/out/dips_try1_plain.png
+new file mode 100644
+index 0000000..cce6fce
+--- /dev/null
++++ b/.scratch/dip-valleys/out/dips_try1_plain.png
+@@ -0,0 +1,3 @@
++version https://git-lfs.github.com/spec/v1
++oid sha256:7d4d872cc0f522ded82bd2c18168ad33d83f0ec09cb42dd11a08bdbbed715cad
++size 860821
+diff --git a/.scratch/dip-valleys/out/try1/measure.json b/.scratch/dip-valleys/out/try1/measure.json
+new file mode 100644
+index 0000000..a84e0b2
+--- /dev/null
++++ b/.scratch/dip-valleys/out/try1/measure.json
+@@ -0,0 +1,93 @@
++{
++ "42": {
++  "heads_y": [
++   16.0,
++   594.0,
++   1148.0,
++   1680.0,
++   2496.0,
++   3250.0,
++   3700.0
++  ],
++  "deepest_cut_m": 44.9,
++  "pit_max_m_with": 0.0,
++  "pit_max_m_without": 0.0,
++  "pit_area_over_1m_ha_with": 0.0,
++  "pit_area_over_1m_ha_without": 0.0,
++  "valleys_600m_west_y": [
++   3670.0,
++   2710.0,
++   2070.0,
++   1070.0,
++   450.0
++  ],
++  "spacing_cv": 0.22
++ },
++ "101": {
++  "heads_y": [
++   -350.0,
++   301.0,
++   1165.0,
++   1896.0,
++   2515.0,
++   3028.0,
++   3724.0
++  ],
++  "deepest_cut_m": 34.8,
++  "pit_max_m_with": 0.0,
++  "pit_max_m_without": 0.0,
++  "pit_area_over_1m_ha_with": 0.0,
++  "pit_area_over_1m_ha_without": 0.0,
++  "valleys_600m_west_y": [
++   3550.0,
++   2530.0,
++   2050.0,
++   1270.0
++  ],
++  "spacing_cv": 0.29
++ },
++ "202": {
++  "heads_y": [
++   57.0,
++   649.0,
++   1462.0,
++   2299.0,
++   2876.0,
++   3409.0,
++   3737.0
++  ],
++  "deepest_cut_m": 39.5,
++  "pit_max_m_with": 0.0,
++  "pit_max_m_without": 0.0,
++  "pit_area_over_1m_ha_with": 0.0,
++  "pit_area_over_1m_ha_without": 0.0,
++  "valleys_600m_west_y": [
++   2830.0,
++   2470.0,
++   1530.0,
++   730.0,
++   410.0
++  ],
++  "spacing_cv": 0.45
++ },
++ "303": {
++  "heads_y": [
++   30.0,
++   746.0,
++   1580.0,
++   2739.0,
++   4006.0
++  ],
++  "deepest_cut_m": 47.3,
++  "pit_max_m_with": 0.0,
++  "pit_max_m_without": 0.0,
++  "pit_area_over_1m_ha_with": 0.0,
++  "pit_area_over_1m_ha_without": 0.0,
++  "valleys_600m_west_y": [
++   2850.0,
++   1450.0,
++   550.0
++  ],
++  "spacing_cv": null
++ }
++}
+\ No newline at end of file
+diff --git a/.scratch/dip-valleys/out/valleys.json b/.scratch/dip-valleys/out/valleys.json
+new file mode 100644
+index 0000000..6e0d4b2
+--- /dev/null
++++ b/.scratch/dip-valleys/out/valleys.json
+@@ -0,0 +1,126 @@
++{
++ "C3": {
++  "count": 5,
++  "valleys": [
++   {
++    "y_head_m": 790,
++    "length_m": 600,
++    "splay_m_per_km": 0,
++    "depth_m": 24.5,
++    "width_m": 1440
++   },
++   {
++    "y_head_m": 1670,
++    "length_m": 600,
++    "splay_m_per_km": 700,
++    "depth_m": 36.4,
++    "width_m": 1080
++   },
++   {
++    "y_head_m": 1830,
++    "length_m": 400,
++    "splay_m_per_km": 600,
++    "depth_m": 36.4,
++    "width_m": 1080
++   },
++   {
++    "y_head_m": 2170,
++    "length_m": 600,
++    "splay_m_per_km": 0,
++    "depth_m": 34.0,
++    "width_m": 1080
++   },
++   {
++    "y_head_m": 2890,
++    "length_m": 600,
++    "splay_m_per_km": 200,
++    "depth_m": 52.3,
++    "width_m": 860
++   }
++  ],
++  "spacing_m": [
++   880,
++   160,
++   340,
++   720
++  ],
++  "length_m_p10_50_90": [
++   480.0,
++   600.0,
++   600.0
++  ],
++  "depth_m_p10_50_90": [
++   28.3,
++   36.4,
++   45.9
++  ],
++  "width_m_p10_50_90": [
++   948.0,
++   1080.0,
++   1296.0
++  ],
++  "splay_m_per_km_p10_50_90": [
++   0.0,
++   200.0,
++   660.0
++  ]
++ },
++ "C5": {
++  "count": 4,
++  "valleys": [
++   {
++    "y_head_m": 810,
++    "length_m": 800,
++    "splay_m_per_km": -170,
++    "depth_m": 31.2,
++    "width_m": 920
++   },
++   {
++    "y_head_m": 1890,
++    "length_m": 800,
++    "splay_m_per_km": 200,
++    "depth_m": 103.4,
++    "width_m": 1020
++   },
++   {
++    "y_head_m": 3170,
++    "length_m": 1600,
++    "splay_m_per_km": -50,
++    "depth_m": 155.6,
++    "width_m": 1300
++   },
++   {
++    "y_head_m": 3410,
++    "length_m": 1400,
++    "splay_m_per_km": -218,
++    "depth_m": 155.6,
++    "width_m": 1300
++   }
++  ],
++  "spacing_m": [
++   1080,
++   1280,
++   240
++  ],
++  "length_m_p10_50_90": [
++   800.0,
++   1100.0,
++   1540.0
++  ],
++  "depth_m_p10_50_90": [
++   52.9,
++   129.5,
++   155.6
++  ],
++  "width_m_p10_50_90": [
++   950.0,
++   1160.0,
++   1300.0
++  ],
++  "splay_m_per_km_p10_50_90": [
++   -204.0,
++   -110.0,
++   125.0
++  ]
++ }
++}
+\ No newline at end of file
+diff --git a/.scratch/dip-valleys/run.py b/.scratch/dip-valleys/run.py
+new file mode 100644
+index 0000000..8135195
+--- /dev/null
++++ b/.scratch/dip-valleys/run.py
+@@ -0,0 +1,75 @@
++"""Layer 3 dips run: heights for Seeds 42, 101, 202, 303 into out/<tag>/, plus two checks.
++Run from Tools/: PYTHONPATH=. ../.pgen-venv/Scripts/python.exe ../.scratch/dip-valleys/run.py <tag>
++Pit check: priority-flood fill (as 04's check b) on the 10 m heights, with and without the dips
++term; the deepest fill and the area filled over 1 m. Spacing: 04's check c on the Patch (20 m block
++mean, sigma 40 m, the line 600 m west of the crest minus a 1 km running mean; valleys = lowest within
+++-150 m and 10 m under the lower flanking high within 800 m)."""
++import heapq
++import json
++import sys
++from pathlib import Path
++
++import numpy as np
++
++from pgen import build, crest, dips
++
++OUT = Path(__file__).resolve().parent / "out" / sys.argv[1]
++OUT.mkdir(parents=True, exist_ok=True)
++
++
++def fill(z):
++    nr, nc = z.shape
++    zf = z.copy(); seen = np.zeros(z.shape, bool); h = []
++    for r in range(nr):
++        for c in range(nc):
++            if r in (0, nr - 1) or c in (0, nc - 1):
++                heapq.heappush(h, (z[r, c], r, c)); seen[r, c] = True
++    while h:
++        zc, r, c = heapq.heappop(h)
++        for dr in (-1, 0, 1):
++            for dc in (-1, 0, 1):
++                rr, cc = r + dr, c + dc
++                if 0 <= rr < nr and 0 <= cc < nc and not seen[rr, cc]:
++                    seen[rr, cc] = True
++                    zf[rr, cc] = max(z[rr, cc], zc)
++                    heapq.heappush(h, (zf[rr, cc], rr, cc))
++    return zf - z
++
++
++def blur(a, s):
++    r = int(np.ceil(3 * s)); k = np.exp(-0.5 * (np.arange(-r, r + 1) / s) ** 2); k /= k.sum()
++    p = np.pad(a, r, mode="reflect")
++    p = np.apply_along_axis(lambda v: np.convolve(v, k, mode="valid"), 0, p)
++    return np.apply_along_axis(lambda v: np.convolve(v, k, mode="valid"), 1, p)
++
++
++def spacing(z, xc):
++    zb = blur(z.reshape(200, 2, 200, 2).mean(axis=(1, 3)), 2.0)
++    cf = xc.reshape(200, 2).mean(axis=1) / 20 - 0.5
++    line = np.array([np.interp(cf[r] - 30, np.arange(200), zb[r]) for r in range(200)])
++    ok = cf - 30 >= 0
++    n = 51; hh = n // 2; c = np.concatenate([[0], np.cumsum(np.pad(line, (hh, hh), mode="edge"))])
++    det = line - (c[n:] - c[:-n]) / n
++    mins = [r for r in range(7, 193) if ok[r] and det[r] == det[r - 7:r + 8].min()
++            and min(det[max(0, r - 40):r].max(), det[r + 1:r + 41].max()) - det[r] >= 10]
++    ym = 4000 - (np.array(mins) + 0.5) * 20
++    sp = -np.diff(ym)
++    return ym.round().tolist(), (float(sp.std() / sp.mean()) if len(sp) > 2 else None)
++
++
++res = {}
++for s in (42, 101, 202, 303):
++    z, xc, h, info = build(s)
++    np.savez_compressed(OUT / f"seed{s}.npz", z=z, xc=xc, h=h)
++    (OUT / f"seed{s}.json").write_text(json.dumps(info, indent=1, default=float))
++    ln = crest.line(s)
++    zd = dips.term(s, ln.xc, ln.pk)[0]
++    f1, f0 = fill(z), fill(z - zd)
++    ys, cv = spacing(z, xc)
++    res[s] = {"heads_y": info["dip_heads_y"], "deepest_cut_m": round(float(-zd.min()), 1),
++              "pit_max_m_with": round(float(f1.max()), 2), "pit_max_m_without": round(float(f0.max()), 2),
++              "pit_area_over_1m_ha_with": round(float((f1 > 1).sum() * 0.01), 2),
++              "pit_area_over_1m_ha_without": round(float((f0 > 1).sum() * 0.01), 2),
++              "valleys_600m_west_y": ys, "spacing_cv": None if cv is None else round(cv, 2)}
++    print(s, res[s])
++(OUT / "measure.json").write_text(json.dumps(res, indent=1))
+diff --git a/Tools/pgen/COMPOSITION.md b/Tools/pgen/COMPOSITION.md
+index 67ea313..ff02ae2 100644
+--- a/Tools/pgen/COMPOSITION.md
++++ b/Tools/pgen/COMPOSITION.md
+@@ -45,6 +45,8 @@ The heights are: the sweep, plus the crest line's peak term, plus every placed s
+ 
+ **Layer 2, 2026-12-11** (go-ahead `.claude/go-ahead/2026-12-11-valley-line.md`): the valley line is `valley.py` (`line()`: the creek's x per row from stream `valley.line`, and its long profile from the two dials, which moved here from the sweep). The sweep reads it in place of the fixed floor width, so the valley tie is gone: no cross-item tie is left. The one place the two lines meet is in the sweep, as this page says: where the creek's line would run onto the apron or the cliff, the sweep holds the creek at the apron's foot. In the same step the sweep's apron changed (go-ahead `2026-12-11-apron-fit.md`): it holds a drawn share of the relief (0.45-0.6) and its slope falls as the cliff above it grows (fit: C3, slope = 14.3 - 0.0173 x cliff height), so its width is height over slope; its foot is then smoothed along the range (500 m, fit: the strip's bends) and the slope set from the smoothed foot, which leaves a steep south-edge apron on some Seeds (logged on the M03R card); try 4's apron (half the relief, none where the crest is low) was 0-300 m long.
+ 
++**Layer 3, item 1, 2026-12-11** (go-ahead `.claude/go-ahead/2026-12-11-dip-valleys.md`): the dip-slope valleys are `dips.py` (`term()`), from stream `dip.place`. One soft hollow per crest saddle (half-way between neighbouring peaks; heads under 250 m apart thinned), each with its own depth, width, length, splay and snake. It reads the crest line's x and the peaks' y, never a height. Where two hollows meet, the deeper one wins (a soft max), so a crossing is never doubled.
++
+ Before the split, `crest.py` (try 4) made two items at once: the crest line (planform, trend, peaks and saddles, the peak shapes) and the sweep (the whole cross-section). Within the crest line, the trend and the peaks read each other (the summit's trend height is set from its peak's drop, line 100; the other peaks are capped below the trend, line 110): that is inside one item and is allowed. Every read across the two items:
+ 
+ | Read in `crest.py` (try 4) | Under the rule |
+diff --git a/Tools/pgen/__init__.py b/Tools/pgen/__init__.py
+index 1c2a3e7..648e29d 100644
+--- a/Tools/pgen/__init__.py
++++ b/Tools/pgen/__init__.py
+@@ -1,13 +1,13 @@
+ """The Patch generator: layers of feature lines (the comparison step, 2026-12-11).
+ 
+ One pure entry: generate(seed, dials) -> heights. Items today: the crest line (crest.py), the
+-valley line (valley.py) and the sweep (sweep.py). This is the only place items are put together
+-(COMPOSITION.md).
++valley line (valley.py), the sweep (sweep.py) and the dip-slope valleys (dips.py). This is the
++only place items are put together (COMPOSITION.md).
+ """
+ 
+ from typing import Any, NamedTuple
+ 
+-from . import crest, sweep, valley
++from . import crest, dips, sweep, valley
+ from .shape import F, Y
+ from .valley import Dials
+ 
+@@ -30,8 +30,9 @@ def build(seed: int, dials: Dials | None = None) -> Crest:
+         return out
+ 
+     zs, info = sweep.sweep(seed, ln.xc, ridge, vl.xv, vl.low)
+-    z = zs + crest.peaks(ln)
+-    return Crest(z, ln.xc, ln.trend(Y), {"seed": seed, **ln.info, **vl.info, **info})
++    zd, dinfo = dips.term(seed, ln.xc, ln.pk)
++    z = zs + crest.peaks(ln) + zd
++    return Crest(z, ln.xc, ln.trend(Y), {"seed": seed, **ln.info, **vl.info, **info, **dinfo})
+ 
+ 
+ def generate(seed: int, dials: Dials | None = None) -> F:
+diff --git a/Tools/pgen/dips.py b/Tools/pgen/dips.py
+new file mode 100644
+index 0000000..d64027f
+--- /dev/null
++++ b/Tools/pgen/dips.py
+@@ -0,0 +1,58 @@
++"""Layer 3, item 1: the dip-slope valleys (go-ahead `.claude/go-ahead/2026-12-11-dip-valleys.md`).
++
++Each valley is one soft hollow: broad, with a rounded cross-section, heading at a saddle of the
++crest line and running west about square to the crest, with its own turn off square (splay), one
++slow snake, a length and a depth, fading out westward. Heads closer than 250 m are thinned out.
++It reads the crest line for positions only (its x per row and the peaks' y) and never a height
++(COMPOSITION.md): its depth is its own draw.
++"""
++
++from typing import Any
++
++import numpy as np
++
++from .shape import SIZE, F, X, Y
++from .streams import stream
++
++GAP = 250.0  # m, the least gap between heads (04's check c: C3's gaps are 220-1520 m)
++
++
++def term(seed: int, xc: F, pk: F) -> tuple[F, dict[str, Any]]:
++    """The valleys' term (zero or negative, m) and the drawn values."""
++    p = np.sort(pk)
++    heads = (p[1:] + p[:-1]) / 2  # the saddles: half-way between neighbouring peaks
++    heads = heads[(heads > -400) & (heads < SIZE + 400)]
++    r = stream(seed, "dip.place")
++    n = len(heads)
++    depth = r.uniform(25, 50, n)  # m
++    width = r.uniform(100, 160, n)  # m, the cross-section's sigma at the head
++    length = r.uniform(1000, 2500, n)  # m, west of the crest
++    splay = r.uniform(-0.3, 0.5, n)  # m north per m west
++    amp = r.uniform(30, 120, n)  # m, the snake
++    wave = r.uniform(800, 1600, n)  # m
++    phase = r.uniform(0, 2 * np.pi, n)
++    keep = np.ones(n, bool)
++    for i in range(1, n):
++        last = heads[:i][keep[:i]]
++        keep[i] = not len(last) or heads[i] - last[-1] >= GAP
++    t = np.maximum(xc[:, None] - X[None, :], 0.0)  # m west of the crest
++    cuts = []
++    for k in np.flatnonzero(keep):
++        yc = heads[k] + splay[k] * t + amp[k] * np.sin(2 * np.pi * t / wave[k] + phase[k])
++        yc -= amp[k] * np.sin(phase[k])  # the head stays at its saddle
++        w = width[k] * (1 + 0.5 * t / length[k])
++        head = 1 - np.exp(-0.5 * (t / 150.0) ** 2)  # no cut east of the crest; full 300 m west
++        fade = np.exp(-((t / length[k]) ** 2))
++        cuts.append(depth[k] * head * fade * np.exp(-0.5 * ((Y[:, None] - yc) / w) ** 2))
++    if not cuts:
++        return np.zeros((len(Y), len(X))), {"dip_heads_y": []}
++    # Where two hollows meet, the deeper one wins (a soft max), so a crossing is never doubled.
++    c = np.array(cuts)
++    z: F = -5.0 * np.log(np.exp(c / 5.0).sum(axis=0) - (len(cuts) - 1))
++    info = {
++        "dip_heads_y": heads[keep].round().tolist(),
++        "dip_depth_m": depth[keep].round(1).tolist(),
++        "dip_length_m": length[keep].round().tolist(),
++        "dip_splay": splay[keep].round(2).tolist(),
++    }
++    return z, info
+diff --git a/Tools/pgen/streams.py b/Tools/pgen/streams.py
+index 07e0242..3385352 100644
+--- a/Tools/pgen/streams.py
++++ b/Tools/pgen/streams.py
+@@ -13,6 +13,7 @@ STREAMS = {
+     "crest.peak_shapes": 4,  # the saddle level (first draw), then each peak's width west
+     "crest.peak_east": 5,  # the peaks' width down the cliff, south and north
+     "valley.line": 6,  # the creek's line: start, bearing, bends
++    "dip.place": 7,  # the dip-slope valleys: depth, width, length, splay, snake per saddle
+ }
+ 
+ 
+diff --git a/Tools/pgen/test_items.py b/Tools/pgen/test_items.py
+index 1048fa9..dda4851 100644
+--- a/Tools/pgen/test_items.py
++++ b/Tools/pgen/test_items.py
+@@ -7,17 +7,17 @@ from pathlib import Path
+ 
+ import numpy as np
+ 
+-from . import crest, streams, sweep, valley
++from . import crest, dips, streams, sweep, valley
+ from .shape import F
+ from .valley import Dials
+ 
+ SEEDS = (42, 101, 202, 303)
+-ITEMS = ("crest", "sweep", "valley")
++ITEMS = ("crest", "dips", "sweep", "valley")
+ SHARED = {"shape", "streams"}
+ 
+ 
+-def terms(seed: int, dials: Dials) -> tuple[F, F]:
+-    """(the sweep's term, the peaks' term), as generate() puts them together."""
++def terms(seed: int, dials: Dials) -> tuple[F, F, F]:
++    """(the sweep's term, the peaks' term, the dips' term), as generate() puts them together."""
+     ln = crest.line(seed)
+     vl = valley.line(seed, dials)
+ 
+@@ -25,10 +25,11 @@ def terms(seed: int, dials: Dials) -> tuple[F, F]:
+         out: F = ln.trend(v) - ln.B
+         return out
+ 
+-    return sweep.sweep(seed, ln.xc, ridge, vl.xv, vl.low)[0], crest.peaks(ln)
++    zs = sweep.sweep(seed, ln.xc, ridge, vl.xv, vl.low)[0]
++    return zs, crest.peaks(ln), dips.term(seed, ln.xc, ln.pk)[0]
+ 
+ 
+-def with_stream(name: str, seed: int, dials: Dials) -> tuple[F, F]:
++def with_stream(name: str, seed: int, dials: Dials) -> tuple[F, F, F]:
+     """The terms with one stream renumbered to an unused number."""
+     old = streams.STREAMS[name]
+     streams.STREAMS[name] = 1000
+@@ -42,18 +43,26 @@ def test_locality() -> None:
+     """A changed stream or dial moves its own item's term and its dependents' only. The sweep
+     reads the crest line, so a crest stream may move it; but the sweep never reads the peaks'
+     east width, so crest.peak_east moves the peaks' term alone. The valley line's stream and dials
+-    move the sweep only."""
++    move the sweep only. The dips read the crest line's positions only, so crest.section,
++    crest.peak_east, the valley line and the Dials leave them be; dip.place moves them alone."""
+     for seed in SEEDS:
+         d = Dials()
+-        s0, p0 = terms(seed, d)
+-        s1, p1 = with_stream("crest.section", seed, d)
+-        assert np.array_equal(p0, p1) and not np.array_equal(s0, s1), seed
+-        s1, p1 = with_stream("crest.peak_east", seed, d)
+-        assert np.array_equal(s0, s1) and not np.array_equal(p0, p1), seed
+-        s1, p1 = with_stream("valley.line", seed, d)
+-        assert np.array_equal(p0, p1) and not np.array_equal(s0, s1), seed
+-        s1, p1 = terms(seed, Dials(base_south=360.0, base_north=300.0))
+-        assert np.array_equal(p0, p1) and not np.array_equal(s0, s1), seed
++        s0, p0, d0 = terms(seed, d)
++        s1, p1, d1 = with_stream("crest.section", seed, d)
++        assert np.array_equal(p0, p1) and np.array_equal(d0, d1), seed
++        assert not np.array_equal(s0, s1), seed
++        s1, p1, d1 = with_stream("crest.peak_east", seed, d)
++        assert np.array_equal(s0, s1) and np.array_equal(d0, d1), seed
++        assert not np.array_equal(p0, p1), seed
++        for s1, p1, d1 in (
++            with_stream("valley.line", seed, d),
++            terms(seed, Dials(base_south=360.0, base_north=300.0)),
++        ):
++            assert np.array_equal(p0, p1) and np.array_equal(d0, d1), seed
++            assert not np.array_equal(s0, s1), seed
++        s1, p1, d1 = with_stream("dip.place", seed, d)
++        assert np.array_equal(s0, s1) and np.array_equal(p0, p1), seed
++        assert not np.array_equal(d0, d1), seed
+ 
+ 
+ def test_imports() -> None:
+```
+
+## Pictures (open each with Read)
+- D:\Unreal\Projects\PGenAusLandscape\.scratch\dip-valleys\out\dips_try1_plain.png (860821 bytes, sha256 7d4d872cc0f522de)
+- D:\Unreal\Projects\PGenAusLandscape\.scratch\dip-valleys\out\dips_try1_highlight.png (896829 bytes, sha256 b03a0e4c0af0991f)
+
+## Taste record (the author's past rulings, verbatim)
+Screen is ON: you may send back on look. Each look reason names the taste row or reference picture the work breaks. The author still signs every pass; list each look send-back with its picture.
+
+# Taste record
+
+The author's past rulings on how the Patch looks. The reviewer screens a claimed pass against it before the author sees it, and the author still signs every visible pass (ledger D14, amended 2026-12-11: "Claude screens; you still sign").
+
+screen: on (trial to the milestone close, from 2026-12-11)
+
+- **Who reads it:** the `claim-review` reviewer only, passed in with `brief.py review --taste`. It never goes in a builder's brief, because examples narrow what a builder tries.
+- **Fail trigger:** the author sees a look send-back on a sheet and says they'd have accepted it. Then this line becomes `screen: off (<date>, <try>)`, and the author sees every try again.
+- **Adding a row:** the author's words verbatim, found in the prompt log (`brief.py yardstick`), with the prompt id. Nothing else: no restatement, no verdict label, no reading. Claude's own readings never go in this file.
+
+## Reference picture
+
+- C3 plain hillshade, 20 m: `Resources/Docs/Visuals/m03-reading/c3_20m_plain.jpg`
+
+## Rulings
+
+| # | Date, prompt | The author's words (verbatim, the whole record) | Picture |
+|---|---|---|---|
+| 1 | 2026-12-08, q-d32ed4 | "X is better" | `D:/clean-vs-harness-sealed/seed42_whole_C3_X_Y.jpg`, `D:/clean-vs-harness-sealed/seed42_se_C3_X_Y.jpg` |
+| 2 | 2026-11-28, q-91d507 | "this is being way to fiddly trying to exactly match c3." … "the only issue i see by eye is the ravine: its too straight in bearing and not squigly enough along its shape" | none |
+| 3 | 2026-11-28, q-01904a | "Apron looos good. Creek looks like seismograph. The amplitude is too big" | none |
+| 4 | 2026-11-20, q-2aed90 | "to my eye the output in step three shows too little amplitude in its waves (the crest is too straight)" | none |
+
+Notes (provenance only; how to read the words is the reviewer's job):
+- Row 1 picture file names: `seed42_*_C3_X_Y.jpg`, Seed 42, plain hillshade, 20 m.
+- Rows 2-4 name no picture: the logs don't record which file the author was looking at.
+- Cut 2026-12-11 (author: "cut"): three rulings on how to compare (blur vs blur, compare images before presenting, "not a visual check"), because they aren't about look.
+
+## Not added
+
+- **Forms 1-5 as accepted shapes.** The map treats them as passed. `Tools/relief/ARCHITECTURE.md` §2.1 marks forms 3, 4, 5 and E1 "**needs author sign-off**", and no sign-off was found in the prompt log. The author, 2026-12-11 (closing ticket 21): "I can't really judge whether the heightfields look correct taste wise. I can only point out perceived discrepancies", then "Which I have done in the past and the changes have reflected that and got us closer to target". So they don't go in as accepted shapes: a signed pass means no discrepancy seen, not correct. The discrepancies the author named are the rows above.
+
+Reference pictures (open each with Read):
+- D:\Unreal\Projects\PGenAusLandscape\Resources\Docs\Visuals\m03-reading\c3_20m_plain.jpg (sha256 a7e30a52c5c15e61)
+- D:\clean-vs-harness-sealed\seed42_whole_C3_X_Y.jpg (sha256 54e6bc28a67e198b)
+- D:\clean-vs-harness-sealed\seed42_se_C3_X_Y.jpg (sha256 7791afb78e291e7c)
diff --git a/.scratch/dip-valleys/review/brief-claim-2.md b/.scratch/dip-valleys/review/brief-claim-2.md
new file mode 100644
index 0000000..d8ed303
--- /dev/null
+++ b/.scratch/dip-valleys/review/brief-claim-2.md
@@ -0,0 +1,3382 @@
+# Review brief
+You are the reviewer. You can only send back. Try to disprove the claim. You have no builder notes by design.
+Reply with exactly one of: `send-back: <reasons, numbered>` or `no fault found`; then a section `What the author might rule the other way:` (one line each), then `Next prompt:` in five parts (what is wanted, where it was seen, what done looks like, what not to touch, how to prove it).
+
+## Claim (the builder's one line)
+Dip valleys try 2: read as C3 is (try2/read.json): width median 780/1080/1040/920 m (C3 1080), depth 17/31/34/35 (C3 36), splay 109/410/220/464 m/km (C3 200), spacing CV 0.37/0.30/0.24/0.59 (C3 strip 0.28-0.51). No pits on the heights; dips alone on an 80 m/km plane: none (flat plane: 24 m, so the check can fail). Locality, imports, lint pass.
+
+## Criteria (as agreed at the go-ahead, verbatim)
+# Layer 3, item 1: the dip-slope valleys
+
+1. **Your words:** "2" (move on to layer 3); "I want to keep moving the code forward". The objective: "Dip-slope valleys that are irregularly spaced, splayed and of varied length, heading below the crest's peaks (crest-peaks ruling)". C3 reading 9, wrong on the old Seed 42: "narrow grooves at an even spacing; C3's are broad, uneven hollows".
+2. **Method:** the usual way is a set of placed valley shapes, each cut along its own path (explainer `Resources/Docs/Explainers/m03-terrain-approaches.md`). That's what this is, and what `COMPOSITION.md` already gives layer 3. Each valley is one soft hollow, broad and with a rounded cross-section. Its head sits at a saddle of the crest line. It runs west, about square to the crest, with its own drawn turn off square (splay), one slow snake, a length and a depth, and fades out westward. Heads closer than 250 m are thinned out (04's check c: C3's gaps are 220-1520 m, uneven, never rhythmic). New file `Tools/pgen/dips.py`, stream `dip.place`. It reads the crest line for positions only and never reads a height.
+3. **Hypothesis:** soft, single, placed hollows at the saddles give C3's broad, uneven dip-slope valleys without grooves or a rhythm. Shown wrong if the sheet shows grooves, an even comb, or closed pits.
+4. **Tries:** at most 3. New checks: (1) the sheet; (2) a pit check: no closed hollow deeper than 1 m; (3) the spacing of the cut valleys 600 m west of the crest, measured with 04's check c (CV above 0.25, like C3's 0.28-0.51).
+5. **Who judges:** you, on the whole-Patch sheet. Try this: open `.scratch/dip-valleys/out/dips_plain.png` and look west of the crest. Are there broad, uneven hollows like C3's, with no grooves?
+6. **level:** Engineer (works on branch crest-line, commits by path, no push).
+7. **Out of scope:** the crest, the valley line, the sweep (the steep south-edge apron stays logged); the knob ridge and spur tips (later layer 3 items); texture and finish; Unreal. Depth is drawn per valley, not scaled from crest height: the composition rule lets a placed shape read lines for position only. "The deepest valleys sit below the highest crest" is listed, not built.
+8. **Looks open?** No. C3 reading 9 sets the look.
+9. **Reviews:** one `claim-review` with the taste screen before you see the sheet. It checks the depth and width fitted to C3 against the DEM, because that is the one new reading.
+10. **Code build:** one builder (this session). It owns `Tools/pgen/dips.py`, `streams.py`, `__init__.py`, `test_items.py`, `COMPOSITION.md` and `.scratch/dip-valleys/`. Ponytail: on. Locality test: `dip.place` moves only the dips term.
+
+**m03 lessons:** 6 and 40 (soft, single, Seed-placed shapes passed; periodic shapes failed): followed. 19 (analytic V cuts gave ribs and grooves): this differs with a broad, rounded cross-section, one per saddle, not a field. 21 (gully fade made closed basins): the pit check covers it.
+**Criteria and checks:** broad and uneven: the sheet (author). Not rhythmic: spacing CV (check 3). No pits: the pit check. Heads at saddles: no check (by construction).
+
+## The author's words (typed text only; pasted text is the session's)
+# Yardstick: the author's prompts, typed text only
+
+Project D:\Unreal\Projects\PGenAusLandscape; window 2026-12-11 to now; 100 prompts. Pasted text is marked and not quoted here; a quote found only in pasted text is the session's words, not the author's.
+
+## q-a3e22e | 2026-12-11T00:07:45Z | session 7afa2bf3 | typed
+To the previous I e
+
+## q-8bb5f1 | 2026-12-11T00:08:52Z | session 7afa2bf3 | typed
+I'm still not sure about b as I want the agent to be able to check against my taste before presenting to catch anything obvious
+
+## q-35cdd4 | 2026-12-11T00:10:56Z | session 7afa2bf3 | typed
+If it's not named in the line, does it still get used? Rules are also often not read so how do we make sure the skill is used?
+
+## q-d3598f | 2026-12-11T00:16:52Z | session 7afa2bf3 | typed
+Yes
+
+## q-255a8a | 2026-12-11T00:19:56Z | session 83016170 | typed
+Are the generator tickets unblocked now?
+
+## q-b38cba | 2026-12-11T00:21:59Z | session 83016170 | typed
+Is anything still working on 21?
+
+## q-e8a7f0 | 2026-12-11T00:22:06Z | session 7afa2bf3 | typed
+Yes
+
+## q-cea714 | 2026-12-11T00:22:59Z | session 83016170 | typed
+We should finish 21 then.
+
+## q-3c3a93 | 2026-12-11T00:24:59Z | session 83016170 | typed
+I can't really judge whether the heightfields look correct taste wise. I can only point out perceived discrepancies
+
+## q-e52d05 | 2026-12-11T00:25:39Z | session 83016170 | typed
+Which I have done in the past and the changes have reflected that and got us closer to target
+
+## q-6ddcd1 | 2026-12-11T00:26:52Z | session 83016170 | typed
+Well this is why I've tried in the past to build a table of forms from C3 and its neighbours to compare against. But that method has not always worked
+
+## q-df1486 | 2026-12-11T00:27:46Z | session 7afa2bf3 | typed
+I need short actionable decision requests
+
+## q-886182 | 2026-12-11T00:28:13Z | session 83016170 | typed
+Yes
+
+## q-21bc26 | 2026-12-11T00:28:46Z | session 7afa2bf3 | typed
+Yes
+
+## q-2fe0ac | 2026-12-11T00:30:02Z | session 7afa2bf3 | typed
+! node "C:/Users/minion/.claude/bin/rule-apply.cjs" reject 4
+! node "C:/Users/minion/.claude/bin/rule-apply.cjs" 6
+
+## q-6abcf1 | 2026-12-11T00:30:45Z | session 7afa2bf3 | typed
+! node "C:/Users/minion/.claude/bin/rule-apply.cjs" reject 4
+
+## q-a22392 | 2026-12-11T00:31:12Z | session 7afa2bf3 | typed
+I'm on my phone
+
+## q-3e8cec | 2026-12-11T00:31:29Z | session 7afa2bf3 | typed
+Run 4 and 6
+
+## q-34e496 | 2026-12-11T00:33:42Z | session 83016170 | typed
+Send it
+
+## q-98c6cb | 2026-12-11T00:34:51Z | session 83016170 | typed
+Is this session complete?
+
+## q-89907c | 2026-12-11T00:35:08Z | session 7afa2bf3 | typed
+Short actionable decisions
+
+## q-999d63 | 2026-12-11T00:35:48Z | session 7afa2bf3 | typed
+1 drop 2 yes
+
+## q-fce815 | 2026-12-11T00:36:32Z | session 83016170 | typed
+Prepare a prompt for the generator compare if it's unblocked. Allow it to run autonomously
+
+## q-f05795 | 2026-12-11T00:37:59Z | session 7afa2bf3 | typed
+I'm not a fan so far of the checks run. It's verbose and often reveals little of use. I have to sift through it to find what is important hence the request for short actionable decisoons
+
+## q-949306 | 2026-12-11T00:39:09Z | session 7afa2bf3 | typed
+Keep
+
+## q-5cb595 | 2026-12-11T00:39:45Z | session 7afa2bf3 | typed
+Run 7
+
+## q-c05cb8 | 2026-12-11T00:51:02Z | session 83016170 | typed
+That's fine. Kick off a new session with the prompt
+
+## q-e494b1 | 2026-12-11T00:51:28Z | session 97b8c91b | typed
+Read C:\Users\minion\AppData\Local\Temp\claude\s\470142819179\scratchpad\cmp-prompt.txt and follow it as your starting brief.
+
+## q-24d409 | 2026-12-11T01:01:25Z | session d2f8b541 | typed
+Stop
+
+## q-d24252 | 2026-12-11T02:06:01Z | session 97b8c91b | typed
+I can't load the images in the provided sheet.
+
+This is a private case study so the stop is too strict.
+
+I need distinct actionable items to rule on
+
+## q-30a0f8 | 2026-12-11T02:12:09Z | session 97b8c91b | typed
+1 recheck
+2 why? We are trying to work out if the engine should change
+3 amend
+4 fix
+5 fix
+
+## q-7470e2 | 2026-12-11T02:33:21Z | session 97b8c91b | typed
+I'm on my phone so I can't run that
+
+## q-ff43ce | 2026-12-11T02:33:46Z | session 97b8c91b | typed
+You have permission to run it
+
+## q-ad7283 | 2026-12-11T03:01:05Z | session 97b8c91b | typed
+At this point we need to go back to our objectives and asses which choices best get us there
+
+## q-c33df7 | 2026-12-11T03:02:47Z | session 97b8c91b | typed
+That mentioned snippet from our objective is abstract. 
+
+What is the core objective of the height field?
+
+## q-d63594 | 2026-12-11T03:04:21Z | session 97b8c91b | typed
+5 doesn't have to be an S shaped creek, just can't be a linear creek.
+
+Organic drifts from the laws are acceptable as long as their organic drift is founded in acceptable geological rulea
+
+## q-0bebd9 | 2026-12-11T03:05:54Z | session 97b8c91b | typed
+B it's the one thing we can check and evaluate- but it can be extended to the neighbours
+
+## q-accd3c | 2026-12-11T03:06:35Z | session 97b8c91b | typed
+Actually c. This gives us two vectors as a compromise
+
+## q-a9e672 | 2026-12-11T03:08:41Z | session 97b8c91b | typed
+As is
+
+## q-591b86 | 2026-12-11T03:09:43Z | session 47b826b8 | typed
+Read C:\Users\minion\AppData\Local\Temp\claude\s\396538907671\scratchpad\taste-prompt.txt and follow it as your starting brief.
+
+## q-7001c9 | 2026-12-11T03:10:26Z | session 97b8c91b | typed
+Crest
+
+## q-b2c5d6 | 2026-12-11T03:10:48Z | session 105a46bb | typed
+Read C:\Users\minion\AppData\Local\Temp\claude\s\396538907671\scratchpad\crest-prompt.txt and follow it as your starting brief.
+
+## q-562e21 | 2026-12-11T03:10:48Z | session 97b8c91b | typed
+Go
+
+## q-8b09ed | 2026-12-11T03:10:48Z | session 97b8c91b | typed
+Crest go
+
+## q-01c22e | 2026-12-11T03:50:28Z | session 97b8c91b | typed
+Anything left for this session?
+
+## q-26cb22 | 2026-12-11T03:52:53Z | session 105a46bb | typed
+Can the seam be smoothed out with a bit of blur? Especially if this form underpins the structure? Further erosion, gully, saddle forms and general terrain noise would hide this?
+
+## q-230af0 | 2026-12-11T03:55:19Z | session 105a46bb | typed
+Highlight the seam. We might be looking at different thinfs
+
+## q-7be45d | 2026-12-11T03:56:23Z | session 105a46bb | typed
+Fix it at the source in a sub agent and report back
+
+## q-febde5 | 2026-12-11T03:56:24Z | session 105a46bb | typed
+Oh I see the vertical seam at the bottom of the crest
+
+## q-1a05dc | 2026-12-11T04:42:10Z | session 105a46bb | typed
+So much information to parse 
+
+Give me the shortest amount of information to make a decision on
+
+## q-647446 | 2026-12-11T04:42:30Z | session 105a46bb | typed
+Accept
+
+## q-50b7cf | 2026-12-11T04:50:38Z | session 105a46bb | typed
+Yes
+
+## q-20b240 | 2026-12-11T05:54:53Z | session 105a46bb | typed
+Keep
+
+## q-f57871 | 2026-12-11T06:04:24Z | session 105a46bb | typed
+What's next for the generator or anything else?
+
+## q-60187f | 2026-12-11T06:07:22Z | session 105a46bb | typed
+Open the taste screen gate in another session.
+
+Close the comparison card here and move the code out
+
+Second layer sounds like the process of rebuilding the generator, which should be a new effort in of itself, graded against the old one - doesn't a seperate card hold this already?
+
+## q-dbaf72 | 2026-12-11T06:07:44Z | session 2fe63f23 | typed
+Read C:\Users\minion\AppData\Local\Temp\claude\s\412550158460\scratchpad\gate-prompt.txt and follow it as your starting brief.
+
+## q-83925b | 2026-12-11T06:10:55Z | session 105a46bb | typed
+Yes
+
+## q-a1d837 | 2026-12-11T06:14:51Z | session 105a46bb | typed
+Env
+
+## q-378f8f | 2026-12-11T06:17:22Z | session 105a46bb | typed
+Yes
+
+## q-2bef73 | 2026-12-11T06:21:08Z | session 105a46bb | typed
+So no card already exists?
+
+## q-d7d1ca | 2026-12-11T06:21:53Z | session 105a46bb | typed
+I'll start fresh in a new session
+
+## q-c9912f | 2026-12-11T06:27:56Z | session 79739f44 | typed
+We have rebuilt the harness and we have evaluated the generator including A/B testing, reverse engineering and establishing a new crest method and acceptable drifts/rules
+
+We now need to decide what to do with the existing engine - whether to discard and rebuild or modify
+
+And we need to decide what done looks like to finish m03
+
+We also need to close any other open gaps that hinder this process, including a tracking card
+
+## q-af225c | 2026-12-11T06:30:38Z | session 79739f44 | typed
+While the history in m03 may be insightful. I think it should be closed as a fail with the unreal import cut to another card.
+
+This is a new effort and should be tracked as much
+
+## q-26858d | 2026-12-11T06:32:58Z | session 79739f44 | typed
+A
+
+## q-c1da7c | 2026-12-11T06:33:26Z | session 79739f44 | typed
+A
+
+## q-0a9340 | 2026-12-11T06:33:54Z | session 79739f44 | typed
+C
+
+## q-2b6037 | 2026-12-11T06:34:18Z | session 79739f44 | typed
+A
+
+## q-225b16 | 2026-12-11T06:35:23Z | session 79739f44 | typed
+C
+
+## q-21e19f | 2026-12-11T06:37:57Z | session 79739f44 | typed
+Y
+
+## q-7c7d76 | 2026-12-11T06:52:15Z | session 79739f44 | typed
+Y
+
+## q-11a28d | 2026-12-11T06:57:03Z | session 79739f44 | typed
+Y
+
+## q-ac8fb2 | 2026-12-11T07:31:27Z | session 2fe63f23 | typed
+Y
+
+## q-a1bc91 | 2026-12-11T07:33:19Z | session 79739f44 | typed
+Recommendation?
+
+## q-452cce | 2026-12-11T07:33:29Z | session 79739f44 | typed
+A
+
+## q-c2fbbc | 2026-12-11T07:34:02Z | session 97b8c91b | typed
+Tidy if still relevant or else close
+
+## q-773500 | 2026-12-11T08:17:35Z | session 2fe63f23 | typed
+Visible only
+
+## q-8645d1 | 2026-12-11T08:21:18Z | session 2fe63f23 | typed
+A
+
+## q-e44975 | 2026-12-11T08:21:54Z | session 2fe63f23 | typed
+Y
+
+## q-116caf | 2026-12-11T08:29:26Z | session 2fe63f23 | typed
+Well if they can get through what makes it work as we would intend? You always give me 3 choices but never explain to me which one would work and expect me to guess
+
+## q-8e5d6a | 2026-12-11T08:31:57Z | session 2fe63f23 | typed
+Why would I want to visibly review a code change though? That's the incremental efforts we want to avoid
+
+## q-01a80b | 2026-12-11T08:32:20Z | session 2fe63f23 | typed
+Do it
+
+## q-355eb6 | 2026-12-11T08:34:56Z | session 2fe63f23 | typed
+And we still have not actually built anything for the generator after all this deliberation?
+
+## q-4d425b | 2026-12-11T08:36:41Z | session 2fe63f23 | typed
+Start it
+
+## q-80b87c | 2026-12-11T08:36:53Z | session d8e7b40a | typed
+Read C:\Users\minion\AppData\Local\Temp\claude\s\156255539155\scratchpad\rebuild-prompt.txt and follow it as your starting brief.
+
+## q-06c884 | 2026-12-11T08:37:30Z | session 2fe63f23 | typed
+Yes to both
+
+## q-553977 | 2026-12-11T08:40:58Z | session d8e7b40a | typed
+Am I to guess?
+
+## q-0d1455 | 2026-12-11T08:43:31Z | session d8e7b40a | typed
+Y
+
+## q-3299ec | 2026-12-11T08:51:27Z | session d8e7b40a | typed
+It's so hard to tell without the rest of the process in place but I think I agree on these points
+
+## q-e5803a | 2026-12-11T08:55:15Z | session d8e7b40a | typed
+303 appears to lack as many peaks in general. No matter. 
+
+I want to keep moving rhe code forward
+
+## q-988f9f | 2026-12-11T08:57:49Z | session d8e7b40a | typed
+Y
+
+## q-3785b9 | 2026-12-11T09:07:07Z | session d8e7b40a | typed
+Which one matches the geology?
+
+## q-65b7b5 | 2026-12-11T09:10:32Z | session d8e7b40a | typed
+Ok if B was right all along why was I asked?
+
+## q-fcb561 | 2026-12-11T09:11:10Z | session 2fe63f23 | typed
+Anything else?
+
+## q-27852d | 2026-12-11T09:11:42Z | session 2fe63f23 | typed
+Movw and close this session
+
+## q-81bb1e | 2026-12-11T09:11:56Z | session 79739f44 | typed
+Yes
+
+## q-4b0276 | 2026-12-11T09:12:25Z | session d8e7b40a | typed
+B and note the mistakes for review at close of session
+
+## q-60b68d | 2026-12-11T09:18:53Z | session d8e7b40a | typed
+Y
+
+## q-c6e22f | 2026-12-11T09:40:55Z | session d8e7b40a | typed
+Why do we need a new plan? Where is my short actionable decisions ?
+
+## q-3b7e7d | 2026-12-11T09:41:14Z | session d8e7b40a | typed
+2
+
+## q-d645e1 | 2026-12-11T09:43:59Z | session d8e7b40a | typed
+Y
+
+## Change since dd39602 (HEAD 3d6487c)
+```
+.scratch/dip-valleys/measure.py                    |   87 ++
+ .scratch/dip-valleys/out/dips_try1_contours.png    |    3 +
+ .scratch/dip-valleys/out/dips_try1_highlight.png   |    3 +
+ .../dip-valleys/out/dips_try1_orientation.json     |  126 ++
+ .scratch/dip-valleys/out/dips_try1_plain.png       |    3 +
+ .scratch/dip-valleys/out/dips_try2_contours.png    |    3 +
+ .scratch/dip-valleys/out/dips_try2_highlight.png   |    3 +
+ .../dip-valleys/out/dips_try2_orientation.json     |  126 ++
+ .scratch/dip-valleys/out/dips_try2_plain.png       |    3 +
+ .scratch/dip-valleys/out/try1/measure.json         |   95 ++
+ .scratch/dip-valleys/out/try1/read.json            |  238 ++++
+ .scratch/dip-valleys/out/try2/measure.json         |   95 ++
+ .scratch/dip-valleys/out/try2/read.json            |  222 ++++
+ .scratch/dip-valleys/out/valleys.json              |  126 ++
+ .scratch/dip-valleys/read_built.py                 |   22 +
+ .scratch/dip-valleys/review/brief-claim-1.md       | 1292 ++++++++++++++++++++
+ .scratch/dip-valleys/run.py                        |   78 ++
+ Tools/pgen/COMPOSITION.md                          |    2 +
+ Tools/pgen/__init__.py                             |   11 +-
+ Tools/pgen/dips.py                                 |   60 +
+ Tools/pgen/streams.py                              |    1 +
+ Tools/pgen/test_items.py                           |   41 +-
+ 22 files changed, 2619 insertions(+), 21 deletions(-)
+```
+New untracked files:
+.claude/go-ahead/2026-12-10-rule-reject.md
+.claude/go-ahead/2026-12-11-pgen-env.md
+.scratch/apron-fit/out/rows.json
+.scratch/apron-fit/review/brief-claim-3.md
+.scratch/apron-fit/review/words.md
+.scratch/apron-fit/review/words.md.json
+.scratch/clean-harness/assets/08-brief-check.md
+.scratch/clean-harness/assets/recommendations.md
+.scratch/clean-harness/issues/17-reddit-and-talk-ideas.md
+.scratch/compare-sheet/review/words.md
+.scratch/compare-sheet/review/words.md.json
+.scratch/composition-rule/words.md
+.scratch/composition-rule/words.md.json
+.scratch/crest-line/out/try4_saved/seed101.json
+.scratch/crest-line/out/try4_saved/seed101.npz
+.scratch/crest-line/out/try4_saved/seed202.json
+.scratch/crest-line/out/try4_saved/seed202.npz
+.scratch/crest-line/out/try4_saved/seed303.json
+.scratch/crest-line/out/try4_saved/seed303.npz
+.scratch/crest-line/out/try4_saved/seed42.json
+.scratch/crest-line/out/try4_saved/seed42.npz
+.scratch/crest-split/out/split/seed101.json
+.scratch/crest-split/out/split/seed101.npz
+.scratch/crest-split/out/split/seed202.json
+.scratch/crest-split/out/split/seed202.npz
+.scratch/crest-split/out/split/seed303.json
+.scratch/crest-split/out/split/seed303.npz
+.scratch/crest-split/out/split/seed42.json
+.scratch/crest-split/out/split/seed42.npz
+.scratch/crest-split/out/try4/seed101.npz
+.scratch/crest-split/out/try4/seed202.npz
+.scratch/crest-split/out/try4/seed303.npz
+.scratch/crest-split/out/try4/seed42.npz
+.scratch/crest-split/out/zoom303.png
+.scratch/crest-split/review/words.md
+.scratch/crest-split/review/words.md.json
+.scratch/dip-valleys/out/try1/seed101.json
+.scratch/dip-valleys/out/try1/seed101.npz
+.scratch/dip-valleys/out/try1/seed202.json
+.scratch/dip-valleys/out/try1/seed202.npz
+.scratch/dip-valleys/out/try1/seed303.json
+.scratch/dip-valleys/out/try1/seed303.npz
+.scratch/dip-valleys/out/try1/seed42.json
+.scratch/dip-valleys/out/try1/seed42.npz
+.scratch/dip-valleys/out/try2/seed101.json
+.scratch/dip-valleys/out/try2/seed101.npz
+.scratch/dip-valleys/out/try2/seed202.json
+.scratch/dip-valleys/out/try2/seed202.npz
+.scratch/dip-valleys/out/try2/seed303.json
+.scratch/dip-valleys/out/try2/seed303.npz
+.scratch/dip-valleys/out/try2/seed42.json
+.scratch/dip-valleys/out/try2/seed42.npz
+.scratch/dip-valleys/review/words.md
+.scratch/dip-valleys/review/words.md.json
+.scratch/valley-line/out/apron1/seed101.json
+.scratch/valley-line/out/apron1/seed101.npz
+.scratch/valley-line/out/apron1/seed202.json
+.scratch/valley-line/out/apron1/seed202.npz
+.scratch/valley-line/out/apron1/seed303.json
+.scratch/valley-line/out/apron1/seed303.npz
+.scratch/valley-line/out/apron1/seed42.json
+.scratch/valley-line/out/apron1/seed42.npz
+.scratch/valley-line/out/apron2/seed101.json
+.scratch/valley-line/out/apron2/seed101.npz
+.scratch/valley-line/out/apron2/seed202.json
+.scratch/valley-line/out/apron2/seed202.npz
+.scratch/valley-line/out/apron2/seed303.json
+.scratch/valley-line/out/apron2/seed303.npz
+.scratch/valley-line/out/apron2/seed42.json
+.scratch/valley-line/out/apron2/seed42.npz
+.scratch/valley-line/out/apron3/seed101.json
+.scratch/valley-line/out/apron3/seed101.npz
+.scratch/valley-line/out/apron3/seed202.json
+.scratch/valley-line/out/apron3/seed202.npz
+.scratch/valley-line/out/apron3/seed303.json
+.scratch/valley-line/out/apron3/seed303.npz
+.scratch/valley-line/out/apron3/seed42.json
+.scratch/valley-line/out/apron3/seed42.npz
+.scratch/valley-line/out/try1/seed101.json
+.scratch/valley-line/out/try1/seed101.npz
+.scratch/valley-line/out/try1/seed202.json
+.scratch/valley-line/out/try1/seed202.npz
+.scratch/valley-line/out/try1/seed303.json
+.scratch/valley-line/out/try1/seed303.npz
+.scratch/valley-line/out/try1/seed42.json
+.scratch/valley-line/out/try1/seed42.npz
+.scratch/valley-line/out/try2/seed101.json
+.scratch/valley-line/out/try2/seed101.npz
+.scratch/valley-line/out/try2/seed202.json
+.scratch/valley-line/out/try2/seed202.npz
+.scratch/valley-line/out/try2/seed303.json
+.scratch/valley-line/out/try2/seed303.npz
+.scratch/valley-line/out/try2/seed42.json
+.scratch/valley-line/out/try2/seed42.npz
+.scratch/valley-line/out/try3/seed101.json
+.scratch/valley-line/out/try3/seed101.npz
+.scratch/valley-line/out/try3/seed202.json
+.scratch/valley-line/out/try3/seed202.npz
+.scratch/valley-line/out/try3/seed303.json
+.scratch/valley-line/out/try3/seed303.npz
+.scratch/valley-line/out/try3/seed42.json
+.scratch/valley-line/out/try3/seed42.npz
+.scratch/valley-line/review/words.md
+.scratch/valley-line/review/words.md.json
+Resources/Docs/Explainers/clean-harness-08-at-a-glance.md
+Resources/Docs/Handoff/process-review-2026-12-08-ai-gamedev-reddit.md
+Resources/Docs/Handoff/process-review-2026-12-08-spec-driven-development.md
+Resources/Docs/Handoff/process-review-2026-12-10-claude-md-rules.md
+Resources/Docs/Handoff/skill-adoption-2026-12-08.md
+Resources/Docs/Handoff/skill-adoption-2026-12-08/terrain-measures-draft-SKILL.md
+Resources/Docs/Handoff/skill-adoption-2026-12-08/test-design-and-verdicts.md
+Resources/Docs/Handoff/skill-adoption-2026-12-08/test-run-measure.py
+Resources/Docs/Handoff/skill-adoption-2026-12-08/test-run-result.md
+Resources/Docs/Visuals/clean-harness-06-checks.svg
+Resources/Docs/Visuals/clean-harness-08-loop.svg
+Resources/Docs/Visuals/clean-harness-08-where.svg
+
+```diff
+diff --git a/.scratch/dip-valleys/measure.py b/.scratch/dip-valleys/measure.py
+new file mode 100644
+index 0000000..3e5a8c5
+--- /dev/null
++++ b/.scratch/dip-valleys/measure.py
+@@ -0,0 +1,87 @@
++"""Dip-slope valleys on C3 (and C5), read-only. 20 m panels from Tools/compare (north up).
++Method (04's check c, extended): along lines parallel to the crest at 200, 400, ... 1400 m west of
++it, the profile along y (blur sigma 40 m, minus a 1 km running mean); valleys = minima that are the
++lowest point within +-150 m and at least 10 m below the lower flanking maximum. Minima are linked
++across offsets when within 160 m in y, giving each valley's length (west from the crest), its
++splay (change of y per km west, i.e. its bearing off due west), its depth and width at 600 m.
++Run from Tools/: .venv/Scripts/python.exe ../.scratch/dip-valleys/measure.py  -> out/valleys.json"""
++import json
++import sys
++from pathlib import Path
++
++import numpy as np
++
++sys.path.insert(0, str(Path.cwd()))
++from compare.sheet import blur, crest_line, load_real  # noqa: E402
++
++OUT = Path(__file__).resolve().parent / "out"
++C = 20.0
++OFFS = list(range(200, 1601, 200))
++
++
++def minima(prof):
++    found = []
++    for i in range(8, len(prof) - 8):
++        w = prof[max(0, i - 8): i + 9]
++        if prof[i] != w.min():
++            continue
++        left, right = prof[:i], prof[i + 1:]
++        lo = max(0, i - 40)
++        lm, rm = prof[lo:i].max() if i > lo else prof[i], prof[i + 1:i + 41].max() if i + 1 < len(prof) else prof[i]
++        depth = min(lm, rm) - prof[i]
++        if depth >= 10:
++            li = lo + int(np.argmax(prof[lo:i])); ri = i + 1 + int(np.argmax(prof[i + 1:i + 41]))
++            found.append((i, depth, (ri - li) * C))
++    return found
++
++
++def read(z):
++    """The valleys on one 20 m panel (200 x 200, row 0 north), crest found by 04's tracker."""
++    zb = blur(z, 2.0)
++    cf = crest_line(z)  # crest column per row
++    rows = np.arange(z.shape[0])
++    per = {}
++    for off in OFFS:
++        cols = np.clip(np.round(cf - off / C).astype(int), 0, z.shape[1] - 1)
++        ok = (cf - off / C) >= 0
++        prof = zb[rows, cols]
++        k = 50
++        trend = np.convolve(np.pad(prof, k, mode="edge"), np.ones(2 * k + 1) / (2 * k + 1), mode="valid")
++        p = prof - trend
++        per[off] = [(r, d, w) for r, d, w in minima(p) if ok[r]]
++    # link across offsets starting from 200 m
++    valleys = []
++    for r0, d0, w0 in per[OFFS[0]] + per[OFFS[1]]:
++        if any(abs(v["rows"][0] - r0) < 8 for v in valleys):
++            continue
++        track = [(OFFS[0] if (r0, d0, w0) in per[OFFS[0]] else OFFS[1], r0, d0, w0)]
++        for off in OFFS[OFFS.index(track[0][0]) + 1:]:
++            cand = [m for m in per[off] if abs(m[0] - track[-1][1]) * C <= 160]
++            if not cand:
++                break
++            m = min(cand, key=lambda m: abs(m[0] - track[-1][1]))
++            track.append((off, *m))
++        if len(track) < 2:
++            continue
++        offs = np.array([t[0] for t in track]); ys = (z.shape[0] - np.array([t[1] for t in track]) - 0.5) * C
++        splay = np.polyfit(offs, ys, 1)[0] * 1000 if len(track) > 2 else float((ys[-1] - ys[0]) / (offs[-1] - offs[0]) * 1000)
++        at600 = [t for t in track if t[0] == 600]
++        valleys.append({"y_head_m": round(float(ys[0])), "rows": [int(t[1]) for t in track],
++                        "length_m": int(offs[-1] - track[0][0] + 200), "splay_m_per_km": round(float(splay)),
++                        "depth_m": round(float(at600[0][2] if at600 else track[0][2]), 1),
++                        "width_m": round(float(at600[0][3] if at600 else track[0][3]))})
++    valleys.sort(key=lambda v: v["y_head_m"])
++    ys = np.array([v["y_head_m"] for v in valleys])
++    return {"count": len(valleys), "valleys": [{k: v for k, v in x.items() if k != "rows"} for x in valleys],
++                 "spacing_m": np.diff(ys).round().tolist(),
++                 "length_m_p10_50_90": np.percentile([v["length_m"] for v in valleys], [10, 50, 90]).round().tolist(),
++                 "depth_m_p10_50_90": np.percentile([v["depth_m"] for v in valleys], [10, 50, 90]).round(1).tolist(),
++                 "width_m_p10_50_90": np.percentile([v["width_m"] for v in valleys], [10, 50, 90]).round().tolist(),
++                 "splay_m_per_km_p10_50_90": np.percentile([v["splay_m_per_km"] for v in valleys], [10, 50, 90]).round().tolist()}
++
++
++if __name__ == "__main__":
++    res = {name: read(z) for name, z in load_real().items()}
++    (OUT / "valleys.json").write_text(json.dumps(res, indent=1))
++    for n, r in res.items():
++        print(n, {k: v for k, v in r.items() if k != "valleys"})
+diff --git a/.scratch/dip-valleys/out/dips_try1_contours.png b/.scratch/dip-valleys/out/dips_try1_contours.png
+new file mode 100644
+index 0000000..28ffbae
+--- /dev/null
++++ b/.scratch/dip-valleys/out/dips_try1_contours.png
+@@ -0,0 +1,3 @@
++version https://git-lfs.github.com/spec/v1
++oid sha256:cc8484f3148a338adf4cb03c736fbd29022bcabf9f0b01ae9358a6fda484863a
++size 280440
+diff --git a/.scratch/dip-valleys/out/dips_try1_highlight.png b/.scratch/dip-valleys/out/dips_try1_highlight.png
+new file mode 100644
+index 0000000..4b85d09
+--- /dev/null
++++ b/.scratch/dip-valleys/out/dips_try1_highlight.png
+@@ -0,0 +1,3 @@
++version https://git-lfs.github.com/spec/v1
++oid sha256:b03a0e4c0af0991f5bb589e38667e1dc373f31d1a4eb886c2daf86c99ee61796
++size 896829
+diff --git a/.scratch/dip-valleys/out/dips_try1_orientation.json b/.scratch/dip-valleys/out/dips_try1_orientation.json
+new file mode 100644
+index 0000000..b67ddae
+--- /dev/null
++++ b/.scratch/dip-valleys/out/dips_try1_orientation.json
+@@ -0,0 +1,126 @@
++{
++ "stamp": "repo dd39602; old run1 85fb800428; new 27b2a2dc67; 20 m block mean, light NW 45 deg",
++ "orientation_ok": true,
++ "panels": {
++  "C3": {
++   "summit_y_m": 3450,
++   "summit_m": 913,
++   "crest_north_third_m": 815,
++   "crest_south_third_m": 530,
++   "crest_mean_x_m": 1190,
++   "summit_in_north": true,
++   "crest_in_west_half": true,
++   "ok": true,
++   "peaks": 6,
++   "saddles": 7
++  },
++  "C5": {
++   "summit_y_m": 1330,
++   "summit_m": 989,
++   "crest_north_third_m": 822,
++   "crest_south_third_m": 898,
++   "crest_mean_x_m": 2287,
++   "summit_in_north": false,
++   "crest_in_west_half": false,
++   "ok": "report only: real ground from the same DEM array as C3",
++   "peaks": 6,
++   "saddles": 4
++  },
++  "Old 42": {
++   "summit_y_m": 3930,
++   "summit_m": 916,
++   "crest_north_third_m": 804,
++   "crest_south_third_m": 506,
++   "crest_mean_x_m": 1268,
++   "summit_in_north": true,
++   "crest_in_west_half": true,
++   "ok": true,
++   "peaks": 4,
++   "saddles": 6
++  },
++  "Old 101": {
++   "summit_y_m": 3990,
++   "summit_m": 913,
++   "crest_north_third_m": 772,
++   "crest_south_third_m": 507,
++   "crest_mean_x_m": 1440,
++   "summit_in_north": true,
++   "crest_in_west_half": true,
++   "ok": true,
++   "peaks": 6,
++   "saddles": 6
++  },
++  "Old 202": {
++   "summit_y_m": 3970,
++   "summit_m": 896,
++   "crest_north_third_m": 773,
++   "crest_south_third_m": 512,
++   "crest_mean_x_m": 1269,
++   "summit_in_north": true,
++   "crest_in_west_half": true,
++   "ok": true,
++   "peaks": 5,
++   "saddles": 6
++  },
++  "Old 303": {
++   "summit_y_m": 3950,
++   "summit_m": 881,
++   "crest_north_third_m": 793,
++   "crest_south_third_m": 510,
++   "crest_mean_x_m": 1335,
++   "summit_in_north": true,
++   "crest_in_west_half": true,
++   "ok": true,
++   "peaks": 5,
++   "saddles": 6
++  },
++  "New 42": {
++   "summit_y_m": 2910,
++   "summit_m": 984,
++   "crest_north_third_m": 848,
++   "crest_south_third_m": 532,
++   "crest_mean_x_m": 1503,
++   "summit_in_north": true,
++   "crest_in_west_half": true,
++   "ok": true,
++   "peaks": 5,
++   "saddles": 6
++  },
++  "New 101": {
++   "summit_y_m": 2750,
++   "summit_m": 936,
++   "crest_north_third_m": 747,
++   "crest_south_third_m": 627,
++   "crest_mean_x_m": 1114,
++   "summit_in_north": true,
++   "crest_in_west_half": true,
++   "ok": true,
++   "peaks": 3,
++   "saddles": 4
++  },
++  "New 202": {
++   "summit_y_m": 3230,
++   "summit_m": 889,
++   "crest_north_third_m": 804,
++   "crest_south_third_m": 562,
++   "crest_mean_x_m": 1626,
++   "summit_in_north": true,
++   "crest_in_west_half": true,
++   "ok": true,
++   "peaks": 8,
++   "saddles": 4
++  },
++  "New 303": {
++   "summit_y_m": 3310,
++   "summit_m": 908,
++   "crest_north_third_m": 820,
++   "crest_south_third_m": 605,
++   "crest_mean_x_m": 1494,
++   "summit_in_north": true,
++   "crest_in_west_half": true,
++   "ok": true,
++   "peaks": 4,
++   "saddles": 3
++  }
++ }
++}
+diff --git a/.scratch/dip-valleys/out/dips_try1_plain.png b/.scratch/dip-valleys/out/dips_try1_plain.png
+new file mode 100644
+index 0000000..cce6fce
+--- /dev/null
++++ b/.scratch/dip-valleys/out/dips_try1_plain.png
+@@ -0,0 +1,3 @@
++version https://git-lfs.github.com/spec/v1
++oid sha256:7d4d872cc0f522ded82bd2c18168ad33d83f0ec09cb42dd11a08bdbbed715cad
++size 860821
+diff --git a/.scratch/dip-valleys/out/dips_try2_contours.png b/.scratch/dip-valleys/out/dips_try2_contours.png
+new file mode 100644
+index 0000000..9df26c4
+--- /dev/null
++++ b/.scratch/dip-valleys/out/dips_try2_contours.png
+@@ -0,0 +1,3 @@
++version https://git-lfs.github.com/spec/v1
++oid sha256:db28aaa77edee6f14ba0487f083130d7264f9b16c2a44e21a696f1c2f00011b6
++size 282754
+diff --git a/.scratch/dip-valleys/out/dips_try2_highlight.png b/.scratch/dip-valleys/out/dips_try2_highlight.png
+new file mode 100644
+index 0000000..ba7f529
+--- /dev/null
++++ b/.scratch/dip-valleys/out/dips_try2_highlight.png
+@@ -0,0 +1,3 @@
++version https://git-lfs.github.com/spec/v1
++oid sha256:eaad279637f6d4ad67e35a54047488feecc758e723aaae65fe33da7faca46f38
++size 899731
+diff --git a/.scratch/dip-valleys/out/dips_try2_orientation.json b/.scratch/dip-valleys/out/dips_try2_orientation.json
+new file mode 100644
+index 0000000..4a90850
+--- /dev/null
++++ b/.scratch/dip-valleys/out/dips_try2_orientation.json
+@@ -0,0 +1,126 @@
++{
++ "stamp": "repo 4d6d7a6; old run1 85fb800428; new 7be8cc09db; 20 m block mean, light NW 45 deg",
++ "orientation_ok": true,
++ "panels": {
++  "C3": {
++   "summit_y_m": 3450,
++   "summit_m": 913,
++   "crest_north_third_m": 815,
++   "crest_south_third_m": 530,
++   "crest_mean_x_m": 1190,
++   "summit_in_north": true,
++   "crest_in_west_half": true,
++   "ok": true,
++   "peaks": 6,
++   "saddles": 7
++  },
++  "C5": {
++   "summit_y_m": 1330,
++   "summit_m": 989,
++   "crest_north_third_m": 822,
++   "crest_south_third_m": 898,
++   "crest_mean_x_m": 2287,
++   "summit_in_north": false,
++   "crest_in_west_half": false,
++   "ok": "report only: real ground from the same DEM array as C3",
++   "peaks": 6,
++   "saddles": 4
++  },
++  "Old 42": {
++   "summit_y_m": 3930,
++   "summit_m": 916,
++   "crest_north_third_m": 804,
++   "crest_south_third_m": 506,
++   "crest_mean_x_m": 1268,
++   "summit_in_north": true,
++   "crest_in_west_half": true,
++   "ok": true,
++   "peaks": 4,
++   "saddles": 6
++  },
++  "Old 101": {
++   "summit_y_m": 3990,
++   "summit_m": 913,
++   "crest_north_third_m": 772,
++   "crest_south_third_m": 507,
++   "crest_mean_x_m": 1440,
++   "summit_in_north": true,
++   "crest_in_west_half": true,
++   "ok": true,
++   "peaks": 6,
++   "saddles": 6
++  },
++  "Old 202": {
++   "summit_y_m": 3970,
++   "summit_m": 896,
++   "crest_north_third_m": 773,
++   "crest_south_third_m": 512,
++   "crest_mean_x_m": 1269,
++   "summit_in_north": true,
++   "crest_in_west_half": true,
++   "ok": true,
++   "peaks": 5,
++   "saddles": 6
++  },
++  "Old 303": {
++   "summit_y_m": 3950,
++   "summit_m": 881,
++   "crest_north_third_m": 793,
++   "crest_south_third_m": 510,
++   "crest_mean_x_m": 1335,
++   "summit_in_north": true,
++   "crest_in_west_half": true,
++   "ok": true,
++   "peaks": 5,
++   "saddles": 6
++  },
++  "New 42": {
++   "summit_y_m": 2910,
++   "summit_m": 984,
++   "crest_north_third_m": 848,
++   "crest_south_third_m": 532,
++   "crest_mean_x_m": 1504,
++   "summit_in_north": true,
++   "crest_in_west_half": true,
++   "ok": true,
++   "peaks": 5,
++   "saddles": 6
++  },
++  "New 101": {
++   "summit_y_m": 2750,
++   "summit_m": 936,
++   "crest_north_third_m": 747,
++   "crest_south_third_m": 627,
++   "crest_mean_x_m": 1115,
++   "summit_in_north": true,
++   "crest_in_west_half": true,
++   "ok": true,
++   "peaks": 3,
++   "saddles": 4
++  },
++  "New 202": {
++   "summit_y_m": 3230,
++   "summit_m": 889,
++   "crest_north_third_m": 804,
++   "crest_south_third_m": 562,
++   "crest_mean_x_m": 1627,
++   "summit_in_north": true,
++   "crest_in_west_half": true,
++   "ok": true,
++   "peaks": 8,
++   "saddles": 4
++  },
++  "New 303": {
++   "summit_y_m": 3310,
++   "summit_m": 908,
++   "crest_north_third_m": 820,
++   "crest_south_third_m": 605,
++   "crest_mean_x_m": 1495,
++   "summit_in_north": true,
++   "crest_in_west_half": true,
++   "ok": true,
++   "peaks": 4,
++   "saddles": 3
++  }
++ }
++}
+diff --git a/.scratch/dip-valleys/out/dips_try2_plain.png b/.scratch/dip-valleys/out/dips_try2_plain.png
+new file mode 100644
+index 0000000..4d9609d
+--- /dev/null
++++ b/.scratch/dip-valleys/out/dips_try2_plain.png
+@@ -0,0 +1,3 @@
++version https://git-lfs.github.com/spec/v1
++oid sha256:69638543e9348bfa88add9901355908a184fb818869ba58370f2c8bc1655e496
++size 863800
+diff --git a/.scratch/dip-valleys/out/try1/measure.json b/.scratch/dip-valleys/out/try1/measure.json
+new file mode 100644
+index 0000000..b128291
+--- /dev/null
++++ b/.scratch/dip-valleys/out/try1/measure.json
+@@ -0,0 +1,95 @@
++{
++ "42": {
++  "heads_y": [
++   16.0,
++   594.0,
++   1148.0,
++   1680.0,
++   2496.0,
++   3250.0,
++   3700.0
++  ],
++  "deepest_cut_m": 53.9,
++  "pit_max_m_with": 0.0,
++  "pit_max_m_without": 0.0,
++  "pit_area_over_1m_ha_with": 0.0,
++  "pit_area_over_1m_ha_without": 0.0,
++  "pit_max_m_dips_on_plane": 0.0,
++  "valleys_600m_west_y": [
++   3690.0,
++   2870.0,
++   2290.0,
++   1110.0,
++   150.0
++  ],
++  "spacing_cv": 0.25
++ },
++ "101": {
++  "heads_y": [
++   -350.0,
++   301.0,
++   1165.0,
++   1896.0,
++   2515.0,
++   3028.0,
++   3724.0
++  ],
++  "deepest_cut_m": 41.8,
++  "pit_max_m_with": 0.0,
++  "pit_max_m_without": 0.0,
++  "pit_area_over_1m_ha_with": 0.0,
++  "pit_area_over_1m_ha_without": 0.0,
++  "pit_max_m_dips_on_plane": 0.0,
++  "valleys_600m_west_y": [
++   3590.0,
++   2590.0,
++   2250.0,
++   1410.0
++  ],
++  "spacing_cv": 0.39
++ },
++ "202": {
++  "heads_y": [
++   57.0,
++   649.0,
++   1462.0,
++   2299.0,
++   2876.0,
++   3409.0,
++   3737.0
++  ],
++  "deepest_cut_m": 45.4,
++  "pit_max_m_with": 0.0,
++  "pit_max_m_without": 0.0,
++  "pit_area_over_1m_ha_with": 0.0,
++  "pit_area_over_1m_ha_without": 0.0,
++  "pit_max_m_dips_on_plane": 0.0,
++  "valleys_600m_west_y": [
++   2850.0,
++   1590.0,
++   690.0
++  ],
++  "spacing_cv": null
++ },
++ "303": {
++  "heads_y": [
++   30.0,
++   746.0,
++   1580.0,
++   2739.0,
++   4006.0
++  ],
++  "deepest_cut_m": 56.8,
++  "pit_max_m_with": 0.0,
++  "pit_max_m_without": 0.0,
++  "pit_area_over_1m_ha_with": 0.0,
++  "pit_area_over_1m_ha_without": 0.0,
++  "pit_max_m_dips_on_plane": 0.0,
++  "valleys_600m_west_y": [
++   2970.0,
++   1490.0,
++   550.0
++  ],
++  "spacing_cv": null
++ }
++}
+\ No newline at end of file
+diff --git a/.scratch/dip-valleys/out/try1/read.json b/.scratch/dip-valleys/out/try1/read.json
+new file mode 100644
+index 0000000..6bfc05d
+--- /dev/null
++++ b/.scratch/dip-valleys/out/try1/read.json
+@@ -0,0 +1,238 @@
++{
++ "42": {
++  "count": 4,
++  "valleys": [
++   {
++    "y_head_m": 1150,
++    "length_m": 1400,
++    "splay_m_per_km": -39,
++    "depth_m": 28.7,
++    "width_m": 1460
++   },
++   {
++    "y_head_m": 1970,
++    "length_m": 1400,
++    "splay_m_per_km": 318,
++    "depth_m": 31.3,
++    "width_m": 660
++   },
++   {
++    "y_head_m": 2610,
++    "length_m": 1200,
++    "splay_m_per_km": 0,
++    "depth_m": 18.5,
++    "width_m": 560
++   },
++   {
++    "y_head_m": 3570,
++    "length_m": 800,
++    "splay_m_per_km": 270,
++    "depth_m": 12.1,
++    "width_m": 1040
++   }
++  ],
++  "spacing_m": [
++   820,
++   640,
++   960
++  ],
++  "length_m_p10_50_90": [
++   920.0,
++   1300.0,
++   1400.0
++  ],
++  "depth_m_p10_50_90": [
++   14.0,
++   23.6,
++   30.5
++  ],
++  "width_m_p10_50_90": [
++   590.0,
++   850.0,
++   1334.0
++  ],
++  "splay_m_per_km_p10_50_90": [
++   -27.0,
++   135.0,
++   304.0
++  ],
++  "spacing_cv": 0.16
++ },
++ "101": {
++  "count": 4,
++  "valleys": [
++   {
++    "y_head_m": 1210,
++    "length_m": 1000,
++    "splay_m_per_km": 250,
++    "depth_m": 26.0,
++    "width_m": 1160
++   },
++   {
++    "y_head_m": 1890,
++    "length_m": 1000,
++    "splay_m_per_km": 200,
++    "depth_m": 21.6,
++    "width_m": 1000
++   },
++   {
++    "y_head_m": 2050,
++    "length_m": 800,
++    "splay_m_per_km": 60,
++    "depth_m": 21.6,
++    "width_m": 1000
++   },
++   {
++    "y_head_m": 3670,
++    "length_m": 1200,
++    "splay_m_per_km": -91,
++    "depth_m": 25.4,
++    "width_m": 1120
++   }
++  ],
++  "spacing_m": [
++   680,
++   160,
++   1620
++  ],
++  "length_m_p10_50_90": [
++   860.0,
++   1000.0,
++   1140.0
++  ],
++  "depth_m_p10_50_90": [
++   21.6,
++   23.5,
++   25.8
++  ],
++  "width_m_p10_50_90": [
++   1000.0,
++   1060.0,
++   1148.0
++  ],
++  "splay_m_per_km_p10_50_90": [
++   -46.0,
++   130.0,
++   235.0
++  ],
++  "spacing_cv": 0.74
++ },
++ "202": {
++  "count": 5,
++  "valleys": [
++   {
++    "y_head_m": 410,
++    "length_m": 600,
++    "splay_m_per_km": 50,
++    "depth_m": 29.3,
++    "width_m": 1080
++   },
++   {
++    "y_head_m": 630,
++    "length_m": 1000,
++    "splay_m_per_km": 0,
++    "depth_m": 21.9,
++    "width_m": 1080
++   },
++   {
++    "y_head_m": 1410,
++    "length_m": 1400,
++    "splay_m_per_km": 296,
++    "depth_m": 32.4,
++    "width_m": 1020
++   },
++   {
++    "y_head_m": 2350,
++    "length_m": 800,
++    "splay_m_per_km": 250,
++    "depth_m": 23.5,
++    "width_m": 1160
++   },
++   {
++    "y_head_m": 2750,
++    "length_m": 1600,
++    "splay_m_per_km": -67,
++    "depth_m": 27.0,
++    "width_m": 1160
++   }
++  ],
++  "spacing_m": [
++   220,
++   780,
++   940,
++   400
++  ],
++  "length_m_p10_50_90": [
++   680.0,
++   1000.0,
++   1520.0
++  ],
++  "depth_m_p10_50_90": [
++   22.5,
++   27.0,
++   31.2
++  ],
++  "width_m_p10_50_90": [
++   1044.0,
++   1080.0,
++   1160.0
++  ],
++  "splay_m_per_km_p10_50_90": [
++   -40.0,
++   50.0,
++   278.0
++  ],
++  "spacing_cv": 0.49
++ },
++ "303": {
++  "count": 3,
++  "valleys": [
++   {
++    "y_head_m": 630,
++    "length_m": 1200,
++    "splay_m_per_km": -17,
++    "depth_m": 41.0,
++    "width_m": 1000
++   },
++   {
++    "y_head_m": 1530,
++    "length_m": 1400,
++    "splay_m_per_km": 143,
++    "depth_m": 42.5,
++    "width_m": 1240
++   },
++   {
++    "y_head_m": 2690,
++    "length_m": 600,
++    "splay_m_per_km": 250,
++    "depth_m": 16.0,
++    "width_m": 920
++   }
++  ],
++  "spacing_m": [
++   900,
++   1160
++  ],
++  "length_m_p10_50_90": [
++   720.0,
++   1200.0,
++   1360.0
++  ],
++  "depth_m_p10_50_90": [
++   21.0,
++   41.0,
++   42.2
++  ],
++  "width_m_p10_50_90": [
++   936.0,
++   1000.0,
++   1192.0
++  ],
++  "splay_m_per_km_p10_50_90": [
++   15.0,
++   143.0,
++   229.0
++  ],
++  "spacing_cv": 0.13
++ }
++}
+\ No newline at end of file
+diff --git a/.scratch/dip-valleys/out/try2/measure.json b/.scratch/dip-valleys/out/try2/measure.json
+new file mode 100644
+index 0000000..b128291
+--- /dev/null
++++ b/.scratch/dip-valleys/out/try2/measure.json
+@@ -0,0 +1,95 @@
++{
++ "42": {
++  "heads_y": [
++   16.0,
++   594.0,
++   1148.0,
++   1680.0,
++   2496.0,
++   3250.0,
++   3700.0
++  ],
++  "deepest_cut_m": 53.9,
++  "pit_max_m_with": 0.0,
++  "pit_max_m_without": 0.0,
++  "pit_area_over_1m_ha_with": 0.0,
++  "pit_area_over_1m_ha_without": 0.0,
++  "pit_max_m_dips_on_plane": 0.0,
++  "valleys_600m_west_y": [
++   3690.0,
++   2870.0,
++   2290.0,
++   1110.0,
++   150.0
++  ],
++  "spacing_cv": 0.25
++ },
++ "101": {
++  "heads_y": [
++   -350.0,
++   301.0,
++   1165.0,
++   1896.0,
++   2515.0,
++   3028.0,
++   3724.0
++  ],
++  "deepest_cut_m": 41.8,
++  "pit_max_m_with": 0.0,
++  "pit_max_m_without": 0.0,
++  "pit_area_over_1m_ha_with": 0.0,
++  "pit_area_over_1m_ha_without": 0.0,
++  "pit_max_m_dips_on_plane": 0.0,
++  "valleys_600m_west_y": [
++   3590.0,
++   2590.0,
++   2250.0,
++   1410.0
++  ],
++  "spacing_cv": 0.39
++ },
++ "202": {
++  "heads_y": [
++   57.0,
++   649.0,
++   1462.0,
++   2299.0,
++   2876.0,
++   3409.0,
++   3737.0
++  ],
++  "deepest_cut_m": 45.4,
++  "pit_max_m_with": 0.0,
++  "pit_max_m_without": 0.0,
++  "pit_area_over_1m_ha_with": 0.0,
++  "pit_area_over_1m_ha_without": 0.0,
++  "pit_max_m_dips_on_plane": 0.0,
++  "valleys_600m_west_y": [
++   2850.0,
++   1590.0,
++   690.0
++  ],
++  "spacing_cv": null
++ },
++ "303": {
++  "heads_y": [
++   30.0,
++   746.0,
++   1580.0,
++   2739.0,
++   4006.0
++  ],
++  "deepest_cut_m": 56.8,
++  "pit_max_m_with": 0.0,
++  "pit_max_m_without": 0.0,
++  "pit_area_over_1m_ha_with": 0.0,
++  "pit_area_over_1m_ha_without": 0.0,
++  "pit_max_m_dips_on_plane": 0.0,
++  "valleys_600m_west_y": [
++   2970.0,
++   1490.0,
++   550.0
++  ],
++  "spacing_cv": null
++ }
++}
+\ No newline at end of file
+diff --git a/.scratch/dip-valleys/out/try2/read.json b/.scratch/dip-valleys/out/try2/read.json
+new file mode 100644
+index 0000000..5f48a47
+--- /dev/null
++++ b/.scratch/dip-valleys/out/try2/read.json
+@@ -0,0 +1,222 @@
++{
++ "42": {
++  "count": 4,
++  "valleys": [
++   {
++    "y_head_m": 590,
++    "length_m": 400,
++    "splay_m_per_km": -200,
++    "depth_m": 14.5,
++    "width_m": 640
++   },
++   {
++    "y_head_m": 1150,
++    "length_m": 1400,
++    "splay_m_per_km": 168,
++    "depth_m": 33.9,
++    "width_m": 1100
++   },
++   {
++    "y_head_m": 2630,
++    "length_m": 1200,
++    "splay_m_per_km": 303,
++    "depth_m": 18.8,
++    "width_m": 500
++   },
++   {
++    "y_head_m": 3670,
++    "length_m": 600,
++    "splay_m_per_km": 50,
++    "depth_m": 14.8,
++    "width_m": 920
++   }
++  ],
++  "spacing_m": [
++   560,
++   1480,
++   1040
++  ],
++  "length_m_p10_50_90": [
++   460.0,
++   900.0,
++   1340.0
++  ],
++  "depth_m_p10_50_90": [
++   14.6,
++   16.8,
++   29.4
++  ],
++  "width_m_p10_50_90": [
++   542.0,
++   780.0,
++   1046.0
++  ],
++  "splay_m_per_km_p10_50_90": [
++   -125.0,
++   109.0,
++   262.0
++  ],
++  "spacing_cv": 0.37
++ },
++ "101": {
++  "count": 3,
++  "valleys": [
++   {
++    "y_head_m": 1190,
++    "length_m": 1000,
++    "splay_m_per_km": 520,
++    "depth_m": 31.3,
++    "width_m": 1160
++   },
++   {
++    "y_head_m": 2050,
++    "length_m": 1000,
++    "splay_m_per_km": 410,
++    "depth_m": 33.7,
++    "width_m": 1080
++   },
++   {
++    "y_head_m": 3650,
++    "length_m": 1200,
++    "splay_m_per_km": 83,
++    "depth_m": 30.4,
++    "width_m": 1060
++   }
++  ],
++  "spacing_m": [
++   860,
++   1600
++  ],
++  "length_m_p10_50_90": [
++   1000.0,
++   1000.0,
++   1160.0
++  ],
++  "depth_m_p10_50_90": [
++   30.6,
++   31.3,
++   33.2
++  ],
++  "width_m_p10_50_90": [
++   1064.0,
++   1080.0,
++   1144.0
++  ],
++  "splay_m_per_km_p10_50_90": [
++   148.0,
++   410.0,
++   498.0
++  ],
++  "spacing_cv": 0.3
++ },
++ "202": {
++  "count": 3,
++  "valleys": [
++   {
++    "y_head_m": 650,
++    "length_m": 1000,
++    "splay_m_per_km": 220,
++    "depth_m": 33.9,
++    "width_m": 1220
++   },
++   {
++    "y_head_m": 1450,
++    "length_m": 600,
++    "splay_m_per_km": 300,
++    "depth_m": 33.6,
++    "width_m": 1000
++   },
++   {
++    "y_head_m": 2750,
++    "length_m": 1400,
++    "splay_m_per_km": 154,
++    "depth_m": 39.2,
++    "width_m": 1040
++   }
++  ],
++  "spacing_m": [
++   800,
++   1300
++  ],
++  "length_m_p10_50_90": [
++   680.0,
++   1000.0,
++   1320.0
++  ],
++  "depth_m_p10_50_90": [
++   33.7,
++   33.9,
++   38.1
++  ],
++  "width_m_p10_50_90": [
++   1008.0,
++   1040.0,
++   1184.0
++  ],
++  "splay_m_per_km_p10_50_90": [
++   167.0,
++   220.0,
++   284.0
++  ],
++  "spacing_cv": 0.24
++ },
++ "303": {
++  "count": 4,
++  "valleys": [
++   {
++    "y_head_m": 730,
++    "length_m": 1200,
++    "splay_m_per_km": 129,
++    "depth_m": 50.6,
++    "width_m": 1040
++   },
++   {
++    "y_head_m": 1530,
++    "length_m": 800,
++    "splay_m_per_km": 0,
++    "depth_m": 51.0,
++    "width_m": 1200
++   },
++   {
++    "y_head_m": 2710,
++    "length_m": 800,
++    "splay_m_per_km": 800,
++    "depth_m": 20.2,
++    "width_m": 800
++   },
++   {
++    "y_head_m": 2870,
++    "length_m": 600,
++    "splay_m_per_km": 800,
++    "depth_m": 20.2,
++    "width_m": 800
++   }
++  ],
++  "spacing_m": [
++   800,
++   1180,
++   160
++  ],
++  "length_m_p10_50_90": [
++   660.0,
++   800.0,
++   1080.0
++  ],
++  "depth_m_p10_50_90": [
++   20.2,
++   35.4,
++   50.9
++  ],
++  "width_m_p10_50_90": [
++   800.0,
++   920.0,
++   1152.0
++  ],
++  "splay_m_per_km_p10_50_90": [
++   39.0,
++   464.0,
++   800.0
++  ],
++  "spacing_cv": 0.59
++ }
++}
+\ No newline at end of file
+diff --git a/.scratch/dip-valleys/out/valleys.json b/.scratch/dip-valleys/out/valleys.json
+new file mode 100644
+index 0000000..6e0d4b2
+--- /dev/null
++++ b/.scratch/dip-valleys/out/valleys.json
+@@ -0,0 +1,126 @@
++{
++ "C3": {
++  "count": 5,
++  "valleys": [
++   {
++    "y_head_m": 790,
++    "length_m": 600,
++    "splay_m_per_km": 0,
++    "depth_m": 24.5,
++    "width_m": 1440
++   },
++   {
++    "y_head_m": 1670,
++    "length_m": 600,
++    "splay_m_per_km": 700,
++    "depth_m": 36.4,
++    "width_m": 1080
++   },
++   {
++    "y_head_m": 1830,
++    "length_m": 400,
++    "splay_m_per_km": 600,
++    "depth_m": 36.4,
++    "width_m": 1080
++   },
++   {
++    "y_head_m": 2170,
++    "length_m": 600,
++    "splay_m_per_km": 0,
++    "depth_m": 34.0,
++    "width_m": 1080
++   },
++   {
++    "y_head_m": 2890,
++    "length_m": 600,
++    "splay_m_per_km": 200,
++    "depth_m": 52.3,
++    "width_m": 860
++   }
++  ],
++  "spacing_m": [
++   880,
++   160,
++   340,
++   720
++  ],
++  "length_m_p10_50_90": [
++   480.0,
++   600.0,
++   600.0
++  ],
++  "depth_m_p10_50_90": [
++   28.3,
++   36.4,
++   45.9
++  ],
++  "width_m_p10_50_90": [
++   948.0,
++   1080.0,
++   1296.0
++  ],
++  "splay_m_per_km_p10_50_90": [
++   0.0,
++   200.0,
++   660.0
++  ]
++ },
++ "C5": {
++  "count": 4,
++  "valleys": [
++   {
++    "y_head_m": 810,
++    "length_m": 800,
++    "splay_m_per_km": -170,
++    "depth_m": 31.2,
++    "width_m": 920
++   },
++   {
++    "y_head_m": 1890,
++    "length_m": 800,
++    "splay_m_per_km": 200,
++    "depth_m": 103.4,
++    "width_m": 1020
++   },
++   {
++    "y_head_m": 3170,
++    "length_m": 1600,
++    "splay_m_per_km": -50,
++    "depth_m": 155.6,
++    "width_m": 1300
++   },
++   {
++    "y_head_m": 3410,
++    "length_m": 1400,
++    "splay_m_per_km": -218,
++    "depth_m": 155.6,
++    "width_m": 1300
++   }
++  ],
++  "spacing_m": [
++   1080,
++   1280,
++   240
++  ],
++  "length_m_p10_50_90": [
++   800.0,
++   1100.0,
++   1540.0
++  ],
++  "depth_m_p10_50_90": [
++   52.9,
++   129.5,
++   155.6
++  ],
++  "width_m_p10_50_90": [
++   950.0,
++   1160.0,
++   1300.0
++  ],
++  "splay_m_per_km_p10_50_90": [
++   -204.0,
++   -110.0,
++   125.0
++  ]
++ }
++}
+\ No newline at end of file
+diff --git a/.scratch/dip-valleys/read_built.py b/.scratch/dip-valleys/read_built.py
+new file mode 100644
+index 0000000..cd5aa88
+--- /dev/null
++++ b/.scratch/dip-valleys/read_built.py
+@@ -0,0 +1,22 @@
++"""The built valleys read exactly as C3's (measure.read on the 20 m block mean, 04's crest tracker).
++Run from Tools/: .venv/Scripts/python.exe ../.scratch/dip-valleys/read_built.py <tag> -> out/<tag>/read.json"""
++import json
++import sys
++from pathlib import Path
++
++import numpy as np
++
++sys.path.insert(0, str(Path(__file__).resolve().parent))
++sys.path.insert(0, str(Path.cwd()))
++from measure import read  # noqa: E402
++
++D = Path(__file__).resolve().parent / "out" / sys.argv[1]
++res = {}
++for s in (42, 101, 202, 303):
++    z = np.load(D / f"seed{s}.npz")["z"]
++    r = read(z.reshape(200, 2, 200, 2).mean(axis=(1, 3)))
++    sp = np.array(r["spacing_m"])
++    r["spacing_cv"] = round(float(sp.std() / sp.mean()), 2) if len(sp) > 1 else None
++    res[s] = r
++    print(s, {k: v for k, v in r.items() if k != "valleys"})
++(D / "read.json").write_text(json.dumps(res, indent=1))
+diff --git a/.scratch/dip-valleys/review/brief-claim-1.md b/.scratch/dip-valleys/review/brief-claim-1.md
+new file mode 100644
+index 0000000..3f920a1
+--- /dev/null
++++ b/.scratch/dip-valleys/review/brief-claim-1.md
+@@ -0,0 +1,1292 @@
++# Review brief
++You are the reviewer. You can only send back. Try to disprove the claim. You have no builder notes by design.
++Reply with exactly one of: `send-back: <reasons, numbered>` or `no fault found`; then a section `What the author might rule the other way:` (one line each), then `Next prompt:` in five parts (what is wanted, where it was seen, what done looks like, what not to touch, how to prove it).
++
++## Claim (the builder's one line)
++Dip valleys try 1 (4d6d7a6): one soft hollow per crest saddle (dips.py, stream dip.place), depth 25-50 m, sigma 100-160 m widening west, length 1-2.5 km, splay -0.3..0.5, one snake. try1/measure.json: no closed pits over 1 m on any Seed; spacing CV 600 m west 0.22/0.29/0.45/none (42/101/202/303; 303 has 3 valleys). Locality, imports, lint pass.
++
++## Criteria (as agreed at the go-ahead, verbatim)
++# Layer 3, item 1: the dip-slope valleys
++
++1. **Your words:** "2" (move on to layer 3); "I want to keep moving the code forward". The objective: "Dip-slope valleys that are irregularly spaced, splayed and of varied length, heading below the crest's peaks (crest-peaks ruling)". C3 reading 9, wrong on the old Seed 42: "narrow grooves at an even spacing; C3's are broad, uneven hollows".
++2. **Method:** the usual way is a set of placed valley shapes, each cut along its own path (explainer `Resources/Docs/Explainers/m03-terrain-approaches.md`). That's what this is, and what `COMPOSITION.md` already gives layer 3. Each valley is one soft hollow, broad and with a rounded cross-section. Its head sits at a saddle of the crest line. It runs west, about square to the crest, with its own drawn turn off square (splay), one slow snake, a length and a depth, and fades out westward. Heads closer than 250 m are thinned out (04's check c: C3's gaps are 220-1520 m, uneven, never rhythmic). New file `Tools/pgen/dips.py`, stream `dip.place`. It reads the crest line for positions only and never reads a height.
++3. **Hypothesis:** soft, single, placed hollows at the saddles give C3's broad, uneven dip-slope valleys without grooves or a rhythm. Shown wrong if the sheet shows grooves, an even comb, or closed pits.
++4. **Tries:** at most 3. New checks: (1) the sheet; (2) a pit check: no closed hollow deeper than 1 m; (3) the spacing of the cut valleys 600 m west of the crest, measured with 04's check c (CV above 0.25, like C3's 0.28-0.51).
++5. **Who judges:** you, on the whole-Patch sheet. Try this: open `.scratch/dip-valleys/out/dips_plain.png` and look west of the crest. Are there broad, uneven hollows like C3's, with no grooves?
++6. **level:** Engineer (works on branch crest-line, commits by path, no push).
++7. **Out of scope:** the crest, the valley line, the sweep (the steep south-edge apron stays logged); the knob ridge and spur tips (later layer 3 items); texture and finish; Unreal. Depth is drawn per valley, not scaled from crest height: the composition rule lets a placed shape read lines for position only. "The deepest valleys sit below the highest crest" is listed, not built.
++8. **Looks open?** No. C3 reading 9 sets the look.
++9. **Reviews:** one `claim-review` with the taste screen before you see the sheet. It checks the depth and width fitted to C3 against the DEM, because that is the one new reading.
++10. **Code build:** one builder (this session). It owns `Tools/pgen/dips.py`, `streams.py`, `__init__.py`, `test_items.py`, `COMPOSITION.md` and `.scratch/dip-valleys/`. Ponytail: on. Locality test: `dip.place` moves only the dips term.
++
++**m03 lessons:** 6 and 40 (soft, single, Seed-placed shapes passed; periodic shapes failed): followed. 19 (analytic V cuts gave ribs and grooves): this differs with a broad, rounded cross-section, one per saddle, not a field. 21 (gully fade made closed basins): the pit check covers it.
++**Criteria and checks:** broad and uneven: the sheet (author). Not rhythmic: spacing CV (check 3). No pits: the pit check. Heads at saddles: no check (by construction).
++
++## The author's words (typed text only; pasted text is the session's)
++# Yardstick: the author's prompts, typed text only
++
++Project D:\Unreal\Projects\PGenAusLandscape; window 2026-12-11 to now; 100 prompts. Pasted text is marked and not quoted here; a quote found only in pasted text is the session's words, not the author's.
++
++## q-a3e22e | 2026-12-11T00:07:45Z | session 7afa2bf3 | typed
++To the previous I e
++
++## q-8bb5f1 | 2026-12-11T00:08:52Z | session 7afa2bf3 | typed
++I'm still not sure about b as I want the agent to be able to check against my taste before presenting to catch anything obvious
++
++## q-35cdd4 | 2026-12-11T00:10:56Z | session 7afa2bf3 | typed
++If it's not named in the line, does it still get used? Rules are also often not read so how do we make sure the skill is used?
++
++## q-d3598f | 2026-12-11T00:16:52Z | session 7afa2bf3 | typed
++Yes
++
++## q-255a8a | 2026-12-11T00:19:56Z | session 83016170 | typed
++Are the generator tickets unblocked now?
++
++## q-b38cba | 2026-12-11T00:21:59Z | session 83016170 | typed
++Is anything still working on 21?
++
++## q-e8a7f0 | 2026-12-11T00:22:06Z | session 7afa2bf3 | typed
++Yes
++
++## q-cea714 | 2026-12-11T00:22:59Z | session 83016170 | typed
++We should finish 21 then.
++
++## q-3c3a93 | 2026-12-11T00:24:59Z | session 83016170 | typed
++I can't really judge whether the heightfields look correct taste wise. I can only point out perceived discrepancies
++
++## q-e52d05 | 2026-12-11T00:25:39Z | session 83016170 | typed
++Which I have done in the past and the changes have reflected that and got us closer to target
++
++## q-6ddcd1 | 2026-12-11T00:26:52Z | session 83016170 | typed
++Well this is why I've tried in the past to build a table of forms from C3 and its neighbours to compare against. But that method has not always worked
++
++## q-df1486 | 2026-12-11T00:27:46Z | session 7afa2bf3 | typed
++I need short actionable decision requests
++
++## q-886182 | 2026-12-11T00:28:13Z | session 83016170 | typed
++Yes
++
++## q-21bc26 | 2026-12-11T00:28:46Z | session 7afa2bf3 | typed
++Yes
++
++## q-2fe0ac | 2026-12-11T00:30:02Z | session 7afa2bf3 | typed
++! node "C:/Users/minion/.claude/bin/rule-apply.cjs" reject 4
++! node "C:/Users/minion/.claude/bin/rule-apply.cjs" 6
++
++## q-6abcf1 | 2026-12-11T00:30:45Z | session 7afa2bf3 | typed
++! node "C:/Users/minion/.claude/bin/rule-apply.cjs" reject 4
++
++## q-a22392 | 2026-12-11T00:31:12Z | session 7afa2bf3 | typed
++I'm on my phone
++
++## q-3e8cec | 2026-12-11T00:31:29Z | session 7afa2bf3 | typed
++Run 4 and 6
++
++## q-34e496 | 2026-12-11T00:33:42Z | session 83016170 | typed
++Send it
++
++## q-98c6cb | 2026-12-11T00:34:51Z | session 83016170 | typed
++Is this session complete?
++
++## q-89907c | 2026-12-11T00:35:08Z | session 7afa2bf3 | typed
++Short actionable decisions
++
++## q-999d63 | 2026-12-11T00:35:48Z | session 7afa2bf3 | typed
++1 drop 2 yes
++
++## q-fce815 | 2026-12-11T00:36:32Z | session 83016170 | typed
++Prepare a prompt for the generator compare if it's unblocked. Allow it to run autonomously
++
++## q-f05795 | 2026-12-11T00:37:59Z | session 7afa2bf3 | typed
++I'm not a fan so far of the checks run. It's verbose and often reveals little of use. I have to sift through it to find what is important hence the request for short actionable decisoons
++
++## q-949306 | 2026-12-11T00:39:09Z | session 7afa2bf3 | typed
++Keep
++
++## q-5cb595 | 2026-12-11T00:39:45Z | session 7afa2bf3 | typed
++Run 7
++
++## q-c05cb8 | 2026-12-11T00:51:02Z | session 83016170 | typed
++That's fine. Kick off a new session with the prompt
++
++## q-e494b1 | 2026-12-11T00:51:28Z | session 97b8c91b | typed
++Read C:\Users\minion\AppData\Local\Temp\claude\s\470142819179\scratchpad\cmp-prompt.txt and follow it as your starting brief.
++
++## q-24d409 | 2026-12-11T01:01:25Z | session d2f8b541 | typed
++Stop
++
++## q-d24252 | 2026-12-11T02:06:01Z | session 97b8c91b | typed
++I can't load the images in the provided sheet.
++
++This is a private case study so the stop is too strict.
++
++I need distinct actionable items to rule on
++
++## q-30a0f8 | 2026-12-11T02:12:09Z | session 97b8c91b | typed
++1 recheck
++2 why? We are trying to work out if the engine should change
++3 amend
++4 fix
++5 fix
++
++## q-7470e2 | 2026-12-11T02:33:21Z | session 97b8c91b | typed
++I'm on my phone so I can't run that
++
++## q-ff43ce | 2026-12-11T02:33:46Z | session 97b8c91b | typed
++You have permission to run it
++
++## q-ad7283 | 2026-12-11T03:01:05Z | session 97b8c91b | typed
++At this point we need to go back to our objectives and asses which choices best get us there
++
++## q-c33df7 | 2026-12-11T03:02:47Z | session 97b8c91b | typed
++That mentioned snippet from our objective is abstract. 
++
++What is the core objective of the height field?
++
++## q-d63594 | 2026-12-11T03:04:21Z | session 97b8c91b | typed
++5 doesn't have to be an S shaped creek, just can't be a linear creek.
++
++Organic drifts from the laws are acceptable as long as their organic drift is founded in acceptable geological rulea
++
++## q-0bebd9 | 2026-12-11T03:05:54Z | session 97b8c91b | typed
++B it's the one thing we can check and evaluate- but it can be extended to the neighbours
++
++## q-accd3c | 2026-12-11T03:06:35Z | session 97b8c91b | typed
++Actually c. This gives us two vectors as a compromise
++
++## q-a9e672 | 2026-12-11T03:08:41Z | session 97b8c91b | typed
++As is
++
++## q-591b86 | 2026-12-11T03:09:43Z | session 47b826b8 | typed
++Read C:\Users\minion\AppData\Local\Temp\claude\s\396538907671\scratchpad\taste-prompt.txt and follow it as your starting brief.
++
++## q-7001c9 | 2026-12-11T03:10:26Z | session 97b8c91b | typed
++Crest
++
++## q-b2c5d6 | 2026-12-11T03:10:48Z | session 105a46bb | typed
++Read C:\Users\minion\AppData\Local\Temp\claude\s\396538907671\scratchpad\crest-prompt.txt and follow it as your starting brief.
++
++## q-562e21 | 2026-12-11T03:10:48Z | session 97b8c91b | typed
++Go
++
++## q-8b09ed | 2026-12-11T03:10:48Z | session 97b8c91b | typed
++Crest go
++
++## q-01c22e | 2026-12-11T03:50:28Z | session 97b8c91b | typed
++Anything left for this session?
++
++## q-26cb22 | 2026-12-11T03:52:53Z | session 105a46bb | typed
++Can the seam be smoothed out with a bit of blur? Especially if this form underpins the structure? Further erosion, gully, saddle forms and general terrain noise would hide this?
++
++## q-230af0 | 2026-12-11T03:55:19Z | session 105a46bb | typed
++Highlight the seam. We might be looking at different thinfs
++
++## q-7be45d | 2026-12-11T03:56:23Z | session 105a46bb | typed
++Fix it at the source in a sub agent and report back
++
++## q-febde5 | 2026-12-11T03:56:24Z | session 105a46bb | typed
++Oh I see the vertical seam at the bottom of the crest
++
++## q-1a05dc | 2026-12-11T04:42:10Z | session 105a46bb | typed
++So much information to parse 
++
++Give me the shortest amount of information to make a decision on
++
++## q-647446 | 2026-12-11T04:42:30Z | session 105a46bb | typed
++Accept
++
++## q-50b7cf | 2026-12-11T04:50:38Z | session 105a46bb | typed
++Yes
++
++## q-20b240 | 2026-12-11T05:54:53Z | session 105a46bb | typed
++Keep
++
++## q-f57871 | 2026-12-11T06:04:24Z | session 105a46bb | typed
++What's next for the generator or anything else?
++
++## q-60187f | 2026-12-11T06:07:22Z | session 105a46bb | typed
++Open the taste screen gate in another session.
++
++Close the comparison card here and move the code out
++
++Second layer sounds like the process of rebuilding the generator, which should be a new effort in of itself, graded against the old one - doesn't a seperate card hold this already?
++
++## q-dbaf72 | 2026-12-11T06:07:44Z | session 2fe63f23 | typed
++Read C:\Users\minion\AppData\Local\Temp\claude\s\412550158460\scratchpad\gate-prompt.txt and follow it as your starting brief.
++
++## q-83925b | 2026-12-11T06:10:55Z | session 105a46bb | typed
++Yes
++
++## q-a1d837 | 2026-12-11T06:14:51Z | session 105a46bb | typed
++Env
++
++## q-378f8f | 2026-12-11T06:17:22Z | session 105a46bb | typed
++Yes
++
++## q-2bef73 | 2026-12-11T06:21:08Z | session 105a46bb | typed
++So no card already exists?
++
++## q-d7d1ca | 2026-12-11T06:21:53Z | session 105a46bb | typed
++I'll start fresh in a new session
++
++## q-c9912f | 2026-12-11T06:27:56Z | session 79739f44 | typed
++We have rebuilt the harness and we have evaluated the generator including A/B testing, reverse engineering and establishing a new crest method and acceptable drifts/rules
++
++We now need to decide what to do with the existing engine - whether to discard and rebuild or modify
++
++And we need to decide what done looks like to finish m03
++
++We also need to close any other open gaps that hinder this process, including a tracking card
++
++## q-af225c | 2026-12-11T06:30:38Z | session 79739f44 | typed
++While the history in m03 may be insightful. I think it should be closed as a fail with the unreal import cut to another card.
++
++This is a new effort and should be tracked as much
++
++## q-26858d | 2026-12-11T06:32:58Z | session 79739f44 | typed
++A
++
++## q-c1da7c | 2026-12-11T06:33:26Z | session 79739f44 | typed
++A
++
++## q-0a9340 | 2026-12-11T06:33:54Z | session 79739f44 | typed
++C
++
++## q-2b6037 | 2026-12-11T06:34:18Z | session 79739f44 | typed
++A
++
++## q-225b16 | 2026-12-11T06:35:23Z | session 79739f44 | typed
++C
++
++## q-21e19f | 2026-12-11T06:37:57Z | session 79739f44 | typed
++Y
++
++## q-7c7d76 | 2026-12-11T06:52:15Z | session 79739f44 | typed
++Y
++
++## q-11a28d | 2026-12-11T06:57:03Z | session 79739f44 | typed
++Y
++
++## q-ac8fb2 | 2026-12-11T07:31:27Z | session 2fe63f23 | typed
++Y
++
++## q-a1bc91 | 2026-12-11T07:33:19Z | session 79739f44 | typed
++Recommendation?
++
++## q-452cce | 2026-12-11T07:33:29Z | session 79739f44 | typed
++A
++
++## q-c2fbbc | 2026-12-11T07:34:02Z | session 97b8c91b | typed
++Tidy if still relevant or else close
++
++## q-773500 | 2026-12-11T08:17:35Z | session 2fe63f23 | typed
++Visible only
++
++## q-8645d1 | 2026-12-11T08:21:18Z | session 2fe63f23 | typed
++A
++
++## q-e44975 | 2026-12-11T08:21:54Z | session 2fe63f23 | typed
++Y
++
++## q-116caf | 2026-12-11T08:29:26Z | session 2fe63f23 | typed
++Well if they can get through what makes it work as we would intend? You always give me 3 choices but never explain to me which one would work and expect me to guess
++
++## q-8e5d6a | 2026-12-11T08:31:57Z | session 2fe63f23 | typed
++Why would I want to visibly review a code change though? That's the incremental efforts we want to avoid
++
++## q-01a80b | 2026-12-11T08:32:20Z | session 2fe63f23 | typed
++Do it
++
++## q-355eb6 | 2026-12-11T08:34:56Z | session 2fe63f23 | typed
++And we still have not actually built anything for the generator after all this deliberation?
++
++## q-4d425b | 2026-12-11T08:36:41Z | session 2fe63f23 | typed
++Start it
++
++## q-80b87c | 2026-12-11T08:36:53Z | session d8e7b40a | typed
++Read C:\Users\minion\AppData\Local\Temp\claude\s\156255539155\scratchpad\rebuild-prompt.txt and follow it as your starting brief.
++
++## q-06c884 | 2026-12-11T08:37:30Z | session 2fe63f23 | typed
++Yes to both
++
++## q-553977 | 2026-12-11T08:40:58Z | session d8e7b40a | typed
++Am I to guess?
++
++## q-0d1455 | 2026-12-11T08:43:31Z | session d8e7b40a | typed
++Y
++
++## q-3299ec | 2026-12-11T08:51:27Z | session d8e7b40a | typed
++It's so hard to tell without the rest of the process in place but I think I agree on these points
++
++## q-e5803a | 2026-12-11T08:55:15Z | session d8e7b40a | typed
++303 appears to lack as many peaks in general. No matter. 
++
++I want to keep moving rhe code forward
++
++## q-988f9f | 2026-12-11T08:57:49Z | session d8e7b40a | typed
++Y
++
++## q-3785b9 | 2026-12-11T09:07:07Z | session d8e7b40a | typed
++Which one matches the geology?
++
++## q-65b7b5 | 2026-12-11T09:10:32Z | session d8e7b40a | typed
++Ok if B was right all along why was I asked?
++
++## q-fcb561 | 2026-12-11T09:11:10Z | session 2fe63f23 | typed
++Anything else?
++
++## q-27852d | 2026-12-11T09:11:42Z | session 2fe63f23 | typed
++Movw and close this session
++
++## q-81bb1e | 2026-12-11T09:11:56Z | session 79739f44 | typed
++Yes
++
++## q-4b0276 | 2026-12-11T09:12:25Z | session d8e7b40a | typed
++B and note the mistakes for review at close of session
++
++## q-60b68d | 2026-12-11T09:18:53Z | session d8e7b40a | typed
++Y
++
++## q-c6e22f | 2026-12-11T09:40:55Z | session d8e7b40a | typed
++Why do we need a new plan? Where is my short actionable decisions ?
++
++## q-3b7e7d | 2026-12-11T09:41:14Z | session d8e7b40a | typed
++2
++
++## q-d645e1 | 2026-12-11T09:43:59Z | session d8e7b40a | typed
++Y
++
++## Change since dd39602 (HEAD 4d6d7a6)
++```
++.scratch/dip-valleys/measure.py                    |  83 ++++++++++++++
++ .scratch/dip-valleys/out/dips_try1_contours.png    |   3 +
++ .scratch/dip-valleys/out/dips_try1_highlight.png   |   3 +
++ .../dip-valleys/out/dips_try1_orientation.json     | 126 +++++++++++++++++++++
++ .scratch/dip-valleys/out/dips_try1_plain.png       |   3 +
++ .scratch/dip-valleys/out/try1/measure.json         |  93 +++++++++++++++
++ .scratch/dip-valleys/out/valleys.json              | 126 +++++++++++++++++++++
++ .scratch/dip-valleys/run.py                        |  75 ++++++++++++
++ Tools/pgen/COMPOSITION.md                          |   2 +
++ Tools/pgen/__init__.py                             |  11 +-
++ Tools/pgen/dips.py                                 |  58 ++++++++++
++ Tools/pgen/streams.py                              |   1 +
++ Tools/pgen/test_items.py                           |  41 ++++---
++ 13 files changed, 604 insertions(+), 21 deletions(-)
++```
++New untracked files:
++.claude/go-ahead/2026-12-10-rule-reject.md
++.claude/go-ahead/2026-12-11-pgen-env.md
++.scratch/apron-fit/out/rows.json
++.scratch/apron-fit/review/brief-claim-3.md
++.scratch/apron-fit/review/words.md
++.scratch/apron-fit/review/words.md.json
++.scratch/clean-harness/assets/08-brief-check.md
++.scratch/clean-harness/assets/recommendations.md
++.scratch/clean-harness/issues/17-reddit-and-talk-ideas.md
++.scratch/compare-sheet/review/words.md
++.scratch/compare-sheet/review/words.md.json
++.scratch/composition-rule/words.md
++.scratch/composition-rule/words.md.json
++.scratch/crest-line/out/try4_saved/seed101.json
++.scratch/crest-line/out/try4_saved/seed101.npz
++.scratch/crest-line/out/try4_saved/seed202.json
++.scratch/crest-line/out/try4_saved/seed202.npz
++.scratch/crest-line/out/try4_saved/seed303.json
++.scratch/crest-line/out/try4_saved/seed303.npz
++.scratch/crest-line/out/try4_saved/seed42.json
++.scratch/crest-line/out/try4_saved/seed42.npz
++.scratch/crest-split/out/split/seed101.json
++.scratch/crest-split/out/split/seed101.npz
++.scratch/crest-split/out/split/seed202.json
++.scratch/crest-split/out/split/seed202.npz
++.scratch/crest-split/out/split/seed303.json
++.scratch/crest-split/out/split/seed303.npz
++.scratch/crest-split/out/split/seed42.json
++.scratch/crest-split/out/split/seed42.npz
++.scratch/crest-split/out/try4/seed101.npz
++.scratch/crest-split/out/try4/seed202.npz
++.scratch/crest-split/out/try4/seed303.npz
++.scratch/crest-split/out/try4/seed42.npz
++.scratch/crest-split/out/zoom303.png
++.scratch/crest-split/review/words.md
++.scratch/crest-split/review/words.md.json
++.scratch/dip-valleys/out/try1/seed101.json
++.scratch/dip-valleys/out/try1/seed101.npz
++.scratch/dip-valleys/out/try1/seed202.json
++.scratch/dip-valleys/out/try1/seed202.npz
++.scratch/dip-valleys/out/try1/seed303.json
++.scratch/dip-valleys/out/try1/seed303.npz
++.scratch/dip-valleys/out/try1/seed42.json
++.scratch/dip-valleys/out/try1/seed42.npz
++.scratch/dip-valleys/review/words.md
++.scratch/dip-valleys/review/words.md.json
++.scratch/valley-line/out/apron1/seed101.json
++.scratch/valley-line/out/apron1/seed101.npz
++.scratch/valley-line/out/apron1/seed202.json
++.scratch/valley-line/out/apron1/seed202.npz
++.scratch/valley-line/out/apron1/seed303.json
++.scratch/valley-line/out/apron1/seed303.npz
++.scratch/valley-line/out/apron1/seed42.json
++.scratch/valley-line/out/apron1/seed42.npz
++.scratch/valley-line/out/apron2/seed101.json
++.scratch/valley-line/out/apron2/seed101.npz
++.scratch/valley-line/out/apron2/seed202.json
++.scratch/valley-line/out/apron2/seed202.npz
++.scratch/valley-line/out/apron2/seed303.json
++.scratch/valley-line/out/apron2/seed303.npz
++.scratch/valley-line/out/apron2/seed42.json
++.scratch/valley-line/out/apron2/seed42.npz
++.scratch/valley-line/out/apron3/seed101.json
++.scratch/valley-line/out/apron3/seed101.npz
++.scratch/valley-line/out/apron3/seed202.json
++.scratch/valley-line/out/apron3/seed202.npz
++.scratch/valley-line/out/apron3/seed303.json
++.scratch/valley-line/out/apron3/seed303.npz
++.scratch/valley-line/out/apron3/seed42.json
++.scratch/valley-line/out/apron3/seed42.npz
++.scratch/valley-line/out/try1/seed101.json
++.scratch/valley-line/out/try1/seed101.npz
++.scratch/valley-line/out/try1/seed202.json
++.scratch/valley-line/out/try1/seed202.npz
++.scratch/valley-line/out/try1/seed303.json
++.scratch/valley-line/out/try1/seed303.npz
++.scratch/valley-line/out/try1/seed42.json
++.scratch/valley-line/out/try1/seed42.npz
++.scratch/valley-line/out/try2/seed101.json
++.scratch/valley-line/out/try2/seed101.npz
++.scratch/valley-line/out/try2/seed202.json
++.scratch/valley-line/out/try2/seed202.npz
++.scratch/valley-line/out/try2/seed303.json
++.scratch/valley-line/out/try2/seed303.npz
++.scratch/valley-line/out/try2/seed42.json
++.scratch/valley-line/out/try2/seed42.npz
++.scratch/valley-line/out/try3/seed101.json
++.scratch/valley-line/out/try3/seed101.npz
++.scratch/valley-line/out/try3/seed202.json
++.scratch/valley-line/out/try3/seed202.npz
++.scratch/valley-line/out/try3/seed303.json
++.scratch/valley-line/out/try3/seed303.npz
++.scratch/valley-line/out/try3/seed42.json
++.scratch/valley-line/out/try3/seed42.npz
++.scratch/valley-line/review/words.md
++.scratch/valley-line/review/words.md.json
++Resources/Docs/Explainers/clean-harness-08-at-a-glance.md
++Resources/Docs/Handoff/process-review-2026-12-08-ai-gamedev-reddit.md
++Resources/Docs/Handoff/process-review-2026-12-08-spec-driven-development.md
++Resources/Docs/Handoff/process-review-2026-12-10-claude-md-rules.md
++Resources/Docs/Handoff/skill-adoption-2026-12-08.md
++Resources/Docs/Handoff/skill-adoption-2026-12-08/terrain-measures-draft-SKILL.md
++Resources/Docs/Handoff/skill-adoption-2026-12-08/test-design-and-verdicts.md
++Resources/Docs/Handoff/skill-adoption-2026-12-08/test-run-measure.py
++Resources/Docs/Handoff/skill-adoption-2026-12-08/test-run-result.md
++Resources/Docs/Visuals/clean-harness-06-checks.svg
++Resources/Docs/Visuals/clean-harness-08-loop.svg
++Resources/Docs/Visuals/clean-harness-08-where.svg
++
++```diff
++diff --git a/.scratch/dip-valleys/measure.py b/.scratch/dip-valleys/measure.py
++new file mode 100644
++index 0000000..661ab66
++--- /dev/null
+++++ b/.scratch/dip-valleys/measure.py
++@@ -0,0 +1,83 @@
+++"""Dip-slope valleys on C3 (and C5), read-only. 20 m panels from Tools/compare (north up).
+++Method (04's check c, extended): along lines parallel to the crest at 200, 400, ... 1400 m west of
+++it, the profile along y (blur sigma 40 m, minus a 1 km running mean); valleys = minima that are the
+++lowest point within +-150 m and at least 10 m below the lower flanking maximum. Minima are linked
+++across offsets when within 160 m in y, giving each valley's length (west from the crest), its
+++splay (change of y per km west, i.e. its bearing off due west), its depth and width at 600 m.
+++Run from Tools/: .venv/Scripts/python.exe ../.scratch/dip-valleys/measure.py  -> out/valleys.json"""
+++import json
+++import sys
+++from pathlib import Path
+++
+++import numpy as np
+++
+++sys.path.insert(0, str(Path.cwd()))
+++from compare.sheet import blur, crest_line, load_real  # noqa: E402
+++
+++OUT = Path(__file__).resolve().parent / "out"
+++C = 20.0
+++OFFS = list(range(200, 1601, 200))
+++
+++
+++def minima(prof):
+++    found = []
+++    for i in range(8, len(prof) - 8):
+++        w = prof[max(0, i - 8): i + 9]
+++        if prof[i] != w.min():
+++            continue
+++        left, right = prof[:i], prof[i + 1:]
+++        lo = max(0, i - 40)
+++        lm, rm = prof[lo:i].max() if i > lo else prof[i], prof[i + 1:i + 41].max() if i + 1 < len(prof) else prof[i]
+++        depth = min(lm, rm) - prof[i]
+++        if depth >= 10:
+++            li = lo + int(np.argmax(prof[lo:i])); ri = i + 1 + int(np.argmax(prof[i + 1:i + 41]))
+++            found.append((i, depth, (ri - li) * C))
+++    return found
+++
+++
+++res = {}
+++for name, z in load_real().items():
+++    zb = blur(z, 2.0)
+++    cf = crest_line(z)  # crest column per row
+++    rows = np.arange(z.shape[0])
+++    per = {}
+++    for off in OFFS:
+++        cols = np.clip(np.round(cf - off / C).astype(int), 0, z.shape[1] - 1)
+++        ok = (cf - off / C) >= 0
+++        prof = zb[rows, cols]
+++        k = 50
+++        trend = np.convolve(np.pad(prof, k, mode="edge"), np.ones(2 * k + 1) / (2 * k + 1), mode="valid")
+++        p = prof - trend
+++        per[off] = [(r, d, w) for r, d, w in minima(p) if ok[r]]
+++    # link across offsets starting from 200 m
+++    valleys = []
+++    for r0, d0, w0 in per[OFFS[0]] + per[OFFS[1]]:
+++        if any(abs(v["rows"][0] - r0) < 8 for v in valleys):
+++            continue
+++        track = [(OFFS[0] if (r0, d0, w0) in per[OFFS[0]] else OFFS[1], r0, d0, w0)]
+++        for off in OFFS[OFFS.index(track[0][0]) + 1:]:
+++            cand = [m for m in per[off] if abs(m[0] - track[-1][1]) * C <= 160]
+++            if not cand:
+++                break
+++            m = min(cand, key=lambda m: abs(m[0] - track[-1][1]))
+++            track.append((off, *m))
+++        if len(track) < 2:
+++            continue
+++        offs = np.array([t[0] for t in track]); ys = (z.shape[0] - np.array([t[1] for t in track]) - 0.5) * C
+++        splay = np.polyfit(offs, ys, 1)[0] * 1000 if len(track) > 2 else float((ys[-1] - ys[0]) / (offs[-1] - offs[0]) * 1000)
+++        at600 = [t for t in track if t[0] == 600]
+++        valleys.append({"y_head_m": round(float(ys[0])), "rows": [int(t[1]) for t in track],
+++                        "length_m": int(offs[-1] - track[0][0] + 200), "splay_m_per_km": round(float(splay)),
+++                        "depth_m": round(float(at600[0][2] if at600 else track[0][2]), 1),
+++                        "width_m": round(float(at600[0][3] if at600 else track[0][3]))})
+++    valleys.sort(key=lambda v: v["y_head_m"])
+++    ys = np.array([v["y_head_m"] for v in valleys])
+++    res[name] = {"count": len(valleys), "valleys": [{k: v for k, v in x.items() if k != "rows"} for x in valleys],
+++                 "spacing_m": np.diff(ys).round().tolist(),
+++                 "length_m_p10_50_90": np.percentile([v["length_m"] for v in valleys], [10, 50, 90]).round().tolist(),
+++                 "depth_m_p10_50_90": np.percentile([v["depth_m"] for v in valleys], [10, 50, 90]).round(1).tolist(),
+++                 "width_m_p10_50_90": np.percentile([v["width_m"] for v in valleys], [10, 50, 90]).round().tolist(),
+++                 "splay_m_per_km_p10_50_90": np.percentile([v["splay_m_per_km"] for v in valleys], [10, 50, 90]).round().tolist()}
+++(OUT / "valleys.json").write_text(json.dumps(res, indent=1))
+++for n, r in res.items():
+++    print(n, {k: v for k, v in r.items() if k != "valleys"})
++diff --git a/.scratch/dip-valleys/out/dips_try1_contours.png b/.scratch/dip-valleys/out/dips_try1_contours.png
++new file mode 100644
++index 0000000..28ffbae
++--- /dev/null
+++++ b/.scratch/dip-valleys/out/dips_try1_contours.png
++@@ -0,0 +1,3 @@
+++version https://git-lfs.github.com/spec/v1
+++oid sha256:cc8484f3148a338adf4cb03c736fbd29022bcabf9f0b01ae9358a6fda484863a
+++size 280440
++diff --git a/.scratch/dip-valleys/out/dips_try1_highlight.png b/.scratch/dip-valleys/out/dips_try1_highlight.png
++new file mode 100644
++index 0000000..4b85d09
++--- /dev/null
+++++ b/.scratch/dip-valleys/out/dips_try1_highlight.png
++@@ -0,0 +1,3 @@
+++version https://git-lfs.github.com/spec/v1
+++oid sha256:b03a0e4c0af0991f5bb589e38667e1dc373f31d1a4eb886c2daf86c99ee61796
+++size 896829
++diff --git a/.scratch/dip-valleys/out/dips_try1_orientation.json b/.scratch/dip-valleys/out/dips_try1_orientation.json
++new file mode 100644
++index 0000000..b67ddae
++--- /dev/null
+++++ b/.scratch/dip-valleys/out/dips_try1_orientation.json
++@@ -0,0 +1,126 @@
+++{
+++ "stamp": "repo dd39602; old run1 85fb800428; new 27b2a2dc67; 20 m block mean, light NW 45 deg",
+++ "orientation_ok": true,
+++ "panels": {
+++  "C3": {
+++   "summit_y_m": 3450,
+++   "summit_m": 913,
+++   "crest_north_third_m": 815,
+++   "crest_south_third_m": 530,
+++   "crest_mean_x_m": 1190,
+++   "summit_in_north": true,
+++   "crest_in_west_half": true,
+++   "ok": true,
+++   "peaks": 6,
+++   "saddles": 7
+++  },
+++  "C5": {
+++   "summit_y_m": 1330,
+++   "summit_m": 989,
+++   "crest_north_third_m": 822,
+++   "crest_south_third_m": 898,
+++   "crest_mean_x_m": 2287,
+++   "summit_in_north": false,
+++   "crest_in_west_half": false,
+++   "ok": "report only: real ground from the same DEM array as C3",
+++   "peaks": 6,
+++   "saddles": 4
+++  },
+++  "Old 42": {
+++   "summit_y_m": 3930,
+++   "summit_m": 916,
+++   "crest_north_third_m": 804,
+++   "crest_south_third_m": 506,
+++   "crest_mean_x_m": 1268,
+++   "summit_in_north": true,
+++   "crest_in_west_half": true,
+++   "ok": true,
+++   "peaks": 4,
+++   "saddles": 6
+++  },
+++  "Old 101": {
+++   "summit_y_m": 3990,
+++   "summit_m": 913,
+++   "crest_north_third_m": 772,
+++   "crest_south_third_m": 507,
+++   "crest_mean_x_m": 1440,
+++   "summit_in_north": true,
+++   "crest_in_west_half": true,
+++   "ok": true,
+++   "peaks": 6,
+++   "saddles": 6
+++  },
+++  "Old 202": {
+++   "summit_y_m": 3970,
+++   "summit_m": 896,
+++   "crest_north_third_m": 773,
+++   "crest_south_third_m": 512,
+++   "crest_mean_x_m": 1269,
+++   "summit_in_north": true,
+++   "crest_in_west_half": true,
+++   "ok": true,
+++   "peaks": 5,
+++   "saddles": 6
+++  },
+++  "Old 303": {
+++   "summit_y_m": 3950,
+++   "summit_m": 881,
+++   "crest_north_third_m": 793,
+++   "crest_south_third_m": 510,
+++   "crest_mean_x_m": 1335,
+++   "summit_in_north": true,
+++   "crest_in_west_half": true,
+++   "ok": true,
+++   "peaks": 5,
+++   "saddles": 6
+++  },
+++  "New 42": {
+++   "summit_y_m": 2910,
+++   "summit_m": 984,
+++   "crest_north_third_m": 848,
+++   "crest_south_third_m": 532,
+++   "crest_mean_x_m": 1503,
+++   "summit_in_north": true,
+++   "crest_in_west_half": true,
+++   "ok": true,
+++   "peaks": 5,
+++   "saddles": 6
+++  },
+++  "New 101": {
+++   "summit_y_m": 2750,
+++   "summit_m": 936,
+++   "crest_north_third_m": 747,
+++   "crest_south_third_m": 627,
+++   "crest_mean_x_m": 1114,
+++   "summit_in_north": true,
+++   "crest_in_west_half": true,
+++   "ok": true,
+++   "peaks": 3,
+++   "saddles": 4
+++  },
+++  "New 202": {
+++   "summit_y_m": 3230,
+++   "summit_m": 889,
+++   "crest_north_third_m": 804,
+++   "crest_south_third_m": 562,
+++   "crest_mean_x_m": 1626,
+++   "summit_in_north": true,
+++   "crest_in_west_half": true,
+++   "ok": true,
+++   "peaks": 8,
+++   "saddles": 4
+++  },
+++  "New 303": {
+++   "summit_y_m": 3310,
+++   "summit_m": 908,
+++   "crest_north_third_m": 820,
+++   "crest_south_third_m": 605,
+++   "crest_mean_x_m": 1494,
+++   "summit_in_north": true,
+++   "crest_in_west_half": true,
+++   "ok": true,
+++   "peaks": 4,
+++   "saddles": 3
+++  }
+++ }
+++}
++diff --git a/.scratch/dip-valleys/out/dips_try1_plain.png b/.scratch/dip-valleys/out/dips_try1_plain.png
++new file mode 100644
++index 0000000..cce6fce
++--- /dev/null
+++++ b/.scratch/dip-valleys/out/dips_try1_plain.png
++@@ -0,0 +1,3 @@
+++version https://git-lfs.github.com/spec/v1
+++oid sha256:7d4d872cc0f522ded82bd2c18168ad33d83f0ec09cb42dd11a08bdbbed715cad
+++size 860821
++diff --git a/.scratch/dip-valleys/out/try1/measure.json b/.scratch/dip-valleys/out/try1/measure.json
++new file mode 100644
++index 0000000..a84e0b2
++--- /dev/null
+++++ b/.scratch/dip-valleys/out/try1/measure.json
++@@ -0,0 +1,93 @@
+++{
+++ "42": {
+++  "heads_y": [
+++   16.0,
+++   594.0,
+++   1148.0,
+++   1680.0,
+++   2496.0,
+++   3250.0,
+++   3700.0
+++  ],
+++  "deepest_cut_m": 44.9,
+++  "pit_max_m_with": 0.0,
+++  "pit_max_m_without": 0.0,
+++  "pit_area_over_1m_ha_with": 0.0,
+++  "pit_area_over_1m_ha_without": 0.0,
+++  "valleys_600m_west_y": [
+++   3670.0,
+++   2710.0,
+++   2070.0,
+++   1070.0,
+++   450.0
+++  ],
+++  "spacing_cv": 0.22
+++ },
+++ "101": {
+++  "heads_y": [
+++   -350.0,
+++   301.0,
+++   1165.0,
+++   1896.0,
+++   2515.0,
+++   3028.0,
+++   3724.0
+++  ],
+++  "deepest_cut_m": 34.8,
+++  "pit_max_m_with": 0.0,
+++  "pit_max_m_without": 0.0,
+++  "pit_area_over_1m_ha_with": 0.0,
+++  "pit_area_over_1m_ha_without": 0.0,
+++  "valleys_600m_west_y": [
+++   3550.0,
+++   2530.0,
+++   2050.0,
+++   1270.0
+++  ],
+++  "spacing_cv": 0.29
+++ },
+++ "202": {
+++  "heads_y": [
+++   57.0,
+++   649.0,
+++   1462.0,
+++   2299.0,
+++   2876.0,
+++   3409.0,
+++   3737.0
+++  ],
+++  "deepest_cut_m": 39.5,
+++  "pit_max_m_with": 0.0,
+++  "pit_max_m_without": 0.0,
+++  "pit_area_over_1m_ha_with": 0.0,
+++  "pit_area_over_1m_ha_without": 0.0,
+++  "valleys_600m_west_y": [
+++   2830.0,
+++   2470.0,
+++   1530.0,
+++   730.0,
+++   410.0
+++  ],
+++  "spacing_cv": 0.45
+++ },
+++ "303": {
+++  "heads_y": [
+++   30.0,
+++   746.0,
+++   1580.0,
+++   2739.0,
+++   4006.0
+++  ],
+++  "deepest_cut_m": 47.3,
+++  "pit_max_m_with": 0.0,
+++  "pit_max_m_without": 0.0,
+++  "pit_area_over_1m_ha_with": 0.0,
+++  "pit_area_over_1m_ha_without": 0.0,
+++  "valleys_600m_west_y": [
+++   2850.0,
+++   1450.0,
+++   550.0
+++  ],
+++  "spacing_cv": null
+++ }
+++}
++\ No newline at end of file
++diff --git a/.scratch/dip-valleys/out/valleys.json b/.scratch/dip-valleys/out/valleys.json
++new file mode 100644
++index 0000000..6e0d4b2
++--- /dev/null
+++++ b/.scratch/dip-valleys/out/valleys.json
++@@ -0,0 +1,126 @@
+++{
+++ "C3": {
+++  "count": 5,
+++  "valleys": [
+++   {
+++    "y_head_m": 790,
+++    "length_m": 600,
+++    "splay_m_per_km": 0,
+++    "depth_m": 24.5,
+++    "width_m": 1440
+++   },
+++   {
+++    "y_head_m": 1670,
+++    "length_m": 600,
+++    "splay_m_per_km": 700,
+++    "depth_m": 36.4,
+++    "width_m": 1080
+++   },
+++   {
+++    "y_head_m": 1830,
+++    "length_m": 400,
+++    "splay_m_per_km": 600,
+++    "depth_m": 36.4,
+++    "width_m": 1080
+++   },
+++   {
+++    "y_head_m": 2170,
+++    "length_m": 600,
+++    "splay_m_per_km": 0,
+++    "depth_m": 34.0,
+++    "width_m": 1080
+++   },
+++   {
+++    "y_head_m": 2890,
+++    "length_m": 600,
+++    "splay_m_per_km": 200,
+++    "depth_m": 52.3,
+++    "width_m": 860
+++   }
+++  ],
+++  "spacing_m": [
+++   880,
+++   160,
+++   340,
+++   720
+++  ],
+++  "length_m_p10_50_90": [
+++   480.0,
+++   600.0,
+++   600.0
+++  ],
+++  "depth_m_p10_50_90": [
+++   28.3,
+++   36.4,
+++   45.9
+++  ],
+++  "width_m_p10_50_90": [
+++   948.0,
+++   1080.0,
+++   1296.0
+++  ],
+++  "splay_m_per_km_p10_50_90": [
+++   0.0,
+++   200.0,
+++   660.0
+++  ]
+++ },
+++ "C5": {
+++  "count": 4,
+++  "valleys": [
+++   {
+++    "y_head_m": 810,
+++    "length_m": 800,
+++    "splay_m_per_km": -170,
+++    "depth_m": 31.2,
+++    "width_m": 920
+++   },
+++   {
+++    "y_head_m": 1890,
+++    "length_m": 800,
+++    "splay_m_per_km": 200,
+++    "depth_m": 103.4,
+++    "width_m": 1020
+++   },
+++   {
+++    "y_head_m": 3170,
+++    "length_m": 1600,
+++    "splay_m_per_km": -50,
+++    "depth_m": 155.6,
+++    "width_m": 1300
+++   },
+++   {
+++    "y_head_m": 3410,
+++    "length_m": 1400,
+++    "splay_m_per_km": -218,
+++    "depth_m": 155.6,
+++    "width_m": 1300
+++   }
+++  ],
+++  "spacing_m": [
+++   1080,
+++   1280,
+++   240
+++  ],
+++  "length_m_p10_50_90": [
+++   800.0,
+++   1100.0,
+++   1540.0
+++  ],
+++  "depth_m_p10_50_90": [
+++   52.9,
+++   129.5,
+++   155.6
+++  ],
+++  "width_m_p10_50_90": [
+++   950.0,
+++   1160.0,
+++   1300.0
+++  ],
+++  "splay_m_per_km_p10_50_90": [
+++   -204.0,
+++   -110.0,
+++   125.0
+++  ]
+++ }
+++}
++\ No newline at end of file
++diff --git a/.scratch/dip-valleys/run.py b/.scratch/dip-valleys/run.py
++new file mode 100644
++index 0000000..8135195
++--- /dev/null
+++++ b/.scratch/dip-valleys/run.py
++@@ -0,0 +1,75 @@
+++"""Layer 3 dips run: heights for Seeds 42, 101, 202, 303 into out/<tag>/, plus two checks.
+++Run from Tools/: PYTHONPATH=. ../.pgen-venv/Scripts/python.exe ../.scratch/dip-valleys/run.py <tag>
+++Pit check: priority-flood fill (as 04's check b) on the 10 m heights, with and without the dips
+++term; the deepest fill and the area filled over 1 m. Spacing: 04's check c on the Patch (20 m block
+++mean, sigma 40 m, the line 600 m west of the crest minus a 1 km running mean; valleys = lowest within
++++-150 m and 10 m under the lower flanking high within 800 m)."""
+++import heapq
+++import json
+++import sys
+++from pathlib import Path
+++
+++import numpy as np
+++
+++from pgen import build, crest, dips
+++
+++OUT = Path(__file__).resolve().parent / "out" / sys.argv[1]
+++OUT.mkdir(parents=True, exist_ok=True)
+++
+++
+++def fill(z):
+++    nr, nc = z.shape
+++    zf = z.copy(); seen = np.zeros(z.shape, bool); h = []
+++    for r in range(nr):
+++        for c in range(nc):
+++            if r in (0, nr - 1) or c in (0, nc - 1):
+++                heapq.heappush(h, (z[r, c], r, c)); seen[r, c] = True
+++    while h:
+++        zc, r, c = heapq.heappop(h)
+++        for dr in (-1, 0, 1):
+++            for dc in (-1, 0, 1):
+++                rr, cc = r + dr, c + dc
+++                if 0 <= rr < nr and 0 <= cc < nc and not seen[rr, cc]:
+++                    seen[rr, cc] = True
+++                    zf[rr, cc] = max(z[rr, cc], zc)
+++                    heapq.heappush(h, (zf[rr, cc], rr, cc))
+++    return zf - z
+++
+++
+++def blur(a, s):
+++    r = int(np.ceil(3 * s)); k = np.exp(-0.5 * (np.arange(-r, r + 1) / s) ** 2); k /= k.sum()
+++    p = np.pad(a, r, mode="reflect")
+++    p = np.apply_along_axis(lambda v: np.convolve(v, k, mode="valid"), 0, p)
+++    return np.apply_along_axis(lambda v: np.convolve(v, k, mode="valid"), 1, p)
+++
+++
+++def spacing(z, xc):
+++    zb = blur(z.reshape(200, 2, 200, 2).mean(axis=(1, 3)), 2.0)
+++    cf = xc.reshape(200, 2).mean(axis=1) / 20 - 0.5
+++    line = np.array([np.interp(cf[r] - 30, np.arange(200), zb[r]) for r in range(200)])
+++    ok = cf - 30 >= 0
+++    n = 51; hh = n // 2; c = np.concatenate([[0], np.cumsum(np.pad(line, (hh, hh), mode="edge"))])
+++    det = line - (c[n:] - c[:-n]) / n
+++    mins = [r for r in range(7, 193) if ok[r] and det[r] == det[r - 7:r + 8].min()
+++            and min(det[max(0, r - 40):r].max(), det[r + 1:r + 41].max()) - det[r] >= 10]
+++    ym = 4000 - (np.array(mins) + 0.5) * 20
+++    sp = -np.diff(ym)
+++    return ym.round().tolist(), (float(sp.std() / sp.mean()) if len(sp) > 2 else None)
+++
+++
+++res = {}
+++for s in (42, 101, 202, 303):
+++    z, xc, h, info = build(s)
+++    np.savez_compressed(OUT / f"seed{s}.npz", z=z, xc=xc, h=h)
+++    (OUT / f"seed{s}.json").write_text(json.dumps(info, indent=1, default=float))
+++    ln = crest.line(s)
+++    zd = dips.term(s, ln.xc, ln.pk)[0]
+++    f1, f0 = fill(z), fill(z - zd)
+++    ys, cv = spacing(z, xc)
+++    res[s] = {"heads_y": info["dip_heads_y"], "deepest_cut_m": round(float(-zd.min()), 1),
+++              "pit_max_m_with": round(float(f1.max()), 2), "pit_max_m_without": round(float(f0.max()), 2),
+++              "pit_area_over_1m_ha_with": round(float((f1 > 1).sum() * 0.01), 2),
+++              "pit_area_over_1m_ha_without": round(float((f0 > 1).sum() * 0.01), 2),
+++              "valleys_600m_west_y": ys, "spacing_cv": None if cv is None else round(cv, 2)}
+++    print(s, res[s])
+++(OUT / "measure.json").write_text(json.dumps(res, indent=1))
++diff --git a/Tools/pgen/COMPOSITION.md b/Tools/pgen/COMPOSITION.md
++index 67ea313..ff02ae2 100644
++--- a/Tools/pgen/COMPOSITION.md
+++++ b/Tools/pgen/COMPOSITION.md
++@@ -45,6 +45,8 @@ The heights are: the sweep, plus the crest line's peak term, plus every placed s
++ 
++ **Layer 2, 2026-12-11** (go-ahead `.claude/go-ahead/2026-12-11-valley-line.md`): the valley line is `valley.py` (`line()`: the creek's x per row from stream `valley.line`, and its long profile from the two dials, which moved here from the sweep). The sweep reads it in place of the fixed floor width, so the valley tie is gone: no cross-item tie is left. The one place the two lines meet is in the sweep, as this page says: where the creek's line would run onto the apron or the cliff, the sweep holds the creek at the apron's foot. In the same step the sweep's apron changed (go-ahead `2026-12-11-apron-fit.md`): it holds a drawn share of the relief (0.45-0.6) and its slope falls as the cliff above it grows (fit: C3, slope = 14.3 - 0.0173 x cliff height), so its width is height over slope; its foot is then smoothed along the range (500 m, fit: the strip's bends) and the slope set from the smoothed foot, which leaves a steep south-edge apron on some Seeds (logged on the M03R card); try 4's apron (half the relief, none where the crest is low) was 0-300 m long.
++ 
+++**Layer 3, item 1, 2026-12-11** (go-ahead `.claude/go-ahead/2026-12-11-dip-valleys.md`): the dip-slope valleys are `dips.py` (`term()`), from stream `dip.place`. One soft hollow per crest saddle (half-way between neighbouring peaks; heads under 250 m apart thinned), each with its own depth, width, length, splay and snake. It reads the crest line's x and the peaks' y, never a height. Where two hollows meet, the deeper one wins (a soft max), so a crossing is never doubled.
+++
++ Before the split, `crest.py` (try 4) made two items at once: the crest line (planform, trend, peaks and saddles, the peak shapes) and the sweep (the whole cross-section). Within the crest line, the trend and the peaks read each other (the summit's trend height is set from its peak's drop, line 100; the other peaks are capped below the trend, line 110): that is inside one item and is allowed. Every read across the two items:
++ 
++ | Read in `crest.py` (try 4) | Under the rule |
++diff --git a/Tools/pgen/__init__.py b/Tools/pgen/__init__.py
++index 1c2a3e7..648e29d 100644
++--- a/Tools/pgen/__init__.py
+++++ b/Tools/pgen/__init__.py
++@@ -1,13 +1,13 @@
++ """The Patch generator: layers of feature lines (the comparison step, 2026-12-11).
++ 
++ One pure entry: generate(seed, dials) -> heights. Items today: the crest line (crest.py), the
++-valley line (valley.py) and the sweep (sweep.py). This is the only place items are put together
++-(COMPOSITION.md).
+++valley line (valley.py), the sweep (sweep.py) and the dip-slope valleys (dips.py). This is the
+++only place items are put together (COMPOSITION.md).
++ """
++ 
++ from typing import Any, NamedTuple
++ 
++-from . import crest, sweep, valley
+++from . import crest, dips, sweep, valley
++ from .shape import F, Y
++ from .valley import Dials
++ 
++@@ -30,8 +30,9 @@ def build(seed: int, dials: Dials | None = None) -> Crest:
++         return out
++ 
++     zs, info = sweep.sweep(seed, ln.xc, ridge, vl.xv, vl.low)
++-    z = zs + crest.peaks(ln)
++-    return Crest(z, ln.xc, ln.trend(Y), {"seed": seed, **ln.info, **vl.info, **info})
+++    zd, dinfo = dips.term(seed, ln.xc, ln.pk)
+++    z = zs + crest.peaks(ln) + zd
+++    return Crest(z, ln.xc, ln.trend(Y), {"seed": seed, **ln.info, **vl.info, **info, **dinfo})
++ 
++ 
++ def generate(seed: int, dials: Dials | None = None) -> F:
++diff --git a/Tools/pgen/dips.py b/Tools/pgen/dips.py
++new file mode 100644
++index 0000000..d64027f
++--- /dev/null
+++++ b/Tools/pgen/dips.py
++@@ -0,0 +1,58 @@
+++"""Layer 3, item 1: the dip-slope valleys (go-ahead `.claude/go-ahead/2026-12-11-dip-valleys.md`).
+++
+++Each valley is one soft hollow: broad, with a rounded cross-section, heading at a saddle of the
+++crest line and running west about square to the crest, with its own turn off square (splay), one
+++slow snake, a length and a depth, fading out westward. Heads closer than 250 m are thinned out.
+++It reads the crest line for positions only (its x per row and the peaks' y) and never a height
+++(COMPOSITION.md): its depth is its own draw.
+++"""
+++
+++from typing import Any
+++
+++import numpy as np
+++
+++from .shape import SIZE, F, X, Y
+++from .streams import stream
+++
+++GAP = 250.0  # m, the least gap between heads (04's check c: C3's gaps are 220-1520 m)
+++
+++
+++def term(seed: int, xc: F, pk: F) -> tuple[F, dict[str, Any]]:
+++    """The valleys' term (zero or negative, m) and the drawn values."""
+++    p = np.sort(pk)
+++    heads = (p[1:] + p[:-1]) / 2  # the saddles: half-way between neighbouring peaks
+++    heads = heads[(heads > -400) & (heads < SIZE + 400)]
+++    r = stream(seed, "dip.place")
+++    n = len(heads)
+++    depth = r.uniform(25, 50, n)  # m
+++    width = r.uniform(100, 160, n)  # m, the cross-section's sigma at the head
+++    length = r.uniform(1000, 2500, n)  # m, west of the crest
+++    splay = r.uniform(-0.3, 0.5, n)  # m north per m west
+++    amp = r.uniform(30, 120, n)  # m, the snake
+++    wave = r.uniform(800, 1600, n)  # m
+++    phase = r.uniform(0, 2 * np.pi, n)
+++    keep = np.ones(n, bool)
+++    for i in range(1, n):
+++        last = heads[:i][keep[:i]]
+++        keep[i] = not len(last) or heads[i] - last[-1] >= GAP
+++    t = np.maximum(xc[:, None] - X[None, :], 0.0)  # m west of the crest
+++    cuts = []
+++    for k in np.flatnonzero(keep):
+++        yc = heads[k] + splay[k] * t + amp[k] * np.sin(2 * np.pi * t / wave[k] + phase[k])
+++        yc -= amp[k] * np.sin(phase[k])  # the head stays at its saddle
+++        w = width[k] * (1 + 0.5 * t / length[k])
+++        head = 1 - np.exp(-0.5 * (t / 150.0) ** 2)  # no cut east of the crest; full 300 m west
+++        fade = np.exp(-((t / length[k]) ** 2))
+++        cuts.append(depth[k] * head * fade * np.exp(-0.5 * ((Y[:, None] - yc) / w) ** 2))
+++    if not cuts:
+++        return np.zeros((len(Y), len(X))), {"dip_heads_y": []}
+++    # Where two hollows meet, the deeper one wins (a soft max), so a crossing is never doubled.
+++    c = np.array(cuts)
+++    z: F = -5.0 * np.log(np.exp(c / 5.0).sum(axis=0) - (len(cuts) - 1))
+++    info = {
+++        "dip_heads_y": heads[keep].round().tolist(),
+++        "dip_depth_m": depth[keep].round(1).tolist(),
+++        "dip_length_m": length[keep].round().tolist(),
+++        "dip_splay": splay[keep].round(2).tolist(),
+++    }
+++    return z, info
++diff --git a/Tools/pgen/streams.py b/Tools/pgen/streams.py
++index 07e0242..3385352 100644
++--- a/Tools/pgen/streams.py
+++++ b/Tools/pgen/streams.py
++@@ -13,6 +13,7 @@ STREAMS = {
++     "crest.peak_shapes": 4,  # the saddle level (first draw), then each peak's width west
++     "crest.peak_east": 5,  # the peaks' width down the cliff, south and north
++     "valley.line": 6,  # the creek's line: start, bearing, bends
+++    "dip.place": 7,  # the dip-slope valleys: depth, width, length, splay, snake per saddle
++ }
++ 
++ 
++diff --git a/Tools/pgen/test_items.py b/Tools/pgen/test_items.py
++index 1048fa9..dda4851 100644
++--- a/Tools/pgen/test_items.py
+++++ b/Tools/pgen/test_items.py
++@@ -7,17 +7,17 @@ from pathlib import Path
++ 
++ import numpy as np
++ 
++-from . import crest, streams, sweep, valley
+++from . import crest, dips, streams, sweep, valley
++ from .shape import F
++ from .valley import Dials
++ 
++ SEEDS = (42, 101, 202, 303)
++-ITEMS = ("crest", "sweep", "valley")
+++ITEMS = ("crest", "dips", "sweep", "valley")
++ SHARED = {"shape", "streams"}
++ 
++ 
++-def terms(seed: int, dials: Dials) -> tuple[F, F]:
++-    """(the sweep's term, the peaks' term), as generate() puts them together."""
+++def terms(seed: int, dials: Dials) -> tuple[F, F, F]:
+++    """(the sweep's term, the peaks' term, the dips' term), as generate() puts them together."""
++     ln = crest.line(seed)
++     vl = valley.line(seed, dials)
++ 
++@@ -25,10 +25,11 @@ def terms(seed: int, dials: Dials) -> tuple[F, F]:
++         out: F = ln.trend(v) - ln.B
++         return out
++ 
++-    return sweep.sweep(seed, ln.xc, ridge, vl.xv, vl.low)[0], crest.peaks(ln)
+++    zs = sweep.sweep(seed, ln.xc, ridge, vl.xv, vl.low)[0]
+++    return zs, crest.peaks(ln), dips.term(seed, ln.xc, ln.pk)[0]
++ 
++ 
++-def with_stream(name: str, seed: int, dials: Dials) -> tuple[F, F]:
+++def with_stream(name: str, seed: int, dials: Dials) -> tuple[F, F, F]:
++     """The terms with one stream renumbered to an unused number."""
++     old = streams.STREAMS[name]
++     streams.STREAMS[name] = 1000
++@@ -42,18 +43,26 @@ def test_locality() -> None:
++     """A changed stream or dial moves its own item's term and its dependents' only. The sweep
++     reads the crest line, so a crest stream may move it; but the sweep never reads the peaks'
++     east width, so crest.peak_east moves the peaks' term alone. The valley line's stream and dials
++-    move the sweep only."""
+++    move the sweep only. The dips read the crest line's positions only, so crest.section,
+++    crest.peak_east, the valley line and the Dials leave them be; dip.place moves them alone."""
++     for seed in SEEDS:
++         d = Dials()
++-        s0, p0 = terms(seed, d)
++-        s1, p1 = with_stream("crest.section", seed, d)
++-        assert np.array_equal(p0, p1) and not np.array_equal(s0, s1), seed
++-        s1, p1 = with_stream("crest.peak_east", seed, d)
++-        assert np.array_equal(s0, s1) and not np.array_equal(p0, p1), seed
++-        s1, p1 = with_stream("valley.line", seed, d)
++-        assert np.array_equal(p0, p1) and not np.array_equal(s0, s1), seed
++-        s1, p1 = terms(seed, Dials(base_south=360.0, base_north=300.0))
++-        assert np.array_equal(p0, p1) and not np.array_equal(s0, s1), seed
+++        s0, p0, d0 = terms(seed, d)
+++        s1, p1, d1 = with_stream("crest.section", seed, d)
+++        assert np.array_equal(p0, p1) and np.array_equal(d0, d1), seed
+++        assert not np.array_equal(s0, s1), seed
+++        s1, p1, d1 = with_stream("crest.peak_east", seed, d)
+++        assert np.array_equal(s0, s1) and np.array_equal(d0, d1), seed
+++        assert not np.array_equal(p0, p1), seed
+++        for s1, p1, d1 in (
+++            with_stream("valley.line", seed, d),
+++            terms(seed, Dials(base_south=360.0, base_north=300.0)),
+++        ):
+++            assert np.array_equal(p0, p1) and np.array_equal(d0, d1), seed
+++            assert not np.array_equal(s0, s1), seed
+++        s1, p1, d1 = with_stream("dip.place", seed, d)
+++        assert np.array_equal(s0, s1) and np.array_equal(p0, p1), seed
+++        assert not np.array_equal(d0, d1), seed
++ 
++ 
++ def test_imports() -> None:
++```
++
++## Pictures (open each with Read)
++- D:\Unreal\Projects\PGenAusLandscape\.scratch\dip-valleys\out\dips_try1_plain.png (860821 bytes, sha256 7d4d872cc0f522de)
++- D:\Unreal\Projects\PGenAusLandscape\.scratch\dip-valleys\out\dips_try1_highlight.png (896829 bytes, sha256 b03a0e4c0af0991f)
++
++## Taste record (the author's past rulings, verbatim)
++Screen is ON: you may send back on look. Each look reason names the taste row or reference picture the work breaks. The author still signs every pass; list each look send-back with its picture.
++
++# Taste record
++
++The author's past rulings on how the Patch looks. The reviewer screens a claimed pass against it before the author sees it, and the author still signs every visible pass (ledger D14, amended 2026-12-11: "Claude screens; you still sign").
++
++screen: on (trial to the milestone close, from 2026-12-11)
++
++- **Who reads it:** the `claim-review` reviewer only, passed in with `brief.py review --taste`. It never goes in a builder's brief, because examples narrow what a builder tries.
++- **Fail trigger:** the author sees a look send-back on a sheet and says they'd have accepted it. Then this line becomes `screen: off (<date>, <try>)`, and the author sees every try again.
++- **Adding a row:** the author's words verbatim, found in the prompt log (`brief.py yardstick`), with the prompt id. Nothing else: no restatement, no verdict label, no reading. Claude's own readings never go in this file.
++
++## Reference picture
++
++- C3 plain hillshade, 20 m: `Resources/Docs/Visuals/m03-reading/c3_20m_plain.jpg`
++
++## Rulings
++
++| # | Date, prompt | The author's words (verbatim, the whole record) | Picture |
++|---|---|---|---|
++| 1 | 2026-12-08, q-d32ed4 | "X is better" | `D:/clean-vs-harness-sealed/seed42_whole_C3_X_Y.jpg`, `D:/clean-vs-harness-sealed/seed42_se_C3_X_Y.jpg` |
++| 2 | 2026-11-28, q-91d507 | "this is being way to fiddly trying to exactly match c3." … "the only issue i see by eye is the ravine: its too straight in bearing and not squigly enough along its shape" | none |
++| 3 | 2026-11-28, q-01904a | "Apron looos good. Creek looks like seismograph. The amplitude is too big" | none |
++| 4 | 2026-11-20, q-2aed90 | "to my eye the output in step three shows too little amplitude in its waves (the crest is too straight)" | none |
++
++Notes (provenance only; how to read the words is the reviewer's job):
++- Row 1 picture file names: `seed42_*_C3_X_Y.jpg`, Seed 42, plain hillshade, 20 m.
++- Rows 2-4 name no picture: the logs don't record which file the author was looking at.
++- Cut 2026-12-11 (author: "cut"): three rulings on how to compare (blur vs blur, compare images before presenting, "not a visual check"), because they aren't about look.
++
++## Not added
++
++- **Forms 1-5 as accepted shapes.** The map treats them as passed. `Tools/relief/ARCHITECTURE.md` §2.1 marks forms 3, 4, 5 and E1 "**needs author sign-off**", and no sign-off was found in the prompt log. The author, 2026-12-11 (closing ticket 21): "I can't really judge whether the heightfields look correct taste wise. I can only point out perceived discrepancies", then "Which I have done in the past and the changes have reflected that and got us closer to target". So they don't go in as accepted shapes: a signed pass means no discrepancy seen, not correct. The discrepancies the author named are the rows above.
++
++Reference pictures (open each with Read):
++- D:\Unreal\Projects\PGenAusLandscape\Resources\Docs\Visuals\m03-reading\c3_20m_plain.jpg (sha256 a7e30a52c5c15e61)
++- D:\clean-vs-harness-sealed\seed42_whole_C3_X_Y.jpg (sha256 54e6bc28a67e198b)
++- D:\clean-vs-harness-sealed\seed42_se_C3_X_Y.jpg (sha256 7791afb78e291e7c)
+diff --git a/.scratch/dip-valleys/run.py b/.scratch/dip-valleys/run.py
+new file mode 100644
+index 0000000..9ae6ade
+--- /dev/null
++++ b/.scratch/dip-valleys/run.py
+@@ -0,0 +1,78 @@
++"""Layer 3 dips run: heights for Seeds 42, 101, 202, 303 into out/<tag>/, plus two checks.
++Run from Tools/: PYTHONPATH=. ../.pgen-venv/Scripts/python.exe ../.scratch/dip-valleys/run.py <tag>
++Pit check: priority-flood fill (as 04's check b) on the 10 m heights, with and without the dips
++term; the deepest fill and the area filled over 1 m. Spacing: 04's check c on the Patch (20 m block
++mean, sigma 40 m, the line 600 m west of the crest minus a 1 km running mean; valleys = lowest within
+++-150 m and 10 m under the lower flanking high within 800 m)."""
++import heapq
++import json
++import sys
++from pathlib import Path
++
++import numpy as np
++
++from pgen import build, crest, dips
++
++OUT = Path(__file__).resolve().parent / "out" / sys.argv[1]
++OUT.mkdir(parents=True, exist_ok=True)
++
++
++def fill(z):
++    nr, nc = z.shape
++    zf = z.copy(); seen = np.zeros(z.shape, bool); h = []
++    for r in range(nr):
++        for c in range(nc):
++            if r in (0, nr - 1) or c in (0, nc - 1):
++                heapq.heappush(h, (z[r, c], r, c)); seen[r, c] = True
++    while h:
++        zc, r, c = heapq.heappop(h)
++        for dr in (-1, 0, 1):
++            for dc in (-1, 0, 1):
++                rr, cc = r + dr, c + dc
++                if 0 <= rr < nr and 0 <= cc < nc and not seen[rr, cc]:
++                    seen[rr, cc] = True
++                    zf[rr, cc] = max(z[rr, cc], zc)
++                    heapq.heappush(h, (zf[rr, cc], rr, cc))
++    return zf - z
++
++
++def blur(a, s):
++    r = int(np.ceil(3 * s)); k = np.exp(-0.5 * (np.arange(-r, r + 1) / s) ** 2); k /= k.sum()
++    p = np.pad(a, r, mode="reflect")
++    p = np.apply_along_axis(lambda v: np.convolve(v, k, mode="valid"), 0, p)
++    return np.apply_along_axis(lambda v: np.convolve(v, k, mode="valid"), 1, p)
++
++
++def spacing(z, xc):
++    zb = blur(z.reshape(200, 2, 200, 2).mean(axis=(1, 3)), 2.0)
++    cf = xc.reshape(200, 2).mean(axis=1) / 20 - 0.5
++    line = np.array([np.interp(cf[r] - 30, np.arange(200), zb[r]) for r in range(200)])
++    ok = cf - 30 >= 0
++    n = 51; hh = n // 2; c = np.concatenate([[0], np.cumsum(np.pad(line, (hh, hh), mode="edge"))])
++    det = line - (c[n:] - c[:-n]) / n
++    mins = [r for r in range(7, 193) if ok[r] and det[r] == det[r - 7:r + 8].min()
++            and min(det[max(0, r - 40):r].max(), det[r + 1:r + 41].max()) - det[r] >= 10]
++    ym = 4000 - (np.array(mins) + 0.5) * 20
++    sp = -np.diff(ym)
++    return ym.round().tolist(), (float(sp.std() / sp.mean()) if len(sp) > 2 else None)
++
++
++res = {}
++for s in (42, 101, 202, 303):
++    z, xc, h, info = build(s)
++    np.savez_compressed(OUT / f"seed{s}.npz", z=z, xc=xc, h=h)
++    (OUT / f"seed{s}.json").write_text(json.dumps(info, indent=1, default=float))
++    ln = crest.line(s)
++    zd = dips.term(s, ln.xc, ln.pk)[0]
++    f1, f0 = fill(z), fill(z - zd)
++    # harder case: the dips alone on a plane falling west at 80 m/km (gentler than any dip slope here)
++    fp = fill(zd + 0.08 * (np.arange(400) * 10.0)[None, :])
++    ys, cv = spacing(z, xc)
++    res[s] = {"heads_y": info["dip_heads_y"], "deepest_cut_m": round(float(-zd.min()), 1),
++              "pit_max_m_with": round(float(f1.max()), 2), "pit_max_m_without": round(float(f0.max()), 2),
++              "pit_area_over_1m_ha_with": round(float((f1 > 1).sum() * 0.01), 2),
++              "pit_area_over_1m_ha_without": round(float((f0 > 1).sum() * 0.01), 2),
++              "pit_max_m_dips_on_plane": round(float(fp.max()), 2),
++              "valleys_600m_west_y": ys, "spacing_cv": None if cv is None else round(cv, 2)}
++    print(s, res[s])
++(OUT / "measure.json").write_text(json.dumps(res, indent=1))
+diff --git a/Tools/pgen/COMPOSITION.md b/Tools/pgen/COMPOSITION.md
+index 67ea313..ff02ae2 100644
+--- a/Tools/pgen/COMPOSITION.md
++++ b/Tools/pgen/COMPOSITION.md
+@@ -45,6 +45,8 @@ The heights are: the sweep, plus the crest line's peak term, plus every placed s
+ 
+ **Layer 2, 2026-12-11** (go-ahead `.claude/go-ahead/2026-12-11-valley-line.md`): the valley line is `valley.py` (`line()`: the creek's x per row from stream `valley.line`, and its long profile from the two dials, which moved here from the sweep). The sweep reads it in place of the fixed floor width, so the valley tie is gone: no cross-item tie is left. The one place the two lines meet is in the sweep, as this page says: where the creek's line would run onto the apron or the cliff, the sweep holds the creek at the apron's foot. In the same step the sweep's apron changed (go-ahead `2026-12-11-apron-fit.md`): it holds a drawn share of the relief (0.45-0.6) and its slope falls as the cliff above it grows (fit: C3, slope = 14.3 - 0.0173 x cliff height), so its width is height over slope; its foot is then smoothed along the range (500 m, fit: the strip's bends) and the slope set from the smoothed foot, which leaves a steep south-edge apron on some Seeds (logged on the M03R card); try 4's apron (half the relief, none where the crest is low) was 0-300 m long.
+ 
++**Layer 3, item 1, 2026-12-11** (go-ahead `.claude/go-ahead/2026-12-11-dip-valleys.md`): the dip-slope valleys are `dips.py` (`term()`), from stream `dip.place`. One soft hollow per crest saddle (half-way between neighbouring peaks; heads under 250 m apart thinned), each with its own depth, width, length, splay and snake. It reads the crest line's x and the peaks' y, never a height. Where two hollows meet, the deeper one wins (a soft max), so a crossing is never doubled.
++
+ Before the split, `crest.py` (try 4) made two items at once: the crest line (planform, trend, peaks and saddles, the peak shapes) and the sweep (the whole cross-section). Within the crest line, the trend and the peaks read each other (the summit's trend height is set from its peak's drop, line 100; the other peaks are capped below the trend, line 110): that is inside one item and is allowed. Every read across the two items:
+ 
+ | Read in `crest.py` (try 4) | Under the rule |
+diff --git a/Tools/pgen/__init__.py b/Tools/pgen/__init__.py
+index 1c2a3e7..648e29d 100644
+--- a/Tools/pgen/__init__.py
++++ b/Tools/pgen/__init__.py
+@@ -1,13 +1,13 @@
+ """The Patch generator: layers of feature lines (the comparison step, 2026-12-11).
+ 
+ One pure entry: generate(seed, dials) -> heights. Items today: the crest line (crest.py), the
+-valley line (valley.py) and the sweep (sweep.py). This is the only place items are put together
+-(COMPOSITION.md).
++valley line (valley.py), the sweep (sweep.py) and the dip-slope valleys (dips.py). This is the
++only place items are put together (COMPOSITION.md).
+ """
+ 
+ from typing import Any, NamedTuple
+ 
+-from . import crest, sweep, valley
++from . import crest, dips, sweep, valley
+ from .shape import F, Y
+ from .valley import Dials
+ 
+@@ -30,8 +30,9 @@ def build(seed: int, dials: Dials | None = None) -> Crest:
+         return out
+ 
+     zs, info = sweep.sweep(seed, ln.xc, ridge, vl.xv, vl.low)
+-    z = zs + crest.peaks(ln)
+-    return Crest(z, ln.xc, ln.trend(Y), {"seed": seed, **ln.info, **vl.info, **info})
++    zd, dinfo = dips.term(seed, ln.xc, ln.pk)
++    z = zs + crest.peaks(ln) + zd
++    return Crest(z, ln.xc, ln.trend(Y), {"seed": seed, **ln.info, **vl.info, **info, **dinfo})
+ 
+ 
+ def generate(seed: int, dials: Dials | None = None) -> F:
+diff --git a/Tools/pgen/dips.py b/Tools/pgen/dips.py
+new file mode 100644
+index 0000000..355b16d
+--- /dev/null
++++ b/Tools/pgen/dips.py
+@@ -0,0 +1,60 @@
++"""Layer 3, item 1: the dip-slope valleys (go-ahead `.claude/go-ahead/2026-12-11-dip-valleys.md`).
++
++Each valley is one soft hollow: broad, with a rounded cross-section, heading at a saddle of the
++crest line and running west about square to the crest, with its own turn off square (splay), one
++slow snake, a length and a depth, fading out westward. Heads closer than 250 m are thinned out.
++It reads the crest line for positions only (its x per row and the peaks' y) and never a height
++(COMPOSITION.md): its depth is its own draw.
++"""
++
++from typing import Any
++
++import numpy as np
++
++from .shape import SIZE, F, X, Y
++from .streams import stream
++
++GAP = 250.0  # m, the least gap between heads (04's check c: C3's gaps are 220-1520 m)
++
++
++def term(seed: int, xc: F, pk: F) -> tuple[F, dict[str, Any]]:
++    """The valleys' term (zero or negative, m) and the drawn values."""
++    p = np.sort(pk)
++    heads = (p[1:] + p[:-1]) / 2  # the saddles: half-way between neighbouring peaks
++    heads = heads[(heads > -400) & (heads < SIZE + 400)]
++    r = stream(seed, "dip.place")
++    n = len(heads)
++    depth = r.uniform(
++        30, 60, n
++    )  # m (try 2: read as C3 is, try 1's 25-50 came out 23-41 against 36)
++    width = r.uniform(100, 160, n)  # m, the cross-section's sigma at the head
++    length = r.uniform(1000, 2500, n)  # m, west of the crest
++    splay = r.uniform(-0.2, 0.8, n)  # m north per m west (C3 reads 0-0.66, p10-p90)
++    amp = r.uniform(50, 150, n)  # m, the snake
++    wave = r.uniform(900, 2000, n)  # m
++    phase = r.uniform(0, 2 * np.pi, n)
++    keep = np.ones(n, bool)
++    for i in range(1, n):
++        last = heads[:i][keep[:i]]
++        keep[i] = not len(last) or heads[i] - last[-1] >= GAP
++    t = np.maximum(xc[:, None] - X[None, :], 0.0)  # m west of the crest
++    cuts = []
++    for k in np.flatnonzero(keep):
++        yc = heads[k] + splay[k] * t + amp[k] * np.sin(2 * np.pi * t / wave[k] + phase[k])
++        yc -= amp[k] * np.sin(phase[k])  # the head stays at its saddle
++        w = width[k] * (1 + 0.5 * t / length[k])
++        head = 1 - np.exp(-0.5 * (t / 150.0) ** 2)  # no cut east of the crest; full 300 m west
++        fade = np.exp(-((t / length[k]) ** 2))
++        cuts.append(depth[k] * head * fade * np.exp(-0.5 * ((Y[:, None] - yc) / w) ** 2))
++    if not cuts:
++        return np.zeros((len(Y), len(X))), {"dip_heads_y": []}
++    # Where two hollows meet, the deeper one wins (a soft max), so a crossing is never doubled.
++    c = np.array(cuts)
++    z: F = -5.0 * np.log(np.exp(c / 5.0).sum(axis=0) - (len(cuts) - 1))
++    info = {
++        "dip_heads_y": heads[keep].round().tolist(),
++        "dip_depth_m": depth[keep].round(1).tolist(),
++        "dip_length_m": length[keep].round().tolist(),
++        "dip_splay": splay[keep].round(2).tolist(),
++    }
++    return z, info
+diff --git a/Tools/pgen/streams.py b/Tools/pgen/streams.py
+index 07e0242..3385352 100644
+--- a/Tools/pgen/streams.py
++++ b/Tools/pgen/streams.py
+@@ -13,6 +13,7 @@ STREAMS = {
+     "crest.peak_shapes": 4,  # the saddle level (first draw), then each peak's width west
+     "crest.peak_east": 5,  # the peaks' width down the cliff, south and north
+     "valley.line": 6,  # the creek's line: start, bearing, bends
++    "dip.place": 7,  # the dip-slope valleys: depth, width, length, splay, snake per saddle
+ }
+ 
+ 
+diff --git a/Tools/pgen/test_items.py b/Tools/pgen/test_items.py
+index 1048fa9..dda4851 100644
+--- a/Tools/pgen/test_items.py
++++ b/Tools/pgen/test_items.py
+@@ -7,17 +7,17 @@ from pathlib import Path
+ 
+ import numpy as np
+ 
+-from . import crest, streams, sweep, valley
++from . import crest, dips, streams, sweep, valley
+ from .shape import F
+ from .valley import Dials
+ 
+ SEEDS = (42, 101, 202, 303)
+-ITEMS = ("crest", "sweep", "valley")
++ITEMS = ("crest", "dips", "sweep", "valley")
+ SHARED = {"shape", "streams"}
+ 
+ 
+-def terms(seed: int, dials: Dials) -> tuple[F, F]:
+-    """(the sweep's term, the peaks' term), as generate() puts them together."""
++def terms(seed: int, dials: Dials) -> tuple[F, F, F]:
++    """(the sweep's term, the peaks' term, the dips' term), as generate() puts them together."""
+     ln = crest.line(seed)
+     vl = valley.line(seed, dials)
+ 
+@@ -25,10 +25,11 @@ def terms(seed: int, dials: Dials) -> tuple[F, F]:
+         out: F = ln.trend(v) - ln.B
+         return out
+ 
+-    return sweep.sweep(seed, ln.xc, ridge, vl.xv, vl.low)[0], crest.peaks(ln)
++    zs = sweep.sweep(seed, ln.xc, ridge, vl.xv, vl.low)[0]
++    return zs, crest.peaks(ln), dips.term(seed, ln.xc, ln.pk)[0]
+ 
+ 
+-def with_stream(name: str, seed: int, dials: Dials) -> tuple[F, F]:
++def with_stream(name: str, seed: int, dials: Dials) -> tuple[F, F, F]:
+     """The terms with one stream renumbered to an unused number."""
+     old = streams.STREAMS[name]
+     streams.STREAMS[name] = 1000
+@@ -42,18 +43,26 @@ def test_locality() -> None:
+     """A changed stream or dial moves its own item's term and its dependents' only. The sweep
+     reads the crest line, so a crest stream may move it; but the sweep never reads the peaks'
+     east width, so crest.peak_east moves the peaks' term alone. The valley line's stream and dials
+-    move the sweep only."""
++    move the sweep only. The dips read the crest line's positions only, so crest.section,
++    crest.peak_east, the valley line and the Dials leave them be; dip.place moves them alone."""
+     for seed in SEEDS:
+         d = Dials()
+-        s0, p0 = terms(seed, d)
+-        s1, p1 = with_stream("crest.section", seed, d)
+-        assert np.array_equal(p0, p1) and not np.array_equal(s0, s1), seed
+-        s1, p1 = with_stream("crest.peak_east", seed, d)
+-        assert np.array_equal(s0, s1) and not np.array_equal(p0, p1), seed
+-        s1, p1 = with_stream("valley.line", seed, d)
+-        assert np.array_equal(p0, p1) and not np.array_equal(s0, s1), seed
+-        s1, p1 = terms(seed, Dials(base_south=360.0, base_north=300.0))
+-        assert np.array_equal(p0, p1) and not np.array_equal(s0, s1), seed
++        s0, p0, d0 = terms(seed, d)
++        s1, p1, d1 = with_stream("crest.section", seed, d)
++        assert np.array_equal(p0, p1) and np.array_equal(d0, d1), seed
++        assert not np.array_equal(s0, s1), seed
++        s1, p1, d1 = with_stream("crest.peak_east", seed, d)
++        assert np.array_equal(s0, s1) and np.array_equal(d0, d1), seed
++        assert not np.array_equal(p0, p1), seed
++        for s1, p1, d1 in (
++            with_stream("valley.line", seed, d),
++            terms(seed, Dials(base_south=360.0, base_north=300.0)),
++        ):
++            assert np.array_equal(p0, p1) and np.array_equal(d0, d1), seed
++            assert not np.array_equal(s0, s1), seed
++        s1, p1, d1 = with_stream("dip.place", seed, d)
++        assert np.array_equal(s0, s1) and np.array_equal(p0, p1), seed
++        assert not np.array_equal(d0, d1), seed
+ 
+ 
+ def test_imports() -> None:
+```
+
+## Pictures (open each with Read)
+- D:\Unreal\Projects\PGenAusLandscape\.scratch\dip-valleys\out\dips_try2_plain.png (863800 bytes, sha256 69638543e9348bfa)
+- D:\Unreal\Projects\PGenAusLandscape\.scratch\dip-valleys\out\dips_try2_highlight.png (899731 bytes, sha256 eaad279637f6d4ad)
+- D:\Unreal\Projects\PGenAusLandscape\.scratch\dip-valleys\out\dips_try1_plain.png (860821 bytes, sha256 7d4d872cc0f522de)
+
+## Taste record (the author's past rulings, verbatim)
+Screen is ON: you may send back on look. Each look reason names the taste row or reference picture the work breaks. The author still signs every pass; list each look send-back with its picture.
+
+# Taste record
+
+The author's past rulings on how the Patch looks. The reviewer screens a claimed pass against it before the author sees it, and the author still signs every visible pass (ledger D14, amended 2026-12-11: "Claude screens; you still sign").
+
+screen: on (trial to the milestone close, from 2026-12-11)
+
+- **Who reads it:** the `claim-review` reviewer only, passed in with `brief.py review --taste`. It never goes in a builder's brief, because examples narrow what a builder tries.
+- **Fail trigger:** the author sees a look send-back on a sheet and says they'd have accepted it. Then this line becomes `screen: off (<date>, <try>)`, and the author sees every try again.
+- **Adding a row:** the author's words verbatim, found in the prompt log (`brief.py yardstick`), with the prompt id. Nothing else: no restatement, no verdict label, no reading. Claude's own readings never go in this file.
+
+## Reference picture
+
+- C3 plain hillshade, 20 m: `Resources/Docs/Visuals/m03-reading/c3_20m_plain.jpg`
+
+## Rulings
+
+| # | Date, prompt | The author's words (verbatim, the whole record) | Picture |
+|---|---|---|---|
+| 1 | 2026-12-08, q-d32ed4 | "X is better" | `D:/clean-vs-harness-sealed/seed42_whole_C3_X_Y.jpg`, `D:/clean-vs-harness-sealed/seed42_se_C3_X_Y.jpg` |
+| 2 | 2026-11-28, q-91d507 | "this is being way to fiddly trying to exactly match c3." … "the only issue i see by eye is the ravine: its too straight in bearing and not squigly enough along its shape" | none |
+| 3 | 2026-11-28, q-01904a | "Apron looos good. Creek looks like seismograph. The amplitude is too big" | none |
+| 4 | 2026-11-20, q-2aed90 | "to my eye the output in step three shows too little amplitude in its waves (the crest is too straight)" | none |
+
+Notes (provenance only; how to read the words is the reviewer's job):
+- Row 1 picture file names: `seed42_*_C3_X_Y.jpg`, Seed 42, plain hillshade, 20 m.
+- Rows 2-4 name no picture: the logs don't record which file the author was looking at.
+- Cut 2026-12-11 (author: "cut"): three rulings on how to compare (blur vs blur, compare images before presenting, "not a visual check"), because they aren't about look.
+
+## Not added
+
+- **Forms 1-5 as accepted shapes.** The map treats them as passed. `Tools/relief/ARCHITECTURE.md` §2.1 marks forms 3, 4, 5 and E1 "**needs author sign-off**", and no sign-off was found in the prompt log. The author, 2026-12-11 (closing ticket 21): "I can't really judge whether the heightfields look correct taste wise. I can only point out perceived discrepancies", then "Which I have done in the past and the changes have reflected that and got us closer to target". So they don't go in as accepted shapes: a signed pass means no discrepancy seen, not correct. The discrepancies the author named are the rows above.
+
+Reference pictures (open each with Read):
+- D:\Unreal\Projects\PGenAusLandscape\Resources\Docs\Visuals\m03-reading\c3_20m_plain.jpg (sha256 a7e30a52c5c15e61)
+- D:\clean-vs-harness-sealed\seed42_whole_C3_X_Y.jpg (sha256 54e6bc28a67e198b)
+- D:\clean-vs-harness-sealed\seed42_se_C3_X_Y.jpg (sha256 7791afb78e291e7c)
diff --git a/.scratch/dip-valleys/run.py b/.scratch/dip-valleys/run.py
new file mode 100644
index 0000000..fc967a9
--- /dev/null
+++ b/.scratch/dip-valleys/run.py
@@ -0,0 +1,84 @@
+"""Layer 3 dips run: heights for Seeds 42, 101, 202, 303 into out/<tag>/, plus two checks.
+Run from Tools/: PYTHONPATH=. ../.pgen-venv/Scripts/python.exe ../.scratch/dip-valleys/run.py <tag>
+Pit check: priority-flood fill (as 04's check b) on the 10 m heights, with and without the dips
+term; the deepest fill and the area filled over 1 m. Spacing: 04's check c on the Patch (20 m block
+mean, sigma 40 m, the line 600 m west of the crest minus a 1 km running mean; valleys = lowest within
++-150 m and 10 m under the lower flanking high within 800 m)."""
+import heapq
+import json
+import sys
+from pathlib import Path
+
+import numpy as np
+
+from pgen import build, crest, dips
+
+OUT = Path(__file__).resolve().parent / "out" / sys.argv[1]
+OUT.mkdir(parents=True, exist_ok=True)
+
+
+def fill(z):
+    nr, nc = z.shape
+    zf = z.copy(); seen = np.zeros(z.shape, bool); h = []
+    for r in range(nr):
+        for c in range(nc):
+            if r in (0, nr - 1) or c in (0, nc - 1):
+                heapq.heappush(h, (z[r, c], r, c)); seen[r, c] = True
+    while h:
+        zc, r, c = heapq.heappop(h)
+        for dr in (-1, 0, 1):
+            for dc in (-1, 0, 1):
+                rr, cc = r + dr, c + dc
+                if 0 <= rr < nr and 0 <= cc < nc and not seen[rr, cc]:
+                    seen[rr, cc] = True
+                    zf[rr, cc] = max(z[rr, cc], zc)
+                    heapq.heappush(h, (zf[rr, cc], rr, cc))
+    return zf - z
+
+
+def blur(a, s):
+    r = int(np.ceil(3 * s)); k = np.exp(-0.5 * (np.arange(-r, r + 1) / s) ** 2); k /= k.sum()
+    p = np.pad(a, r, mode="reflect")
+    p = np.apply_along_axis(lambda v: np.convolve(v, k, mode="valid"), 0, p)
+    return np.apply_along_axis(lambda v: np.convolve(v, k, mode="valid"), 1, p)
+
+
+def spacing(z, xc):
+    zb = blur(z.reshape(200, 2, 200, 2).mean(axis=(1, 3)), 2.0)
+    cf = xc.reshape(200, 2).mean(axis=1) / 20 - 0.5
+    line = np.array([np.interp(cf[r] - 30, np.arange(200), zb[r]) for r in range(200)])
+    ok = cf - 30 >= 0
+    n = 51; hh = n // 2; c = np.concatenate([[0], np.cumsum(np.pad(line, (hh, hh), mode="edge"))])
+    det = line - (c[n:] - c[:-n]) / n
+    mins = [r for r in range(7, 193) if ok[r] and det[r] == det[r - 7:r + 8].min()
+            and min(det[max(0, r - 40):r].max(), det[r + 1:r + 41].max()) - det[r] >= 10]
+    ym = 4000 - (np.array(mins) + 0.5) * 20
+    sp = -np.diff(ym)
+    return ym.round().tolist(), (float(sp.std() / sp.mean()) if len(sp) > 2 else None)
+
+
+res = {}
+for s in (42, 101, 202, 303):
+    z, xc, h, info = build(s)
+    np.savez_compressed(OUT / f"seed{s}.npz", z=z, xc=xc, h=h)
+    (OUT / f"seed{s}.json").write_text(json.dumps(info, indent=1, default=float))
+    ln = crest.line(s)
+    zd = dips.term(s, ln.xc, ln.pk)[0]
+    f1, f0 = fill(z), fill(z - zd)
+    # harder case: the dips alone on a plane falling west at 80 m/km (gentler than any dip slope here)
+    plane = (np.arange(400) * 10.0)[None, :]
+    fp, fp20, fp0 = fill(zd + 0.08 * plane), fill(zd + 0.02 * plane), fill(zd)
+    ys, cv = spacing(z, xc)
+    hd = np.array([h for h in info["dip_heads_y"] if 0 <= h <= 4000]); hg = np.diff(hd)
+    hcv = round(float(hg.std() / hg.mean()), 2) if len(hg) > 1 else None
+    res[s] = {"heads_y": info["dip_heads_y"], "deepest_cut_m": round(float(-zd.min()), 1),
+              "pit_max_m_with": round(float(f1.max()), 2), "pit_max_m_without": round(float(f0.max()), 2),
+              "pit_area_over_1m_ha_with": round(float((f1 > 1).sum() * 0.01), 2),
+              "pit_area_over_1m_ha_without": round(float((f0 > 1).sum() * 0.01), 2),
+              "pit_max_m_dips_on_plane": round(float(fp.max()), 2),
+              "pit_max_m_dips_on_20m_per_km_plane": round(float(fp20.max()), 2),
+              "pit_max_m_dips_on_flat": round(float(fp0.max()), 2),
+              "heads_in_patch_spacing_cv": hcv,
+              "valleys_600m_west_y": ys, "spacing_cv": None if cv is None else round(cv, 2)}
+    print(s, res[s])
+(OUT / "measure.json").write_text(json.dumps(res, indent=1))
diff --git a/Tools/pgen/COMPOSITION.md b/Tools/pgen/COMPOSITION.md
index 67ea313..ff02ae2 100644
--- a/Tools/pgen/COMPOSITION.md
+++ b/Tools/pgen/COMPOSITION.md
@@ -45,6 +45,8 @@ The heights are: the sweep, plus the crest line's peak term, plus every placed s
 
 **Layer 2, 2026-12-11** (go-ahead `.claude/go-ahead/2026-12-11-valley-line.md`): the valley line is `valley.py` (`line()`: the creek's x per row from stream `valley.line`, and its long profile from the two dials, which moved here from the sweep). The sweep reads it in place of the fixed floor width, so the valley tie is gone: no cross-item tie is left. The one place the two lines meet is in the sweep, as this page says: where the creek's line would run onto the apron or the cliff, the sweep holds the creek at the apron's foot. In the same step the sweep's apron changed (go-ahead `2026-12-11-apron-fit.md`): it holds a drawn share of the relief (0.45-0.6) and its slope falls as the cliff above it grows (fit: C3, slope = 14.3 - 0.0173 x cliff height), so its width is height over slope; its foot is then smoothed along the range (500 m, fit: the strip's bends) and the slope set from the smoothed foot, which leaves a steep south-edge apron on some Seeds (logged on the M03R card); try 4's apron (half the relief, none where the crest is low) was 0-300 m long.
 
+**Layer 3, item 1, 2026-12-11** (go-ahead `.claude/go-ahead/2026-12-11-dip-valleys.md`): the dip-slope valleys are `dips.py` (`term()`), from stream `dip.place`. One soft hollow per crest saddle (half-way between neighbouring peaks; heads under 250 m apart thinned), each with its own depth, width, length, splay and snake. It reads the crest line's x and the peaks' y, never a height. Where two hollows meet, the deeper one wins (a soft max), so a crossing is never doubled.
+
 Before the split, `crest.py` (try 4) made two items at once: the crest line (planform, trend, peaks and saddles, the peak shapes) and the sweep (the whole cross-section). Within the crest line, the trend and the peaks read each other (the summit's trend height is set from its peak's drop, line 100; the other peaks are capped below the trend, line 110): that is inside one item and is allowed. Every read across the two items:
 
 | Read in `crest.py` (try 4) | Under the rule |
diff --git a/Tools/pgen/__init__.py b/Tools/pgen/__init__.py
index 1c2a3e7..648e29d 100644
--- a/Tools/pgen/__init__.py
+++ b/Tools/pgen/__init__.py
@@ -1,13 +1,13 @@
 """The Patch generator: layers of feature lines (the comparison step, 2026-12-11).
 
 One pure entry: generate(seed, dials) -> heights. Items today: the crest line (crest.py), the
-valley line (valley.py) and the sweep (sweep.py). This is the only place items are put together
-(COMPOSITION.md).
+valley line (valley.py), the sweep (sweep.py) and the dip-slope valleys (dips.py). This is the
+only place items are put together (COMPOSITION.md).
 """
 
 from typing import Any, NamedTuple
 
-from . import crest, sweep, valley
+from . import crest, dips, sweep, valley
 from .shape import F, Y
 from .valley import Dials
 
@@ -30,8 +30,9 @@ def build(seed: int, dials: Dials | None = None) -> Crest:
         return out
 
     zs, info = sweep.sweep(seed, ln.xc, ridge, vl.xv, vl.low)
-    z = zs + crest.peaks(ln)
-    return Crest(z, ln.xc, ln.trend(Y), {"seed": seed, **ln.info, **vl.info, **info})
+    zd, dinfo = dips.term(seed, ln.xc, ln.pk)
+    z = zs + crest.peaks(ln) + zd
+    return Crest(z, ln.xc, ln.trend(Y), {"seed": seed, **ln.info, **vl.info, **info, **dinfo})
 
 
 def generate(seed: int, dials: Dials | None = None) -> F:
diff --git a/Tools/pgen/dips.py b/Tools/pgen/dips.py
new file mode 100644
index 0000000..c391956
--- /dev/null
+++ b/Tools/pgen/dips.py
@@ -0,0 +1,60 @@
+"""Layer 3, item 1: the dip-slope valleys (go-ahead `.claude/go-ahead/2026-12-11-dip-valleys.md`).
+
+Each valley is one soft hollow: broad, with a rounded cross-section, heading at a saddle of the
+crest line and running west about square to the crest, with its own turn off square (splay), one
+slow snake, a length and a depth, fading out westward. Heads closer than 250 m are thinned out.
+It reads the crest line for positions only (its x per row and the peaks' y) and never a height
+(COMPOSITION.md): its depth is its own draw.
+"""
+
+from typing import Any
+
+import numpy as np
+
+from .shape import SIZE, F, X, Y
+from .streams import stream
+
+GAP = 250.0  # m, the least gap between heads (04's check c: C3's gaps are 220-1520 m)
+
+
+def term(seed: int, xc: F, pk: F) -> tuple[F, dict[str, Any]]:
+    """The valleys' term (zero or negative, m) and the drawn values."""
+    p = np.sort(pk)
+    heads = (p[1:] + p[:-1]) / 2  # the saddles: half-way between neighbouring peaks
+    heads = heads[(heads > -400) & (heads < SIZE + 400)]
+    r = stream(seed, "dip.place")
+    n = len(heads)
+    depth = r.uniform(
+        30, 60, n
+    )  # m (try 2: read as C3 is, try 1's 25-50 came out 23-41 against 36)
+    width = r.uniform(100, 160, n)  # m, the cross-section's sigma at the head
+    length = r.uniform(600, 1600, n)  # m (try 3: 1000-2500 read 800-1000 long, C3 reads 600)
+    splay = r.uniform(-0.2, 0.8, n)  # m north per m west (C3 reads 0-0.66, p10-p90)
+    amp = r.uniform(50, 150, n)  # m, the snake
+    wave = r.uniform(900, 2000, n)  # m
+    phase = r.uniform(0, 2 * np.pi, n)
+    keep = np.ones(n, bool)
+    for i in range(1, n):
+        last = heads[:i][keep[:i]]
+        keep[i] = not len(last) or heads[i] - last[-1] >= GAP
+    t = np.maximum(xc[:, None] - X[None, :], 0.0)  # m west of the crest
+    cuts = []
+    for k in np.flatnonzero(keep):
+        yc = heads[k] + splay[k] * t + amp[k] * np.sin(2 * np.pi * t / wave[k] + phase[k])
+        yc -= amp[k] * np.sin(phase[k])  # the head stays at its saddle
+        w = width[k] * (1 + 0.5 * t / length[k])
+        head = 1 - np.exp(-0.5 * (t / 150.0) ** 2)  # no cut east of the crest; full 300 m west
+        fade = np.exp(-((t / length[k]) ** 2))
+        cuts.append(depth[k] * head * fade * np.exp(-0.5 * ((Y[:, None] - yc) / w) ** 2))
+    if not cuts:
+        return np.zeros((len(Y), len(X))), {"dip_heads_y": []}
+    # Where two hollows meet, the deeper one wins (a soft max), so a crossing is never doubled.
+    c = np.array(cuts)
+    z: F = -5.0 * np.log(np.exp(c / 5.0).sum(axis=0) - (len(cuts) - 1))
+    info = {
+        "dip_heads_y": heads[keep].round().tolist(),
+        "dip_depth_m": depth[keep].round(1).tolist(),
+        "dip_length_m": length[keep].round().tolist(),
+        "dip_splay": splay[keep].round(2).tolist(),
+    }
+    return z, info
diff --git a/Tools/pgen/streams.py b/Tools/pgen/streams.py
index 07e0242..3385352 100644
--- a/Tools/pgen/streams.py
+++ b/Tools/pgen/streams.py
@@ -13,6 +13,7 @@ STREAMS = {
     "crest.peak_shapes": 4,  # the saddle level (first draw), then each peak's width west
     "crest.peak_east": 5,  # the peaks' width down the cliff, south and north
     "valley.line": 6,  # the creek's line: start, bearing, bends
+    "dip.place": 7,  # the dip-slope valleys: depth, width, length, splay, snake per saddle
 }
 
 
diff --git a/Tools/pgen/test_items.py b/Tools/pgen/test_items.py
index 1048fa9..dda4851 100644
--- a/Tools/pgen/test_items.py
+++ b/Tools/pgen/test_items.py
@@ -7,17 +7,17 @@ from pathlib import Path
 
 import numpy as np
 
-from . import crest, streams, sweep, valley
+from . import crest, dips, streams, sweep, valley
 from .shape import F
 from .valley import Dials
 
 SEEDS = (42, 101, 202, 303)
-ITEMS = ("crest", "sweep", "valley")
+ITEMS = ("crest", "dips", "sweep", "valley")
 SHARED = {"shape", "streams"}
 
 
-def terms(seed: int, dials: Dials) -> tuple[F, F]:
-    """(the sweep's term, the peaks' term), as generate() puts them together."""
+def terms(seed: int, dials: Dials) -> tuple[F, F, F]:
+    """(the sweep's term, the peaks' term, the dips' term), as generate() puts them together."""
     ln = crest.line(seed)
     vl = valley.line(seed, dials)
 
@@ -25,10 +25,11 @@ def terms(seed: int, dials: Dials) -> tuple[F, F]:
         out: F = ln.trend(v) - ln.B
         return out
 
-    return sweep.sweep(seed, ln.xc, ridge, vl.xv, vl.low)[0], crest.peaks(ln)
+    zs = sweep.sweep(seed, ln.xc, ridge, vl.xv, vl.low)[0]
+    return zs, crest.peaks(ln), dips.term(seed, ln.xc, ln.pk)[0]
 
 
-def with_stream(name: str, seed: int, dials: Dials) -> tuple[F, F]:
+def with_stream(name: str, seed: int, dials: Dials) -> tuple[F, F, F]:
     """The terms with one stream renumbered to an unused number."""
     old = streams.STREAMS[name]
     streams.STREAMS[name] = 1000
@@ -42,18 +43,26 @@ def test_locality() -> None:
     """A changed stream or dial moves its own item's term and its dependents' only. The sweep
     reads the crest line, so a crest stream may move it; but the sweep never reads the peaks'
     east width, so crest.peak_east moves the peaks' term alone. The valley line's stream and dials
-    move the sweep only."""
+    move the sweep only. The dips read the crest line's positions only, so crest.section,
+    crest.peak_east, the valley line and the Dials leave them be; dip.place moves them alone."""
     for seed in SEEDS:
         d = Dials()
-        s0, p0 = terms(seed, d)
-        s1, p1 = with_stream("crest.section", seed, d)
-        assert np.array_equal(p0, p1) and not np.array_equal(s0, s1), seed
-        s1, p1 = with_stream("crest.peak_east", seed, d)
-        assert np.array_equal(s0, s1) and not np.array_equal(p0, p1), seed
-        s1, p1 = with_stream("valley.line", seed, d)
-        assert np.array_equal(p0, p1) and not np.array_equal(s0, s1), seed
-        s1, p1 = terms(seed, Dials(base_south=360.0, base_north=300.0))
-        assert np.array_equal(p0, p1) and not np.array_equal(s0, s1), seed
+        s0, p0, d0 = terms(seed, d)
+        s1, p1, d1 = with_stream("crest.section", seed, d)
+        assert np.array_equal(p0, p1) and np.array_equal(d0, d1), seed
+        assert not np.array_equal(s0, s1), seed
+        s1, p1, d1 = with_stream("crest.peak_east", seed, d)
+        assert np.array_equal(s0, s1) and np.array_equal(d0, d1), seed
+        assert not np.array_equal(p0, p1), seed
+        for s1, p1, d1 in (
+            with_stream("valley.line", seed, d),
+            terms(seed, Dials(base_south=360.0, base_north=300.0)),
+        ):
+            assert np.array_equal(p0, p1) and np.array_equal(d0, d1), seed
+            assert not np.array_equal(s0, s1), seed
+        s1, p1, d1 = with_stream("dip.place", seed, d)
+        assert np.array_equal(s0, s1) and np.array_equal(p0, p1), seed
+        assert not np.array_equal(d0, d1), seed
 
 
 def test_imports() -> None:
```

## Pictures (open each with Read)
- D:\Unreal\Projects\PGenAusLandscape\.scratch\dip-valleys\out\dips_try3_plain.png (857795 bytes, sha256 20e29c748e389166)
- D:\Unreal\Projects\PGenAusLandscape\.scratch\dip-valleys\out\dips_try3_highlight.png (893558 bytes, sha256 a28ada2e04fde700)
- D:\Unreal\Projects\PGenAusLandscape\.scratch\dip-valleys\out\dips_try2_plain.png (863800 bytes, sha256 69638543e9348bfa)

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
