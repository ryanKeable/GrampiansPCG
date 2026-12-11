"""E1 method 2: EAST_SPUR_N explicit WSW tongues in the SE box, tips east of x 3200, no change outside the box plus its fade
(reviewer e1-try5: method 1 gave one long E-W band per Seed and moved heights out to y~3900)."""
import numpy as np
import pytest
from scipy.signal import find_peaks

from relief import macro


@pytest.mark.fast
@pytest.mark.parametrize("seed", [42, 101, 202])
def test_tongues_are_few_short_and_confined(seed):
    r = macro.GrampiansRecipe(seed=seed, cell_m=20.0)
    S = macro._structure(r)
    T, x, y = S["tongues"] + S["sharp"], S["x"], S["y"]
    x0, y1, f = macro.EAST_SPUR_BOX_M
    assert not T[(x < x0 - f) | (y > y1 + f)].any()                            # confined to the box plus its fade
    assert not T[x < macro.EAST_SPUR_TIP_X_M].any()                            # tips end east of the hard limit
    col = T[:, np.argmin(abs(x[0] - 3900.0))]                                  # across the tongues near their roots
    peaks, _ = find_peaks(col, prominence=40.0, distance=int(400 / r.cell_m))   # m2 try 3: the cut makes T negative off crests; 202 north 49 m
    assert macro.EAST_SPUR_N[0] <= peaks.size <= macro.EAST_SPUR_N[1], S["y"][peaks, 0]
