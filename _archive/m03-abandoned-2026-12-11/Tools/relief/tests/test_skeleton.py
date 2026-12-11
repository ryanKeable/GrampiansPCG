"""macro.Skeleton (tier 1 hand-off, structure audit rank 3): shapes, frame and base levels on Seed 42 at 10 m."""
import numpy as np

from relief import macro as M


def test_skeleton_shapes_and_base_levels():
    r = M.GrampiansRecipe(seed=42, cell_m=10.0)
    s = M.skeleton(r)
    n = M.nodes(r)
    assert s.crest_line.shape == s.crest_height.shape == (n,)
    for a in (s.saddles, s.base_east, s.base_west, s.dx, s.er):
        assert a.shape == (n, n)
    assert ((s.crest_line > 0) & (s.crest_line < r.size_m)).all()           # the main crest stays inside the Patch on every row
    assert (s.crest_height > s.base_east.max(1)).all()                       # the crest stands above the east base level on every row
    assert np.abs(np.median(s.base_west - s.base_east) - r.west_base_offset_m) < 1.0   # west lowland: near the east base level
