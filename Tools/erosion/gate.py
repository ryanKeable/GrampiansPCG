"""Gate (req 2): same model time at 50, 100, 200 steps; saves results to Tools/data/erosion_out/. Run from Tools/: python -m erosion.gate"""
import json, sys, time
from pathlib import Path

import numpy as np

from .metrics import gate_row, hypothesis_checks
from .model import Params, run

OUT = Path(__file__).resolve().parents[1] / "data" / "erosion_out"
FRACS = (0.2, 0.4, 0.6, 0.8, 1.0)


def main(seed=42):
    OUT.mkdir(parents=True, exist_ok=True)
    res, times = {}, {}
    for steps in (50, 100, 200):
        t = time.time()
        res[steps] = run(Params(seed=seed, steps=steps), snapshot_fractions=FRACS)
        times[steps] = time.time() - t
        print(f"steps {steps}: {times[steps]:.1f} s", flush=True)
        r = res[steps]
        np.savez(OUT / f"seed{seed}_steps{steps}.npz", z=r["z"], bearing=r["bearing"], u_cum=r["u_cum"],
                 **{f"snap_{f}": s[0] for f, s in r["snapshots"].items()}, **{f"snapu_{f}": s[1] for f, s in r["snapshots"].items()})
    b = res[200]["bearing"]
    rows = [gate_row(res[100]["z"], res[200]["z"], b, "100 vs 200"), gate_row(res[50]["z"], res[200]["z"], b, "50 vs 200")]
    out = {"seed": seed, "bearing": b, "wall_s": times, "rows": rows, "hypothesis_200": hypothesis_checks(Params(seed=seed), res[200]),
           "z_range_200": [float(res[200]["z"].min()), float(res[200]["z"].max())]}
    (OUT / f"seed{seed}_gate.json").write_text(json.dumps(out, indent=1))
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
