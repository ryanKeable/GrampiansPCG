"""F1 of the sim: crop the ring and flip to north-up. Pure numpy, no Landlab.
F1 no longer caps slopes: hillslope creep in the loop (L3, TaylorNonLinearDiffuser) limits them now.
"""
import numpy as np

from consts import CELL, PATCH


def finish(z, dials, ring):
    """z: (n, n) heights, row 0 = south, n = PATCH/CELL + 2*ring. Returns (PATCH/CELL, PATCH/CELL) float64, row 0 = north.
    The caller's array is not changed.
    """
    z = np.asarray(z)
    n = z.shape[0]
    side = round(PATCH / CELL)
    assert z.ndim == 2 and z.shape == (n, n) and n == side + 2 * ring, z.shape
    zz = np.array(z, dtype=np.float64)
    # shortcut: screeAmount and outwashGradientCap are validated and recorded only, not applied (the scree and outwash apron pass was never built in the first draft), add if valley floors look wrong.
    return np.ascontiguousarray(np.flipud(zz[ring:n - ring, ring:n - ring]))
