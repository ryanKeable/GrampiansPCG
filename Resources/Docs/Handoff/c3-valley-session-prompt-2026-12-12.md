# Session prompt: a valley Patch like C3 (written 2026-12-12)

You continue from a session that reviewed M03N and tested its judge [q-ee0776: "Prompt for a new session"]. The two plan pages and the project rules govern. Two steps below are this brief's own, not the pages': asking the author to open the editor, and using the `pgen-unreal` skill (a project rule in CLAUDE.md).

## Where things stand
- **M03N** (terrain made form by form) was closed as failed by the author (commit d5192ef). The last session started from [q-c704fb: "If the lastest round for m03n failed. What feasible options remain to meet its stated objective?"]
- **The review** ran in that session: `Resources/Docs/Handoff/m03n-adversarial-review-2026-12-12.md` [q-fdbfc2: "Run an independent and adversarial review of the trials and outcomes from m03n"] [q-75bbf3: "Be exhaustive. Question the plan, question the method, question the measures, question the harness, question the research."]. Sections 7 and 8 matter.
- **M03N's judge was tested** [q-f4f47c: "What is the outcome of A? I don't quite understand"] [q-c35c1e: "A - Is it best to run this in an independent session?"].
  - The session's answer to the second was that a separate session adds no independence, because the reviewers are fresh subagents either way. It ran in that session.
  - The plan was `.claude/go-ahead/2026-12-12-gate-calibration.md`, approved [q-f5e442: "Yes"] and run.
  - M03N's eight form reviewers were run blind on four real DEM windows labelled as Seeds, and they sent back all eight forms. Even the window between C3 and C5 failed 2 of 8. So M03N's verdicts don't measure a generator.
  - The sheet, with every verdict word for word: `Tools/m03n/review/verdicts_real_windows_2026_12_12.md`.
- **The session's answer to** [q-0fd06d: "/btw by extending the selection/judge to c3 and c5 did we make this harder to achieve?"]: partly, both ways.
  - Easier: either reference could pass a form.
  - Harder: each dial was drawn between the two, so a Seed could match neither, and every form had to appear in every Seed.
  - The judge test adds that the range two references show is narrow, so the details they share became rules.
  - A judge on C3 alone would make every C3 detail a rule. That is why the new plan judges by lineup.
- **The author's wish, verbatim:** [q-464950: "I really would like a valley patch similar to C3 - we can open that real patch in unreal now and run the generator based on it?"]
- **The plans** (neither is approved):
  - `.claude/go-ahead/2026-12-12-c3-into-unreal.md`: real C3 into Unreal now, as stand-in terrain. The answer is yes, no or change.
  - `.claude/go-ahead/2026-12-12-c3-valley.md`: the generator.
    - Question 1: which generator? Either (i) M03N's, aimed at C3 alone, or (ii) a new one that copies real ground [q-464950: "run the generator based on it"].
    - Question 2, only for (ii): how far may Seeds stray from C3 (a, b or c)? [q-464950: "a valley patch similar to C3"]
    - Then yes, no or change, with the flag shown in full.
  - Both pages also ask "Ponytail: on, switch off?".

## Order of asks, one question at a time
1. Ask the author to open the project in the Unreal editor. The unreal MCP refused connections at the end of the last session. (This is the brief's own step.)
2. Show the C3-into-Unreal page and ask yes, no or change, and the Ponytail question. Build step 1 after a yes.
3. Show the generator page's question 1, then question 2 if the answer is (ii). Then ask the page's yes, no or change, with the flag in full, and the Ponytail question. Build after a yes.

A changed page needs a fresh yes.

## Step 1 facts
- Use the `pgen-unreal` skill (a project rule; this is the brief's own step).
- Proven route (2026-11-19): a 16-bit PNG through a Texture Patch modifier on Mesh Terrain, over MCP, accurate to 0.1 cm.
  - Sources: `Resources/Docs/Plan.md`, the backlog card `Resources/Docs/Kanban/backlog-unreal-import-2026-12-11.md`, and the spike level `Content/Spikes/HeightfieldImport`.
- The steps are in the archived card `m03-terrain-modelling-2026-11-11--heightfield-to-meshterrain`, under `Resources/Docs/_archive/`. The page's yes allows reading that card only.
- C3 is DEM rows 3600-4000 and columns 2800-3200, at 10 m cells. It loads with `load_dem()` and `window(z, "C3")` in `Tools/m03n/common.py`.

## Facts worth having
- **Python:** `Tools/.venv/Scripts/python.exe`. The DEM is 5000x5000 cells (50x50 km), all valid, 166-1167 m.
- **Real 4x4 km windows of the ridge** (columns 2800-3200; top row given), with the picture in `Tools/m03n/out/review/real_windows.png`:

  | Window | Top row |
  |---|---|
  | N3 | 1600 |
  | N2 | 2000 |
  | N | 2400 |
  | C5 | 2800 |
  | M | 3200 |
  | C3 | 3600 |
  | S | 4000 |
  | S2 | 4400 |

  By the builder's eye, not the author's: S2, C3, M and C5 are single north-south ridges; S has a double ridge; N, N2 and N3 are massif country.
- **Sending real windows through M03N's code:** `Tools/m03n/review/real_windows_set_2026_12_12.py` shows how to put real windows through M03N's measure and picture code.
- **Why copy real ground** (the session's answer to [q-f50fe1: "What is most likely to get us a usable result?"]): wherever forms were drawn by rules, they read as drawn.
  - Route C never solved its crest ("the stamped look comes from analytic primitives").
  - Three of M03N's four Seeds measure as flat planes meeting in sharp lines: curvature kurtosis 12.9-16.2, against 1.8-5.8 on real windows.

  This bears on (a) and (b) alike, and it is the weak point of (i).
- **Licence:** the Vicmap 10 m DEM is CC BY 4.0 (recorded in Plan.md). Copying real ground goes further than Scope.md's "sources are a guide". The generator page flags this in full.

## Uncommitted work from the last session
Nothing is committed. Commit only when the author asks.
- `.claude/go-ahead/`: `2026-12-12-gate-calibration.md` (approved and run), plus `2026-12-12-c3-into-unreal.md` and `2026-12-12-c3-valley.md` (not approved)
- `Resources/Docs/Handoff/m03n-adversarial-review-2026-12-12.md`, and this page
- `Tools/m03n/review/`: `review_checks_2026_12_12.py`, `real_windows_set_2026_12_12.py`, `verdicts_real_windows_2026_12_12.md`, `brief_*_r4.md`
- `Tools/m03n/out/review/` and `Tools/m03n/out/forms_gen/r4/` (the test set; `README.md` and `key.json` inside)

Other uncommitted files in the tree, such as `Tools/m03n/review/yardstick.md`, belong to other sessions. Ask before touching them.

## Brief-check, 2026-12-12
- **Trace:** 0 faults and 3 flags, each justified:
  - **Line 7, the review prompt:** two lines with no full stop. The quote is its whole first line; the second line points to the opening question, cited on line 6.
  - **Lines 22-23, the wish:** each sub-question quotes the part of the author's one-line wish it serves. The whole wish is quoted on line 18.
- **Review:** one, with nine faults, all fixed:
  - the plan was split into two pages;
  - "which generator" is asked first;
  - each page asks yes, no or change;
  - a, b and c are given in one shape;
  - the lineup counts and the chance of a false fail are stated;
  - the author rules on "similar to C3" and sees every Seed;
  - tries are given per answer;
  - the /btw line is reframed;
  - this brief's own steps are marked.
- **No second review**, per brief-check.
