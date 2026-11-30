"""Guards for the A2 baseline (2026-11-28): face dials move only the face (valley frame decouple), and the Seed 42 heightfield
is byte-identical to the signed-off run a2_final."""
import hashlib
import platform
from dataclasses import replace

import numpy as np
import pytest

from relief import generator, macro

R20 = macro.GrampiansRecipe(seed=42, cell_m=20.0)
FACES = [dict(scarp_steepness_deg=30.0, scarp_lower_deg=26.0, bench_height_share=0.5),   # L1
         dict(scarp_steepness_deg=40.0, scarp_lower_deg=28.0, bench_height_share=0.65)]  # a steep two-tier face


@pytest.mark.fast
def test_face_dials_do_not_move_outliers_or_thalweg():
    a, b = (macro._structure(replace(R20, **f)) for f in FACES)
    assert not np.array_equal(a["er"], b["er"]), "the face settings should differ"
    assert np.array_equal(a["hills"], b["hills"])
    assert np.array_equal(a["dx"], b["dx"])


@pytest.mark.fast
@pytest.mark.parametrize("seed", [42, 101, 202])
def test_east_range_moves_only_the_east(seed):
    """E1: the east range changes nothing west of VALLEY_HALF_M east of the thalweg, past the macro blur (5 sigma)."""
    on, off = (replace(R20, seed=seed, east_range=v) for v in (True, False))
    a, b = macro._structure(on), macro._structure(off)
    for k in ("dx", "er", "thal", "relief", "lobe", "hills"):
        assert np.array_equal(a[k], b[k]), k
    m = macro._margin(on)
    west = a["dx"][m:-m, m:-m] < macro.VALLEY_HALF_M - 5 * macro.MACRO_SIGMA_M
    d = np.abs(macro.macro(on) - macro.macro(off))
    assert d.shape == west.shape and west.any()
    assert d[west].max() < 1e-2, "the east range moved ground west of the valley"   # 1 cm: dx is per row, the blur is 2-D (Seed 202: 4.7 mm)
    assert d[~west].max() > 20.0, "the east range changed nothing"


# repinned at each passed form; was e1_m2_try3 2b795fe1...910437, 2a cuts rills on the trunk only
PINNED_PNG = "10d5d4f13bcd72763c43b759f0467b4f19d092335bacb5ab5404a3aefe9642ba"   # ruling 31 (2026-12-02): local quilt pick, quilt_try1 Seed 42 (was f3_m3_try6 b4aa695b...)


# shortcut: pinned to this machine's platform and numpy (requirements.txt); same Seed on other machines is unverified (CLAUDE.md)
@pytest.mark.skipif(platform.system() != "Windows" or np.__version__ != "2.5.5", reason="hash pinned on the author's machine only")
def test_seed42_heightfield_matches_pinned(tmp_path):
    r = macro.GrampiansRecipe()
    z, _ = generator.hybrid_parts(r)
    generator.export(r, z, tmp_path)
    assert hashlib.sha256((tmp_path / "heightfield_16bit.png").read_bytes()).hexdigest() == PINNED_PNG
