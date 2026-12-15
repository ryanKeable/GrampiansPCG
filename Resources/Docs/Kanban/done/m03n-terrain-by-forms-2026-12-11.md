---
id: "m03n-terrain-by-forms-2026-12-11"
status: "done"
priority: "high"
assignee: null
epic: null
dueDate: null
created: "2026-12-11T12:00:00.000Z"
modified: "2026-12-11T12:00:00.000Z"
completedAt: "2026-12-12T00:00:00.000Z"
labels: ["m03n"]
judge: "author"
order: "a0"
---
# M03N - Terrain by forms (fresh start)

> **Morning note, 2026-12-12.** Try 3 has run, and every form stopped under gap 5 (two tries, then one change of method).
> - Relief set: `Tools/m03n/out/forms_gen/r3/relief_set.png` (Seeds 42, 101, 202, 303 beside C3 and C5; commit 14e72bf, heights sha1 541e74b215).
> - Fresh reviewers sent back all eight forms and the plan; nothing passed. The plan review found that my Log line "dial ranges cover their measures" was false for six dials; corrected in the Log. Each form's picture and send-backs are in `Tools/m03n/review/verdicts.md` (try 3 at the end).
> - Faults that recur across forms:
>   - horizontal banding on the dip slope and floor;
>   - an even comb of gullies on the scarp face;
>   - crest bends that are smooth S-curves;
>   - cliffs as one unbroken ribbon;
>   - the floor too wide, and the hills too rough or too sparse (Seed 101);
>   - the creek a regular sine;
>   - almost no lowland.
> - Independence test: ok on 64 dials; one dial does nothing (`dip_valleys.floor_half_m`).
> - Needs the author: the overall grade of the relief set, and what comes next. The tries rule has run out for every form.

