# M03 round 6: reconciled fix list for a new session (2026-11-24)

**Summary.** This file combines four sources into one ordered list of fixes for the Grampians generator:
- the gen prompt the author was given;
- the external review of `generator.py`, `macro.py` and `quilt.py`;
- the two opus reviews of the other files (logged on the card);
- what round 5 taught.

Each task gives its source, a verdict and the check that proves it. The verdict is one of: confirmed (re-checked in code), stale (about round-5 code that was reverted), conflicting (clashes with another source or rule) or unverified. Nothing here is built. The code is at round 4b: round 4 plus the soft thalweg edge clamp. Nothing is committed. The suggested order is:
1. fix the yardstick (the scores and measures);
2. fix the rills;
3. lobes, then the west slope;
4. the scarp, judged by picture;
5. breaching closed hollows;
6. cleanup.

The yardstick goes first. Three of the prompt's regression tests use measures that the reviews found broken or unmeasured. The prompt's six fixes are not all valid at face value. Two were written against round 5 and one rests on a dial value that is wrong. Each one is marked below.

Card: `Resources/Docs/Kanban/m03-terrain-modelling-2026-11-11--grampians-generator.md` (`status: in-progress`).

**Standing author rulings** (copied unchanged from the card):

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
> "yes and please add this context to the global calude rules" (2026-11-23, agreeing to the narrowed form now in ~/.claude/CLAUDE.md, "The builder doesn't grade its own test")

**Author's last message, verbatim:** "but this has not had a full review of the code. Everything needs to be reconciled and noted as tasks for fixing to be taking to a new session"

**Author on round 5, verbatim:** "jeez this is worse than the previous version"

## Where things stand (round 4b)

| Measure | Seed 42 | Seed 101 | Seed 202 | Seed 303 | C3 |
|---|---|---|---|---|---|
| check_field total | 1.51 | 1.49 | 1.94 | 1.46 | — |
| Share of ground over 40° | 0.029 | 0.031 | 0.027 | 0.023 | 0.023 |
| Thalweg run on the edge cap (m) | 270 | 100 | 330 | 40 | — |

pytest: 11 passed. Code: `Tools/relief/generator.py` (`hybrid`), `macro.py` and `quilt.py`. Output: `Tools/data/relief_out/grampians/seed_*/`. Run from `Tools/` with `Tools/.venv/Scripts/python.exe`.

## Lessons from round 5 (keep)

- A short, sharp wall moved the Seeds away from C3. C3's scarp is a rough cliff zone a few hundred metres across, not a 34 m wall.
- Noise added along the ravine shoulders read as a serrated band.
- Filling every closed hollow on the export left visible flat pans.
- Changing several forms at once made it impossible to tell which one hurt. Change one form per run and compare the pictures.

## Guards in the gen prompt, reconciled

| Guard | Verdict | What to do |
|---|---|---|
| Do not modify `quilt.py` | Conflicting, can be met | The `(seed, 11)` stream collision (task 2.3) gets fixed on the macro side. The new stream number changes the west gully pattern, so the west gullies must be judged by picture again. |
| No flat-pan depression filling | Agreed | Round 5 proved it. Breach only (task 5). |
| No noise under 150 m in `macro.py` or post-quilt | Conflicting | Round 4 forms the author asked for already sit under 150 m: apron steps (45 m), the creek (4–7 m) and the trough blur (POST_SIGMA 10). Read the guard as "no new random noise under 150 m". Keep the existing deterministic forms unless the author says otherwise. |
| Test (a): `strike_deg` within 3–13° of `strike_bearing_deg` | Conflicting | `strike_deg` is broken (task 1.3). "Within 3–13° of" is ambiguous: it could mean an offset or a band. Test the crest-line strike, which runs the long way along the crest, within a band taken from real windows C2–C6. |
| Test (b): zero flat pans (0° areas over 400 m²) on apron and valley | Unverified | 0° needs a threshold, and a flat area exists in C3 too (slope under 2° covers 0.099 of the Patch). Measure C3's flat areas first and set the limit from them. |
| Test (c): scarp cliff (over 30°) width 140–260 m | Unverified | The band has not been measured on C3. Measure it on C3 first and use C3's range. |
| "Verify all regression tests pass before committing" | Conflicting | Project rules: no commit until the author rules on the picture, and an independent opus review before any pass is reported. |
| `image_YKRP0u.png` | Missing | It is not in the repo. Ask the author for it, or work from the C3 sheet. |

