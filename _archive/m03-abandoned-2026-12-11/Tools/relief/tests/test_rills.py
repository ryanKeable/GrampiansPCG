"""Form 2a (2026-11-30): a valley floor split by two near-parallel swales gets one trunk rill, not a comb of two."""
import sys
from pathlib import Path

import numpy as np
import pytest
from scipy import ndimage

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))  # Tools/, so "import relief" works
from relief import generator as g  # noqa: E402

pytestmark = pytest.mark.fast


def test_two_parallel_swales_get_one_rill():
    cell, depth_m = 4.0, 3.5
    y, x = np.mgrid[0:301, 0:121].astype(float)
    swale = 1.5 * (np.exp(-((x - 45) / 4) ** 2) + 0.9 * np.exp(-((x - 75) / 4) ** 2))   # 1-1.5 m swales 120 m apart
    z = y * cell * np.tan(np.radians(0.3)) - swale + 0.01 * np.sin(x * 7.0 + y * 3.0)   # 0.3 deg floor draining south
    inc = z - g._rills(z, cell, depth_m, np.ones_like(z))
    for row in (50, 100, 150):                                  # downstream half, where both swales pass RILL_A0_M2
        _, n = ndimage.label(inc[row] > 1.0)
        assert n == 1, (row, n)
    assert inc.max() <= depth_m + 1e-6
