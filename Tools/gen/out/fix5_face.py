"""Face width (m of ground over 30 deg, east-facing, in one run through the cliff top) per row band, and crest height. Usage: fix5_face.py tag ..."""
import sys
import numpy as np
from scipy import ndimage as ndi
from gen.faults import cliff_top
from relief import steps


def face(z, n0=1000, n1=2100):
    gy, gx = np.gradient(ndi.gaussian_filter(z, 1), 20.0)
    s = np.degrees(np.arctan(np.hypot(gx, gy)))
    top = cliff_top(z)
    w = []
    for i in range(int((4000 - n1) / 20), int((4000 - n0) / 20)):
        j = top[i]
        while j < 199 and s[i, j] < 30 and j < top[i] + 10:
            j += 1
        k = j
        while k < 199 and s[i, k] >= 30:
            k += 1
        w.append((k - j) * 20)
    return int(np.median(w)), int(np.percentile(w, 90))


for t, z in [("C3", steps.c3())] + [(t, np.load(f"gen/out/{t}_z.npy").astype(float)) for t in sys.argv[1:]]:
    print(f"{t:16s} face>30deg width median/p90 1000-2100 N {face(z)}  2100-3000 N {face(z, 2100, 3000)}  0-1000 N {face(z, 0, 1000)}")
