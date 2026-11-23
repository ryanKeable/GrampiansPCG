"""Offline terrain simulation: compose recipe, stack, loop, finish, outputs. One Seed, one rng."""
import json
import sys
import time
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path[:0] = [str(HERE), str(ROOT / "Tools")]

import recipe as rcp  # noqa: E402
from consts import CELL  # noqa: E402
from finish import finish  # noqa: E402
from loop import run_loop  # noqa: E402
from outputs import write_outputs  # noqa: E402
from stack import build_state  # noqa: E402

RecipeError = rcp.RecipeError  # run.py catches this
FRACTIONS = (0.25, 0.5, 0.75)
XSEC_DEPTH_M, XSEC_STEP_M = 1000, 10
HARD, SOFT, GRANITE = 1, 2, 3  # rock classes in process.npz (hard and soft are the Lithology ids)


def _setup_picture(state, z0):
    """Start heights, rock at the start surface and a west-east slice through the middle row, before the loop runs."""
    lith, g = state.lith, state.grid
    n, ring = g.number_of_node_rows, state.ring
    side = n - 2 * ring
    # Landlab stores layers oldest first (row -1 is the surface); flip to top first. No public per-layer id accessor in 2.11.
    ids = lith._layers[lith._rock_id_name][::-1]
    dz = lith.dz[::-1]
    top = np.take_along_axis(ids, (dz > 0).argmax(axis=0)[None], 0)[0].astype(np.int8)
    top[state.granite] = GRANITE
    row = ring + side // 2  # grid row (south-up) of the cut
    depths = np.arange(0, XSEC_DEPTH_M, XSEC_STEP_M)
    xsec = np.empty((len(depths), side), np.int8)
    for j, col in enumerate(range(ring, n - ring)):
        node = row * n + col
        k = np.searchsorted(np.cumsum(dz[:, node]), depths, side="right").clip(max=len(ids) - 1)
        xsec[:, j] = GRANITE if state.granite[node] else ids[k, node]
    crop = lambda a: np.ascontiguousarray(np.flipud(a.reshape(n, n)[ring:n - ring, ring:n - ring]))  # as finish()
    return {"start": crop(z0).astype("float32"), "rock_start": crop(top), "xsec": xsec,
            "xsec_depth_step_m": XSEC_STEP_M, "xsec_row_north_up": side - 1 - side // 2}


def run_recipe(path, out_dir, log=print):
    """Validate, resolve, simulate, write. Nothing is created on disk until the recipe is accepted."""
    recipe = rcp.load(path)
    rcp.validate(recipe)
    rng = np.random.default_rng(recipe["seed"])  # the only random source
    dials = rcp.resolve(recipe, rng)
    t0 = time.time()
    state = build_state(dials, rng)
    n = state.grid.number_of_node_rows
    z0 = state.grid.at_node["topographic__elevation"].copy()
    proc = _setup_picture(state, z0)
    rep = run_loop(state, dials, log, snapshot_fractions=FRACTIONS)
    for f, s in rep.pop("snapshots").items():
        proc[f"snap_{round(f * 100)}"] = finish(s.reshape(n, n), dials, state.ring).astype("float32")
    z = finish(state.grid.at_node["topographic__elevation"].reshape(n, n), dials, state.ring)
    rep.update(grid_cells=[n, n], cropped_cells=list(z.shape), cell_size_m=CELL,
               nan_cells=int(np.isnan(z).sum()), granite_cells=int(state.granite.sum()),
               run_seconds=round(time.time() - t0, 1), resolved_dials=dials)
    assert rep["nan_cells"] == 0 and rep["negative_area_cells"] == 0, rep
    return rep, write_outputs(Path(out_dir), recipe, z, rep, log, process=proc)
