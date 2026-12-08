"""Form 4: the west lowland comes from the dip slope's reach (C3 reading shapes 7 and 10): with west_dip_deg the main dip slope runs down at
that angle until it meets the west base level, so the high north runs off the west edge. Dial 0 is the old macro bit for bit, and nothing
east of the main crest moves."""
import hashlib
from dataclasses import replace

import numpy as np
import pytest
from scipy.ndimage import uniform_filter

from relief import macro

R20 = macro.GrampiansRecipe(cell_m=20.0)
# sha256 of macro_parts(seed 42, cell 20 m) z with form 3 off (its default), taken at ea80b6a and unchanged by form 3 try 4 (2026-12-01, this machine).
# Form 3 on (and its dip_pick) is not pinned here: form 3 retunes would break a form 4 test.
OFF_Z = "a178557b959f83a972b695fe27512873e4b95a0fa985f84cb8a0f03f1f573738"


@pytest.mark.fast
def test_dial_off_is_the_old_macro():
    z, _ = macro.macro_parts(replace(R20, west_dip_deg=0.0, dip_valleys=False, east_hill=False, summit_crest=False))   # forms 5, 6 off: the pin predates them
    assert hashlib.sha256(z.tobytes()).hexdigest() == OFF_Z


@pytest.mark.fast
@pytest.mark.parametrize("seed", [42, 101, 202])
def test_nothing_east_of_the_crest_moves(seed):
    on, off = replace(R20, seed=seed, west_dip_deg=13.5), replace(R20, seed=seed, west_dip_deg=0.0)
    d = np.abs(macro.macro(on) - macro.macro(off))
    crest = macro.skeleton(on).crest_line
    assert np.array_equal(crest, macro.skeleton(off).crest_line), "the crest moved"
    x = np.arange(d.shape[1]) * on.cell_m
    east = x[None, :] > crest[:, None] + 5 * macro.MACRO_SIGMA_M + on.cell_m   # the change is before the macro blur
    assert d[east].max() < 1e-2, "the west reach moved ground east of the crest"
    assert d[~east].max() > 10.0, "the west reach changed nothing"


@pytest.mark.fast
@pytest.mark.parametrize("seed", [42, 101, 202])
def test_north_dip_slope_runs_to_the_west_edge(seed):
    """Macro only, the dip_slope_width.py measure: in the north half (y 1800-3700) the first x from the west where the across slope passes
    5 deg (the lowland edge) is within 200 m of the west edge (C3: 0 m)."""
    r = replace(R20, seed=seed, west_dip_deg=13.5)
    z, crest = macro.macro(r), macro.skeleton(r).crest_line
    g = np.abs(np.gradient(uniform_filter(z, 3), r.cell_m, axis=1))
    edges = []
    for i in range(round(1800 / r.cell_m), round(3700 / r.cell_m)):
        st = np.flatnonzero(g[i, :round(crest[i] / r.cell_m)] > np.tan(np.radians(5)))
        edges.append(st[0] * r.cell_m if st.size else crest[i])
    assert np.median(edges) <= 200.0, np.median(edges)


def test_quilt_pick_east_of_the_crest_is_unchanged(monkeypatch):
    """f4_try1 gate: the old quilt pick saw west_dip_deg and re-picked detail across the whole Patch (40-49 m east of x 2400). The 10 m
    hybrid before the rills must not move east of the crest + the quilt's stated reach (layer plan 2026-12-02: the quilt now picks from the
    real macro, locally; was crest + 5 macro sigma with the old pick). Rills are skipped: they follow flow from the whole Patch and
    may move a little (generator's own form, checked on the export). Not fast: two hybrids, ~1 min."""
    from relief import quilt
    from relief import generator
    monkeypatch.setattr(generator, "_rills", lambda z, *a, **k: z)
    monkeypatch.setattr(generator, "_breach", lambda z, *a, **k: z)
    on = replace(macro.GrampiansRecipe(seed=42), cell_m=10.0)
    a, b = generator.hybrid(on), generator.hybrid(replace(on, west_dip_deg=0.0))
    crest = macro.skeleton(on).crest_line
    x = np.arange(a.shape[1]) * on.cell_m
    east = x[None, :] > crest[:, None] + quilt.LOCAL_REACH_M + on.cell_m
    assert east.any() and np.abs(a - b)[east].max() < 0.1      # L1's bound


@pytest.mark.fast
@pytest.mark.parametrize("seed", [42, 101, 202])
def test_old_gullies_keep_their_old_reach(seed, monkeypatch):
    """Form 4 try 3 (f4_solo review: even E-W swells on the new slope): with west_dip_deg on and dip_valleys off, the old gully field is 0 on
    the main dip slope west of its west_dip_deg = 0 reach (strata w >= that width), before the post blur."""
    r = replace(R20, seed=seed, dip_valleys=False, west_dip_deg=13.5)
    S = macro._structure(r)
    base = S["floor"] + 200.0                                                # height above the floor: the cap does not bind
    monkeypatch.setattr(macro.ndimage, "gaussian_filter", lambda a, *x, **k: a)   # _post's blur off: the field itself
    full = macro._post(r, S, base)
    flat = macro._post(replace(r, west_gully_depth_m=0.0), S, base)
    gully = flat - full
    w0 = macro._dip_width(replace(r, west_dip_deg=0.0), S)[1]
    west = (S["k"] == 0) & (S["w"] >= w0)
    assert west.any() and np.abs(gully[west]).max() < 1e-9
    assert gully[(S["k"] == 0) & (S["w"] < 0.5 * w0)].max() > 10.0, "the gully field is gone"


def _fill_depth(z):
    """Priority-flood fill from the grid edge, minus z: the depth of water each closed pit would hold."""
    import heapq
    n, m = z.shape
    f = np.full_like(z, np.inf)
    h = []
    for i in range(n):
        for j in range(m):
            if i in (0, n - 1) or j in (0, m - 1):
                f[i, j] = z[i, j]
                heapq.heappush(h, (z[i, j], i, j))
    while h:
        v, i, j = heapq.heappop(h)
        for a, b in ((i + 1, j), (i - 1, j), (i, j + 1), (i, j - 1)):
            if 0 <= a < n and 0 <= b < m and f[a, b] == np.inf:
                f[a, b] = max(z[a, b], v)
                heapq.heappush(h, (f[a, b], a, b))
    return f - z


@pytest.mark.fast
@pytest.mark.parametrize("seed", [42, 101, 202])
def test_no_new_closed_pits(seed):
    """Form 4 m2: the reach adds no closed pit deeper than 6 m (generator._breach opens only 4-6 m) that the dial-off macro lacks nearby.
    Try 3's gully ends (WEST_GULLY_FADE 0.25) left 28 m (42), 16 m (101) and 11 m (202) pits here, and the export kept them."""
    r = replace(R20, seed=seed, dip_valleys=False)
    new = _fill_depth(macro.macro(r))
    old = _fill_depth(macro.macro(replace(r, west_dip_deg=0.0)))
    from scipy.ndimage import maximum_filter
    bad = (new > 6.0) & (new > maximum_filter(old, 5) + 1.0)
    assert not bad.any(), f"{bad.sum()} cells in new pits, deepest {new[bad].max():.1f} m"
