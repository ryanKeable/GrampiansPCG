"""Hill sweep (fix 10): fix 9 plus hill dials; hill-box (E 2900-4000, N 1200-3000) rms/mean against C3, peak, trench east of the hill."""
import sys, itertools
sys.path.insert(0, "gen/out")
import numpy as np, fix7_base as fb
from relief import steps
F9 = dict(cliff_push=((1450, 0), (1650, 150), (1800, 250), (2000, 560)),
          dip_shape_pins=((1800, 1.0), (1400, 1.0), (1000, 2.5), (600, 3.0), (200, 3.5), (-200, 3.0), (-600, 2.8), (-1000, 3.5), (-1800, 3.5)),
          cliff_share_scale=((-1400, 1.0), (-1000, 0.7), (-200, 0.7), (200, 1.0)))
z3 = steps.c3(); B = (slice(50, 140), slice(145, 200))
def m(z):
    d = z[B] - z3[B]
    tr = z[95:105, 185:198].min()
    return f"rms {np.sqrt((d**2).mean()):5.1f} mean {d.mean():5.1f} peak {z[B].max():4.0f} trench {tr:4.0f} >420 {(z[B] > 420).sum() * 0.0004:.2f}"
print("C3     ", m(z3), "  fix9", m(np.load("gen/out/fix9_face_z.npy").astype(float)))
grid = [dict(zip(("hill_shape", "hill_side", "hill_r_m", "hill_h_m"), v)) for v in itertools.product(*[eval(a) for a in sys.argv[1:5]])]
for d in grid:
    print(d, m(fb.make(**F9, **d)))
