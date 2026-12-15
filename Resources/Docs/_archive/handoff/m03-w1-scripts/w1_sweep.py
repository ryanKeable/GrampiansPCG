"""Try 4 sweep, macro only at 4 m -> 20 m: per third crest height (row max within +-10 cells of the off-run crest), lip change
(1-5 cells east of the off crest), west drop 100/200/300 m below the off crest. Variants: off, try 3, rounded crest widths."""
import sys, time
from dataclasses import replace
sys.path.insert(0, r"D:\Unreal\Projects\PGenAusLandscape\Tools")
import numpy as np
from relief import visual_audit as VA, macro as M, measures
base = M.GrampiansRecipe(cell_m=4.0)
t0 = time.time()
z0 = VA.to20(M.macro(replace(base, west_top_width_m=0.0)))
print(f"one macro {time.time()-t0:.0f}s", flush=True)
rows, cols = measures.crest(z0); n = z0.shape[0]
def rep(name, z):
    out = []
    for t, nm in enumerate(measures.THIRDS):
        k = (rows >= t * n // 3) & (rows < (t + 1) * n // 3) & (cols >= 16) & (cols < z.shape[1] - 6)
        r, c = rows[k], cols[k]
        cr = np.median([z[i, j-10:j+11].max() - z0[i, j-10:j+11].max() for i, j in zip(r, c)])
        lip = np.median([(z[i, j+1:j+6] - z0[i, j+1:j+6]).min() for i, j in zip(r, c)])
        d = [np.median(z[r, c] - z[r, c - o]) for o in (5, 10, 15)]
        out.append(f"{nm}: crest {cr:+.0f} lip {lip:+.0f} drop {'/'.join(f'{x:.0f}' for x in d)}")
    print(f"{name:10}" + "  ".join(out), flush=True)
rep("off", z0)
for rr in sys.argv[1:]:
    rep(f"round {rr}", VA.to20(M.macro(replace(base, west_top_round_m=float(rr)))))
