# M03N adversarial review (2026-12-12)

The author asked, in this order:
1. "If the lastest round for m03n failed. What feasible options remain to meet its stated objective?"
2. "Run an independent and adversarial review of the trials and outcomes from m03n. Use that to guide the original question"
3. "Be exhaustive. Question the plan, question the method, question the measures, question the harness, question the research."

This page is the second, exhaustive pass. It replaces the first pass and corrects it where it overstated (section 6).

**Who reviewed, and how independent.** This session did not build M03N. It read:
- the card, the run prompt, `method-objective.md`, `Plan.md` and the glossary;
- the forms-and-methods page, the research check, the criteria and all three rounds of verdicts;
- `Tools/m03n/gen.py` and the r1-r3 pictures and measures;
- the kept note `Research/clean-harness-2026-12-08--inverse-procedural-terrain.md`;
- the reviewer, claim-review and go-ahead definitions, the hooks and `brief.py`;
- the commit times, and the try-3 builder session's tool-call times.

It did not open `_archive/`. Facts about routes A, B and C come from the kept note and from commit subjects. Limits: the reviewer is the same model family as the builder, and no fresh reviewer agent was used.

**Checks.** Every number below comes from `Tools/m03n/review/review_checks_2026_12_12.py`, except the timing and line counts, which come from git and the session record. Pictures: `Tools/m03n/out/review/real_windows.png` and `Tools/m03n/out/review/seeds_blur_vs_dem.png`.

**Terms used here:**
- **real windows**: five more 4 x 4 km windows of the same ridge as C3 and C5, cut from the same DEM. South to north: S2, S, C3, M, C5, N, N2 (`real_windows.png`).
- **primitive**: a hand-written shape rule, such as a sine curve, a smoothed-noise curve or evenly spaced cuts.
- **in-range score**: the share of a field's M03N measures that fall between C3's and C5's values.
- **curvature kurtosis**: how bunched a slope's bending is. Low means the bending is spread over rounded slopes. High means flat planes meeting in sharp lines.

## Verdict

M03N's failure is real: no Seed reads as C3 or C5. The plan, the method, the measures and the harness each contributed, and the research didn't catch it. Three findings outweigh the rest:

1. **The judge was never shown to be able to pass real ground.** On M03N's own numbers, real windows of the same ridge score worse than the Seeds: 20-53 % in range against 65 %. The reference itself breaks the product rule "every Seed shows every form", because C5 has no floor.
2. **The measures can't tell real from generated, and they steered the build.** The difference that does show up wasn't measured: curvature bunched into lines, with kurtosis 13-16 on three Seeds against 1.8-5.8 on all seven real windows. It matches the drawn primitives and try 3's constant-slope solver.
3. **The target was two points on a ridge that changes steadily along its length.** The Seeds were asked to look more like C3 and C5 than the ridge's own other windows do.

## 1. The plan

The plan here is the M03N card, the run prompt, the gap decisions and the try-3 go-ahead.

1. **The target was two samples.** "A Seed varies … only within the range the reference relief shows". That range is the span between two windows.
   - Real windows of the same ridge score 20-53 % inside it: S2 50, S 20, M 50, N 53, N2 47. The try-3 Seeds score 65 %.
   - For any single measure, a third window drawn from the same kind of ground lands between two others only about a third of the time. A two-window range is narrower than the ground it stands for.
2. **The ridge changes along its length.** Ground above 700 m covers 0.2 % of S2, 0 % of S, 5.5 % of C3, 11.5 % of M, 21.6 % of C5, 39 % of N and 31 % of N2. It is low in the south and massive in the north, and C3 and C5 are two points on that trend.
   - Each M03N dial is drawn on its own between C3 and C5 (`draw_<form>`; `test_forms.py` enforces it). So a Seed can pair C3's crest with C5's notches and hills: combinations the ridge may never show.
   - Not tested: whether such combinations look wrong.
3. **"Every Seed shows every form" isn't met by the reference.**
   - C5 has no floor (forms list: "floor pinched out").
   - The reviewers sent back "floor too wide" on some Seeds and "no Seed reads as the C5 end" on the same set.
