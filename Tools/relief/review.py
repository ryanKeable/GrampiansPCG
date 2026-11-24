"""Step review page data: Seed 42 hillshade per relief step, C3's, and every gate rule (python -m relief.review, from Tools/).
Writes Tools/data/relief_out/review/: step_*.png, c3.png, data.json. index.html there is hand-written and reads data.json."""
import json
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from . import legacy_generator as g
from . import steps as s
from ridges.pictures import hillshade

OUT = g.TOOLS / "data" / "relief_out" / "review"
STEPS = [(1, "ramp"), (2, "bend"), (3, "fall"), (4, "round"), (5, "detail")]   # 5 = zones + detail (steps 5 and 6), no gate yet


def shade(z, name):
    """North-up array to a 400 px hillshade PNG (sun north-west, 45 deg up, same grey stretch for every panel)."""
    hs = hillshade(np.flipud(z))
    fig = plt.figure(figsize=(2, 2), dpi=200)
    fig.add_axes([0, 0, 1, 1]).imshow(hs, origin="lower", cmap="gray", vmin=0, vmax=1, interpolation="bicubic")
    fig.axes[0].axis("off")
    fig.savefig(OUT / name)
    plt.close(fig)


def num(x):
    x = float(x)
    return None if not np.isfinite(x) else round(x, 3)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    r, st = s.fields(42)
    shade(s.c3(), "c3.png")
    out = {"seed": 42, "steps": []}
    for k, key in STEPS:
        shade(s.north_up(r, st[key]), f"step_{k}.png")
        rules = []
        if k <= 4:
            for rule, rows in s.gate(k).items():
                for label, v, lo, hi in rows:
                    ok = v is not None and np.isfinite(v) and lo <= v <= hi
                    rules.append({"rule": rule, "measure": label, "value": num(v), "lo": num(lo), "hi": num(hi), "pass": bool(ok)})
        out["steps"].append({"step": k, "stage": key, "rules": rules})
        print(f"step {k}: {sum(x['pass'] for x in rules)}/{len(rules)} pass", flush=True)
    (OUT / "data.json").write_text(json.dumps(out, indent=1))


if __name__ == "__main__":
    sys.exit(main())
