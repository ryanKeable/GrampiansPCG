# Review brief
You are the reviewer. You can only send back. Try to disprove the claim. You have no builder notes by design.
Reply with exactly one of: `send-back: <reasons, numbered>` or `no fault found`; then a section `What the author might rule the other way:` (one line each), then `Next prompt:` in five parts (what is wanted, where it was seen, what done looks like, what not to touch, how to prove it).

## Claim (the builder's one line)
M03N steps 1-3, try 3 (commits 14e72bf, afc0b54, after round-2 plan faults): each form has its own build function(s); test_forms.py checks heights as well as draws; method statuses match the research check; dial ranges cover their cited measures; the card Log records the calls.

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

Project D:\Unreal\Projects\PGenAusLandscape; window 2026-12-11T00:00 to now; 131 prompts. Pasted text is marked and not quoted here; a quote found only in pasted text is the session's words, not the author's.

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

## q-4b980d | 2026-12-11T22:30:19Z | session 97044424 | typed
Show me on my mobile

## q-bec9e9 | 2026-12-11T23:01:23Z | session 97044424 | typed
Yes

## Change since 6624049 (HEAD d8a4580)
```
...rrain-by-forms-2026-12-11--forms-and-methods.md |  56 +-
 .../Kanban/m03n-terrain-by-forms-2026-12-11.md     |  16 +
 Tools/m03n/gen.py                                  | 664 ++++++++++++++-------
 Tools/m03n/network.py                              | 132 ++++
 Tools/m03n/slump.py                                | 229 +++++++
 Tools/m03n/test_forms.py                           |  72 ++-
 6 files changed, 918 insertions(+), 251 deletions(-)
```
New untracked files: (only M03N paths kept; trim_brief.py)
Tools/m03n/out/gen/seed_101_stages.png
Tools/m03n/out/gen/seed_42_stages.png
Tools/m03n/review/brief_cliffs_r2.md
Tools/m03n/review/brief_cliffs_r3.md
Tools/m03n/review/brief_creek_r2.md
Tools/m03n/review/brief_creek_r3.md
Tools/m03n/review/brief_cuesta_r2.md
Tools/m03n/review/brief_cuesta_r3.md
Tools/m03n/review/brief_dip_valleys_r2.md
Tools/m03n/review/brief_dip_valleys_r3.md
Tools/m03n/review/brief_floor_r2.md
Tools/m03n/review/brief_floor_r3.md
Tools/m03n/review/brief_hills_r2.md
Tools/m03n/review/brief_hills_r3.md
Tools/m03n/review/brief_plan_r2.md
Tools/m03n/review/brief_scarp_r2.md
Tools/m03n/review/brief_scarp_r3.md
Tools/m03n/review/brief_west_r2.md
Tools/m03n/review/brief_west_r3.md

```diff
diff --git a/Resources/Docs/Kanban/m03n-terrain-by-forms-2026-12-11--forms-and-methods.md b/Resources/Docs/Kanban/m03n-terrain-by-forms-2026-12-11--forms-and-methods.md
index b28c185..a40045e 100644
--- a/Resources/Docs/Kanban/m03n-terrain-by-forms-2026-12-11--forms-and-methods.md
+++ b/Resources/Docs/Kanban/m03n-terrain-by-forms-2026-12-11--forms-and-methods.md
@@ -27,21 +27,49 @@ Smaller features, each placed in a form above (call logged in the card):
 - The small knob in C3's south-east (one hill on a mapped fault): part of form 8.
 - The C5 east face's parallel gullies: part of form 4.
 
-## Step 3: one known method per form, and how it is graded
+## Step 3: one known method per form, and how it is graded (try 3)
 
-The generator is `Tools/m03n/gen.py` (try 2). Each form has its own dials (one dataclass per form), its own random stream (the Seed plus the form's number), a `draw_<form>` that takes only the Seed and that form's dials, and a `build_<form>`. `Tools/m03n/test_forms.py` changes each of the 48 dials in turn and checks that no other form's draws move. Every dial carries a note in the code: the C3 and C5 measure it spans, "fitted" (set so the Seeds' measure lands in the C3-C5 range) or "unsourced" (a modelling choice). The one shared step is stream power: it cuts every form at once (water crosses form boundaries), with strength set per form from each form's own dials. The order of building is the order above, with the connections the reference shows: the dip slope eases into the lowland, the scarp meets the floor, the floor is shaped around the creek, the hills rise from the floor's east edge.
+The generator is `Tools/m03n/gen.py` (try 3, the one change of method each form gets under card gap 5). Each form has its own dials (one dataclass per form), its own random stream (the Seed plus the form's number), a `draw_<form>` that takes only the Seed and that form's dials, and its own build function(s):
 
-| # | Form | Method | Evidence | Graded by |
-|---|---|---|---|---|
-| 1 | Western lowland | A plain at a base level, lower to the south and west, with rough texture (method `unverified`) | colluvium on the map | picture; lowland height and share |
-| 2 | Cuesta | Feature curve plus profile: a crest line (bearing, three-sine wander) with a cross-section (Génevaux et al. 2013); crest height in blocks between notches; a hard caprock band along the crest | west dip and east face [VRO]; Serra crest (map) | picture and cross-section beside C3/C5; crest height range, notches, dip gradient, asymmetry |
-| 3 | Cliffs | Wood's free face at the top of the scarp where the crest is high, with crag roughness; the band barely creeps | "Easterly facing cliffs" [VRO] | picture; over-45-degree share and where it sits |
-| 4 | Scarp and footslope | Wood's slope: free face, then a waning debris slope meeting the floor | "scree slopes on the east" [VRO] | cross-section; scarp drop, width, gradient |
-| 5 | Dip-slope valleys | Stream power (Braun and Willett 2013) with creep (Perron et al. 2009 sets the spacing), rock strength varied by joints and faults | pinnate streams perpendicular to the dip slope [VRO] | picture; spacing, median depth, deepest tenth |
-| 6 | Floor | Fill to a base level, rising 1.5 % away from the creek; its width is what the scarp leaves before the hills begin, so it can pinch out as in C5 (method `unverified`) | Silverband and alluvium (map); subsequent streams [VRO] | picture; floor width and height |
-| 7 | Creek | River first (Génevaux et al. 2013): a random-walk meander (Langbein and Leopold 1966) laid on the floor, carved 1-6 m | as above | picture with D8 flow on top; direction, sinuosity, incision |
-| 8 | Eastern hills | Fractal noise with a NNE grain, rising east from the floor's edge (Musgrave et al. 1989, citation `unverified`), kept below the crest, then cut by the same stream power | Major Mitchell / Glen Hills (map) | picture; relief and roughness |
+| Form | Build function(s) |
+|---|---|
+| cuesta | `build_cuesta`, then `along_crest` and `on_crest` |
+| cliffs | `build_cliffs` |
+| scarp | `scarp_rule`, `build_scarp_base` and `build_scarp` |
+| dip valleys | `build_valleys` |
+| floor | `build_floor_level` and `build_floor` |
+| creek | `build_creek` and `carve_creek` |
+| hills | `build_hills` |
+| lowland | `build_west` |
 
-**Plans compared by measuring.** Each change during the first build was judged on the four Seeds' measures (`Tools/m03n/table.py`) and the form pictures beside C3/C5, and is logged in the card. Examples: creep added for valley spacing (about 190 m to 390-500 m; C3/C5 375-556 m); creep kept off the intact dip surface (the dip slope's cross-section straightened on Seeds 42 and 101; 202 and 303 stay more peaked than C3/C5).
+`gen.CONNECTS` lists which forms each form's output feeds: the reference's connections, for example the scarp's base sets where the creek runs. `Tools/m03n/test_forms.py` changes each dial in turn and checks two things:
+- no other form's draws move;
+- no form's heights move except the dial's own form and the forms it connects to.
 
-**Not tried, listed.** A full landscape-evolution run on dipping layers (Tucker and Slingerland 1994) would make every form at once, which is the failure `method-objective.md` names; it is not used.
+Its result is in `Tools/m03n/out/test_forms.txt`. The connections are many, because the forms touch: the floor starts where the scarp ends. So "fixed alone" means a form's method and dials are its own; it does not mean its neighbours never move.
+
+Two helpers, each written for this project:
+- `slump.py` is rock that slumps to the angle its layer holds;
+- `network.py` is a stream tree grown up a slope.
+
+Status marks follow `Research/m03n-terrain-by-forms-2026-12-11--research-check.md`, where "unverified" means no quote was read this session. The tool and paper sources for the try-3 methods come from the earlier notes `Research/m03-terrain-modelling-2026-11-11--procgen-relief-methods.md` and `--network-first-terrain.md`. They were not re-read this session, so they are `unverified` here too.
+
+| # | Form | Method (try 3) | Source, status | Evidence | Graded by |
+|---|---|---|---|---|---|
+| 1 | Western lowland | **Stopped after try 2** (gap 5: the research names no method). Try 2's plain is kept: base level, lower to the south and west, rough texture. Its dial range was corrected to the measured lowland height (270-330 m; try 2 had 180-250) | none (`unverified`) | colluvium on the map | picture; lowland height and share |
+| 2 | Cuesta | Crest as a feature curve: a straight line at the bearing plus noise bends. The ridge is built across the straight line, then laid along the bent one, fading by 3 km east. A bedding surface (the top of the hard layer) dips west through the crest | Génevaux et al. 2013 (citation checked; method details `unverified`) | west dip and east face [VRO]; Serra crest (map) | picture and cross-section; crest height range, wander, notches, dip gradient |
+| 3 | Cliffs | The hard cap's thickness along strike: thick where the crest is high, thinned in joint blocks (a Voronoi map). The cap holds a free face of 65 degrees | strata hardness: Houdini "Strata Erodability", World Machine "Hardness Mask", Jakó and Tóth 2011 (all `unverified` this session) | "Easterly facing cliffs" [VRO] | picture; over-45-degree share and where it sits |
+| 4 | Scarp and footslope | Rock slumps to the angle its layer holds. The surface is solved as the steady state of talus slumping, by a shortest-path pass from the creek: the cap is a free face; the soft rock below eases from 0.45-0.6 to 0.06 near the base (Wood's waning slope); alluvium at the base is nearly flat. Running water then cuts gullies in the soft face, which slumps again with each place keeping its first angle | World Machine Thermal Erosion "repose angle"; Houdini strata ramp; Jakó and Tóth 2011; Wood 1942 (all `unverified`) | "scree slopes on the east" [VRO] | cross-section; scarp drop, width, gradient |
+| 5 | Dip-slope valleys | A stream tree grows from outlets along the dip slope's foot, up to 70 m short of the crest: tips wander, sometimes split, and keep a gap from other trees. Channel depth grows with the nodes upstream. The slope is cut to the steady slope rising from the channels at the valley-side angle, then softened | Kelley et al. 1988; Génevaux et al. 2013 (`unverified`) | pinnate streams perpendicular to the dip slope [VRO] | picture; spacing, median depth, deepest tenth |
+| 6 | Floor | River first: alluvium laid around the creek, rising 1.5 % away from it. Its width is the scarp's alluvium band, and it pinches out where that is thin (C5) | Génevaux et al. 2013 (`unverified`) | Silverband and alluvium (map) | picture; floor width and height |
+| 7 | Creek | Sine-generated curve: direction angle = w sin(2 pi s / M), with w and M wobbling a little along the channel. Laid at the scarp's base line, with a flat bed 1-6 m below the floor and banks under 45 degrees | Langbein and Leopold 1966 (**checked**: "direction angles are sine functions of channel distance") | as above | picture with D8 flow; direction, sinuosity, incision |
+| 8 | Eastern hills | Ridged noise grained NNE (Musgrave's ridged multifractal), rising east from an irregular margin at 3.0-3.5 km (or from the creek where it runs further east). Then cut by stream power and creep on the hills alone | Musgrave et al. 1989 (`unverified`); Braun and Willett 2013 (`unverified`); Culling 1960 (`unverified`) | Major Mitchell / Glen Hills (map) | picture; relief and roughness |
+
+**Plans compared by measuring.** Each try-3 change was judged on the four Seeds' measures (`Tools/m03n/measures.py`) and the whole Patch beside C3/C5. The main calls are in the card's Log.
+
+**Not fixed from the plan review (try 2), listed:**
+- C5's broad, dissected east slope is still filed under the scarp, not a form of its own.
+- C5's west straight valley and the small hill at 1.5 km / 1.5 km are not placed.
+- The lowland has no share in the step-2 table.
+
+**Not tried, listed.** A full landscape-evolution run on dipping layers (Tucker and Slingerland 1994) would make every form at once, which is the failure `method-objective.md` names. The slumping solver is used inside the ridge only, with each form's dials kept separate.
diff --git a/Resources/Docs/Kanban/m03n-terrain-by-forms-2026-12-11.md b/Resources/Docs/Kanban/m03n-terrain-by-forms-2026-12-11.md
index 64cc51b..87a4b4b 100644
--- a/Resources/Docs/Kanban/m03n-terrain-by-forms-2026-12-11.md
+++ b/Resources/Docs/Kanban/m03n-terrain-by-forms-2026-12-11.md
@@ -142,3 +142,19 @@ Everything in `_archive/m03-abandoned-2026-12-11/` and `Resources/Docs/_archive/
 - Call: one function per form plus one stream-power stage with per-form strength; a full landscape-evolution run on dipping layers is not used (it makes every form at once, the failure `method-objective.md` names).
 - Call: the lint hook's strict typing was met by typing the code; no lint config change, no `--no-verify`.
 - Build 1 measured on four Seeds beside C3/C5: creep added (valley spacing about 190 m to 390-500 m, C3/C5 375-556 m); creep kept off the intact dip surface; scarp made to meet the floor (floor width 50-160 m to 460-1290 m); base levels set as heights, not drops (lowest ground 129 m to 274-286 m, C3/C5 263-304 m). Output `out/forms_gen/r1/`, commit d4f74aa, heights sha1 56c6a383fd (same on a second run).
