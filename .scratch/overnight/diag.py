import sys, numpy as np
import engine as E
seed, dx, t, dt, ns = int(sys.argv[1]), float(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4]), float(sys.argv[5])
g = E.make_grid(dx)
z0, rock, u, c, info = E.build(seed, g)
z, zf, g, rock, info = E.run(seed, dx, t, dt)
d = z0 - z
print("causes", {k: round(v, 2) for k, v in info["causes"].items()})
for name, m in {"west u<-300": u < -300, "east u>300": u > 300}.items():
    print(name, "eroded p10/50/90/99", np.percentile(d[m], [10, 50, 90, 99]).round(1), "fill depth max", (zf - z)[m].max().round(1), "share pits>1m", ((zf - z)[m] > 1).mean().round(3))
