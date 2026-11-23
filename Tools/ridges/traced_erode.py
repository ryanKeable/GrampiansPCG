"""Erosion test on a traced surface (author, 2026-11-19, after iteration 9): does drainage erosion add enough roughness,
starting at the ridge line and working down? Not the model: the rock map is a first placeholder.
Rock map: a hard band along the cliff top (author's choice); its width and K ratio are placeholders. Other erosion settings
are iteration 10's (round 1). Run with Tools/ as the working directory:
.venv/Scripts/python.exe -m ridges.traced_erode <iteration> '<json of surface dial changes>' '<json of erosion changes>' [tag]
Writes traced_<iteration>_erosion[_<tag>]/.
"""
import json
import sys
import time
from dataclasses import asdict, dataclass, replace

import numpy as np

from .model import Params, crop, erode
from .run import GATE, OUT, check
from .traced import TracedParams, draw_profile, load_c3, match, profile_line
from . import pictures as pic


@dataclass(frozen=True)
class ErosionTest:
    band_west_m: float = 200.0   # PLACEHOLDER: hard band from 200 m west of the cliff top...
    band_east_m: float = 200.0   # PLACEHOLDER: ...to 200 m east of it
    hard_ratio: float = 0.25     # PLACEHOLDER: K in the band = this x K elsewhere
    k: float = 3.5e-6            # iteration 10
    m: float = 0.5
    n: float = 1.0
    years: float = 7e5
    steps: int = 100
    diffusivity: float = 0.0025
    slope_crit: float = 1.0
    start_rough_m: float = 0.0   # PLACEHOLDER: per-cell random roughness (std, m) added before erosion, as Perron et al. 2009
                                 # start from a randomly rough surface; drawn from the Seed after the surface's own draws


def main(i, changes, echanges, tag=""):
    p, e = replace(TracedParams(), **changes), replace(ErosionTest(), **echanges)
    assert p.profile, "the erosion test draws the profile surface"
    folder = OUT / f"traced_{i}_erosion{'_' + tag if tag else ''}"
    folder.mkdir(parents=True, exist_ok=True)
    t = time.time()
    c3 = load_c3()
    z0, off = draw_profile(p, profile_line(c3, p), with_offset=True)
    if e.start_rough_m > 0:
        z0 = z0 + np.random.default_rng([p.seed, 1]).normal(0.0, e.start_rough_m, z0.shape)
    kmap = np.where((off >= -e.band_west_m) & (off <= e.band_east_m), e.k * e.hard_ratio, e.k)
    ep = replace(Params(), cells=p.cells, pad_m=p.pad_m, k=kmap.ravel(), m=e.m, n=e.n, years=e.years, steps=e.steps,
                 diffusivity=e.diffusivity, slope_crit=e.slope_crit)
    frames = erode(ep, z0)
    z = frames[1.0]
    np.save(folder / "z_eroded.npy", z)   # the Patch, 201 x 201, row 0 = south; read by spacing_check.py
    zn = np.flipud(z)[1:, :200]
    mt = match(zn, c3)
    label = f"traced {i}, eroded"
    pic.sheet_erosion(frames, folder, label)
    pic.sheet_compare(z, np.flipud(c3), folder, label)
    summary, ok = check.check_field(np.flipud(z), folder.name)
    (check.OUT / f"{folder.name}.json").replace(folder / "landform_check.json")
    gate = {k: (summary["attributes"][el][k], ok[k]) for k, el in GATE.items()}
    res = {"iteration": i, "surface_changes": changes, "erosion": asdict(e), "hard_share_of_patch": float((crop(p, kmap) < e.k).mean()),
           "match": mt, "checker": gate, "checker_passed": sum(v[1] for v in gate.values()), "seconds": round(time.time() - t, 1)}
    (folder / "result.json").write_text(json.dumps(res, indent=1))
    print(f"traced {i} eroded: match {mt['passed']}/5, checker {res['checker_passed']}/12, hard band {res['hard_share_of_patch']:.0%} of the Patch, {res['seconds']} s")
    print("  match ok:", mt["ok"])
    print("  patch:", {k: (np.round(v, 0).tolist() if not isinstance(v, list) else v) for k, v in mt["patch"].items()})
    print("  checker:", {k: (round(v, 2) if v is not None else None, g) for k, (v, g) in gate.items()})


if __name__ == "__main__":
    main(int(sys.argv[1]), json.loads(sys.argv[2]), json.loads(sys.argv[3]) if len(sys.argv) > 3 else {},
         sys.argv[4] if len(sys.argv) > 4 else "")
