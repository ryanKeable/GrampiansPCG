"""Loop rules L1-L4 x loopCount. Rules: Resources/Docs/Research/m03-...--terrain-rules.md."""
import numpy as np
from consts import EXPONENTS


def run_loop(state, dials, log=print, snapshot_fractions=()):
    """Mutates state.grid heights (and state.lith). Returns {loop_count, time_step_years, negative_area_cells}.
    snapshot_fractions: each f adds a copy of the heights after step max(1, round(f * loopCount)) to rep["snapshots"][f] (full grid, south-up).
    """
    from landlab.components import DepressionFinderAndRouter, FastscapeEroder, FlowAccumulator, TaylorNonLinearDiffuser

    grid, lith = state.grid, state.lith
    z = grid.at_node["topographic__elevation"]
    fa = FlowAccumulator(grid, flow_director="D8", depression_finder=DepressionFinderAndRouter,
                         runoff_rate=dials["rainfall"] / 1000.0)   # mm/yr -> m/yr
    sp = FastscapeEroder(grid, K_sp=0.0, m_sp=EXPONENTS["m"], n_sp=EXPONENTS["n"],
                         discharge_field="surface_water__discharge")
    # Landlab 2.11 taylor_nonlinear_hillslope_flux.py: __init__ args l.187-196; dynamic_dt=True sub-steps to the Courant limit (l.264-279, 304-316). MIT; docstring cites Ganti et al. 2012.
    ld = TaylorNonLinearDiffuser(grid, linear_diffusivity=dials["diffusivity"], slope_crit=dials["criticalSlope"], dynamic_dt=True)
    dt, steps = dials["timeStep"], int(dials["loopCount"])
    is_core = grid.status_at_node == grid.BC_NODE_IS_CORE
    lith.rock_id = 2  # creep deposits count as soft rock (placeholder); must be set before lith.run_one_step
    snaps = {}
    at_step = {f: max(1, round(f * steps)) for f in snapshot_fractions}
    last = z.copy()  # heights Lithology saw at its last update (it was built on this surface)
    for i in range(steps):
        fa.run_one_step()                                  # L1
        K = lith["K_sp"].copy()
        K[state.granite] = dials["kBase"]
        sp.K = K
        sp.run_one_step(dt)                                # L2
        ld.run_one_step(dt)                                # L3
        up = dials["upliftRate"] * dt * state.uplift_shape  # L4
        up[~is_core] = 0.0  # boundary nodes are held fixed, so their rock must not rise either
        z += up
        # Float round-off can leave z a hair above last+up, which Landlab reads as a deposit and flips the surface to soft rock.
        # Snap changes under 1e-9 m so only real deposition (creep) changes the layers.
        chg = z - (last + up)
        z -= np.where(np.abs(chg) < 1e-9, chg, 0.0)
        lith.dz_advection = up
        lith.run_one_step()
        last = z.copy()
        for f, k in at_step.items():
            if k == i + 1:
                snaps[f] = z.copy()
        if (i + 1) % max(1, steps // 5) == 0:
            log(f"  step {i + 1}/{steps}")
    rep = {"loop_count": steps, "time_step_years": dt,
           "negative_area_cells": int((grid.at_node["drainage_area"] < 0).sum())}
    if snaps:
        rep["snapshots"] = snaps
    return rep
