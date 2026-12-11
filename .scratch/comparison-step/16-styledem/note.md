# Test 16, StyleDEM, day 1: note

**Stopped by the ticket's rule (step 1): the code StyleDEM needs to encode and decode is under NVIDIA's non-commercial licence, and its weights have no licence.**

Picture: `result.png`. It shows no StyleDEM result, because none was made. Left: C3 and C5 as 20 m block-mean hillshades (light NW, 45 deg), the references a decode would have sat beside. Right: the licence table the stop rests on. I read the rendered PNG; the text is legible.

## What was run
- Licence check only, through `gh api` (GitHub) and Windows `curl.exe` against the LIRIS GitLab API (`gitlab.liris.cnrs.fr`). Git Bash's own curl failed there on a certificate problem ("self signed certificate in certificate chain"); Windows curl, which uses the Windows certificate store, connected normally. That was a certificate store difference, not a refused tool.
- Found: the GitHub repo is only a landing page; the code is on LIRIS GitLab. The top level is MIT, but `generator/` is StyleGAN2-ADA under the NVIDIA Source Code License (research or evaluation only, clause 3.3), and the Blender add-on bundles NVIDIA files marked "all rights reserved". No licence is stated for the weights. Details and commits: `LICENCES.md`, `ext-manifest.md`.
- `scripts/make_result.py` made the picture (it uses a copy of `render_20m.py`). Python 3.14.0, numpy 2.4.1, Pillow 12.3.0, matplotlib 3.11.2 (the system Python; no downloaded code was involved).
- Tries: 0. The ticket's stop came before step 2.

## Unverified
- Whether the 5 m model's weights could be loaded by clean-room code, without the NVIDIA files. The usual StyleGAN2-ADA `.pkl` format stores the NVIDIA network source inside the pickle. I didn't download the weights to check.
- Whether a France-trained model keeps the cuesta asymmetry, the cliff band and the dip-slope valleys. This is still the test's real question, and it is still open.
- The licences of the IGN RGE ALTI and SRTM training data. I didn't check them, because the code stopped first.

## Could not do
- Steps 2 and 3 (encode C3, decode it, compare hillshades). The brief says a non-commercial or unclear licence is a stop, so I used none of that code.

## For the author (questions, not asked mid-run)
- The non-commercial limit only matters if PGenAusLandscape is ever sold. If it is a non-commercial case study, "research or evaluation" use might be allowed. That would be the author's call, and the weights' licence would still be unclear. If you want it, a narrower option is to ask the paper's author (Simon Perche, LIRIS) to state a licence for the weights.
