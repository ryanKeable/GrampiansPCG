# Review brief
You are the reviewer. You can only send back. Try to disprove the claim. You have no builder notes by design.
Reply with exactly one of: `send-back: <reasons, numbered>` or `no fault found`; then a section `What the author might rule the other way:` (one line each), then `Next prompt:` in five parts (what is wanted, where it was seen, what done looks like, what not to touch, how to prove it).

## Claim (the builder's one line)
Apron DEM reading, round 3 (after two send-backs on reporting): page sections 2-4 rewritten so each number names its file and key; C5 claim dropped; the non-C3 slope fit, the in-sample check and the mid-third gap stated; Seed figures traced to out/predict.json (predict.py) and try 3's measure.json. Check the reading before the page goes to the author.

## Criteria (as agreed at the go-ahead, verbatim)
# Layer 2, round 2: the apron sized as C3 shows it (half the relief, gentler under a taller cliff)

1. **Your words:** "B and note the mistakes for review at close of session" (B: measure C3's cliff and apron, then refit the apron; chosen as the one that matches the geology).
2. **Method:** the geology (saved research: the apron is debris shed from the range, `unverified` for this valley beyond that) gives the usual reading of a cliff-fed apron: it takes a share of the drop from crest to creek, it is gentler under a taller cliff, and the creek runs along its foot. Route, in the sweep only. Sources: DEM numbers are in `.scratch/apron-fit/out/fit.json` and `fit2.json` (key named in brackets) or 04's `sig_numbers.json`; Seed numbers are in `out/predict.json` and `.scratch/valley-line/out/try3/measure.json`.
   - **How it was measured:** `measure.py` applies 04's check_d (same thresholds: cliff cells over 25 deg within 800 m, apron to three cells under 3 deg, 150-cell window) to every row of the 16 km strip, where 04 ran it on C3's rows only, and adds a relief field (crest top less apron end). On C3's rows it gives 04's numbers (slope 9.0 / 10.5 / 15.2 deg against 04's 8.98 / 10.47 / 15.17; rho -0.55 both). Rows outside C3 use 04's crest tracker, which hasn't been checked there: those numbers are marked "tracker unverified".
   - **C3:** the apron holds about half the relief (`C3.apron_share_of_relief_p10_50_90`: 0.41 / 0.52 / 0.72). Its slope falls as the cliff grows (`C3.slope_deg_fit`): slope = 14.3 - 0.0173 x cliff height (deg, m), scatter 2.1 deg, rho -0.55.
   - **Rest of the strip, tracker unverified:** share 0.32 / 0.50 / 0.77, close to C3's; but the slope link is much weaker: slope = 11.6 - 0.0074 x cliff, scatter 5.7 deg, p10 slope 4.0 deg against C3's 9.0 (`not_C3_tracker_unverified`). The sweep uses C3's fit on every Seed (`fit:` C3).
   - **Checked on C3, in-sample** (`C3_thirds_model_check`): fed C3's measured relief by thirds and a fixed share of 0.5 (C3's own shares by third are about 0.56 / 0.54 / 0.48, from `fit.json`), the model gives 479 / 652 / 1152 m S / mid / N against the measured 440 / 1020 / 1160. The ends match; the middle third is 368 m (36 %) short, so the model doesn't reproduce how the widening is shaped, only its ends. The slope fit was made on the same rows, so this is not a test on new ground. The first reading I tried (width = 500 + 2.27 x cliff height, `fit.json`) gives 718 / 832 / 988 (270 m of widening against 720), so it is dropped.
   - **One wedge:** C3's 193 rows all lie in one wedge-shaped apron, so neighbouring rows aren't independent and "cliff feeds apron" can't be told apart from "both change along the wedge".
   - **In the sweep:** apron height = a share of the relief drawn per Seed (0.45-0.6, inside C3's spread), cliff = the rest; apron slope = 14.3 - 0.0173 x cliff plus a Seed offset within +-2 deg; apron width = height over slope. This replaces try 3's drawn lengths and the 0.6 cap. The creek stays held at the apron's foot.
3. **Hypothesis:** with the apron sized this way, the creek pulls away from the crest northward on most Seeds. Predicted before building (`predict.json`: each Seed's own relief by thirds, share 0.5): aprons widen 829 / 372 / 632 / 646 m (42 / 101 / 202 / 303) from south to north, against C3's 720. Wrong if the measured pull-away against the crest doesn't rise above try 3's (8.1 / 12.7 / 4.5 / 6.1 deg, low line bearing less crest bearing in try 3's `measure.json`) on at least 3 Seeds.
4. **Weak spot, said now:** the Seeds' crests stand lower than C3's in the south (relief 113-178 m in `predict.json`, against C3's south third 212 m in `fit.json`), so their south aprons come out 238-394 m wide against C3's 440 m. That is the crest layer's height, which you accepted; changing it is not in this round. The middle third may also come out narrow, as it does when the model is run on C3.
5. **Tries:** at most 3 (the count for this page). Each judged by the measure (pull-away, bends, fall against 13.5 m/km from the dials), the locality test, lint, then the sheet. Stop after 2 tries with no visible change.
6. **Who judges:** you, on the whole Patch. Try this: open `.scratch/valley-line/out/valley_apron1_plain.png` and look east of the cliff: does the dark apron band widen northward and the valley pull away from the crest, as in C3?
7. **level: Engineer** (on `crest-line`; no push).
8. **Out of scope:** the crest's heights; the creek's drawn line (`valley.py`); layers 3-5; `Tools/relief/`, `Tools/compare/`; Unreal.
9. **Reviews:** the DEM reading (`.scratch/apron-fit/`) checked by a fresh reviewer before you see this page (the project's rule; skipped last round); then one `claim-review` with the taste screen before you see the sheet.
10. **Code:** this session, no subagent. Owns `Tools/pgen/sweep.py`, `Tools/pgen/COMPOSITION.md`, `.scratch/apron-fit/`, `.scratch/valley-line/`, the M03R card. Ponytail: on. Commits by path.

## Project
- Judge on the card: `judge: author` (M03R). Seeds: all four.
- m03 lessons: worked 7 (forms reshaping shared ground took 4-7 tries): this is the 4th-6th try at the ground east of the cliff. Failed 22 (one dial can't fit every Seed): the apron is sized from each Seed's own cliff, not one fixed length.
- Page hash: `tools/ticket.py` doesn't exist yet; approved by your reply.

## The author's words (typed text only; pasted text is the session's)
# Yardstick: the author's prompts, typed text only

Project D:\Unreal\Projects\PGenAusLandscape; window 2026-12-11 to now; 96 prompts. Pasted text is marked and not quoted here; a quote found only in pasted text is the session's words, not the author's.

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

## Change since HEAD (HEAD 4035a64)
```
(no tracked changes)
```
New untracked files:
.claude/go-ahead/2026-12-10-rule-reject.md
.claude/go-ahead/2026-12-11-apron-fit.md
.claude/go-ahead/2026-12-11-pgen-env.md
.scratch/apron-fit/fit2.py
.scratch/apron-fit/measure.py
.scratch/apron-fit/out/fit.json
.scratch/apron-fit/out/fit2.json
.scratch/apron-fit/out/predict.json
.scratch/apron-fit/out/rows.json
.scratch/apron-fit/predict.py
.scratch/apron-fit/review/brief-reading-2.md
.scratch/apron-fit/review/brief-reading.md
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

```

## Pictures (open each with Read)
(none)
