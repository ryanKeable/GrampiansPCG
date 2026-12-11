"""Steps 4-5: each form on Seeds 42, 101, 202 and 303, drawn and measured beside C3 and C5.

Run: Tools/.venv/Scripts/python.exe Tools/m03n/forms_gen.py [tag]
Writes out/forms_gen[/<tag>]/<form>.png, measures.json (C3, C5 and each Seed, same measures),
and relief_set.png (the whole Patch for every Seed beside C3 and C5, shaded the same way).
The stamp on every picture names the git commit and a hash of the four Seeds' heights.
"""

from __future__ import annotations

import hashlib
import json
import subprocess
import sys

import matplotlib  # type: ignore[import-not-found]

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # type: ignore[import-not-found]
import numpy as np
from common import OUT, ROOT, Arr, load_dem, shaded_relief, window
from gen import generate, patch
from measures import measure_all, numbers
from pictures import FORMS, form_sheet

SEEDS = (42, 101, 202, 303)


def stamp(fields: dict[str, Arr]) -> str:
    rev = subprocess.run(
        ["git", "rev-parse", "--short", "HEAD"], capture_output=True, text=True, cwd=ROOT
    )
    h = hashlib.sha1()
    for s in SEEDS:
        h.update(np.ascontiguousarray(fields[f"Seed {s}"]).tobytes())
    dirty = subprocess.run(
        ["git", "status", "--porcelain", "--", "Tools/m03n/*.py"], capture_output=True, cwd=ROOT
    )
    mark = "+local edits" if dirty.stdout.strip() else ""
    return f"commit {rev.stdout.strip()}{mark}, heights sha1 {h.hexdigest()[:10]}"


def main(tag: str = "") -> None:
    d = OUT / "forms_gen" / tag if tag else OUT / "forms_gen"
    d.mkdir(parents=True, exist_ok=True)
    z = load_dem()
    fields = {n: window(z, n) for n in ("C3", "C5")}
    for s in SEEDS:
        fields[f"Seed {s}"] = patch(generate(s)["creek"])
    st = stamp(fields)
    res = {n: measure_all(f) for n, f in fields.items()}
    nums = {n: numbers(r) for n, r in res.items()}
    nums["stamp"] = st  # type: ignore[assignment]
    (d / "measures.json").write_text(json.dumps(nums, indent=1))
    for form in FORMS:
        form_sheet(fields, res, form, d / f"{form}.png", stamp=st)
    lo = min(float(np.nanmin(f)) for f in fields.values())
    hi = max(float(np.nanmax(f)) for f in fields.values())
    fig, axs = plt.subplots(2, 3, figsize=(15, 10.4))
    for ax, (n, f) in zip(axs.ravel(), fields.items(), strict=True):
        shaded_relief(
            ax, f, vmin=lo, vmax=hi, title=f"{n}: {np.nanmin(f):.0f}-{np.nanmax(f):.0f} m"
        )
    fig.suptitle(f"Relief set: Seeds beside C3 and C5, same colours and light\n{st}", fontsize=10)
    fig.savefig(d / "relief_set.png", dpi=85, bbox_inches="tight")
    plt.close(fig)
    print(st)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "")
