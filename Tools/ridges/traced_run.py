"""Round 2, one iteration: draw along C3's traced lines, run the match test and the checker, write pictures. No erosion.
Run with Tools/ as the working directory: .venv/Scripts/python.exe -m ridges.traced_run <iteration> '<json of dial changes>'
Dial changes are relative to the traced.TracedParams defaults.
"""
import json
import sys
import time
from dataclasses import asdict, replace

import numpy as np

from .run import GATE, OUT, check
from .traced import TracedParams, c3_lines, crest_mask, crop, draw, draw_profile, load_c3, match, north_up, profile_line
from . import pictures as pic


def main(i, changes):
    p = replace(TracedParams(), **changes)
    folder = OUT / f"traced_{i}"
    folder.mkdir(parents=True, exist_ok=True)
    t = time.time()
    c3 = load_c3()
    if p.profile:
        lines = [profile_line(c3, p)]
        z0 = draw_profile(p, lines[0])
    else:
        lines = c3_lines(p.knot_m, p.foot_knot_m)
        z0 = draw(p, lines)
    z, zn = crop(p, z0), north_up(p, z0)
    mt = match(zn, c3)
    label = f"traced {i}"
    pic.sheet_crests(zn, c3, crest_mask(zn)[0], crest_mask(c3)[0], lines, folder, label)
    pic.sheet_heights(zn, c3, folder, label)
    pic.sheet_compare(z, np.flipud(c3), folder, label)
    summary, ok = check.check_field(np.flipud(z), f"ridges_traced_{i}")
    (check.OUT / f"ridges_traced_{i}.json").replace(folder / "landform_check.json")
    gate = {k: (summary["attributes"][el][k], ok[k]) for k, el in GATE.items()}
    res = {"iteration": i, "changes": changes, "params": asdict(p), "lines": len(lines), "match": mt,
           "checker_not_gating": gate, "checker_passed": sum(v[1] for v in gate.values()), "seconds": round(time.time() - t, 1)}
    (folder / "result.json").write_text(json.dumps(res, indent=1))
    pa, c = mt["patch"], mt["c3"]
    print(f"traced {i}: match {mt['passed']}/5, checker {res['checker_passed']}/12 (not gating), {len(lines)} lines, {res['seconds']} s")
    print(f"  position to C3 / C3 to Patch  {pa['position_to_c3_m']:.0f} / {pa['position_c3_to_patch_m']:.0f} m   {mt['ok']['position']}")
    for k in ("big_wander_m", "small_wander_m", "crest_thirds_m", "crests_per_line"):
        print(f"  {k:16s} Patch {np.round(pa[k], 0).tolist()}  C3 {np.round(c[k], 0).tolist()}  {mt['ok'][k.replace('_m', '') if k != 'crests_per_line' else k]}")
    print("  checker:", {k: (round(v, 2) if v is not None else None, g) for k, (v, g) in gate.items()})


if __name__ == "__main__":
    main(int(sys.argv[1]), json.loads(sys.argv[2]) if len(sys.argv) > 2 else {})
