"""Gate metrics and hypothesis checks. Crest and asymmetry definitions are placeholders (card gives none)."""
import numpy as np
from scipy.ndimage import distance_transform_edt, uniform_filter1d

from .model import CELL, HARD, package_at


def crest_mask(z, bearing):
    """Crest cells by the landform checker's rule (Tools/landforms/measure.py trace_crests, read-only): highest cell within +-HALF_PROFILE
    cells across the ridge, at least MIN_PROMINENCE_M above both profile ends, lines of MIN_CREST_CELLS+ cells.
    z: row 0 = south (our convention); flipped to the checker's north-up inside. The 8 lines are the same as trace_crests' own
    (a test checks the cell count against sum of its crest heights); it does not return positions, so they are rebuilt here."""
    from landforms import measure as M
    zn = np.flipud(z)
    ux, uy = np.sin(np.radians(bearing)), np.cos(np.radians(bearing))
    rr, cc = np.mgrid[:zn.shape[0], :zn.shape[1]].astype(float)
    h = M.HALF_PROFILE
    prof = np.stack([M._sample(zn, rr - uy * o, cc + ux * o) for o in range(-h, h + 1)])
    zc = prof[h]
    ok = (zc >= prof.max(axis=0)) & (zc - np.maximum(prof[0], prof[-1]) >= M.MIN_PROMINENCE_M)
    ok[:h] = ok[-h:] = False
    ok[:, :h] = ok[:, -h:] = False
    lab, n = M.ndimage.label(ok, structure=np.ones((3, 3)))
    sizes = M.ndimage.sum(ok, lab, range(1, n + 1))
    keep = np.isin(lab, 1 + np.nonzero(np.asarray(sizes) >= M.MIN_CREST_CELLS)[0])
    return np.flipud(keep)


def crest_shift(za, zb, bearing):
    """Distance in cells from each crest cell of za to the nearest crest cell of zb (Chebyshev). Returns array or None."""
    ca, cb = crest_mask(za, bearing), crest_mask(zb, bearing)  # distance_transform below works on any orientation
    if not ca.any() or not cb.any():
        return None
    d = distance_transform_edt(~cb, return_distances=True, return_indices=True)[1]
    ii, jj = np.nonzero(ca)
    return np.maximum(np.abs(d[0][ii, jj] - ii), np.abs(d[1][ii, jj] - jj))


def gate_row(za, zb, bearing, name):
    sh = crest_shift(za, zb, bearing)
    out = {"pair": name, "median_abs_dz_m": float(np.median(np.abs(za - zb))), "crest_cells": int(crest_mask(za, bearing).sum())}
    if sh is None:
        out.update(crest_max_shift_cells=None, crest_within_1_cell=None)
    else:
        out.update(crest_max_shift_cells=int(sh.max()), crest_p95_shift_cells=float(np.percentile(sh, 95)), crest_within_1_cell=float((sh <= 1).mean()))
    return out


FLAT_DEG = 5.0  # PLACEHOLDER: cells flatter than this have no facing direction


def facing_stats(z, bearing):
    """Slope by facing direction relative to the dip. The beds dip toward -s (west in the stack), s along the bearing, so a face
    looking down-slope toward -s is WITH the dip (dip slope) and one looking toward +s is AGAINST it (scarp side).
    Classes: within 45 deg of +s, within 45 deg of -s, otherwise along strike. Core cells only, 5 cells in from the edge."""
    b = np.radians(bearing)
    gn, ge = np.gradient(z, CELL)  # rows = north
    gs = ge * np.sin(b) + gn * np.cos(b)          # slope along +s
    gp = ge * np.cos(b) - gn * np.sin(b)          # slope along strike
    mag = np.hypot(gs, gp)
    deg = np.degrees(np.arctan(mag))
    f = -gs / np.maximum(mag, 1e-12)              # cos of angle between downhill and +s
    core = np.zeros(z.shape, bool); core[5:-5, 5:-5] = True
    steep = core & (deg >= FLAT_DEG)
    out = {"flat_share": float((core & ~steep).sum() / core.sum())}
    for name, m in (("against_dip_facing_+s", steep & (f > np.cos(np.pi / 4))), ("with_dip_facing_-s", steep & (f < -np.cos(np.pi / 4))),
                    ("along_strike", steep & (np.abs(f) <= np.cos(np.pi / 4)))):
        out[name] = {"area_share_of_core": float(m.sum() / core.sum()), "median_slope_deg": float(np.median(deg[m])) if m.any() else None}
    return out


def hypothesis_checks(p, res):
    """(a) share of crest cells over hard rock; (b) slope by facing direction against / with the dip."""
    z, bearing = res["z"], res["bearing"]
    nn = z.shape[0]
    e, n = np.meshgrid(np.arange(nn) * CELL, np.arange(nn) * CELL)
    cm = crest_mask(z, bearing)
    pkg = package_at(p, bearing, e, n, z, res["u_cum"])
    core = np.zeros_like(z, bool); core[5:-5, 5:-5] = True
    return {"crest_cells": int(cm.sum()), "crest_hard_share": float(HARD[pkg][cm].mean()) if cm.any() else None,
            "hard_share_of_core_cells": float(HARD[pkg][core].mean()), "facing": facing_stats(z, bearing)}
