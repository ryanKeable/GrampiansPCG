import sys
from dataclasses import replace
from pathlib import Path

import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))  # Tools/, so "import relief" works
from relief import erosion as e  # noqa: E402
from relief import legacy_generator as g  # noqa: E402

SMALL = g.Recipe(seed=42, margin_m=200.0)                 # 221 x 221: fast
D = e.Dials(rounds=4, substeps=2, thermal_iters=5, gully_steps=20)
pytestmark = pytest.mark.fast  # whole file: about 9 s


@pytest.fixture(scope="module")
def z0():
    return g.generate(SMALL)


def test_same_seed_same_field_twice(z0):
    a, _ = e.run(SMALL, D, "all", z=z0)
    b, _ = e.run(SMALL, D, "all", z=z0)
    assert np.array_equal(a, b)
    assert np.array_equal(z0, g.generate(SMALL))  # the generator is part of the chain


def test_flow_area_is_conserved(z0):
    z = e.fill(z0, 1e-3)
    don, rec, w, _ = e.routing(z, 1.1)
    a = e.drainage_area(z, don, rec, w)
    has_out = np.zeros(z.size, bool)
    has_out[don] = True
    assert np.isclose(a.ravel()[~has_out].sum(), z.size * e.CELL ** 2)  # every cell's own area ends at an outlet or edge


def test_inflow_enters_north_and_east_and_is_conserved(z0):
    z = e.fill(z0, 1e-3)
    src = e.inflow(SMALL, z, D)
    n0, n1 = z.shape
    rows, cols = np.nonzero(src)
    assert set(rows[cols != n1 - 2]) == {n0 - 2} and (cols[rows != n0 - 2] == n1 - 2).all()     # only one in from the N and E edges
    north = src[n0 - 2, :n1 - 2]
    assert np.isclose(north.sum(), D.inflow_n_km2 * 1e6, rtol=0.05) and (north > 0).sum() == D.inflow_n_width_cells
    assert north.nonzero()[0].min() * e.CELL - SMALL.margin_m >= g.crest_line(SMALL, (n0 - 2) * e.CELL - SMALL.margin_m - 2000.0) - e.CELL  # east of the crest
    assert np.isclose(src.sum(), (D.inflow_n_km2 + D.inflow_e_km2) * 1e6)
    don, rec, w, _ = e.routing(z, 1.1)
    a = e.drainage_area(z, don, rec, w, src)
    has_out = np.zeros(z.size, bool)
    has_out[don] = True
    assert np.isclose(a.ravel()[~has_out].sum(), z.size * e.CELL ** 2 + src.sum())   # inflow ends at an outlet too
    assert a.max() >= D.inflow_n_km2 * 1e6 / D.inflow_n_width_cells


def test_flow_splits_to_all_lower_neighbours():
    z = np.add.outer(np.arange(9.0), np.zeros(9)) * 5 + np.arange(9.0)[None, :] * 3   # tilted plane: lower neighbours are W and the three on the low-row side
    don, rec, w, _ = e.routing(z, 1.1)
    cell = 4 * 9 + 4
    assert (don == cell).sum() == 4 and np.isclose(w[don == cell].sum(), 1.0)


def test_stream_power_only_lowers_and_soft_cuts_faster(z0):
    z = e.fill(z0, 1e-3)
    one = np.full(z.shape, 1e-5)
    hard, _ = e.stream_step(z, one, 500.0, D)
    soft, _ = e.stream_step(z, one * 4, 500.0, D)
    assert (hard <= z + 1e-9).all() and (z - hard).max() > 0.1
    assert (z - soft).sum() > (z - hard).sum()
    assert (hard[0] == z[0]).all() and (hard[:, -1] == z[:, -1]).all()      # edge cells are outlets, fixed


def test_stream_power_is_stable_at_a_huge_step(z0):
    z = e.fill(z0, 1e-3)
    big, _ = e.stream_step(z, np.full(z.shape, 1e-5), 1e7, D)
    assert np.isfinite(big).all() and big.min() >= z[0].min() - 1e-6        # implicit: lands on the outlet level, never overshoots below it


def test_thermal_keeps_volume_and_obeys_angle():
    z = np.zeros((41, 41))
    z[18:23, 18:23] = 100.0
    t = np.full(z.shape, np.tan(np.radians(30)))
    out = e.thermal(z, t, 400, 0.5)
    assert np.isclose(out.sum(), z.sum())
    gy, gx = np.gradient(out, e.CELL)
    assert np.hypot(gx, gy).max() < np.tan(np.radians(30)) * 1.15
    assert out.max() < 100


def test_hard_rock_holds_a_steeper_slope():
    z = np.zeros((41, 41))
    z[18:23, 18:23] = 100.0
    soft = e.thermal(z, np.full(z.shape, np.tan(np.radians(30))), 400, 0.5)
    hard = e.thermal(z, np.full(z.shape, np.tan(np.radians(50))), 400, 0.5)
    assert hard.max() > soft.max()


def test_talus_angle_follows_hardness():
    t = e.talus_tan(np.array([0.25, 1.0]), 0.25, e.Dials())
    assert np.isclose(np.degrees(np.arctan(t)), [32.0, 50.0]).all()


def test_gully_pass_is_small_and_finite(z0):
    z = e.fill(z0, 1e-3)
    out, low = e.gully(z, lambda q: g.hardness(SMALL, q), D)
    assert np.isfinite(out).all() and 0 < low < 10 and np.abs(out - z).max() < 10


def test_frames_at_25_50_75_100(z0):
    fr = {}
    e.run(SMALL, D, "all", z=z0, frames=fr)
    assert set(fr) == {0.25, 0.5, 0.75, 1.0, "before gullies"}


def test_floor_belt_planes_soft_ground_to_the_river(z0):
    """Gap 8: belt cells take their river's height, only on soft rock, and the belt is wider where more water drains."""
    z = e.fill(z0, 1e-3)
    src = e.inflow(SMALL, z, D)
    don, rec, w, _ = e.routing(z, 1.1)
    area = e.drainage_area(z, don, rec, w, src).reshape(z.shape)
    z1, belt = e.floor_belt(SMALL, z, area, D)
    assert belt.any() and (g.hardness(SMALL, z)[belt] < 1.0).all()
    river = area >= D.floor_min_area_m2
    assert (z1[~belt] == z[~belt]).all() and np.allclose(z1[river & belt], z[river & belt])


@pytest.mark.xfail(reason="open 2026-11-20 (part 5): with the crest at C3's place the north inflow lands on the apron toe, where the diagonal floor lets the "
                          "trunk step straight off the north edge (3 cells), so no meander is cut; needs the author's call on the north entry", strict=False)
def test_meander_cuts_a_channel_only_downward(z0):
    """Gap 12: the meander channel only lowers ground, by at most the river drop plus channel_depth_m, and touches few cells."""
    z = e.fill(z0, 1e-3)
    src = e.inflow(SMALL, z, D)
    don, rec, w, _ = e.routing(z, 1.1)
    area = e.drainage_area(z, don, rec, w, src).reshape(z.shape)
    z1, belt = e.floor_belt(SMALL, z, area, D)
    z2 = e.meander(SMALL, z1, src, belt, D)
    cut = z2 < z1
    assert (z2 <= z1).all() and 0 < cut.mean() < 0.05
