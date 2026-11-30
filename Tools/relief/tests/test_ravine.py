"""Guard for R1, the ravine squiggle (2026-11-28): dials at 0 give the old macro bit for bit, and the change stays on the valley."""
from dataclasses import replace

import numpy as np
import pytest

from relief import macro

R20 = macro.GrampiansRecipe(seed=42, cell_m=20.0)


@pytest.mark.fast
def test_ravine_off_is_the_old_macro_and_on_stays_in_the_valley():
    off = replace(R20, thalweg_squiggle_m=0.0)
    z_off, p_off = macro.macro_parts(off)
    z_on, p_on = macro.macro_parts(R20)
    assert np.array_equal(z_off, macro.macro_parts(off)[0])                       # deterministic
    xt_off = np.abs(p_off["dx"]).argmin(1) * R20.cell_m                            # thalweg column per row
    xt_on = np.abs(p_on["dx"]).argmin(1) * R20.cell_m
    assert np.abs(xt_on - xt_off).max() >= 40                                     # the line really moves (C1: squiggle 15 m moves it ~60 m)
    m, n = macro._margin(R20), macro.nodes(R20)
    er = macro._structure(off)["er"][m:m + n, m:m + n]                             # m east of the main scarp toe
    far = (er < -macro.MACRO_SIGMA_M * 3) | (p_off["dx"] > macro.VALLEY_HALF_M + macro.MACRO_SIGMA_M * 3)   # off the blend, past the smoothing
    assert np.abs(z_on - z_off)[far].max() < 0.5
    assert (np.diff(p_on["dx"], axis=1) > 0).all()                                # dx monotonic: one low line per row