## Tasks, in order

### 1. Yardstick (the scores the author sees)

| # | Task | Source | Verdict | Files | Check |
|---|---|---|---|---|---|
| 1.1 | `to20` writes 0 m into the last row and column of grids that are not 400 or 200 cells. Fix it, or point its callers to `grampians_check.to200`. | Yardstick reviewer | Confirmed (a flat 500 m 1001 grid gives min 0.0) | `Tools/gen/common.py:28`; callers `gen/stages.py:87`, `gen/render.py:21,39` | A flat grid round-trips to a flat grid; add a test |
| 1.2 | Measure `crest_height_*` on the main crest only, not every crest standing 20 m proud (spurs included). | Yardstick reviewer | Confirmed by reviewer, unverified by builder | `Tools/landforms/measure.py:343-380,420,433` | Seed 303's median moves under 10 m across thresholds, like C3 |
| 1.3 | Take the `strike_deg` band from real windows C2–C6, not C3's own sub-windows (±6°). Add a crest-line strike measure. | Yardstick reviewer | Confirmed by reviewer. Seed 101's FAIL is false; Seed 42's (-6.5° crest line) is real. | Grampians check / `landforms/measure.py` | C2–C6 pass the band; C3 rotated 5° passes |
| 1.4 | `tex.fine_relief` is clipped at 3.0 on every Seed, which adds a fixed +0.33 to each texture total. Remove the cap or rescale. | Yardstick reviewer | Confirmed by reviewer | `Tools/gen/score.py:81-85,201` | The term varies across Seeds |
| 1.5 | Add regression tests (a), (b) and (c) with limits measured on C3, after 1.3. | Gen prompt, reconciled | Conflicting until measured | `Tools/relief/tests/test_generator.py` (after task 6 moves the round-3 tests) | C3 passes its own limits; the tests run on SEEDS |

### 2. Rills and stream independence

| # | Task | Source | Verdict | Files | Check |
|---|---|---|---|---|---|
| 2.1 | Mask `_rills` to the valley floor: slope under 9° and `macro.valley` over 0.15. Drop `maximum_filter(depth, 3)`. | External review, gen prompt fix 4 | Confirmed: 41 % of cuts over 0.5 m land on the west slope, 29 % on the floor | `generator.py` `_rills` (about line 630) | The share of cuts off the floor falls below 10 %; the west slope ripples drop (picture) |
| 2.2 | Delete the shoulder pass. | Gen prompt fix 4 | Stale: already gone in the revert | — | — |
| 2.3 | Give the west gullies their own stream, not `(seed, 11)`, which is shared with quilt's stamp picks. | Inputs reviewer | Confirmed | `macro.py:297` | grep finds no shared stream number; gullies judged by picture |
| 2.4 | `masks()` over-triggers after the rills. | External review | Mostly false: the cliff mask moves 0.0311 → 0.0319 | — | Re-check after 2.1 |

### 3. Lobes, then the west slope (one per run, picture each)

