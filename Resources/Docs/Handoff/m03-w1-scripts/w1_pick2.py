import sys; sys.path.insert(0, r"D:\Unreal\Projects\PGenAusLandscape\Tools")
import numpy as np
from pathlib import Path
from relief import measures
a = measures.seed_grid(Path(r"D:\Unreal\Projects\PGenAusLandscape\Tools\data\relief_out\a2_final"), 42); b = np.load(sys.argv[1])
ra, ca = measures.crest(a); rb, cb = measures.crest(b); n = a.shape[0]
ia = dict(zip(ra, ca)); ib = dict(zip(rb, cb))
for t, th in enumerate(measures.THIRDS):
    rows = [i for i in ia if i in ib and t*n//3 <= i < (t+1)*n//3 and 15 <= ia[i] < a.shape[1]-15]
    mv = np.array([ib[i] - ia[i] for i in rows]) * 20
    top = np.median([b[i, ia[i]-10:ia[i]+11].max() - a[i, ia[i]-10:ia[i]+11].max() for i in rows])
    east = np.array([b[i, ia[i]+10:] - a[i, ia[i]+10:] for i in rows], dtype=object)
    em = max(np.abs(e).max() for e in east)
    e300 = np.median([b[i, ia[i]+15] - a[i, ia[i]+15] for i in rows])
    print(f"{th}: crest moved median {np.median(mv):+.0f} m (|>100 m| {np.mean(np.abs(mv) > 100):.0%}), row top {top:+.1f} m, ground 300 m east of old crest {e300:+.1f} m, max change >=200 m east {em:.1f} m")
