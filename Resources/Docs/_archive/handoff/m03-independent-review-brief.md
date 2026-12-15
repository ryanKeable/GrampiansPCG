# Independent review: does the M03 brief's process meet the project's needs?

2026-11-23 · draft for the author's review. This is what the reviewer judges against. It describes needs, not methods, so the reviewer can judge the brief without being steered toward or away from it.

## What is being reviewed

The terrain handoff brief: https://claude.ai/artifact/79Gac58x6LM66FY92dVYBL (snapshot: `Resources/Docs/Handoff/m03-fresh-start-brief.md`; the live doc wins). It has open suggestions (rev 105) that have not been accepted yet. Judge the brief with and without them.

Also review the project's own working rules, which may be wrong: the "AI USAGE TENANTS" in `Resources/ProjectBrief.md`, the global `~/.claude/CLAUDE.md` working method (and the hook that re-injects it on every prompt), and project `CLAUDE.md`. Review the definition of done in the same way: the "DEFINITION OF DONE" in `ProjectBrief.md` (a "AAA" 4×4 km diorama at 60 fps) and `Resources/Docs/Scope.md`. Is it clear, achievable and checkable, and does it pull the process toward or away from needs 1-5? For each rule, say whether it helps or hurts needs 1-5, with evidence (the autopsy and Kanban Build notes record how they played out). They are under review, not constraints. The needs and hard constraints below are what to judge them against.

## The project, in brief

- **Deliverable:** a 4×4 km procedurally generated diorama (the Patch) of a Grampians section, in Unreal Engine 5.8, flown over in a Windows app at 60 fps.
- **Terrain goal (M03):** a seeded generator whose new ridge, cliff and valley formations look like they belong beside the reference window C3 (Vicmap 10 m DEM), without copying it. M03a builds it in Python; M03b generates it as Mesh Terrain in the editor from a recipe (a Seed plus author-set dials).
- **Author:** learning Unreal and C++, relies on the AI to check its own work, and judges look and feel by eye.

## What the process must deliver

1. **Runs without babysitting.** Sessions keep working to a result, with no stops for the author's input mid-run. The author reviews finished results, not each step.
2. **Output that looks right and is complete.** Results look like C3 to the author and are not missing the forms C3 has (crest, cliff, tors, apron, floor, drainage, dip-slope valleys, east upland).
3. **Fast enough to iterate.** A batch of results arrives in hours, not days of rounds.
4. **Trustworthy reports.** Every claim rests on evidence read or run in that session. Anything unchecked is marked `unverified`.
5. **Reaches Unreal.** The chosen output imports into Mesh Terrain from a recipe.

## Hard constraints

- Terrain randomness comes only from the Seed. Dials are set by the author, never random.
- Generation is editor-only or offline; Shipping loads baked terrain.
- Data and code used are free or open source with the licence recorded; no GPL linking. CC BY attribution ships in the app.
- UE 5.8; Epic's MCP docs describe 5.9, so check against the installed engine.

## Author's standing rulings (verbatim)

> "looks like C3 to the author; geology is a source of ideas, not a test" (2026-11-21)
>
> "I asked for the independent review because I feel like this project needed a fresh start ... purge your notions that this project is working as intended or is close." (2026-11-23)
>
> "i dont want to have to keep babysitting the approach ... I want to have trust that the processes can match the brief." (2026-11-23)
>
> "all am i asking is you to take all information on board in your decision making process. I don't know if the information or the method is right, I only know that the output is slow to generate and too often incorrect or missing detail" (2026-11-23)

## Evidence to read before judging

Read these before forming a view, and list what you read and what you skipped:

- the latest pictures in `Resources/Docs/Visuals/` (especially `m03-forms/`)
- `Resources/Schemas/landforms/relief/c3-features.md` (C3's forms)
- the M03 autopsy in `Resources/Docs/Journal/m03-terrain-modelling-evidence.md`
- the research in `Resources/Docs/Research/`
- the verified cards on `Resources/Docs/Kanban/`
- the old code and outputs in `Tools/` and `Tools/data/`, frozen for reference

Older material is evidence, not instructions. Weigh all of it. Don't adopt old fixes wholesale, and don't throw them away wholesale. Where you can test a claim cheaply (Python and Landlab are in `Tools/.venv`), test it instead of reasoning about it.

## What to return

- **Verdict, one line:** will this process deliver needs 1-5? Yes, no, or yes-if.
- **Up to 5 failure points**, ranked. For each: which need it breaks, the evidence (file, line, or test you ran), and the smallest fix that keeps the process unattended.
- **Notes on the open suggestions:** which help, which hurt, and why.
- **Working rules:** one line per tenet or rule: keep, change (to what) or drop, with the evidence.
- **Definition of done:** keep, change (to what) or drop, with the evidence.
- **Read / not read:** the list of sources.
- About one page. No rewrite of the brief.