| # | Task | Source | Verdict | Files | Check |
|---|---|---|---|---|---|
| 3.1 | Ladder ribs: switch the periodic `sin**8` lobes to Perlin, set `lobe_spacing_m` 650 → 950, `cliff_bay_depth_m` 120 → 70, `GORGE_WALL_DEG` 22. | External review, gen prompt fix 2 | Unverified: is the even rhythm visible against C3? Check the contour pair first. | `macro.py` `_lobes`, recipe dials | Whole-Patch contour pair vs C3; no regular rib spacing |
| 3.2 | West ripples: `west_spur_wavelength_m` 550 → 1150, `west_gully_depth_m` 60 → 28, a 40 m blur. | Gen prompt fix 3 | Unverified. Do it after 2.1, because the rills are the likelier cause. | `macro.py` `_post` | West slope picture vs C3 after 2.1 alone, then with 3.2 |
| 3.3 | "Keep `macro_warp_m = 145.0` and detrend the linear tilt across xw" for strike near 7.8°. | Gen prompt fix 3 | Conflicting: the dial is 175 (`macro.py:60`), not 145. "Detrend" is not defined. | `macro.py:60,190` | Ask the author or decide from the crest-line strike after 1.3 |

### 4. Scarp (picture-judged)

| # | Task | Source | Verdict | Files | Check |
|---|---|---|---|---|---|
| 4.1 | Scarp dials 44 / 32 / bench_height_share 0.50 / bench 55 / `SCARP_SIGMA_M` 35. | External review, gen prompt fix 1 | Stale premise: it fixes round 5's "34 m wire", which is reverted. A 44° face with a 32° lower slope risks the steep share, which is already 1.2× C3's on Seed 101. | `macro.py` recipe dials and `SCARP_SIGMA_M` | Try only if the author finds the round-4b scarp wrong. Check over-40° and 18–40° shares vs C3, plus the sheet |

### 5. Closed hollows

| # | Task | Source | Verdict | Files | Check |
|---|---|---|---|---|---|
| 5.1 | Breach only pits deeper than 4 m, through a 1-cell least-cost outlet. No filling. | External review, gen prompt fix 5 | Agreed | `generator.py` `hybrid` or `macro.py` | Count hollows over 2 m on the export (C3 has 0); no flat pans on the sheet |
| 5.2 | Gorge heads drain downhill all the way (no 3–12 m closed hollows from the gorge `back` term). | Card (open bug) | Confirmed, still open | `macro.py` about line 340 | Macro hollows over 2 m within 150 m of a gorge = 0 |

### 6. Cleanup and tests

| # | Task | Source | Verdict | Files | Check |
|---|---|---|---|---|---|
| 6.1 | Move the round-3 code (`GrampiansRecipe` at line 46, `structure`, `erode`, `rock_texture`, `generate`) to `relief/round3_archive.py`. Import `GrampiansRecipe` only from `macro.py`. | External review, gen prompt fix 6 | Conflicting detail: `test_generator.py` uses `generate`, `hardness`, `soft`, `crop`, `export`, `to201` and `slope_deg`, so those tests move with it. `legacy_generator.py` already exists but differs (415 diff lines), so it is not a duplicate. | `generator.py`, `tests/test_generator.py`, new `round3_archive.py` | pytest passes; grep finds no `generator.GrampiansRecipe` |
| 6.2 | Add a determinism test for `hybrid`: same Seed gives the same field, a different Seed gives a different field. | Inputs reviewer | Confirmed gap | `tests/test_generator.py` | The new test passes |
| 6.3 | `test_quilt.py:62-64`: the lattice test's per-16 half cannot fail. `:24`: the smoothness limit is loose (+8 m of 30 m noise still passes). | Inputs reviewer | Confirmed by reviewer | `tests/test_quilt.py` | Each test fails on a planted fault |
| 6.4 | Add `requirements.txt` with pinned versions (numpy, scipy, Pillow, matplotlib). | Inputs reviewer | Confirmed: none exists | `Tools/requirements.txt` | Fresh venv install, then the generator matches the hash |

## Checks every run

- Run pytest, then the generator on 42/101/202/303.
- Make the whole-Patch contour pair against C3 and name the biggest shape difference.
- Compare the over-40° and 18–40° shares with C3.
- Render the 5-panel sheet.
- Have a fresh opus reviewer check the result. It gets the code, the criteria and the raw outputs, and tries to disprove the pass.
- The author rules on the picture. No commit before that.

Tools: `Tools/relief/measure_round.py <out_dir>` reproduces the shares, the clamp run and the hollow counts, and renders the contour pair and a close-up.
