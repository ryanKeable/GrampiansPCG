# Handoff: build the approved relief methods into the generator (M03a)

Author's last message, verbatim (2026-11-22): "Approved. Continue with M03a in a new session"

## Standing author rulings (copied unchanged from `--procgen-relief`)

- Seed 42 only: "only need one seed for now - multiple seeds is for the final build" (2026-11-19).
- Approximate: "We cannot be so precise ... The window exists as a rough guide as to what kind of terrain we need to achieve." (2026-11-18); "this is starting to sound like we are heading into precision rather than approximtion and emulation" (2026-11-19).
- Base-step gate: "the first 4 passes needed to be verified first as that leads to the rest of the shape of everything else" (2026-11-20).
- Build what I describe: "c3's crest line in the zoomed picture looks like a low freq sine wave along a bearing with each peak of the wave hitting diff amplitudes and layered wioth additional contanst bump noise" (2026-11-20), then "I've asked you to iterate on the sine wave algorithm until it fits the current c3 swing with a tolerance of 10%" (2026-11-20, quoted from the autopsy).
- Sources: "Yes for this project and all others treat sources as a guide and idea. We do not have to be constrained by them" (2026-11-21).
- Test: "looks like C3 to the author; geology is a source of ideas, not a test" (autopsy proposal, approved 2026-11-21).
- Plan before building: "The phrase measure twice build once holds value here. No point wasting build time on methods that may fail." (2026-11-22)
- Outcome: "The ultimate outcome is to have the ability to tweak dials in the editor or set different seeds to generate terrain landscapes that fit the profile without being put copies of C3 - for instance, the ridge line could be in the east and bearing on a different angle in another seed but the flow on steps would still generate appropriate terrain" (2026-11-22)
- Mirrored layout: "1 B - it would hold the assumption that the tectonic folding came from forces in the opposite direction. A plausible hypothesis to generate from. If A gets us there sooner that's fine but b needs to be added to the backlog" (2026-11-22)

## The card

`Resources/Docs/Kanban/m03-terrain-modelling-2026-11-11--procgen-relief--generator.md` (now unpaused; set it `in-progress` when you start). Parent: `--procgen-relief`. Plan, approved 2026-11-22: `Resources/Docs/Explainers/m03-relief-methods-plan.md`. Read the plan's table and "Build order" first. The methods-plan card (`--methods-plan`) is `ready-to-test` and is done; don't reopen its decisions (Q1-Q6 and form 9 = method A).

## Where things stand

- `Tools/relief/generator.py` and `erosion.py` are unchanged since step 3 paused (step 3: 12 of 14 rules; `pytest relief` 56 passed, 4 failed at part 12).
- Each approved method exists as a throwaway sketch in `Tools/relief/sketches/` that swaps generator functions: `s1_crest.py` (`zones_eased`), `s3_cliff.py` (`zones_cap`, 38 deg face), `s4_tors.py` (`domes`, `zone_detail_domes`), `s10_spur.py`, `s11_upland.py`, `s9_dendry.py` (method A; `round2` values), `s8_gullies.py` (`stripes`). Port the method, not the sketch code: sketches have placeholders and a north-end spur start.
- Harness: `Tools/relief/sketches/common.py` `sheet()` draws C3 | Seed 42 now | C3 preset | moved layout (bearing 30 deg, crest x 1100 m). Reuse it for the two review pictures (Q2).
- Known gaps to fix at build (from the plan): tors too round and regular (move to the face, vary size); gully bend near the trunk; dip valleys softer than C3; north cliff no stronger than south (1.25 against 2.9); south face 894 m against 642 m after the crest ease.

## Do

1. Order is the plan's build order. Steps 1-2 changes first: form 1 crest ease (min relief) and Seed-drawn swings with C3's tips only in a **C3 preset**; form 3 cap floor and 38 deg face. Re-check steps 1-4 on **both** pictures (C3 preset beside C3; moved layout), then get the author's sign-off per step before step 5 (base-step gate).
2. Then step 5: forms 4, 9 (method A), 10, 11 in the ridge frame; the upland, hill and spur positions become Seed-drawn. Then the gully filter after erosion (form 8). Forms 6, 7 and 12 stay with the erosion card.
3. No method may place a form by C3 coordinates; C3 values live only in the C3 preset. You decide how the preset is held (logged in Build notes).
4. Announce runs over about a minute. Two rounds with no visible change: stop, say "stalled", propose another method. Seed 42 only.
5. Each step: show the picture in chat, map the author's words to features, wait for sign-off. Finishing: Build notes, `ready-to-test`; never `verified` unless asked.
