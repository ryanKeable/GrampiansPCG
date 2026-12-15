import sys, numpy as np
import engine as E
seed, dx, t, dt = int(sys.argv[1]), float(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4])
for kv in sys.argv[5:]:
    k, v = kv.split("="); setattr(E, k, float(v))
g = E.make_grid(dx)
z0, rock, u, c, info = E.build(seed, g)
for tt in (0.0, t / 4, t):
    z, zf, g2, rock2, info2 = E.run(seed, dx, tt, dt) if tt > 0 else (None, None, g, rock, info)
    zz = z0 if tt == 0 else z
    P = E.crop(zz, g)
    rows = np.linspace(0, P.shape[0] - 1, 5).astype(int)
    print(f"t={tt:.1e} crest max per row (N..S):", [round(float(P[r].max())) for r in rows], "argmax x:", [int(P[r].argmax() * dx) for r in rows])
