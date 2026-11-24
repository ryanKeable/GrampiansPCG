"""Phase 1 checks (Tools/relief/ARCHITECTURE.md §4): resampling, hybrid determinism, the Unreal export bundle, distinct Seed streams."""
import json
import re
from dataclasses import replace
from pathlib import Path

import numpy as np
import pytest
from PIL import Image

from gen import common as cm
from relief import generator as g, macro

RELIEF = Path(__file__).resolve().parents[1]


@pytest.mark.parametrize("n", [1001, 401, 201, 300])
def test_to20_and_to200_keep_a_flat_field_flat(n):
    from relief import grampians_check as gc
    z = np.full((n, n), 500.0)
    for out in (cm.to20(z), gc.to200(z, cm)):
        assert out.shape == (200, 200) and np.allclose(out, 500.0)


def test_to20_keeps_a_ramp_inside_its_range():
    z = np.tile(np.linspace(300.0, 900.0, 1001), (1001, 1))
    out = cm.to20(z)
    assert out.min() >= 300.0 - 1e-6 and out.max() <= 900.0 + 1e-6 and np.all(np.diff(out[0]) > 0)


def test_seed_streams_are_not_shared_between_macro_and_quilt():
    pat = re.compile(r"default_rng\(\((?:r\.)?seed, (\d+)\)\)")
    m = set(pat.findall((RELIEF / "macro.py").read_text(encoding="utf-8")))
    q = set(pat.findall((RELIEF / "quilt.py").read_text(encoding="utf-8")))
    assert m and q and not (m & q), m & q


@pytest.fixture(scope="module")
def hybrid42():
    r = replace(macro.GrampiansRecipe(), seed=42, cell_m=20.0)
    return r, g.hybrid(r)


def test_hybrid_same_seed_same_field_other_seed_differs(hybrid42):
    r, z = hybrid42
    assert np.array_equal(z, g.hybrid(r))
    assert not np.array_equal(z, g.hybrid(replace(r, seed=101)))


def test_export_bundle_is_valid_and_not_empty(hybrid42, tmp_path):
    r, z = hybrid42
    g.export(r, z, tmp_path, macro.valley(r, z))                # as generator.main exports it
    n = z.shape[0]
    for name in ("heightfield_16bit.png", "pcg_splat_rgb.png", "pcg_flow_and_rims.png", "heightfield.json"):
        assert (tmp_path / name).stat().st_size > 0, name
    h = np.asarray(Image.open(tmp_path / "heightfield_16bit.png"))
    assert h.dtype == np.uint16 and h.shape == (n, n) and h.std() > 0
    for name in ("pcg_splat_rgb.png", "pcg_flow_and_rims.png"):
        a = np.asarray(Image.open(tmp_path / name))
        assert a.dtype == np.uint8 and a.shape == (n, n, 3), name
        assert all(a[..., c].std() > 0 for c in range(3)), f"{name}: a constant channel"
    meta = json.loads((tmp_path / "heightfield.json").read_text())
    assert meta["samples"] == n and meta["seed"] == 42 and meta["height_min_m"] < meta["height_max_m"]
