# M03 orchestrator handoff: form 5 next (2026-12-02, fourth orchestrator)

**Summary.**
- Forms 1-4 have passed and are committed; the last commit is `c70d81a`, form 3. Form 3 dip valleys are on by default.
- Next is form 5, E2 hill (reading 11). Then form 6, summit and crest (2 and 1, with crest position per ruling 17). Then form 7 cliff (3), form 8 apron (4), and form 9 benches (9). Then the milestone end.
- Nothing is running, and no agent needs resuming.
- The rulings log, every gate result and the milestone-sheet items are in `m03-orchestration-plan-2026-11-30.md`: rulings 1-29, with the latest at the bottom.
- The forms table and history are in `m03-orchestration-handoff-2026-11-30-f4.md`; this doc replaces it as the live handoff.

**Standing author rulings:** the block in `Tools/relief/VALIDATION.md`, copied unchanged:

> "looks like C3 to the author; geology is a source of ideas, not a test" (2026-11-21)
>
> "I asked for the independent review because I feel like this project needed a fresh start ... purge your notions that this project is working as intended or is close." (2026-11-23)
>
> "i dont want to have to keep babysitting the approach ... I want to have trust that the processes can match the brief." (2026-11-23)
>
> "all am i asking is you to take all information on board in your decision making process. I don't know if the information or the method is right, I only know that the output is slow to generate and too often incorrect or missing detail" (2026-11-23)
>
> "we should always be independently reviewing anything that requires validation" (2026-11-23)
>
> "this is being way to fiddly trying to exactly match c3. the only issue i see by eye is the ravine: its too straight in bearing and not squigly enough along its shape" (2026-11-28)
>
> "there is one rounded hill, the other slopes are part of ranges in neighbouring cells. you need to visually inspect the neighbouring cells to build a picture of what these ranges are" (2026-11-30)
>
> "remember that c3 is by default blurred because of how it reads the data, we can only compare blurred vs blurred visually and with data, but the raw numbers preblur should be acceptable for export" (2026-11-30)
>
> "I should not be required to make granular judgements and changes." (2026-11-30)

**Author's last message (verbatim):** "handoff for a new sessions following the same rules"

## Goal and done (unchanged from the third orchestrator's brief)
- Goal (verbatim): "produce terrain generation tools that work in concert to generalise seeded replicatation the type of mountain ranges and valleys and overall geological formations that are present in c3 and its neightbour cells where they influence c3".
- Done means:
  - every ranked form is passed or escalated;
  - the milestone-end opus review of C3 | 42 | 101 | 202 | 303 is done;
  - Build notes are on the card `Resources/Docs/Kanban/m03-terrain-modelling-2026-11-11--grampians-generator.md` and it is set to `status: ready-to-test` (never `verified`);
  - the author gets one picture sheet plus 10 lines, which include the milestone-sheet items from the plan doc.
- Go back to the author only at the milestone end or on escalation. "The author must not make granular judgements or changes."

## Rules (the same as every orchestrator before)
- **Read first:** `Tools/relief/ARCHITECTURE.md` (layer contracts and gates); the plan doc (rulings); the M03 brief `m03-fresh-start-brief.md`; `Tools/relief/VALIDATION.md`.
- **Per form:**
  1. Write the design into the plan doc.
  2. Brief a builder subagent. An opus brief needs an `Owns:` line, alone at the start of a line, or a hook blocks the spawn. The brief carries form targets only.
  3. Run two fresh gates on the run folder:
     - a **haiku data gate**: D1 fast pytest, D2 decouple, pinned hash and form tests, D3 frozen rows vs base_2a, D4/D5 boxes, D6 contours, D7 determinism, east diff, pits, width. Template: `m03-gate-2026-12-02-f3-try6-data.md`;
     - a **fresh opus visual gate**: 4 criteria, 20 m block-mean hillshade at 315°/45°, ×2 crops, blurred vs blurred, with by-eye notes written before the numbers. Template: `m03-review-2026-12-02-f3-try6.md`.
  4. Rule in the plan doc. On a pass, commit.
- **Seeds:** 42 is for tuning; 101 and 202 are shown on every run; **303 is held out for the reviewer.** Never give the builder 303's faults or numbers.
- **The picture is the pass.** The author's standard: "fix only by-eye faults; C3 numbers are a guide" (2026-11-28). Data rows that flip with quilt noise across tries are logged as near-misses (rulings 13, 21, 24, 27, 29).
- **Budget:** per method, at most 3 tuning runs per try and 3 tries. Stall = 2 tries with no visible change. When 2 methods are used up or stalled, escalate (the form goes to the milestone sheet, and the next form proceeds).
- **On a pass:**
  - flip any new default;
  - repin `PINNED_PNG` in `relief/tests/test_decouple.py` to the new Seed 42 `heightfield_16bit.png` sha256;
  - run `pytest relief -m fast` plus the touched form test files;
  - update the `ARCHITECTURE.md` rows, each marked "needs author sign-off";
  - commit by explicit path.
- **Commits:** agents never commit. The orchestrator commits by explicit path, never `git add -A`. Trailer: `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`.
- **Shared checkout:** ask the author before touching `GeminiReview/` or `Tools/gen/out/score_test.json`. Leave other sessions' untracked docs alone.
- **Python:** `Tools/.venv/Scripts/python.exe`, run from `Tools/`. Generator runs: `python -m relief.run <folder> <overrides> --seeds 42 101 202 303`. Running `relief/run.py` directly fails.
- **Keep current at each phase end:** the plan doc (rulings, gate results) and this handoff (forms table, running agents with ids to resume via SendMessage, and the next step).

