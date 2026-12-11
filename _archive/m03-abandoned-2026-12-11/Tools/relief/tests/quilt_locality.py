"""Gate L1 (layer plan 2026-12-02): quilt texture change vs distance from a local bump. Fixed by the orchestrator; builders do not edit it.

python -m relief.tests.quilt_locality [--seeds 42 101 202]   (from Tools/)
Two bumps, one at a time: 100 m high, ~500 m wide (Gaussian, 180 m scale), at (3650, 2010) (the hill site, near the east edge) and
(1200, 1200) (open dip slope). Reports per Seed and bump: max and mean |detail change| and the share of cells over 0.1 m, by distance band.
Quilt only: rills and breaching are Patch-wide by design and are not measured here.
"""
import argparse
import json
from dataclasses import replace

import numpy as np

from relief import macro, quilt

BUMPS = [(3650.0, 2010.0), (1200.0, 1200.0)]
BANDS = [(0, 500), (500, 1000), (1000, 1500), (1500, 2000), (2000, 2500), (2500, 1e9)]


def bands(seed):
    r = replace(macro.GrampiansRecipe(seed=seed), cell_m=quilt.CELL_M)
    z = macro.macro(r)
    n = z.shape[0]
    yy, xx = np.mgrid[0:n, 0:n] * quilt.CELL_M
    a = quilt.quilt(z, seed, r.strike_bearing_deg) - z
    out = {}
    for bx, by in BUMPS:
        d = np.hypot(xx - bx, yy - by)
        zb = z + 100 * np.exp(-(d / 180.0) ** 2)
        diff = np.abs(a - (quilt.quilt(zb, seed, r.strike_bearing_deg) - zb))
        out[f"{bx:.0f},{by:.0f}"] = {f"{lo}-{hi:.0f}": dict(max=round(float(diff[m].max()), 3), mean=round(float(diff[m].mean()), 3),
                                                            share_over_0p1=round(float((diff[m] > 0.1).mean()), 4))
                                     for lo, hi in BANDS if (m := (d >= lo) & (d < hi)).any()}
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seeds", type=int, nargs="+", default=[42])
    print(json.dumps({s: bands(s) for s in ap.parse_args().seeds}, indent=1))


if __name__ == "__main__":
    main()
