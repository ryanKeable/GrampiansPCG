"""Recompute 4b and 4c from steps4_lines.npz with the ridge gap (9.4-11.0 km north of the ring's
south edge, strip rows 250-330 at 20 m) left out. Same thresholds as steps4.py.
Usage: python steps4_nogap.py <out_dir>"""
import json, sys
import numpy as np
d = np.load(sys.argv[1] + "/steps4_lines.npz")
off, ch, keep = d["off"], d["ch"], d["keep"]
nr = len(off); ys = 16000 - np.arange(nr) * 20.0
gap = np.zeros(nr, bool); gap[250:330] = True
res = {}
# 4b: 4 km windows that don't touch the gap or C3 (+-2 km)
ch_ = []
for s in range(0, nr - 200 + 1, 10):
    w = np.arange(s, s + 200)
    if gap[w].any():
        continue
    y_n = ys[s]; y_s = ys[s + 199]
    if y_s < 10000 and y_n > 2000:
        continue
    ch_.append((float(y_s), float(y_n), float(np.ptp(off[w]))))
c3 = float(np.ptp(off[400:600]))
mx = max(v for *_, v in ch_)
res["4b"] = {"C3_offset_change_m": c3, "other_windows": len(ch_), "other_max_change_m": mx,
             "verdict": "placed in C3" if c3 > 2 * mx else "swept" if mx >= 500 else "unclear",
             "offset_m_by_part": {"south cell (0-4 km)": [float(off[600:800].min()), float(off[600:800].max())],
                                  "C3 (4-8 km)": [float(off[400:600].min()), float(off[400:600].max())],
                                  "between, ridge intact (8-9.4 km)": [float(off[330:400].min()), float(off[330:400].max())],
                                  "C5 (12-16 km)": [float(off[0:200].min()), float(off[0:200].max())]}}
# 4c: peaks outside the gap
pk = [r for r in keep if not gap[r] and ch[r] - np.convolve(ch, np.ones(101) / 101, mode="same")[r] > 0]
segs = [[r for r in pk if r >= 330], [r for r in pk if r < 250]]
sp = np.concatenate([np.diff(np.array(sorted(s)) * 20.0) for s in segs if len(s) > 1])
res["4c"] = {"peaks": len(pk), "spacing_m_min_median_max": [float(sp.min()), float(np.median(sp)), float(sp.max())],
             "spacing_cv": float(sp.std() / sp.mean()),
             "verdict": "rhythmic" if sp.std() / sp.mean() < 0.25 else "irregular"}
json.dump(res, open(sys.argv[1] + "/steps4_nogap.json", "w"), indent=1)
print(json.dumps(res, indent=1))
