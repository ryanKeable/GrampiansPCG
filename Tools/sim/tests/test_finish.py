"""Plain-assert check for finish.py. Run: Tools/.venv/Scripts/python.exe Tools/sim/tests/test_finish.py"""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))  # Tools/sim

from consts import CELL, PATCH  # noqa: E402
from finish import finish  # noqa: E402


def test_crop_and_flip():
    side = round(PATCH / CELL)
    ring, n = 20, side + 40
    z = np.random.default_rng(0).uniform(0, 500, (n, n))  # steep noise: nothing may cap it
    before = z.copy()
    out = finish(z, {"criticalSlope": 1.0}, ring)
    assert out.shape == (side, side) and out.dtype == np.float64
    assert np.array_equal(out, np.flipud(z[ring:n - ring, ring:n - ring]))
    assert np.array_equal(z, before), "input changed"


if __name__ == "__main__":
    test_crop_and_flip()
    print("test_finish: ok")
