"""Erosion route for fix 5b (not adopted): stream power (relief.erosion.stream_step) on the west slope only, after the generator. From Tools/: PYTHONPATH=. python gen/out/fix5e_erode_west.py tag K years steps (sp1: 1e-4 10000 20; sp2: 3e-4 10000 30)"""
import sys, time
from dataclasses import replace
import numpy as np
sys.path.insert(0, "gen/out")
from relief import generator as g, erosion as e, steps
import fix5_gate as fg
tag, K, yrs, n = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4])
P = ((1900,765),(1500,893),(1100,789),(700,749),(300,657),(-100,610),(-500,614),(-900,522),(-1300,450),(-1700,590))
r = replace(g.C3_PRESET, seed=42, **fg.FIX4F, min_relief_m=0, crest_heights=P)
z = g.generate(r)
x, y = g._grid(r)
cl = g.zones(r, y[:, 0] - 2000.0)["cl"][:, None]
kmap = K * np.clip((cl - x - 100.0) / 200.0, 0, 1)          # west of the crest only, 0 within 100 m of it
d = e.Dials()
t = time.time()
for i in range(n):
    z = e.fill(z, d.fill_eps_m)
    z, a = e.stream_step(z, kmap, yrs / n, d)
print(f"{n} steps {time.time() - t:.0f} s")
np.save(f"gen/out/{tag}_z.npy", steps.north_up(r, z).astype(np.float32))
