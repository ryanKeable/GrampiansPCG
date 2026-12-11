# Test 16, StyleDEM, day 1: note

**Fail (my claim). Encoding C3 into the model's latent code and decoding it does not keep C3. The cliff band is lost and the dip-slope valleys smear. Only the broad asymmetry survives. The run that keeps most of C3 (try 3) copies the input's layout at 80 m, so it doesn't show that a Seed in latent space could hold this country.**

Picture: `result.png`. It shows three decodes beside C3 and C5, all as 20 m block-mean hillshades: same light (from the north-west, 45 deg), same grey scale. I read the rendered PNG. The first licence-stop picture is kept as `out\licence_stop.png`. Each try's own picture is `out\try1.png`, `out\try2.png` and `out\try3.png`.

| Try | What changed | Cuesta asymmetry | Cliff band | Dip-slope valleys (west side) |
|---|---|---|---|---|
| 1 | Latent code only: the encoder gives the W+ code (18 x 512 numbers), and the generator decodes from it alone. This is the "Seed as a point in latent space" case. | Roughly kept: the ridge line is there, darker on the east | Gone. A soft, wide dark smear, no crags | Faint and smeared |
| 2 | Latent code plus the encoder's 16 x 16 feature maps (320 m cells), the add-on's default | Kept and strong: steep east wall, gentle west | A smooth, continuous dark wall, not crags. The bench and its lobed edge east of the scarp are gone | Lumpy, not the cross-slope valleys |
| 3 | Latent code plus 64 x 64 maps (80 m cells), the add-on's "only small changes" end | Kept | Partly: the crag cluster in the north is there, but the south half is a soft strip | Present but softer than C3 |

My reading: the model keeps what the encoder hands it. It does not rebuild the cliff band or the valleys from its latent code, which means the France-trained network has no prior for them. That fits the ticket's main risk, but the reason is `unverified`. Try 3 looks closest to C3, but it is mostly a blurred copy, and so not new country.

## Licence ruling
The run first stopped at the licence check (NVIDIA non-commercial code, weights with no licence). The author then ruled, 2026-12-11, word for word (relayed by the coordinator): **"This is a private case study so the stop is too strict."** I read that as allowing research or evaluation use for this test. Nothing from StyleDEM may ship. Details are beside each overridden row in `LICENCES.md`.

## What was run
- I downloaded the add-on release 1.0 and its weights zip from the official LIRIS GitLab release, and hashed them before loading. URLs, hashes and versions are in `ext-manifest.md`. Only `styledem_5m.pt` was used.
- **Loading weights:** StyleGAN2-ADA and pSp checkpoints are Python pickles, and loading a pickle normally runs code inside it. I loaded `styledem_5m.pt` with `torch.load(..., weights_only=True)`, which only rebuilds tensors and plain dicts and refuses anything else. It loaded without error, so no pickled code ran. The network classes came from the add-on's source files, run from the venv with `python -I`.
- `scripts\run_styledem.py` (my own script) does the encode and decode. The input is a 5.12 km window centred on C3 (DEM rows 3544-4056, cols 2744-3256, 10 m), which is the 5 m model's patch size. It is min-max scaled to 0-1 and resized to 256 x 256, as the add-on does. The output is 1024 x 1024 at 5 m, scaled linearly back to the window's height range (the model only sees relative height). The NVIDIA custom CUDA ops were switched to their built-in reference versions, because this machine has no CUDA compiler. The run had `randomize_noise=False` and used peak GPU memory of about 1.8 GB on the 12 GB RTX 3060.
- `scripts\make_compare.py` crops the C3 part (5 m rows and cols 112-912) and block-means it 4 x 4 to 20 m. It renders with a copy of `render_20m.py`, at the same light and grey scale as C3 and C5.
- Command per try: `ext\venv\Scripts\python.exe -I scripts\run_styledem.py ext\styledem_weights\styledem_5m.pt <none|16|64> out\tryN_decode.npy`
- Tries: 3, the limit. Each try changed only the feature-map level, and each made a visible change, so the stop after 2 tries with no visible change did not apply.

## Unverified
- Why the cliff band and the valleys are lost: no prior from France, the 256-pixel encoder input (20 m), or both.
- Whether the paper's own code path (not the Blender add-on), or a different input window or crop, would decode better.
- Whether bilinear resizing of the input, and the linear rescale of the output, change what the hillshade shows.
- The licences of the IGN RGE ALTI and SRTM training data.

## Could not do
- Nothing blocked within day 1. Day 2 (varying the latent code from a Seed) waits for the author's judgement, per the brief.

## For the author
- Does try 1 (the latent-only round trip) settle this as a fail, or is the try 3 kind of near-copy worth a day 2? If it is, day 2 would vary only the latent code on top of copied 80 m layout. That is closer to texture transfer than to new country.
