"""result.png: forward result (C3 window) beside C3 and C5, all as 20 m block-mean hillshades,
same light (315 deg / 45 deg), same grey scale. Usage: python render.py <tag> [<tag> ...] -> out/<tags>.png"""
import sys

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from common import load, block_mean, hillshade

OUT = r"D:\Unreal\Projects\PGenAusLandscape\.scratch\comparison-step\15-uplift\out"


def hs20(z10):
    return hillshade(block_mean(z10, 2), 20.0)


def main(tags, dest):
    """tags: forward runs to show first."""
    dem = load()
    c3 = dem[3600:4000, 2800:3200]
    c5 = dem[2800:3200, 2800:3200]
    runs = [(t, np.load(f"{OUT}/fwd_{t}.npz")) for t in tags]
    kinv = runs[0][1]["kinv"][200:600, 300:700]
    n = len(runs) + 3
    fig, axs = plt.subplots(1, n, figsize=(5.2 * n, 5.9))
    ext = [0, 4, 4, 0]
    for k, (t, d) in enumerate(runs):
        z = d["z"][200:600, 300:700]
        axs[k].imshow(hs20(z), cmap="gray", vmin=0, vmax=1, extent=ext)
        lab = {"try1": "try 1: from nearly flat (the test)", "try2": "try 2: from C3 itself (code check)"}.get(t, t)
        axs[k].set_title(f"{lab}\nsteady state, C3 window, {z.min():.0f}-{z.max():.0f} m")
    axs[n - 3].imshow(hs20(c3), cmap="gray", vmin=0, vmax=1, extent=ext)
    axs[n - 3].set_title(f"C3 (real)\nrelief {c3.min():.0f}-{c3.max():.0f} m")
    axs[n - 2].imshow(hs20(c5), cmap="gray", vmin=0, vmax=1, extent=ext)
    axs[n - 2].set_title(f"C5 (real, 8 km north)\nrelief {c5.min():.0f}-{c5.max():.0f} m")
    im = axs[n - 1].imshow(np.log10(np.clip(kinv, 1e-3, None)), cmap="magma", extent=ext)
    axs[n - 1].set_title("input: U/K map inverted from C3\nlog10, n = 1, m = 0.45")
    fig.colorbar(im, ax=axs[n - 1], fraction=0.046)
    for a in axs:
        a.set_xlabel("km east"); a.set_ylabel("km south")
    fig.suptitle("Test 15: 20 m block-mean hillshades, light from NW 315 deg / 45 deg, same grey scale", fontsize=12)
    fig.tight_layout()
    fig.savefig(dest, dpi=80)


if __name__ == "__main__":
    tags = sys.argv[1:]
    dest = OUT.rsplit("\\", 1)[0] + "\\result.png" if tags[0] == "--result" else None
    tags = tags[1:] if dest else tags
    main(tags, dest or f"{OUT}/" + "_".join(tags) + ".png")
