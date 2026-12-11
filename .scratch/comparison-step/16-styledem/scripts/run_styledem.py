"""Test 16, day 1: encode the C3 window with StyleDEM's 5 m model and decode it.

Run with the ext venv and -I:  ext\\venv\\Scripts\\python.exe -I scripts\\run_styledem.py <ckpt> <f_res|none> <out.npy>
Input: a 5.12 km window centred on C3 (DEM rows 3544-4056, cols 2744-3256, 10 m), the model's patch size.
Output: the decoded heights at 5 m (1024 x 1024), rescaled linearly to the window's min and max
(the add-on works on 0-1 normalised heights, so absolute height is not part of the model).
"""
import sys, os, math
from argparse import Namespace
HERE = os.path.dirname(os.path.abspath(__file__))
ADDON = os.path.join(HERE, "..", "ext", "addon", "styledem-blender-addon")
sys.path.insert(0, ADDON)

import numpy as np
import cv2
import torch
from PIL import Image

from styledem.torch_utils.ops import upfirdn2d, bias_act
upfirdn2d._init = lambda: False          # use the reference ops; no CUDA compiler here
bias_act._init = lambda: False
from styledem.models import psp as psp_mod

DEM = "D:/Unreal/Projects/PGenAusLandscape/Tools/data/grampians_clip_dem10m.tif"
R0, C0, N = 3544, 2744, 512


def main(ckpt_path, f_res, out):
    dem = np.array(Image.open(DEM), dtype=np.float64)
    win = dem[R0:R0 + N, C0:C0 + N]
    lo, hi = win.min(), win.max()
    x = (win - lo) / (hi - lo)
    x = cv2.resize(x, (256, 256))                          # as the add-on's __prepare_input
    xt = torch.from_numpy(x)[None, None].float().cuda()

    ckpt = torch.load(ckpt_path, map_location="cpu", weights_only=True)
    opts = dict(ckpt["opts"])
    opts.update(checkpoint_path=None, device="cuda", resize_outputs=False, randomize_noise=False)
    opts.setdefault("learn_in_w", False)
    opts.setdefault("output_size", 1024)
    print("opts:", {k: opts[k] for k in ("encoder_type", "output_size", "start_from_latent_avg", "learn_in_w") if k in opts})
    psp_mod.pSp.load_weights = lambda self: None           # load the state dicts ourselves, weights_only
    net = psp_mod.pSp(Namespace(**opts))
    sd = ckpt["state_dict"]
    net.encoder.load_state_dict(psp_mod.get_keys(sd, "encoder"), strict=True)
    net.decoder.load_state_dict(psp_mod.get_keys(sd, "decoder"), strict=True)
    net.latent_avg = ckpt["latent_avg"].cuda() if "latent_avg" in ckpt else None
    net = net.cuda().eval()
    net.f_res = None if f_res == "none" else int(f_res)
    with torch.no_grad():
        y, w = net(xt, resize=False, randomize_noise=False, return_latents=True)
    y = y[0, 0].cpu().numpy().astype(np.float64)
    print("latent W+ shape", tuple(w.shape), "output shape", y.shape, "raw range %.3f %.3f" % (y.min(), y.max()))
    print("peak GPU MiB %.0f" % (torch.cuda.max_memory_allocated() / 2**20))
    y = (y - y.min()) / (y.max() - y.min()) * (hi - lo) + lo
    np.save(out, y)
    np.save(out.replace(".npy", "_w.npy"), w.cpu().numpy())


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], sys.argv[3])
