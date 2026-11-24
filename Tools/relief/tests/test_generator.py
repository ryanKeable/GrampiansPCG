"""GrampiansRecipe generator: determinism, grid size, hardness re-query, export round trip. Runs at cell_m = 20 (201 x 201) to stay fast."""
import json
import sys
from dataclasses import replace
from pathlib import Path

import numpy as np
import pytest
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))  # Tools/, so "import relief" works
from relief import generator as g  # noqa: E402

pytestmark = pytest.mark.fast

R20 = g.GrampiansRecipe(seed=42, cell_m=20.0)


@pytest.fixture(scope="module")
def field():
    st = {}
    return g.generate(R20, st), st


def test_same_seed_same_field_other_seed_differs(field):
    z, _ = field
    assert np.array_equal(z, g.generate(R20))
    assert not np.array_equal(z, g.generate(replace(R20, seed=101)))


def test_cell_dial_sets_grid(field):
    z, _ = field
    assert g.nodes(R20) == 201 and g.crop(R20, z).shape == (201, 201)
    assert g.nodes(g.GrampiansRecipe()) == 1001
    assert g.to201(R20, g.crop(R20, z)).shape == (201, 201)


def test_sediment_mass_balance(field):
    _, st = field                          # eroded volume change equals minus what left through the grid edge
    dv = (st["eroded"] - st["detail"]).sum() * R20.cell_m ** 2
    assert abs(dv + st["S"]["outflow_m3"]) < 1e-6 * max(abs(dv), 1.0) + 1.0
    assert st["S"]["sed"].min() >= 0 and st["S"]["sed"].max() > 0


def test_validation_resample_keeps_edges():
    from gen import common as cm
    from relief.grampians_check import to200
    for n in (201, 1001):                 # 20 m and 4 m node grids; ndi.zoom's constant mode once put 0 m on the far edge
        z = to200(np.full((n, n), 400.0), cm)
        assert z.shape == (200, 200) and np.allclose(z, 400.0)


def test_hardness_has_soft_and_hard_rock(field):
    z, st = field
    hd = g.hardness(R20, st["S"], z)
    assert hd.min() > 0 and hd.max() <= 1.0 + 1e-9
    assert (hd <= g.soft(R20) + 1e-6).mean() > 0.05 and (hd > 0.9).mean() > 0.01  # Silverband/outside-stack soft, caps hard


def test_export_round_trip(field, tmp_path):
    z = g.crop(R20, field[0])
    g.export(R20, z, tmp_path)
    meta = json.loads((tmp_path / "heightfield.json").read_text())
    h = np.asarray(Image.open(tmp_path / "heightfield_16bit.png")).astype(float) / 65535 * meta["hmax_m"]
    assert h.shape == z.shape and np.abs(h - z).max() < meta["hmax_m"] / 65535
    splat = np.asarray(Image.open(tmp_path / "pcg_splat_rgb.png")).astype(int)
    assert splat.shape == z.shape + (3,) and np.abs(splat.sum(-1) - 255).max() <= 2  # channels partition the slope
    s = g.slope_deg(z, R20.cell_m)
    assert (splat[..., 0][s > 42] == 255).all() and (splat[..., 2][s < 10] == 255).all()


def test_rills_depth_cliffs_and_no_cracks():
    """Tilted V-valley (flat floor, 50 deg walls, outlet at row 0): rills stay within depth_m, skip cliffs, and are smooth across the channel."""
    cell, depth_m = 4.0, 3.5
    y, x = np.mgrid[0:201, 0:101]
    wall = np.maximum(np.abs(x - 50) - 3, 0) * 1.2 * cell          # 50 deg walls either side of a 7-cell floor
    z = wall + y * 0.05 * cell + 0.01 * np.sin(x * 7.0 + y * 3.0)     # tilt drains south; ripple breaks flat ties
    inc = z - g._rills(z, cell, depth_m, np.ones_like(z))
    assert 1.0 < inc.max() <= depth_m + 1e-6                          # (a) deep enough to see, never deeper than the dial
    far = np.abs(x - 50) >= 3 + 4                                      # (b) >= 4 cells up the wall: past the 1-cell blur
    assert inc[far].max() < 1e-3
    d2 = np.abs(inc[:, 2:] - 2 * inc[:, 1:-1] + inc[:, :-2]).max()     # (c) a 1-cell crack of depth d gives d2 ~ 2d
    assert d2 < 1.0 * inc.max()   # Run 1b: held inside this 5-cell < 9 deg floor the rill is a 5-cell V (d2 ~ 0.73d), not free to spread
                                  # onto the walls as before (~0.4d); 1.0d still fails any 1-cell crack


