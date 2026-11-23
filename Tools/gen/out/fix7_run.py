"""Round 2 run: fix 6 plus dials (Python literals), saved as gen/out/<tag>_z.npy, then the whole-range gate. Usage: fix7_run.py <tag> key=val ..."""
import ast, sys
sys.path.insert(0, "gen/out")
import numpy as np
import fix5_gate as fg, fix7_base as fb
tag = sys.argv[1]
import fix7_dials
d = {}
for o in sys.argv[2:]:
    d.update(getattr(fix7_dials, o[1:]) if o.startswith("+") else {o.split("=", 1)[0]: ast.literal_eval(o.split("=", 1)[1])})
np.save(f"gen/out/{tag}_z.npy", fb.make(**d).astype(np.float32))
r = fg.gate(tag)
b = __import__("json").load(open("gen/out/fix6_hill_gate.json"))
print(tag, d)
print("  wander C3 ", list(r["wander_c3"].values()), "\n  wander fix6", list(b["wander"].values()), "\n  wander out ", list(r["wander"].values()))
print("  crest rms", r["crest_rms"], "every row", r["crest_rms_every_row"], "(fix6 11/28);  smoothed gap", r["smoothed_mean_abs_diff_m"], "(fix6 22.8)")
for a in r["diff_areas_40m"]:
    print("   ", a)
