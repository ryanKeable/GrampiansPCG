"""Fault crop for revising round 2: C3 | before | after over a box, hillshade + 20 m contours (labels every 100 m), JPEG < 58 KB.
Usage (from Tools/, PYTHONPATH=.): python gen/out/fix7_crop.py out.jpg x0 x1 y0 y1 before_tag after_tag [title]   (tags read gen/out/<tag>_z.npy)"""
import sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from gen import common as cm, vision as vz
from relief import steps


def crop(path, box, tags, title=""):
    zs = [("C3", steps.c3())] + [(t, np.load(cm.GEN / "out" / f"{t}_z.npy").astype(float)) for t in tags]
    fig, ax = plt.subplots(1, len(zs), figsize=(10, 10 / len(zs) * (box[3] - box[2]) / (box[1] - box[0]) + 0.9))
    for a, (t, z) in zip(ax, zs):
        vz.panel(a, z, box, 20, 100, t)
    if title:
        fig.suptitle(title, fontsize=8.5)
    fig.tight_layout()
    return vz.save_jpeg(fig, path)


if __name__ == "__main__":
    a = sys.argv[1:]
    from pathlib import Path
    print(crop(Path(a[0]), tuple(float(v) for v in a[1:5]), a[5:7], " ".join(a[7:])))
