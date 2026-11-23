"""Joint grooves: crest-zone E-W crease rows and joint-made closed hollows. Usage: fix7_joints.py tag ... (needs <tag>_z.npy and <tag>_nojoint_z.npy if given)."""
import sys
import numpy as np
from scipy import ndimage as ndi
from relief import steps


def crease(z, cols=slice(45, 85)):
    return np.abs(z[:-2, cols] + z[2:, cols] - 2 * z[1:-1, cols]).mean(1)


def hollows(z):
    f = ndi.grey_closing(z, size=(7, 7))       # fill pits narrower than 140 m
    lab, n = ndi.label((f - z) > 2)
    return n, float((f - z).max())


for t, z in [("C3", steps.c3())] + [(t, np.load(f"gen/out/{t}_z.npy").astype(float)) for t in sys.argv[1:]]:
    c = crease(z)
    top = np.argsort(c)[-4:][::-1]
    print(f"{t:10s} crease max {c.max():.1f} p99 {np.percentile(c, 99):.1f} top rows", " ".join(f"{int(4000 - (i + 1.5) * 20)}N" for i in top),
          " | hollows>2m %d, deepest %.1f m" % hollows(z))
