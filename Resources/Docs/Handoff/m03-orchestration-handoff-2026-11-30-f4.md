# M03 orchestrator handoff: form 4 building (2026-11-30, third orchestrator) (superseded by m03-orchestration-handoff-2026-12-02.md)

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
| 3 | Dip valleys (8) | passed (ruling 29), on by default | `f3_m3_try6` | near-misses in quilt noise | pass (202 groove, 42 faint south logged) |
| 4 | West edge lowland (10, 7) | passed, `ea80b6a` (ruling 24) | `f4_m2_try2` | 4 dip-slope rows → form 3 | pass |
| 5 | E2 hill (11) | not started | | | |
| 6 | Summit and crest (2, 1) | not started | | | |
| 7 | Cliff (3) | not started | | | |
| 8 | Apron (4) | not started | | | |
| 9 | Benches (9) | not started | | | |

## Running agents
Form 3 re-gate on `f3_on_f4` done (data FAIL, visual borderline pass; ruling 25). Try 4 gated: data FAIL, visual borderline pass, too regular (ruling 26). Try 5 failed visual (42 gash and ribbon; clean-edged valleys, unlike C3's soft blotchy ones). Ruling 28: try 6 = method 3, "textured valleys" (soft cross-section, quilt pick keyed to valley geometry). None running. Form 3 passed on try 6 (ruling 29) and is committed. Fail → form 3 escalated at milestone end; go on to form 5.

## Uncommitted
- Card files, `Tools/gen/out/score_test.json` and `GeminiReview/` (ask the author before touching), and other sessions' untracked docs.

## Next step
Form 5 (E2 hill, reading 11): write its design into the plan doc, brief a fresh opus builder, then run the two gates. Rulings 14-29 and the milestone-sheet items are in the plan doc. Dead code to clear later: `dip_pick`, the foot ramp, `DIP_PICK_FOOT_M`.
