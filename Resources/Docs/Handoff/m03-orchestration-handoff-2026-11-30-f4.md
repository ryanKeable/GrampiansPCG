# M03 orchestrator handoff: form 4 building (2026-11-30, third orchestrator)

**Summary.**
- The author ruled on form 3 (ruling 14): "Widen slope first (Recommended)". Form 4 (west-edge lowland) runs now, then the dip valleys are repeated.
- The cause check supports it, weakly. The Seeds that fail form 3 (101, 303) have the narrowest dip slopes, and on them the lowland edge reaches x 520-840 in the north, where C3 has none. Table in the plan doc, "Third orchestrator".
- Form 4 design: plan doc, "Form 4 design". Builder (opus) is running to `Tools/data/relief_out/f4_try1`.
- Next: data gate (haiku) and visual gate (fresh opus, 303 held out) on `f4_try1`. Then re-gate form 3's try 3 code, unchanged, on the form 4 output.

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

**Author's last message (verbatim):** "Widen slope first (Recommended)" (the answer to the form 3 question).

## Forms

| Rank | Form (reading #) | Status | Last run | D | V |
|---|---|---|---|---|---|
| 1 | E1 SE spur tips (13) | passed, `b3634e5` | `e1_m2_try3` | pass | pass |
| 2a | Floor stripes (5) | passed, `807c333` | `f2a_try1` | pass | pass |
| 2b | Creek on apron toe (6) | closed, no code, `72dda18` | `base_2a` | - | confirmed |
| 3 | Dip valleys (8) | escalated → ruling 14; try 3 uncommitted, repeat after form 4 | `f3_m2_try3` | pass (rulings 9, 12, 13) | fail (2 of 4) |
| 4 | West edge lowland (10, 7) | method 2 try 2 gating | `f4_m2_try2` | try3 raw FAIL (1 uncovered) | try3 FAIL: closed pits → method 2 (ruling 22) |
| 5 | E2 hill (11) | not started | | | |
| 6 | Summit and crest (2, 1) | not started | | | |
| 7 | Cliff (3) | not started | | | |
| 8 | Apron (4) | not started | | | |
| 9 | Benches (9) | not started | | | |

## Running agents
- Form 4 builder done: try 1 (quilt re-pick leak), try 2 (leak fixed), `f4_solo` (form 4 alone, ruling 18). Data gate on `f4_solo` done (FAIL, 3 uncovered rows: plan doc). Visual gate on `f4_solo` done (`m03-review-2026-11-30-f4-solo.md`). Builder try 3 done (agent a4f882270905b8044). Try 3 gates done (both FAIL; plan doc). Builder m2 try 2 done (agent a4f882270905b8044). Running on `f4_m2_try2`: haiku data gate (agent a1bc1b426bf272fbf) and opus reviewer (agent a7c2a874defa5f14f). Resume with SendMessage; do not restart.

## Uncommitted
- Form 3 try 3: `Tools/relief/macro.py`, `Tools/relief/generator.py`, `Tools/relief/tests/test_dip_valleys.py` (orchestrator's form 3 work; the form 4 builder now also edits macro.py).
- New: `Tools/relief/tests/dip_slope_width.py` (orchestrator).
- Plan doc, this doc, card files; `Tools/gen/out/score_test.json` and `GeminiReview/` (ask the author before touching).

## Next step
On the builder report: fresh haiku data gate + fresh opus reviewer on `f4_m2_try2`; pass → commit form 4 with `dip_valleys` default False, pin its hash, xfail the form 3 test at 202 (ruling 21); then re-gate form 3 on top. Rulings 14-23 are in the plan doc.
