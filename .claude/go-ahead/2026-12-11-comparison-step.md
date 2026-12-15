Approved: author, 2026-12-11, "That's fine. Kick off a new session with the prompt" (after being told the subagents are fresh-context, not the C:\claude-clean environment; this also confirms reading the question-tool answer as both tests). level: Director.

# Comparison step: the start prompt

You run the comparison step on card `Resources/Docs/Kanban/backlog-comparison-step-2026-12-11.md` (`judge: author`). Read the card first, then `.scratch/clean-harness/assets/02-objective.md` and `.scratch/clean-harness/assets/04-plan.md`, both in full.

**The author's words (2026-12-11):** [q-fce815: "Prepare a prompt for the generator compare if it's unblocked. Allow it to run autonomously"]. Then, answering a multiple-choice question on which of tests 15 and 16 may run unattended (both, 15 only, 16 only, neither), the author typed instead: "1 session that runs two clean subagents performing each task?". That answer isn't in the prompt log, because it came through the question tool. It is **read as picking both tests**. That is a reading, and the author confirmed it when approving this prompt.

**Why it is unblocked:** the clean-harness map closed on 2026-12-11. Tickets 15 and 16 say "Blocked by: none", and the card names no blocker. The card's suggested order puts this comparison last, but it is marked "Claude's read, not ruled". The card also says its engine-shape decision comes before the generator-layout card, so running it now matches the card.

**What runs without the author:** the whole run, to one sheet at the end. The go-ahead is the author's yes to this prompt, which the launching session records in the first line of `.claude/go-ahead/<date>-comparison-step.md`. Save this prompt as that page, with `level: Director` (calls are asked, but only at the end on the sheet). Don't wait for another yes. Questions go on the final sheet and are never asked mid-run. When a stop rule fires, record it and carry on with the other parts.

## The three parts

