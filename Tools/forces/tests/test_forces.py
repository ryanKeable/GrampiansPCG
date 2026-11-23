import numpy as np
import pytest

from forces.model import EDGES, TOTAL, Dials, forward, lookup

CASES = [Dials(dip_deg=dip, n_thrusts=n) for dip in (10, 25, 40) for n in range(4)]
CASES.append(Dials(dip_deg=25, n_thrusts=3, fold_on=True))


@pytest.mark.parametrize("d", CASES, ids=lambda d: f"dip{d.dip_deg:g}-n{d.n_thrusts}-fold{int(d.fold_on)}")
def test_round_trip(d):
    rng = np.random.default_rng(1234)  # seeded
    x0 = rng.uniform(0, 4000, 1000)
    h0 = rng.uniform(0, TOTAL, 1000)
    pkg, h = lookup(d, *forward(d, x0, h0))
    assert np.abs(h - h0).max() < 1.0
    assert (pkg == np.searchsorted(EDGES, h0, side="right") - 1).all()


def test_one_thrust_repeats_layer_twice():
    d = Dials(dip_deg=0, n_thrusts=1)
    # x=2350 sits in the hanging wall west of the Thermopylae ramp; the repeated slice (1400-2100 m) holds the RMB/Silverband contact at 1925 m
    y = np.arange(0.0, 4000.0, 1.0)
    _, h = lookup(d, np.full_like(y, 2350.0), y)
    above = h >= 1925.0
    assert (above[1:] & ~above[:-1]).sum() == 2  # contact crossed once in footwall, once in hanging wall
    d0 = Dials(dip_deg=0, n_thrusts=0)
    _, h0 = lookup(d0, np.full_like(y, 2350.0), y)
    assert ((h0 >= 1925.0)[1:] & ~(h0 >= 1925.0)[:-1]).sum() == 1
