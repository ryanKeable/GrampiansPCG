import numpy as np
import pytest
import rasterio
from dataclasses import replace
from PIL import Image

from forces.model import Dials
from erosion.metrics import crest_mask, crest_shift
from erosion.model import HARD, Params, package_at, run, uplift_in_step
from erosion.outputs import HMAX, write_outputs

SMALL = Params(cells=30, steps=4)  # 30 cells = 600 m: fast
QUIET = lambda *_: None


def test_seed_only_randomness():
    a, b = run(SMALL, log=QUIET), run(SMALL, log=QUIET)
    assert np.array_equal(a["z"], b["z"]) and a["bearing"] == b["bearing"]
    c = run(replace(SMALL, seed=7), log=QUIET)
    assert c["bearing"] != a["bearing"] and not np.array_equal(a["z"], c["z"])
    assert 90 <= a["bearing"] <= 135


def test_edges_stay_at_base_level_and_no_nan():
    z = run(SMALL, log=QUIET)["z"]
    assert np.isfinite(z).all()
    assert (z[0] == 0).all() and (z[-1] == 0).all() and (z[:, 0] == 0).all() and (z[:, -1] == 0).all()
    assert z.max() <= SMALL.H + SMALL.uplift + SMALL.roughness + 1e-6


@pytest.mark.parametrize("steps", [50, 100, 200])
def test_uplift_total_and_timing(steps):
    p = Params(steps=steps); dt = p.model_years / steps
    ups = [uplift_in_step(p, i * dt, (i + 1) * dt) for i in range(steps)]
    assert sum(ups) == pytest.approx(175.0)
    assert ups[0] == 0 and ups[int(steps * 0.7)] == 0 and ups[-1] > 0  # only the last 25%


def test_k_follows_the_rock_at_the_cells_height():
    p = Params(forces=Dials(dip_deg=0.0, n_thrusts=0))  # flat stack: package depends on height only
    z = np.array([100.0, 800.0, 1500.0])  # stack heights 1350 (Red Man Bluff), 2050 (Silverband), 2750 (Mount Difficult)
    assert list(package_at(p, 90.0, 2000.0, 2000.0, z, 0.0)) == [0, 1, 2]
    assert list(HARD[package_at(p, 90.0, 2000.0, 2000.0, z, 0.0)]) == [True, False, True]
    assert package_at(p, 90.0, 2000.0, 2000.0, np.array([800.0]), 400.0)[0] == 0  # uplift lowers the material's stack height


def test_crest_rule_matches_the_checkers_own_trace():
    from landforms import measure as M
    x = np.arange(120) * 20.0
    z = np.tile(120 * np.exp(-((x - 1200) / 200) ** 2) + 80 * np.exp(-((x - 1900) / 150) ** 2), (120, 1))  # two N-S ridges, row 0 = south
    mine = crest_mask(z, 90.0)
    crests, _ = M.trace_crests(np.flipud(z), 90.0)
    assert mine.sum() == sum(len(c["heights"]) for c in crests) > 0


def test_crest_shift_zero_against_itself():
    x = np.arange(120) * 20.0
    z = np.tile(120 * np.exp(-((x - 1200) / 200) ** 2), (120, 1))
    assert crest_shift(z, z, 90.0).max() == 0


def test_output_files_round_trip(tmp_path):
    z = run(SMALL, log=QUIET)["z"]
    write_outputs(z, tmp_path)
    with rasterio.open(tmp_path / "heightfield.tif") as src:
        t = src.read(1)
        assert src.res == (20.0, 20.0) and src.dtypes[0] == "float32"
    assert np.allclose(np.flipud(t), z, atol=1e-4)
    im = Image.open(tmp_path / "heightfield.png")
    assert im.mode in ("I;16", "I") and im.size == z.shape
    v = np.array(im, dtype=float)
    assert np.abs(v / 65535 * HMAX - z).max() < HMAX / 65535  # row 0 = south, within one quantisation step
