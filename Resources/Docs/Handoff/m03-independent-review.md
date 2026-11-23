# Independent review: the M03 fresh-start brief (2026-11-23)

Saved unchanged from the independent Opus reviewer's report. It was judged against `m03-independent-review-brief.md`. Its test scripts and outputs are in `m03-independent-review/` beside this file (copied from the session scratchpad).

**Verdict: yes, if four things are added.** (1) Test the score before any search. (2) Map each of C3's forms to the stage that makes it. (3) The AI checks every batch form by form, with pictures, before the author sees it. (4) A stop rule that changes a stage, not just the dials. The staged-geology core works: in my test, stages 1+4 made an east-facing cuesta in about 2 minutes on the second dial setting I tried. The weak part is the score. As written, an unattended search will make terrain that scores well and still looks wrong, which is the same RC1/RC7 trap again.

## Failure points, ranked

| # | Breaks need | Evidence | Smallest fix (stays unattended) |
|---|---|---|---|
| 1 | 2, 4 (and 1) | **No tested score separates bad from good.** Whole-window stats (scratchpad `assess_score.json`): procgen part 10 scores 0.93 and ridges iter 10 scores 1.23. Both sit inside the real windows' range of 0.84 to 1.31. The directional set also fails: ridges 1.04 and a plain tilted plane 0.97 are inside the range. I also ran the form measures (`forms.numbers()`) on C2 to C6 (`review/forms_on_windows.py`). The crests of C4, C5 and C6 *rise* to the south (-87, -37, -64 m/km), just like procgen part 10 (-89). Ridges iter 10 matches C3's direction signs (fall +64, cliff N/S 1.49, face wider north) better than C2, C5 or C6 do. So the form measures separate C3 from all other terrain, real windows included. They don't separate good from bad. | Split the score. Texture stats are scaled by the C2-C6 spread. A short C3-layout part comes from `c3-features.md`: east face steeper than west, crest falls south, cliff stronger in the north, floor share. Pick terms because C3 has the form, never because they catch old failures (that is the RC7 mechanism). Keep 2 of the old failed fields back as a held-out test. |
| 2 | 2 | **Some C3 forms have no stage that makes them.** The flat floor (21 % of C3), the trunk river that enters from outside and meanders, and the tors. A detachment-limited stream-power eroder (Fastscape) does not deposit sediment, so it makes no floor. The brief has no inflow at the edges. Stream-power models don't meander. This is known model behaviour; my runs showed no floor belt in the picture, but I did not measure the floor share. | Add a 12-form → stage table before building. Add a deposition stage (Landlab SPACE or a fill step) and an inflow node at the north/east edge. Have stage 3's joints cut tors at the cliff top. |
| 3 | 1, 2, 4 | **The per-form picture check (autopsy P11, the deepest cause) is gone.** The author gets 20 hillshades and has to find the faults by eye again; that took about 12 picture reviews last time. | SUMMARY.md opens with the best result next to C3, plus the forms overview marked by the AI (reuse `forms.py` `overview`/`schema_map`). Scores come second. |
| 4 | 1, 3 | **No rule for when the search settles on the wrong shape, and steps per run depend on K.** My test with K=1.5e-6 left an uncut plateau after 1200 steps, which is the old "flat top" failure. K=1e-5 grew a cuesta in the same 1200 steps. Also, "stage 1 gives the cuesta on its own" is impossible: a hardness field has no shape until erosion runs. | Add a per-run guard: if the start surface is still mostly uncut, give it the worst score. Outer rule: if the top 20 miss the same form for 2 batches, the agent changes that form's stage, logs it and reruns, without stopping for the author. Reword the stage-1 task to "stage 1 + fixed stage 4". |
| 5 | 5 | **How a recipe gets from the editor to Mesh Terrain is not decided.** The import is proven (card verified). Running Landlab inside UE's own Python is `unverified`, and a C++ port is large. | M03b: the recipe is a data asset holding the Seed and dials. An editor utility calls the venv Python as an outside process, then imports through the proven Texture Patch route. This is editor-only, so it meets the hard constraint. |

**Tests I ran, and their output:**
- **Landlab timing re-run:** D8 + Fastscape takes 79 ms/step at 400×400. MFD is refused at setup by Fastscape, StreamPowerEroder and SpaceLargeScale. The PriorityFlood router takes 2911 ms/step, so avoid it.
- **Cuesta test** (`review/cuesta_test.py`: west dip 10°, hard/soft ratio 30, 1200 steps, about 108 s per run). With K=1e-5: east-facing slope 24.2° against west-facing 18.1°. Crest cells are 44 % hard rock against 25 % overall, so the cause check works. With K=1.5e-6: relief barely cut and no valleys in the picture; crest cells 28 % hard against 22 %.
- **Two invalid runs:** my first two cuesta runs had a bug in my own script (the K field was never set), so I threw them away.

## The open suggestions

