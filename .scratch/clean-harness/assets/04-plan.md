# 04: If C3 and its neighbours were made procedurally, what most likely made them?

## Summary

- **Most likely process:** a composition along feature lines, built from several simple processes, not one.
- **The large form is one cross-section family swept along two lines:**
  - the crest line, with its dip slope, cuesta, east cliff and apron;
  - the valley line, at its own bearing, pitching south and pulling away from the crest northward. That is the diagonal valley, with its S-shaped creek.
- **On top of the large form:**
  - irregular crest peaks;
  - dip valleys placed with a minimum gap, not in a rhythm;
  - an apron whose width follows the cliff's height;
  - one placed knob ridge;
  - generic small-scale texture (noise-like, not copied from the neighbours).
- **How the analysis shows it:** four cross-section shapes learned only from C3's neighbours along the ridge rebuild C3's arrangement (D1; the author: "go on, with the diagonal valley as its own item"). Directional, irregular and gap-spaced signatures then fit each later layer.
- **Ruled out:**
  - isotropic noise for the whole field;
  - erosion in uniform rock settled into balance;
  - loose rock at its resting angle as the apron;
  - for the drainage, river erosion stepping at one hard bed.
- **Not testable here:** learned models.
- **The case against:** an elongated ridge is low-rank almost by nature, so D1 can't separate composition from erosion of tilted layers for the large form (see "Case against the leader").
- Every step re-runs in seconds from `out/04-dem/`.

## Evidence pictures (C3 and C5 side by side, 20 m)

