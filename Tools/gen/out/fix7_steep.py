"""West-side wall check: cells over 45 deg west of the cliff top (gen.faults.cliff_top), and max slope. Usage: fix7_steep.py tag ..."""
import sys
import numpy as np
from gen.faults import cliff_top
from relief import steps
for t, z in [("C3", steps.c3())] + [(t, np.load(f"gen/out/{t}_z.npy").astype(float)) for t in sys.argv[1:]]:
    s = np.degrees(np.arctan(np.hypot(*np.gradient(z, 20.0))))
    w = np.arange(200)[None, :] < (cliff_top(z)[:, None] - 2)
    print(f"{t:10s} west cells>45 {int((s[w] > 45).sum()):3d}  >35 {int((s[w] > 35).sum()):4d}  max {s[w].max():.1f}  median {np.median(s[w]):.1f}")
