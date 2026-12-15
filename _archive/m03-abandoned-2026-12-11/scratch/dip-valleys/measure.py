"""Dip-slope valleys on C3 (and C5), read-only. 20 m panels from Tools/compare (north up).
Method (04's check c, extended): along lines parallel to the crest at 200, 400, ... 1400 m west of
it, the profile along y (blur sigma 40 m, minus a 1 km running mean); valleys = minima that are the
lowest point within +-150 m and at least 10 m below the lower flanking maximum. Minima are linked
across offsets when within 160 m in y, giving each valley's length (west from the crest), its
splay (change of y per km west, i.e. its bearing off due west), its depth and width at 600 m.
Run from Tools/: .venv/Scripts/python.exe ../.scratch/dip-valleys/measure.py  -> out/valleys.json"""
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path.cwd()))
from compare.sheet import blur, crest_line, load_real  # noqa: E402

OUT = Path(__file__).resolve().parent / "out"
C = 20.0
OFFS = list(range(200, 1601, 200))


def minima(prof):
    found = []
    for i in range(8, len(prof) - 8):
        w = prof[max(0, i - 8): i + 9]
        if prof[i] != w.min():
            continue
        left, right = prof[:i], prof[i + 1:]
        lo = max(0, i - 40)
        lm, rm = prof[lo:i].max() if i > lo else prof[i], prof[i + 1:i + 41].max() if i + 1 < len(prof) else prof[i]
        depth = min(lm, rm) - prof[i]
        if depth >= 10:
            li = lo + int(np.argmax(prof[lo:i])); ri = i + 1 + int(np.argmax(prof[i + 1:i + 41]))
            found.append((i, depth, (ri - li) * C))
    return found


def read(z):
    """The valleys on one 20 m panel (200 x 200, row 0 north), crest found by 04's tracker."""
    zb = blur(z, 2.0)
    cf = crest_line(z)  # crest column per row
    rows = np.arange(z.shape[0])
    per = {}
    for off in OFFS:
        cols = np.clip(np.round(cf - off / C).astype(int), 0, z.shape[1] - 1)
        ok = (cf - off / C) >= 0
        prof = zb[rows, cols]
        k = 50
        trend = np.convolve(np.pad(prof, k, mode="edge"), np.ones(2 * k + 1) / (2 * k + 1), mode="valid")
        p = prof - trend
        per[off] = [(r, d, w) for r, d, w in minima(p) if ok[r]]
    # link across offsets starting from 200 m
    valleys = []
    for r0, d0, w0 in per[OFFS[0]] + per[OFFS[1]]:
        if any(abs(v["rows"][0] - r0) < 8 for v in valleys):
            continue
        track = [(OFFS[0] if (r0, d0, w0) in per[OFFS[0]] else OFFS[1], r0, d0, w0)]
        for off in OFFS[OFFS.index(track[0][0]) + 1:]:
            cand = [m for m in per[off] if abs(m[0] - track[-1][1]) * C <= 160]
            if not cand:
                break
            m = min(cand, key=lambda m: abs(m[0] - track[-1][1]))
            track.append((off, *m))
        if len(track) < 2:
            continue
        offs = np.array([t[0] for t in track]); ys = (z.shape[0] - np.array([t[1] for t in track]) - 0.5) * C
        splay = np.polyfit(offs, ys, 1)[0] * 1000 if len(track) > 2 else float((ys[-1] - ys[0]) / (offs[-1] - offs[0]) * 1000)
        at600 = [t for t in track if t[0] == 600]
        valleys.append({"y_head_m": round(float(ys[0])), "rows": [int(t[1]) for t in track],
                        "length_m": int(offs[-1] - track[0][0] + 200), "splay_m_per_km": round(float(splay)),
                        "depth_m": round(float(at600[0][2] if at600 else track[0][2]), 1),
                        "width_m": round(float(at600[0][3] if at600 else track[0][3]))})
    valleys.sort(key=lambda v: v["y_head_m"])
    ys = np.array([v["y_head_m"] for v in valleys])
    return {"count": len(valleys), "valleys": [{k: v for k, v in x.items() if k != "rows"} for x in valleys],
                 "spacing_m": np.diff(ys).round().tolist(),
                 "length_m_p10_50_90": np.percentile([v["length_m"] for v in valleys], [10, 50, 90]).round().tolist(),
                 "depth_m_p10_50_90": np.percentile([v["depth_m"] for v in valleys], [10, 50, 90]).round(1).tolist(),
                 "width_m_p10_50_90": np.percentile([v["width_m"] for v in valleys], [10, 50, 90]).round().tolist(),
                 "splay_m_per_km_p10_50_90": np.percentile([v["splay_m_per_km"] for v in valleys], [10, 50, 90]).round().tolist()}


if __name__ == "__main__":
    res = {name: read(z) for name, z in load_real().items()}
    (OUT / "valleys.json").write_text(json.dumps(res, indent=1))
    for n, r in res.items():
        print(n, {k: v for k, v in r.items() if k != "valleys"})
