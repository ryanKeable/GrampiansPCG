"""Pictures for the author: a result next to C3 (hillshade with crest, cliff and floor marks, plus hard rock at the surface),
and the top-N contact sheet the calibration loop ends a batch with. Uses the frozen forms.panel read-only.
    Tools/.venv/Scripts/python.exe -m gen.render gen/out/s14_seed42      # writes <tag>_vs_C3.png
"""
import json
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from gen import common as cm
from relief import forms

MARKS = {"crest", "steep", "flat"}


def vs_c3(z, hard, title, path):
    c3 = cm.to20(cm.load_windows(("C3",))["C3"]); z20 = cm.to20(z)
    fig, ax = plt.subplots(1, 3, figsize=(12, 4.3), dpi=110)
    forms.panel(ax[0], c3, forms.marks(c3), (0, 4000, 0, 4000), MARKS, "C3 (real, Vicmap 10 m DEM)")
    forms.panel(ax[1], z20, forms.marks(z20), (0, 4000, 0, 4000), MARKS, title)
    ax[2].imshow(hard, cmap="gray_r", extent=[0, 4000, 0, 4000]); ax[2].set_xticks([]); ax[2].set_yticks([])
    ax[2].set_title("Stage 1: hard rock at the surface (black)", fontsize=7, pad=2)
    fig.text(0.5, 0.01, "North up, 4 x 4 km. Red line = crest; orange = cliff over 30 deg; blue = flat floor under 3 deg in the lowest 40 %.",
             ha="center", fontsize=7)
    fig.savefig(path, bbox_inches="tight"); plt.close(fig)
    return path


def contact_sheet(items, path, cols=5):
    """items: list of (z north-up, caption). The author reviews this after a batch (brief, calibration loop)."""
    rows = -(-len(items) // cols)
    fig, axs = plt.subplots(rows, cols, figsize=(2.4 * cols, 2.5 * rows), dpi=100, squeeze=False)
    for a in axs.ravel(): a.axis("off")
    for a, (z, cap) in zip(axs.ravel(), items):
        a.imshow(cm.hillshade(cm.to20(z), cm.CELL20), cmap="gray", vmin=0, vmax=1); a.set_title(cap, fontsize=7)
    fig.savefig(path, bbox_inches="tight"); plt.close(fig)
    return path


if __name__ == "__main__":
    tag = Path(sys.argv[1])
    rep = json.loads(tag.with_suffix(".json").read_text())
    s = rep.get("score", {}).get("total")
    title = f"Stage 1+4, Seed {rep['seed']}, {rep['steps']} steps" + (f", score {s:.2f}" if s is not None else "")
    print(vs_c3(np.load(f"{tag}_z.npy"), np.load(f"{tag}_hard.npy"), title, f"{tag}_vs_C3.png"))
