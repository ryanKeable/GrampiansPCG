# Licences checked, test 16 (StyleDEM), 2026-12-11

First read through the GitHub and GitLab APIs. After the author's ruling (below), the add-on and weights were downloaded and run for this test only.

| Part | Where | Licence | What it allows | Verdict |
|---|---|---|---|---|
| Paper landing repo | github.com/simonperche/authoring_terrains_with_spatialised_style, `LICENSE` (main @ e7db2bec09) | MIT | anything, keep notice | ok, but holds no code (README, LICENSE, .gitignore; gh-pages = project page) |
| Paper code repo | gitlab.liris.cnrs.fr/sperche/authoring-terrains-with-spatialised-style (project 1663, master @ da21fe21ed), `LICENSE` | MIT (top level) | anything, keep notice | top level only; see the next two rows |
| `generator/` (StyleGAN2-ADA based, the network that decodes) | same repo, `generator/LICENSE.txt`; README: "based on StyleGAN2-ADA official implementation" | NVIDIA Source Code License for StyleGAN2-ADA, (c) 2021 NVIDIA | clause 3.3: "only may be used or intended for use non-commercially ... 'non-commercially' means for research or evaluation purposes only" | **STOP: non-commercial**. **Overridden 2026-12-11 by the author: "This is a private case study so the stop is too strict."** (relayed by the coordinator; read as: research or evaluation use allowed for this test) |
| `encoders/` (pSp, the encoder for a real DEM) | same repo, `encoders/LICENSE` + `encoders/licenses/LICENSE_Karras2020.txt` | MIT (pSp, Richardson and Alaluf 2020) plus the NVIDIA licence for its StyleGAN2 parts | NVIDIA parts as above | **STOP: non-commercial parts**. **Overridden 2026-12-11 by the author: "This is a private case study so the stop is too strict."** (relayed by the coordinator; read as: research or evaluation use allowed for this test) |
| Blender add-on (the inference code) | gitlab.liris.cnrs.fr/sperche/styledem-blender-addon (project 1657, main @ 98c085a9ba), `LICENSE` | MIT tag, but `styledem/dnnlib/util.py` and `styledem/torch_utils/persistence.py` carry "(c) 2021 NVIDIA ... Any use ... without an express license agreement from NVIDIA CORPORATION is strictly prohibited" | the NVIDIA files: nothing without a separate agreement | **STOP: not open source**. **Overridden 2026-12-11 by the author: "This is a private case study so the stop is too strict."** (relayed by the coordinator; read as: research or evaluation use allowed for this test) |
| Pretrained weights (5 m and 30 m models) | add-on release 1.0 `styledem_weights.zip`; Google Drive folders 1Yxj0SF-6MnmlH5_Ce8j-DXmqyeyG5-Fu and 1fuZDELhNvHpZ9k8VaqvUfICX2HyGDf1A | none stated in either README or the release | unclear; they are trained with, and load through, the NVIDIA code | **STOP: unclear**. **Overridden 2026-12-11 by the author: "This is a private case study so the stop is too strict."** (relayed by the coordinator; read as: research or evaluation use allowed for this test) |
| Training data (not used here) | IGN RGE ALTI 5 m; SRTM 30 m (from the research doc) | `unverified` (not needed once the code stops) | - | - |

Rule applied (BRIEF.md, Work folder): "A non-commercial or unclear licence is a stop: record it and don't use that code."

## Author's ruling, 2026-12-11 (word for word, relayed by the coordinator)

"This is a private case study so the stop is too strict."

How the launching session reads it: research or evaluation use is allowed for this test, for the NVIDIA-licensed code and for the weights with no stated licence.

**Nothing from StyleDEM may ship.** That covers its code, its weights, and any terrain decoded by it. The NVIDIA clause 3.3 limit (research or evaluation only) still applies to all of it, and the weights still have no licence. Everything downloaded is in `ext\`, which is git-ignored (`.gitignore:104`, `.scratch/comparison-step/*/ext/`).

## Where StyleDEM-derived files are kept (added 2026-12-11, after review)

Git-ignored, so they stay on this machine: `ext\` (code, weights, venv), `out\*.npy` (decoded terrain and latents), `out\try*.png` and `result.png` (pictures of decoded terrain). See `.gitignore`. Only the licence-stop picture (`out\licence_stop.png`, no StyleDEM output in it), the notes and our own scripts are committed.
