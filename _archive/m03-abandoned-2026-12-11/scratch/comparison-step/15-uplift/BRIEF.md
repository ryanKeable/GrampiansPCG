# Brief: test 15, uplift inversion (comparison step, part A)

You run the first one-day test of ticket 15 (`.scratch/clean-harness/issues/15-uplift-inversion-test.md`). It is prototype P3 of the comparison step. Below are its question and its one-day test and stop rule, word for word, then the method section it cites, word for word.

## The author's words behind this run

- [q-fce815: "Prepare a prompt for the generator compare if it's unblocked. Allow it to run autonomously"]: you run unattended, to the end, and report.
- [q-c05cb8: "That's fine. Kick off a new session with the prompt"]: the approval of the prompt this brief comes from.
- [q-e494b1: "follow it as your starting brief."]: the launch of the session that wrote this brief.
- [q-f05795: "I'm not a fan so far of the checks run. It's verbose and often reveals little of use."]

## From the ticket (word for word)

## Question

Can a U/K map inverted from C3, run forward through stream power from a nearly flat start, bring back C3's branching dip-slope valleys and crest line without a flat-topped cuesta? Route A failed without a real K ("Don't retry without a real K", `Retro/m03-lessons.md:25`); this is the retry with a measured one. Method and risks: 03's doc, method 1 and Pointers (`Resources/Docs/Research/clean-harness-2026-12-08--inverse-procedural-terrain.md`).

## First one-day test and stop rule

