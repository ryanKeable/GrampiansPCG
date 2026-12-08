"""Form 6 measure: the main crest's height along strike and its plan line, per Seed and on C3 (C3 reading shapes 1 and 2).
Run: python -m relief.tests.crest_row RUN 42 101 202   (from Tools/; C3 is always the first row)
On the 20 m north-up field (visual_audit frame), crest tracked by visual_audit.compass_crest:
- profile: crest height every 250 m along y (south to north), lightly smoothed (60 m median along the line)
- top: the highest crest point (height, x, y) and its margin to the N edge (target: inside the Patch, C3 913 m at y ~3450, margin ~550 m)
- saddles: local minima of the crest profile at least SADDLE_MIN_M below the highest crest on both sides before higher ground (C3 3)
- x0/x2000/x4000: crest x (m from the W edge) averaged within 100 m of y 0, 2000 and 4000 (C3's N end 1500-2100)"""
import sys

import numpy as np
from scipy import ndimage

from relief import measures, visual_audit as va

CELL = 20.0
SADDLE_MIN_M = 30.0


def saddles(h, drop=SADDLE_MIN_M):
    """Indices and depths of minima in profile h whose lower side's highest point, before ground higher than h[i], is >= drop above h[i]."""
    out = []
    for i in range(1, h.size - 1):
        if not (h[i] < h[i - 1] and h[i] <= h[i + 1]):
            continue
        sides = []
        for seg in (h[:i][::-1], h[i + 1:]):
            stop = np.flatnonzero(seg < h[i])
            sides.append(seg[:stop[0]].max() if stop.size and stop[0] > 0 else (seg.max() if not stop.size else h[i]))
        d = min(sides) - h[i]
        if d >= drop:
            out.append((i, d))
    return out


def crest(zn):
    """Per-row crest (rows north-up) as (y m from the S edge, x m from the W edge, height m), sorted south to north."""
    cc = va.compass_crest(zn)
    if cc is None:
        return None
    a, b, rows_are_lines = cc
    r, c = (a, b) if rows_are_lines else (b, a)
    h = ndimage.median_filter(zn[r, c].astype(float), 3, mode="nearest")
    y, x = 4000 - (r + 0.5) * CELL, (c + 0.5) * CELL
    o = np.argsort(y)
    return y[o], x[o], h[o]


def row(zn):
    y, x, h = crest(zn)
    i = int(np.argmax(h))
    sd = saddles(h)
    at = lambda yy: round(float(x[np.abs(y - yy) <= 100].mean())) if (np.abs(y - yy) <= 100).any() else None
    gr, gc = np.unravel_index(np.argmax(zn), zn.shape)
    return dict(top=round(h[i]), top_x=round(x[i]), top_y=round(y[i]), margin_n=round(4000 - y[i]),
                peak=(round(float(zn[gr, gc])), round((gc + 0.5) * CELL), round(4000 - (gr + 0.5) * CELL)),
                n_edge_h=round(float(h[y > 3900].mean())), saddles=[(round(y[j]), round(d)) for j, d in sd],
                x0=at(0 + 50), x2000=at(2000), x4000=at(4000 - 50),
                profile=[round(float(h[np.abs(y - yy) <= 30].mean())) for yy in range(50, 4000, 250) if (np.abs(y - yy) <= 30).any()])


def main(run, seeds):
    grids = [("C3", va.windows20(("C3",))["C3"])] + [(str(s), measures.seed_grid(run, s)) for s in seeds]
    for name, z in grids:
        r = row(z)
        print(f"{name:>4}: crest top {r['top']} m at ({r['top_x']}, {r['top_y']}), N margin {r['margin_n']} m, N edge {r['n_edge_h']} m | "
              f"Patch peak {r['peak'][0]} m at ({r['peak'][1]}, {r['peak'][2]}) | saddles >= {SADDLE_MIN_M:.0f} m: {len(r['saddles'])} "
              f"{r['saddles']} | crest x at y 0/2000/4000: {r['x0']}/{r['x2000']}/{r['x4000']}")
        print(f"      profile every 250 m from y 50: {r['profile']}")


if __name__ == "__main__":
    main(sys.argv[1], [int(s) for s in sys.argv[2:]])
