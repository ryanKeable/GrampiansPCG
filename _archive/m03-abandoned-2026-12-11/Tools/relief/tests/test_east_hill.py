"""Form 5: one rounded hill on the floor's east margin (C3 reading shape 11). Dial off is the old tree bit for bit; the hill moves the macro
only inside its own foot; it is one hill (no chain) and adds no closed pit over 6 m."""
import hashlib
import platform
from dataclasses import replace

import numpy as np
import pytest
from scipy.ndimage import maximum_filter

from relief import generator, macro
from relief.tests import hill_row
from relief.tests.test_west_lowland import _fill_depth

R20 = macro.GrampiansRecipe(cell_m=20.0, east_hill=True)   # the dial defaults to False until the form passes
OFF_PNG = "10d5d4f13bcd72763c43b759f0467b4f19d092335bacb5ab5404a3aefe9642ba"   # quilt_try1 Seed 42, east_hill=False (layer plan 2026-12-02; was f3_m3_try6 b4aa695b...)


@pytest.mark.fast
@pytest.mark.parametrize("seed", [42, 101, 202])
def test_hill_moves_only_its_foot(seed):
    on, parts = macro.macro_parts(replace(R20, seed=seed))
    d = on - macro.macro(replace(R20, seed=seed, east_hill=False))
    assert d.min() >= 0.0 and d.max() > macro.HILL_MIN_ADD_M - 1e-6
    assert d[parts["dx"] < 0].max() == 0.0, "the hill reached west of the thalweg"
    j, i = np.unravel_index(np.argmax(d), d.shape)
    yy, xx = np.indices(d.shape)
    far = np.hypot(yy - j, xx - i) * R20.cell_m > 1500.0                     # foot up to ~1.3 km long (SW tail) plus the blur's reach
    assert d[far].max() < 1e-2


@pytest.mark.fast
@pytest.mark.parametrize("seed", [42, 101, 202])
def test_one_hill_on_the_east_margin(seed):
    """Macro only: one hill, no chain, near C3's site, prominence in band (ruling 33: C3 53 m, band 40-70). Footprint and shape are judged
    on the export (hill_row): the quilt's real detail adds to the macro hill."""
    zn = np.flipud(macro.macro(replace(R20, seed=seed)))[:-1, :-1]         # hill_row's frame: north-up, 200 x 200 at 20 m
    h = hill_row.hill(zn)
    assert h["n30"] <= 1 and not h["others"], h
    assert 3300 <= h["x"] <= 3950 and 1600 <= h["y"] <= 2400, h             # C3's hill box (C3 top at 3650, 2010)
    assert 40 <= h["prom"] <= 70, h


@pytest.mark.fast
@pytest.mark.parametrize("seed", [42, 101, 202])
def test_no_new_closed_pits(seed):
    r = replace(R20, seed=seed)
    new, old = _fill_depth(macro.macro(r)), _fill_depth(macro.macro(replace(r, east_hill=False)))
    bad = (new > 6.0) & (new > maximum_filter(old, 5) + 1.0)
    assert not bad.any(), f"{bad.sum()} cells in new pits, deepest {new[bad].max():.1f} m"


# shortcut: pinned to this machine's platform and numpy, as test_decouple; same Seed on other machines is unverified (CLAUDE.md)
@pytest.mark.skipif(platform.system() != "Windows" or np.__version__ != "2.5.5", reason="hash pinned on the author's machine only")
def test_dial_off_is_the_old_export(tmp_path):
    r = macro.GrampiansRecipe(east_hill=False)
    z, _ = generator.hybrid_parts(r)
    generator.export(r, z, tmp_path)
    assert hashlib.sha256((tmp_path / "heightfield_16bit.png").read_bytes()).hexdigest() == OFF_PNG
