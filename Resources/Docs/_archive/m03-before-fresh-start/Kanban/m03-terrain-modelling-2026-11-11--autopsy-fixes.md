---
id: "m03-terrain-modelling-2026-11-11--autopsy-fixes"
status: "ready-to-test"
priority: "high"
assignee: null
epic: "m03-terrain-modelling-2026-11-11"
dueDate: null
created: "2026-11-20T00:00:00.000Z"
modified: "2026-11-21T00:00:00.000Z"
completedAt: null
labels: ["m03", "process"]
order: "b13"
---
# Autopsy fixes: process the M03 autopsy's recommendations

Source: author, 2026-11-20 ("write a ticket with the recommendations to be processed and put it in progress"). Evidence and reasons: `Resources/Docs/Journal/m03-terrain-modelling-evidence.md`, section "Autopsy" (root causes RC1 to RC7, proposals P1 to P11, your share Y1 to Y9; Y6 withdrawn). The autopsy was fact-checked on 2026-11-20 by a fresh agent and corrected before this card was written.

**Why:** M03 spent about 2.5 days and 152 author answers without a relief the author signed off. The autopsy traced that to seven root causes. This card turns each proposal into a change to a rule, a file or a habit, so the next shape work starts differently.

**Do this before more relief work.** `--procgen-relief` and its sub-cards wait on waves 1 and 2.

Owns (wave 1 and 2 edits, each worded for the author first): project `CLAUDE.md`; `Resources/Docs/Journal/m03-terrain-modelling-evidence.md` (fact-check fixes only); this card. Global files, edited only after the author approves the wording: `~/.claude/CLAUDE.md` (ask-dont-guess), its `UserPromptSubmit` hook in `~/.claude/settings.json`, `~/.claude/hooks/guard-images.cjs`, the memory folder. Wave 2 and 3 files (ProjectBrief, Plan, M03 card, `Resources/Schemas/landforms/relief/`) are listed per task; ProjectBrief and Plan are the author's edits.

## What to change

Root causes (from the autopsy): RC1 numbers stood in for the picture; RC2 the author's words were re-framed; RC3 asking instead of deciding; RC4 rules and gates stacked up; RC5 context lost between sessions; RC6 hardest method first, plan stale; RC7 the feature schema measured C3's forms instead of modelling them.

### Wave 1: rules (quick, one session)

| # | Task | Fixes | Files | Status |
|---|---|---|---|---|
| 1.1 | **Picture is the pass.** A shape card is done when the author signs off one side-by-side of Seed 42 against C3. A report never says "matches" or "within X %" without a before/after picture of Seed 42 in which the change is visible (P1) | RC1 | project `CLAUDE.md`, "Check your own work" | done: global CLAUDE.md "picture is the pass"; project CLAUDE.md pass picture |
| 1.2 | **Build what the author describes first.** Write it back in one line ("You said X; building X"), build exactly that, show it, then offer alternatives (P3; promotes memory `build-the-described-model`) | RC2 | project `CLAUDE.md` | done: global CLAUDE.md |
| 1.3 | **Stall rule.** Two rounds with no visible change in the side-by-side: stop, say "stalled", recommend a different method. No new measures to keep going (P6; promotes memory `dont-drift-into-dial-loops`) | RC4, RC6 | project `CLAUDE.md` | done: global CLAUDE.md |
| 1.4 | **Narrow "ask, don't guess".** Ask only about forks that change what the picture will show. The AI decides and logs tolerances, measures, bands, windows, formats and iteration caps; the author may overrule. After the opening grill, at most 3 questions a session, each with a picture and "what changes depending on your answer". "You decide" is a valid answer (P4) | RC3 | `~/.claude/CLAUDE.md` and its `UserPromptSubmit` hook text (keep the two in sync) | done: global CLAUDE.md and its hook text (in sync) |
| 1.5 | **Image guard lets terrain checks through.** For example: raise the cap to about 40, or don't count JPEGs under 60 KB in `Tools/data/**` and `Resources/Docs/Visuals/**`; keep 4 reads in reserve for the final look. The guard's own suggestion (a helper agent returns a text verdict) failed on 20 Nov because the helper hit the same cap, so fix that path too (P2) | RC1 | `~/.claude/hooks/guard-images.cjs` | done: `guard-images.cjs` (cap 40, small terrain JPEGs not counted) |
| 1.6 | **Standing author rulings travel.** A "Standing author rulings" block at the top of the active card, quoting each ruling word for word (Seed 42 only; approximate; step gate; build what I describe). Every handoff copies it unchanged and quotes the author's last message verbatim (P7) | RC5 | active cards; `new-session` skill or handoff habit | done: global CLAUDE.md; `--procgen-relief` rulings block |
| 1.7 | **Shape cards may fit dials to the picture.** On a prototype shape card a dial may be tuned to C3, tagged `[fit]`. The citation rule still holds for rules that ship (from Y7) | RC4 | project `CLAUDE.md` "Generation rules"; memory `no-fudge-dials` | done: project CLAUDE.md Generation rules ("note it in Build notes" instead of a `[fit]` tag) |

