import sys; sys.path.insert(0, r"D:\Unreal\Projects\PGenAusLandscape\Tools")
import numpy as np
from pathlib import Path
from relief import measures
O = Path(r"D:\Unreal\Projects\PGenAusLandscape\Tools\data\relief_out")
for name in sys.argv[1:]:
    z = measures.seed_grid(O / name, 42); s = measures.skeleton(z)
    rows, cols = measures.crest(z); n = z.shape[0]; out = []
    for t, th in enumerate(measures.THIRDS):
        k = (rows >= t*n//3) & (rows < (t+1)*n//3) & (cols >= 15) & (cols < z.shape[1]-15); r, c = rows[k], cols[k]
        e = np.median(z[r, c] - z[r, c+15]); w = [np.median(z[r, c] - z[r, c-o]) for o in (5, 10, 15)]
        out.append(f"{th}: crest {s[th]['crest_height_m']:.0f} lowW {s[th]['lowest_west_m']:.0f} east300 {e:.0f} west {'/'.join(f'{x:.0f}' for x in w)}")
    print(f"{name:9} " + " | ".join(out))
