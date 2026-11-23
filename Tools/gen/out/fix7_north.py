"""North cliff measures (fix 7): cliff top (gen.faults.cliff_top) and steep (>25 deg, east-facing) span per row, 2400-4000 N; cells over 45 deg in the north box."""
import sys
import numpy as np
from scipy import ndimage as ndi
from gen.faults import cliff_top
from relief import steps


def meas(z):
    gy, gx = np.gradient(ndi.gaussian_filter(z, 1), 20.0)
    s = np.degrees(np.arctan(np.hypot(gx, gy)))
    t = cliff_top(z)
    rows = {}
    for n in range(4000, 2300, -200):
        i = min(199, int((4000 - n) / 20))
        e = np.nonzero((s[i] > 25) & (gx[i] < 0))[0]; e = e[(e > 40) & (e < 150)]
        rows[n] = (int(t[i] * 20), int(e.min() * 20) if len(e) else -1, int(e.max() * 20) if len(e) else -1)
    raw = np.degrees(np.arctan(np.hypot(*np.gradient(z, 20.0))))
    box = raw[0:int(1400 / 20), int(1000 / 20):int(3000 / 20)]
    return rows, int((box > 45).sum()), round(float(box.max()), 1)


for t, z in [("C3", steps.c3())] + [(t, np.load(f"gen/out/{t}_z.npy").astype(float)) for t in sys.argv[1:]]:
    rows, n45, mx = meas(z)
    print(f"{t:10s} cells>45 (N 2600-4000, E 1000-3000) {n45}, max {mx} deg")
    print("   N: cliff top E, steep span E  " + "  ".join(f"{n}:{a}/{b}-{c}" for n, (a, b, c) in rows.items()))