### Wave 2: milestone shape (author decides, AI drafts)

| # | Task | Fixes | Files | Status |
|---|---|---|---|---|
| 2.1 | **Split M03.** M03a: a Seed 42 relief the author signs off as C3-like (Python, any method). M03b: that relief in Mesh Terrain from a recipe asset in the editor; can start now, since the import is proven (P10) | RC6, section 1 | M03 card, Plan.md, ProjectBrief (author's edit) | done: M03 card, Plan.md, ProjectBrief, Scope |
| 2.2 | **Name the test.** One sentence on the M03a card: "looks like C3 to the author; geology is a source of ideas, not a test". Say whether the trace rule still binds M03a (Y1, P10) | RC6, RC4 | M03 card; project `CLAUDE.md` trace rule scope | done: M03 and `--procgen-relief` cards; trace rule retired |
| 2.3 | **Common route first.** Before a method is chosen, the AI lays out what games and terrain tools usually do and starts with the most common route. Each approach gets a time box (for example 2 sessions), then a review against the picture (P9) | RC6 | milestone planning habit; grilling brief | done: global and project CLAUDE.md |
| 2.4 | **One stop rule per prototype card:** the author's sign-off. A schema row or gate is added only when the author points at a visible fault it would catch. Held-out windows and draw bands are used once, at milestone end (P5) | RC4 | M03a card, `--procgen-relief*` cards, `~/.claude/PROTOTYPE-PROCESS.md` | done: `PROTOTYPE-PROCESS.md`, `--procgen-relief` |
| 2.5 | **Card opening template.** Put the seven-line opening (goal, reference, done when, the AI decides, ask me only, standing rulings, stop and tell me) at the top of the M03a shape card. Text in the autopsy, section 5 | RC1 to RC5 | M03a card | done: `--procgen-relief` opening |
| 2.6 | **Research starts from a question the picture raises.** For M05 (real-data rules) and any later research: each research question names the visible feature it explains ("why is the east face steep?", "why do the dip-slope valleys line up?"). Research that only explains history is a source of ideas, not rules to simulate. The plan may not override a research doc's recommendation without saying why, in the plan (section 6) | RC6, section 6 | M05 card, `mattpocock-skills:research` briefs, Plan.md | done: M05 card; Plan.md rule lives in project CLAUDE.md |
| 2.7 | **Test that a cause does something before building on it.** Before a cause rule (hard rock makes ridges, joints make valleys) shapes the generator, check it moves the result. Compare the share where the feature sits with the share across the whole Patch, e.g. crest cells on hard rock (79 %) against the Patch's hard rock (79 %): equal shares mean no effect. Show the check with the picture | RC1, RC7, section 6 | `relief/c3-features.md` rows (part (c) of 3.1); review reports | done as a rule (global CLAUDE.md); the check is listed per form in `c3-features.md`, not yet run (`unverified`) |

### Wave 3: the feature schema, as asked for on 2026-11-19 (P11)

| # | Task | Fixes | Files | Status |
|---|---|---|---|---|
| 3.1 | One row per C3 form (crest line, face, apron, floor, drainage, and the rest of the survey). Each row has (a) the form in plain words with a marked-up C3 picture; (b) the model that builds it, in words; (c) the check: a side-by-side crop of that form, with any number measured along the whole form, not as a median of 3 x 3 km boxes | RC7 | `Resources/Schemas/landforms/relief/c3-features.md`, `rows.md` | done: `c3-features.md` Forms, 12 forms, crops in `Visuals/m03-forms/` |
| 3.2 | A row stays because C3 has the form, not because it catches an old failure. Re-add the north-south face-width form that was dropped on 2026-11-20 | RC7 | same | done: form 2 |
| 3.3 | "Built" means the crop matches, not that a dial exists. At every review the AI shows the rows still visibly wrong, with crops, before asking the author | RC7, RC1 | same; review reports | done: list at the top of Forms; needs the author's agreement |

### Habits (no file change)

- Stay in one session per sub-goal and `/compact` at its phase end; start a new session after a sign-off, not after each part (P8, Y4).
- Grill at milestone start or when the route changes; for a fix inside a route, "build it and show me" (Y5).
- Answer "you decide" to anything that isn't a picture question (Y3).

### Autopsy follow-ups

- [x] Independent fact-check of the autopsy (`PROCESS.md` asks for a different fresh session): run 2026-11-20 by a fresh sonnet agent; its corrections are applied to the evidence file.
- The author runs `/insights`, `/usage`, `/skill-doctor`, `/context` and `ponytail-review` and pastes the output into the autopsy (`PROCESS.md` sources the AI can't run).
- The author approves the autopsy's wording.

## Test & pass requirements

1. Each wave 1 change is in its file, worded for the author, and the author has approved the wording of 1.4, 1.5 and 1.7 before they land.
2. Each change names the root cause it fixes; nothing is added that no root cause asks for.
3. Wave 2: the M03 card, Plan.md and ProjectBrief describe the same route and the same test.
4. Wave 3: every C3 survey finding has a row with all three parts; a check of the reworked schema on today's Seed 42 lists the forms that are still visibly wrong, with crops, and the author agrees with the list.
5. The first shape session after this card opens with the seven-line card opening and asks at most 3 questions.

## Build notes

2026-11-20: autopsy fact-checked by a fresh sonnet agent (read-only) and corrected; card written from the corrected autopsy at the author's request and set to `in-progress`. No wave task processed yet. Later the same day: added the section 6 findings (did the M02 research matter) and tasks 2.6 and 2.7, at the author's request.

2026-11-21, waves 1 and 2 (planning session with the author):
- **Author rulings:** 1.4 narrowed as drafted; 1.5 both (cap 40, small JPEGs in `Tools/data/` and `Resources/Docs/Visuals/` not counted); 1.7 "Yes for this project and all others treat sources as a guide and idea. We do not have to be constrained by them"; 2.2 the trace rule doesn't bind M03a. Then: generic methods go in global CLAUDE.md, the project only says how they apply; output written for a director; cut harmful rules (never-guess hook, cite every number, read all sibling cards, grill by default, trace rule, long visual-explainer rules).
- **Changed:** `~/.claude/CLAUDE.md` (rewritten: working-method, output, tools-and-cost); `~/.claude/settings.json` hook text; `~/.claude/hooks/guard-images.cjs`; `~/.claude/PROTOTYPE-PROCESS.md` (one stop rule); project `CLAUDE.md` (rewritten, about half the length); `--procgen-relief` (card opening, standing rulings, tests); `--schema`, `--generator`, `--tune`, `--erosion` tests (sign-off is the gate, rows are diagnostics); M03 card (rulings pointer, test); M05 card (research rule). Memories deleted: build-the-described-model, dont-drift-into-dial-loops, no-fudge-dials.
- **Drafted for the author:** `Resources/Docs/Explainers/m03-split-doc-changes.md` (2.1: Brief, Plan, Scope, M03 card).
- **Checks:** image guard run on fake files (first small terrain JPEG allowed, re-read blocked, 68 KB blocked, 41st counted image blocked, small terrain JPEG still allowed after the cap); settings.json parses and the hook emits valid JSON; grep for the old rule text in both CLAUDE.md files and settings.json found nothing; project CLAUDE.md is 4.2 KB, against 7.9 KB before.
- **Next:** the author rules on the split draft; wave 3 (feature schema with crops) in its own session.
- **Later 2026-11-21:** the author approved all edits ("Allow all edits"). The split is applied to ProjectBrief, Plan.md, Scope.md and the M03 card.

2026-11-21 (relief part 11 session): the card's frontmatter, title and opening sections had been cut off (line 1 was a stray fragment). Restored from the 20 Nov copy in Claude Code's file history, with the author's OK; the rest of the card was unchanged (checked with diff). The dropped stray line read: "done as a global rule; schema part in wave 3".

2026-11-21 (wave finish session, from `Handoff/m03-autopsy-waves-finish.md`):
- **Waves 1 and 2:** every row checked against its file and marked done in the tables. Two small differences from the task text: 1.7 says "note it in Build notes" instead of a `[fit]` tag; the Plan.md part of 2.6 lives as a rule in project `CLAUDE.md`.
- **Wave 3:** new section "Forms" at the top of `Resources/Schemas/landforms/relief/c3-features.md`: 12 forms, each with (a) words, (b) model, (c) C3 next to Seed 42 crop with numbers read along the whole form. Crops from the new script `Tools/relief/forms.py` (`python -m relief.forms`, about 10 s) into `Resources/Docs/Visuals/m03-forms/`. The old trace table is kept below as "Model notes per finding"; `rows.md` now says its rows are diagnostics. Memory `trace-c3-before-building` deleted (trace rule retired).
- **Decided (AI):** Seed 42 is step 5, before erosion, so floor, trunk and gullies are shown but not judged; crest numbers read between 200 and 3200 m north (the tracer wanders at the ends); floor edge median-filtered over 15 rows.
- **Checks:** script ran; all 10 JPEGs under 50 KB; every crop read. Visibly wrong list: crest kink, cliff gap and weak north cliff, no tors, dip-slope grooves, spur line, east upland. Close: face width north to south, apron, crest fall. Cause check (2.7) not run for any form: `unverified`.
- **Open for the author:** agree or correct the visibly-wrong list (test 4); follow-up outputs; autopsy wording.
- 2026-11-21, later: added the annotated overview (`overview.jpg`, form numbers drawn on C3 and Seed 42) at the author's request. It found the crest kink at 1.8 km north, not 2.3 km as first written; corrected in `c3-features.md`.
- **Author ruling on test 4 (2026-11-21), verbatim:** "For the ridge crest cliff and slopes - I agree with these verdicts. Additional checks like this will be super useful when the tickets to build the relief are ready for test". Agreed: forms 1 (crest), 3 and 4 (cliff, tors), 2 and 5 (face, apron), 9 and 10 (dip slope, spur). Not ruled on: 11 (east upland). Erosion forms 6 to 8 are judged later. The overview is now test 7 on `--procgen-relief`.
- **Author on 11 (2026-11-21), verbatim:** "11 is clearly wrong but I'm not sure which pass is best to evaluate it". Decided (AI): judge it at step 5 (zones), where the generator builds the upland and the hill; recheck its valleys after erosion. Logged under form 11 in `c3-features.md`. Test 4 now has the author's agreement on every form judged today.

2026-11-22 (implementation check):
- **Test 3:** grep of ProjectBrief, Plan.md and the M03 card for the route: all three say M03a is the author's sign-off of Seed 42 against C3 and M03b is Mesh Terrain from a recipe. Two stale lines in the M03 card fixed: the split was still "waiting on the author", and this card still read "do first; relief work paused". Scope.md doesn't name M03 (its sign-off rule, line 41, agrees). The 19 Nov "Destination" under the grill decisions is a dated record, left as is.
- **Downstream test suites updated** at the author's request: `--landform-checker` and `--procgen-relief--schema` re-tested against the post-autopsy rules and set `verified` (see their cards). Three schema tests that enforced the retired keep rule were removed.
- **Still open, for the author:** follow-up outputs (`/insights` and the rest), the autopsy wording, test 5 (the next shape session).
