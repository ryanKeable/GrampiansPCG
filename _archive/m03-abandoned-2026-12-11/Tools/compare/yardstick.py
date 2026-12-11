"""Save the old engine's heights for the four Seeds, once: the yardstick the rebuild is graded on.

Runs `Tools/relief/` unedited, with its default recipe (forms 1-5 on, form 6 off), in the old
engine's own environment. Run it from `Tools/`:
  .venv/Scripts/python.exe -m compare.yardstick <run-name>
Heights go to `Tools/data/yardstick/<run-name>/seed<N>.npz` (git-ignored); the hashes, commit and
versions go to `Tools/compare/yardstick.json` (tracked). A second run with a new name is compared
byte for byte with the first.
"""

import hashlib
import importlib
import json
import platform
import subprocess
import sys
import time
from dataclasses import asdict, replace
from pathlib import Path

import numpy as np

TOOLS = Path(__file__).resolve().parents[1]
OUT = TOOLS / "data" / "yardstick"
RECORD = TOOLS / "compare" / "yardstick.json"
SEEDS = (42, 101, 202, 303)


def _git(*args: str) -> str:
    return subprocess.run(
        ["git", *args], cwd=TOOLS, capture_output=True, text=True, check=True
    ).stdout.strip()


def main(run: str) -> None:
    gen = importlib.import_module("relief.generator")
    macro = importlib.import_module("relief.macro")
    scipy = importlib.import_module("scipy")
    r0 = macro.GrampiansRecipe()
    folder = OUT / run
    folder.mkdir(parents=True, exist_ok=True)
    hashes = {}
    for s in SEEDS:
        t = time.perf_counter()
        z, _ = gen.hybrid_parts(replace(r0, seed=s))
        z = np.ascontiguousarray(z, dtype=np.float64)
        np.savez(folder / f"seed{s}.npz", z=z)
        hashes[str(s)] = hashlib.sha256(z.tobytes()).hexdigest()
        print(
            f"seed {s}: {z.shape} {z.min():.0f}-{z.max():.0f} m, {time.perf_counter() - t:.0f} s",
            flush=True,
        )
    rec = json.loads(RECORD.read_text()) if RECORD.exists() else {}
    rec.setdefault("runs", {})[run] = hashes
    runs = list(rec["runs"].values())
    rec.update(
        {
            "what": "Tools/relief/ (route C, the old engine), default recipe, Seeds 42/101/202/303",
            "relief_commit": _git("log", "-1", "--format=%H", "--", "relief"),
            "relief_uncommitted_changes": bool(_git("status", "--porcelain", "--", "relief")),
            "python": platform.python_version(),
            "numpy": np.__version__,
            "scipy": scipy.__version__,
            "recipe": {k: v for k, v in asdict(r0).items() if k != "seed"},
            "grid": f"{z.shape[0]} x {z.shape[1]} nodes at {r0.cell_m} m",
            "orientation": "row 0 = south, column 0 = west",
            "all_runs_identical": all(h == runs[0] for h in runs),
        }
    )
    RECORD.write_text(json.dumps(rec, indent=1) + "\n")
    print("all runs identical:", rec["all_runs_identical"])


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "run1")
