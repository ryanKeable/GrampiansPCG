# Brief: test 16, StyleDEM (comparison step, part B)

You run the first one-day test of ticket 16 (`.scratch/clean-harness/issues/16-styledem-test.md`). It is prototype P2 of the comparison step. Below are its question and its one-day test and stop rule, word for word, then the method section it cites, word for word. Your first step is the licence check.

## The author's words behind this run

- [q-fce815: "Prepare a prompt for the generator compare if it's unblocked. Allow it to run autonomously"]: you run unattended, to the end, and report.
- [q-c05cb8: "That's fine. Kick off a new session with the prompt"]: the approval of the prompt this brief comes from.
- [q-e494b1: "follow it as your starting brief."]: the launch of the session that wrote this brief.
- [q-f05795: "I'm not a fan so far of the checks run. It's verbose and often reveals little of use."]

## From the ticket (word for word)

## Question

Can a pretrained learned generator (StyleDEM 2023, 5 m model) encode C3 and decode it with the cuesta asymmetry, the cliff band and the dip-slope valleys intact? If so, one model could replace the macro layer and the quilt, and a Seed would be a point in its latent space. Method and risks: 03's doc, method 7 and Pointers (`Resources/Docs/Research/clean-harness-2026-12-08--inverse-procedural-terrain.md`).

## First one-day test and stop rule

1. Check the code and model licences (data and code used must be free or open source, with the licence recorded). If they don't allow use: **stop**.
2. Encode C3 with the 5 m model, decode it, and compare hillshades with C3.
3. **Pass:** the cuesta asymmetry, the cliff band and the dip-slope valleys survive the round trip. **Fail:** stop.

Only a pass earns a second day: vary or style-mix the latents from a Seed, and check the result still reads as Grampians.

Judged by the picture: the fresh visual gate, 20 m block-mean hillshade, blurred against blurred (`Retro/m03-lessons.md:13`), with 13's judging (a fresh reviewer, then the author), beside C3 and C5 (02 Q3).

Main risk: it was trained on France and may never have seen cuestas. Licence unchecked.

**Runs in the clean review environment** (map Notes). It needs the reference DEM and a fresh work folder; ignore the current code.

Not supplied: the research doc's Pointers section, 02 Q3, ticket 13 and the map Notes, which the ticket text above cites. This brief's own sections replace them (the picture, the tries, the stops). The clean review environment is replaced by you, a fresh-context agent.

## Method 7 of the research doc (`Resources/Docs/Research/clean-harness-2026-12-08--inverse-procedural-terrain.md`, word for word)

#### 7. Learned generators trained on real DEMs (Guérin 2017; Lochner 2023; StyleDEM 2023; Goslin 2025)

These skip reverse engineering. The "model" is a network trained on real terrain, so nobody has to state the structure.

| Method | Training data and scale | Input at use | Fit or quality measure | Cost | Code |
|---|---|---|---|---|---|
| [Guérin et al. 2017](https://www.cs.purdue.edu/homes/bbenes/papers/Guerin17ToG.pdf), cGAN | Real terrains paired with sketches "extract[ed] automatically" from them | Sketch: ridges, rivers, level sets | Adversarial loss; user study | "a few milliseconds" per terrain | `unverified` |
| [Lochner et al. 2023](https://pubs.cs.uct.ac.za/id/eprint/1583/), diffusion | 3.84 million tiles (1.44 million km²); tiles of about **4.9 × 4.9 km at 19.1 m** (256²) | Ridge/valley sketch, style, or an existing terrain to edit; super-resolution "up to the limits of the source", down to 2.39 m | Drainage simulation (breaching volume); user study on perceived realism | A100 training; RTX 3090 inference (time `unverified`) | "full source code, blender add-on, and pre-trained models" released; the repo URL I tried returned 404, so its licence is `unverified` |
| [StyleDEM, Perche et al. 2023](https://arxiv.org/abs/2304.09626), StyleGAN2 | IGN RGE ALTI France, 5 m, 5 × 5 km patches (1,760); SRTM 30 m (1,900) | Sketch, low-res DEM, **or a real DEM through an encoder** into W+ latents; style mixing | Breaching volume (generator 117, SRTM 57, Zhou 2007 440); user study (33 people) | 37 ms encode + generate (RTX 3090); training 35 to 75 h on 4 V100s | Code and Blender add-on released; code licence `unverified` |
| [Goslin 2025, InfiniteDiffusion](https://arxiv.org/html/2512.08309v3) | MERIT 90 m plus ETOPO and WorldClim; 30 m model also released | Coarse map (procedural or drawn), seed, climate | FID-50k 14.78 | Real-time streaming on a consumer GPU | [MIT](https://github.com/xandergos/terrain-diffusion) |

- **Visible feature they explain.** The overall look learned from real terrain: drainage that branches and joins plausibly, and gully texture on slopes. They don't explain the cuesta asymmetry unless the training data or style includes it. At 19 m (Lochner) or 30 m and coarser, the cliff band (a few cells high at 10 m) and the tors fall below the resolution. StyleDEM's 5 m model is the only one at the right resolution.
- **Fit to the project's goal.** StyleDEM can encode C3, so a seed can move it in latent space or mix in C2–C6 styles. That gives "new formations that belong to the place, without copying it" with no reverse engineering. Whether a France-trained model holds Grampians sandstone cuestas is `unverified` and is the first thing a test would show.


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

`D:\Unreal\Projects\PGenAusLandscape\.scratch\comparison-step\16-styledem\`. You write nowhere else (your own scratch files go there too).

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
