"""Re-measure saved gate fields with the checker's crest rule (no new runs). python -m erosion.remeasure"""
import json
import numpy as np
from .gate import OUT
from .metrics import gate_row, hypothesis_checks
from .model import Params

d = {s: np.load(OUT / f"seed42_steps{s}.npz") for s in (50, 100, 200)}
b = float(d[200]["bearing"])
rows = [gate_row(d[100]["z"], d[200]["z"], b, "100 vs 200"), gate_row(d[50]["z"], d[200]["z"], b, "50 vs 200")]
hyp = hypothesis_checks(Params(), {"z": d[200]["z"], "bearing": b, "u_cum": float(d[200]["u_cum"])})
out = {"rows": rows, "hypothesis_200": hyp}
(OUT / "seed42_gate_checker_crest.json").write_text(json.dumps(out, indent=1))
print(json.dumps(out, indent=1))
