"""West-slope rms and mean against C3 per 400 m band (0-1300 E), the fix 8 reviewer's measure; plus rows with a >20 m rise in one cell west of the crest."""
import sys
import numpy as np
from relief import steps
z3 = steps.c3()
for t in sys.argv[1:]:
    z = np.load(f"gen/out/{t}_z.npy").astype(float)
    out = []
    for n0 in range(0, 4000, 400):
        a = slice(int((4000 - n0 - 400) / 20), int((4000 - n0) / 20))
        d = z[a, :65] - z3[a, :65]
        out.append(f"{n0}:{np.sqrt((d**2).mean()):.1f}/{d.mean():+.0f}")
    step = sum(1 for i in range(200) if (np.diff(z[i, :75]) > 20).any())
    step2 = sum(1 for i in range(40, 120) if (np.diff(z[i, :75]) > 20).any())
    print(f"{t:12s}", " ".join(out), " rows>20m step", step, "(1600-3200 N:", step2, ")")
    for n0 in (2000, 2200, 2400):
        a = slice(int((4000 - n0 - 100) / 20), int((4000 - n0 + 100) / 20))
        p = z[a, :65].mean(0)
        dep = max(min(p[max(0, i - 20):i].max(initial=-1e9), p[i + 1:i + 21].max(initial=-1e9)) - p[i] for i in range(1, 64))
        print(f"   foot trough {n0} N: {max(dep, 0):.1f} m")
