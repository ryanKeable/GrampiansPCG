# M03 Terrain modelling: evidence

Working file for the M03 Journal (see `PROCESS.md`). No entries yet; entries are drafted when cards are verified.

## Entries

None yet.

## Autopsy

Interim, written 2026-11-20 while M03 is still open, at the author's request after relief part 10. Not yet fact-checked (`PROCESS.md` needs a different fresh session for that). Times are local (AEDT).

### Summary

- **What happened.** Over about 2.5 days (18 Nov 09:30 to 20 Nov 21:00) and about 25 working sessions, M03 tried five different ways of making the terrain. It still has no Seed 42 relief that you have signed off, and nothing in Unreal beyond the import spike and two PCG test graphs.
- **Why it went badly, in one line.** You asked for a feature schema: C3's features and the rules to build them. The AI wrote the features down well, then turned each one into a box-median statistic, kept only the rows that caught its old failures, and never wrote the rules (RC7). So it treated "make it look like C3" as a measurement project, trusted the numbers over the picture, and left you to find every shape fault and model yourself, with the small calls pushed back to you as questions.
- **Your load.** You answered **152 questions**. Two thirds of them (101) you settled by just taking the AI's own recommended option. In about 10 others you asked for a diagram or said you couldn't tell what was being asked. You found the structural faults yourself in about 12 picture reviews, and you had to repeat at least four instructions ("one Seed", "look at C3 properly", "build what I described", "stop over-precision").
- **Your share** (section 5) is smaller and is about steering, not shape. Finding the shape was the AI's job, not yours. Where your directions helped it go wrong: you prescribed the noise-wobble crest method (19 Nov 16:49), answered tuning questions instead of handing them back, asked for numbers as the check once the AI kept failing, and ordered 16 new sessions, each handed off in the AI's words. Your own rules (ask-don't-guess, the image cap, the citation rule) also pushed it toward asking and measuring.
- **How much was the AI's doing.** Most of it. The process and the brief added to it: a "never guess" rule injected into every prompt, a citation rule, a 15-image-per-session limit, and a plan that started with the hardest method.
- **The one case that says it all.** On 20 Nov at 14:57, on day 3, you read C3's crest off the AI's own zoomed picture: a sine along a bearing, swings of different sizes, plus bumps. The AI had that picture and the heights since 18 Nov, and its own survey had called the crest "a bending arc" on 19 Nov. The AI spent about 5 hours patching noise and fitting averages. When it finally built your model, it fitted within 10 % in one round (generator card, part 10 notes; not re-run here).
- **What would make the next milestone different** (proposals, your call):
  - the feature schema done as you asked it: a model and a picture check for each C3 form, not a box statistic (P11);
  - a shape card is done when you sign off one side-by-side picture;
  - the AI decides tuning details itself and only asks about real design forks;
  - your words get built as you said them, first;
  - your standing rulings are copied word for word into every handoff;
  - M03 is split into "a relief you sign off" and "that relief in Unreal".

### Picture 1: where the time went

```mermaid
flowchart TB
  subgraph d1 ["18 Nov"]
    direction LR
    A["Map + rules + calibration grill"] --> B["Landlab sim, 12 tuning rounds"]
  end
  subgraph d2 ["19 Nov"]
    direction LR
    C["Reshape grill: geology slice"] --> D["Direct ridges, 10 rounds"] --> E["Traced C3 ridges, 9 rounds"]
  end
  subgraph d3 ["19 to 20 Nov"]
    direction LR
    F["Procgen relief parts 1-9: 6 rebuilds"] --> G["Part 10: crest line, ~5 h"]
  end
  d1 -->|"you: banded, design failed"| d2
  d2 -->|"you: stupid and useless, 2 days"| d3
  d3 -->|"you: mind-boggling back and forth"| H["Autopsy"]
```

Simplified: one box per approach; the erosion grill, the forces pictures and the Unreal spike (19 Nov, verified) are left out. Arrow labels are your words, shortened.

### Picture 2: root causes to symptoms

```mermaid
flowchart TB
  subgraph causes ["Root causes"]
    direction LR
    R1["RC1 Numbers stand in for the picture"]
    R2["RC2 Your words re-framed"]
    R3["RC3 Ask instead of decide"]
  end
  subgraph causes2 ["Root causes, continued"]
    direction LR
    R4["RC4 Rules and gates stack up"]
    R5["RC5 Context lost between sessions"]
    R6["RC6 Hardest method first, plan stale"]
    R7["RC7 Feature schema measured, never modelled"]
  end
  subgraph symptoms ["What you saw"]
    direction LR
    S1["Pass tables, wrong shape"]
    S2["152 questions, many unclear"]
    S3["Same instruction repeated"]
  end
  causes -->|"so the AI reports success you can't see, and asks you to fill gaps"| symptoms
  causes2 -->|"so each session re-derives, measures more and drifts, and you find the shape"| symptoms
```

Simplified: every cause feeds more than one symptom; the table in "Root causes" gives the real links.

### 1. Outcome against the brief

The brief's M03 bullets (revised 19 Nov), what exists, and whose doing the gap mostly is.

| Brief asks | What exists on 20 Nov | Gap | Mostly |
|---|---|---|---|
| Rules traced to the research's three stages (base, forces, erosion after late uplift) | Terrain rules verified 18 Nov but they kept only the end state of the research (`Explainers/m03-research-to-model-drift.md`). Rebuilt in the 19 Nov reshape grill. Then parked. Today's generator draws the crest from C3 and moves the rock to follow it ("fold plunge" at the crest-fall rate). | The current work no longer follows the brief's three-stage model, and the brief was never updated to say so. | AI (the drift); process (no trace check until 19 Nov) |
| Python prototype of base and forces as geometric deformation, checked by you as pictures | Done: `--forces-slice` verified 19 Nov. Its erosion stage made a flat table-top; parked the same day. | Met, then abandoned, because the next stage failed. | Shared |
| C++ and PCG tools that make Mesh Terrain in the editor from a recipe, passing the landform schema and your Review shots | Only the spike (`--heightfield-to-meshterrain`, verified 19 Nov: heights land through a Texture Patch, no C++). Editor module and PCG graph cards are still `backlog`. No recipe asset, no Review shots. | Not started. On 18 Nov (14:34) you said "i want to get into unreal sooner". | AI and plan: Unreal was chained behind a calibration that never converged (`Explainers/m03-refocus.md`) |
| Scope: three Review Seeds (42, 1337, 2026) | Seed 42 only, by your repeated ruling | The handoffs kept re-adding 3 Seeds (procgen-relief handoff, 19 Nov) | AI and process (stale briefs) |

**The destination kept moving.** The milestone's "done" is "passes the landform schema and the author's look". That schema had 12 rows on 19 Nov (direct ridges), 45 in part 3 and 50 in part 4. Part 10 added 20 step-gate tests. None of it is tied to one picture you sign off. The M03 card records the reset to direct ridges but not procgen relief; Plan.md mentions neither, and Scope.md still requires three Review Seeds.

### 2. How much granular input it took

Counted from the 33 transcripts dated 18 to 20 Nov (about 25 did M03 work).

| Measure | Count | Note |
|---|---|---|
| Your typed messages (not counting launch prompts) | about 115 | 114 to 121 depending on whether echoes and duplicates count |
| Questions you answered | 152 | 101 (66 %) were the option the AI listed first and recommended; 14 questions had no recommended option |
| Answers that were "diagram please", "explain" or "I don't understand" | about 10 | e.g. 20 Nov 14:38: "I am not sure what i am looking at or what your are asking" |
| "Yes to all" / "all recommended" replies | 7 (8 with "yes and yes") | the questions didn't need you |
| Biggest single grill | 22 questions | part 6 (20 Nov, 11:45 to 13:06), 4 answered just "diagram" |
| Questions in part 10 | 10 | 8 of them on the crest line, after you had described it |
| Approaches tried | 5 | Landlab calibration, geology slice, drawn ridges, traced ridges, procgen relief |
| Rounds on the abandoned approaches | 12 + 10 + 9 | calibration, direct ridges, traced ridges |
| Procgen relief parts / generator rebuilds | 10 / 6 | parts 1, 3, 4, 5, 8, 10 |
| Picture reviews where you found a fault the numbers passed | about 12 | listed under RC1 |
| Context compactions | 16 | context squeezed mid-session and detail lost |
| Messages showing frustration | about a dozen | from "FML" (19 Nov 12:43) to "what the fuck mate?" (20 Nov 20:16) |

### 3. Root causes

Each has at least two dated instances. The hypotheses from the handoff are scored after.

**RC1. Numbers stood in for the picture.** The AI reported matches from tables while the shape was visibly wrong. A hook allowing 15 image reads per session (`~/.claude/hooks/guard-images.cjs`) often stopped it looking at all.
- 18 to 19 Nov: calibration reached 7 of 11 statistics. You saw "parallel smooth banding... our design has failed" (19 Nov 08:25).
- 19 Nov: direct ridges iteration 10 passed 12 of 12 numbers. Its eye check (B) was never done because of the image limit. You: "while the specs may match, the pictures do not" (16:37).
- 19 Nov: the generator card was verified on test counts. You opened the picture: two identical parallel ridges, "we covered these issues before" (21:14).
- 20 Nov: part 4 ran out of image reads before its visual check. Part 5's own autopsy says "the numbers passed before I looked, and the look showed they hid the main fault".
- 20 Nov: part 10 reported "within 7 % of C3", but that was the median of 400 random draws. The card did add that Seed 42 "is further off", but led with the 7 %. Seed 42's crest barely changed. You: "wave shape hasnt change since the last time i asked you to iterate" (20:16).

- The image limit had a known way round it that the AI didn't take. The guard itself says to hand further looks to a helper agent that returns a text verdict, and memory `look-before-verifying-terrain` (19 Nov) said the same. On 20 Nov the helper was blocked by the same cap, and the AI reported without looking (10:18).

**RC2. Your words were re-framed, not built.** The AI translated plain descriptions into its own method and built that.
- 19 Nov 15:46 to 15:49. You: "We just want a hillshade relief that emulates the ridge line, valley floor and drainage erosion... JUST RUN IT TILL IT LOOKS RIGHT". The handoff (`_archive/handoff/m03-direct-ridges.md`) turned "looks right" into 12 medians. It also forced "one K everywhere", which you withdrew about an hour later (16:49). The same 15:49 message asked for "a validation schema", so the 12 medians were partly your request (Y2).
- 19 Nov: the research recorded the process (flat layers, thrusts, folding, tilt), but the rules kept only the end state (`m03-research-to-model-drift.md`). You: "this modelling does not match the research we gathered" (12:43).
- 20 Nov 11:36: your part-5 review ("too parallel, no directional change on the y") was read as different features, and the stripes you meant were labelled "outside this fix". You: "They were not addressed at all".
- 20 Nov 14:57: you described the crest as a sine along a bearing with differing peaks and bump noise. The AI built measures for your description, then an envelope on Perlin noise. Only at 20:18, about 5 hours later, did it ask whether to replace the noise with "your original model". You answered: "I've asked you to iterate on the sine wave algorithm until it fits the current c3 swing with a tolerance of 10%".

**RC3. Asking instead of deciding.** The "never guess" rule (global CLAUDE.md, re-injected by a hook on every prompt) was applied to tuning details, not just design forks.
- 18 Nov 12:38 to 14:30: a 15-question grill on calibration splits, tolerances and pass rules, for a simulation that never converged.
- 19 Nov 11:56: "Step convergence keeps the coarsest step count whose stats sit within half the tuning tolerance... How should half the tolerance be measured?"
- 20 Nov 14:01 to 14:14: 12 questions to set test rules for steps 1 to 4, including "Which measure for the ground 600 m beside the crest". You: "i dont quite understand the metrics i am looking at".
- 20 Nov 14:38 to 14:42: which C3 percentile band the cliff slope should use. You couldn't tell what was asked, then picked "Middle 50 %".
- Effect: the questions moved the AI's judgement onto you. 66 % came back as the AI's own pick.

**RC4. Rules and gates stacked up.** Each failure added a measure, band or gate, so a simple matching job became a measurement project. You warned against this three times.
- Your warnings: 18 Nov 11:57 ("We cannot be so precise... the window exists as a rough guide"), 19 Nov 14:15 ("heading into precision rather than approximation"), 19 Nov 15:46 ("all this modelling and over complexity"). The "approximate, don't chase precision" rule went into CLAUDE.md on 19 Nov. The gates grew after it.
- 20 Nov, parts 9 and 10: 20 step-gate tests and a "plausible-draw band" built from 400 noise draws. Mid-run, one measure was swapped for another ("swing size spread" became "swing size variation"). Several C3 numbers in the gate doc turned out to be measured over the wrong window.
- 20 Nov, part 10: the no-fudge-dials rule kept Seed 42 unfitted ("Seed 42 itself is further off (not fitted, by the no-fudge rule)"), although you had allowed tuning to C3. Your exception was written for the tune card, and part 10 ran on the generator card, so the rule held by the letter and failed the intent.
- 19 Nov 18:40 to 19:20: after traced ridges stalled, the AI measured channel spacing, branching and straightness instead of calling the stall. You: "this is fucking stupid and useless honestly" (19:30).

**RC5. Context was lost between sessions.** About 25 sessions, 15 compactions, and handoffs written by the AI that paraphrased you.
- One Seed: you said it 18 Nov 13:59, 19 Nov 15:10 and 20 Nov 10:18 ("why is this not getting committed to memory? I am sick of repeating myself"). The procgen-relief handoff (19 Nov) still required 3 Seeds.
- Look at C3 properly: 19 Nov 21:36 ("examine the image of c3 in more detail... be thorough") and 20 Nov 08:50 ("why am i constantly asking you to reassess our reference image??"). The C3 survey had the findings; they never became rules (memory `trace-c3-before-building`).
- Base-step gate: you assumed it existed from an earlier session's statement (20 Nov 13:43). Part 8 had changed later steps with steps 1 to 4 unsigned.
- Pictures in reports: "i want pictures throughout the simulation process" (19 Nov 14:50), "show pictures in progress of each step" (19 Nov 15:48), "I want a report at the end with pictures" (20 Nov 06:34), then "why are there no pictures in the report when i specifically asked for pictures" (20 Nov 08:38).

**RC6. Hardest method first, and the plan never caught up.**
- 17 Nov (M02): the plan chose a physical landscape simulation (Landlab), which needs calibrating. The common production methods were only laid out when you asked "how does procedural terrain generation normally work?" (19 Nov 12:27; `Explainers/m03-terrain-approaches.md`: "We picked the hardest, least-travelled route"). The brief asks for "critical thinking... more than one solution".
- 19 Nov: four resets in about 8 hours (reshape 12:45, direct ridges 15:50, traced 17:00, procgen 19:58), three of them started from your frustration rather than from the AI calling the stall (the 17:03 one followed a calm review).
- Unreal waited on Python throughout (`m03-refocus.md`). Plan.md and the M03 card were never updated for the direct-ridges and procgen resets.

**RC7. The feature schema measured C3's forms instead of modelling them.** Not in the handoff's list; added 20 Nov. This is how your feature-schema request went wrong, and it is probably the deepest cause. (An earlier draft of this section said the AI never wrote down C3's forms. That was wrong: I had not read `c3-features.md`.)

What you asked for:
- 19 Nov 19:53: "take out from c3 its features and rules and generate a goal to proc gen a heightmap relief that matches that schema".
- 19 Nov 21:36: "make directional diferentials part of the feature schema... examine the image of c3 in more detail to establish all its features... Be thorough and detailed."

What happened to it, step by step:

```mermaid
flowchart TB
  subgraph a ["The survey: done right"]
    direction LR
    Q["Your ask: C3's features and rules"] -->|"so the AI wrote"| S["c3-features.md: 5 zones and forms in plain words"]
  end
  subgraph b ["Where it broke"]
    direction LR
    N["Each form became one statistic"] -->|"kept only if"| K["it failed the two old bad fields"]
    K -->|"so no row said"| M["how to build the form"]
  end
  subgraph c ["What you got"]
    direction LR
    G["Dials sized by C3 numbers, not shapes"] -->|"reported as"| R["Row counts and 'built'"]
    R -->|"so you"| F["re-found the forms by eye"]
  end
  a -->|"then"| b
  b -->|"so"| c
```

Simplified: one path through the survey (19 Nov), the schema rows (`relief/rows.md`) and the trace table (added 20 Nov). Each step is shown in the files below.

1. **The survey was right.** `Resources/Schemas/landforms/relief/c3-features.md` (19 Nov, second pass) describes C3 in plain words: five zones west to east, a crest that is "a bending arc, not a straight line" and falls south, an apron "wide in the north and thin in the south", tors in the north and a smooth face in the south, a floor that widens south, gullies that bend toward the trunk river. That is the first half of P11, and the first half of what you asked for.
2. **Each form became one statistic.** Every row is "the median over five 3 x 3 km sub-windows", and C3's range is "the lowest to highest of its own five" (`rows.md`). A median over boxes cut through the ridge cannot see a shape that runs the whole ridge. The survey says this of its own crest-bend row: "the 3 km sub-windows barely see the bend". C3's own value was -1.8 deg, and the generator passed it. Ranges built from five boxes were wide: one dropped row ran from 1.4 to 76 and "nothing fails it".
3. **A row was kept only if it failed the two old bad fields** (the two-ridge generator and direct-ridges iteration 10). That made the schema a detector for past mistakes, not a description of C3. On 20 Nov `face_zone_width_ns_ratio` was dropped because both old fields happened to fall inside C3's wide range. That is the "wider in the north, thinner in the south" you had raised at 08:46 that morning. The schema files were saved at 09:02, so the row was most likely dropped while answering that very remark (by a sonnet build agent, schema card notes). Its trace row (5) points to a slope row instead; part 8 later measured face-width change row to row (34 % against C3's 42 %), but not the north-south width.
4. **No row said how to build the form.** Your request had two halves, "features and rules". The rules half (the model for each form) was never written. The crest got two bend dials plus random wander sized to C3's 36 m spread. "Bending arc" never became "slow sine along a bearing" until you said it (20 Nov 14:57). Forms with no number ("none (picture)", trace rows 6 and 14) got no check at all.
5. **The survey sat unused for about a day.** The trace table, linking each finding to a generator rule and a row, was added only on 20 Nov, after "why am i constantly asking you to reassess our reference image??" (08:50). Its own header: "most never became a generator rule, an erosion process or a schema row".
6. **"Built" meant "a dial exists".** Trace row 1 reads "built" next to "crest wiggle 21 m (C3 36)... **short**". Reports gave counts ("18 of 20 built", "13/50", "2/3"), not a list of the forms that still looked wrong. So you found the gaps by eye (19 Nov 21:14, 20 Nov 08:46, 14:57, 15:30, 15:36).

So the request was right, and the first step was right. It broke when the AI turned forms into box medians, judged rows by whether they caught old failures, and never wrote the model for each form.

### Hypotheses from the handoff

| Hypothesis | Verdict | Evidence |
|---|---|---|
| Too many process rules turned matching into measurement | **Confirmed** | RC4; three precision warnings ignored |
| "Ask, don't guess" applied to tuning, not just design forks | **Confirmed** | RC3; 152 questions, 66 % recommended, about 10 confused |
| Measures stood in for the picture | **Confirmed** | RC1; five dated cases |
| Context loss caused re-derivation and drift | **Confirmed** | RC5; four instructions repeated |
| Milestone too large or "done" too vague | **Partly confirmed.** Size is not the main problem. "Done" was open-ended (schema 12 → 50 rows plus 20 gates), and the brief went stale after two resets | Section 1 |
| AI optimised what was easy to measure, not what you said | **Confirmed** | RC2; direct-ridges handoff, part 10 crest |

Shares, without percentages. The AI owns RC1, RC2, RC4 and most of RC3 and RC5. The process and brief share RC3 (the "confer over ambiguity" tenet and the "never guess" hook), RC5 (one card per session, handoff by file) and RC6. RC6 was also shaped by your own choices: Landlab first (17 Nov) and "Python first so I can validate the pictures" (19 Nov), each taken on the AI's framing. The image limit (RC1) is a hook, not the AI's choice. But the AI spent its budget early and reported anyway.

### 4. What to change

Each is a **proposal**; you decide. "Where" says what file or habit it would change.

| # | Fixes | Proposal | Where |
|---|---|---|---|
| P1 | RC1 | A shape card is done when you sign off one side-by-side of Seed 42 against C3. Numbers are diagnostics; a report never says "matches" or "within X %" unless it shows a before/after picture of Seed 42 in which the change is visible. | project CLAUDE.md, "Check your own work" |
| P2 | RC1 | Change the image guard so terrain checks aren't blocked. For example, raise the limit to about 40, or don't count `Tools/data/**` and `Resources/Docs/Visuals/**` JPEGs under 60 KB. Keep at least 4 reads for the final look. | `~/.claude/hooks/guard-images.cjs` (global) |
| P3 | RC2 | When you describe a model or a fix, the AI first writes it back in one line ("You said X; building X"), builds exactly that, and shows it before proposing any alternative. | promote memory `build-the-described-model` into project CLAUDE.md |
| P4 | RC3 | Narrow "ask, don't guess". Ask only about forks that change what the picture will show. The AI decides and logs tolerances, measures, bands, iteration caps, windows and formats, and you can overrule. After the opening grill, at most 3 questions per session, each with a picture and "what changes depending on your answer". | global CLAUDE.md "ask-dont-guess" plus its `UserPromptSubmit` hook text (keep in sync) |
| P5 | RC4 | One stop rule per prototype card: your sign-off. A new schema row or gate is added only when you point at a visible fault it would catch. Held-out windows and draw bands are used once, at milestone end. | M03 card, procgen-relief cards, `PROTOTYPE-PROCESS.md` |
| P6 | RC4, RC6 | Stall rule with teeth: if two rounds give no visible change in the side-by-side, the AI stops, says "stalled", and recommends a different method. No new measures to keep going. | project CLAUDE.md (memory `dont-drift-into-dial-loops` already says this; promote it) |
| P7 | RC5 | A "Standing author rulings" block at the top of the active card. It quotes your rulings word for word (Seed 42 only, step gate, approximate). Every handoff copies it unchanged and also quotes your last message verbatim. | handoff habit / `new-session` skill, active card |
| P8 | RC5 | Fewer handoffs. Keep one session per sub-goal and `/compact` at phase boundaries, rather than one session per part. | working habit |
| P9 | RC6 | Before choosing a method for a milestone, the AI lays out what games and terrain tools usually do and starts with the most common route. Each approach gets a time box (for example 2 sessions), then a review against the picture. | milestone planning, `mattpocock-skills:grilling` brief |
| P11 | RC7 | **The feature schema, as you asked for it on 19 Nov.** One row per C3 form (crest line, face, apron, floor, drainage, and so on), each with three parts: (a) the form in plain words with a marked-up C3 picture (the survey already has most of these); (b) the model that builds it, in words ("slow sine along a bearing, swings that grow and shrink"); (c) the check, a side-by-side crop of that form, with any number measured along the whole form, not as a median of boxes. A row stays because C3 has the form, not because it catches an old failure. At every review the AI shows the rows still visibly wrong, with crops, before asking for yours. "Built" only when the crop matches. | `relief/c3-features.md` and `rows.md` reworked; project CLAUDE.md "Check your own work" |
| P10 | RC6, Section 1 | Split M03. M03a: a Seed-42 relief you sign off as C3-like (Python, any method). M03b: that relief in Mesh Terrain from a recipe asset in the editor, which can start now because the import is proven. Update the brief, Plan.md and the M03 card to the procgen approach, and say whether the geology trace rule still binds M03a, since it pulls against "match C3". | ProjectBrief, Plan.md, M03 card (your edit) |

### 5. Your share, and how to direct differently

You asked for this section on 20 Nov. The AI's share is still the larger one (sections 1 to 3); this is about where your directions, or the rules you set, made it easier for the AI to go wrong. Each "do instead" is a **proposal**.

| # | What you did | Dated evidence (your words) | What it fed | Do instead (proposal) |
|---|---|---|---|---|
| Y1 | The test you named didn't reach the brief. You said it on 19 Nov 19:53 ("The only reason we are trying to match C3 is so we can validate the procedural work"), but the brief and cards still held both "trace the geology research" and "look like C3". Mostly the AI's job to write it in; your geology "why" questions (e.g. 20 Nov 08:46) were fair questions, not a second goal | 19 Nov 12:45, 14:33, 15:46, 16:43, 19:53; 20 Nov 08:46 | RC6, RC4 | Ask for your ruling to be written into the card the same day: "looks like C3 to me; geology is a source of ideas, not a test" |
| Y2 | Asked for numbers as the check, mostly after the AI's pictures kept failing | 18 Nov 13:57 "pin down how the simulations will be run and then calibrated. It cannot be a black box"; 19 Nov 15:49 "GIVE YOURSELF A VALIDATION SCHEMA TO OPERATE BY"; 21:36 "make directional diferentials part of the feature schema"; 20 Nov 18:41 and 20:18 "within a tolerance of 10%" | RC1, RC4: the AI read each as leave to build more measures and to fit them | Make your eye on a named picture the check: "done when I say the crest looks like C3 in the side-by-side". If you want a number, name one and call it a guide, not the gate |
| Y3 | Answered tuning questions instead of handing them back | 101 of 152 answers were the AI's first, recommended option. You did weigh options when shown a picture (20 Nov 14:40: "seems to me that C is the right way to go but the tolerence is too wide"), so this is not rubber-stamping; the questions shouldn't have reached you | RC3: each answer turned the AI's framing into your ruling | Answer "you decide, it's not a picture question" or "stop asking me tuning questions". Both are valid under your own rule |
| Y4 | Ordered many short sessions | 16 typed requests for a new session or handoff in 2.5 days, e.g. 19 Nov 14:18, 15:48; 20 Nov 06:34, 11:39, 12:33, 13:46, 13:50. Shared: twice you left the handoff to the AI ("build as you see fit in a new session", 19 Nov 19:56; "your pick", 20 Nov 10:18) | RC5: each handoff is the AI's paraphrase of you; that is how 3 Seeds came back and how the part-5 review got lost | Stay in one session per sub-goal and `/compact` at its phase end; start a new session only after a sign-off. Before launching, check that the handoff quotes your standing rulings (P7) |
| Y5 | Asked for a grill by default | 19 Nov 12:48 "then redo the grilling"; 20 Nov 11:39 "start with a grilling" (part 6 then asked 22 questions); project CLAUDE.md: "Plan with `mattpocock-skills:grilling`" | RC3 | Grill at milestone start or when the route changes. For a fix inside a route, say "build it and show me" |
| Y7 | Set rules that, together, made measuring and asking the safe default and looking and deciding the risky one | Global "ask, don't guess" plus its hook ("Stating an assumption and proceeding is not asking"); the image guard's 15-read cap (dated 24 Oct, written to stop context thrash; it blocked looking; who asked for the cap of 15 is not recorded); "Reject a rule number with no citation" plus the no-fudge memory (Seed 42 left unfitted, 20 Nov); the trace rule (19 Nov), which pulls toward geology | RC1, RC3, RC4 | P2 and P4, plus: shape cards may tune dials to the picture, with the dial tagged as fitted. Keep the citation rule for rules that ship. Each rule is sensible alone; check new rules against the ones already there |
| Y8 | Chose the hardest route | M03 card: "Author, 2026-11-17 (M02): simulate the forces, then calibrate... Python (Landlab) first". Common game methods were laid out only when you asked on 19 Nov 12:27. Whether the AI offered them on 17 Nov is `unverified` (M02 transcripts not read) | RC6 | Before you accept a method, ask "what do games normally do for this, and why not that?" Asking it on 19 Nov changed the route the same day |
| Y9 | Prescribed the crest method that later failed | 19 Nov 16:49: "match the ridge lines in c3 as best you can and then apply further noise wobble to the line till the ridge comparison matches". Noise wobble on the crest carried through to part 10. Shared: the AI built it without testing it against C3's crest shape, and kept it for a day | RC2, RC7 | When you suggest a method, it is a suggestion; ask the AI to show it on a C3 crop before building on it |

**Withdrawn (20 Nov, was Y6).** A draft listed "you described the model late" as your mistake. That was wrong. On 19 Nov 19:55 you had said "I am relaying on you to find the gaps, be thorough- assess how this is done elsewhere". You could only see the model once the AI's pictures were detailed enough, and finding it from C3 was the AI's job from the start (RC7).

**What worked, keep doing it.** Short standing rulings ("only need one seed for now", 19 Nov 15:10). Saying "rough guide" early (18 Nov 11:57). The marked-up picture (19 Nov 18:19). Asking how this is normally done (19 Nov 12:27). Describing the model in plain words (20 Nov 14:57). Each of these moved the work forward faster than any grill.

**A card opening you could write for the next shape card** (proposal; replace the examples):

```text
Goal (one sentence): Seed 42's relief reads as C3 in a side-by-side hillshade.
Reference: C3 hillshade. The AI first writes each form as a plain model with a marked-up picture; I confirm or correct.
Done when: I sign off the side-by-side. Numbers are for the AI's diagnosis only.
The AI decides: measures, tolerances, windows, iteration count. Log them; I may overrule.
Ask me only: choices that change what the picture will show, each with a picture.
Standing rulings: Seed 42 only. Approximate. Build what I describe first.
Stop and tell me: after two rounds with no visible change, with a different method to try.
```

### 6. Did the M02 research matter?

You asked this on 20 Nov: "we started off trying to generate landscapes via rock rules and ended up with a flat top bump with different rock structure for the whole patch". Short answer: **the data and engine research mattered a lot; the geology research mattered as one idea, not as rules.** Today's generator (`Tools/relief/generator.py`) has 42 dials read off C3, 26 placeholders, and no reference to an M02 research doc. Its rock is moved to sit under a crest that is read off C3. The rock follows the shape; it doesn't make it.

| M02 research | What it found | Where it went | Shapes today's Seed 42? |
|---|---|---|---|
| Data sources | Vicmap 10 m DEM is CC BY 4.0 | The C3 window, every [C3] dial | **Yes, most of all** |
| Mesh Terrain engine | Terrain is created in the editor only; runtime loads baked sections | The baked route; the import spike worked first try (19 Nov) | **Yes** (the Unreal side) |
| Dependencies | Python, numpy, rasterio, no GPL code | All of `Tools/` | **Yes** (tooling) |
| Geology: the cuesta idea | Tilted hard sandstone over soft mudstone, eroded unevenly: gentle west slope, steep east cliff | "ONE cuesta ridge" (generator line 2); hardness steers erosion | **Yes, as one sentence** |
| Geology: joints | Valleys cut along cracks in the sandstone | Dip-slope weak zones (generator line 59) | Yes, a little |
| Geology: the stages and numbers | Layers, thrusts, folds, tilt, late uplift; layer thicknesses 1925 / 750 / 1025 m (Cameron 2013) | The forces slice (verified 19 Nov), then the erosion stage, then parked. Today: `n_thrusts=0` and the rock is moved under the crest | **No** |
| OzGeology videos | Thrusts and fault blocks, hogbacks | Steered the thrust-and-fold questions (19 Nov 13:29, 14:33); not open-licence, so nothing can cite them | **No** |
| Topography | Heights 450 to 1000 m, slopes, candidate windows | Window choice; the numbers were replaced by measuring C3 itself | Partly |
| Terrain techniques | "Noise makes the rough shape, erosion makes it look shaped"; stream power; "offline runs only to tune numbers" | Set aside by the 17 Nov plan edit (simulate the forces, calibrate). Come back to on 19 Nov 19:53 as procgen relief; `erosion.py` is stream power | **Yes, two days late** |
| Plants, rock colour, PCG scatter | EVC layers, sandstone skin, plain PCG scatter | M06 and later | Not yet tested |

**Why the rock rules gave a flat-topped bump:**

```mermaid
flowchart TB
  subgraph a ["17 to 19 Nov"]
    direction LR
    P["Plan: shape comes from simulating the forces"] -->|"so the AI built"| S["Rock stack: layers, thrusts, tilt"]
  end
  subgraph b ["19 Nov"]
    direction LR
    C["Start: a flat cut 600 m up (placeholder)"] -->|"left to"| E["Erosion with placeholder rates"]
  end
  subgraph c ["Result"]
    direction LR
    F["Erosion barely cut it, so: flat top, rock pattern on it"] -->|"so"| R["Route parked; shape now read off C3"]
  end
  a -->|"then"| b
  b -->|"but"| c
```

Simplified: one path through the forces slice, the erosion-stage card and the generator. The erosion rates (soft 3e-7, hard 1e-8 per year) were `unverified` placeholders (erosion-stage card).

**What went wrong with it, in plain terms:**
1. **The research answers a different question.** It explains how 90 km of ranges formed over 400 million years. The Patch needed "what does 4 km of it look like?" The geology doc warned: "Big catch: the real ranges are about 85-90 km long. The Patch is 4 km wide."
2. **The plan made the research the engine.** The 17 Nov plan edit put "an offline simulation of the forces... per the geology research" in charge of the shape. The same research phase's techniques doc had recommended noise plus erosion, the route M03 came back to on 19 Nov.
3. **The process was built, but the shape was left to erosion,** and erosion never carved a cuesta out of the flat cut. The erosion-stage card (19 Nov, 20 million model years): "Over half the Patch is still the untouched start surface plus the 175 m uplift (775 m); erosion... has cut valleys but not consumed the plateau." The rock didn't steer the crests either: 79 % of crest cells sat on hard rock, the same 79 % as the whole Patch. The faces were the wrong way round (east-ish 0.28 against west-ish 0.42 slope). Every rate was a placeholder, so nothing could be tuned to make it work.
4. **The trace rule pushed the same way.** After the drift on 19 Nov ("our modelling did NOT represent the research"), every stage of the research had to become a rule. That added more process, not more shape.

**So what for the Patch, and for M05 (real-data rules):** research earns its place when it answers a question the picture raises. Here: "why is the east face steep?" (hard cap over soft rock) or "why do the dip-slope valleys line up?" (joints). Research that only explains history becomes a source of ideas, not a set of rules to simulate. Proposal; your call.

Check for this section: read today's `Tools/relief/generator.py` (dial tags counted, rock lines grepped) and `erosion.py` (grepped); the summaries of every M02 research doc; the 17 Nov plan edit; the erosion-stage and forces-slice cards (grepped). "Barely cut it" and the 79 % figures are quoted from the erosion-stage card's Build notes (gate run, 200 steps); that card is still `ready-to-test`, and its pictures were never made. I did not re-run anything.

### Check I ran

- **Read in full:** `ProjectBrief.md`, `Scope.md`, `Plan.md`, `Journal/PROCESS.md`, `Journal/TEMPLATE.md`, the M03 card, `--procgen-relief`, `--procgen-relief--generator` (all parts 1 to 10), `--direct-ridges`, `--calibration-run`, explainers `m03-research-to-model-drift`, `m03-relief3/4/5-process-report`, `m03-refocus`, `m03-terrain-approaches`, `m03-direct-ridges-relief-gap`, handoffs `m03-direct-ridges`, `m03-procgen-relief`, `m03-traced-ridges`, all 11 memory feedback files.
- **Partial:** `--heightfield-to-meshterrain` (first 6,000 characters), `m03-relief9-step-gates` (first 3,500), `m03-relief6-review-map` (first 3,000), `guard-images.cjs` (first 40 lines). **Status lines only:** the other 33 M03 sibling cards, including `--python-sim*` and `--calibration-method/-windows`. Their content enters here only through the M03 card, the explainers and the transcripts.
- **Transcripts:** parsed all 33 JSONL files from 18 to 20 Nov with a script (34 counting this session): every typed author message, every answered question with its answer, and compaction markers. Raw extracts: `C:/Users/minion/AppData/Local/Temp/claude/1276eb9ca2902a20/01b88da1-6728-437f-a051-f81f27cd964f/scratchpad/m03-author-msgs.md` and `m03-qa.md` (session scratch; may be cleared).
- **RC7** rests on `landforms/relief/c3-features.md` and `relief/rows.md` (read in full, 20 Nov) and `landforms/elements.md` (first 1,500 characters).
- **Section 5** uses the same transcript extract plus a raw-transcript check for multi-line messages; the "16 new-session requests" counts typed messages naming a new session, handoff or spawn, not launch prompts.
- **Not done:** the `PROCESS.md` autopsy sources (`ponytail-review`, `/insights`, `/usage`, `/skill-doctor`, `/context`) are slash commands only you can run. Paste their output here if you want them in. **Fact-check:** run 2026-11-20 by a fresh sonnet agent (read-only, transcripts recounted from the JSONL). Its corrections are applied: counts in section 2, Unreal content, the M03 card's record of the reset, RC1 "within 7 %", RC2 "one K", RC4 tune-card exception, RC6 resets, RC7 drop timing, and section 5 Y1, Y3, Y4, Y7, Y8, plus new Y9. Counts run to 20 Nov 21:00; you sent messages after that. Not checked by it: the 12/45/50 row history, the "about 12" picture reviews, the 5-hour part-10 timeline, sessions per part.
- **`unverified`:**
  - RC7 step 3: that the 09:02 drop answered your 08:46 remark is inferred from file times.
  - The question count leaves out questions you dismissed without answering, so the real number is a little higher.
  - The "confused answer" count uses a keyword filter (question marks, "diagram", "explain", "understand").
  - Compactions are counted as compact-summary records (15 in my count, 16 in the fact-check's).
  - Local time is taken as UTC+11, from one file time matched to its transcript.
  - Which session ran which relief part is read from the handoff file names.
  - "About 12" fault-finding picture reviews is my count from your messages.
- Read-only held: no code, test, schema, asset or card `status:` changed. No held-out file opened. No commit.
