# Review brief
You are the reviewer. You can only send back. Try to disprove the claim. You have no builder notes by design.
Reply with exactly one of: `send-back: <reasons, numbered>` or `no fault found`; then a section `What the author might rule the other way:` (one line each), then `Next prompt:` in five parts (what is wanted, where it was seen, what done looks like, what not to touch, how to prove it).

## Claim (the builder's one line)
M03N steps 1-3, try 2 (after review round 1 fixes, commit 6624049): every form in C3 and C5 is listed with a picture, place, script measures and what neighbouring cells do; each has one cited known method, its geological evidence and how it is graded; the generator builds form by form.

## Criteria (as agreed at the go-ahead, verbatim)
# Review criteria: the M03N plan (steps 1-3)

The card: Resources/Docs/Kanban/m03n-terrain-by-forms-2026-12-11.md. The method objective (the author's words, it wins): Resources/Docs/method-objective.md.
Claimed documents: Resources/Docs/Research/m03n-terrain-by-forms-2026-12-11--research-check.md and Resources/Docs/Kanban/m03n-terrain-by-forms-2026-12-11--forms-and-methods.md. Scripts: Tools/m03n/*.py.

1. The forms list names every form a person can pick out in C3 and C5 (open Tools/m03n/out/ref_c3_c5.png, Tools/m03n/out/ref_ring.png, Tools/m03n/out/geology_map.png), with a picture, a place, measures from a script, and what the neighbouring cells do to it. A missing form, or a measure not made by a script, is a fault.
2. Each form has one named, cited, known method and the geological evidence behind it. A claim marked checked must quote a source read; a claim without a read source must be marked unverified.
3. Each form says how it will be graded against C3/C5 (picture and measures as a loose benchmark).
4. The generator builds form by form (each form its own function, dials and random stream) so a single form can be fixed alone; check this in Tools/m03n/gen.py and by running Tools/m03n/test_forms.py (its result, with the commit it ran on, is in Tools/m03n/out/test_forms.txt).
5. Every dial range has a source or measure; values tuned to C3/C5 are marked fitted.
6. Plans and claims are compared by measuring, not argued; check that the card's Log entries match the scripts and outputs.

## The author's words (typed text only; pasted text is the session's)
# Yardstick: the author's prompts, typed text only

Project D:\Unreal\Projects\PGenAusLandscape; window 2026-12-11T00:00 to now; 129 prompts. Pasted text is marked and not quoted here; a quote found only in pasted text is the session's words, not the author's.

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

## q-843b1a | 2026-12-11T09:58:13Z | session d8e7b40a | typed
What decides the directional flow of a valley and why does c5/3 have more saddles?

## q-fa9345 | 2026-12-11T10:01:07Z | session d8e7b40a | typed
Sounds like everything is being randomly generated on chance rather than randomized off geological rules

## q-23ad99 | 2026-12-11T10:02:39Z | session d8e7b40a | typed
My god the circle jerk off bullshit I've had to deal with with this project.

## q-f76bf1 | 2026-12-11T10:05:25Z | session d8e7b40a | typed
Fuck no. No no no. 

Are there procedural generation engines and methods that already solve these issues? We gathered research on a tonne? Is it not in our findings anywhere??

## q-06e7e9 | 2026-12-11T10:08:10Z | session d8e7b40a | typed
We also built good base form with the original 1-5 , what is the difference?

## q-aec039 | 2026-12-11T10:09:56Z | session d8e7b40a | typed
Are you meant to build the base off dice rolls too or evidence based randomisation?

## q-2216d7 | 2026-12-11T10:13:19Z | session d8e7b40a | typed
Always evidence based using known existing methods would be most suitable to me. We've gotten off task so this needs to be formulated into a new prompt for a new session with strong guidelines and the ability to manage itself.

I'm going to bed and I'd like to see a final composition in the morning to judge on and we can work back from there.

We know the objective, we know the rules of the method. If you are in doubt go back to those two pillars

## q-e234ba | 2026-12-11T10:16:40Z | session f38454ee | typed
Read C:\Users\minion\AppData\Local\Temp\claude\s\927765474744\scratchpad\overnight-prompt.txt and follow it as your starting brief.

## q-4584e4 | 2026-12-11T10:16:42Z | session d8e7b40a | typed
I want to see the prompt before statting

## q-165cd8 | 2026-12-11T10:17:22Z | session d8e7b40a | typed
Show me the card in an artifact

## q-da6dd7 | 2026-12-11T11:06:42Z | session f38454ee | typed
I think I have bucket this whole experiment as AI is not capable yet

## q-8131b2 | 2026-12-11T11:09:13Z | session f38454ee | typed
No I mean this whole project. This has been going on for a month and it's just not working. I don't know what I am doing wrong to guide you and I guess I'm not experienced enough to do that either. But the whole project has been stalled for weeks and looks no closer. That's a fail in my books

## q-caedad | 2026-12-11T11:14:17Z | session f38454ee | typed
The old engine spun its wheels for a week or two trying to build form. 6 and it couldn't.

The method should have been simple enough:  

Using geological evidence and proven terrain generation methodologies, generate a height field that simulates the C3/C5 heightfield with that understanding that their neighbouring cells influence their structure.

Identify the forms and structures present in our reference relief and establish known methods to generate them. Forms being the cliffs, Cuesta, valley, creek and other identifiable elements

Use the references visual and DEM data as a guide and a loose benchmark to grade your development at both an individual form level and for the overall outcome

## q-ea27b9 | 2026-12-11T11:15:28Z | session f38454ee | typed
Write that down as a noted objective file so it doesn't drift or get lost for now. I don't want to repeat myself again

## q-d038c2 | 2026-12-11T11:24:22Z | session f38454ee | typed
No.

We can close out the current milestone and rule it abandoned.

Use this objective as the basis for the new milestone where we will start fresh.

Archive and ignore the old engine, the rebuild and all the lessons to this point. I want to stop conflating the context with stale and failed data

Use the research we gathered on the geological structure of the Grampians and verify any missing gaps.

Use the research we gathered on terrain generation methods and engine and verify any missing gaps

Measure and compare plans and claims, don't guess or assume to solve a problem

Be adversarial on review.

This all goes into the card 

When we are fresh and the card is prepared let me know and we will generate the prompt to execute the card

If I have missed anything or there are gaps. Let's solve them before building the prompt

## q-f63c3c | 2026-12-11T11:37:18Z | session f38454ee | typed
B but update the terminology to better fit the new objective for this milestone

## q-a60683 | 2026-12-11T11:39:27Z | session f38454ee | typed
Edit this time

## q-75cafa | 2026-12-11T12:06:29Z | session f38454ee | typed
A

## q-9c1b9a | 2026-12-11T12:07:55Z | session f38454ee | typed
B but adversarial reviewers screen each form first

## q-1a4653 | 2026-12-11T12:09:15Z | session f38454ee | typed
B

## q-5ae850 | 2026-12-11T12:10:05Z | session f38454ee | typed
B

## q-b7b709 | 2026-12-11T12:13:33Z | session f38454ee | typed
A

## q-e8269e | 2026-12-11T12:16:27Z | session f38454ee | typed
I can't make the edit on my phone so you must

## q-c5734b | 2026-12-11T12:17:46Z | session f38454ee | typed
One final note for the prompt. Scripts are deterministic, favour them over notes, memories and other references when building the generator

## q-ef7d00 | 2026-12-11T12:18:18Z | session f38454ee | typed
Prompt

## q-57560f | 2026-12-11T12:24:28Z | session f38454ee | typed
Great I am going to sleep. Kick it off in a new session with the objective to generate a completed relief set autonomously. I'll judge in the morning

## q-f6a4ab | 2026-12-11T12:25:32Z | session e7ae2a87 | typed
Read C:\Users\minion\AppData\Local\Temp\claude\s\518840592600\scratchpad\launch.txt and follow it as your starting brief.

## q-e1b737 | 2026-12-11T22:01:33Z | session 97044424 | typed
the last session got interrupted by a shutdown

## q-ba766d | 2026-12-11T22:04:27Z | session 97044424 | typed
A

## Change since e367c26 (HEAD 881802d)
```
...rrain-by-forms-2026-12-11--forms-and-methods.md |  26 +-
 .../Kanban/m03n-terrain-by-forms-2026-12-11.md     |   3 +
 ...-terrain-by-forms-2026-12-11--research-check.md |  10 +-
 Tools/m03n/gen.py                                  | 632 ++++++++++++---------
 Tools/m03n/measures.py                             |  20 +-
 Tools/m03n/test_forms.py                           |  61 ++
 6 files changed, 479 insertions(+), 273 deletions(-)
```
New untracked files: (only M03N paths kept; trim_brief.py)
Tools/m03n/review/brief_cliffs_r2.md
Tools/m03n/review/brief_creek_r2.md
Tools/m03n/review/brief_cuesta_r2.md
Tools/m03n/review/brief_dip_valleys_r2.md
Tools/m03n/review/brief_floor_r2.md
Tools/m03n/review/brief_hills_r2.md
Tools/m03n/review/brief_plan_r2.md
Tools/m03n/review/brief_scarp_r2.md
Tools/m03n/review/brief_west_r2.md

```diff
diff --git a/Resources/Docs/Kanban/m03n-terrain-by-forms-2026-12-11--forms-and-methods.md b/Resources/Docs/Kanban/m03n-terrain-by-forms-2026-12-11--forms-and-methods.md
index 24f1042..b28c185 100644
--- a/Resources/Docs/Kanban/m03n-terrain-by-forms-2026-12-11--forms-and-methods.md
+++ b/Resources/Docs/Kanban/m03n-terrain-by-forms-2026-12-11--forms-and-methods.md
@@ -14,27 +14,33 @@ Measures diagnose; the pictures are the benchmark. "Neighbours" says what the ce
 | 2 | Cuesta: crest and dip slope | `forms_ref/cuesta.png` | Crest north-south at 1.16 / 2.43 km | crest 461-913 (median 622) / 765-989 (866) m; bearing -3.7 / 12.7 deg; wander sd 85 / 134 m; notches 3 / 4; dip slope 0.31 / 0.29 over 960 / 1630 m | Serra Sandstone crest, Wartook Sandstone dip slope | The ridge runs on through the north and south cells: the crest enters and leaves the Patch |
 | 3 | Cliffs | `forms_ref/cliffs.png` | Top of the east face, on the high blocks | over 45 deg: 1.1 / 1.9 % of the window, 88 / 83 % of it on the scarp, on 41 / 76 % of rows | Serra Sandstone | - |
 | 4 | Scarp and footslope | `forms_ref/cuesta.png` (cross-section) | East of the crest | scarp drop 243 / 317 m over 740 / 790 m (90 % width); gradient 0.36 / 0.42 | Serra above, colluvium below | - |
-| 5 | Dip-slope valleys and spurs | `forms_ref/dip_valleys.png` | West face, running down-dip | spacing 556 / 375 m; depth 22 / 39 m | Wartook Sandstone | They run out into the west cells' plain |
-| 6 | Strike-valley floor | `forms_ref/floor_east.png` | East of the scarp foot | width 860 m (C3); about 10-40 m (C5, a narrow valley at the window's east edge) | Silverband Formation, alluvium | The floor runs on north and south through the neighbouring cells |
+| 5 | Dip-slope valleys and spurs | `forms_ref/dip_valleys.png` | West face, running down-dip | spacing 556 / 375 m; depth median 22 / 39 m, deepest tenth 51 / 93 m | Wartook Sandstone | They run out into the west cells' plain |
+| 6 | Strike-valley floor | `forms_ref/floor_east.png` | East of the scarp foot | width 860 m (C3); none in C5: the measure's 10-40 m is a narrow valley bottom, not a floor, so C5 counts as "floor pinched out" | Silverband Formation, alluvium | The floor runs on north and south through the neighbouring cells |
 | 7 | Creek | `forms_ref/drainage.png` | On the floor, 460 / 720 m east of the scarp foot | flows S (C3), N (C5); sinuosity 1.61 / 1.31 (on the D8 path); incision 1.1 / 6.0 m; outlet area 9.2 / 1.6 km2 | alluvium | Its catchment reaches into the north (C3) or south (C5) cells |
-| 8 | Eastern hills | `forms_ref/floor_east.png` | From about 3.0-3.5 km east | relief above the floor 175 / 150 m; roughness sd 16 / 14 m | Major Mitchell Sandstone (C3), Glen Hills Sandstone Member (C5) | The toe of the higher range in the east cells (Mount William Range, `unverified` name); the Patch shows only its edge |
+| 8 | Eastern hills | `forms_ref/floor_east.png` | From about 3.0-3.5 km east | counted east of the creek only: relief above the floor 167 / 130 m; roughness sd 18 / 11 m; share 0.15 / 0.10; they begin 2.0 / 0.8 km east of the crest | Major Mitchell Sandstone (C3), Glen Hills Sandstone Member (C5) | The toe of the higher range in the east cells (Mount William Range, `unverified` name); the Patch shows only its edge |
 
-Not split out: the small knob in C3's south-east (one hill on a mapped fault) is treated as part of the eastern hills. The C5 east face's parallel gullies are part of the scarp and footslope.
+Smaller features, each placed in a form above (call logged in the card):
+- C5's deep straight valley running south-east down the middle of the dip slope (`forms_ref/dip_valleys.png`): the deepest of the dip-slope valleys, carried by form 5's "deepest tenth" measure (93 m in C5). Not modelled as its own form; the generator's deepest tenth is graded against it.
+- C3's band of debris below the scarp, east of the crest: part of form 4, the footslope (Wood's debris slope).
+- C3's low foothill ridge on the west edge (about 0.3-0.6 km east): not modelled. It is a gap, listed for the author.
+- C5's branching gullies in the north-east hills: part of form 8; the hills are cut by stream power so they branch.
+- The small knob in C3's south-east (one hill on a mapped fault): part of form 8.
+- The C5 east face's parallel gullies: part of form 4.
 
 ## Step 3: one known method per form, and how it is graded
 
-The generator is `Tools/m03n/gen.py`: one function per form, each with its own dials (`Dials`, each range spanning C3 and C5 as measured) and its own random stream (the Seed plus the form's number), so one form can change without moving the others. The order of building is the order above, with the connections the reference shows: the dip slope eases into the lowland, the scarp meets the floor, the floor is shaped around the creek, the hills rise from the floor's east edge.
+The generator is `Tools/m03n/gen.py` (try 2). Each form has its own dials (one dataclass per form), its own random stream (the Seed plus the form's number), a `draw_<form>` that takes only the Seed and that form's dials, and a `build_<form>`. `Tools/m03n/test_forms.py` changes each of the 48 dials in turn and checks that no other form's draws move. Every dial carries a note in the code: the C3 and C5 measure it spans, "fitted" (set so the Seeds' measure lands in the C3-C5 range) or "unsourced" (a modelling choice). The one shared step is stream power: it cuts every form at once (water crosses form boundaries), with strength set per form from each form's own dials. The order of building is the order above, with the connections the reference shows: the dip slope eases into the lowland, the scarp meets the floor, the floor is shaped around the creek, the hills rise from the floor's east edge.
 
 | # | Form | Method | Evidence | Graded by |
 |---|---|---|---|---|
-| 1 | Western lowland | A plain at a base level, falling gently west | colluvium on the map | picture; lowland height and share |
+| 1 | Western lowland | A plain at a base level, lower to the south and west, with rough texture (method `unverified`) | colluvium on the map | picture; lowland height and share |
 | 2 | Cuesta | Feature curve plus profile: a crest line (bearing, three-sine wander) with a cross-section (Génevaux et al. 2013); crest height in blocks between notches; a hard caprock band along the crest | west dip and east face [VRO]; Serra crest (map) | picture and cross-section beside C3/C5; crest height range, notches, dip gradient, asymmetry |
 | 3 | Cliffs | Wood's free face at the top of the scarp where the crest is high, with crag roughness; the band barely creeps | "Easterly facing cliffs" [VRO] | picture; over-45-degree share and where it sits |
 | 4 | Scarp and footslope | Wood's slope: free face, then a waning debris slope meeting the floor | "scree slopes on the east" [VRO] | cross-section; scarp drop, width, gradient |
-| 5 | Dip-slope valleys | Stream power (Braun and Willett 2013) with creep (Perron et al. 2009 sets the spacing), rock strength varied by joints and faults | pinnate streams perpendicular to the dip slope [VRO] | picture; spacing and depth |
-| 6 | Floor | Fill to a base level, rising 1 % away from the creek | Silverband and alluvium (map); subsequent streams [VRO] | picture; floor width and height |
-| 7 | Creek | River first (Génevaux et al. 2013): a random-walk meander (Langbein and Leopold 1966) laid on the floor, carved 1-4 m | as above | picture with D8 flow on top; direction, sinuosity, incision |
-| 8 | Eastern hills | Fractal noise with a NNE grain, rising east from the floor's edge (Musgrave et al. 1989), then cut by the same stream power | Major Mitchell / Glen Hills (map) | picture; relief and roughness |
+| 5 | Dip-slope valleys | Stream power (Braun and Willett 2013) with creep (Perron et al. 2009 sets the spacing), rock strength varied by joints and faults | pinnate streams perpendicular to the dip slope [VRO] | picture; spacing, median depth, deepest tenth |
+| 6 | Floor | Fill to a base level, rising 1.5 % away from the creek; its width is what the scarp leaves before the hills begin, so it can pinch out as in C5 (method `unverified`) | Silverband and alluvium (map); subsequent streams [VRO] | picture; floor width and height |
+| 7 | Creek | River first (Génevaux et al. 2013): a random-walk meander (Langbein and Leopold 1966) laid on the floor, carved 1-6 m | as above | picture with D8 flow on top; direction, sinuosity, incision |
+| 8 | Eastern hills | Fractal noise with a NNE grain, rising east from the floor's edge (Musgrave et al. 1989, citation `unverified`), kept below the crest, then cut by the same stream power | Major Mitchell / Glen Hills (map) | picture; relief and roughness |
 
 **Plans compared by measuring.** Each change during the first build was judged on the four Seeds' measures (`Tools/m03n/table.py`) and the form pictures beside C3/C5, and is logged in the card. Examples: creep added for valley spacing (about 190 m to 390-500 m; C3/C5 375-556 m); creep kept off the intact dip surface (the dip slope's cross-section straightened on Seeds 42 and 101; 202 and 303 stay more peaked than C3/C5).
 
diff --git a/Resources/Docs/Kanban/m03n-terrain-by-forms-2026-12-11.md b/Resources/Docs/Kanban/m03n-terrain-by-forms-2026-12-11.md
index 64cc51b..c7433df 100644
--- a/Resources/Docs/Kanban/m03n-terrain-by-forms-2026-12-11.md
+++ b/Resources/Docs/Kanban/m03n-terrain-by-forms-2026-12-11.md
@@ -142,3 +142,6 @@ Everything in `_archive/m03-abandoned-2026-12-11/` and `Resources/Docs/_archive/
 - Call: one function per form plus one stream-power stage with per-form strength; a full landscape-evolution run on dipping layers is not used (it makes every form at once, the failure `method-objective.md` names).
 - Call: the lint hook's strict typing was met by typing the code; no lint config change, no `--no-verify`.
 - Build 1 measured on four Seeds beside C3/C5: creep added (valley spacing about 190 m to 390-500 m, C3/C5 375-556 m); creep kept off the intact dip surface; scarp made to meet the floor (floor width 50-160 m to 460-1290 m); base levels set as heights, not drops (lowest ground 129 m to 274-286 m, C3/C5 263-304 m). Output `out/forms_gen/r1/`, commit d4f74aa, heights sha1 56c6a383fd (same on a second run).
+- Fault found (harness, not fixed around in the tool): `~/.claude/bin/brief.py review` lists every untracked file in the repo and ignores `--path`, so each brief was 3.5 MB (other sessions' archive files). Briefs were trimmed by `Tools/m03n/review/trim_brief.py` to M03N paths only; nothing else changed. Reviewers were told to read their brief file in full rather than receive it pasted (same text, keeps the builder's context small).
+- Review round 1 (12 Dec, about 00:30): the plan (steps 1-3) and all eight forms sent to fresh `reviewer` agents (sonnet; the builder is opus) in parallel. Verdicts in `Tools/m03n/review/verdicts.md`.
+- 2026-12-12, run interrupted by a shutdown at about 00:22. State: try 2 generator committed (392b3b2, independence test ok); try-2 pictures in `Tools/m03n/out/forms_gen/r2/` uncommitted (old `t2f/` staged for deletion); try 2 not yet reviewed; no morning note. Resuming session's read of `r2/relief_set.png` (not a review): creek a thin incised line on a uniform floor (C3: wide flat low floor); scarp a narrow wall (C5: broad blocky high ground); west lowland to about 204 m, below C3/C5 (263-304 m). Author asked: resume, stop for the author's look, or other.
diff --git a/Resources/Docs/Research/m03n-terrain-by-forms-2026-12-11--research-check.md b/Resources/Docs/Research/m03n-terrain-by-forms-2026-12-11--research-check.md
index e3665c7..8973971 100644
--- a/Resources/Docs/Research/m03n-terrain-by-forms-2026-12-11--research-check.md
+++ b/Resources/Docs/Research/m03n-terrain-by-forms-2026-12-11--research-check.md
@@ -30,15 +30,17 @@ Step 1 of `Kanban/m03n-terrain-by-forms-2026-12-11.md`. Each question names the
 
 | Form | Known method | Source and status |
 |---|---|---|
-| Cuesta (crest line and cross-section) | A ridge built from a feature curve (the crest) and a profile across it | Génevaux et al. 2013, "Terrain generation using procedural models based on hydrology", ACM TOG 32(4) 143, doi 10.1145/2461912.2461996: terrain "generated from a simple initial sketch" (**checked**, abstract via HAL hal-01339224). Hnaidi et al. 2010 (feature curves): DOI not found, `unverified` |
-| Scarp profile with cliff and scree | Wood's slope elements: waxing slope, free face (cliff), constant debris slope, waning footslope | Wood, A. 1942, "The development of hillside slopes", Proc. Geologists' Association 53, 128-139, doi 10.1016/S0016-7878(42)80019-X (**checked** citation; content from secondary sources) |
-| Scarp retreat in layered rock (why a scarp keeps its form) | Stream power plus hillslope transport over layers of different hardness | Tucker and Slingerland 1994, JGR (escarpment retreat; **checked** via search summary of the PSU copy); Perne et al. 2017, Earth Surf. Dynam. 5, 85-100, CC BY 3.0 (**checked**: "retreat rates on either side of a contact are equal") |
-| Dip-slope valleys, footslope gullies, dissection of the hills | Stream-power incision, solved implicitly in receiver order | Braun and Willett 2013, Geomorphology 180-181, 170-179, doi 10.1016/j.geomorph.2012.10.008 (**checked** citation and method via conference abstract and Landlab docs; abstract page not reachable) |
+| Cuesta (crest line and cross-section) | A ridge built from a feature curve (the crest) and a profile across it | Génevaux et al. 2013, "Terrain generation using procedural models based on hydrology", ACM TOG 32(4) 143, doi 10.1145/2461912.2461996: citation **checked** (HAL hal-01339224); the abstract read says terrain is "generated from a simple initial sketch" and does not itself describe feature curves or a river-first order, so those method details are `unverified`. Hnaidi et al. 2010 (feature curves): DOI not found, `unverified` |
+| Scarp profile with cliff and scree | Wood's slope elements: waxing slope, free face (cliff), constant debris slope, waning footslope | Wood, A. 1942, "The development of hillside slopes", Proc. Geologists' Association 53, 128-139, doi 10.1016/S0016-7878(42)80019-X (citation **checked**; the paper was not read, so the slope elements as used here are `unverified`) |
+| Scarp retreat in layered rock (why a scarp keeps its form) | Stream power plus hillslope transport over layers of different hardness | Tucker and Slingerland 1994, JGR (escarpment retreat; `unverified`: only a search summary was seen, no quote read); Perne et al. 2017, Earth Surf. Dynam. 5, 85-100, CC BY 3.0 (**checked**: "retreat rates on either side of a contact are equal") |
+| Dip-slope valleys, footslope gullies, dissection of the hills | Stream-power incision, solved implicitly in receiver order | Braun and Willett 2013, Geomorphology 180-181, 170-179, doi 10.1016/j.geomorph.2012.10.008 (citation `unverified` in this session: the abstract page was not reachable and no quote was read; the method as coded follows the paper's implicit receiver-order scheme as commonly described) |
+| Valley spacing on the dip slope | Creep against stream power sets a characteristic valley spacing | Perron, Kirchner and Dietrich 2009, "Formation of evenly spaced ridges and valleys", Nature 460, 502-505 (citation `unverified`: not read this session) |
 | Hillslope smoothing | Linear diffusion of height | Culling 1960, J. Geology (citation `unverified`: publisher page refused) |
 | Creek path | Sine-generated meander curve | Langbein and Leopold 1966, USGS Professional Paper 422-H, doi 10.3133/pp422H: "direction angles are sine functions of channel distance" (**checked**, USGS record) |
 | Flow and channels (to find and check the creek) | Priority-flood filling, D8 steepest descent | Barnes et al. 2014, Computers & Geosciences 62; O'Callaghan and Mark 1984 (citations `unverified`: publisher pages refused) |
 | Eastern hills | Fractal (fBm) noise | Musgrave, Kolb and Mace 1989, SIGGRAPH (citation `unverified`: ACM page refused) |
 | Strike-valley floor | Fill to a base level (alluvial floor) | Geology as above [VRO-CU]; no graphics paper read for it: method named, source `unverified` |
+| Western lowland | A plain at a base level west of the dip-slope foot | Geology (colluvium, by script); no method source read: `unverified` |
 
 **So what for the Patch.** Each form gets its own primitive and dials; the drainage forms are cut by one stream-power stage whose strength is set per form, so a form can be fixed alone.
 
diff --git a/Tools/m03n/gen.py b/Tools/m03n/gen.py
index d037639..e56e85d 100644
--- a/Tools/m03n/gen.py
+++ b/Tools/m03n/gen.py
@@ -1,14 +1,20 @@
 """M03N generator: a Patch (4x4 km, 10 m cells) built form by form from a Seed and dials.
 
-Each form is one function with its own dials and its own random stream (Seed plus form number),
-so changing one form's dials or method leaves every other form's draws unchanged.
+Each form has its own dials (one dataclass), its own random stream (the Seed plus the form's
+number) and two functions: draw_<form> takes only the Seed and that form's dials and returns
+every random value the form uses; build_<form> turns the draws into heights, given the forms
+it connects to. So a change to one form's dials or method never moves another form's draws
+(checked by test_forms.py).
+
 Order and connections follow the reference relief, west to east: western lowland, dip slope
-with its valleys, crest, scarp with cliffs, footslope, strike-valley floor with its creek,
+with its valleys, crest, cliffs and scarp, footslope, strike-valley floor with its creek,
 eastern hills. The forms that reach in from neighbouring cells (lowland, eastern hills, the
 ridge's ends) are built on a 1 km margin around the Patch, and the Patch shows only its part.
 
+Dial notes: "C3 a, C5 b" = measured by forms_ref.py; "fitted" = set so the Seeds' measure
+lands in the C3-C5 range; "unsourced" = a modelling choice with no source or measure.
+
 Run: Tools/.venv/Scripts/python.exe Tools/m03n/gen.py 42 101 202 303
-Writes out/gen/seed_<s>.npy (Patch heights, metres) and out/gen/seed_<s>_stages.png.
 """
 
 from __future__ import annotations
@@ -32,258 +38,370 @@ FORM_IDS = {
     "creek": 5,
     "hills": 6,
     "west": 7,
+    "scarp": 8,
 }
+R = tuple[float, float]
+
+
+@dataclass
+class WestDials:
+    level_m: R = (180.0, 250.0)  # fitted: lowland share C3 0.017, C5 0.028 (heights 279-323)
+    south_fall_m_per_km: R = (0.0, 25.0)  # fitted: C3/C5 lowland lies in the south half
+    west_fall_m_per_km: R = (20.0, 40.0)  # unsourced
+    texture_m: float = 15.0  # fitted: lowland share C3 0.017, C5 0.028 (rough foot ground)
+    k_scale: float = 0.8  # unsourced: dip valleys run on into the lowland
+
+
+@dataclass
+class CuestaDials:
+    crest_x_km: R = (1.1, 2.5)  # C3 1.16, C5 2.43
+    bearing_deg: R = (-4.0, 13.0)  # C3 -3.7, C5 12.7
+    wander_m: R = (85.0, 135.0)  # sd: C3 85, C5 134
+    height_m: R = (680.0, 890.0)  # median: C3 622, C5 866; fitted +30 for notches and wear
+    trend_m_per_km: R = (-60.0, 60.0)  # fitted: crest range C3 461-913, C5 765-989
+    notches: tuple[int, int] = (3, 4)  # C3 3, C5 4
+    notch_depth_m: R = (70.0, 130.0)  # fitted: to show as >= 25 m notches
+    notch_sigma_km: R = (0.08, 0.15)  # unsourced
+    block_offset_m: R = (-40.0, 110.0)  # fitted: high blocks, C3 north, C5 spread
+    block_edge_km: float = 0.3  # unsourced
+    dip_gradient: R = (0.28, 0.32)  # C3 0.31, C5 0.29
+    caprock_m: float = 120.0  # unsourced: Serra Sandstone band east of the crest line
+
+
+@dataclass
+class CliffDials:
+    rows_share: R = (0.41, 0.76)  # C3 0.41, C5 0.76
+    height_m: R = (25.0, 55.0)  # fitted: over-45 deg share C3 1.1 %, C5 1.9 %
+    crag_m: float = 14.0  # fitted by eye to C3/C5 crag texture
+    face_deg: float = 70.0  # unsourced
+    k_rock: float = 3e-6  # unsourced: hard quartz sandstone
+    rock_creep: float = 0.02  # fitted: a free face must stay steep (over-45 deg share)
+
+
+@dataclass
+class ScarpDials:
+    meets_floor_m: R = (1000.0, 1250.0)  # fitted: 90 % width C3 740, C5 790 (about 0.65 x)
+    waning_power: float = 2.2  # unsourced: shape of Wood's waning slope
+    k: float = 3e-5  # unsourced
+
+
+@dataclass
+class ValleyDials:
+    k: float = 0.55e-4  # fitted: spacing C3 556, C5 375; depth C3 22, C5 39
+    spread: float = 0.3  # fitted: log-sd of rock strength (jointing, VRO)
+    m: float = 0.5  # unsourced: usual stream-power area exponent
+    steps: int = 40  # fitted with k
+    dt: float = 2000.0  # model time per step
+    creep_passes: int = 16  # fitted: spacing (Perron et al. 2009)
+    intact_creep: float = 0.1  # unsourced: spurs (intact dip surface) barely creep
+    seed_relief_m: float = 14.0  # fitted: broad spurs and long valleys
+    seed_wavelength_m: float = 700.0  # fitted: as above
+
+
+@dataclass
+class FloorDials:
+    level_m: R = (340.0, 420.0)  # C3 350, C5 419
+    gradient: R = (0.004, 0.012)  # unsourced: along strike; sign drawn per Seed
+    wobble: float = 0.3  # unsourced: width varies along strike
+    cross: float = 0.015  # unsourced: floor rises away from the creek
+
+
+@dataclass
+class CreekDials:
+    depth_m: R = (1.0, 6.0)  # C3 1.1, C5 6.0
+    angle_rad: R = (0.9, 1.3)  # fitted: sinuosity C3 1.61, C5 1.31
+    wavelength_km: R = (0.5, 0.9)  # unsourced
+    place: R = (0.25, 0.65)  # where across the floor: C3 gap 460 m of 860 m
+
+
+@dataclass
+class HillDials:
+    relief_m: R = (200.0, 260.0)  # fitted: in-Patch relief C3 167, C5 130
+    gap_km: R = (0.8, 2.0)  # hills start east of the crest: C3 and C5, hills_start_from_crest_m
+    margin_wobble_km: float = 0.25  # unsourced: irregular west margin
+    below_crest_m: float = 20.0  # unsourced: hills stay below the crest (C3, C5 pictures)
+    k: float = 4e-5  # fitted: dissected like C5's north-east
 
 
 @dataclass
 class Dials:
-    """Author-set ranges a Seed draws within. Each range spans C3 and C5 as measured by
-    forms_ref.py (out/forms_ref/measures.json); "fitted" marks a value tuned to C3/C5."""
-
-    crest_x_km: tuple[float, float] = (1.1, 2.5)  # C3 1.16, C5 2.43
-    crest_bearing_deg: tuple[float, float] = (-4.0, 13.0)  # C3 -3.7, C5 12.7
-    crest_wander_m: tuple[float, float] = (85.0, 135.0)  # sd: C3 85, C5 134
-    crest_height_m: tuple[float, float] = (620.0, 870.0)  # median: C3 622, C5 866
-    crest_trend_m_per_km: tuple[float, float] = (-90.0, 90.0)  # fitted: C3 rises ~110/km north
-    block_offset_m: tuple[float, float] = (-60.0, 110.0)  # fitted: C3 crest 461-913, C5 765-989
-    notches: tuple[int, int] = (3, 4)  # C3 3, C5 4 (>= 25 m deep)
-    notch_depth_m: tuple[float, float] = (60.0, 140.0)  # fitted to the notch count above
-    dip_gradient: tuple[float, float] = (0.28, 0.32)  # C3 0.31, C5 0.29
-    west_level_m: tuple[float, float] = (275.0, 330.0)  # lowland height: C3 323, C5 279
-    scarp_width_m: tuple[float, float] = (1250.0, 1450.0)  # fitted: 90 % width C3 740, C5 790
-    floor_level_m: tuple[float, float] = (340.0, 420.0)  # floor height: C3 350, C5 419
-    hills_start_km: tuple[float, float] = (2.8, 3.4)  # where the eastern hills begin: C3, C5
-    cliff_rows_share: tuple[float, float] = (0.4, 0.76)  # C3 0.41, C5 0.76
-    cliff_height_m: tuple[float, float] = (40.0, 90.0)  # fitted to the >45 deg share 1.1-1.9 %
-    floor_width_m: tuple[float, float] = (100.0, 1100.0)  # C5 narrow, C3 median 860
-    footslope_m: tuple[float, float] = (150.0, 450.0)  # creek gap from scarp foot: C3 460
-    hills_relief_m: tuple[float, float] = (200.0, 260.0)  # fitted: in-Patch relief C3 175, C5 150
-    creek_depth_m: tuple[float, float] = (1.0, 4.0)  # incision: C3 1.1, C5 6.0 (narrow V)
-    creek_sinuosity_rad: tuple[float, float] = (0.6, 1.0)  # meander angle; C3 sinuosity 1.6
-    floor_gradient: tuple[float, float] = (0.004, 0.012)  # along strike, sign drawn per Seed
-    # Stream power (Braun and Willett 2013), per form zone: K in 1/yr-ish model units.
-    k_dip: float = 0.8e-4
-    k_scarp: float = 3e-5
-    k_hills: float = 3e-5
-    sp_m: float = 0.5
-    sp_steps: int = 30
-    sp_dt: float = 2000.0
-    texture_m: float = 8.0  # seed relief that stream power grows into valleys
-    k_spread: float = 0.3  # log-sd of rock strength along the ridge
-    texture_wavelength_m: float = 450.0  # fitted: C3 valley spacing 556, C5 375
-    diffuse: int = 16  # creep passes per step; with k_* sets valley spacing (Perron et al. 2009)
-    crag_m: float = 14.0  # rough rock on the cliff band
-    k_rock: float = 3e-6  # cliff band: hard quartz sandstone
-    floor_cross: float = 0.01  # floor rises 1 % away from the creek
-    rock_texture_m: float = 1.2  # bedrock roughness after erosion
-    knobs: dict[str, Any] = field(default_factory=dict)
+    west: WestDials = field(default_factory=WestDials)
+    cuesta: CuestaDials = field(default_factory=CuestaDials)
+    cliffs: CliffDials = field(default_factory=CliffDials)
+    scarp: ScarpDials = field(default_factory=ScarpDials)
+    valleys: ValleyDials = field(default_factory=ValleyDials)
+    floor: FloorDials = field(default_factory=FloorDials)
+    creek: CreekDials = field(default_factory=CreekDials)
+    hills: HillDials = field(default_factory=HillDials)
 
 
 def rng_for(seed: int, form: str) -> np.random.Generator:
     return np.random.default_rng([seed, FORM_IDS[form]])
 
 
-def u(rng: np.random.Generator, r: tuple[float, float]) -> float:
+def u(rng: np.random.Generator, r: R) -> float:
     return float(rng.uniform(r[0], r[1]))
 
 
-def fbm(rng: np.random.Generator, shape: tuple[int, int], beta: float, corner_m: float) -> Arr:
+def fbm(rng: np.random.Generator, beta: float, corner_m: float) -> Arr:
     """Spectral fractal noise (Musgrave et al. 1989 style), unit sd, flat below the corner."""
-    h, w = shape
-    ky = np.fft.fftfreq(h, CELL_M)[:, None]
-    kx = np.fft.rfftfreq(w, CELL_M)[None, :]
+    ky = np.fft.fftfreq(SIZE, CELL_M)[:, None]
+    kx = np.fft.rfftfreq(SIZE, CELL_M)[None, :]
     k = np.hypot(kx, ky)
     k0 = 1.0 / corner_m
     amp = np.where(k < k0, 1.0, (np.maximum(k, 1e-9) / k0) ** (-beta / 2))
     amp[0, 0] = 0
-    ph = rng.standard_normal((h, kx.size)) + 1j * rng.standard_normal((h, kx.size))
-    n = np.fft.irfft2(ph * amp, s=shape)
+    ph = rng.standard_normal((SIZE, kx.size)) + 1j * rng.standard_normal((SIZE, kx.size))
+    n = np.fft.irfft2(ph * amp, s=(SIZE, SIZE))
     return np.asarray(n / n.std(), dtype=np.float64)
 
 
-def rows_km() -> Arr:
+def axis_km() -> Arr:
     return np.asarray((np.arange(SIZE) - PAD) * CELL_M / 1000, dtype=np.float64)
 
 
-def cols_km() -> Arr:
-    return rows_km()
+# ---- draws: each takes only the Seed and its own dials ----
+
 
+def draw_west(seed: int, d: WestDials) -> dict[str, Any]:
+    rng = rng_for(seed, "west")
+    return {
+        "level": u(rng, d.level_m),
+        "south_fall": u(rng, d.south_fall_m_per_km),
+        "west_fall": u(rng, d.west_fall_m_per_km),
+        "noise": fbm(rng, 2.2, 300),
+    }
 
-def form_cuesta(seed: int, d: Dials) -> dict[str, Any]:
-    """Crest line and crest height along strike (feature curve, Genevaux et al. 2013)."""
+
+def draw_cuesta(seed: int, d: CuestaDials) -> dict[str, Any]:
     rng = rng_for(seed, "cuesta")
-    y = rows_km()
-    x0 = u(rng, d.crest_x_km)
-    bear = np.radians(u(rng, d.crest_bearing_deg))
-    # North is row 0, so a crest bearing east of north moves east going north (up the rows).
-    xc = x0 + (2.0 - y) * np.tan(bear)
-    wander = np.zeros_like(y)
-    for _ in range(3):
-        lam = rng.uniform(1.5, 6.0)
-        wander += rng.uniform(0.5, 1.0) * np.sin(2 * np.pi * y / lam + rng.uniform(0, 2 * np.pi))
-    wander *= u(rng, d.crest_wander_m) / 1000 / max(float(wander.std()), 1e-6)
-    xc = xc + wander
-    hs = u(rng, d.crest_height_m) + u(rng, d.crest_trend_m_per_km) * (2.0 - y)
-    local = np.zeros_like(y)
     n = int(rng.integers(d.notches[0], d.notches[1] + 1))
-    centres = np.sort(rng.uniform(0.3, 3.7, n))
-    for c in centres:
-        local -= u(rng, d.notch_depth_m) * np.exp(-0.5 * ((y - c) / rng.uniform(0.18, 0.32)) ** 2)
-    local += 10 * gaussian_filter(rng.standard_normal(y.size), 4)
-    # High blocks: the crest between notches stands at different heights (C3's north block,
-    # C5's blocks); broad, so they lift the ridge for several hundred metres either side.
-    edges = np.r_[-1.0, centres, 5.0]
-    blocks = np.zeros_like(y)
-    for a, b in zip(edges[:-1], edges[1:], strict=True):
-        blocks += u(rng, d.block_offset_m) * ((y >= a) & (y < b))
-    blocks = gaussian_filter(blocks, 12)
     return {
-        "crest_x_km": xc,
-        "crest_z": hs + local + blocks,
-        "crest_blocks": blocks,
-        "crest_smooth": hs,
-        "crest_local": local,
+        "x0": u(rng, d.crest_x_km),
+        "bearing": np.radians(u(rng, d.bearing_deg)),
+        "sines": [
+            (rng.uniform(1.5, 6.0), rng.uniform(0.5, 1.0), rng.uniform(0, 2 * np.pi))
+            for _ in range(3)
+        ],
+        "wander": u(rng, d.wander_m),
+        "height": u(rng, d.height_m),
+        "trend": u(rng, d.trend_m_per_km),
+        "notch_at": np.sort(rng.uniform(0.3, 3.7, n)),
+        "notch_depth": [u(rng, d.notch_depth_m) for _ in range(n)],
+        "notch_sigma": [u(rng, d.notch_sigma_km) for _ in range(n)],
+        "blocks": [u(rng, d.block_offset_m) for _ in range(n + 1)],
+        "crest_noise": rng.standard_normal(SIZE),
         "dip_gradient": u(rng, d.dip_gradient),
-        "west_level": u(rng, d.west_level_m),
-        "scarp_width": u(rng, d.scarp_width_m),
-        "floor_level": u(rng, d.floor_level_m),
     }
 
 
-def form_cliffs(seed: int, d: Dials, cu: dict[str, Any]) -> Arr:
-    """Free-face height per row (Wood 1942): cliffs stand where the crest is high."""
+def draw_cliffs(seed: int, d: CliffDials) -> dict[str, Any]:
     rng = rng_for(seed, "cliffs")
-    share = u(rng, d.cliff_rows_share)
-    patch = cu["crest_z"][PAD:-PAD]
-    thr = np.percentile(patch, 100 * (1 - share))
-    hmax = u(rng, d.cliff_height_m)
-    t = np.clip((cu["crest_z"] - thr + 20) / 40, 0, 1)
-    return np.asarray(hmax * t * t * (3 - 2 * t), dtype=np.float64)
-
-
-def ridge(cu: dict[str, Any], cliff_h: Arr, east_level: Arr, west_level: Arr) -> Arr:
-    """The cuesta's cross-section on every row: dip slope west, scarp east.
-
-    West: straight dip slope at the drawn gradient, easing (soft minimum) into the lowland.
-    East (Wood 1942): free face of the cliff height, then a debris slope that wanes
-    and meets the floor at the scarp width (drop shape 1 - (1 - t)^2.5).
-    """
-    x = cols_km()[None, :] * 1000
-    xc = cu["crest_x_km"][:, None] * 1000
-    hc = cu["crest_smooth"][:, None]
-    d = x - xc
-    g = cu["dip_gradient"]
-    west_drop = np.maximum(hc - west_level[:, None], 50.0)
-    dw = np.clip(-d, 0, None)
-    soft = 60.0
-    drop_w = west_drop - soft * np.logaddexp(0, (west_drop - g * dw) / soft)
-    de = np.maximum(hc - east_level[:, None], 50.0)
-    hf = np.minimum(cliff_h[:, None], 0.6 * de)
-    wf = np.maximum(hf / np.tan(np.radians(70)), 1.0)
-    dpos = np.clip(d, 0, None)
-    face = hf * np.clip(dpos / wf, 0, 1)
-    t = np.clip((dpos - wf) / (cu["scarp_width"] - wf), 0, 1)
-    debris = (de - hf) * (1 - (1 - t) ** 2.5)
-    z = np.where(d < 0, hc - np.clip(drop_w, 0, None), hc - face - debris)
-    # Notches (saddles) cut the crest and fade within a few hundred metres of it.
-    z = z + cu["crest_local"][:, None] * np.exp(-np.abs(d) / 250.0)
-    z = z + cu["crest_blocks"][:, None] * np.exp(-np.abs(d) / 700.0)
-    # Waxing slope: round the crest over about 30 m.
-    return np.asarray(gaussian_filter(z, 1.5), dtype=np.float64)
+    return {
+        "share": u(rng, d.rows_share),
+        "height": u(rng, d.height_m),
+        "crag": 1 - np.abs(fbm(rng, 2.6, 400)),
+    }
+
+
+def draw_scarp(seed: int, d: ScarpDials) -> dict[str, Any]:
+    rng = rng_for(seed, "scarp")
+    return {"meets_floor": u(rng, d.meets_floor_m)}
 
 
-def form_floor(seed: int, d: Dials, cu: dict[str, Any]) -> dict[str, Any]:
-    """Strike-valley floor: a gentle alluvial surface along strike (fill to a base level)."""
+def draw_valleys(seed: int, d: ValleyDials) -> dict[str, Any]:
+    rng = rng_for(seed, "dip_valleys")
+    return {
+        "seed_relief": fbm(rng, 2.2, d.seed_wavelength_m),
+        "strength": fbm(rng, 3.0, 800),
+    }
+
+
+def draw_floor(seed: int, d: FloorDials) -> dict[str, Any]:
     rng = rng_for(seed, "floor")
-    y = rows_km()
-    sign = 1.0 if rng.random() < 0.5 else -1.0
-    grad = sign * u(rng, d.floor_gradient)
-    base = cu["floor_level"]
-    level = base + grad * (y - 2.0) * 1000
-    foot = u(rng, d.footslope_m)
-    hills_at = u(rng, d.hills_start_km)
-    width = np.clip(
-        (hills_at - float(np.median(cu["crest_x_km"])) - cu["scarp_width"] / 1000) * 1000,
-        d.floor_width_m[0],
-        d.floor_width_m[1],
-    )
-    wob = gaussian_filter(rng.standard_normal(y.size), 25)
-    wob *= 0.25 * width / max(float(wob.std()), 1e-6)
-    start = cu["crest_x_km"] + cu["scarp_width"] / 1000
     return {
-        "level": level,
-        "start_km": start,
-        "width_km": np.clip(width + wob, 0, None) / 1000,
-        "creek_off_km": min(foot, 0.8 * width) / 1000,
+        "level": u(rng, d.level_m),
+        "gradient": (1.0 if rng.random() < 0.5 else -1.0) * u(rng, d.gradient),
+        "wobble": rng.standard_normal(SIZE),
+    }
+
+
+def draw_creek(seed: int, d: CreekDials) -> dict[str, Any]:
+    rng = rng_for(seed, "creek")
+    return {
+        "depth": u(rng, d.depth_m),
+        "angle": u(rng, d.angle_rad),
+        "wavelength": u(rng, d.wavelength_km),
+        "place": u(rng, d.place),
+        "walk": rng.standard_normal(6000),
     }
 
 
-def form_hills(seed: int, d: Dials, fl: dict[str, Any]) -> Arr:
-    """Eastern hills: fractal noise with a NNE grain, rising east from the floor's edge."""
+def draw_hills(seed: int, d: HillDials) -> dict[str, Any]:
     rng = rng_for(seed, "hills")
-    x = cols_km()[None, :]
-    edge = (fl["start_km"] + fl["width_km"])[:, None]
-    relief = u(rng, d.hills_relief_m)
-    ramp = np.clip((x - edge) / 0.6, 0, None)
-    ramp = 1 - np.exp(-ramp * 2.2)
-    n = fbm(rng, (SIZE, SIZE), beta=3.2, corner_m=900)
-    # NNE grain: stretch the noise along about 25 degrees east of north.
-    n = gaussian_filter(n, (6, 2))
-    lumps = 0.65 + 0.35 * n
-    hills = fl["level"][:, None] + relief * 1.15 * ramp * lumps
-    return np.asarray(np.where(x > edge, hills, -1e9), dtype=np.float64)
-
-
-def form_west(seed: int, cu: dict[str, Any]) -> tuple[Arr, Arr]:
-    """Western lowland: a plain at the dip slope's foot, falling gently west."""
-    rng = rng_for(seed, "west")
-    x = cols_km()[None, :]
-    base = cu["west_level"]
-    level = np.full(SIZE, base)
-    plain = base - 15 * (np.clip(cu["crest_x_km"][:, None] - x, 0, None))
-    plain = plain + 4 * fbm(rng, (SIZE, SIZE), beta=3.0, corner_m=800)
-    return level, np.asarray(plain, dtype=np.float64)
+    return {
+        "relief": u(rng, d.relief_m),
+        "gap": u(rng, d.gap_km),
+        "margin": rng.standard_normal(SIZE),
+        "lumps": fbm(rng, 2.4, 700),
+        "grain": fbm(rng, 2.0, 300),
+    }
 
 
-def form_creek(seed: int, d: Dials, fl: dict[str, Any]) -> tuple[Arr, Arr, float]:
-    """Creek path on the floor: a sine-generated meander (Langbein and Leopold 1966)."""
-    rng = rng_for(seed, "creek")
-    om = u(rng, d.creek_sinuosity_rad)
-    wavelength = rng.uniform(0.6, 1.0)  # km along the channel
-    s = np.linspace(0, 10.0, 5000)
-    # Random walk of direction whose commonest form is the sine curve (Langbein and
-    # Leopold 1966): a smoothed random direction series, scaled to the drawn angle.
-    walk = gaussian_filter(rng.standard_normal(s.size), wavelength / 4 / (s[1] - s[0]))
-    theta = om * walk / max(float(np.abs(walk).max()), 1e-9) * 1.4
-    theta = np.clip(theta, -1.3, 1.3)
-    dy = np.cos(theta) * (s[1] - s[0])
-    dx = np.sin(theta) * (s[1] - s[0])
-    yy = np.cumsum(dy) - PAD * CELL_M / 1000
-    xx = np.cumsum(dx)
-    keep = yy < (SIZE - PAD) * CELL_M / 1000
+def draw_all(seed: int, d: Dials) -> dict[str, dict[str, Any]]:
+    return {
+        "west": draw_west(seed, d.west),
+        "cuesta": draw_cuesta(seed, d.cuesta),
+        "cliffs": draw_cliffs(seed, d.cliffs),
+        "scarp": draw_scarp(seed, d.scarp),
+        "dip_valleys": draw_valleys(seed, d.valleys),
+        "floor": draw_floor(seed, d.floor),
+        "creek": draw_creek(seed, d.creek),
+        "hills": draw_hills(seed, d.hills),
+    }
+
+
+# ---- builds: each turns its draws into heights, given the forms it connects to ----
+
+
+def build_cuesta(dr: dict[str, Any], d: CuestaDials) -> dict[str, Any]:
+    """Crest line (feature curve) and crest height along strike."""
+    y = axis_km()
+    xc = dr["x0"] + (2.0 - y) * np.tan(dr["bearing"])
+    wander = sum(a * np.sin(2 * np.pi * y / lam + ph) for lam, a, ph in dr["sines"])
+    wander = wander * dr["wander"] / 1000 / max(float(np.std(wander)), 1e-6)
+    smooth = dr["height"] + dr["trend"] * (2.0 - y)
+    local = 10 * gaussian_filter(dr["crest_noise"], 4)
+    for c, dep, sg in zip(dr["notch_at"], dr["notch_depth"], dr["notch_sigma"], strict=True):
+        local = local - dep * np.exp(-0.5 * ((y - c) / sg) ** 2)
+    edges = np.r_[-1.0, dr["notch_at"], 5.0]
+    blocks = np.zeros_like(y)
+    for a, b, off in zip(edges[:-1], edges[1:], dr["blocks"], strict=True):
+        blocks += off * ((y >= a) & (y < b))
+    blocks = gaussian_filter(blocks, d.block_edge_km * 1000 / CELL_M)
+    return {
+        "x": xc + wander,
+        "smooth": smooth,
+        "local": local,
+        "blocks": blocks,
+        "z": smooth + local + blocks,
+        "g": dr["dip_gradient"],
+    }
+
+
+def build_west(dr: dict[str, Any], cu: dict[str, Any], d: WestDials) -> dict[str, Arr]:
+    """Western lowland: a plain at the dip slope's foot, lower to the south and west."""
+    y = axis_km()[:, None]
+    x = axis_km()[None, :]
+    level = dr["level"] - dr["south_fall"] * (y - 2.0)
+    plain = level - dr["west_fall"] * np.clip(cu["x"][:, None] - x, 0, None)
+    plain = plain + d.texture_m * dr["noise"]
+    return {"level": level[:, 0], "plain": np.asarray(plain, dtype=np.float64)}
+
+
+def build_floor(
+    dr: dict[str, Any], cu: dict[str, Any], sc: dict[str, Any], hills_gap: float
+) -> dict[str, Arr]:
+    """Strike-valley floor: a gentle surface from the scarp foot to the eastern hills, so its
+    width is what the scarp leaves before the hills (none in C5, about 860 m in C3)."""
+    y = axis_km()
+    level = dr["level"] + dr["gradient"] * (y - 2.0) * 1000
+    start = cu["x"] + sc["meets_floor"] / 1000
+    wob = gaussian_filter(dr["wobble"], 30)
+    wob = wob / max(float(np.abs(wob).max()), 1e-6)
+    # Connection seen in C3 and C5: the hills begin inside the Patch, by 3.5 km.
+    hills_at = np.minimum(cu["x"] + hills_gap, 3.5)
+    width = np.clip((hills_at - start) * (1 + 0.3 * wob), 0, 1.13)
+    return {"level": level, "start": start, "width": width}
+
+
+def build_creek(dr: dict[str, Any], fl: dict[str, Arr]) -> dict[str, Any]:
+    """Creek path on the floor: a random walk in direction whose commonest form is the
+    sine-generated curve (Langbein and Leopold 1966)."""
+    s = np.linspace(0, 12.0, dr["walk"].size)
+    ds = s[1] - s[0]
+    walk = gaussian_filter(dr["walk"], dr["wavelength"] / 4 / ds)
+    theta = np.clip(dr["angle"] * walk / max(float(np.std(walk)), 1e-9) / 1.5, -1.3, 1.3)
+    yy = np.cumsum(np.cos(theta) * ds) - PAD * CELL_M / 1000
+    xx = np.cumsum(np.sin(theta) * ds)
+    keep = yy < (SIZE - PAD) * CELL_M / 1000 + 0.05
     yy, xx = yy[keep], xx[keep]
-    rows = np.clip(((yy * 1000 / CELL_M) + PAD).astype(int), 0, SIZE - 1)
-    centre = fl["start_km"] + fl["creek_off_km"]
     xx = xx - np.polyval(np.polyfit(yy, xx, 1), yy)
-    xx = 0.6 * xx / max(float(np.abs(xx).max()), 1e-9) * fl["width_km"][rows] + centre[rows]
-    lo = fl["start_km"][rows] + 0.03
-    hi = np.maximum(fl["start_km"][rows] + fl["width_km"][rows] - 0.03, lo)
-    xx = np.clip(xx, lo, hi)
-    return yy, xx, u(rng, d.creek_depth_m)
+    rows = np.clip((yy * 1000 / CELL_M).astype(int) + PAD, 0, SIZE - 1)
+    lo = fl["start"][rows] + 0.02
+    hi = np.maximum(fl["start"][rows] + fl["width"][rows] - 0.02, lo)
+    xx = np.clip(lo + dr["place"] * (hi - lo) + xx, lo, hi)
+    return {"y": yy, "x": xx, "x_row": np.interp(axis_km(), yy, xx), "depth": dr["depth"]}
+
+
+def build_ridge(
+    cu: dict[str, Any],
+    sc: dict[str, Any],
+    d_sc: ScarpDials,
+    cliff_h: Arr,
+    face_deg: float,
+    east_level: Arr,
+    west_level: Arr,
+) -> Arr:
+    """Cross-section on every row: straight dip slope west (soft minimum into the lowland);
+    east (Wood 1942) a free face of the cliff height, then a waning slope that meets the
+    floor at the scarp's meets-floor distance."""
+    x = axis_km()[None, :] * 1000
+    xc = cu["x"][:, None] * 1000
+    hc = cu["smooth"][:, None]
+    d = x - xc
+    g = cu["g"]
+    west_drop = np.maximum(hc - west_level[:, None], 50.0)
+    soft = 60.0
+    drop_w = west_drop - soft * np.logaddexp(0, (west_drop - g * np.clip(-d, 0, None)) / soft)
+    de = np.maximum(hc - east_level[:, None], 50.0)
+    hf = np.minimum(cliff_h[:, None], 0.6 * de)
+    wf = np.maximum(hf / np.tan(np.radians(face_deg)), 1.0)
+    dpos = np.clip(d, 0, None)
+    t = np.clip((dpos - wf) / (sc["meets_floor"] - wf), 0, 1)
+    east = hf * np.clip(dpos / wf, 0, 1) + (de - hf) * (1 - (1 - t) ** d_sc.waning_power)
+    z = np.where(d < 0, hc - np.clip(drop_w, 0, None), hc - east)
+    z = z + cu["local"][:, None] * np.exp(-np.abs(d) / 250.0)
+    z = z + cu["blocks"][:, None] * np.exp(-np.abs(d) / 700.0)
+    return np.asarray(gaussian_filter(z, 1.5), dtype=np.float64)
 
 
-def stream_power(z: Arr, kmap: Arr, creep: Arr, d: Dials) -> Arr:  # creep: 0-1 per cell
-    """Implicit stream-power incision (Braun and Willett 2013) with linear diffusion (creep)
-    scaled by `creep`; bare rock (the cliff band) creeps weakly."""
+def build_cliff_heights(dr: dict[str, Any], cu: dict[str, Any]) -> Arr:
+    """Free-face height per row (Wood 1942): cliffs stand where the crest is high."""
+    patch_z = cu["z"][PAD:-PAD]
+    thr = np.percentile(patch_z, 100 * (1 - dr["share"]))
+    t = np.clip((cu["z"] - thr + 20) / 40, 0, 1)
+    return np.asarray(dr["height"] * t * t * (3 - 2 * t), dtype=np.float64)
+
+
+def build_hills(
+    dr: dict[str, Any], d: HillDials, fl: dict[str, Arr], cu: dict[str, Any], east_base: Arr
+) -> tuple[Arr, Arr]:
+    """Eastern hills: fractal lumps rising east from the floor's east edge, with an
+    irregular margin, kept below the crest. Returns heights and the margin column per row."""
+    x = axis_km()[None, :]
+    m = gaussian_filter(dr["margin"], 12)
+    m = m / max(float(np.abs(m).max()), 1e-6)
+    edge = (fl["start"] + fl["width"] + d.margin_wobble_km * m)[:, None]
+    ramp = 1 - np.exp(-np.clip(x - edge, 0, None) / 0.2)
+    lumps = 0.75 + 0.3 * dr["lumps"] + 0.15 * dr["grain"]
+    top = float(np.median(cu["z"][PAD:-PAD])) - d.below_crest_m
+    h = fl["level"][:, None] + dr["relief"] * ramp * np.clip(lumps, 0.1, None)
+    h = np.minimum(h, top) + (east_base - fl["level"][:, None])
+    return np.asarray(np.where(x > edge, h, -1e9), dtype=np.float64), edge[:, 0]
+
+
+def stream_power(z: Arr, kmap: Arr, creep: Arr, intact: float, d: ValleyDials) -> Arr:
+    """Implicit stream-power incision (Braun and Willett 2013) with linear creep scaled per
+    cell by `creep`; ground still within 3 m of its first surface (intact rock between
+    valleys) creeps at `intact` of that."""
     k = kmap.ravel()
     surface = z.copy()
-    for _ in range(d.sp_steps):
+    for _ in range(d.steps):
         _, rec, dist, order, area = flow(z, CELL_M)
-        z = incise(z, rec, dist, order, area, k, d.sp_m, d.sp_dt)
-        # Soil creeps on valley sides; the intact rock surface between valleys (the spurs
-        # on the dip slope) keeps its form, so creep is weak within 3 m of it.
-        on = creep * np.where(z > surface - 3.0, 0.1, 1.0)
-        for _ in range(d.diffuse):
+        z = incise(z, rec, dist, order, area, k, d.m, d.dt)
+        on = creep * np.where(z > surface - 3.0, intact, 1.0)
+        for _ in range(d.creep_passes):
             lap = (
                 np.roll(z, 1, 0) + np.roll(z, -1, 0) + np.roll(z, 1, 1) + np.roll(z, -1, 1) - 4 * z
             )
@@ -291,62 +409,67 @@ def stream_power(z: Arr, kmap: Arr, creep: Arr, d: Dials) -> Arr:  # creep: 0-1
     return np.asarray(z, dtype=np.float64)
 
 
-def generate(seed: int, d: Dials | None = None, upto: str = "all") -> dict[str, Arr]:
-    """Build a Patch; `upto` stops after a stage so each form can be seen on its own."""
+def generate(seed: int, d: Dials | None = None) -> dict[str, Arr]:
+    """Build a Patch (with its margin). Returns the heights after each form is added."""
     d = d or Dials()
-    stages: dict[str, Arr] = {}
-    cu = form_cuesta(seed, d)
-    cliff_h = form_cliffs(seed, d, cu)
-    west_level, west = form_west(seed, cu)
-    fl = form_floor(seed, d, cu)
-    yy, xx, depth = form_creek(seed, d, fl)
-    x = cols_km()[None, :]
-    xc = cu["crest_x_km"][:, None]
-    # River first (Genevaux et al. 2013): the floor is shaped around the creek's path.
-    creek_x = np.interp(rows_km(), yy, xx)[:, None]
-    east_base = fl["level"][:, None] + d.floor_cross * np.abs(x - creek_x) * 1000
-    z = ridge(cu, np.zeros_like(cliff_h), fl["level"], west_level)
-    stages["cuesta"] = np.where(x < xc, np.maximum(z, west), np.maximum(z, east_base))
-    z = ridge(cu, cliff_h, fl["level"], west_level)
-    # Crags: ridged noise on the high rock near the crest, where the cliffs stand.
-    crng = rng_for(seed, "cliffs")
-    crag = 1 - np.abs(fbm(crng, (SIZE, SIZE), beta=2.6, corner_m=400))
-    near = np.exp(-np.abs((x - xc) * 1000 + 60) / 180.0)
+    dr = draw_all(seed, d)
+    st: dict[str, Arr] = {}
+    x = axis_km()[None, :]
+    cu = build_cuesta(dr["cuesta"], d.cuesta)
+    sc = dr["scarp"]
+    we = build_west(dr["west"], cu, d.west)
+    fl = build_floor(dr["floor"], cu, sc, dr["hills"]["gap"])
+    cr = build_creek(dr["creek"], fl)
+    east_base = fl["level"][:, None] + d.floor.cross * np.abs(x - cr["x_row"][:, None]) * 1000
+    xc = cu["x"][:, None]
+    west_side = x < xc
+
+    def settle(z: Arr) -> Arr:
+        return np.where(west_side, np.maximum(z, we["plain"]), np.maximum(z, east_base))
+
+    flat = np.zeros(SIZE)
+    face = d.cliffs.face_deg
+    st["cuesta"] = settle(build_ridge(cu, sc, d.scarp, flat, face, fl["level"], we["level"]))
+    cliff_h = build_cliff_heights(dr["cliffs"], cu)
+    z = build_ridge(cu, sc, d.scarp, cliff_h, face, fl["level"], we["level"])
+    near = np.exp(-np.abs((x - xc) * 1000 - 40) / 150.0) * ((x - xc) * 1000 > -40)
     cl = cliff_h[:, None] / max(float(cliff_h.max()), 1.0)
-    z = z + d.crag_m * crag * near * cl
-    # Hard Serra Sandstone caps the crest all along (GSV map): it creeps and wears slowly.
-    rock = ((near * cl > 0.35) & ((x - xc) * 1000 < 150)) | (np.abs(x - xc) * 1000 < 120)
-    z = np.where(x < xc, np.maximum(z, west), np.maximum(z, east_base))
-    stages["cliffs"] = z
-    hills = form_hills(seed, d, fl)
-    z = np.maximum(z, hills + (east_base - fl["level"][:, None]))
-    stages["hills"] = z
-    rng = np.random.default_rng([seed, 99])
-    tex = d.texture_m * fbm(rng, (SIZE, SIZE), beta=1.6, corner_m=d.texture_wavelength_m)
-    floor_mask = (x > xc) & (z <= east_base + 0.5)
-    low_mask = (x < xc) & (z <= west + 0.5)
-    kmap = np.where(x < xc, d.k_dip, d.k_scarp)
-    kmap = np.where(hills > -1e8, np.where(hills >= z - 1, d.k_hills, kmap), kmap)
-    kmap = np.where(rock, d.k_rock, kmap)
-    # Jointing and faulting vary rock strength ("controlling stream pattern density", VRO).
-    kmap = kmap * np.exp(d.k_spread * fbm(rng, (SIZE, SIZE), beta=3.0, corner_m=800))
-    kmap = np.where(floor_mask | low_mask, 0.0, kmap)
-    z = z + tex * (kmap > 0)
-    if upto == "pre_erosion":
-        return stages
-    z = stream_power(z, kmap, np.where(rock, 0.15, 1.0) * (kmap > 0), d)
-    z = z + d.rock_texture_m * fbm(rng, (SIZE, SIZE), beta=2.2, corner_m=100) * (kmap > 0)
-    stages["dip_valleys"] = z
-    rows = np.clip((yy * 1000 / CELL_M).astype(int) + PAD, 0, SIZE - 1)
-    cols = np.clip((xx * 1000 / CELL_M).astype(int) + PAD, 0, SIZE - 1)
+    z = settle(z + d.cliffs.crag_m * dr["cliffs"]["crag"] * near * cl)
+    st["cliffs"] = z
+    hills, _ = build_hills(dr["hills"], d.hills, fl, cu, east_base)
+    z = np.maximum(z, hills)
+    st["hills"] = z
+    # Stream power over every form, with strength set per form.
+    on_hills = (hills > -1e8) & (hills >= z - 1)
+    floor_mask = ~west_side & (z <= east_base + 0.5)
+    low_mask = west_side & (z <= we["plain"] + 0.5)
+    # The caprock is the crest and the top of the east face; on the west it is the dip
+    # surface itself, which wears with the rest of the dip slope (no step behind the crest).
+    caprock = ((x - xc) * 1000 > -30) & ((x - xc) * 1000 < d.cuesta.caprock_m)
+    rock = ((near * cl > 0.35) & ((x - xc) * 1000 < 150)) | caprock
+    kmap = np.where(west_side, d.valleys.k, d.scarp.k)
+    kmap = np.where(on_hills, d.hills.k, kmap)
+    kmap = np.where(rock, d.cliffs.k_rock, kmap)
+    kmap = np.where(low_mask, d.valleys.k * d.west.k_scale, kmap)
+    kmap = kmap * np.exp(d.valleys.spread * dr["dip_valleys"]["strength"])
+    kmap = np.where(floor_mask, 0.0, kmap)
+    # Seed relief for the valleys, faded out toward the floor so the floor stays clean.
+    taper = np.where(west_side, 1.0, np.clip((z - east_base) / 30.0, 0, 1))
+    z = z + d.valleys.seed_relief_m * dr["dip_valleys"]["seed_relief"] * taper * (kmap > 0)
+    z = np.where(west_side, z, np.maximum(z, east_base))
+    creep = np.where(rock, d.cliffs.rock_creep, 1.0) * (kmap > 0)
+    z = stream_power(z, kmap, creep, d.valleys.intact_creep, d.valleys)
+    st["dip_valleys"] = z
+    rows = np.clip((cr["y"] * 1000 / CELL_M).astype(int) + PAD, 0, SIZE - 1)
+    cols = np.clip((cr["x"] * 1000 / CELL_M).astype(int) + PAD, 0, SIZE - 1)
     cmask = np.zeros((SIZE, SIZE))
     cmask[rows, cols] = 1
     chan = gaussian_filter(cmask, 1.2)
     chan = chan / max(float(chan.max()), 1e-9)
-    bed = fl["level"][:, None] - depth
-    z = np.where(chan > 0.05, np.minimum(z, bed + (1 - chan) * depth), z)
-    stages["creek"] = z
-    return stages
+    bed = fl["level"][:, None] - cr["depth"]
+    z = np.where(chan > 0.05, np.minimum(z, bed + (1 - chan) * cr["depth"]), z)
+    st["creek"] = z
+    return st
 
 
 def patch(z: Arr) -> Arr:
@@ -364,7 +487,6 @@ def main(seeds: list[int]) -> None:
     d.mkdir(parents=True, exist_ok=True)
     for s in seeds:
         st = generate(s)
-        np.save(d / f"seed_{s}.npy", patch(st["creek"]))
         names = ["cuesta", "cliffs", "hills", "dip_valleys", "creek"]
         fig, axs = plt.subplots(1, len(names), figsize=(4 * len(names), 4.4))
         for ax, nme in zip(axs, names, strict=True):
diff --git a/Tools/m03n/measures.py b/Tools/m03n/measures.py
index ec3e779..10d62af 100644
--- a/Tools/m03n/measures.py
+++ b/Tools/m03n/measures.py
@@ -141,6 +141,7 @@ def dip_valleys(z: Arr, cu: dict[str, Any]) -> dict[str, Any]:
             "valleys_per_4km": round(float(n), 1),
             "spacing_m": round(4000 / n) if n else None,
             "depth_m_med": round(float(np.median(depths)), 1) if depths else None,
+            "depth_m_p90": round(float(np.percentile(depths, 90)), 1) if depths else None,
         },
     }
 
@@ -208,8 +209,11 @@ def drainage(z: Arr, cu: dict[str, Any]) -> dict[str, Any]:
     return {"channels": chan, "trunk": (pr, pc), "area": A, "m": m}
 
 
-def floor_and_east(z: Arr, cu: dict[str, Any]) -> dict[str, Any]:
-    """Strike-valley floor (gentle ground east of the scarp foot) and the eastern hills."""
+def floor_and_east(z: Arr, cu: dict[str, Any], dr: dict[str, Any]) -> dict[str, Any]:
+    """Strike-valley floor (gentle ground east of the scarp foot) and the eastern hills.
+
+    Hills are counted only east of the creek (the trunk channel), so the scarp's footslope
+    west of the floor is not taken for hills."""
     h, w = z.shape
     s = slope_deg(gaussian_filter(z, 1.5))
     cols = np.arange(w)[None, :]
@@ -226,14 +230,22 @@ def floor_and_east(z: Arr, cu: dict[str, Any]) -> dict[str, Any]:
         if best:
             fz.append(np.median(z[r, bstart : bstart + best]))
     fzm = float(np.median(fz)) if fz else float("nan")
-    hills = east & ~floor & (z > fzm + 20)
+    pr, pc = dr["trunk"]
+    if len(pr) > 20:
+        order = np.argsort(pr)
+        creek_col = np.interp(np.arange(h), pr[order], pc[order])
+    else:
+        creek_col = cu["scarp_foot_col"].astype(float)
+    hills = east & ~floor & (z > fzm + 20) & (cols > creek_col[:, None])
     hz = z[hills]
+    first = [int(np.argmax(hills[r])) - int(cu["crest_col"][r]) for r in range(h) if hills[r].any()]
     crest_med = float(np.median(cu["crest_z"]))
     return {
         "floor": floor,
         "hills": hills,
         "m": {
             "floor_width_m_med": round(float(np.median(widths))),
+            "hills_start_from_crest_m": round(float(np.median(first)) * CELL_M) if first else None,
             "floor_width_m_p10_p90": [round(float(v)) for v in np.percentile(widths, [10, 90])],
             "floor_below_crest_m": round(crest_med - fzm),
             "east_hills_share": round(float(hills.mean()), 3),
@@ -268,7 +280,7 @@ def measure_all(z: Arr) -> dict[str, Any]:
     cu = cuesta(z)
     out = {"cuesta": cu, "cliffs": cliffs(z, cu), "dip_valleys": dip_valleys(z, cu)}
     out["drainage"] = drainage(z, cu)
-    out["floor_east"] = floor_and_east(z, cu)
+    out["floor_east"] = floor_and_east(z, cu, out["drainage"])
     out["west"] = west_lowland(z, cu)
     return out
 
diff --git a/Tools/m03n/test_forms.py b/Tools/m03n/test_forms.py
new file mode 100644
index 0000000..f173588
--- /dev/null
+++ b/Tools/m03n/test_forms.py
@@ -0,0 +1,61 @@
+"""Check that each form's draws depend only on the Seed and that form's own dials.
+
+For every form, change each of its dials and confirm every other form's draws stay
+byte-identical. Run: Tools/.venv/Scripts/python.exe Tools/m03n/test_forms.py
+"""
+
+import dataclasses
+import pickle
+import subprocess
+
+from common import OUT, ROOT
+from gen import Dials, draw_all
+
+FIELDS = {
+    "west": "west",
+    "cuesta": "cuesta",
+    "cliffs": "cliffs",
+    "scarp": "scarp",
+    "dip_valleys": "valleys",
+    "floor": "floor",
+    "creek": "creek",
+    "hills": "hills",
+}
+
+
+def nudge(v: object) -> object:
+    if isinstance(v, tuple):
+        return tuple(type(a)(a * 1.1 + 1) for a in v)
+    if isinstance(v, int | float):
+        return type(v)(v * 1.1 + 1)
+    return v
+
+
+def main() -> None:
+    base = {k: pickle.dumps(v) for k, v in draw_all(42, Dials()).items()}
+    checked = 0
+    for form, attr in FIELDS.items():
+        sub = getattr(Dials(), attr)
+        for f in dataclasses.fields(sub):
+            d = Dials()
+            setattr(d, attr, dataclasses.replace(sub, **{f.name: nudge(getattr(sub, f.name))}))
+            new = {k: pickle.dumps(v) for k, v in draw_all(42, d).items()}
+            for other in FIELDS:
+                if other != form:
+                    assert new[other] == base[other], f"{form}.{f.name} moved {other}'s draws"
+            checked += 1
+    msg = f"ok: {checked} dials changed one at a time; no other form's draws moved"
+    git = ["git", "-C", str(ROOT)]
+    rev = subprocess.run([*git, "rev-parse", "--short", "HEAD"], capture_output=True, text=True)
+    dirty = subprocess.run(
+        [*git, "status", "--porcelain", "--", "Tools/m03n/*.py"], capture_output=True
+    )
+    mark = " +local edits" if dirty.stdout.strip() else ""
+    (OUT / "test_forms.txt").write_text(
+        f"{msg}\ncommit {rev.stdout.strip()}{mark}\n", encoding="utf-8"
+    )
+    print(msg)
+
+
+if __name__ == "__main__":
+    main()
```

## Pictures (open each with Read)
(none)
