"""Fix 13 measures: spikes (>3 m above all 8 neighbours) in the crest band, drop over 40 m east and west of the crest (median), crest top per 400 m.
Usage: fix7_lip.py tag ...  (north-up arrays; crest column = row max west of 2200 E)"""
import sys
import numpy as np
from relief import steps
def m(z, t):
    nb = np.stack([np.roll(np.roll(z, a, 0), b, 1) for a in (-1, 0, 1) for b in (-1, 0, 1) if a or b])
    sp = (z - nb.max(0)) > 3; sp[[0, -1], :] = sp[:, [0, -1]] = False
    cc = z[:, :110].argmax(1); R = np.arange(1, 199)
    band = np.zeros_like(sp)
    for i in R: band[i, max(cc[i] - 8, 0):cc[i] + 4] = True
    e = np.median(z[R, cc[R]] - z[R, np.minimum(cc[R] + 2, 199)]); w = np.median(z[R, cc[R]] - z[R, np.maximum(cc[R] - 2, 0)])
    tops = [int(z[i:i + 20, :110].max()) for i in range(0, 200, 20)]
    print(f"{t:8s} spikes {int((sp & band).sum()):3d} | drop 40 m E {e:5.1f} W {w:5.1f} | crest tops N->S {tops}")
m(steps.c3(), "C3")
for t in sys.argv[1:]:
    m(np.load(f"gen/out/{t}_z.npy").astype(float), t)
