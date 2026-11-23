# Handoff: finish the autopsy-fixes card before more relief work

Author's last message, verbatim (2026-11-21): "Stop here for now. I don't think we finished the autopsy ticket waves . We need to do that first in a new session"

## Standing author rulings (copied unchanged from `--procgen-relief`)

- Seed 42 only: "only need one seed for now - multiple seeds is for the final build" (2026-11-19).
- Approximate: "We cannot be so precise ... The window exists as a rough guide as to what kind of terrain we need to achieve." (2026-11-18); "this is starting to sound like we are heading into precision rather than approximtion and emulation" (2026-11-19).
- Base-step gate: "the first 4 passes needed to be verified first as that leads to the rest of the shape of everything else" (2026-11-20).
- Build what I describe: "c3's crest line in the zoomed picture looks like a low freq sine wave along a bearing with each peak of the wave hitting diff amplitudes and layered wioth additional contanst bump noise" (2026-11-20), then "I've asked you to iterate on the sine wave algorithm until it fits the current c3 swing with a tolerance of 10%" (2026-11-20, quoted from the autopsy).
- Sources: "Yes for this project and all others treat sources as a guide and idea. We do not have to be constrained by them" (2026-11-21).
- Test: "looks like C3 to the author; geology is a source of ideas, not a test" (autopsy proposal, approved 2026-11-21).

## The card

`Resources/Docs/Kanban/m03-terrain-modelling-2026-11-11--autopsy-fixes.md` (`in-progress`). Its header was restored on 2026-11-21 from Claude Code's file history (see its Build notes).

## State (my reading of its Build notes, not re-checked against the files)

Every row in the wave tables still says `todo`, but the 2026-11-21 Build notes record most of waves 1 and 2 as done.

| Task | Likely state | Where to check |
|---|---|---|
| 1.1-1.4, 1.6 | done as global rules | `~/.claude/CLAUDE.md` working-method; settings.json hook |
| 1.5 | done | `~/.claude/hooks/guard-images.cjs` |
| 1.7 | done | project `CLAUDE.md` Generation rules |
| 2.1, 2.2 | done (split applied, author approved) | M03 card, Plan.md, ProjectBrief, Scope |
| 2.3 | done as a rule | both CLAUDE.md files |
| 2.4, 2.5 | done | `PROTOTYPE-PROCESS.md`, `--procgen-relief` card opening |
| 2.6 | M05 card done; Plan.md part unknown | M05 card, Plan.md |
| 2.7 | rule done globally; the c3-features part is wave 3 (the dropped stray line read "done as a global rule; schema part in wave 3") | `c3-features.md` |
| Wave 3 (3.1-3.3) | not started | `Resources/Schemas/landforms/relief/c3-features.md`, `rows.md` |
| Follow-ups | author runs `/insights`, `/usage`, `/skill-doctor`, `/context`, `ponytail-review`; author approves the autopsy wording | autopsy in `Resources/Docs/Journal/m03-terrain-modelling-evidence.md` |

## Do

1. Check each wave 1 and 2 row against its file; set each `Status` to done (with the file) or say what is missing. One short table for the author.
2. Wave 3: one row per C3 form with (a) a marked-up C3 crop, (b) the model in words, (c) a side-by-side crop check; re-add the north-south face-width form (3.2); list the forms still visibly wrong on today's Seed 42, with crops (3.3). The card's test 4 needs the author to agree with that list.
3. Ask the author for the follow-up outputs and the autopsy-wording approval.
4. Card to `ready-to-test` when all three waves are in; the author sets `verified`.

## Relief work paused here (resume after the card)

- Generator card Build notes, parts 11 and 12: step 2 signed off; step 3 lobes removed; step 3 still fails strike and face width change; step 4 fails crest sharpness.
- Review page: "Relief steps review", https://claude.ai/artifact/MRjtRbnQoiPaR7ukbhmWst, rebuilt by `python -m relief.review`.
- Offered, not built: cache the 400-Seed gate bands on disk, keyed on the generator code, so a refresh takes about 5 s instead of about 5 min.
- Next relief step proposed: make the apron wide in the north and thin in the south, then find what turns the strike.