| Suggestion | Verdict | Why |
|---|---|---|
| 1, 2: D8 on a 10 m grid | Helps | MFD refusal reconfirmed. D8 branched on 10 m in my run. The dip-slope valleys still form a near-parallel comb, so watch for that. |
| 3a: slope by aspect | Helps | It picks out the cuesta (24 against 18°). |
| 3b: form measures in the score | Helps only as C3-layout terms | The crest tracer assumes C3's layout, and real windows score as "wrong" on it (failure 1). |
| 4: test the score first | Helps; most important | Its claim that "form measures separated all of them" is not in its own json, and my run contradicts it. Fixing the score until 4-5 old failures rank last repeats RC7 unless some are held out. The cause check helps: it told my two runs apart. |
| 5: timing | Helps, roughly right | About 1.8 min per 1200-step run. 300 runs on 24 cores in about 25-30 min (`unverified` scaling). Step count varies with K. |

## Working rules

**ProjectBrief AI tenets**
- **"Confer at all times over ambiguity":** change to "ask only about picture-visible forks; decide and log the rest". Evidence: 152 questions, 66 % answered with the AI's own pick (RC3).
- **Readable/explained simply:** keep.
- **Self fact-check:** keep (need 4).
- **Matt Pocock grilling for all planning:** change to "grill at milestone start or when the route changes". Evidence: Y5, a 22-question grill.
- **Opus plans / smaller models execute:** keep, but shape-judging stays on the planning model. A sonnet agent dropped the face-width row (autopsy line 188).
- **CI planning for the editor:** keep.
- **GitNexus:** keep; no evidence either way.
- **Single-purpose tasks:** change to "one session per sub-goal". Evidence: 16 handoffs and 15-16 compactions (RC5).
- **Critical thinking:** keep, and add "common route first" (RC6).

**Global CLAUDE.md**
- **Ask-only-visible / decide-and-log (and the hook):** keep. The hook text matches; checked.
- **"Vague request: propose and ask":** keep for planning only. Don't apply it inside unattended runs.
- **Build what's described:** keep (RC2).
- **Picture is the pass:** keep. It fits the brief if "the score ranks, the picture passes the batch".
- **Stall rule:** keep. For search, define it as "N batches, no score gain and no visible change".
- **Common route first:** keep. The brief picks family 5 again, but my test shows the staged version is fast enough, so time-box it.
- **Check a cause:** keep; it worked in my test.
- **Standing rulings travel:** keep. The M03 card quotes only 2 of the 4 rulings verbatim.
- **Image guard (40 reads, small Visuals JPEGs exempt):** keep. A subagent was blocked from `overview.jpg` because the parent session had already viewed it, so add a subagent exemption.

**Project CLAUDE.md**
- **"Pass picture = results next to C3; scores only rank":** keep. It is the right reconciliation with the brief.
- **Seed 42 only:** keep for looks. Score ranking may use 2-3 Seeds, because the start-surface research says layout varies by Seed (`unverified` need).
- **Approximate rule, check-your-work, one editor agent, look-and-feel stays ready-to-test:** keep.

## Definition of done

- **Change ProjectBrief's "AAA ... 60 fps"** to point at Scope.md. "AAA" can't be checked; Scope makes it checkable (Nanite/Lumen + 60 fps average / 45 fps 1 % lows at 1440p + author sign-off on Review shots). Keep that.
- **Fix two stale Scope.md lines:** line 13 (the "landform schema" ranges plus held-out window, i.e. the old box-statistic trap) and line 8 (the "10 km²" flag; ProjectBrief now says 4×4).
- **Add for terrain:** "the 12 C3 forms in `c3-features.md` each visible in the side-by-side, then author sign-off". That makes need 2 checkable.

## Read / not read

- **Read in full:** the review brief; the fresh-start brief; the autopsy (`m03-terrain-modelling-evidence.md`); ProjectBrief.md; Scope.md; global and project CLAUDE.md; `assess_score.py`/`.json`; `time_landlab.py`; `m03-forms/numbers.json`.
- **Partial:**
  - `settings.json`, lines 1-150 (includes UserPromptSubmit)
  - `guard-images.cjs`, grep only
  - M03 card, lines 1-40
  - `c3-features.md`, lines 1-80 of 235
  - `forms.py`, lines 1-66 and 218-239
  - `steps.py`, lines 18-70
  - `landforms/c3.py`, lines 1-45
  - `m03-terrain-approaches.md`, lines 1-30
  - procgen-relief-methods research, lines 1-25
  - landscape-evolution-models research, lines 1-25 plus grep
  - start-surface research, grep only
- **Pictures:** `schema_map.jpg` viewed. `overview.jpg` not viewed (the hook blocked it).
- **Not read:** Plan.md; the other ~35 research docs; verified cards beyond their `status:` lines, including the heightfield-to-meshterrain Build notes (so "import proven" rests on the brief and the autopsy); other Visuals; the rest of `Tools/`; transcripts.
- **Scratch files:** originally in the session scratchpad `review\` (`forms_on_windows.py`/`.json`, `cuesta_test.py`, `cuesta_k1e-05.jpg`, `time_landlab.out`); copied to `m03-independent-review/`. No repo file was changed.
