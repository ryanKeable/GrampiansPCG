"""Setup rules S1-S4: rock stack, fold, granite disc, start surface, uplift-noise profile.
Rules: Resources/Docs/Research/m03-...--terrain-rules.md. Seed draws, in order: start roughness, granite centre, uplift profile.
"""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from consts import CELL, PATCH  # noqa: E402
from state import State  # noqa: E402


def build_state(dials, rng):
    from landlab import RasterModelGrid
    from landlab.components import LithoLayers

    if dials["count"] > 0:
        raise NotImplementedError("dome count > 0 is not implemented in this prototype")
    ring = round(dials["ringWidth"] / CELL)
    n = round(PATCH / CELL) + 2 * ring
    grid = RasterModelGrid((n, n), xy_spacing=CELL)  # x = east, y = north, row 0 = south

    # S4 start surface: flat (0 m) plus uniform 0..noiseAmplitude m per-cell roughness, no smoothing, no tilt [G1][M1]
    z = grid.add_zeros("topographic__elevation", at="node")
    z[:] = rng.uniform(0.0, dials["noiseAmplitude"], n * n)

    # S1 squeeze: alternating hard (id 1) and soft (id 2) bands, dipping away from the squeeze
    dip_dir = np.radians((dials["bearing"] + 180) % 360)       # slabs tilt toward the side they moved to
    dip = np.radians(10 + 35 * dials["intensity"])             # placeholder mapping, cap under 45 deg
    de, dn = np.sin(dip_dir), np.cos(dip_dir)
    se, sn = -dn, de                                           # strike (along-ridge) direction
    T = dials["layerThickness"]
    amp, wl = dials["foldAmplitude"], dials["foldWavelength"]
    x = grid.x_of_node - float(grid.x_of_node.min())
    y = grid.y_of_node - float(grid.y_of_node.min())
    s = x * de + y * dn
    f_all = (s - (min(0, de * (n - 1) * CELL) + min(0, dn * (n - 1) * CELL))) * np.tan(dip)
    if amp > 0:  # S2 fold: a wave along strike
        f_all = f_all + amp * np.sin(2 * np.pi * (x * se + y * sn) / wl)
    # LithoLayers: layer i bottom is at depth f + z0s[i], clipped at 0. Shift f so its top is 0, else layer 0
    # (hard rock) covers the whole grid and no stripes show (the first draft had that bug).
    f_all = f_all - f_all.max()
    n_layers = int(np.ceil((np.ptp(f_all) + 3000) / T)) + 2
    ids = [1 if i % 2 == 0 else 2 for i in range(n_layers)]
    attrs = {"K_sp": {1: dials["kCap"], 2: dials["kBase"]}}
    lith = LithoLayers(grid, T * np.arange(1, n_layers + 1), ids, attrs,
                       function=lambda x, y: f_all)  # Landlab counts co_varnames: exactly two names

    # S3 granite: one disc with a Seed-placed centre; K = kBase there is applied by the loop
    granite = np.zeros(n * n, bool)
    if dials["graniteShare"] > 0:
        r = np.sqrt(dials["graniteShare"] * PATCH**2 / np.pi)
        cx, cy = rng.uniform(r, PATCH - r, 2) + ring * CELL
        granite = np.hypot(grid.x_of_node - cx, grid.y_of_node - cy) < r

    # L4 along-ridge uplift noise profile (flat when alongRidgeNoise is 0)
    prof = rng.standard_normal(64)
    sc = grid.x_of_node * se + grid.y_of_node * sn
    t = (sc - sc.min()) / (np.ptp(sc) + 1e-9) * 63
    uplift_shape = 1 + dials["alongRidgeNoise"] * np.interp(t, np.arange(64), prof)
    return State(grid=grid, lith=lith, granite=granite, uplift_shape=uplift_shape, ring=ring)