4. **The four Seeds were fixed in advance, and all four had to pass every form.** A generator's quality varies from Seed to Seed. The usual practice is to generate many and choose. Here the gate needed eight forms clean on four fixed Seeds.
5. **Done had no path for partial success.**
   - Gap 5 (two tries, then one change of method) forced a new method on every form at once.
   - That undid round 2's single-Seed passes: cliffs on 101, floor on 101 and 202.
6. **The author's eye was taken out of the form loop.**
   - Gap 4 gave the forms to the reviewers and kept only the overall grade for the author, and the overall grade was never reached.
   - Before M03N the author said that their pointing out discrepancies "got us closer to target" (q-e52d05).
7. **Consequential calls were made while the author slept.** The card Log has 13 "Call:" lines, among them:
   - the C5 window;
   - folding forms together;
   - ruling out whole-terrain methods;
   - the method for each form;
   - the slump rules.

   The author saw them in the morning.
8. **Estimates and actual times were far apart.**
   - Research check, forms list, methods and the first build were committed within 30 minutes of the 23:30 start.
   - Try 3 was estimated at "about 3 to 4 hours". The new `slump.py`, `network.py` and `gen.py` were written 5-8 minutes after the author's "Yes" (23:01 UTC), and the commit came 25 minutes after it, with 30 generator or measure runs in between.
   - Methods written in minutes are stand-ins, not studied methods.
9. **The brief pulled two ways.**
   - It said "Use the research we gathered on terrain generation methods" and also "Archive and ignore … all the lessons to this point".
   - The main methods note (2026-12-08) is built from those lessons. M03N used none of it and hit faults the note had already recorded.
10. **The project plan has a bigger open risk than terrain form.**
    - `Plan.md` Stage 0, "baked Mesh Terrain sections cook and load in a Shipping build", is still open after a month. Mesh Terrain is Experimental.
    - Everything after Stage 1 waits on terrain form. If Stage 0 fails, the delivery path changes, whatever the generator does.
    - `Plan.md` Stage 1 still reads "Terrain simulated, calibrated, then baked", which is route A's wording.

## 2. The method

The method here is `method-objective.md`, forms first, and one method per form.

1. **The forms aren't independent in the ground.**
   - Crest, cliffs, scarp and dip-slope valleys are one tilted rock mass worn by water.
   - The code had to wire them together, and its wiring loops (`gen.CONNECTS`: floor → scarp → creek → floor). So a form can't be fixed alone, and the independence test can't show that it can.
2. **"Known method" became "a primitive named after a paper".** The reviewers' faults map onto the code (`Tools/m03n/gen.py`):
   - crest bends from white noise smoothed by one Gaussian, `gen.py:344` → "smooth, rounded S-curves";
   - one notch per equal stretch of crest, `gen.py:231`, `gen.py:242`;
   - high blocks as flat steps between notches, `gen.py:351-355`;
   - valleys from evenly spaced outlets, grown at one trend with a fixed gap, `gen.py:591`, `gen.py:606` → "near-parallel, almost straight grooves";
   - a sine creek with 30 % wobble, `gen.py:479-481` → "near-regular sine";
   - a cliff cap from a height threshold that never thins below 25 %, `gen.py:389-398` → "one continuous thin ribbon";
   - the lowland as a plane plus noise, `gen.py:411` → speckle.
3. **Try 3's slope solver makes planes.**
   - The scarp, and the valley sides, are solved at a constant resting slope by a shortest-path pass (`slump.py`; `build_valleys` reuses it). That gives flat slopes meeting in sharp creases.
   - Curvature kurtosis: Seeds 101, 202 and 303 score 12.9, 16.2 and 15.4; all seven real windows score 1.8-5.8; Seed 42 scores 4.8.
   - Real slopes bend: rounded tops, hollow valleys.
   - That the solver causes the high kurtosis is this review's reading, not tested by switching the solver off.