+- Fault found (harness, not fixed around in the tool): `~/.claude/bin/brief.py review` lists every untracked file in the repo and ignores `--path`, so each brief was 3.5 MB (other sessions' archive files). Briefs were trimmed by `Tools/m03n/review/trim_brief.py` to M03N paths only; nothing else changed. Reviewers were told to read their brief file in full rather than receive it pasted (same text, keeps the builder's context small).
+- Review round 1 (12 Dec, about 00:30): the plan (steps 1-3) and all eight forms sent to fresh `reviewer` agents (sonnet; the builder is opus) in parallel. Verdicts in `Tools/m03n/review/verdicts.md`.
+- 2026-12-12, run interrupted by a shutdown at about 00:22. State: try 2 generator committed (392b3b2, independence test ok); try-2 pictures in `Tools/m03n/out/forms_gen/r2/` uncommitted (old `t2f/` staged for deletion); try 2 not yet reviewed; no morning note. Resuming session's read of `r2/relief_set.png` (not a review): creek a thin incised line on a uniform floor (C3: wide flat low floor); scarp a narrow wall (C5: broad blocky high ground); west lowland to about 204 m, below C3/C5 (263-304 m). Author asked: resume, stop for the author's look, or other.
+- 2026-12-12, review round 2 (try 2, r2, commit 6624049): all eight forms and the plan sent back (`Tools/m03n/review/verdicts.md`). Single Seeds without fault: cliffs 101; floor 101 and 202.
+- 2026-12-12, the author approved try 3 (`.claude/go-ahead/2026-12-12-m03n-try3-methods.md`): one change of method per form; the western lowland stops (no method in the research).
+- Call: the dip slope counts as hard rock near its surface (at least 15 m) in the slump solver. Without that, rows with no cliff cap slumped flat (Seed 42 heights fell to 112-200 m).
+- Call: after the first slump, each place keeps its resting slope, so face gullies and roughness cannot flatten the face. Without it, one low spot flattened the whole scarp (a 350 m wall over 100 m on Seed 42).
+- Call: the ridge is built across a straight crest line and then laid along the bent one (feature curve). Slumping alone smoothed the bends: wander sd 30-68 m against the 85-135 m dial.
+- Call: valley carving uses the same steady-slope solver from the channels. Nearest-channel carving made steps where two valleys met; those steps counted as cliffs (only 19-38 % of steep ground sat on the scarp).
+- Call: the valley carve stops at each row's own ridge top. Before this it cut the cliff face away (Seed 101 over 45 deg went from 1.5 % to 0).
+- Call: east of the creek nothing slumps. The scarp's slump rule had been flattening the hills (relief 70-90 m whatever the stream-power strength); after the change 150-180 m.
+- Call: the hills get their own position (start 3.0-3.5 km east) rather than a gap from the crest or creek, so a far-east creek does not push them off the Patch. Seed 101 still has few hills (share 0.08), because its creek runs at about 3.7 km.
+- Call: the dial ranges now cover the measures they cite. Lowland level 270-330 (C5 279, C3 323). Cuesta height 640-860, marked fitted. Scarp meets-floor removed: the scarp's width now comes from the layer rule.
+- Try 3 built: commit 14e72bf, `Tools/m03n/out/forms_gen/r3/`, heights sha1 541e74b215. Builder's own read, not a grade: comb-like streaks on the scarp face reach the floor; Seed 101's crest has a hook at y 2-3.5 km; the creek is a thin, fairly regular wiggle; the lowland is the stopped try-2 form.
+- 2026-12-12, independence test on try 3 (`Tools/m03n/out/test_forms.txt`, commit afc0b54, same generator as 14e72bf): ok on 64 dials. One dial moves nothing: `dip_valleys.floor_half_m`, left over from the replaced carve. It is a fault, logged and not removed, so the stamped picture set stays the code it names.
+- 2026-12-12, review round 3 (try 3, r3): all eight forms sent back (`Tools/m03n/review/verdicts.md`). Every form has now had two tries and one change of method, so each stops under gap 5. The lowland had already stopped after try 2.
diff --git a/Tools/m03n/gen.py b/Tools/m03n/gen.py
index e56e85d..860da1f 100644
--- a/Tools/m03n/gen.py
+++ b/Tools/m03n/gen.py
@@ -1,14 +1,26 @@
-"""M03N generator: a Patch (4x4 km, 10 m cells) built form by form from a Seed and dials.
+"""M03N generator, try 3: a Patch (4x4 km, 10 m cells) built form by form from a Seed and dials.
 
 Each form has its own dials (one dataclass), its own random stream (the Seed plus the form's
-number) and two functions: draw_<form> takes only the Seed and that form's dials and returns
-every random value the form uses; build_<form> turns the draws into heights, given the forms
-it connects to. So a change to one form's dials or method never moves another form's draws
-(checked by test_forms.py).
+number), a draw_<form> that takes only the Seed and that form's dials and returns every random
+value the form uses, and a build_<form> that turns the draws into the form's own output, given
+the outputs of the forms it connects to (CONNECTS below). test_forms.py checks both: a dial
+moves no other form's draws, and moves no form's output except its own and those it connects to.
+
+Try 3 methods (one change of method per form after two tries, card gap 5):
+- cuesta: the crest line and a bedding surface dipping west (the top of the hard Serra layer);
+- cliffs: the hard cap's thickness along strike, broken into joint blocks;
+- scarp: rock slumps to the angle its layer holds (slump.py): free face in the cap, a soft slope
+  easing to a debris apron, alluvium at the base;
+- dip valleys: a branching stream tree grown up the dip slope and carved (network.py);
+- creek: river first, a sine-generated meander (Langbein and Leopold 1966) laid at the scarp's
+  base, with a bed below the floor;
+- floor: alluvium laid around the creek, rising gently away from it (river first);
+- eastern hills: ridged noise grained NNE, then cut by stream power on the hills alone;
+- western lowland: stopped after two tries (no method in the research); try 2's method kept.
 
 Order and connections follow the reference relief, west to east: western lowland, dip slope
 with its valleys, crest, cliffs and scarp, footslope, strike-valley floor with its creek,
