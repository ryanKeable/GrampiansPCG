"""20 m form tracers shared by gen/score.py, relief/steps.py and relief/forms.py (Phase 1, X6): moved here so the frozen score no longer imports
relief/legacy_generator.py (the coordinate-pinned generator). C3 frame: 200 x 200 at 20 m, north up, one north-south range whose crest lies
400-2600 m east (a measure-side frame assumption, X1); the gate's Part A rotates a field into its strike frame before using these."""
import numpy as np
from scipy import ndimage as ndi

from . import schema as sc
from .c3_features import flow

C = 20.0                                  # was legacy_generator.CELL
N = 200                                   # C3's rows and columns
NORTH = np.arange(N)[::-1] * C            # m north of the Patch's south edge, per row
W = (NORTH > 200) & (NORTH < 3200)        # the window
Y = (N - 1 - np.arange(N)) * C            # m north of the south edge, per row (row 0 = north)


def crest(z):
    """Crest column per row: highest point of the lightly smoothed field between 400 and 2600 m east, then median and Gaussian smoothed (m6_measure)."""
    zs = ndi.gaussian_filter(z, 2)
    lo, hi = int(400 / C), int(2600 / C)
    cols = ndi.median_filter(lo + zs[:, lo:hi].argmax(1), 15)
    return np.round(ndi.gaussian_filter1d(cols.astype(float), 5)).astype(int)


def crest_height(z, cols):
    """Highest cell within 3 cells of the crest column (m7_crest_height2)."""
    return np.array([z[i, max(c - 3, 0):c + 4].max() for i, c in enumerate(cols)])


def cliff_top(z):
    """x (m) of the cliff top per row: the first east-facing cell steeper than 30 deg (m6_crest)."""
    gy, gx = np.gradient(ndi.gaussian_filter(z, 1.5), C)
    m = (np.degrees(np.arctan(np.hypot(gx, gy))) > 30) & (gx < 0)
    m[:, :20] = False; m[:, 130:] = False
    c = np.where(m.any(1), m.argmax(1), -1).astype(float)
    c[c < 0] = np.nan
    ok = np.isfinite(c)
    return ndi.median_filter(np.interp(np.arange(len(c)), np.arange(len(c))[ok], c[ok]), 15) * C


def marks(z):
    """Per-row lines and cell masks the pictures draw. Floor edge = first flat (< 3 deg) cell east of the crest, on a lightly smoothed slope."""
    sl = np.pad(sc.slope_deg(ndi.gaussian_filter(z, 1)), 1, mode="edge")   # Horn slope drops the edge cells
    cr = crest(z)
    steep = sl >= sc.STEEP_DEG
    flat = sl < sc.FLAT_FLOOR_DEG
    east = np.arange(N)[None, :] > cr[:, None]
    fe = np.array([cr[i] + (np.argmax(flat[i, cr[i]:]) if flat[i, cr[i]:].any() else N - cr[i]) for i in range(N)])
    fe = ndi.median_filter(fe, 15)                           # one-row jumps to a far flat patch are noise, as in steps.cliff_top
    face = east & (np.arange(N)[None, :] < fe[:, None])
    foot = np.array([np.where(steep[i] & face[i])[0].max() if (steep[i] & face[i]).any() else cr[i] for i in range(N)])
    _, acc, _, _ = flow(z, C)
    return {"crest": cr, "floor_edge": fe, "cliff_foot": foot, "steep": steep & face, "flat": flat,
            "chan": acc >= sc.CHANNEL_M2, "trunk": acc >= sc.TRUNK_M2}
