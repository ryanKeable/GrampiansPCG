"""Form 5 measure: the east-margin hill per Seed, and on C3 (C3 reading shape 11).
Run: python -m relief.tests.hill_row RUN 42 101 202   (from Tools/; C3 is always the first row)
Per grid, on the 20 m north-up field (visual_audit frame):
- n30: hills east of the thalweg with prominence > 30 m whose prominence footprint stays off the window edge (target 1)
- the most prominent one: top (x, y Patch metres from the SW corner), height, prominence, col = top - prominence
- above floor: top minus the thalweg height on the top's row (target 100-170 m; C3 reading ~135)
- footprint: cells connected to the top above max(col, half height above the floor), long x short axis (4 sigma of the cells, the full
  axis of a uniform ellipse) and the long axis bearing; footprint = their mean (target 300-650 m)
- slope: mean slope (deg) of footprint cells east vs west of the top (target east steeper)"""
import sys

import numpy as np
from scipy import ndimage

from relief import measures, visual_audit as va

CELL = 20.0
PROM_MIN_M = 30.0
OTHER_MIN_M = 20.0     # other bumps listed if at least this prominent (target: none, "not a chain")


def east_region(zn):
    """Cells east of the thalweg, per row, as visual_audit.east_side finds it (copied: east_side does not return its region)."""
    cc = va.compass_crest(zn)
    if cc is None or not cc[2]:
        return None, None
    z60 = ndimage.gaussian_filter(zn, va.SIG60)
    sl = np.degrees(np.arctan(-np.gradient(z60, va.CELL, axis=1)))
    thal = np.full(zn.shape[0], -1)
    for r, c in zip(cc[0], cc[1]):
        t = va._toe(sl[r], c)
        if np.isfinite(t):
            thal[r] = int(t) + int(np.argmin(z60[r, int(t):]))
    region = np.zeros(zn.shape, bool)
    for r in np.flatnonzero(thal >= 0):
        region[r, thal[r] + 1:] = True
    return region, thal


def hill(zn):
    region, thal = east_region(zn)
    if region is None:
        return dict(n30=0)
    peaks = sorted(va.prominent_peaks(zn, region, OTHER_MIN_M), key=lambda p: -p[2])
    out = dict(n30=sum(p[2] > PROM_MIN_M for p in peaks), others=[(round((c + 0.5) * CELL), round(4000 - (r + 0.5) * CELL), round(h))
                                                                    for r, c, h in peaks[1:]])
    if not peaks:
        return out
    r, c, prom = peaks[0]
    top = zn[r, c]
    tr = thal[r] if thal[r] >= 0 else int(np.median(thal[thal >= 0]))
    floor = zn[r, tr]
    lev = max(top - prom, top - 0.5 * (top - floor))
    lab, _ = ndimage.label(zn > lev, np.ones((3, 3)))
    fp = lab == lab[r, c]
    yy, xx = np.nonzero(fp)
    ev, evec = np.linalg.eigh(np.cov(np.vstack([xx, -yy]) * CELL))          # x east, y north
    long_, short = 4 * np.sqrt(ev[::-1])
    v = evec[:, 1]
    brg = np.degrees(np.arctan2(v[0], v[1])) % 180
    g = np.degrees(np.arctan(np.hypot(*np.gradient(zn, CELL))))
    east, west = fp & (np.arange(zn.shape[1])[None, :] > c), fp & (np.arange(zn.shape[1])[None, :] < c)
    out.update(x=round((c + 0.5) * CELL), y=round(4000 - (r + 0.5) * CELL), top=round(top), prom=round(prom), col=round(top - prom),
               floor=round(floor), above_floor=round(top - floor), long=round(long_), short=round(short), bearing=round(brg),
               footprint=round((long_ + short) / 2), east_deg=round(float(g[east].mean()), 1), west_deg=round(float(g[west].mean()), 1))
    return out


def main(run, seeds):
    rows = [("C3", va.windows20(("C3",))["C3"])] + [(str(s), measures.seed_grid(run, s)) for s in seeds]
    for name, z in rows:
        h = hill(z)
        if "top" not in h:
            print(f"{name:>4}: n30 {h['n30']}, no hill")
            continue
        print(f"{name:>4}: n30 {h['n30']} | top {h['top']} m at ({h['x']}, {h['y']}), prom {h['prom']} (col {h['col']}), "
              f"above floor {h['above_floor']} (floor {h['floor']}) | footprint {h['footprint']} m ({h['long']} x {h['short']}, long axis "
              f"{h['bearing']} deg) | slope E {h['east_deg']} vs W {h['west_deg']} deg | other bumps >= {OTHER_MIN_M:.0f} m: {h['others']}")


if __name__ == "__main__":
    main(sys.argv[1], [int(s) for s in sys.argv[2:]])
