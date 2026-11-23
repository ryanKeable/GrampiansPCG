"""Middle face per 200 m band (800-2200 N), the fix 9 reviewer's measures: median width (m) over 30 and over 25 deg in the run east of the cliff top,
and mean slope 140-260 m east of the cliff top. Usage: fix7_face.py tag ..."""
import sys
import numpy as np
from scipy import ndimage as ndi
from gen.faults import cliff_top
from relief import steps


def run(s, i, j0, deg):
    j = j0
    while j < 199 and s[i, j] < deg and j < j0 + 10:
        j += 1
    k = j
    while k < 199 and s[i, k] >= deg:
        k += 1
    return (k - j) * 20


for t, z in [("C3", steps.c3())] + [(t, np.load(f"gen/out/{t}_z.npy").astype(float)) for t in sys.argv[1:]]:
    gy, gx = np.gradient(ndi.gaussian_filter(z, 1), 20.0)
    s = np.degrees(np.arctan(np.hypot(gx, gy)))
    top = cliff_top(z)
    out = []
    for n0 in range(800, 2200, 200):
        rows = range(int((4000 - n0 - 200) / 20), int((4000 - n0) / 20))
        w30 = np.median([run(s, i, top[i], 30) for i in rows])
        w25 = np.median([run(s, i, top[i], 25) for i in rows])
        m = np.mean([s[i, top[i] + 7:top[i] + 13].mean() for i in rows])
        out.append(f"{n0}:{w30:.0f}/{w25:.0f}/{m:.0f}")
    print(f"{t:10s}", " ".join(out), "  (band: w30/w25/slope 140-260 m)")
