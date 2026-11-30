"""Form 3: discrete dip valleys on the west dip slope (C3 reading shape 8: 6 valleys, gaps 520-900 m, splayed ~240-280 deg), and nothing
east of the main crest moves when they replace the periodic gully field."""
from dataclasses import replace

import numpy as np
import pytest

from relief import macro

R20 = macro.GrampiansRecipe(cell_m=20.0, dip_valleys=True)   # explicit, so the default can move without changing these tests


@pytest.mark.fast
@pytest.mark.parametrize("seed", [42, 101, 202])
def test_valleys_are_few_irregular_and_splayed(seed):
    r = replace(R20, seed=seed)
    A = macro._dip_valley_axes(r, macro._structure(r))
    gaps = np.diff(A["ys"])
    assert macro.DIP_VALLEY_N[0] <= A["ys"].size <= macro.DIP_VALLEY_N[1], A["ys"]
    assert ((gaps >= macro.DIP_VALLEY_GAP_M[0]) & (gaps <= macro.DIP_VALLEY_GAP_M[1])).all(), gaps
    assert np.ptp(A["brg"]) > 10.0, A["brg"]                                  # not all parallel
    assert (np.abs(np.diff(A["brg"])) >= macro.DIP_VALLEY_BRG_DIFF_DEG).all(), A["brg"]   # m2 try 3: neighbours not near-parallel
    assert np.ptp(gaps) >= macro.DIP_VALLEY_GAP_SPREAD_M[0] and (np.abs(np.diff(gaps)) >= macro.DIP_VALLEY_GAP_SPREAD_M[1]).all(), gaps   # not evenly spaced
    assert (A["L"] >= macro.DIP_VALLEY_SLOPE_M).sum() >= macro.DIP_VALLEY_CREST_N  # the longest reach the crest
    assert A["gap"].min() >= macro.DIP_VALLEY_SEP_MIN_M, A["gap"]            # m2 try 4: no near-parallel twin anywhere on the shared slope


@pytest.mark.fast
@pytest.mark.parametrize("seed", [42, 101, 202])
def test_nothing_east_of_the_crest_moves(seed):
    on, off = (replace(R20, seed=seed, dip_valleys=v) for v in (True, False))
    d = np.abs(macro.macro(on) - macro.macro(off))
    crest = macro.skeleton(on).crest_line                                     # per row, row 0 = south
    x = np.arange(d.shape[1]) * on.cell_m
    east = x[None, :] > crest[:, None] + 5 * macro.POST_SIGMA_M + on.cell_m   # past the post blur
    assert d[east].max() < 1e-2, "the dip valleys moved ground east of the crest"
    assert d[~east].max() > 10.0, "the dip valleys changed nothing"


CUT_MIN_M = 5.0      # "cut": at least this deep (m) within NEAR_M of the valley's own (bent) axis
NEAR_M = 20.0
ALONG_SHARE = 0.8    # ... over at least this share of its length, head to foot


@pytest.mark.fast
@pytest.mark.parametrize("seed", [42, 101, 202])
def test_each_valley_is_cut_all_along(seed, monkeypatch):
    """m2 try 3 (review of try 2): every drawn valley is cut deeper than CUT_MIN_M over at least ALONG_SHARE of its length, measured on its own
    axis as bent by the wobble, within NEAR_M across. Length: the drawn L, at least DIP_VALLEY_HEAD_SHARE of the slope span along the axis and no more than all of it (_dip_valley_axes' head
    to foot). A drawn valley with no cut fails; one dropped as too short (keep False) or wholly off the Patch is counted, and at least
    DIP_VALLEY_N[0] - 1 must be measured. On the 20 m macro: the export takes ~30 s a Seed, too slow for -m fast."""
    on = replace(R20, seed=seed)
    z = macro.macro(on)
    monkeypatch.setattr(macro, "DIP_VALLEY_DEPTH", (0.0, 0.0))             # the same slope with the valleys' V at 0 (dial off would keep the
    cut = macro.macro(on) - z                                                #   old gullies, which are not this valley's cut)
    monkeypatch.undo()
    S = macro._structure(on)
    A = macro._dip_valley_axes(on, S)
    n, c = macro.nodes(on), on.cell_m
    x0, y0 = S["x"][0, 0], S["y"][0, 0]                                     # the wobble field's padded frame
    wob = lambda px, py: A["wob"][int(round((py - y0) / c)), int(round((px - x0) / c))]
    measured = 0
    for ys, xr, b, h, f, kp in zip(A["ys"], A["xr"], np.radians(A["brg"]), A["head"], A["foot"], A["keep"]):
        if not kp:
            continue
        across = np.array([np.cos(b), -np.sin(b)])                           # +s direction in (x, y)
        hits = []
        for d in np.arange(h + macro.DIP_VALLEY_HEAD_M[1], f, c):           # try 6: the head taper (depth 0 -> full) is meant to be shallow
            p = np.array([xr + d * np.sin(b), ys + d * np.cos(b)])
            for _ in range(2):                                               # the V's centre: s + wob = 0
                p = np.array([xr + d * np.sin(b), ys + d * np.cos(b)]) - wob(*p) * across
            near = [p + o * across for o in (-NEAR_M, 0.0, NEAR_M)]
            ij = [(int(round(q[1] / c)), int(round(q[0] / c))) for q in near]
            if all(0 <= i < n and 0 <= j < n for i, j in ij):
                hits.append(max(cut[i, j] for i, j in ij) > CUT_MIN_M)
        if len(hits) < 0.5 * (f - h - macro.DIP_VALLEY_HEAD_M[1]) / c:                                    # try 5: mostly off the Patch (a short valley whose foot runs off
            continue                                                         #   the west edge: 202 y 777) is not measured, like one wholly off
        measured += 1
        assert np.mean(hits) >= ALONG_SHARE, f"valley at y {ys:.0f}: cut over {np.mean(hits):.0%} of its length, not {ALONG_SHARE:.0%}"
    assert measured >= macro.DIP_VALLEY_N[0] - 1, f"only {measured} valleys measured"


@pytest.mark.fast
@pytest.mark.parametrize("seed", [42, 101, 202])
def test_new_pick_weight_is_zero_on_and_east_of_the_crest(seed):
    """Form 3 m2: generator.hybrid_parts blends the second quilt pick by dip_pick; on and east of the crest it must be exactly 0."""
    r = replace(R20, seed=seed)
    w = macro.macro_parts(r)[1]["dip_pick"]
    crest = macro.skeleton(r).crest_line
    x = np.arange(w.shape[1]) * r.cell_m
    assert not w[x[None, :] >= crest[:, None]].any()
    assert w.max() == 1.0 and 0 < w.mean() < 0.5                              # full on the dip slope, not everywhere
