"""Form 6: summit block and crest (C3 reading shapes 1-2). Dial off is the old tree bit for bit; on, the highest point sits inside the
north third (not at the N edge) and the ground falls to the N edge with no climb back; method 2 (ruling 36): the face's lip stays where
it was, and a summit plateau west of it carries a high line that bends back NNW; the valley frame, the floor and the south stay the base's."""
import hashlib
import platform
from dataclasses import replace

import numpy as np
import pytest

from relief import generator, macro
from relief.tests import crest_row
from relief.tests.test_decouple import PINNED_PNG

R20 = macro.GrampiansRecipe(cell_m=20.0, summit_crest=True)   # the dial defaults to False until the form passes


@pytest.mark.fast
@pytest.mark.parametrize("seed", [42, 101, 202])
def test_summit_inside_the_north_third(seed):
    r = replace(R20, seed=seed)
    z = macro.macro(r)
    row, col = np.unravel_index(np.argmax(z), z.shape)
    y = row * r.cell_m
    assert 2667 < y < r.size_m - 300, f"highest point at y {y:.0f}"
    assert z.max() - z[-5:].max() > 100, "the ground should fall to the N edge"


@pytest.mark.fast
@pytest.mark.parametrize("seed", [42, 101, 202])
def test_lip_stays_and_high_line_bends_back(seed):
    """Method 2: the face's lip (skeleton crest line) is the base's on every row; the high line (row maximum) at the N edge sits 950-1300 m
    from the W edge (C3 ~1008-1020), well west of the lip, and falls north of the summit with at most a knob's climb."""
    r = replace(R20, seed=seed)
    line, base = macro.skeleton(r).crest_line, macro.skeleton(replace(r, summit_crest=False)).crest_line
    assert np.array_equal(line, base), "the lip moved"
    z = macro.macro(r)
    xh = np.argmax(z[-3:], 1) * r.cell_m
    assert ((950 <= xh) & (xh <= 1300)).all(), f"high line x {xh} at the N edge"
    assert line[-1] - xh.mean() > 400, "the plateau should sit west of the lip"
    top = int(np.argmax(z.max(1)))
    hl = z[top:].max(1)
    assert (hl - np.minimum.accumulate(hl)).max() < 25, "the high line climbs back north of the summit"


@pytest.mark.fast
def test_no_climb_keeps_knobs_not_climbs():
    h = np.array([500, 600, 700, 650, 600, 605, 640, 700.0])
    assert macro._no_climb(h, 10.0).tolist() == [500, 600, 700, 650, 600, 605, 610, 610]


@pytest.mark.fast
@pytest.mark.parametrize("seed", [42, 101, 202])
def test_valley_frame_and_south_stay(seed):
    """Try 2: the thalweg, the toe distance, the floor and the east forms are the base's; the macro south of y 2000 moves < 0.5 m
    (f6_try3 moved every form on a row: 89-99 % of cells south of y 1900 on 202/303)."""
    on, off = (replace(R20, seed=seed, summit_crest=v) for v in (True, False))
    a, b = macro._structure(on), macro._structure(off)
    for k in ("dx", "xt", "thal", "er", "W", "floor", "tongues"):
        assert np.array_equal(a[k], b[k]), k
    d = np.abs(macro.macro(on) - macro.macro(off))
    south = np.arange(d.shape[0]) * on.cell_m < 2000
    assert d[south].max() < 0.5, f"south moved {d[south].max():.2f} m"
    assert d.max() > 100, "the crest did not move"


@pytest.mark.fast
def test_saddles_counts_both_sides():
    h = np.array([500, 560, 510, 600, 590, 700, 640, 650.0])
    assert [(i, round(d)) for i, d in crest_row.saddles(h)] == [(2, 50)]


# shortcut: pinned to this machine's platform and numpy, as test_decouple; same Seed on other machines is unverified (CLAUDE.md)
@pytest.mark.skipif(platform.system() != "Windows" or np.__version__ != "2.5.5", reason="hash pinned on the author's machine only")
def test_dial_off_is_the_old_export(tmp_path):
    r = macro.GrampiansRecipe(summit_crest=False)
    z, _ = generator.hybrid_parts(r)
    generator.export(r, z, tmp_path)
    assert hashlib.sha256((tmp_path / "heightfield_16bit.png").read_bytes()).hexdigest() == PINNED_PNG   # f5_try7 Seed 42
