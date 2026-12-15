import numpy as np
import pytest

from relief.tests import form_bands as fb

BOX = (0, 0, 4000, 4000)
rng = np.random.default_rng(1)
NOISE = rng.normal(0, 1, (200, 200))


@pytest.mark.fast
def test_d5_stripes_vs_noise():
    # stripes of period 10 cells (200 m) run east-west in x, so the profile along bearing 90 repeats every 200 m
    stripes = np.tile(np.sin(2 * np.pi * np.arange(200) / 10), (200, 1))
    peak, lag = fb.d5_peak(stripes, BOX, 90)
    assert peak > 0.8 and abs(lag - 200) <= 20
    assert fb.d5_peak(NOISE, BOX, 90)[0] < 0.3
    assert fb.d5_peak(stripes, BOX, 0)[0] < 0.3  # along the stripes there is no repeat


@pytest.mark.fast
def test_d4_self_passes_and_double_fails():
    seeds = {1: NOISE.copy(), 2: NOISE * 2}
    res = fb.run(NOISE, seeds, BOX, 90)
    assert res["band_is_guess"] and res["seeds"]["1"]["d4_ok"] and not res["seeds"]["2"]["d4_ok"]
    assert not res["pass"]


@pytest.mark.fast
def test_d5_spur_comb_on_ramp():
    # 350 m ridges only in the south 1500 m of a 1500 x 2500 m box, on a slope: the case a linear detrend missed
    box = (2500, 0, 4000, 2500)
    r = np.arange(200)[:, None] * np.ones((1, 200))
    comb = 0.5 * r + np.where(r >= 125, 3 * np.cos(2 * np.pi * r / 17.5), 0) + rng.normal(0, 0.5, (200, 200))
    base = fb.d5_peak(NOISE, box, 0)[0]
    peak, lag = fb.d5_peak(comb, box, 0)
    assert peak > base + 0.15 and abs(lag - 350) <= 40


@pytest.mark.fast
def test_no_bearing_fails_unless_no_d5():
    assert fb.run(NOISE, {1: NOISE}, BOX)["pass"] is False
    assert fb.run(NOISE, {1: NOISE}, BOX, d5_skipped_on_purpose=True)["pass"] is True