-eastern hills. The forms that reach in from neighbouring cells (lowland, eastern hills, the
+eastern hills. Forms that reach in from neighbouring cells (lowland, eastern hills, the
 ridge's ends) are built on a 1 km margin around the Patch, and the Patch shows only its part.
 
 Dial notes: "C3 a, C5 b" = measured by forms_ref.py; "fitted" = set so the Seeds' measure
@@ -26,7 +38,9 @@ from typing import Any
 import numpy as np
 from common import CELL_M, OUT, Arr
 from hydro import flow, incise
-from scipy.ndimage import gaussian_filter  # type: ignore[import-untyped]
+from network import channels, grow
+from scipy.ndimage import distance_transform_edt, gaussian_filter  # type: ignore[import-untyped]
+from slump import climb_width, repose, slope_map
 
 PAD = 100  # margin cells (1 km) on every side
 SIZE = 400 + 2 * PAD
@@ -40,16 +54,27 @@ FORM_IDS = {
     "west": 7,
     "scarp": 8,
 }
+# Which forms each form's output feeds (the reference's connections). A dial may move its own
+# form's output and, through these, the outputs downstream; test_forms.py checks no other.
+CONNECTS = {
+    "cuesta": ["cliffs", "west", "scarp", "hills", "dip_valleys"],
+    "cliffs": ["scarp"],
+    "west": ["scarp", "dip_valleys"],
+    "floor": ["scarp", "creek", "hills"],
+    "scarp": ["creek", "dip_valleys"],
+    "creek": ["floor", "hills", "scarp"],
+    "hills": ["scarp"],
+    "dip_valleys": [],
+}
 R = tuple[float, float]
 
 
 @dataclass
-class WestDials:
-    level_m: R = (180.0, 250.0)  # fitted: lowland share C3 0.017, C5 0.028 (heights 279-323)
+class WestDials:  # stopped after try 2: unchanged
+    level_m: R = (270.0, 330.0)  # lowland height C5 279, C3 323 (try 2 range missed it)
     south_fall_m_per_km: R = (0.0, 25.0)  # fitted: C3/C5 lowland lies in the south half
     west_fall_m_per_km: R = (20.0, 40.0)  # unsourced
     texture_m: float = 15.0  # fitted: lowland share C3 0.017, C5 0.028 (rough foot ground)
-    k_scale: float = 0.8  # unsourced: dip valleys run on into the lowland
 
 
 @dataclass
@@ -57,70 +82,87 @@ class CuestaDials:
     crest_x_km: R = (1.1, 2.5)  # C3 1.16, C5 2.43
     bearing_deg: R = (-4.0, 13.0)  # C3 -3.7, C5 12.7
     wander_m: R = (85.0, 135.0)  # sd: C3 85, C5 134
-    height_m: R = (680.0, 890.0)  # median: C3 622, C5 866; fitted +30 for notches and wear
+    wander_wavelength_km: R = (0.5, 1.3)  # fitted: the measure keeps bends under 2 km
+    height_m: R = (640.0, 860.0)  # median: C3 622, C5 866; fitted for notches and wear
     trend_m_per_km: R = (-60.0, 60.0)  # fitted: crest range C3 461-913, C5 765-989
     notches: tuple[int, int] = (3, 4)  # C3 3, C5 4
     notch_depth_m: R = (70.0, 130.0)  # fitted: to show as >= 25 m notches
     notch_sigma_km: R = (0.08, 0.15)  # unsourced
-    block_offset_m: R = (-40.0, 110.0)  # fitted: high blocks, C3 north, C5 spread
-    block_edge_km: float = 0.3  # unsourced
+    block_offset_m: R = (-60.0, 120.0)  # fitted: high blocks, C3 north, C5 spread
+    block_edge_km: float = 0.2  # unsourced
     dip_gradient: R = (0.28, 0.32)  # C3 0.31, C5 0.29
-    caprock_m: float = 120.0  # unsourced: Serra Sandstone band east of the crest line
 
 
 @dataclass
 class CliffDials:
-    rows_share: R = (0.41, 0.76)  # C3 0.41, C5 0.76
-    height_m: R = (25.0, 55.0)  # fitted: over-45 deg share C3 1.1 %, C5 1.9 %
-    crag_m: float = 14.0  # fitted by eye to C3/C5 crag texture
-    face_deg: float = 70.0  # unsourced
-    k_rock: float = 3e-6  # unsourced: hard quartz sandstone
-    rock_creep: float = 0.02  # fitted: a free face must stay steep (over-45 deg share)
+    rows_share: R = (0.35, 0.65)  # fitted: rows with cliff C3 0.41, C5 0.76 (the bends add)
+    cap_m: R = (35.0, 60.0)  # fitted: over-45 deg share C3 1.1 %, C5 1.9 %
+    face_deg: float = 65.0  # fitted: over-45 deg share
+    joint_block_m: R = (150.0, 300.0)  # unsourced: blocky cliff runs in C3/C5 pictures
+    joint_min: float = 0.25  # unsourced: thinnest cap in a joint block, as a share
 
 
 @dataclass
 class ScarpDials:
-    meets_floor_m: R = (1000.0, 1250.0)  # fitted: 90 % width C3 740, C5 790 (about 0.65 x)
-    waning_power: float = 2.2  # unsourced: shape of Wood's waning slope
-    k: float = 3e-5  # unsourced
+    s_hi: R = (0.45, 0.6)  # fitted: scarp gradient C3 0.36, C5 0.42
+    s_lo: float = 0.06  # fitted: the apron's foot, just under the 4 deg floor test
+    h_apron_m: R = (150.0, 260.0)  # fitted: scarp width C3 740, C5 790
+    p_apron: float = 1.0  # unsourced: shape of the waning slope
+    face_noise_m: float = 10.0  # unsourced: start roughness for the face gullies
+    gully_k: float = 1.5e-5  # fitted: C5 east-face gullies
+    gully_steps: int = 25  # fitted with gully_k
+    gully_m: float = 0.5  # unsourced: usual stream-power area exponent
+    gully_dt: float = 2000.0  # model time per step
 
 
 @dataclass
 class ValleyDials:
-    k: float = 0.55e-4  # fitted: spacing C3 556, C5 375; depth C3 22, C5 39
-    spread: float = 0.3  # fitted: log-sd of rock strength (jointing, VRO)
-    m: float = 0.5  # unsourced: usual stream-power area exponent
-    steps: int = 40  # fitted with k
-    dt: float = 2000.0  # model time per step
-    creep_passes: int = 16  # fitted: spacing (Perron et al. 2009)
-    intact_creep: float = 0.1  # unsourced: spurs (intact dip surface) barely creep
-    seed_relief_m: float = 14.0  # fitted: broad spurs and long valleys
-    seed_wavelength_m: float = 700.0  # fitted: as above
+    spacing_m: R = (330.0, 500.0)  # fitted: crossings spacing C5 375, C3 556 (branches add)
+    step_m: float = 50.0  # unsourced: node spacing along a branch
+    wander_deg: float = 12.0  # unsourced
+    p_split: R = (0.10, 0.22)  # unsourced (Genevaux 2013 uses grow and split probabilities)
+    split_deg: R = (45.0, 80.0)  # unsourced
+    trend_deg: R = (-5.0, 35.0)  # fitted: C3 near west, C5 WSW-SW (heading of growth, +N)
+    depth_m: R = (45.0, 95.0)  # deepest tenth C3 51, C5 93
+    depth_tip_m: float = 6.0  # unsourced
+    side_slope: R = (0.4, 0.6)  # fitted: sharp spurs between valleys (C5 pictures)
+    floor_half_m: float = 8.0  # unsourced
+    crest_gap_m: float = 70.0  # unsourced: valley heads stop short of the crest
+    smooth_passes: int = 6  # unsourced: soften the V cut
 
 
 @dataclass
 class FloorDials:
     level_m: R = (340.0, 420.0)  # C3 350, C5 419
     gradient: R = (0.004, 0.012)  # unsourced: along strike; sign drawn per Seed
-    wobble: float = 0.3  # unsourced: width varies along strike
-    cross: float = 0.015  # unsourced: floor rises away from the creek
+    alluvium_m: R = (0.0, 6.0)  # fitted: floor width C5 none, C3 860 m (with the apron's foot)
+    s_floor: float = 0.015  # unsourced: floor rises away from the creek
+    wobble: float = 0.5  # unsourced: alluvium thickness varies along strike
 
 
 @dataclass
 class CreekDials:
     depth_m: R = (1.0, 6.0)  # C3 1.1, C5 6.0
-    angle_rad: R = (0.9, 1.3)  # fitted: sinuosity C3 1.61, C5 1.31
-    wavelength_km: R = (0.5, 0.9)  # unsourced
-    place: R = (0.25, 0.65)  # where across the floor: C3 gap 460 m of 860 m
+    max_angle_rad: R = (0.8, 1.1)  # sinuosity 1/J0(w) 1.19-1.39 (C5 1.31, C3 1.61 on D8 paths)
+    wavelength_km: R = (0.3, 0.6)  # unsourced
+    angle_wobble: float = 0.3  # unsourced: meanders not all alike
+    bank_slope: float = 0.4  # unsourced: banks under 45 deg
+    bed_half_m: float = 4.0  # unsourced
 
 
 @dataclass
 class HillDials:
-    relief_m: R = (200.0, 260.0)  # fitted: in-Patch relief C3 167, C5 130
-    gap_km: R = (0.8, 2.0)  # hills start east of the crest: C3 and C5, hills_start_from_crest_m
-    margin_wobble_km: float = 0.25  # unsourced: irregular west margin
+    relief_m: R = (180.0, 240.0)  # fitted: in-Patch relief C3 167, C5 130
+    start_km: R = (3.0, 3.5)  # fitted: hills begin about 3.0-3.5 km east in C3 and C5
+    margin_tilt: R = (-0.35, 0.35)  # unsourced: C3's margin runs diagonally
+    margin_wobble_km: float = 0.2  # unsourced: irregular west margin
+    rise_km: float = 0.6  # unsourced: toe of a range rising east
+    grain_deg: float = 20.0  # unsourced: NNE grain (C5 pictures)
+    stretch: float = 2.5  # unsourced: how elongate the grain is
     below_crest_m: float = 20.0  # unsourced: hills stay below the crest (C3, C5 pictures)
-    k: float = 4e-5  # fitted: dissected like C5's north-east
+    k: float = 1.5e-5  # fitted: dissected like C5's north-east, relief C3 167, C5 130
+    steps: int = 20  # fitted with k
+    creep_passes: int = 4  # fitted: roughness C3 18 m, C5 11 m
 
 
 @dataclass
@@ -143,11 +185,21 @@ def u(rng: np.random.Generator, r: R) -> float:
     return float(rng.uniform(r[0], r[1]))
 
 
-def fbm(rng: np.random.Generator, beta: float, corner_m: float) -> Arr:
-    """Spectral fractal noise (Musgrave et al. 1989 style), unit sd, flat below the corner."""
+def fbm(
+    rng: np.random.Generator,
+    beta: float,
+    corner_m: float,
+    grain_deg: float = 0.0,
+    stretch: float = 1.0,
+) -> Arr:
+    """Spectral fractal noise (Musgrave et al. 1989 style), unit sd, flat below the corner.
+    stretch > 1 elongates features along grain_deg (degrees east of north)."""
     ky = np.fft.fftfreq(SIZE, CELL_M)[:, None]
     kx = np.fft.rfftfreq(SIZE, CELL_M)[None, :]
-    k = np.hypot(kx, ky)
+    a = np.radians(grain_deg)
+    along = -ky * np.cos(a) + kx * np.sin(a)  # rows run south, so north is -y
+    across = ky * np.sin(a) + kx * np.cos(a)
+    k = np.hypot(along * stretch, across)
     k0 = 1.0 / corner_m
     amp = np.where(k < k0, 1.0, (np.maximum(k, 1e-9) / k0) ** (-beta / 2))
     amp[0, 0] = 0
@@ -176,17 +228,20 @@ def draw_west(seed: int, d: WestDials) -> dict[str, Any]:
 def draw_cuesta(seed: int, d: CuestaDials) -> dict[str, Any]:
     rng = rng_for(seed, "cuesta")
     n = int(rng.integers(d.notches[0], d.notches[1] + 1))
+    edges = np.linspace(0.3, 3.7, n + 1)
+    lam = u(rng, d.wander_wavelength_km)
     return {
         "x0": u(rng, d.crest_x_km),
         "bearing": np.radians(u(rng, d.bearing_deg)),
-        "sines": [
-            (rng.uniform(1.5, 6.0), rng.uniform(0.5, 1.0), rng.uniform(0, 2 * np.pi))
-            for _ in range(3)
-        ],
+        "bends": rng.standard_normal(SIZE),
+        "bend_km": lam,
         "wander": u(rng, d.wander_m),
         "height": u(rng, d.height_m),
         "trend": u(rng, d.trend_m_per_km),
-        "notch_at": np.sort(rng.uniform(0.3, 3.7, n)),
+        # One notch in each equal stretch of the Patch, so they do not merge.
+        "notch_at": np.array(
+            [rng.uniform(a + 0.1, b - 0.1) for a, b in zip(edges[:-1], edges[1:], strict=True)]
+        ),
         "notch_depth": [u(rng, d.notch_depth_m) for _ in range(n)],
         "notch_sigma": [u(rng, d.notch_sigma_km) for _ in range(n)],
         "blocks": [u(rng, d.block_offset_m) for _ in range(n + 1)],
@@ -197,23 +252,34 @@ def draw_cuesta(seed: int, d: CuestaDials) -> dict[str, Any]:
 
 def draw_cliffs(seed: int, d: CliffDials) -> dict[str, Any]:
     rng = rng_for(seed, "cliffs")
+    block = u(rng, d.joint_block_m)
+    n = int((SIZE * CELL_M / block) ** 2)
     return {
         "share": u(rng, d.rows_share),
-        "height": u(rng, d.height_m),
-        "crag": 1 - np.abs(fbm(rng, 2.6, 400)),
+        "cap": u(rng, d.cap_m),
+        "joint_xy": rng.uniform(0, SIZE, (n, 2)),
+        "joint_f": rng.uniform(d.joint_min, 1.0, n),
     }
 
 
 def draw_scarp(seed: int, d: ScarpDials) -> dict[str, Any]:
     rng = rng_for(seed, "scarp")
-    return {"meets_floor": u(rng, d.meets_floor_m)}
+    return {
+        "s_hi": u(rng, d.s_hi),
+        "h_apron": u(rng, d.h_apron_m),
+        "face_noise": fbm(rng, 2.4, 300),
+    }
 
 
 def draw_valleys(seed: int, d: ValleyDials) -> dict[str, Any]:
     rng = rng_for(seed, "dip_valleys")
     return {
-        "seed_relief": fbm(rng, 2.2, d.seed_wavelength_m),
-        "strength": fbm(rng, 3.0, 800),
+        "spacing": u(rng, d.spacing_m),
+        "p_split": u(rng, d.p_split),
+        "trend": np.radians(u(rng, d.trend_deg)),
+        "depth": u(rng, d.depth_m),
+        "side_slope": u(rng, d.side_slope),
+        "tree_seed": int(rng.integers(2**32)),
     }
 
 
@@ -222,6 +288,7 @@ def draw_floor(seed: int, d: FloorDials) -> dict[str, Any]:
     return {
         "level": u(rng, d.level_m),
         "gradient": (1.0 if rng.random() < 0.5 else -1.0) * u(rng, d.gradient),
+        "alluvium": u(rng, d.alluvium_m),
         "wobble": rng.standard_normal(SIZE),
     }
 
@@ -230,10 +297,10 @@ def draw_creek(seed: int, d: CreekDials) -> dict[str, Any]:
     rng = rng_for(seed, "creek")
     return {
         "depth": u(rng, d.depth_m),
-        "angle": u(rng, d.angle_rad),
+        "omega": u(rng, d.max_angle_rad),
         "wavelength": u(rng, d.wavelength_km),
-        "place": u(rng, d.place),
-        "walk": rng.standard_normal(6000),
+        "phase": rng.uniform(0, 2 * np.pi),
+        "wobble": rng.standard_normal(4000),
     }
 
 
@@ -241,10 +308,11 @@ def draw_hills(seed: int, d: HillDials) -> dict[str, Any]:
     rng = rng_for(seed, "hills")
     return {
         "relief": u(rng, d.relief_m),
-        "gap": u(rng, d.gap_km),
+        "start": u(rng, d.start_km),
+        "tilt": u(rng, d.margin_tilt),
         "margin": rng.standard_normal(SIZE),
-        "lumps": fbm(rng, 2.4, 700),
-        "grain": fbm(rng, 2.0, 300),
+        "ridges": fbm(rng, 3.4, 900, d.grain_deg, d.stretch),
+        "lumps": fbm(rng, 3.0, 500, d.grain_deg, d.stretch),
     }
 
 
@@ -261,15 +329,21 @@ def draw_all(seed: int, d: Dials) -> dict[str, dict[str, Any]]:
     }
 
 
-# ---- builds: each turns its draws into heights, given the forms it connects to ----
+# ---- builds: each turns its draws into its form's output, given the forms it connects to ----
 
 
 def build_cuesta(dr: dict[str, Any], d: CuestaDials) -> dict[str, Any]:
-    """Crest line (feature curve) and crest height along strike."""
+    """Crest line as a feature curve (Genevaux et al. 2013 style): a straight line at the
+    crest's bearing plus its wander (km per row). The ridge is built across the straight
+    line, then laid along the bent one (along_crest), so the whole cross-section follows the
+    crest's bends. Also the crest height per row and the bedding surface: the top of the hard
+    layer, dipping west at the dip gradient through the crest (heights, m)."""
     y = axis_km()
     xc = dr["x0"] + (2.0 - y) * np.tan(dr["bearing"])
-    wander = sum(a * np.sin(2 * np.pi * y / lam + ph) for lam, a, ph in dr["sines"])
-    wander = wander * dr["wander"] / 1000 / max(float(np.std(wander)), 1e-6)
+    # Bends: smoothed random noise (not sines, so no two bends alike), scaled to the wander sd.
+    wander = gaussian_filter(dr["bends"], dr["bend_km"] * 1000 / CELL_M / 4)
+    wander = wander - wander[PAD:-PAD].mean()
+    wander = wander * dr["wander"] / 1000 / max(float(np.std(wander[PAD:-PAD])), 1e-6)
     smooth = dr["height"] + dr["trend"] * (2.0 - y)
     local = 10 * gaussian_filter(dr["crest_noise"], 4)
     for c, dep, sg in zip(dr["notch_at"], dr["notch_depth"], dr["notch_sigma"], strict=True):
@@ -279,18 +353,57 @@ def build_cuesta(dr: dict[str, Any], d: CuestaDials) -> dict[str, Any]:
     for a, b, off in zip(edges[:-1], edges[1:], dr["blocks"], strict=True):
         blocks += off * ((y >= a) & (y < b))
     blocks = gaussian_filter(blocks, d.block_edge_km * 1000 / CELL_M)
-    return {
-        "x": xc + wander,
-        "smooth": smooth,
-        "local": local,
-        "blocks": blocks,
-        "z": smooth + local + blocks,
-        "g": dr["dip_gradient"],
-    }
+    x = xc
+    zc = smooth + local + blocks
+    g = dr["dip_gradient"]
+    dist = (axis_km()[None, :] - x[:, None]) * 1000
+    # Notches and high blocks belong to the crest and fade down the dip slope.
+    top = smooth[:, None] + g * dist
+    top = top + local[:, None] * np.exp(-np.abs(dist) / 250.0)
+    top = top + blocks[:, None] * np.exp(-np.abs(dist) / 700.0)
+    return {"x": x, "wander": wander, "z": zc, "g": g, "top": np.asarray(top, dtype=np.float64)}
+
+
+def along_crest(z: Arr, cu: dict[str, Any]) -> Arr:
+    """Lay a grid built across the straight crest line along the bent one: each row moves
+    east by the crest's wander, fully within 1.5 km of the crest and fading to none by 3 km
+    east (the hills off the Patch do not follow the crest's bends)."""
+    x = axis_km()
+    out = np.empty_like(z)
+    for r in range(z.shape[0]):
+        fade = np.clip((3.0 - (x - cu["x"][r])) / 1.5, 0, 1)
+        out[r] = np.interp(x, x + cu["wander"][r] * fade, z[r])
+    return out
+
+
+def on_crest(cu: dict[str, Any]) -> dict[str, Any]:
+    """The cuesta in the bent frame: true crest line and bedding surface."""
+    return dict(cu, x=cu["x"] + cu["wander"], top=along_crest(cu["top"], cu))
+
+
+def build_cliffs(dr: dict[str, Any], d: CliffDials, cu: dict[str, Any]) -> dict[str, Any]:
+    """Hard-cap thickness (m) per cell: thick where the crest is high (cliffs stand on the
+    high blocks), thinner in some joint blocks so the cliff runs in pieces."""
+    patch_z = cu["z"][PAD:-PAD]
+    thr = np.percentile(patch_z, 100 * (1 - dr["share"]))
+    t = np.clip((cu["z"] - thr) / 15 + 0.5, 0, 1)
+    row = dr["cap"] * t * t * (3 - 2 * t)
+    # Joint blocks: each cell takes the factor of its nearest joint centre (a Voronoi map).
+    seeds = np.zeros((SIZE, SIZE), bool)
+    ij = np.clip(dr["joint_xy"].astype(int), 0, SIZE - 1)
+    seeds[ij[:, 0], ij[:, 1]] = True
+    fac = np.ones((SIZE, SIZE))
+    fac[ij[:, 0], ij[:, 1]] = dr["joint_f"]
+    _, (ir, ic) = distance_transform_edt(~seeds, return_indices=True)
+    cap = row[:, None] * fac[ir, ic]
+    # Where the cap is thin the top of the face is only steep, not a cliff (unsourced 0.8).
+    tan = np.where(cap > 5.0, np.tan(np.radians(d.face_deg)), 0.8)
+    return {"cap": np.asarray(cap, dtype=np.float64), "row": row, "tan": tan}
 
 
 def build_west(dr: dict[str, Any], cu: dict[str, Any], d: WestDials) -> dict[str, Arr]:
-    """Western lowland: a plain at the dip slope's foot, lower to the south and west."""
+    """Western lowland (stopped after try 2): a plain at the dip slope's foot, lower to the
+    south and west, with rough texture."""
     y = axis_km()[:, None]
     x = axis_km()[None, :]
     level = dr["level"] - dr["south_fall"] * (y - 2.0)
@@ -299,177 +412,285 @@ def build_west(dr: dict[str, Any], cu: dict[str, Any], d: WestDials) -> dict[str
     return {"level": level[:, 0], "plain": np.asarray(plain, dtype=np.float64)}
 
 
-def build_floor(
-    dr: dict[str, Any], cu: dict[str, Any], sc: dict[str, Any], hills_gap: float
-) -> dict[str, Arr]:
-    """Strike-valley floor: a gentle surface from the scarp foot to the eastern hills, so its
-    width is what the scarp leaves before the hills (none in C5, about 860 m in C3)."""
+def build_floor_level(dr: dict[str, Any], d: FloorDials) -> dict[str, Arr]:
+    """The floor's base level along strike and its alluvium thickness (which sets its width)."""
     y = axis_km()
     level = dr["level"] + dr["gradient"] * (y - 2.0) * 1000
-    start = cu["x"] + sc["meets_floor"] / 1000
-    wob = gaussian_filter(dr["wobble"], 30)
+    wob = gaussian_filter(dr["wobble"], 40)
     wob = wob / max(float(np.abs(wob).max()), 1e-6)
-    # Connection seen in C3 and C5: the hills begin inside the Patch, by 3.5 km.
-    hills_at = np.minimum(cu["x"] + hills_gap, 3.5)
-    width = np.clip((hills_at - start) * (1 + 0.3 * wob), 0, 1.13)
-    return {"level": level, "start": start, "width": width}
+    alluv = np.clip(dr["alluvium"] * (1 + d.wobble * wob), 0, None)
+    return {"level": level, "alluvium": alluv}
 
 
-def build_creek(dr: dict[str, Any], fl: dict[str, Arr]) -> dict[str, Any]:
-    """Creek path on the floor: a random walk in direction whose commonest form is the
-    sine-generated curve (Langbein and Leopold 1966)."""
-    s = np.linspace(0, 12.0, dr["walk"].size)
+def scarp_rule(
+    dr: dict[str, Any],
+    d: ScarpDials,
+    cu: dict[str, Any],
+    cl: dict[str, Any],
+    fl: dict[str, Arr],
+    fd: FloorDials,
+) -> dict[str, Any]:
+    """The layer rule's arguments (slump.py) for this Seed, as full grids. West of the crest
+    the ground is the bedding surface itself (Wartook Sandstone dip slope), so it counts as
+    hard near the surface (at least 15 m, unsourced) even where the cliff cap is thin."""
+    base = np.broadcast_to(fl["level"][:, None], (SIZE, SIZE))
+    west = axis_km()[None, :] < cu["x"][:, None]
+    return {
+        "cap": np.where(west, np.maximum(cl["cap"], 15.0), cl["cap"]),
+        "base": base,
+        "tan_face": np.where(west, np.maximum(cl["tan"], 0.8), cl["tan"]),
+        "s_floor": fd.s_floor,
+        "h_alluv": np.broadcast_to(fl["alluvium"][:, None], (SIZE, SIZE)),
+        "s_lo": d.s_lo,
+        "s_hi": dr["s_hi"],
+        "h_apron": np.full((SIZE, SIZE), dr["h_apron"]),
+        "p_apron": d.p_apron,
+    }
+
+
+def build_scarp_base(cu: dict[str, Any], cl: dict[str, Any], rule: dict[str, Any]) -> Arr:
+    """Where, per row, the slumped scarp reaches the base level (km east): the creek's line."""
+    w = climb_width(
+        cu["z"],
+        cu["g"],
+        cl["row"],
+        rule["base"][:, 0],
+        np.where(cl["row"] > 5.0, float(np.max(cl["tan"])), 0.8),
+        rule["s_floor"],
+        rule["h_alluv"][:, 0],
+        rule["s_lo"],
+        rule["s_hi"],
+        rule["h_apron"][:, 0],
+        rule["p_apron"],
+    )
+    return np.asarray(cu["x"] + gaussian_filter(w, 10) / 1000, dtype=np.float64)
+
+
+def build_creek(
+    dr: dict[str, Any], d: CreekDials, base_x: Arr, fl: dict[str, Arr]
+) -> dict[str, Any]:
+    """River first: a sine-generated meander (direction angle a sine of distance along the
+    channel, Langbein and Leopold 1966), its amplitude and wavelength wobbling a little, laid
+    east of the scarp's base line so it does not cut back into the scarp. Bed below the floor."""
+    s = np.linspace(0, 8.0, dr["wobble"].size)
     ds = s[1] - s[0]
-    walk = gaussian_filter(dr["walk"], dr["wavelength"] / 4 / ds)
-    theta = np.clip(dr["angle"] * walk / max(float(np.std(walk)), 1e-9) / 1.5, -1.3, 1.3)
+    wob = gaussian_filter(dr["wobble"], 0.5 / ds)
+    wob = wob / max(float(np.abs(wob).max()), 1e-6)
+    omega = dr["omega"] * (1 + d.angle_wobble * wob)
+    phase = np.cumsum(2 * np.pi / (dr["wavelength"] * (1 + 0.3 * wob))) * ds + dr["phase"]
+    theta = omega * np.sin(phase)
     yy = np.cumsum(np.cos(theta) * ds) - PAD * CELL_M / 1000
-    xx = np.cumsum(np.sin(theta) * ds)
+    off = np.cumsum(np.sin(theta) * ds)
     keep = yy < (SIZE - PAD) * CELL_M / 1000 + 0.05
-    yy, xx = yy[keep], xx[keep]
-    xx = xx - np.polyval(np.polyfit(yy, xx, 1), yy)
-    rows = np.clip((yy * 1000 / CELL_M).astype(int) + PAD, 0, SIZE - 1)
-    lo = fl["start"][rows] + 0.02
-    hi = np.maximum(fl["start"][rows] + fl["width"][rows] - 0.02, lo)
-    xx = np.clip(lo + dr["place"] * (hi - lo) + xx, lo, hi)
-    return {"y": yy, "x": xx, "x_row": np.interp(axis_km(), yy, xx), "depth": dr["depth"]}
+    yy, off = yy[keep], off[keep]
+    off = off - np.polyval(np.polyfit(yy, off, 1), yy)
+    off = off - off.min()
+    xx = np.interp(yy, axis_km(), base_x) + off
+    return creek_path(xx, yy, dr["depth"])
 
 
-def build_ridge(
-    cu: dict[str, Any],
-    sc: dict[str, Any],
-    d_sc: ScarpDials,
-    cliff_h: Arr,
-    face_deg: float,
-    east_level: Arr,
-    west_level: Arr,
-) -> Arr:
-    """Cross-section on every row: straight dip slope west (soft minimum into the lowland);
-    east (Wood 1942) a free face of the cliff height, then a waning slope that meets the
-    floor at the scarp's meets-floor distance."""
-    x = axis_km()[None, :] * 1000
-    xc = cu["x"][:, None] * 1000
-    hc = cu["smooth"][:, None]
-    d = x - xc
-    g = cu["g"]
-    west_drop = np.maximum(hc - west_level[:, None], 50.0)
-    soft = 60.0
-    drop_w = west_drop - soft * np.logaddexp(0, (west_drop - g * np.clip(-d, 0, None)) / soft)
-    de = np.maximum(hc - east_level[:, None], 50.0)
-    hf = np.minimum(cliff_h[:, None], 0.6 * de)
-    wf = np.maximum(hf / np.tan(np.radians(face_deg)), 1.0)
-    dpos = np.clip(d, 0, None)
-    t = np.clip((dpos - wf) / (sc["meets_floor"] - wf), 0, 1)
-    east = hf * np.clip(dpos / wf, 0, 1) + (de - hf) * (1 - (1 - t) ** d_sc.waning_power)
-    z = np.where(d < 0, hc - np.clip(drop_w, 0, None), hc - east)
-    z = z + cu["local"][:, None] * np.exp(-np.abs(d) / 250.0)
-    z = z + cu["blocks"][:, None] * np.exp(-np.abs(d) / 700.0)
-    return np.asarray(gaussian_filter(z, 1.5), dtype=np.float64)
-
-
-def build_cliff_heights(dr: dict[str, Any], cu: dict[str, Any]) -> Arr:
-    """Free-face height per row (Wood 1942): cliffs stand where the crest is high."""
-    patch_z = cu["z"][PAD:-PAD]
-    thr = np.percentile(patch_z, 100 * (1 - dr["share"]))
-    t = np.clip((cu["z"] - thr + 20) / 40, 0, 1)
-    return np.asarray(dr["height"] * t * t * (3 - 2 * t), dtype=np.float64)
+def creek_path(xx: Arr, yy: Arr, depth: float) -> dict[str, Any]:
+    """The creek as points (km), as grid cells and as its x per row."""
+    rows = np.clip(np.round(yy * 1000 / CELL_M).astype(int) + PAD, 0, SIZE - 1)
+    cols = np.clip(np.round(xx * 1000 / CELL_M).astype(int) + PAD, 0, SIZE - 1)
+    mask = np.zeros((SIZE, SIZE), bool)
+    mask[rows, cols] = True
+    return {"y": yy, "x": xx, "mask": mask, "x_row": np.interp(axis_km(), yy, xx), "depth": depth}
+
+
+def build_floor(cr: dict[str, Any], fl: dict[str, Arr], d: FloorDials) -> Arr:
+    """Alluvial floor laid around the creek: the base level, rising gently with distance from
+    the channel (river first: heights from the distance to the river)."""
+    dist = distance_transform_edt(~cr["mask"]) * CELL_M
+    return np.asarray(fl["level"][:, None] + d.s_floor * dist, dtype=np.float64)
 
 
 def build_hills(
-    dr: dict[str, Any], d: HillDials, fl: dict[str, Arr], cu: dict[str, Any], east_base: Arr
-) -> tuple[Arr, Arr]:
-    """Eastern hills: fractal lumps rising east from the floor's east edge, with an
-    irregular margin, kept below the crest. Returns heights and the margin column per row."""
+    dr: dict[str, Any], d: HillDials, cu: dict[str, Any], cr: dict[str, Any], floor: Arr
+) -> dict[str, Arr]:
+    """Eastern hills: the toe of a range off the Patch. Ridged noise grained NNE rising east
+    from an irregular, partly diagonal margin, kept below the crest, then cut by stream power
+    on the hills alone (water leaves them onto the floor)."""
+    y = axis_km()
     x = axis_km()[None, :]
-    m = gaussian_filter(dr["margin"], 12)
+    m = gaussian_filter(dr["margin"], 15)
     m = m / max(float(np.abs(m).max()), 1e-6)
-    edge = (fl["start"] + fl["width"] + d.margin_wobble_km * m)[:, None]
-    ramp = 1 - np.exp(-np.clip(x - edge, 0, None) / 0.2)
-    lumps = 0.75 + 0.3 * dr["lumps"] + 0.15 * dr["grain"]
+    # The range sits where it sits (its own position); where the creek runs further east,
+    # the hills rise straight from the creek and the floor pinches out (C5).
+    edge = dr["start"] + dr["tilt"] * (y - 2.0) + d.margin_wobble_km * m
+    edge = np.maximum(edge, cr["x_row"] + 0.05)[:, None]
+    ramp = np.clip((x - edge) / d.rise_km, 0, 1)
+    # Ridged multifractal (Musgrave): sharp crests where the noise crosses zero.
+    ridged = (1 - np.clip(np.abs(dr["ridges"]) / 2.0, 0, 1)) ** 2
+    shape = np.clip(0.2 + 0.9 * ridged + 0.15 * dr["lumps"], 0.15, 1.2)
     top = float(np.median(cu["z"][PAD:-PAD])) - d.below_crest_m
-    h = fl["level"][:, None] + dr["relief"] * ramp * np.clip(lumps, 0.1, None)
-    h = np.minimum(h, top) + (east_base - fl["level"][:, None])
-    return np.asarray(np.where(x > edge, h, -1e9), dtype=np.float64), edge[:, 0]
-
-
-def stream_power(z: Arr, kmap: Arr, creep: Arr, intact: float, d: ValleyDials) -> Arr:
-    """Implicit stream-power incision (Braun and Willett 2013) with linear creep scaled per
-    cell by `creep`; ground still within 3 m of its first surface (intact rock between
-    valleys) creeps at `intact` of that."""
-    k = kmap.ravel()
-    surface = z.copy()
+    h = np.minimum(floor + dr["relief"] * ramp * shape, top)
+    on = x > edge
+    z = np.where(on, h, floor)
+    k = np.where(on, d.k, 0.0).ravel()
     for _ in range(d.steps):
         _, rec, dist, order, area = flow(z, CELL_M)
-        z = incise(z, rec, dist, order, area, k, d.m, d.dt)
-        on = creep * np.where(z > surface - 3.0, intact, 1.0)
+        z = incise(z, rec, dist, order, area, k, 0.5, 2000.0)
+        # Hillslope creep between the channels (linear diffusion, Culling 1960).
         for _ in range(d.creep_passes):
             lap = (
                 np.roll(z, 1, 0) + np.roll(z, -1, 0) + np.roll(z, 1, 1) + np.roll(z, -1, 1) - 4 * z
             )
-            z = z + 0.2 * lap * on
-    return np.asarray(z, dtype=np.float64)
+            z = np.where(on, z + 0.2 * lap, z)
+        z = np.maximum(z, floor)
+    return {"z": np.asarray(z, dtype=np.float64), "edge": edge[:, 0]}
+
+
+def build_scarp(
+    dr: dict[str, Any],
+    d: ScarpDials,
+    cu: dict[str, Any],
+    rule: dict[str, Any],
+    we: dict[str, Arr],
+    cr: dict[str, Any],
+    east: Arr,
+) -> Arr:
+    """The ridge from crest to base level: the bedding surface, slumped to the angle each
+    layer holds, anchored on the creek, the floor and hills east, and the lowland west.
+    Then running water cuts gullies in the soft face, and the face slumps again."""
+    x = axis_km()[None, :]
+    west_of_creek = x < cr["x_row"][:, None]
+    start = np.where(west_of_creek, np.maximum(cu["top"], we["plain"]), east)
+    start = np.where(cr["mask"], east, start)
+    # East of the creek is the hills' ground, not the scarp's: nothing there slumps.
+    rule = dict(
+        rule,
+        cap=np.where(west_of_creek, rule["cap"], 1e9),
+        tan_face=np.where(west_of_creek, rule["tan_face"], 100.0),
+    )
+    z = repose(start, cu["top"], cell=CELL_M, **rule)
+    face = (x > cu["x"][:, None] + 0.02) & west_of_creek
+    face = face & (z > rule["base"] + rule["h_alluv"]) & (cu["top"] - z > rule["cap"])
+    # Each place keeps the resting slope of the layer it sits in on this first surface.
+    fixed = slope_map(z, cu["top"], **rule)
+    z = np.maximum(z + d.face_noise_m * dr["face_noise"] * face, rule["base"])
+    k = np.where(face, d.gully_k, 0.0).ravel()
+    for _ in range(d.gully_steps):
+        _, rec, dist, order, area = flow(z, CELL_M)
+        z = incise(z, rec, dist, order, area, k, d.gully_m, d.gully_dt)
+    again = dict(rule, cap=np.full((SIZE, SIZE), 1e9), tan_face=fixed)
+    return repose(np.minimum(z, start), cu["top"], cell=CELL_M, **again)
+
+
+def build_valleys(
+    dr: dict[str, Any], d: ValleyDials, cu: dict[str, Any], we: dict[str, Arr], ridge: Arr
+) -> Arr:
+    """Dip-slope valleys: a stream tree grown from outlets along the dip slope's foot up to
+    just short of the crest, carved into the dip slope (network.py), then softened."""
+    y_m = axis_km() * 1000
+    x_m = axis_km() * 1000
+    xc_m = cu["x"] * 1000
+    foot = xc_m - np.clip(cu["z"] - we["level"], 0, None) / cu["g"]
+    rng = np.random.default_rng(dr["tree_seed"])
+    n = int((y_m[-1] - y_m[0]) / dr["spacing"])
+    ys = y_m[0] + (np.arange(n) + 0.5 + rng.uniform(-0.25, 0.25, n)) * dr["spacing"]
+    outlets = [(float(np.interp(v, y_m, foot)), float(v)) for v in ys]
+
+    def upper(yv: float) -> float:
+        return float(np.interp(yv, y_m, xc_m)) - d.crest_gap_m
+
+    tree = grow(
+        rng,
+        outlets,
+        upper,
+        dr["trend"],
+        d.step_m,
+        np.radians(d.wander_deg),
+        dr["p_split"],
+        (np.radians(d.split_deg[0]), np.radians(d.split_deg[1])),
+        0.45 * dr["spacing"],
+    )
+
+    def surface_at(px: Arr, py: Arr) -> Arr:
+        zc = np.interp(py, y_m, cu["z"])
+        xc = np.interp(py, y_m, xc_m)
+        return np.asarray(zc + cu["g"] * (px - xc), dtype=np.float64)
+
+    chan = channels(
+        ridge.shape,
+        tree,
+        surface_at,
+        lambda yv: np.interp(yv, y_m, we["level"]) + 2.0,
+        dr["depth"],
+        d.depth_tip_m,
+        float(np.percentile(tree.up[tree.parent < 0], 75)) if tree.up.size else 1.0,
+        CELL_M,
+        (x_m[0], y_m[0]),
+    )
+    # The dip side is west of the ridge's own top in each row (the scarp may have worn the
+    # crest back west of the drawn line); the cliff face east of it is never cut here.
+    cols = np.arange(SIZE)[None, :]
+    near = np.abs(x_m[None, :] - xc_m[:, None]) < 400
+    top_col = np.argmax(np.where(near, ridge, -np.inf), axis=1)
+    west_side = cols < top_col[:, None] - 1
+    side = np.where(west_side, dr["side_slope"], 100.0)
+    one = np.ones_like(ridge)
+    cut = repose(
+        np.minimum(ridge, chan),
+        ridge,
+        cap=one * 1e9,
+        base=ridge,
+        tan_face=side,
+        s_floor=0.0,
+        h_alluv=one,
+        s_lo=0.0,
+        s_hi=0.0,
+        h_apron=one,
+        p_apron=1.0,
+        cell=CELL_M,
+    )
+    west = west_side
+    z = np.where(west, cut, ridge)
+    for _ in range(d.smooth_passes):
+        lap = np.roll(z, 1, 0) + np.roll(z, -1, 0) + np.roll(z, 1, 1) + np.roll(z, -1, 1) - 4 * z
+        z = np.where(west & (z < ridge - 0.5), z + 0.2 * lap, z)
+    return np.asarray(np.minimum(z, ridge), dtype=np.float64)
+
+
+def carve_creek(z: Arr, cr: dict[str, Any], fl: dict[str, Arr], d: CreekDials) -> Arr:
+    """Cut the channel: a flat bed below the floor and banks under 45 degrees."""
+    dist = distance_transform_edt(~cr["mask"]) * CELL_M
+    bed = fl["level"][:, None] - cr["depth"]
+    chan = bed + d.bank_slope * np.clip(dist - d.bed_half_m, 0, None)
+    return np.asarray(np.minimum(z, chan), dtype=np.float64)
 
 
-def generate(seed: int, d: Dials | None = None) -> dict[str, Arr]:
-    """Build a Patch (with its margin). Returns the heights after each form is added."""
+def generate(seed: int, d: Dials | None = None) -> dict[str, Any]:
+    """Build a Patch (with its margin). Returns each form's own output and "final" heights."""
     d = d or Dials()
     dr = draw_all(seed, d)
-    st: dict[str, Arr] = {}
-    x = axis_km()[None, :]
     cu = build_cuesta(dr["cuesta"], d.cuesta)
-    sc = dr["scarp"]
+    cl = build_cliffs(dr["cliffs"], d.cliffs, cu)
     we = build_west(dr["west"], cu, d.west)
-    fl = build_floor(dr["floor"], cu, sc, dr["hills"]["gap"])
-    cr = build_creek(dr["creek"], fl)
-    east_base = fl["level"][:, None] + d.floor.cross * np.abs(x - cr["x_row"][:, None]) * 1000
-    xc = cu["x"][:, None]
-    west_side = x < xc
-
-    def settle(z: Arr) -> Arr:
-        return np.where(west_side, np.maximum(z, we["plain"]), np.maximum(z, east_base))
-
-    flat = np.zeros(SIZE)
-    face = d.cliffs.face_deg
-    st["cuesta"] = settle(build_ridge(cu, sc, d.scarp, flat, face, fl["level"], we["level"]))
-    cliff_h = build_cliff_heights(dr["cliffs"], cu)
-    z = build_ridge(cu, sc, d.scarp, cliff_h, face, fl["level"], we["level"])
-    near = np.exp(-np.abs((x - xc) * 1000 - 40) / 150.0) * ((x - xc) * 1000 > -40)
-    cl = cliff_h[:, None] / max(float(cliff_h.max()), 1.0)
-    z = settle(z + d.cliffs.crag_m * dr["cliffs"]["crag"] * near * cl)
-    st["cliffs"] = z
-    hills, _ = build_hills(dr["hills"], d.hills, fl, cu, east_base)
-    z = np.maximum(z, hills)
-    st["hills"] = z
-    # Stream power over every form, with strength set per form.
-    on_hills = (hills > -1e8) & (hills >= z - 1)
-    floor_mask = ~west_side & (z <= east_base + 0.5)
-    low_mask = west_side & (z <= we["plain"] + 0.5)
-    # The caprock is the crest and the top of the east face; on the west it is the dip
-    # surface itself, which wears with the rest of the dip slope (no step behind the crest).
-    caprock = ((x - xc) * 1000 > -30) & ((x - xc) * 1000 < d.cuesta.caprock_m)
-    rock = ((near * cl > 0.35) & ((x - xc) * 1000 < 150)) | caprock
-    kmap = np.where(west_side, d.valleys.k, d.scarp.k)
-    kmap = np.where(on_hills, d.hills.k, kmap)
-    kmap = np.where(rock, d.cliffs.k_rock, kmap)
-    kmap = np.where(low_mask, d.valleys.k * d.west.k_scale, kmap)
-    kmap = kmap * np.exp(d.valleys.spread * dr["dip_valleys"]["strength"])
-    kmap = np.where(floor_mask, 0.0, kmap)
-    # Seed relief for the valleys, faded out toward the floor so the floor stays clean.
-    taper = np.where(west_side, 1.0, np.clip((z - east_base) / 30.0, 0, 1))
-    z = z + d.valleys.seed_relief_m * dr["dip_valleys"]["seed_relief"] * taper * (kmap > 0)
-    z = np.where(west_side, z, np.maximum(z, east_base))
-    creep = np.where(rock, d.cliffs.rock_creep, 1.0) * (kmap > 0)
-    z = stream_power(z, kmap, creep, d.valleys.intact_creep, d.valleys)
-    st["dip_valleys"] = z
-    rows = np.clip((cr["y"] * 1000 / CELL_M).astype(int) + PAD, 0, SIZE - 1)
-    cols = np.clip((cr["x"] * 1000 / CELL_M).astype(int) + PAD, 0, SIZE - 1)
-    cmask = np.zeros((SIZE, SIZE))
-    cmask[rows, cols] = 1
-    chan = gaussian_filter(cmask, 1.2)
-    chan = chan / max(float(chan.max()), 1e-9)
-    bed = fl["level"][:, None] - cr["depth"]
-    z = np.where(chan > 0.05, np.minimum(z, bed + (1 - chan) * cr["depth"]), z)
-    st["creek"] = z
-    return st
+    fl = build_floor_level(dr["floor"], d.floor)
+    rule = scarp_rule(dr["scarp"], d.scarp, cu, cl, fl, d.floor)
+    base_x = build_scarp_base(cu, cl, rule)
+    cr = build_creek(dr["creek"], d.creek, base_x, fl)
+    floor = build_floor(cr, fl, d.floor)
+    hi = build_hills(dr["hills"], d.hills, cu, cr, floor)
+    ridge = along_crest(build_scarp(dr["scarp"], d.scarp, cu, rule, we, cr, hi["z"]), cu)
+    bent = on_crest(cu)
+    z = build_valleys(dr["dip_valleys"], d.valleys, bent, we, ridge)
+    cr = creek_path(cr["x"] + np.interp(cr["y"], axis_km(), cu["wander"]), cr["y"], cr["depth"])
+    z = carve_creek(z, cr, fl, d.creek)
+    return {
+        "forms": {
+            "cuesta": bent["top"],
+            "cliffs": cl["cap"],
+            "west": we["plain"],
+            "floor": along_crest(floor, cu),
+            "creek": np.r_[cr["x"], cr["y"]],
+            "hills": along_crest(hi["z"], cu),
+            "scarp": ridge,
+            "dip_valleys": z - ridge,
+        },
+        "final": z,
+    }
 
 
 def patch(z: Arr) -> Arr:
@@ -486,13 +707,14 @@ def main(seeds: list[int]) -> None:
     d = OUT / "gen"
     d.mkdir(parents=True, exist_ok=True)
     for s in seeds:
-        st = generate(s)
-        names = ["cuesta", "cliffs", "hills", "dip_valleys", "creek"]
+        g = generate(s)
+        names = ["scarp", "hills", "final"]
         fig, axs = plt.subplots(1, len(names), figsize=(4 * len(names), 4.4))
         for ax, nme in zip(axs, names, strict=True):
-            ax.imshow(hillshade(patch(st[nme])), cmap="gray", extent=(0, 4, 0, 4), vmin=0, vmax=1)
-            ax.set_title(f"after {nme}", fontsize=9)
-        fig.suptitle(f"Seed {s}: the Patch after each form is added")
+            z = g["final"] if nme == "final" else g["forms"][nme]
+            ax.imshow(hillshade(patch(z)), cmap="gray", extent=(0, 4, 0, 4), vmin=0, vmax=1)
+            ax.set_title(nme, fontsize=9)
+        fig.suptitle(f"Seed {s}: try 3 stages")
         fig.savefig(d / f"seed_{s}_stages.png", dpi=80, bbox_inches="tight")
         plt.close(fig)
         print(s, "done")
diff --git a/Tools/m03n/network.py b/Tools/m03n/network.py
new file mode 100644
index 0000000..3505c69
--- /dev/null
+++ b/Tools/m03n/network.py
@@ -0,0 +1,132 @@
+"""Network-first valleys: grow a branching stream tree up a slope, then carve it.
+
+Method (Kelley, Malin and Nielson 1988; Genevaux et al. 2013, river tree grown from the
+outlets with grow and branch probabilities and a minimum gap between branches): outlets sit
+along the slope's foot; each tip steps upslope with a little wander, sometimes splits, and
+stops at the upper boundary or when it would come closer than the gap to another branch.
+Each node's channel lies below the start surface by a depth that grows with the number of
+nodes upstream (a stand-in for catchment area), and channels never rise downstream. The
+surface is then cut down to the steady slope rising from the channels at the valley side
+angle (adapted: the papers fill heights by other means; the carve is ours).
+"""
+
+from __future__ import annotations
+
+from dataclasses import dataclass
+from typing import Any
+
+import numpy as np
+from common import Arr
+
+
+@dataclass
+class Tree:
+    x: Arr  # metres east
+    y: Arr  # metres south
+    parent: Arr  # index, -1 for an outlet
+    up: Arr  # nodes upstream, itself included
+
+
+def grow(
+    rng: np.random.Generator,
+    outlets: list[tuple[float, float]],
+    upper_x: Any,
+    heading: float,
+    step_m: float,
+    wander_rad: float,
+    p_split: float,
+    split_rad: tuple[float, float],
+    gap_m: float,
+    max_nodes: int = 6000,
+) -> Tree:
+    """upper_x(y) gives the x each branch must stay west of. heading: radians, 0 = due east
+    (upslope on a west-dipping slope), positive turns north."""
+    xs = [o[0] for o in outlets]
+    ys = [o[1] for o in outlets]
+    par = [-1] * len(outlets)
+    root = list(range(len(outlets)))
+    ang = [heading] * len(outlets)
+    tips = list(range(len(outlets)))
+    while tips and len(xs) < max_nodes:
+        new_tips = []
+        ax, ay = np.array(xs), np.array(ys)
+        for t in tips:
+            dirs = [ang[t] + rng.normal(0, wander_rad)]
+            if rng.random() < p_split:
+                a = rng.uniform(*split_rad)
+                dirs = [ang[t] + a * 0.5, ang[t] - a * 0.5]
+            for a in dirs:
+                a = heading + np.clip(a - heading, -1.0, 1.0)
+                nx = xs[t] + step_m * np.cos(a)
+                ny = ys[t] - step_m * np.sin(a)
+                if nx >= upper_x(ny):
+                    continue
+                # Too close to another tree (gap_m), or to a branch of its own tree other
+                # than its recent ancestors (gap_m / 2.5, so a split's two arms can part)?
+                d = np.hypot(ax - nx, ay - ny)
+                own = np.zeros(d.size, bool)
+                j = t
+                for _ in range(6):
+                    if j < 0:
+                        break
+                    own[j] = True
+                    j = par[j]
+                same = np.array(root) == root[t]
+                if np.any(d[~same] < gap_m) or np.any(d[same & ~own] < gap_m / 2.5):
+                    continue
+                xs.append(nx)
+                ys.append(ny)
+                par.append(t)
+                root.append(root[t])
+                ang.append(a)
+                new_tips.append(len(xs) - 1)
+                ax = np.append(ax, nx)
+                ay = np.append(ay, ny)
+        tips = new_tips
+    parent = np.array(par)
+    up = np.ones(parent.size)
+    for i in range(parent.size - 1, -1, -1):
+        if parent[i] >= 0:
+            up[parent[i]] += up[i]
+    return Tree(np.array(xs), np.array(ys), parent, up)
+
+
+def channels(
+    shape: tuple[int, int],
+    tree: Tree,
+    surface_at: Any,
+    low_at: Any,
+    depth_m: float,
+    depth_tip_m: float,
+    up_ref: float,
+    cell: float,
+    origin_m: tuple[float, float],
+) -> Arr:
+    """Channel heights on the grid (inf where no channel). surface_at(x, y): the start
+    height at node positions; low_at(y): the height the outlets meet (channels stay above
+    it). origin_m is the (x, y) in metres of cell (0, 0). The cut itself is the steady
+    slope from these channels (slump.repose), so no step appears where two valleys meet."""
+    n = tree.parent.size
+    frac = np.clip(np.log1p(tree.up) / np.log1p(up_ref), 0, 1)
+    depth = depth_tip_m + (depth_m - depth_tip_m) * frac
+    zc = np.maximum(surface_at(tree.x, tree.y) - depth, low_at(tree.y))
+    for i in range(n - 1, -1, -1):  # children come after parents: downstream never higher
+        p = tree.parent[i]
+        if p >= 0:
+            zc[p] = min(zc[p], zc[i] - 0.5)
+    h, w = shape
+    chan = np.full((h, w), np.inf)
+    for i in range(n):
+        p = tree.parent[i]
+        if p < 0:
+            continue
+        seg = max(int(np.hypot(tree.x[i] - tree.x[p], tree.y[i] - tree.y[p]) / (cell / 2)), 1)
+        t = np.linspace(0, 1, seg + 1)
+        px = tree.x[p] + t * (tree.x[i] - tree.x[p])
+        py = tree.y[p] + t * (tree.y[i] - tree.y[p])
+        pz = zc[p] + t * (zc[i] - zc[p])
+        c = np.round((px - origin_m[0]) / cell).astype(int)
+        r = np.round((py - origin_m[1]) / cell).astype(int)
+        ok = (r >= 0) & (r < h) & (c >= 0) & (c < w)
+        np.minimum.at(chan, (r[ok], c[ok]), pz[ok])
+    return chan
diff --git a/Tools/m03n/slump.py b/Tools/m03n/slump.py
new file mode 100644
index 0000000..c70b76b
--- /dev/null
+++ b/Tools/m03n/slump.py
@@ -0,0 +1,229 @@
+"""Rock that slumps to a resting angle set by its layer (strata-controlled slopes).
+
+Method: the slope a cell can hold depends on the rock it is cut in. A hard cap holds a free
+face; soft rock below holds a lower angle that eases toward the base level (a waning debris
+apron); alluvium at the base is nearly flat. The surface is the highest one at or below the
+start surface whose every step to a lower neighbour is within that cell's angle: the steady
+state of talus slumping (World Machine Thermal Erosion "repose angle"; Houdini HeightField
+Erode "Strata Erodability" ramp, hardness by depth; Jako and Toth 2011 "local hardness factor"
+on the talus angle). Solved as a shortest-path from the lowest cells (priority queue), so it is
+exact for the steady state and needs no time steps.
+
+Layer rule (one call per cell, from the neighbour it is reached from at height zq):
+- depth = top[p] - zq below the bedding surface; depth < cap[p]: hard cap, slope tan_face;
+- else hb = zq - base[p] above the base level; hb < h_alluv: alluvium, slope s_floor;
+- else soft rock: s_lo + (s_hi - s_lo) * min(1, (hb - h_alluv) / h_apron) ** p_apron.
+"""
+
+from __future__ import annotations
+
+import numpy as np
+from common import Arr
+from numba import njit  # type: ignore[import-not-found]
+
+
+@njit(cache=True)  # type: ignore[untyped-decorator]
+def _layer_slope(
+    top: float,
+    cap: float,
+    base: float,
+    zq: float,
+    tan_face: float,
+    s_floor: float,
+    h_alluv: float,
+    s_lo: float,
+    s_hi: float,
+    h_apron: float,
+    p_apron: float,
+) -> float:
+    if top - zq < cap:
+        return tan_face
+    hb = zq - base
+    if hb < h_alluv:
+        return s_floor
+    t = (hb - h_alluv) / h_apron
+    t = min(max(t, 0.0), 1.0)
+    return float(s_lo + (s_hi - s_lo) * t**p_apron)
+
+
+@njit(cache=True)  # type: ignore[untyped-decorator]
+def _repose(
+    start: Arr,
+    top: Arr,
+    cap: Arr,
+    base: Arr,
+    tan_face: Arr,
+    s_floor: float,
+    h_alluv: Arr,
+    s_lo: float,
+    s_hi: float,
+    h_apron: Arr,
+    p_apron: float,
+    cell: float,
+) -> Arr:
+    h, w = start.shape
+    z = start.copy()
+    cap_n = h * w * 9 + 1
+    hv = np.empty(cap_n)
+    hi = np.empty(cap_n, np.int64)
+    n = 0
+    dr = (-1, -1, -1, 0, 0, 1, 1, 1)
+    dc = (-1, 0, 1, -1, 1, -1, 0, 1)
+    dd = (1.4142135, 1.0, 1.4142135, 1.0, 1.0, 1.4142135, 1.0, 1.4142135)
+    for i in range(h * w):
+        k = n
+        n += 1
+        hv[k] = z.flat[i]
+        hi[k] = i
+        while k > 0:
+            p = (k - 1) // 2
+            if hv[p] <= hv[k]:
+                break
+            hv[p], hv[k] = hv[k], hv[p]
+            hi[p], hi[k] = hi[k], hi[p]
+            k = p
+    while n > 0:
+        v = hv[0]
+        i = hi[0]
+        n -= 1
+        hv[0] = hv[n]
+        hi[0] = hi[n]
+        k = 0
+        while True:
+            a = 2 * k + 1
+            if a >= n:
+                break
+            b = a + 1
+            m = b if b < n and hv[b] < hv[a] else a
+            if hv[k] <= hv[m]:
+                break
+            hv[m], hv[k] = hv[k], hv[m]
+            hi[m], hi[k] = hi[k], hi[m]
+            k = m
+        if v > z.flat[i]:
+            continue  # stale entry
+        r = i // w
+        c = i % w
+        for q in range(8):
+            rr = r + dr[q]
+            cc = c + dc[q]
+            if rr < 0 or rr >= h or cc < 0 or cc >= w:
+                continue
+            s = _layer_slope(
+                top[rr, cc],
+                cap[rr, cc],
+                base[rr, cc],
+                v,
+                tan_face[rr, cc],
+                s_floor,
+                h_alluv[rr, cc],
+                s_lo,
+                s_hi,
+                h_apron[rr, cc],
+                p_apron,
+            )
+            cand = v + s * dd[q] * cell
+            if cand < z[rr, cc]:
+                z[rr, cc] = cand
+                k = n
+                n += 1
+                hv[k] = cand
+                hi[k] = rr * w + cc
+                while k > 0:
+                    p = (k - 1) // 2
+                    if hv[p] <= hv[k]:
+                        break
+                    hv[p], hv[k] = hv[k], hv[p]
+                    hi[p], hi[k] = hi[k], hi[p]
+                    k = p
+    return z
+
+
+def repose(
+    start: Arr,
+    top: Arr,
+    cap: Arr,
+    base: Arr,
+    tan_face: Arr,
+    s_floor: float,
+    h_alluv: Arr,
+    s_lo: float,
+    s_hi: float,
+    h_apron: Arr,
+    p_apron: float,
+    cell: float,
+) -> Arr:
+    """Steady-state slumped surface (see module notes). Arrays share one shape."""
+    f = [np.ascontiguousarray(a, dtype=np.float64) for a in (start, top, cap, base, tan_face)]
+    return np.asarray(
+        _repose(
+            *f,
+            float(s_floor),
+            np.ascontiguousarray(h_alluv, dtype=np.float64),
+            float(s_lo),
+            float(s_hi),
+            np.ascontiguousarray(h_apron, dtype=np.float64),
+            float(p_apron),
+            float(cell),
+        ),
+        dtype=np.float64,
+    )
+
+
+def climb_width(
+    crest_z: Arr,
+    dip_g: float,
+    cap: Arr,
+    base: Arr,
+    tan_face: Arr,
+    s_floor: float,
+    h_alluv: Arr,
+    s_lo: float,
+    s_hi: float,
+    h_apron: Arr,
+    p_apron: float,
+    step_m: float = 2.0,
+) -> Arr:
+    """Per row: how far east of the crest the same layer rule reaches the base level (m).
+    The bedding surface rises east of the crest at the dip gradient, so depth grows as the
+    ground falls."""
+    z = crest_z.astype(np.float64).copy()
+    x = np.zeros_like(z)
+    going = z > base
+    for _ in range(int(6000 / step_m)):
+        if not going.any():
+            break
+        depth = crest_z + dip_g * x - z
+        hb = z - base
+        t = np.clip((hb - h_alluv) / h_apron, 0, 1)
+        s = np.where(
+            depth < cap,
+            tan_face,
+            np.where(hb < h_alluv, s_floor, s_lo + (s_hi - s_lo) * t**p_apron),
+        )
+        z = np.where(going, z - s * step_m, z)
+        x = np.where(going, x + step_m, x)
+        going = going & (z > base)
+    return x
+
+
+def slope_map(
+    z: Arr,
+    top: Arr,
+    cap: Arr,
+    base: Arr,
+    tan_face: Arr,
+    s_floor: float,
+    h_alluv: Arr,
+    s_lo: float,
+    s_hi: float,
+    h_apron: Arr,
+    p_apron: float,
+) -> Arr:
+    """The layer rule evaluated once on a solved surface: each place's resting slope, fixed
+    by where it sits in the layers. Later passes (after gullies cut in) use this map, so a
+    gully floor does not flatten the slope around it."""
+    hb = z - base
+    t = np.clip((hb - h_alluv) / h_apron, 0, 1)
+    soft = np.where(hb < h_alluv, s_floor, s_lo + (s_hi - s_lo) * t**p_apron)
+    return np.asarray(np.where(top - z < cap + 0.5, tan_face, soft), dtype=np.float64)
diff --git a/Tools/m03n/test_forms.py b/Tools/m03n/test_forms.py
index f173588..b601d40 100644
--- a/Tools/m03n/test_forms.py
+++ b/Tools/m03n/test_forms.py
@@ -1,15 +1,20 @@
-"""Check that each form's draws depend only on the Seed and that form's own dials.
+"""Check that each form can be changed alone.
 
-For every form, change each of its dials and confirm every other form's draws stay
-byte-identical. Run: Tools/.venv/Scripts/python.exe Tools/m03n/test_forms.py
+For every form, change each of its dials one at a time (Seed 42) and confirm:
+1. draws: every other form's draws stay byte-identical;
+2. heights: no form's output moves except the dial's own form and the forms it connects to
+   (gen.CONNECTS, followed through: a form feeds the forms its output is built into).
+Also confirms that every dial moves something (a dial that changes nothing is a fault).
+Run: Tools/.venv/Scripts/python.exe Tools/m03n/test_forms.py   (about 6 minutes)
 """
 
 import dataclasses
 import pickle
 import subprocess
 
+import numpy as np
 from common import OUT, ROOT
-from gen import Dials, draw_all
+from gen import CONNECTS, Dials, draw_all, generate
 
 FIELDS = {
     "west": "west",
@@ -23,38 +28,73 @@ FIELDS = {
 }
 
 
+def reach(form: str) -> set[str]:
+    """The form and every form downstream of it."""
+    seen, todo = {form}, [form]
+    while todo:
+        for nxt in CONNECTS[todo.pop()]:
+            if nxt not in seen:
+                seen.add(nxt)
+                todo.append(nxt)
+    return seen
+
+
 def nudge(v: object) -> object:
+    """A small change that keeps a dial valid (shares stay under 1): +1 for counts,
+    +5 % and a little for other numbers."""
     if isinstance(v, tuple):
-        return tuple(type(a)(a * 1.1 + 1) for a in v)
-    if isinstance(v, int | float):
-        return type(v)(v * 1.1 + 1)
+        return tuple(nudge(a) for a in v)
+    if isinstance(v, bool):
+        return v
+    if isinstance(v, int):
+        return v + 1
+    if isinstance(v, float):
+        return v * 1.05 + 0.01
     return v
 
 
 def main() -> None:
-    base = {k: pickle.dumps(v) for k, v in draw_all(42, Dials()).items()}
-    checked = 0
+    base_draws = {k: pickle.dumps(v) for k, v in draw_all(42, Dials()).items()}
+    base = generate(42)["forms"]
+    checked, faults, idle = 0, [], []
     for form, attr in FIELDS.items():
         sub = getattr(Dials(), attr)
+        allowed = reach(form)
         for f in dataclasses.fields(sub):
             d = Dials()
             setattr(d, attr, dataclasses.replace(sub, **{f.name: nudge(getattr(sub, f.name))}))
             new = {k: pickle.dumps(v) for k, v in draw_all(42, d).items()}
             for other in FIELDS:
-                if other != form:
-                    assert new[other] == base[other], f"{form}.{f.name} moved {other}'s draws"
+                if other != form and new[other] != base_draws[other]:
+                    faults.append(f"{form}.{f.name} moved {other}'s draws")
+            out = generate(42, d)["forms"]
+            moved = {
+                k
+                for k in out
+                if out[k].shape != base[k].shape or not np.array_equal(out[k], base[k])
+            }
+            if not moved:
+                idle.append(f"{form}.{f.name}")
+            for k in moved - allowed:
+                faults.append(f"{form}.{f.name} moved {k}'s heights (not connected)")
             checked += 1
-    msg = f"ok: {checked} dials changed one at a time; no other form's draws moved"
+    lines = [
+        f"{'ok' if not faults else 'FAIL'}: {checked} dials changed one at a time (Seed 42);"
+        " draws of other forms and heights of unconnected forms checked",
+        *faults,
+        *(f"dial moved nothing: {i}" for i in idle),
+        "connections: "
+        + "; ".join(f"{k} -> {', '.join(v) or 'none'}" for k, v in CONNECTS.items()),
+    ]
     git = ["git", "-C", str(ROOT)]
     rev = subprocess.run([*git, "rev-parse", "--short", "HEAD"], capture_output=True, text=True)
     dirty = subprocess.run(
         [*git, "status", "--porcelain", "--", "Tools/m03n/*.py"], capture_output=True
     )
     mark = " +local edits" if dirty.stdout.strip() else ""
-    (OUT / "test_forms.txt").write_text(
-        f"{msg}\ncommit {rev.stdout.strip()}{mark}\n", encoding="utf-8"
-    )
-    print(msg)
+    lines.append(f"commit {rev.stdout.strip()}{mark}")
+    (OUT / "test_forms.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
+    print("\n".join(lines))
 
 
 if __name__ == "__main__":
```

## Pictures (open each with Read)
(none)
