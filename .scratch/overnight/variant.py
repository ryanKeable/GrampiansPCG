"""Run engine with module constants overridden: variant.py seed dx t dt out KEY=VAL ..."""
import sys, json
from pathlib import Path
import numpy as np
import engine as E
seed, dx, t, dt, out = int(sys.argv[1]), float(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4]), Path(sys.argv[5])
over = dict(a.split("=") for a in sys.argv[6:])
for k, v in over.items():
    setattr(E, k, float(v))
out.mkdir(parents=True, exist_ok=True)
z, zf, g, rock, info = E.run(seed, dx, t, dt)
pz = E.crop(zf, g)
if dx != 10.0:
    from scipy.ndimage import zoom
    pz = zoom(pz, dx / 10.0, order=1)[:400, :400]
np.savez_compressed(out / f"seed{seed}.npz", z=pz.astype(np.float32))
info["run"] = {"dx": dx, "t": t, "dt": dt, "over": over}
(out / f"seed{seed}.json").write_text(json.dumps(info, indent=1))
