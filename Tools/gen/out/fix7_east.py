"""Fault 5 sweep: base dials (+presets) plus east rise dials; east box (E 3200-4000, N 1600-3000) and floor box (E 2400-3200, N 1600-3000) against C3, trench.
Usage: fix7_east.py "+F7A +F8H +F9B tor_share=0" "east_up_m=[150,200]" "east_up_shape=[3,2]" ...  (north-up rows: row = (4000 - N) / 20)"""
import ast, sys, itertools
sys.path.insert(0, "gen/out")
import numpy as np, fix7_base as fb, fix7_dials
from relief import steps
z3 = steps.c3()
H = (slice(75, 120), slice(160, 195))   # hill box E 3200-3900, N 1600-2500
E, F = (slice(50, 120), slice(160, 200)), (slice(50, 120), slice(120, 160))
base = {}
for o in sys.argv[1].split():
    base.update(getattr(fix7_dials, o[1:]) if o.startswith("+") else {o.split("=", 1)[0]: ast.literal_eval(o.split("=", 1)[1])})
def m(z):
    e, f = z[E] - z3[E], z[F] - z3[F]
    return (f"east rms {np.sqrt((e**2).mean()):5.1f} mean {e.mean():6.1f} | floor rms {np.sqrt((f**2).mean()):5.1f} mean {f.mean():6.1f} | "
            f"trench {z[95:105, 185:198].min():4.0f} | 3900E@2800N {z[60, 195]:4.0f} | "
            f"hill peak {z[H].max():4.0f} at {np.unravel_index(z[H].argmax(), z[H].shape)[1]*20+3200}E {2500-np.unravel_index(z[H].argmax(), z[H].shape)[0]*20}N "
            f">420 {(z[H] > 420).sum()*0.0004:.2f} rms {np.sqrt(((z[H]-z3[H])**2).mean()):5.1f} | spur 3300E,1500N {z[125, 165]:4.0f}")
print("C3   ", m(z3))
keys = [a.split("=")[0] for a in sys.argv[2:]]
for v in itertools.product(*[ast.literal_eval(a.split("=", 1)[1]) for a in sys.argv[2:]]):
    d = dict(zip(keys, v)); print(d or "base", m(fb.make(**base, **d)))
