"""The overnight composition's four Seeds: engine.py at its fixed values, out/<folder>/seed<N>.npz
(key z, 10 m cells, 400 x 400, row 0 north, as Tools/compare/sheet.py reads) and seed<N>.json
(every drawn cause). Usage: run_final.py <folder> [seed ...]"""
import json
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np
from scipy.ndimage import zoom

import engine as E

OUT = Path(__file__).resolve().parent / "out"


def one(args):
    seed, folder = args
    z, zf, g, rock, info = E.run(seed, E.DX, E.T_RUN, E.DT)
    pz = E.crop(zf, g)
    if E.DX != 10.0:
        pz = zoom(pz, E.DX / 10.0, order=1)[:400, :400]
    d = OUT / folder
    d.mkdir(parents=True, exist_ok=True)
    np.savez_compressed(d / f"seed{seed}.npz", z=pz.astype(np.float32))
    info["run"] = {"dx_model_m": E.DX, "t_run_yr": E.T_RUN, "dt_yr": E.DT, "pits_filled_max_m": round(float((zf - z).max()), 2)}
    (d / f"seed{seed}.json").write_text(json.dumps(info, indent=1))
    return seed, float(pz.min()), float(pz.max())


if __name__ == "__main__":
    folder = sys.argv[1]
    seeds = [int(s) for s in sys.argv[2:]] or [42, 101, 202, 303]
    with ProcessPoolExecutor(4) as ex:
        for r in ex.map(one, [(s, folder) for s in seeds]):
            print(r)
