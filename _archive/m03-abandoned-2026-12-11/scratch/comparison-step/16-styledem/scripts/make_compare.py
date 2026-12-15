"""Decoded C3 beside the real C3 and C5: 20 m block-mean hillshades, light NW 45 deg, one grey scale (0-1).

Usage: python make_compare.py <out.png> <label1> <decode1.npy> [<label2> <decode2.npy> ...]
A decode is 1024 x 1024 at 5 m over the 5.12 km window (DEM rows 3544.., cols 2744..);
the C3 part is 5 m rows/cols 112-912, block-meaned 4 x 4 to 20 m.
"""
import sys
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from render_20m import load, block_mean, hillshade

DEM = "D:/Unreal/Projects/PGenAusLandscape/Tools/data/grampians_clip_dem10m.tif"


def main(out, pairs):
    a = load(DEM)
    panels = []
    for label, path in pairs:
        y = np.load(path)[112:912, 112:912]
        panels.append((label, block_mean(y, 4)))
    panels.append(("C3 (real)", block_mean(a[3600:4000, 2800:3200], 2)))
    panels.append(("C5 (real, same ridge 8 km north)", block_mean(a[2800:3200, 2800:3200], 2)))
    n = len(panels)
    fig, axs = plt.subplots(1, n, figsize=(5.2 * n, 6.0), dpi=110)
    for ax, (label, z) in zip(axs, panels):
        ax.imshow(hillshade(z, 20.0), cmap="gray", vmin=0, vmax=1)
        ax.set_title(f"{label}\n20 m block mean, light NW 45 deg, {z.min():.0f}-{z.max():.0f} m", fontsize=10)
        ax.set_xticks([]); ax.set_yticks([])
    fig.subplots_adjust(left=0.01, right=0.99, bottom=0.02, top=0.86, wspace=0.03)
    fig.savefig(out)


if __name__ == "__main__":
    args = sys.argv[2:]
    main(sys.argv[1], list(zip(args[0::2], args[1::2])))
