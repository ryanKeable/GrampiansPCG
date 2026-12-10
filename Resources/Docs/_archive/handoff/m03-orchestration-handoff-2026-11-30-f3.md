# M03 orchestrator handoff: form 3 escalated (2026-11-30, second orchestrator)

**Summary.**
- **Route:** the orchestrator plans the work, briefs subagents and has every result reviewed by a fresh reviewer. The author is asked only at a milestone end or when something is escalated. The rules are in [`Tools/relief/VALIDATION.md`](../../../Tools/relief/VALIDATION.md); the full log, rulings 1-13 and the milestone-summary items are in [`m03-orchestration-plan-2026-11-30.md`](m03-orchestration-plan-2026-11-30.md).
- **Done and committed:** reading, census, form_bands, E1 (`b3634e5`) and form 2a (`807c333`). Form 2b closed with no code change (`72dda18`).
- **Form 3 (dip valleys) is escalated to the author and waiting for a ruling.** Method 1 stalled and method 2 used all 3 tries. In try 3 (`f3_m2_try3`), 42 and 202 pass, 101 fails, and held-out 303 fails: few shallow valleys, none in the south. The data gate passes under rulings 9, 12 and 13.
- **The question put to the author** is how form 3 should go forward:
  - (1) **Widen the slope first** (recommended): run form 4, the west-edge lowland, now, then repeat the valleys. The first step checks the cause: does the dip slope's width predict which Seeds pass?
  - (2) **Accept 2 of 4 now:** commit try 3 and list 101 and 303 in the milestone summary.
  - The author had not answered at handoff.
- **Unverified cause:** on 101 and 303 the dip slope is narrow, because lowland fills the west third of the C3 box.

**Standing author rulings:** the block in `Tools/relief/VALIDATION.md`, copied unchanged into every handoff. Also the author, 2026-11-28: "fix only by-eye faults; C3 numbers are a guide".

**Goal (verbatim):** "produce terrain generation tools that work in concert to generalise seeded replicatation the type of mountain ranges and valleys and overall geological formations that are present in c3 and its neightbour cells where they influence c3".

**Author's last message (verbatim):** "handoff and spawn a new session to continue following the same orchestration rules we began this session one"

## Rules carried from the first orchestrator's brief
- "The author must not make granular judgements or changes." Go back to the author only at a milestone end or on escalation (VALIDATION §4-5).
- "Share this checkout. Other sessions' uncommitted work is in it (listed in the handoff); ask the author before touching `GeminiReview/` or `Tools/gen/out/score_test.json`."
- "Agents never commit. You commit each passed form by explicit path, never `git add -A`."
- "Seed 42 is for tuning, 101 and 202 are shown every run, and 303 is held out for the reviewer." Never give the builder 303's faults.
- "Keep the card and a handoff doc current at each phase end (VALIDATION §6)."
- Per method: at most 3 tuning runs per try and 3 tries. Stall = 2 tries with no visible change. Escalate to the author when 2 methods are used up or stalled.
- Every form goes through two gates:
  - data gate: a haiku runner, using `Handoff/m03-gate-2026-11-30-f3-m2-try3-data.md` as the template;
  - visual gate: a fresh opus reviewer, 303 held out, using `Handoff/m03-review-2026-11-30-f3-m2-try3.md` as the template.
  The opus brief needs an `Owns:` line, or a hook blocks the spawn.
- Python: `Tools/.venv/Scripts/python.exe`, run from `Tools/`.
- Commit trailer: `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`.

## Form 3 state (uncommitted, in the working tree)
- Files:
  - `Tools/relief/macro.py`: the `dip_valleys` dial (default True), `_dip_valley_axes`, `_dip_valleys`, `_dip_pick`, the try 3 constants;
  - `Tools/relief/generator.py`: `hybrid_parts`, with the second quilt pick blended by `dip_pick` and a 56→67 m soft cut ceiling;
  - `Tools/relief/tests/test_dip_valleys.py`: 12 tests. The reviewer found `test_each_valley_is_cut_all_along` is a continuity check only: "cut" means 5 m deep, it runs on the macro, and one valley may be missing. Tighten it to a depth check, and clean out the unused `w` and `th`.
- `dip_valleys=False` reproduces the pinned hash `a2999914…`.
- With the valleys on, Seed 42 hashes `c236f78a82ef6b73689b43d8ceb714ba20154a2d840af089ffc1a5e230ef4170`. Repin `test_decouple.PINNED_PNG` when form 3 is committed.
- On commit, update the `ARCHITECTURE.md` rows, each marked "needs author sign-off":
  - §2.1 West gullies → dip valleys;
  - §2, the second quilt pick;
  - seed stream 15.
- On option 1, check first whether the 101 and 303 dip slopes are much narrower than 42 and 202, measured on `f3_m2_try3`. If width doesn't predict which Seeds pass, stop and report to the author.

## Remaining ranked forms
4 west edge lowland (10), 5 E2 hill (11), 6 summit and crest (2, 1), 7 cliff (3), 8 apron (4, with the floor bearing and toe line), 9 benches (9). Then the milestone end:
- an opus reviewer on C3 | 42 | 101 | 202 | 303;
- Build notes on the card, which is set to `ready-to-test`, never `verified`;
- one sheet and 10 lines to the author, carrying the plan doc's milestone-summary items.

## Running agents
None. Builder, gates and reviewers are all finished.

## Uncommitted files not from form 3
The card files, `Tools/gen/out/score_test.json`, `GeminiReview/` (ask before touching), the plan doc, and the form 3 gate and review docs in this folder. Other sessions' untracked docs are listed in git status.
