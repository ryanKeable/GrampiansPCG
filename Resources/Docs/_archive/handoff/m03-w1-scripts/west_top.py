"""West steep top measures per third: west drop below the tracked crest at 100/200/300/600 m, slope per band, share of ground
> 20 deg within 200 m west. Fields: C2-C6, Seed 42 export (a2_final), and Seed 42 macro at MACRO_SIGMA_M 120 vs 25 (cause check)."""
import sys
import numpy as np
sys.path.insert(0, r"D:\Unreal\Projects\PGenAusLandscape\Tools")
from relief import measures, visual_audit as VA, macro as M
from pathlib import Path

C = 20.0
OFF = (5, 10, 15, 30)   # cells: 100, 200, 300, 600 m


def stats(z):
    rows, cols = measures.crest(z)
    n = z.shape[0]
    gy, gx = np.gradient(z, C)
    sl = np.degrees(np.arctan(np.hypot(gx, gy)))
    out = {}
    for t, name in enumerate(measures.THIRDS):
        k = (rows >= t * n // 3) & (rows < (t + 1) * n // 3) & (cols >= 31)
        r, c = rows[k], cols[k]
        d = [float(np.median(z[r, c] - z[r, c - o])) for o in OFF]
        bands = np.diff([0.0] + d) / np.diff([0] + [o * C for o in OFF])
        steep = np.mean([np.mean(sl[i, j - 10:j] > 20) for i, j in zip(r, c)])
        out[name] = (d, [float(np.degrees(np.arctan(b))) for b in bands], float(steep))
    return out


def show(name, s):
    print(f"{name:14}" + "  ".join(f"{t[0]}: drop {'/'.join(f'{x:.0f}' for x in v[0])}  deg {'/'.join(f'{x:.0f}' for x in v[1])}  >20 {v[2]:.0%}"
                                     for t, v in s.items()))


for w, z in VA.windows20().items():
    show(w, stats(z))
show("s42 export", stats(measures.seed_grid(Path(r"D:\Unreal\Projects\PGenAusLandscape\Tools\data\relief_out\a2_final"), 42)))
r = M.GrampiansRecipe(cell_m=4.0)
show("s42 macro120", stats(VA.to20(M.macro(r))))
M.MACRO_SIGMA_M = 25.0
show("s42 macro25", stats(VA.to20(M.macro(r))))
