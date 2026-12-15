"""Stage 3 erosion on the forces stack. Card: m03-terrain-modelling-2026-11-11--erosion-stage.
Landlab parts (the frozen Tools/sim loop): FlowAccumulator D8 + depression routing, FastscapeEroder, TaylorNonLinearDiffuser.
New here: each cell's K comes from the rock the forces lookup finds at that cell's current position in the stack.
Heights are metres above the valley floor (base level = 0, all four edges held there).
Seed draws, in order: squeeze bearing, start roughness. Nothing else is random.
"""
import sys
from dataclasses import dataclass, field
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))  # Tools/
from forces.model import CENTRE, PACKAGES, Dials, lookup  # noqa: E402

CELL = 20.0
HARD = np.array([p[2] == "hard" for p in PACKAGES])  # per package index
Y_CUT = CENTRE[1]  # E2 flat cut height in the stack: mid-depth of the picture window


@dataclass(frozen=True)
class Params:
    seed: int = 42
    cells: int = 200                 # 200 cells of 20 m = 4 km; nodes = cells + 1 (matches the 201-sample card 11 format)
    steps: int = 100
    model_years: float = 20e6        # worked out in the card's Build notes (T = 20 Myr)
    H: float = 600.0                 # PLACEHOLDER start height above valley floor (C3 relief 607 m), never tuned
    uplift: float = 175.0            # E3 total, midpoint of 100-250 m
    uplift_last: float = 0.25        # PLACEHOLDER fraction of model time over which E3 is applied (the last part)
    k_hard: float = 1e-8             # unverified (sandstone-erodibility-k)
    k_soft: float = 3e-7             # unverified
    m: float = 0.5
    n: float = 1.0
    diffusivity: float = 0.001       # PLACEHOLDER (frozen sim's untuned value), m2/yr
    slope_crit: float = 1.0          # PLACEHOLDER (frozen sim's untuned value)
    roughness: float = 2.0           # PLACEHOLDER start roughness, m (uniform 0..2)
    forces: Dials = field(default_factory=lambda: Dials(dip_deg=25.0, n_thrusts=3))  # west dip 25, 3 thrusts, fold off


def seed_draws(p):
    """Bearing of the squeeze (degrees, 90 = E-W to 135 = NW-SE) and the start roughness grid."""
    rng = np.random.default_rng(p.seed)
    bearing = float(rng.uniform(90.0, 135.0))
    rough = rng.uniform(0.0, p.roughness, (p.cells + 1, p.cells + 1))
    return bearing, rough


def stack_x(p, bearing, e, n):
    """Position across the ridges (forces x) for map position (e, n): along the bearing, Patch centre at forces x = CENTRE."""
    b = np.radians(bearing)
    half = p.cells * CELL / 2
    s = e * np.sin(b) + n * np.cos(b)
    return CENTRE[0] + s - half * (np.sin(b) + np.cos(b))


def package_at(p, bearing, e, n, z, u_cum):
    """Package index (clipped into the stack) for material at height z above the valley floor.
    Uplift lifted the whole column by u_cum, so the material now at z sat u_cum lower in the stack.
    shortcut: points outside the stack take the nearest package; creep deposits are not tracked (they take the lookup of their new height)."""
    y = Y_CUT - p.H + z - u_cum
    pkg, _ = lookup(p.forces, stack_x(p, bearing, e, n), y)
    return np.clip(pkg, 0, len(PACKAGES) - 1)


def uplift_in_step(p, t0, t1):
    """E3: even raise, total p.uplift spread evenly over the last p.uplift_last of model time; share of it inside [t0, t1]."""
    start = p.model_years * (1 - p.uplift_last)
    return p.uplift * max(0.0, t1 - max(t0, start)) / (p.model_years - start)


def run(p, snapshot_fractions=(), log=print):
    """Returns dict: z (nodes x nodes, row 0 = south), bearing, u_cum, snapshots {f: (z, u_cum)}, years/step."""
    from landlab import RasterModelGrid
    from landlab.components import DepressionFinderAndRouter, FastscapeEroder, FlowAccumulator, TaylorNonLinearDiffuser

    bearing, rough = seed_draws(p)
    nn = p.cells + 1
    grid = RasterModelGrid((nn, nn), xy_spacing=CELL)  # all four edges open = fixed at base level
    z = grid.add_zeros("topographic__elevation", at="node")
    core = grid.status_at_node == grid.BC_NODE_IS_CORE
    z[core] = p.H + rough.ravel()[core]  # E2 start surface: flat cut H above the valley floor + roughness
    e, n = grid.x_of_node, grid.y_of_node
    fa = FlowAccumulator(grid, flow_director="D8", depression_finder=DepressionFinderAndRouter)
    sp = FastscapeEroder(grid, K_sp=p.k_soft, m_sp=p.m, n_sp=p.n)
    ld = TaylorNonLinearDiffuser(grid, linear_diffusivity=p.diffusivity, slope_crit=p.slope_crit, dynamic_dt=True)
    dt = p.model_years / p.steps
    at_step = {f: max(1, round(f * p.steps)) for f in snapshot_fractions}
    snaps, u_cum = {}, 0.0
    for i in range(p.steps):
        fa.run_one_step()
        pkg = package_at(p, bearing, e, n, z, u_cum)  # K from the rock now at each cell
        sp.K = np.where(HARD[pkg], p.k_hard, p.k_soft)
        sp.run_one_step(dt)
        ld.run_one_step(dt)
        up = uplift_in_step(p, i * dt, (i + 1) * dt)
        z[core] += up
        u_cum += up
        for f, k in at_step.items():
            if k == i + 1:
                snaps[f] = (z.reshape(nn, nn).copy(), u_cum)
        if (i + 1) % max(1, p.steps // 5) == 0:
            log(f"  step {i + 1}/{p.steps}")
    return {"z": z.reshape(nn, nn).copy(), "bearing": bearing, "u_cum": u_cum, "snapshots": snaps, "dt": dt}
