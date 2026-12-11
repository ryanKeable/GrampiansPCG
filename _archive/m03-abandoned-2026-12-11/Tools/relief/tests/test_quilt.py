"""Hybrid pipeline: macro.py stays DEM-blind and smooth; quilt.py is seeded, keeps the macro, never reuses a stamp nearby, cuts along the cheapest path."""
import sys
from dataclasses import replace
from pathlib import Path

import numpy as np
from scipy import ndimage

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))  # Tools/
from relief import macro as M, quilt as Q  # noqa: E402

R = M.GrampiansRecipe(seed=42, size_m=1200.0, cell_m=10.0)   # 121 x 121 at 10 m: fast


def _skeleton():
    # forms under the macro sigma are added after the blur on purpose (author 2026-11-24): off here, so the blurred skeleton is what is tested
    return M.macro(replace(R, size_m=4000.0, ravine_depth_m=0, west_gully_depth_m=0, apron_step_ripple_m=0, se_ridge_relief_m=0))


def _hp_ratio(o, z):
    """Std of what is under the macro sigma, off the cliff band (100 m clear of faces over 35 deg, 11-14 % of the Patch), over std of z."""
    hp = o - ndimage.gaussian_filter(o, M.MACRO_SIGMA_M / 10.0, mode="nearest")
    gy, gx = np.gradient(z, 10.0)
    off = ~ndimage.binary_dilation(np.degrees(np.arctan(np.hypot(gx, gy))) > 35, iterations=10)
    return hp[off].std() / z.std()


# measured 2026-11-24: real skeleton 0.0427; planted +-8 m of 30 m-wavelength noise 0.0563 (+2 m 0.0436, +4 m 0.0465). Limit 0.05: real passes with 17 % margin, planted fails by 13 %.
SMOOTH_LIMIT = 0.05


def test_macro_never_reads_a_dem_and_is_smooth():
    imports = [ln for ln in Path(M.__file__).read_text().splitlines() if ln.lstrip().startswith(("import ", "from "))]
    assert not any(w in ln for ln in imports for w in ("rasterio", "gen", "quilt", "common"))
    assert "open(" not in Path(M.__file__).read_text()
    z = _skeleton()
    assert _hp_ratio(z, z) < SMOOTH_LIMIT                 # nothing much under the macro sigma, except the crisp cliff band (author 2026-11-24)


def test_smoothness_check_rejects_planted_noise():
    z = _skeleton()
    x, y = np.meshgrid(np.arange(z.shape[1]) * 10.0, np.arange(z.shape[0]) * 10.0)
    assert _hp_ratio(z + 8 * np.sin(2 * np.pi * x / 30) * np.sin(2 * np.pi * y / 30 + 1), z) > SMOOTH_LIMIT


def test_cut_follows_the_zero_cost_column():
    E = np.ones((20, 8))
    E[:, 5] = 0
    assert (Q._cut(E) == 5).all()


def test_quilt_seeded_keeps_macro_no_reuse():
    z = M.macro(R)
    log = []
    a = Q.quilt(z, 42, R.strike_bearing_deg, log)
    assert np.array_equal(a, Q.quilt(z, 42, R.strike_bearing_deg)) and not np.array_equal(a, Q.quilt(z, 101, R.strike_bearing_deg))
    s = Q.MACRO_SIGMA_M / Q.CELL_M
    # detail moves the macro less than a real DEM's own split does (C2-C6: 17-34 m max at this sigma, measured 2026-11-23)
    assert np.abs(ndimage.gaussian_filter(a - z, s, mode="reflect")).max() < 15.0
    # layer plan 2026-12-02: the no-reuse rule is local. No two fine blocks within REUSE_BLOCKS of each other share source ground
    b = np.array([(bi, bj) for bi, bj, *_ in log])
    src = np.array([(r, c) for *_, r, c in log])
    d = np.abs(src[:, None] - src[None]).max(-1)
    near = (np.abs(b[:, None] - b[None]).max(-1) <= Q.REUSE_BLOCKS) & ~np.eye(len(b), dtype=bool)
    assert near.any() and d[near].min() >= Q.REUSE_GAP * Q.library()["P"]


def _lattice(d, per):
    """Peak / mean of curvature energy folded by (row or column) position mod per: about 1.05-1.1 on real C3 and off-lattice periods."""
    out = []
    for c in (np.abs(np.diff(d, 2, axis=1)).mean(0), np.abs(np.diff(d, 2, axis=0)).mean(1)):
        k = (np.arange(c.size) + 1) % per
        f = np.bincount(k, c, per) / np.bincount(k, minlength=per)
        out.append(f.max() / f.mean())
    return max(out)


# measured 2026-11-24 on the quilt detail (4 km, Seed 42): real 1.114 at mod 16, 1.120 at mod 24 (other periods 17-31 reach 1.184). A plain lattice of
# +0.1 m on every 16th / 24th row and column scores 1.27 / 1.22; +0.25 m scores 1.67 / 1.64. Limit 1.20 (real passes by 0.08; the planted +0.25 m lattice fails by 0.44).
# The macro cliff alone was once seen at 1.1-1.36 at mod 24 (comment in git history); real output is 1.12 here, so watch this limit if the macro changes.
LATTICE_LIMIT = 1.20
BLOCK_STEP = round((Q.STAMP_M - Q.OVERLAP_M) / Q.CELL_M)   # 24 cells: the regular step before the +-JITTER_CELLS Seed draw


def _detail():
    z = M.macro(replace(R, size_m=4000.0))
    return Q.quilt(z, 42, R.strike_bearing_deg) - z


def test_no_block_lattice():
    """Seams on a regular block lattice (step 24 cells, or the 16-cell coarse step) show as curvature peaks at that period (reviewer, 2026-11-23: was 1.4-1.5)."""
    d = _detail()
    for per in (16, BLOCK_STEP):
        assert _lattice(d, per) < LATTICE_LIMIT, per


def test_lattice_check_rejects_planted_lattice():
    d = _detail()
    for per in (16, BLOCK_STEP):
        lat = np.zeros_like(d)
        lat[:, ::per] = 0.25
        lat[::per, :] += 0.25
        assert _lattice(d + lat, per) > LATTICE_LIMIT, per
