import sys, time
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
sys.path.insert(0, str(HERE.parents[1]))
from loop import run_loop
from state import State

BASE = dict(rainfall=860.0, kCap=1e-6, kBase=1e-5, diffusivity=1e-121, criticalSlope=0.8, upliftRate=1e-3, loopCount=5, timeStep=100.0)


def make(n=60, seed=0, hard_left=True):
    from landlab import RasterModelGrid
    from landlab.components import LithoLayers
    g = RasterModelGrid((n, n), xy_spacing=10.0)
    rng = np.random.default_rng(seed)
    z = g.add_zeros("topographic__elevation", at="node")
    from scipy.ndimage import gaussian_filter
    nz = gaussian_filter(rng.standard_normal((n, n)), 10)  # smoothed like the real start noise (white noise = ~50k pits, 20 s/step)
    z[:] = 5.0 * (nz / nz.std()).ravel() + 0.02 * g.x_of_node
    # vertical-ish bands: depth offset grows with x, so hard (1) / soft (2) alternate across x
    f = -g.x_of_node * (600.0 / g.x_of_node.max())  # negative offset so the contacts cross the surface (a positive one leaves layer 1 everywhere)
    lith = LithoLayers(g, 20.0 * np.arange(1, 40), [1 if i % 2 == 0 else 2 for i in range(39)],
                       {"K_sp": {1: 1e-6, 2: 1e-5}}, function=lambda x, y: f)
    return State(grid=g, lith=lith, granite=np.zeros(n * n, bool), uplift_shape=np.ones(n * n), ring=0)


def d(**kw):
    return {**BASE, **kw}


# 1 runs + 5 report
s = make()
rep = run_loop(s, d(), log=lambda *_: None)
z = s.grid.at_node["topographic__elevation"]
assert np.isfinite(z).all()
assert rep == {"loop_count": 5, "time_step_years": 100.0, "negative_area_cells": 0}, rep
print("1,5 ok", rep)

# 2 uplift: no erosion, no creep
s = make(); k0 = s.lith["K_sp"].copy(); z0 = s.grid.at_node["topographic__elevation"][s.grid.core_nodes].mean()
run_loop(s, d(kCap=0.0, kBase=0.0, diffusivity=1e-12), log=lambda *_: None)
rise = s.grid.at_node["topographic__elevation"][s.grid.core_nodes].mean() - z0
want = 1e-3 * 100.0 * 5
assert abs(rise - want) / want < 0.01, (rise, want)
assert np.array_equal(s.lith["K_sp"], k0), "K pattern moved"
print("2 ok", rise, want)

# 3 hard vs soft: same flow, same drainage; compare lowering of K-high vs K-low cells
s = make(); g = s.grid
z0 = g.at_node["topographic__elevation"].copy(); K = s.lith["K_sp"].copy()
run_loop(s, d(upliftRate=0.0, diffusivity=1e-12), log=lambda *_: None)
low = z0 - g.at_node["topographic__elevation"]
c = np.zeros(g.number_of_nodes, bool); c[g.core_nodes] = True
soft, hard = low[c & (K == 1e-5)].mean(), low[c & (K == 1e-6)].mean()
assert soft > hard, (soft, hard)
print("3 ok soft", soft, "hard", hard)

# 4 runoff
mx = []
for r in (500.0, 1000.0):
    s = make(); run_loop(s, d(rainfall=r, loopCount=1), log=lambda *_: None)
    mx.append(s.grid.at_node["surface_water__discharge"].max())
print("4 max discharge at 500 / 1000 mm/yr:", mx, "ratio", mx[1] / mx[0])
assert 1.8 < mx[1] / mx[0] < 2.2

# 6 repeatable
a, b = make(), make()
run_loop(a, d(), log=lambda *_: None); run_loop(b, d(), log=lambda *_: None)
assert np.array_equal(a.grid.at_node["topographic__elevation"], b.grid.at_node["topographic__elevation"])
print("6 ok")

# 7 cost at 500x500
s = make(500); t = time.time(); run_loop(s, d(loopCount=3), log=lambda *_: None)
print("7 seconds per step at 500x500: %.2f" % ((time.time() - t) / 3))
# 8 creep runs and does not raise the highest point (no uplift, no erosion)
s = make(); z0 = s.grid.at_node["topographic__elevation"].copy()
run_loop(s, d(kCap=0.0, kBase=0.0, upliftRate=0.0, diffusivity=0.05, timeStep=5000.0), log=lambda *_: None)
z1 = s.grid.at_node["topographic__elevation"]
assert np.isfinite(z1).all() and not np.array_equal(z0, z1), "creep did nothing"
assert z1.max() <= z0.max() + 1e-9, (z1.max(), z0.max())
print("8 ok max", z0.max(), "->", z1.max())
# 9 snapshots: default adds none; fractions copy the heights after step round(f * loopCount)
s = make(); assert "snapshots" not in run_loop(s, d(), log=lambda *_: None)
s = make(); rep = run_loop(s, d(loopCount=4), log=lambda *_: None, snapshot_fractions=(0.5, 1.0))
sn = rep.pop("snapshots")
assert set(sn) == {0.5, 1.0} and np.array_equal(sn[1.0], s.grid.at_node["topographic__elevation"]) and not np.array_equal(sn[0.5], sn[1.0])
s2 = make(); run_loop(s2, d(loopCount=2), log=lambda *_: None)  # same seed and dials, stopped after step 2
assert np.array_equal(sn[0.5], s2.grid.at_node["topographic__elevation"]), "snapshot at 50% differs from a 2-step run"
print("9 ok")
print("all ok")