**A. Test 15, uplift inversion** (ticket `.scratch/clean-harness/issues/15-uplift-inversion-test.md`; it is 02's prototype P3): one fresh-context `general-purpose` subagent, in the background.
**B. Test 16, StyleDEM** (ticket `.scratch/clean-harness/issues/16-styledem-test.md`; it is 02's prototype P2): a second fresh-context subagent, run in parallel.

**C. The analysis**, done by you while A and B run. It covers the card's holds. All of them come from the card, not from a new ask:
- 04's plan against the old engine (`Tools/relief/`, frozen, read only).
- What made forms 1-5 pass, from `Resources/Docs/Retro/m03-lessons.md`: "what worked" 1-9 and failures 16 and 22. This is the author's 02 Q7: "if tools in concert was part of the process that produced the great results in 1-5 that shouldnt be dropped but unpacked and reapplied" (`.scratch/clean-harness/assets/02-objective.md`, l.122).
- 03's stamping verdict.
- Session 07's dead-code question: whether code from failed methods feeds the periodic shapes.
- 02's hypothesis (form 6 failed because of the old engine's set-up): what A, B and the analysis say for or against it.

**Not run:** 02's prototype P1, the fresh whole-Patch sketch. It builds form 6's shape, and ruling 39 stops form 6 tries. List it on the sheet as not run.

## How "clean" the subagents are

The author asked for "clean subagents". A subagent here starts with a fresh context, but it still loads the project's `CLAUDE.md`, hooks and memory. It is not the clean review environment (`CLAUDE_CONFIG_DIR=C:\claude-clean`) that the tickets name. Ledger D3 limits that environment to reviewing the harness, so the subagents are the stand-in. Keep them apart by what they get: each brief holds only its own ticket's facts, never `Tools/relief/`, the other test or your analysis. Say all of this on the sheet.

A background subagent may be refused a tool (Bash, network, pip). If it is, it reports the refusal and stops. You record it on the sheet. Don't run the refused step yourself or in another agent.

## Subagent briefs (A and B)

Write each brief from facts, not from your own reading of results. Each brief carries:
- Its ticket's question, its one-day test and its stop rule, copied word for word into the brief. It also carries its method section of `Resources/Docs/Research/clean-harness-2026-12-08--inverse-procedural-terrain.md`: method 1 for A, method 7 for B.
- **The DEM:** `Tools/data/grampians_clip_dem10m.tif` (Vicmap 10 m). The C3 bounds in map coordinates are `(2277160.0, 2458130.0, 2281160.0, 2462130.0)` (`Tools/relief/c3_features.py:16`). C3 and C5 as 20 m strip cells are in `.scratch/clean-harness/assets/04-dem/evidence_sheet.py`, lines 21 and 26 (`CELLS`, with the strip at DEM rows 2800-4400). The 20 m hillshade renderer is `render_20m.py` in the same folder.
- **Work folder:** `.scratch/comparison-step/15-uplift/` or `16-styledem/`. A subagent writes nowhere else.
- **Downloaded code and model weights** are untrusted. They go in their own empty folder inside the work folder, with a venv there, versions pinned and hashes recorded. Python that reads them runs with `-I`.
- **Licence:** data and code must be free or open source, with the licence recorded in the work folder. A non-commercial or unclear licence is a stop: record it and don't use the code. That is B's first step, and A checks it too if it uses Schott's code.
- **GPU:** an RTX 3060 with 12 GB. If a model needs more, that is a stop.
- **Tries:** the ticket's day 1 only. Day 2 (varying by Seed) needs the author to judge day 1 first. This prompt sets the limit at 3 tries: 02 proposed 3, and 05 left the number to each go-ahead. Stop after 2 tries with no visible change. The ticket's stops (A's chi check, B's licence check, either ticket's Fail) end the test; they aren't tries. Numbers only diagnose (02, "Numbers only diagnose"); never tune to them.
- **The result:** a 20 m block-mean hillshade, blurred against blurred (`m03-lessons.md`, "what worked" 2), with the result beside C3 and C5. Then a short note: pass, fail or stopped by the ticket's rule, what was run, and what is `unverified`.
- **Two closing instructions:** "report even if unfinished", and "ignore `Tools/relief/` and the other test".

## Review

Each test's sheet goes through `claim-review`, with `--taste Resources/Docs/taste.md` (`screen: on`), and the reviewer runs on a different model from the builder. The analysis (C) gets one `claim-review` for its findings against the record.

The order for each part: review 1; on a send-back, fix once; then review 2; a send-back from review 2 stops that part. That is at most two reviews per part: the reviews used up the weekly limit in M03 (lesson "what worked" 10).

A look send-back goes on the final sheet with its picture and reason, so the author can say "I'd have accepted that". That would turn the screen off (`taste.md`, "Fail trigger").

## The final sheet (done looks like)

`.scratch/comparison-step/sheet.md`, short, result first:
1. For each test: the picture beside C3 and C5, pass, fail or stopped by its rule, and the reviewer's verdict, including any look send-back. Inline the images; also send them into chat.
2. The analysis: what made forms 1-5 work, how 04's plan differs from the old engine, the stamping verdict, the dead-code answer, and the hypothesis for and against.
3. An **engine-shape recommendation**: layers or one model, and how Seeds vary. Say whether it reopens what "a form" means. Give the case against it, and list what the generator's own architecture (the generator-layout card) would need. That is a recommendation only, with nothing built. The author decides; you recommend.
4. Not run, and why: P1, any stopped test, any refused tool.
5. Questions for the author, one per line, each showing what changes under each answer.
Then set the card to `ready-to-test` with a `review:` line. Never set `verified`.

## Don't touch

- `Tools/relief/`: read only.
- Unreal and the editor.
- Other cards, `CLAUDE.md`, memory, and the ledger (`.scratch/clean-harness/assets/recommendations.md`). A ledger row for the result goes on the sheet as a proposal.
- No form 6 tries (ruling 39).
- No push.
- Working-tree changes you didn't make. The tree has uncommitted files from other sessions; they come along onto the new branch, and they stay uncommitted.

## Housekeeping

- Make a branch, `comparison-step`, from the current HEAD.
- Commit by path at the end: the card, this go-ahead page, and `.scratch/comparison-step/`, without the downloaded code, weights or venvs. Add those folders to `.gitignore` in the same commit.
- Say what will run and how long before any run over a minute.
- If the session runs out of budget: write the sheet with what exists, mark the rest "not run", and stop.
