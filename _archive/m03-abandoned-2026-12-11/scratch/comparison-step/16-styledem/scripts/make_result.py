"""Picture for test 16: the run stopped at the licence check, so there is no decoded terrain.

Left: C3 and C5 as 20 m block-mean hillshades (light 315/45), the references a result would sit beside.
Right: the licence finding the stop rests on.
Usage: python make_result.py <dem.tif> <out.png>
"""
import sys
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from render_20m import load, block_mean, hillshade

CELLS = {"C3": (3600, 2800), "C5": (2800, 2800)}

ROWS = [
    ("Paper code repo (LIRIS GitLab)", "MIT (top level)", "ok"),
    ("  generator/ (StyleGAN2-ADA)", "NVIDIA Source Code Licence,\nnon-commercial only", "STOP"),
    ("  encoders/ (pSp)", "MIT + NVIDIA licence file", "STOP"),
    ("Blender add-on (inference)", "MIT tag, but bundles NVIDIA\ndnnlib/torch_utils: 'all rights reserved'", "STOP"),
    ("Pretrained weights (.zip / Drive)", "no licence stated", "STOP (unclear)"),
]


def main(dem, out):
    a = load(dem)
    fig = plt.figure(figsize=(16, 6.2), dpi=110)
    for i, (name, (r, c)) in enumerate(CELLS.items()):
        ax = fig.add_axes([0.01 + i * 0.25, 0.08, 0.24, 0.8])
        z = block_mean(a[r:r + 400, c:c + 400], 2)
        ax.imshow(hillshade(z, 20.0), cmap="gray", vmin=0, vmax=1)
        ax.set_title(f"{name} (real), 20 m block mean, light NW 45 deg", fontsize=10)
        ax.set_xticks([]); ax.set_yticks([])
    ax = fig.add_axes([0.52, 0.05, 0.47, 0.86]); ax.axis("off")
    ax.set_title("StyleDEM decode of C3: not made. Stopped at step 1, licence check", fontsize=12, loc="left")
    y = 0.9
    for comp, lic, verdict in ROWS:
        col = "#b00020" if verdict.startswith("STOP") else "#1b5e20"
        ax.text(0.0, y, comp, fontsize=10, va="top")
        ax.text(0.45, y, lic, fontsize=10, va="top")
        ax.text(0.86, y, verdict, fontsize=10, va="top", color=col, weight="bold")
        y -= 0.15
    ax.text(0.0, 0.08, "NVIDIA clause 3.3: 'only may be used ... non-commercially ... for research or\n"
            "evaluation purposes only.' The brief: a non-commercial or unclear licence is a stop.",
            fontsize=9.5, va="top", style="italic")
    fig.savefig(out)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
