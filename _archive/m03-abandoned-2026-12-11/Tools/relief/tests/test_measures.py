import json

import numpy as np
import pytest

from relief import measures, visual_audit as VA


def ridge(west_floor=0.0, n=200):
    """Crest at column 100 on every line; floor 0 m east, west_floor m west; 600 m peak."""
    x = np.arange(n) - 100
    prof = np.where(x < 0, west_floor + (600 - west_floor) * np.clip(1 + x / 60, 0, 1), 600 * np.clip(1 - x / 60, 0, 1))
    return np.tile(prof, (n, 1))


def diffs(sk):
    return [sk[t]["west_minus_east_m"] for t in measures.THIRDS]


def test_c3_matches_explainer():
    sk = measures.skeleton(VA.windows20(("C3",))["C3"])
    assert diffs(sk) == pytest.approx([-1, -18, -11], abs=1)
    json.dumps(sk)


def test_symmetric_ridge_is_zero():
    assert diffs(measures.skeleton(ridge())) == pytest.approx([0, 0, 0], abs=1)


def test_raised_west_floor_shows():
    assert diffs(measures.skeleton(ridge(100.0))) == pytest.approx([100, 100, 100], abs=1)


def test_flat_ground_is_none_not_nan():
    """F7: no crest gives None per third (a fail), and the JSON stays strict (no NaN)."""
    sk = measures.skeleton(np.zeros((200, 200)))
    assert all(sk[t]["crest_height_m"] is None and sk[t]["n_lines"] == 0 for t in measures.THIRDS)
    json.dumps(sk, allow_nan=False)


def test_run_prints_none():
    from relief.run import f0
    assert f0(None, 6) == "  none" and f0(12.4, 4) == "  12"