1. Run chi on C3's dip-slope streams. If the χ-z lines are far from straight, C3 is not near steady state: **stop**, and record that the inversion has no sound basis here.
2. If they are straight, invert C3 into a U/K map at 10 m (Schott's code if its release includes the inversion, otherwise from the steady-state law), run forward from a nearly flat start, and compare hillshades with C3.
3. **Pass:** branching dip-slope valleys and the crest line come back, with no flat top on the cuesta. **Fail:** route A's lesson stands; stop.

Only a pass earns a second day: vary the map from a Seed.

Judged by the picture: the fresh visual gate, 20 m block-mean hillshade, blurred against blurred (`Retro/m03-lessons.md:13`), with 13's judging (a fresh reviewer, then the author), beside C3 and C5 (02 Q3).

Unverified: the inversion method (Schott 2023's full text was not read), steady state at C3, and whether the solver works at 10 m.

**Runs in the clean review environment** (map Notes). It needs the reference DEM and a fresh work folder; ignore the current code.

Not supplied: the research doc's Pointers section, 02 Q3, ticket 13 and the map Notes, which the ticket text above cites. This brief's own sections replace them (the picture, the tries, the stops). The clean review environment is replaced by you, a fresh-context agent.

The chi test in step 1 is run with your own code or a tool you choose, under the licence rules below. "Far from straight" is your call from the χ-z plot, with the plot saved and your reason written down.

## Method 1 of the research doc (`Resources/Docs/Research/clean-harness-2026-12-08--inverse-procedural-terrain.md`, word for word; paths in it are relative to `Resources/Docs/`)

#### 1. Uplift inversion and stream-power regeneration (Schott et al. 2023)

- **What it is.** Terrain is authored in the "uplift domain": the user paints how fast the ground rises, and stream-power erosion computes the relief interactively. The abstract says the method "lends itself to inverse procedural modeling by reconstructing the uplift from an input digital elevation model". It also covers hydrologically consistent blending between terrain patches ([project page](https://aparis69.github.io/public_html/projects/schott2023_Uplift.html), [ACM DOI](https://doi.org/10.1145/3592787)).
- **Input.** One DEM. The forward model also needs erodibility and the stream-power exponents.
- **How it measures fit.** `unverified`. The preprint ([HAL](https://hal.science/hal-04049125/)) and the ACM PDF both refused automated download, so I have neither the inversion algorithm nor an error metric. My reading of the steady-state stream-power law, which Perron and Royden (2013) confirm (see 2): at steady state, channel slope fixes U/K. So inverting a steady-state DEM gives an uplift ÷ erodibility map, and it cannot tell fast uplift from hard rock. That is my inference, not the paper's statement.
- **Cost.** The forward model runs at interactive speed ([project page](https://aparis69.github.io/public_html/projects/schott2023_Uplift.html)). Inversion time is `unverified`.
- **Code.** [H-Schott/StreamPowerErosion](https://github.com/H-Schott/StreamPowerErosion), MIT, C++. From the README: "The user paints an uplift map". The file list shows nothing named for the inversion, so whether the release includes it is `unverified`.
- **Visible feature it explains.** The crest line and the branching dip-slope valleys: where U/K is high, ridges stand up and the drainage organises around them. For C3 that means the cuesta crest falling south and the dendritic valleys on the west slope. It does not explain the cliff band or the tors: stream power does not make vertical faces.
- **Related forward models.** Cordonnier et al. 2016 introduced the painted-uplift-plus-stream-power approach. They use n = 1, m = 0.5 and report convergence "in less than two minutes" ([PDF](https://www.cs.purdue.edu/homes/bbenes/papers/Cordonier16CGF.pdf)). Tzathas et al. 2024 solve the stream-power law analytically, so time becomes a slider, and they add landslides and hillslopes ([Eurographics record](https://diglib.eg.org/handle/10.1111/cgf15033)). Whether Tzathas offers an inverse, and the paper's timings, are `unverified`: its PDF refused download.

**This is route A again.** Route A (11-17 to 11-23) was a Landlab forward sim: stream power with per-layer K over a Seeded start surface (`Research/m03-...--calibration-report.md:11`; `Explainers/m03-sim-diagnosis.md:11,112`), tuned in 12 calibration rounds (`Retro/m03-2026-12-08/01-commits.md:22`). It made "no tors, cliffs or branching valleys on Seed 42" and the author dropped it on 11-23 (`01-commits.md:7,36`). The recorded lesson is "Landlab forward sim: 12 rounds with a placeholder K gave no tors, cliffs or branching valleys. Don't retry without a real K" (`Retro/m03-lessons.md:25`). An inversion-then-forward route is the same forward model, so it should be judged as a second try at route A, not as a new idea.

What the inversion supplies that route A lacked:

- **A K pattern measured from C3, not chosen.** Route A's K was a placeholder: round 1's values were about 100 times too weak (`Research/m03-...--calibration-report.md:11`), the tuned values were fitted to one window and "not independently sourced" (`calibration-report.md:62`), and no sandstone K was found in the literature (`Research/m03-...--sandstone-erodibility-k.md:8`). The inversion gives U/K per cell. The late uplift is "nearly a flat raise" across a 4 km Patch, about 20 m of tilt by that doc's own rough sum, "derived, not from a source" and marked `unverified` (`Research/m03-...--late-uplift.md:9,43`), so U is close to one number and the U/K map is in effect a map of 1/K: the hardness pattern route A had to invent. This is my inference from the steady-state law; it holds only if C3 is near steady state.
- **Measured exponents.** Chi analysis on C3 (method 2) gives θ = m/n, which route A pinned from the literature (m = 0.5, n = 1; `Research/m03-...--landscape-evolution-models.md:50`).
- **Drainage that already fits C3, if the round trip works.** Route A grew its drainage from a Seeded start surface, and the start-surface research found the layout is "burned in" by that start (`Research/m03-...--start-surface.md:10`). An inverted map encodes C3's own valleys. Whether a forward run rebuilds them at 10 m is the first thing to test.

What it still does not supply:

- **Absolute K and U separately.** Only their ratio. That is enough for a steady-state forward run, not for a time-limited one.
- **Evidence that C3 is at steady state.** The Grampians relief is old, mostly differential erosion of deformed layers (`Research/m03-...--deformation-research.md:10`; `start-surface.md:12`), and the start-surface research lists a study whose title says numerically simulated time to steady state "is not a reliable measure of landscape response time" (`start-surface.md:149`). That is a caution about measuring response time in models; it does not show whether C3 is at steady state either way. If C3 is not near steady state, the U/K map is distorted. A chi test on C3 can check this first.
- **Cliffs, rockfall, tors and valley-floor deposits.** These are missing from stream power itself, not from route A's dials (`Explainers/m03-sim-diagnosis.md:12,109-112`). Route A's cliff band was also flattened by its slope cap (`m03-sim-diagnosis.md:8`), which an inversion does not touch.
- **A solver that settles at 10 m.** Route A's result changed with step size, 257 m against 384 m of relief for the same 10 million years (`m03-sim-diagnosis.md:10`). Schott's solver is different, and whether it holds at 10 m cells is `unverified` (M02 reports 80 to 600 m cells, also `unverified`).
- **A way to vary it from the Seed.** Inverting C3 and running forward unchanged returns C3 at best. Every variation (warping, recombining or perturbing the map) is untested, and it is where a result could slide back to route A's look.
- **A fit measure that sees shape.** Route A was tuned on 11 histogram statistics that "cannot see shape or texture" (`m03-sim-diagnosis.md:11`). The inversion adds no measure; the picture still has to judge.


## Your setting

- **The go-ahead is given.** The author approved this run on 2026-12-11 (`.claude/go-ahead/2026-12-11-comparison-step.md`). Don't use the `go-ahead` skill, don't wait for a yes, and never ask the author anything mid-run. Questions go in your note.
- **You are a fresh-context stand-in for the clean review environment** the ticket names. Work only from the facts in this brief.
- **No Unreal, no editor, no `mcp__unreal__*`.** No git commands that change anything (no commit, branch, stash, checkout). No edits outside your work folder.

## The DEM

- `D:\Unreal\Projects\PGenAusLandscape\Tools\data\grampians_clip_dem10m.tif` (Vicmap, 10 m cells). Read only. It opens with Pillow: `np.array(Image.open(path), dtype=np.float64)` (rows run from north to south).
- **C3** in map coordinates: `(2277160.0, 2458130.0, 2281160.0, 2462130.0)` (`Tools/relief/c3_features.py:16`; that one line is the only thing you take from that folder). In DEM cells: rows 3600-4000, cols 2800-3200.
- **C5** (the same ridge 8 km north): DEM rows 2800-3200, cols 2800-3200.
- The same cells as 20 m strip cells: `.scratch/clean-harness/assets/04-dem/evidence_sheet.py`, line 21 (`CELLS`) and line 26 (the strip is DEM rows 2800-4400, cols 2400-3800, block-meaned to 20 m).
- **The 20 m hillshade renderer:** `.scratch/clean-harness/assets/04-dem/render_20m.py` (2×2 block mean of the 10 m DEM, light 315°/45°). Read it; copy it into your work folder if you use it. Don't edit the original.

## Work folder

`D:\Unreal\Projects\PGenAusLandscape\.scratch\comparison-step\15-uplift\`. You write nowhere else (your own scratch files go there too).

- **Downloaded code and model weights are untrusted.** Put them in their own new, empty folder inside the work folder (`ext\`), with a venv there (`ext\venv`). Pin versions, and record each download's URL, version or commit, and SHA-256 in `ext-manifest.md` in the work folder. Keep your own scripts in a different folder (`scripts\`). Any Python that reads downloaded files runs with `-I`.
- **Licence:** data and code must be free or open source. Record each licence (name, file or URL, what it allows) in `LICENCES.md` in the work folder. A non-commercial or unclear licence is a stop: record it and don't use that code.
- **GPU:** an RTX 3060 with 12 GB. If a model needs more, that is a stop.
- **Refused tool:** if you are refused a tool (Bash, network, pip, a download), report the refusal and stop. Don't route around it with another tool.

## Tries

- Day 1 of the ticket only. Day 2 (varying by Seed) needs the author to judge day 1 first.
- **At most 3 tries.** Stop after 2 tries with no visible change. A try is one changed set-up whose picture you look at.
- The ticket's own stops end the test; they aren't tries.
- **Numbers only diagnose. Never tune to them.** The picture decides.

## The result

1. **A picture:** a 20 m block-mean hillshade of your result, blurred against blurred (your result and the references at the same 20 m block mean, same light), with your result beside C3 and C5. Save it as `result.png` in the work folder. If the ticket stops before there is a result, make the picture of whatever the stop rests on (for example a plot), and say so.
2. **A short note,** `note.md` in the work folder, result first:
   - pass, fail, or stopped by the ticket's rule, in one line;
   - what was run (commands, versions, tries, and what each try changed);
   - what is `unverified`;
   - what you could not do, and why.

Your pass or fail is a claim, not a verdict: a fresh reviewer and then the author judge it after you.

Report even if unfinished.

Ignore `Tools/relief/` and the other test.