- `out/04-dem/04_evidence_c3_c5.png`:
  - top row: C3 and C5 at 20 m, plain;
  - bottom row: the same, highlighted. Crest (red line), crest peaks (red dots) and saddles (blue), the valley low line (cyan, C3 only, because C5's low ground lies east of its frame), dip valleys found 600 m west of the crest (yellow), and steepening points on C3's dip streams (magenta).
- `out/04-dem/04_evidence_rebuild.png`: C3's large form | C3 rebuilt from its neighbours | C5's large form | C5 rebuilt.
  - This one is at the large-form scale (sigma 120 m), not 20 m, because it shows the sweep alone.
  - Faint horizontal banding is a fault of the rebuild method.
- Along-ridge plots: `steps4_along_strike.png` (valley offset and crest height over 16 km), `sig_c_spacing.png`, `sig_b_streams.png`, `sig_d_cliff_apron.png`, `d1_profiles_c3_nogap.png`.

## Candidate processes, ranked

Thresholds were fixed in each script's docstring before it ran. The numbers only diagnose. They point to where to look in the pictures.

| Rank | Candidate | Signature it would leave | Do C3, the ring and C5 show it? | What it fails to explain | Against `m03-lessons.md` |
|---|---|---|---|---|---|
| 1 | **Composition along feature lines** (sketch- or feature-curve family: profiles swept along curves, plus placed features, plus texture; 03 doc §8) | Cross-sections low-rank along strike; strongly directional; features as isolated left-overs; spacings irregular with a minimum gap; texture without place | **Yes.** D1: 4 neighbour shapes rebuild C3's arrangement (RMS 21 m; C3's shape strengths inside the neighbours' 2-98 % band). Anisotropy 54 (C3), 50 (C5). Dip-valley spacing CV 0.28-0.51; crest peak spacing CV 0.68 (median 400 m). The valley low line pulls away from the crest by about 1.3 km across C3 and keeps going north to the ridge gap (`steps4_along_strike.png`). The apron widens with cliff height (ρ 0.60). C3's detail matches a far DEM block as well as its own ring (0.43 against 0.41). | Why the drainage is fully joined (fill ≤ 0.6 m): placed valleys plus noise would leave closed hollows, unless the DEM was conditioned for drainage (`unverified`). Why the apron slope runs against 02 (below). | Rhythmic repeats were the generator's giveaway (failed 16, 17, 19); C3's spacings aren't rhythmic, so the leader must place features irregularly. Soft, single, placed shapes were what reproduced C3 (worked 6). |
| 2 | **Erosion of tilted, layered rock** (stream power with hardness; the account in `grampians-formation.md`) | χ-z lines straight in steady state; otherwise knickpoints at one bed (a line parallel to the crest) or at one height | **Partly.** Directional, strike-parallel structure fits tilted beds. But the steady state in uniform rock is **ruled out** (θ 0.17, χ-z R² 0.79, best θ at the scan's edge). The knickpoints sit 320-1140 m west of the crest (IQR 580 m) and at 365-455 m (IQR 36 m): no single bed, and no clear wave either | The east cliff (stream power makes no vertical faces; failed 1); the knickpoints not lining up | Route A: 12 rounds, no tors, cliffs or branching valleys (failed 1) |
| — | ~~Isotropic noise (fBm, Perlin)~~ for the whole field | No preferred direction | **No:** 54 against 4-34 for 20 noise fields | — | Ruled out |
| 3 | **Stretched or warped noise, as texture only** | Detail with no special place | **Consistent:** C3's detail matches noise with the same spectrum almost as well as real ground (0.56 against 0.58), and a far block as well as its own ring | The large form | — |
| 4 | **Example-based synthesis** (copying patches; Zhou 2007) | Detail recurs locally; large form built from neighbour examples | **Large form:** can't be told apart from rank 1 (D1's basis is an example basis). **Texture:** no local recurrence (0.41 against 0.43, under the 0.05 threshold) | Why copied detail would be no more local than detail from a far block | Copying shifted with the large form (failed 14, 15) |
| 5 | **Hydrology-first** (river graph first; Génevaux 2013) | Ridges where flow divides, symmetric valley sides | **Partly:** the drainage is fully joined and the S-shaped creek follows 02's line | The cuesta's asymmetry (cliff east, gentle west) | — |
| 6 | **Learned model** (StyleDEM, Lochner) | A faithful encoding | **Untested:** needs a pretrained model and a GPU | — | — |
| — | ~~Angle-of-repose talus making the apron~~ | Apron slopes near 30-35° | **No:** median 10.5° | — | Ruled out |

**The apron conflicts with 02.** Measured two ways (check d and step 4d, the second as close to 02's method as I could), C3's apron is **gentler** where the cliff is taller: 14° over 360 m in the south, 10° over 1,100 m in the north. 02 says it steepens northward: about 7° over 540 m, then 13° over 1,360 m. 02 wins where it disagrees with a reading. This is my measurement, and I can't find the fault in it, so it stays an open `unverified` item. The width finding (the apron widens with cliff height) agrees with 02 under both methods.

## Case against the leader

- **Low rank is cheap.** Almost any ridge longer than it is wide gives low-rank cross-sections. D1 shows the neighbours' shapes *can* express C3, with strengths fitted to C3. It doesn't show that a random draw would look like C3.
- **For the large form, my checks can't separate composition from erosion of tilted layers.** Only the steady-state test discriminates, and it ruled out the *simplest* erosion model, not erosion in general. A transient landscape, or one with several hard beds, isn't excluded.
- **The fully joined drainage favours a flow-aware process.** Composition alone would leave closed hollows. If the Vicmap DEM was conditioned for drainage, the point vanishes; that is `unverified`.
- **Some of my detections disagree with the old reading.** Only some of C3's dip valleys match its positions (found at y 820, 1400, 1940, 2200, 3040; the reading has 100, 1000, 1650, 2170, 2930, 3450). The crest tracker veers west in the last 300 m north, where the reading has the crest leaving at x 1500-2100.

I still rank composition first. It is the only candidate whose every tested signature C3 shows. Erosion is second, because its one clear test failed and its fallback (knickpoints at a bed) did too.

## One process or several

Several.

| Feature (02's "keeps" list) | Process | Evidence |
|---|---|---|
| Dip slope to valley level; one cuesta; east cliff; east rise | Sweep of a cross-section family along the crest line | D1 (`04_evidence_rebuild.png`, `d1_profiles_c3_nogap.png`) |
| Valley pitching south, two sides meeting at an S-shaped creek | Its own swept line at its own bearing, pulling away from the crest northward | 4b: valley offset 670 → 2,000 m across C3, continuing to 2,970 m north of it (`steps4_along_strike.png`); the cyan line follows 02's low line (x 1880 → 3140) |
| Crest breaking into peaks and saddles, summit near the north | Irregular placement along the crest | 4c: CV 0.68; C3's saddles at y 600 (462 m), 840-1000 (525, 487 m) and 2100 (567 m) match 02's 477 / 500-535 / 573 m within about 15 m |
| Dip-slope valleys, irregular, splayed | Placed with a minimum gap | Check c: CV 0.28-0.51, median 560-640 m, over 16 km |
| Apron widening northward | Sized by the cliff above it | Check d: ρ 0.60 (width against cliff height); 4d: 360 → 1,100 m |
| Short ridge and knob | One placed feature | D1 left-over (`d1_c3_nogap.png`); not tested on its own |
| Spur tips at the SE corner | A structure off the Patch | Not tested (reading and 02 only) |
| Small detail (no stamped edges, clean drainage) | Generic texture, noise-like | Checks e and 4e |

## The disproof

**The analysis:** D1. If shapes learned from C3's neighbours couldn't rebuild C3's arrangement with 4 shapes or fewer, C3 would be a sample of one. No low-dimensional process of the kinds above would explain its large form, and every candidate would reduce to "copy C3".

**The result:**
- It didn't disprove the assumption. The arrangement came back, and the author ruled "go on, with the diagonal valley as its own item".
- A correctness re-run dropped the 80 rows where the ridge is broken between C3 and C5. There the tracker had followed low ground at 300-400 m (`steps4_along_strike.png`). The result held, slightly better: RMS 21 m against 22 m (`d1_numbers_nogap.json`).

**Its limit:** see "Case against the leader". It shows the large form *can* be low-dimensional, not that it was made that way.

## The reproducible analysis

Environment: Python 3.14.0, numpy 2.4.1, Pillow, matplotlib. No GDAL is needed: the DEM opens with Pillow. Run from `out/04-dem/`, with `DEM=../../material/research/dem/grampians_clip_dem10m.tif`. Each script is read-only, prints its numbers, and runs in seconds.

| # | Input | Analysis | Output | Which result points where |
|---|---|---|---|---|
| 0 | DEM | C3 window maximum | 912.7 m at DEM (3655, 2933) = Patch (1335, 3445) | Matches the brief's (1330, 3440) → frame correct |
| 1 | DEM | [`render_20m.py`](04-dem/render_20m.py): 20 m block-mean hillshade, light 315°/45° | `c3_20m_hillshade.png`, `c5_20m_hillshade.png` | C3 matches `Visuals/m03-reading/c3_20m_plain.jpg` → renderer correct |
| 2 | DEM | [`disproof_d1.py`](04-dem/disproof_d1.py) `$DEM . nogap`: crest-aligned profiles over a 16 km strip, basis from rows outside the target and outside the ridge gap, rebuild with k = 0-4 | `d1_c3_nogap.png`, `d1_c5_nogap.png`, `d1_profiles_*_nogap.png`, `d1_coeffs_nogap.png`, `d1_numbers_nogap.json` | Arrangement rebuilt with k ≤ 4 → composition or erosion of tilted beds (rank 1-2). Not rebuilt → the assumption fails (see below). Without `nogap` it reproduces the first run |
| 3 | DEM | [`signatures.py`](04-dem/signatures.py) `$DEM .`: (a) spectrum and anisotropy against 20 fBm; (b) flow, slope-area, χ-z; (c) valley spacing; (d) cliff against apron; (e) texture against a random-phase control | `sig_*.png`, `sig_numbers.json` | (a) above all fBm → not isotropic noise. (b) θ outside 0.2-0.9 or R² < 0.8 → not steady-state uniform erosion. (c) CV < 0.25 → rhythm; 0.25-0.8 → placed with a gap. (d) median slope < 20° → not talus; ρ ≥ 0.2 → cliff-fed. (e) real not better than control → no evidence of copying |
| 4 | DEM | [`steps4.py`](04-dem/steps4.py) `$DEM .`: 4a knickpoints; 4b valley offset along strike; 4c crest peaks; 4d apron by 02's method; 4e texture: ring against a far block | `steps4_numbers.json`, `steps4_lines.npz`, `steps4_along_strike.png` | 4a: distance IQR < 200 m → a hard bed; height IQR < 30 m → a migrating wave. 4b and 4c as in their docstrings. 4e: ring better by ≥ 0.05 → detail recurs locally |
| 5 | step 4 output | [`steps4_nogap.py`](04-dem/steps4_nogap.py) `.`: 4b and 4c with the ridge gap left out | `steps4_nogap.json` | The authoritative 4b and 4c numbers. Step 4's 4b verdict ("swept") was set by the gap rows; read 4b from the picture (see Not done) |
| 6 | DEM, step 4 output | [`evidence_sheet.py`](04-dem/evidence_sheet.py) `$DEM .`, then the crop that builds `04_evidence_rebuild.png` from step 2's sheets (the command is in "Not done") | `04_evidence_c3_c5.png`, `04_evidence_rebuild.png` | The author's look |

The first D1 run's outputs (before the one fix to the crest path) are in `out/04-dem/run1/`. The fix made the crest path move in sub-cell steps instead of whole 20 m steps.

## If the assumption is wrong

If a later check shows a feature's left-over that no candidate's signature fits, and that the neighbours don't share, that feature isn't reverse-engineerable from this data. For the comparison step, that means the feature would have to come from C3's own data (copied or edited), not from a process with a Seed. Any generator's claim to make "new Patches of C3's kind" would then hold only for the other features. So far only the knob ridge and the spur tips haven't been tested on their own.

## The author's sign-off or ruling, and answers

All of them are quoted word for word in `out/04-answers.md`: Q1-Q5 and S1, the brief correction, and the author's instruction after the second brief revision.

The outcome was shown to the author as a page with all the pictures (https://claude.ai/artifact/4LesTUNK8gnMaPSkYfiDN5; files in `out/04-review/`), because the author couldn't open pictures in the terminal:

> I cant open the pictures in terminal

**The author's sign-off:**

> sign off

## Closing check against the six causes (`peer-inputs-07.md` §3)

1. **The yardstick was the system under review. It happened, and the author caught it.** Two earlier briefs framed 04 as a build plan and then as a review of process rules. I followed both: build order, then settling the differences table. The analysis itself uses no harness measure. Its thresholds were fixed in this ticket's own scripts.
2. **Existing process counted as credit without evidence.** The project's readings were treated as claims. Where I could test them, some held (saddles, the low line) and some didn't (dip-valley positions; the apron slope against 02).
3. **The status quo was shielded.** Not on the analysis. "Numbers only diagnose" was taken as decided (02, 13), and the pictures carry the evidence.
4. **Adding beat deleting. It happened.** I pushed rules and decisions the ticket didn't ask for (the settlement). Now dropped. The 04-differences files stay as an unruled record.
5. **Ponytail was on.** Off for this map. I saw no pull toward "not needed".
6. **A written warning didn't stop it. Confirmed.** I had read these six causes and still drifted twice. Only the author's and the repo session's corrections stopped it.

**Relabel proposed (map Notes: ticket types are under test).** 04 is labelled "grilling", but its answer came from read-only tests on the DEM, not from conversation. The author's one useful ruling was on a picture (D1). I propose relabelling it as research/test, with one sign-off at the end.

## Not done

- **Not run:** learned-model encoding (rank 6; needs a pretrained model, a GPU, and a licence that is `unverified`); an isolated test of the knob ridge and of the spur tips; a stronger drainage test (whether the Vicmap DEM is conditioned for drainage, which would explain the joined drainage; `unverified`).
- **Step 4's 4b verdict was misleading:** "swept" was set by the gap rows. Step 5's rule-based verdict ("placed in C3") compared only windows more than 2 km from C3. I settled it on the picture: the valley's pull away from the crest continues 1.4 km north of C3, so it is its own line, not a feature placed in C3. That is my judgement, not the rule's.
- **The apron slope runs against 02** (14° south, 10° north, against 02's 7° and 13°): `unverified`.
- **The crest tracker** veers west in the last 300 m of C3's north, and the D1 rebuilds keep faint banding.
- **`04_evidence_rebuild.png`** is built by a one-line crop. To rebuild it: `python -c "from PIL import Image; a=Image.open('d1_c3_nogap.png'); b=Image.open('d1_c5_nogap.png'); s=Image.new('RGB',(1600,400),'white'); [s.paste(im.crop(bx),(i*400,0)) for i,(im,bx) in enumerate([(a,(400,0,800,400)),(a,(400,400,800,800)),(b,(400,0,800,400)),(b,(400,400,800,800))])]; s.save('04_evidence_rebuild.png')"`.
- **No web research.** The 03 survey's `unverified` items stand.
- **`unverified` here:** that small channels (under 1 km²) don't follow the river law; that the Vicmap DEM was conditioned for drainage; whether ρ 0.60 reflects the cliff or only the trend along the ridge; the dip-valley positions against the reading; the spur tips and the knob ridge as placed features.
- **Not opened** under the third brief: `material/harness/`. It was opened under the first brief, before this revision; the analysis uses nothing from it. `04-differences.md` and `04-differences-handon.md` stay in `out/` unruled. `04-draft-v1-build-framing.md` and `04-plan-v2-superseded.md` are kept as records.
