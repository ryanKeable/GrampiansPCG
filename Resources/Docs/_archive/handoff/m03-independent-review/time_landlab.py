"""Throwaway: which Landlab eroders accept MFD routing, and how long a step takes on 400x400 at 10 m (the brief's finer grid)."""
import time, traceback
import numpy as np
from landlab import RasterModelGrid
from landlab.components import FlowAccumulator, FastscapeEroder, StreamPowerEroder, SpaceLargeScaleEroder, PriorityFloodFlowRouter

rng = np.random.default_rng(42)


def grid(n=400):
    g = RasterModelGrid((n, n), xy_spacing=10.0)
    z = g.add_zeros("topographic__elevation", at="node")
    z += rng.random(z.size)  # near-flat start, up to 1 m (brief)
    g.set_closed_boundaries_at_grid_edges(True, True, True, False)
    return g


def trial(name, make_router, make_eroder, steps=20, dt=1000.0, U=1e-3):
    g = grid()
    try:
        fr = make_router(g); er = make_eroder(g)
    except Exception as e:
        return name, "refused at setup: " + str(e).splitlines()[0][:160]
    core = g.core_nodes
    t = time.time()
    try:
        for _ in range(steps):
            g.at_node["topographic__elevation"][core] += U * dt
            fr.run_one_step(); er.run_one_step(dt)
    except Exception as e:
        return name, "failed in run: " + (str(e).splitlines() or [repr(e)])[0][:160]
    s = (time.time() - t) / steps
    return name, f"{s*1000:.0f} ms/step -> 1000 steps {s*1000/60:.1f} min"


def soil(g):
    g.add_zeros("soil__depth", at="node")
    g.add_zeros("bedrock__elevation", at="node")[:] = g.at_node["topographic__elevation"]
    return g


tests = [
    ("D8 + Fastscape", lambda g: FlowAccumulator(g, flow_director="D8"), lambda g: FastscapeEroder(g, K_sp=1e-5)),
    ("MFD + Fastscape", lambda g: FlowAccumulator(g, flow_director="MFD"), lambda g: FastscapeEroder(g, K_sp=1e-5)),
    ("MFD + StreamPowerEroder", lambda g: FlowAccumulator(g, flow_director="MFD"), lambda g: StreamPowerEroder(g, K_sp=1e-5)),
    ("PriorityFlood D8 + Fastscape", lambda g: PriorityFloodFlowRouter(g, flow_metric="D8"), lambda g: FastscapeEroder(g, K_sp=1e-5)),
    ("MFD + SpaceLargeScale", lambda g: (soil(g), FlowAccumulator(g, flow_director="MFD"))[1],
     lambda g: SpaceLargeScaleEroder(g, K_sed=1e-5, K_br=1e-5)),
]
for t in tests:
    print(*trial(*t), sep=": ", flush=True)