4. **Row-by-row construction** (`gen.py:373`, `gen.py:629`; per-row widths in `build_scarp_base`) is the likely source of the horizontal bands. Not tested.
5. **Geology entered as order and labels, not quantities.**
   - Dip angle: unknown. Cap thickness: fitted to the share of ground over 45°. Joint spacing: unsourced. Erodibility: none.
   - Of the 64 dials, 23 are marked fitted, 29 unsourced and about 10 measured.
   - The run prompt's rule "Every value has a source or a measure" was not met, though the labels were honest.
6. **A checked method can still be the wrong method for the look.**
   - Langbein and Leopold's curve is the only method checked against its source. It describes the average meander, so it is regular by design.
7. **Claude's summary narrowed the method, not the author's words.**
   - `method-objective.md` "What went wrong before" says: "Methods made the whole Patch in one go". None of "one go", "whole patch", "fixed on its own" or "at once" is in the author's typed words (yardstick from 12-11).
   - M03N used the sentence to rule out erosion on layered rock.
8. **Try 3's hypothesis failed its own test, and nobody reported it.**
   - The go-ahead said: "Wrong if try 3 is sent back on the same faults ('smooth', 'even', 'unbranched', 'straight')".
   - Round 3 sent back "smooth, rounded S-curves", an "evenly spaced comb", "almost straight grooves … little fine branching" and a "near-regular sine".
   - The morning note doesn't mention it.
9. **The reference window C5 was chosen by the builder** ("8 km north") and never confirmed by the author.
10. **One picture style judged everything:**
    - hillshade lit from the north-west, which puts the east-facing scarp in shadow;
    - one pixel per 10 m cell;
    - colours shared across six panels.

    No other view was used: no blurred, oblique or contour view.

## 3. The measures

1. **The in-range score can't tell real from generated.**
   - The Seeds went 51 → 60 → 65 % over the three tries. Real windows score 20-53 %.
   - The Seeds' rise came partly from fitting 23 dials to the same two windows the score uses.
2. **The detectors fail on real ground.**
   - The crest finder starts at the highest point. In window S it locked onto the eastern range (crest found at 3.58 km), which is most of S's 20 %.
   - The lowland share hangs on a threshold: it swung from 0.158 to 0.001 between tries.
   - The D8 creek trace (a steepest-neighbour flow path) crossed filled flats, which caused round 1's creek faults.
   - "C5's floor measure is not a floor" (card).
   - The reviewers named some of these as possible artefacts in their "might rule the other way" lines.
3. **No measure looked at pattern.** Tested here:
   - small-scale relief, alignment and flat-slope share don't separate real from generated;
   - curvature kurtosis does, on three of four Seeds. That is one lead from eleven fields, not a proven measure.
4. **Medians hide the blocks.** The cross-section is a median over rows, so C5's high blocks average away, and the Seeds' cross-sections look right while their plan view has no massif.
   - Ground above 700 m: C5 22 %, N 39 %, N2 31 %; Seeds 0.7-12 %.
   - Widest row of it (median): C5 0.87 km, N 1.5, N2 1.4; Seeds 0-0.32.
   - The massif is not on the forms list as a form or a measure.
5. **The generated fields are sharper than the DEM, but that isn't the look.**
   - Raw curvature spread: Seeds 2.2-3.0, real windows 0.9-1.5.
   - A one-cell blur brings the Seeds to 1.06-1.41, the DEM's level.
   - The blurred Seeds still read as drawn (`seeds_blur_vs_dem.png`).
   - Comparisons should match the DEM's sharpness, but this is not the cause.
6. **The measures steered the build**, although the rule says numbers only diagnose.
   - Each of the eight try-3 "Call:" lines in the Log is justified by a number.
   - The kept note had recorded the same trap from route B: "box-median statistics also matched while the picture was wrong".

## 4. The harness

1. **The reviewer can't say "closer", and it was never calibrated.**
   - "Can only send back", "try to disprove the claim", with no score.
   - Every verdict carried "might rule the other way" lines.
   - The reviewers were never run on real ground to see whether they would pass it.
2. **The look guard was overridden.**
   - claim-review says: with no taste record, "the reviewer does not judge look and feel; the author does".
   - M03N archived the taste record (gap 6) and then had the reviewers judge "the pictures" alone, by the card's rule. The author's look moved to the very end.