## Forms
| Rank | Form (reading #) | Status | Commit / last run |
|---|---|---|---|
| 1 | E1 SE spur tips (13) | passed | `b3634e5` / `e1_m2_try3` |
| 2a | Floor stripes (5) | passed | `807c333` / `f2a_try1` |
| 2b | Creek on apron toe (6) | closed, no code | `72dda18` |
| 3 | Dip valleys (8) | passed, ruling 29 | `c70d81a` / `f3_m3_try6` |
| 4 | West edge lowland (10, 7) | passed, ruling 24 | `ea80b6a` / `f4_m2_try2` |
| — | Layer replan: local quilt pick | passed, ruling 31 | `quilt_try1` |
| 5 | E2 hill (11) | **resuming on the new quilt** (design in the plan doc) | `f5_try1` (old quilt, not gated) |
| 6 | Summit and crest (2, 1) | not started | includes crest position (ruling 17) |
| 7 | Cliff (3) | not started | |
| 8 | Apron (4) | not started | |
| 9 | Benches (9) | not started | |

The form ranking and readings come from `m03-census-2026-11-30.md` (the census of `base_1130`). The current default output is `Tools/data/relief_out/quilt_try1`, with Seed 42 hash `10d5d4f1…` (ruling 31).

## Lessons from form 3 (to carry forward)
- **The quilt is chaotic.** Any change to the macro re-picks 4 m detail across the Patch, so pits and borderline D3 rows shuffle. Do not chase them by dial tuning. Judge by eye; a visible pit is a fault.
- **C3's soft, blotchy look is shape at 100-300 m, not 4 m detail.** A cause check showed that a valley-keyed quilt pick changed wall texture by under 1 %. Soft profiles, tapers and edge-width fields worked.
- **Analytic V cuts read as ruled grooves.** Varying their dials swapped one fault for another (try 4 came out too even, try 5 came out as slashes). Change the shape, not the dials.
- **Resuming the same builder across tries saved context.** The gates must always be fresh agents.

## Milestone-sheet items so far (details in the plan doc)
- 101's blank west lowland;
- the 6-7 m pits;
- accepted near-misses: rulings 13, 21, 24, 27 and 29;
- ruling 17's missing south strip on 202 and 303;
- 202's paler dip slope;
- dip-slope relief at 55-84 % of C3's at 240 m;
- ruling 31: the quilt's even fine mottle on the scarp face and dip slope (one quilt-roughness pass after form 9), 101's scarp ledge, the SE spur box number, 202's 72.9 m cut;
- form 3: 202's clean north groove, 42's faint south, valleys fainter than C3's, and 42's lowland box failing at 20, 60 and 120 m.

## Running agents
- **Ruling 30 (2026-12-02): the layers are replanned before form 5.** Plan: `m03-layer-plan-2026-12-02.md` (a local quilt pick; quilt unfrozen).
- The layer-plan review is done: PASS WITH FIXES. Its fixes are in plan §7, and L1's script (`tests/quilt_locality.py`) was fixed by the orchestrator.
- Quilt builder (opus), agent id `ab907c6cc955a8d2f`: quilt_try1 done (report in layer plan §9; code uncommitted). Resume it with SendMessage for try 2; do not restart it.
- L1 baseline done: `Tools/data/relief_out/quilt_baseline/locality.json` (old quilt moves 25-86 m beyond 1.5 km).
- Gates on quilt_try1 done (data `a0b811dfc0f1e29b0`, visual `a679fe39a891b97d0`, both finished): **ruling 31, pass with near-misses**. Committed; default output is `Tools/data/relief_out/quilt_try1` (Seed 42 `10d5d4f1…`), `east_hill` off until form 5 passes.
- Stray nested folders to delete after the gates: `Tools/data/relief_out/data/relief_out/`.
- The form 5 builder (`a462666e3b7f5eac2`) was stopped after 2 of its 3 runs (`f5_try1`, not gated). Its code is uncommitted in the tree. It resumes after the quilt change, without the hill pick.
- Orchestrator: the fourth, session local_721faebe.
- Next: resume form 5 builder `a462666e3b7f5eac2` (SendMessage) on the new quilt: drop the hill pick, turn `east_hill` on only in its runs, fix the hill's 0.29 m leak west of the valley, compare outside the zone with `quilt_try1`.

## Uncommitted
- Card files, `Tools/gen/out/score_test.json` and `GeminiReview/` (ask the author), and other sessions' untracked docs. All are left alone.

## Next step
Form 5 (E2 hill, reading 11):
1. Read the census reading 11 and C3's E2 hill with its neighbour cells. The author's ruling of 2026-11-30: "there is one rounded hill, the other slopes are part of ranges in neighbouring cells."
2. Write the form 5 design into the plan doc.
3. Brief a fresh opus builder to `Tools/data/relief_out/f5_try1`.
4. Run both gates and rule.
- Dead code to clear when convenient: `dip_pick` in `macro_parts`, `_dip_pick`'s foot ramp, `DIP_PICK_FOOT_M` and the test that checks them. `_dip_pick` itself is still used by form 4.