**Status: closed as failed by the author, 2026-12-12 ("C").** Try 3 sent back on every form and the plan; no form passed. Was: prepared, 2026-12-11. All seven gaps are settled (below), and `CLAUDE.md` points here (rule #9, applied). Run this card with `Resources/Docs/Handoff/m03n-run-prompt.md`.

## The author's words (2026-12-11)
- On the project so far: "This has been going on for a month and it's just not working. ... the whole project has been stalled for weeks and looks no closer. That's a fail in my books".
- On the method: `Resources/Docs/method-objective.md`, verbatim. It is this card's basis and outranks any plan, card or rule that disagrees with it.
- On this milestone:
  - "We can close out the current milestone and rule it abandoned."
  - "Use this objective as the basis for the new milestone where we will start fresh."
  - "Archive and ignore the old engine, the rebuild and all the lessons to this point. I want to stop conflating the context with stale and failed data"
  - "Use the research we gathered on the geological structure of the Grampians and verify any missing gaps."
  - "Use the research we gathered on terrain generation methods and engine and verify any missing gaps"
  - "Measure and compare plans and claims, don't guess or assume to solve a problem"
  - "Be adversarial on review."
  - "If I have missed anything or there are gaps. Let's solve them before building the prompt"
  - "Scripts are deterministic, favour them over notes, memories and other references when building the generator"

## What the generator makes (gap 1, settled 2026-12-11: B)
The author: "B but update the terminology to better fit the new objective for this milestone". This keeps the goal, the Seeds and the reference from `02-objective.md` (now `_archive/m03-abandoned-2026-12-11/scratch/clean-harness/assets/02-objective.md`), in this milestone's terms. 02's keeps list, its DEM numbers and its rulings are not carried over; the forms list (step 2) replaces them.
- **Product:** a generator of new Patches (4x4 km) whose forms match the reference relief's. Each Seed gives a new Patch, not a copy of C3. The output is a height field for Unreal Mesh Terrain. The prototype ships Seeds 42, 101, 202 and 303.
- **Every Seed shows** every form on the forms list, in the same order and with the same connections as the reference relief. Example: cuesta, then cliff, then valley with its creek, west to east.
- **A Seed varies** where each form sits, its size and its shape, only within the range the reference relief shows.
- **Reference relief:**
  - C3 and C5, plus the neighbouring cells where they shape C3's or C5's forms.
  - A form that comes from a neighbouring cell (for example a range off the Patch) is built off the Patch, so the Patch shows only its part.
  - Every comparison picture shows C3 and C5.
- **Where the generator's job ends:** the forms, at the scale the 10 m DEM shows. Finer sharpness may be added in Unreal (`unverified`). This bullet and the "varies" bullet are carried from 02 by the author's "B"; the author may restate them.
- **Grading:** a form grade (each form against the same form in the reference relief) and an overall grade (the whole Patch against C3 and C5). Both use the reference's picture and DEM as a loose benchmark.

## Done (gap 3, settled: A)
- Every form on the forms list has passed a form grade from adversarial reviewers (gap 4).
- Then the whole Patch has an overall grade the author has signed, on Seeds 42, 101, 202 and 303.
- Both are judged on Python heights, as pictures beside C3 and C5.
- Unreal is out of this milestone. It stays on `backlog-unreal-import-2026-12-11`.

## Ignore
Everything in `_archive/m03-abandoned-2026-12-11/` and `Resources/Docs/_archive/`: the old engine (route C, `Tools/relief`), every earlier route, the M03R rebuild (`Tools/pgen`), the comparison sheet, the retro and lessons, the old forms list (`Schemas/landforms`), and every earlier measure, try and ruling made on them. Don't read, cite or compare against them unless the author asks.

## Inputs kept
- **Reference ground:** the 10 m Vicmap DEM, `Tools/data/grampians_clip_dem10m.tif` (and `vmelev_dem10m_Geotiff_GDA94_VicGrid`), with C3 and C5. Measure them afresh; no earlier measure carries over.
- **Geology research (verify, fill gaps):**
  - `Research/m02-research-phase-2026-11-11--grampians-geology.md`
  - `--grampians-topography-biomes.md`
  - `--grampians-data-sources.md`
  - `--grampians-youtube-ozgeology.md`
  - `youtube-42Vnu6BAE90-grampians-formation-transcript.md`
  - `m03-se-eastern-slopes-2026-11-30.md`
  - `m03-...--late-uplift.md`
  - `m03-...--deformation-research.md`
  - `m03-...--forces-to-fields.md`
  - `m03-...--sandstone-erodibility-k.md`
  - `Explainers/grampians-formation.md`
- **Terrain-method and engine research (verify, fill gaps):**
  - `Research/m02-research-phase-2026-11-11--terrain-generation-techniques.md`
  - `m03-...--procgen-relief-methods.md`
  - `m03-...--procgen-relief--methods-plan-gaps.md`
  - `m03-...--landscape-evolution-models.md`
  - `m03-...--network-first-terrain.md`
  - `clean-harness-2026-12-08--inverse-procedural-terrain.md`
  - `m02-...--pcg-meshterrain-engine.md`
  - `pcg-landscape-5.8.md`
  - `m03-...--toolsets-survey.md`
  - the Unreal and Mesh Terrain transcripts
- These notes were written for earlier routes. Each claim is checked against its primary source before it is used. A conclusion drawn from an archived try counts as unverified.

## The steps (from the method objective)
1. **Research check.**
   - Geology: for each form, what made it, from the kept notes. Each claim gets its source, or is marked `unverified`, then researched to fill the gap. Saved in `Research/`; each question names the visible form it explains.
   - Methods: the same, for each form's known generation method and the engine route.
2. **Forms list.**
   - Every form in C3 and C5: the cuesta, the cliffs, the valley, the creek and every other form that can be picked out, including what the neighbouring cells do to each one.
   - Each form gets a picture, where it is, and measures taken on the DEM.
3. **One known method per form.**
   - Each form gets the published or tool method that usually makes it and the geological evidence behind it.
   - Each form also gets how it will be graded against C3/C5: picture and measures, as a loose benchmark.
   - Plans are compared by measuring, not by argument.
4. **Build and grade each form on its own.**
5. **Put the forms together and grade the whole** against C3 and C5.

## Session rules (standing project and author rules, not new asks)
- Git: work on a new branch, `m03n-terrain-by-forms`, from `overnight-composition`. Commit by path. The lint hook must pass; never use `--no-verify`. No push: the repo is public.
- Log one line per call in this card's Log. Before any run over a minute, say what it is and how long it will take.
- Reviews use the `claim-review` skill. Its reviewer only sends back or finds no fault.
- One session works this card at a time.

## Ideas (listed, not decided)
- Show the author the forms list before step 3. Not adopted, because gap 4 has the author grade only the whole.

## Working rules for this card
- Measure and compare plans and claims; no guessing or assuming to solve a problem. A cause is shown to change the result before anything is built on it.
- Review is adversarial. A fresh reviewer who did not build the work tries to disprove each plan and each claim. "Can only send back" is how the project's `claim-review` skill works; it is not a new ask.
- A visible result is done when the author has seen it and said so; numbers only diagnose. This is the author's standing working rule (global `CLAUDE.md`). For this card it means the overall grade (see Done).
- Scripts over notes (the author's words above):
  - Every measure, check and comparison picture is a script that anyone can re-run with the same result, not a note or a remembered number.
  - Where a note, memory or reference disagrees with what a script measures, the script wins, and the note is corrected.

## Gaps to settle before the prompt (one at a time with the author)
1. ~~What the generator must make~~ **Settled: B**, see "What the generator makes".
2. **Settled: A** (the author: "Edit this time"; then "I can't make the edit on my phone so you must"). Rule #9 was applied 2026-12-11 (commit c4875bd). Was: **CLAUDE.md is stale.** Its Terrain and Method lines point sessions at `02-objective.md` (now replaced by this card's "What the generator makes"), `04-plan.md`, `Tools/relief/` and `Resources/Schemas/landforms/elements.md`, which are now archived or in question. Every session reads it first, so it would bring the old context back. Only the author edits it (through `rule-carrier`).
   - Proposed text. It replaces the first two Terrain bullets, and in Method it changes only the first bullet:
     > ## Terrain
     > - What the generator makes: "What the generator makes" in `Resources/Docs/Kanban/m03n-terrain-by-forms-2026-12-11.md`. How: `Resources/Docs/method-objective.md` (the author's words; it wins over any plan, card or rule).
     > - `_archive/` and `Resources/Docs/_archive/` are history: don't read, cite or compare against them unless the author asks.
     >
     > ## Method
     > - Approximate: a geology detail enters the model only if it changes a form the author would see. Trial to the next milestone close.
   - **A, apply it:** the author pastes it, or tells Claude to edit `CLAUDE.md` this once. Works: yes, because every session then starts from the new objective.
   - **B, leave `CLAUDE.md` as it is:** the run prompt tells the session to ignore those lines. Works: no, because every other session still reads the old pointers first.
3. **Settled: A** (the author, 2026-12-11). See "Done".
4. **Settled: B, with screening** (the author: "B but adversarial reviewers screen each form first").
   - Each form is graded by fresh adversarial reviewers, who did not build it, against the same form in the reference relief. They can only send back.
   - The author grades only the whole Patch.
   - Listed, not decided: keep each form's passing picture and its send-backs together, so the author can open them at the overall grade.
5. **Settled: B** (the author, 2026-12-11). A form gets two tries. If the reviewers still send back, it gets one change of method taken from the research, then stops. The author then gets its pictures and send-backs.
6. **Settled: B** (the author, 2026-12-11). `taste.md` is archived, and `.claude/go-ahead.md` no longer names a taste file. The reviewers judge each form against the reference relief alone.
7. **Settled: A** (the author, 2026-12-11). `.scratch/clean-harness/` was archived with its open changes, committed as they were. Still uncommitted and left alone: `.claude/settings.json`, `.claude/go-ahead/2026-12-11-crest-to-pgen.md`, and one log line in the archived M03R card. Eleven other local sessions are idle; only one session works this card at a time.

## Log
- 2026-12-11, archive: M03 and M03R were moved to `_archive/m03-abandoned-2026-12-11/` (code, outputs, scratch work) and `Resources/Docs/_archive/m03-abandoned-2026-12-11/` (cards, retro, lessons, explainers, visuals, old-engine design notes, `geology-spec.md`, `Schemas/landforms` and `Schemas/terrain`). Kept: the DEM and EVC files, the geology and methods research (stale "frozen route" banners removed), `taste.md` (archived later, gap 6), the Journal (the case-study record), the harness reviews in `Handoff/`, `.scratch/clean-harness/` (another session's open changes) and the go-ahead pages in `.claude/go-ahead/` (records). `Plan.md` and `.claude/go-ahead.md` now point to the method objective. The M03 failures memory was deleted.
- 2026-12-11, gaps 1-7 settled with the author, one at a time; `.scratch/clean-harness/` archived (gap 7). The card is prepared.
- 2026-12-11, run prompt written and brief-checked: `Resources/Docs/Handoff/m03n-run-prompt.md`. The trace found 0 faults; one reviewer pass found 12 faults, all fixed (the stop after the forms list was dropped, because gap 4 has the author grade only the whole; it is listed under Ideas).
- 2026-12-11, the author: [q-57560f: "Kick it off in a new session with the objective to generate a completed relief set autonomously. I'll judge in the morning"]. Overnight block added to the run prompt (re-traced: 0 faults); a new session was started with it.
- 2026-12-11 23:30, run started (author asleep). Branch `m03n-terrain-by-forms` from `overnight-composition`. Scripts and pictures in `Tools/m03n/`.
- Call: C5 = DEM rows 2800-3200, same columns as C3 (glossary: "8 km north"); the exact earlier C5 is in archived code, not read. Author to confirm on `Tools/m03n/out/ref_c3_c5.png`.
- Call: geology evidence by script from the GSV 1:50k map (`geology.py`); VRO pages are the checked primary geology source; the Robinson et al. 2005 PDF did not decode, so its claims stay `unverified`. Step 1: `Research/m03n-terrain-by-forms-2026-12-11--research-check.md`.
- Call: eight forms (`--forms-and-methods.md`); C3's knob folded into the eastern hills, C5's east-face gullies into the scarp.
- Call: one function per form plus one stream-power stage with per-form strength; a full landscape-evolution run on dipping layers is not used (it makes every form at once, the failure `method-objective.md` names).
- Call: the lint hook's strict typing was met by typing the code; no lint config change, no `--no-verify`.
- Build 1 measured on four Seeds beside C3/C5: creep added (valley spacing about 190 m to 390-500 m, C3/C5 375-556 m); creep kept off the intact dip surface; scarp made to meet the floor (floor width 50-160 m to 460-1290 m); base levels set as heights, not drops (lowest ground 129 m to 274-286 m, C3/C5 263-304 m). Output `out/forms_gen/r1/`, commit d4f74aa, heights sha1 56c6a383fd (same on a second run).
- Fault found (harness, not fixed around in the tool): `~/.claude/bin/brief.py review` lists every untracked file in the repo and ignores `--path`, so each brief was 3.5 MB (other sessions' archive files). Briefs were trimmed by `Tools/m03n/review/trim_brief.py` to M03N paths only; nothing else changed. Reviewers were told to read their brief file in full rather than receive it pasted (same text, keeps the builder's context small).
- Review round 1 (12 Dec, about 00:30): the plan (steps 1-3) and all eight forms sent to fresh `reviewer` agents (sonnet; the builder is opus) in parallel. Verdicts in `Tools/m03n/review/verdicts.md`.
- 2026-12-12, run interrupted by a shutdown at about 00:22. State: try 2 generator committed (392b3b2, independence test ok); try-2 pictures in `Tools/m03n/out/forms_gen/r2/` uncommitted (old `t2f/` staged for deletion); try 2 not yet reviewed; no morning note. Resuming session's read of `r2/relief_set.png` (not a review): creek a thin incised line on a uniform floor (C3: wide flat low floor); scarp a narrow wall (C5: broad blocky high ground); west lowland to about 204 m, below C3/C5 (263-304 m). Author asked: resume, stop for the author's look, or other.
- 2026-12-12, review round 2 (try 2, r2, commit 6624049): all eight forms and the plan sent back (`Tools/m03n/review/verdicts.md`). Single Seeds without fault: cliffs 101; floor 101 and 202.
- 2026-12-12, the author approved try 3 (`.claude/go-ahead/2026-12-12-m03n-try3-methods.md`): one change of method per form; the western lowland stops (no method in the research).
- Call: the dip slope counts as hard rock near its surface (at least 15 m) in the slump solver. Without that, rows with no cliff cap slumped flat (Seed 42 heights fell to 112-200 m).
- Call: after the first slump, each place keeps its resting slope, so face gullies and roughness cannot flatten the face. Without it, one low spot flattened the whole scarp (a 350 m wall over 100 m on Seed 42).
- Call: the ridge is built across a straight crest line and then laid along the bent one (feature curve). Slumping alone smoothed the bends: wander sd 30-68 m against the 85-135 m dial.
- Call: valley carving uses the same steady-slope solver from the channels. Nearest-channel carving made steps where two valleys met; those steps counted as cliffs (only 19-38 % of steep ground sat on the scarp).
- Call: the valley carve stops at each row's own ridge top. Before this it cut the cliff face away (Seed 101 over 45 deg went from 1.5 % to 0).
- Call: east of the creek nothing slumps. The scarp's slump rule had been flattening the hills (relief 70-90 m whatever the stream-power strength); after the change 150-180 m.
- Call: the hills get their own position (start 3.0-3.5 km east) rather than a gap from the crest or creek, so a far-east creek does not push them off the Patch. Seed 101 still has few hills (share 0.08), because its creek runs at about 3.7 km.
- Call: the dial ranges now cover the measures they cite. Lowland level 270-330 (C5 279, C3 323). Cuesta height 640-860, marked fitted. Scarp meets-floor removed: the scarp's width now comes from the layer rule.
- Try 3 built: commit 14e72bf, `Tools/m03n/out/forms_gen/r3/`, heights sha1 541e74b215. Builder's own read, not a grade: comb-like streaks on the scarp face reach the floor; Seed 101's crest has a hook at y 2-3.5 km; the creek is a thin, fairly regular wiggle; the lowland is the stopped try-2 form.
- 2026-12-12, independence test on try 3 (`Tools/m03n/out/test_forms.txt`, commit afc0b54, same generator as 14e72bf): ok on 64 dials. One dial moves nothing: `dip_valleys.floor_half_m`, left over from the replaced carve. It is a fault, logged and not removed, so the stamped picture set stays the code it names.
- 2026-12-12, review round 3 (try 3, r3): all eight forms sent back (`Tools/m03n/review/verdicts.md`). Every form has now had two tries and one change of method, so each stops under gap 5. The lowland had already stopped after try 2.
- 2026-12-12, correction to the earlier line "the dial ranges now cover the measures they cite": false. Only the lowland level covers its measure. Six ranges miss a cited C3 or C5 value (the plan review lists them in `verdicts.md`). The test's "ok" line also sits beside an idle dial, and the heights check is weak, because the connections loop. Plan review round 3: sent back. Not fixed: the tries have run out, and the author decides what comes next.
- 2026-12-12, the author closed M03N as failed ("C", picked over grading the set or starting a new plan). The card stays at this path because `CLAUDE.md` points to it for "What the generator makes".