3. **Restarts are built in.**
   - go-ahead: "Two tries with nothing new: stop, restart fresh".
   - The card's gap 5 adds a forced change of method.
   - Six approaches in a month: routes A, B and C, M03R, the overnight composition and M03N. The last three ran in about 19 hours (commit times).
4. **Decisions were compressed.**
   - The decision-length hook caps any reply that asks for a decision at 10 lines.
   - M03N's seven gaps were settled in about 40 minutes, mostly with one-letter replies.
   - Their consequences weren't visible when chosen: the all-Seeds gate, the forced method swap, the author out of the form loop.
   - Short decisions are the author's rule. The fault is that the evidence never reached the author anywhere else first.
5. **The yardstick had no edges.** The reviewers' "author's words" were all 131 prompts from every session in the window, and the reviewer rule makes any mismatch with them a fault.
6. **`brief.py` is still broken.**
   - It lists every untracked file whatever `--path` says (`~/.claude/bin/brief.py:221`). M03N logged this, and it is unfixed.
   - Briefs were 3.5 MB until trimmed by a one-off script.
7. **The effort went to review files.** M03N added about 21,500 lines of briefs, criteria and verdicts against about 2,200 lines of generator and measure code. Most of it is the briefs repeating the yardstick and the diff.
8. **The project's go-ahead lines point at things that don't exist.** They require `tools/ticket.py` and "a check in the map JSON"; neither exists outside the archive.
9. **The model split was never checked.**
   - The builder ran on Opus and the reviewers on Sonnet; the reviewer agent's default model is Opus.
   - Nothing showed that Sonnet judges terrain pictures well.
10. **The first author touchpoint was the morning note.** The run worked overnight with no author look.

## 5. The research

1. **The research check was too fast to meet its own rule.**
   - Step 1 was committed within 30 minutes of the run's start, and most sources are `unverified` because pages refused automated reading.
   - The plan's rule "each claim is checked against its primary source before it is used" was not met, and the methods were used anyway.
2. **The geology quantities that shape the forms were never found:**
   - dip angle;
   - bed thicknesses;
   - joint spacing;
   - erodibility.

   Without them, "geological evidence" can only order and label the forms.
3. **Nothing researched how to judge terrain.**
   - There was no research on perceptual realism, blind tests or terrain realism measures. The kept note shows user studies exist in this field (StyleDEM, Lochner 2023).
   - M03N's judge was invented, not researched.
4. **Nobody measured the ridge's own spread.** Only C3 and C5 were measured, though the DEM holds seven windows of the same ridge (and other ridges).
5. **Industry practice was never researched as an engine.** Gaea, World Machine and Houdini were read only for node ideas. Nobody checked whether one could be the engine.
6. **A source conflict was left open.**
   - One VRO page says the drainage is pinnate; another VRO table says dendritic.
   - The reviewers later asked for "dendritic, forking" valleys (C5).
7. **The kept 12-08 note is second-hand.** Its account of routes A-C comes from the archive, its claims on StyleDEM and Schott's inversion are `unverified`, and its two tests never ran (no commit mentions them).
8. **M03N's research check used none of the 12-08 note's findings,** though the card lists the note as an input.

## 6. This review's first pass, questioned

1. **"Drawn forms failed twice" was overstated.**
   - Per the kept note, route C's soft drawn forms 1-5 passed its gate. They had real-ground detail on top and were judged on blurred 20 m hillshades. Route C failed on form 6.
   - Corrected: sharp drawn forms with no real detail, judged at full detail, failed (M03N). Soft drawn forms with real detail passed a softer gate (route C).
2. **The two causes the first pass rejected were tested with crude statistics.** A negative result there doesn't show that no measure can be built.
3. **The kurtosis lead rests on 4 Seeds against 7 windows.** It is not validated.
4. **Option A inherits route C's recorded quilt problems** (kept note):
   - re-picks that moved the crest within 0.75-1.5 km;
   - a roughness level that gave a mottled or airbrushed look.
5. **"About a day" per test is a guess.** M03N's estimate was off about tenfold in the other direction.
6. **The first pass's decision skipped the cheaper first step:** test the judge before testing generators.
7. **This review is only partly independent.** It is the same model family as the builder, it read the builder's documents, and no fresh reviewer was used.