def test_rills_only_on_gentle_valley_floor():
    """Phase 2 Run 1: a plane at 12 deg gets no rills even on the floor mask; a 3 deg V-valley gets them only where floor = 1 (south half)."""
    cell, depth_m = 4.0, 3.5
    y, x = np.mgrid[0:201, 0:101].astype(float)
    ripple = 0.01 * np.sin(x * 7.0 + y * 3.0)
    steep = y * cell * np.tan(np.radians(12.0)) + ripple
    assert np.abs(g._rills(steep, cell, depth_m, np.ones_like(steep)) - steep).max() < 1e-9
    gentle = (y * np.tan(np.radians(3.0)) + np.abs(x - 50) * np.tan(np.radians(2.0))) * cell + ripple   # drains south along x = 50
    floor = (y < 100).astype(float)
    inc = gentle - g._rills(gentle, cell, depth_m, floor)
    assert inc[:100].max() > 0.5 and inc[100:].max() == 0.0          # rills on the floor half, none off it (masked after the blur)
    tilt = gentle + np.where(x > 70, (x - 70) * cell * np.tan(np.radians(12.0)), 0.0)   # east side steepened past 9 deg
    gy, gx = np.gradient(tilt, cell)
    assert (tilt - g._rills(tilt, cell, depth_m, floor))[np.hypot(gx, gy) >= np.tan(np.radians(g.RILL_MAX_DEG))].max() == 0.0


def _cone(z, i, j, depth, radius):
    y, x = np.mgrid[0:z.shape[0], 0:z.shape[1]]
    return z - depth * np.clip(1 - np.hypot(y - i, x - j) / radius, 0, 1)


def test_breach_4_to_6_m_pits_only_never_raises():
    """Phase 2 Run 1b: a planted 5 m pit gets a softened outlet notch; a 3 m pit and an 8 m basin are left closed and untouched; no cell is
    raised."""
    cell = 4.0
    y, x = np.mgrid[0:121, 0:161].astype(float)
    plane = 0.02 * y * cell + 0.001 * np.sin(x * 7.0 + y * 3.0)       # gentle tilt drains to row 0
    z = np.minimum.reduce([_cone(plane, 60, 30, 5.0, 12), _cone(plane, 60, 80, 3.0, 12), _cone(plane, 60, 130, 8.0, 12)])
    assert g._pits(z, cell, g.BREACH_MIN_M, g.BREACH_MAX_M)[1].size == 1   # only the 5 m pit is in the breach band
    out = g._breach(z, cell)
    assert (out <= z + 1e-12).all()                                    # lowers only: no fill
    assert g._pits(out, cell, g.BREACH_MIN_M, g.BREACH_MAX_M)[1].size == 0   # the 5 m pit drains
    assert g._pits(out, cell, g.BREACH_MAX_M)[1].size == 1             # the 8 m basin stays closed
    assert np.array_equal(out[:, 55:], z[:, 55:])                      # the 3 m pit and the 8 m basin are untouched
    cut = z - out
    assert 0 < (cut > 1e-9).sum() < 250                                # a notch, not a flattened pan
    rows = np.flatnonzero(cut.max(axis=1) > 0.5)
    assert np.median([(cut[i] > 0.1).sum() for i in rows]) >= 3        # wider than a 1-cell razor cut
