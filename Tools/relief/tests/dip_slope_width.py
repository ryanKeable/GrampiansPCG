"""Form 3/4 diagnostic: dip-slope width per half of the C3 box (y <= 3700). Width = main crest x minus the first x from the west edge
where the across-slope gradient (3-cell mean, 20 m grid) passes 5 deg; that x is the lowland edge.
Usage, from Tools/: .venv/Scripts/python.exe relief/tests/dip_slope_width.py <run folder> [seeds...]   (default 42 101 202)"""
import sys
import numpy as np
from scipy.ndimage import uniform_filter

sys.path.insert(0, '.')
from relief import measures as M, visual_audit as VA

F = sys.argv[1]
SEEDS = [int(a) for a in sys.argv[2:]] or [42, 101, 202]
grids = {'C3': VA.windows20(('C3',))['C3']}
for s in SEEDS:
    grids[str(s)] = M.seed_grid(F, s)
for name, z in grids.items():
    rows, cols = VA.crest(z)
    cmap = dict(zip(rows, cols))
    gx = np.abs(np.gradient(uniform_filter(z, 3), 20.0, axis=1))
    out = {'S y0-1800': [], 'N y1800-3700': []}
    for r in range(200):
        y = (199 - r) * 20                       # row 0 = north
        if y > 3700 or r not in cmap:
            continue
        c = cmap[r]
        steep = np.where(gx[r, :c] > np.tan(np.radians(5)))[0]
        edge = steep[0] if len(steep) else c
        out['S y0-1800' if y < 1800 else 'N y1800-3700'].append(((c - edge) * 20, c * 20, edge * 20, z[r, :15].mean()))
    print(name, {k: 'width %d m (crest x %d, lowland edge x %d, west-edge x0-300 height %d m)' % tuple(np.median(np.array(v), axis=0))
                 for k, v in out.items()})