## 7. What this means for the options

1. **First, test the judge.**
   - Run the same reviewers and criteria, blind, on four real windows (S2, M, N, N2) put in place of the Seeds. Cost: one review round.
   - If real ground is sent back, nothing can pass the gate as written, and it has to be redefined before any generator is tried.
   - Alongside: the author looks at `real_windows.png` and says whether all seven read as the same ridge. That sets what "within the range" should mean.
2. **Then widen the reference** (an idea, listed, not built):
   - the reference becomes the seven windows of the ridge;
   - a Seed becomes a position along the ridge: one dial that moves crest height, massif width and floor width together, as the ridge does;
   - every comparison matches the DEM's sharpness.
3. **Then one generator test, judged blind among real windows.** The options from the first pass, corrected:
   - **A** Real ground laid out by the Seed (patch synthesis, Zhou et al. 2007). It carries route C's quilt risks.
   - **B** Erosion on layered rock, with hardness measured from C3. Tried twice without measured hardness. Stream power makes no cliffs.
   - **C** A model trained on real DEMs (StyleDEM). Licence `unverified`. Weak on geological rules.
   - **D** An off-the-shelf terrain tool. Unresearched as an engine.
4. **Meanwhile, if wanted:** real windows as interim terrain, so Stage 0 (Mesh Terrain baked in Shipping) and the later milestones stop waiting.
5. **Not supported:** more tries of the M03N primitives.

## 8. The judge tested (run 2026-12-12, after this review)
- Four real windows went through round 3's form review unchanged, labelled as Seeds: M, S2, N2 and N3. N3 replaced N, because N lies inside `ref_ring.png`, which every brief shows.
- **All eight forms sent back the real set.** Every reason was about the ground, and no reviewer recognised real ground.
- Forms sending each window back:
  - M, between C3 and C5: 2 (the creek and the western lowland);
  - S2: 4;
  - N2 and N3: 8 each.
- Two causes are visible in the verdicts:
  - the creek criterion asks for a creek running from edge to edge, which C5's own creek doesn't;
  - "within the range C3 and C5 show" turns the details the two share into rules, such as the lowland at the south end.
- So M03N's send-backs can't tell the generator from real ground. As step 1 of section 7 says, the gate has to be redefined before any generator is tried.
- The sheet and the verdicts word for word: `Tools/m03n/review/verdicts_real_windows_2026_12_12.md`.

## Faults found (outside this review's change; reported, not fixed)

- `~/.claude/bin/brief.py` lists all untracked files whatever `--path` says (harness, section 4.6).
- `.claude/go-ahead.md` requires `tools/ticket.py` and a map JSON that don't exist (section 4.8).
- `method-objective.md` carries Claude's summary ("whole Patch in one go") beside the author's verbatim words, and M03N treated it as binding (section 2.7). The author decides whether it stays.
- The M03N morning note leaves out that try 3's hypothesis failed its own test (section 2.8).

## Checks run

Script: `Tools/m03n/review/review_checks_2026_12_12.py`. It covers:
- the in-range score for r1-r3 and for the real windows;
- the try-3 heights sha1 (541e74b215, which matches the stamp);
- small-scale relief, curvature (raw, after a one-cell blur, and its kurtosis), alignment, and ground above 700 m;
- both pictures.

Other checks:
- Commit times and subjects for 12-11 to 12-12.
- Tool-call times in the try-3 builder session, from the author's "Yes" to the commit.
- Line counts by kind for 2feb297..d5192ef.
- `brief.py`, the hooks, and the reviewer, claim-review and go-ahead definitions.
- Searches of the M03N documents and of the author's typed words.

## Not checked

- The archive.
- What causes the horizontal bands.
- Whether the solver causes the high kurtosis.
- Whether a blind reviewer would pass real windows. That is the first proposed step.
- Licences for StyleDEM, Schott's code, Gaea, World Machine and Houdini.
- Whether Sonnet or Opus judges terrain pictures better.
- Whether combinations of independent dials look wrong.
