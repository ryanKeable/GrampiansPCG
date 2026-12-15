"""Criterion 5 restated (try 5): in a2_final's tracked-crest frame, per third: row top (max within +-200 m) change, max change of
ground >= 200 m east, lowest west change; plus the tracked numbers (reported, not gated) and criteria 1-3 drops. Usage: RUN [RUN ...]"""
import sys
from pathlib import Path
sys.path.insert(0, r"D:\Unreal\Projects\PGenAusLandscape\Tools")
import numpy as np
from relief import measures
O = Path(r"D:\Unreal\Projects\PGenAusLandscape\Tools\data\relief_out")
a = measures.seed_grid(O / "a2_final", 42); sa = measures.skeleton(a)
ra, ca = measures.crest(a); n = a.shape[0]; ia = dict(zip(ra, ca))
for run in sys.argv[1:]:
    b = measures.seed_grid(O / run, 42); sb = measures.skeleton(b); rb, cb = measures.crest(b)
    gy, gx = np.gradient(b, 20.0); sl = np.degrees(np.arctan(np.hypot(gx, gy)))
    print(run)
    for t, th in enumerate(measures.THIRDS):
        rows = [i for i in ia if t*n//3 <= i < (t+1)*n//3 and 15 <= ia[i] < a.shape[1]-15]
        top = np.median([b[i, ia[i]-10:ia[i]+11].max() - a[i, ia[i]-10:ia[i]+11].max() for i in rows])
        east = max(np.abs(b[i, ia[i]+10:] - a[i, ia[i]+10:]).max() for i in rows)
        k = (rb >= t*n//3) & (rb < (t+1)*n//3) & (cb >= 31) & (cb < b.shape[1]-15); r_, c_ = rb[k], cb[k]
        d = [np.median(b[r_, c_] - b[r_, c_-o]) for o in (5, 10, 15, 30)]
        e300 = np.median(b[r_, c_] - b[r_, c_+15])
        brk = np.degrees(np.arctan(d[1] / 200)) - np.degrees(np.arctan((d[3] - d[2]) / 300))
        print(f"  {th:6}: rowtop {top:+.1f}  east>=200 max {east:.1f}  lowW {sb[th]['lowest_west_m'] - sa[th]['lowest_west_m']:+.1f}"
              f" | tracked crest {sb[th]['crest_height_m'] - sa[th]['crest_height_m']:+.0f}  east300 {e300:.0f}"
              f" | drop {'/'.join(f'{x:.0f}' for x in d)}  break(0-200 vs 300-600) {brk:+.1f} deg")
