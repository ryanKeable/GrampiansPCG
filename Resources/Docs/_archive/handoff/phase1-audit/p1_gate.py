"""Phase 1 audit run of landforms/gate.py on C2-C6, controls, rotated/flipped C3, crest threshold stability. Held-out failures NOT loaded."""
import json, sys, time
from pathlib import Path
import numpy as np
from scipy import ndimage
T = Path(r"D:\Unreal\Projects\PGenAusLandscape\Tools"); sys.path[:0] = [str(T), str(T / "landforms")]
from gen import common as cm
import gate as G, measure as m
OUT = Path(__file__).with_name("p1_gate.json")
t0 = time.time()
w10 = cm.load_windows()
f20 = {n: cm.to20(z) for n, z in w10.items()}
c3_10 = w10["C3"]
ctl = {k: cm.to20(v) for k, v in cm.controls(c3_10).items()}
ctl["flat grid"] = np.full((200, 200), float(np.mean(f20["C3"])))
extra = {"C3 rotated 30": cm.to20(ndimage.rotate(c3_10, 30, reshape=False, order=3, mode="reflect")),
         "C3 flipped E-W": f20["C3"][:, ::-1]}
from dataclasses import replace
from relief import generator as g, macro, grampians_check as gc
seeds = {f"Seed {k}": gc.to200(np.flipud(g.hybrid(replace(macro.GrampiansRecipe(), seed=k))), cm) for k in (42, 101, 202, 303)}
meas = {}
for n, z in {**f20, **ctl, **extra, **seeds}.items():
    meas[n] = G.measure(z); print(n, round(time.time() - t0), flush=True)
real = list(cm.WINDOWS)
loo = {}
for n in real:
    b = {k: G.band_a([meas[o]["A"][k] for o in real if o != n]) for k in G.A_ROWS}
    loo[n] = {k: (G.value(meas[n]["A"][k]), b[k][0] <= G.value(meas[n]["A"][k]) <= b[k][1], b[k]) for k in G.A_ROWS}
bands = G.build({n: meas[n] for n in real})
chk = {n: G.check(meas[n], bands) for n in meas}
stab = {}
for n in ("C3", "C5"):
    stab[n] = {}
    for p in (3, 5, 8):
        G.EDGE = p
        stab[n][p] = [G.value(G.measure(f20[n])["B"][k]) for k in ("main_crest_height_min_m", "main_crest_height_median_m", "main_crest_height_max_m")]
G.EDGE = 5
def clean(o):
    if isinstance(o, dict): return {str(k): clean(v) for k, v in o.items()}
    if isinstance(o, (list, tuple)): return [clean(v) for v in o]
    if isinstance(o, (np.floating, float)): return None if not np.isfinite(o) else round(float(o), 4)
    if isinstance(o, np.bool_): return bool(o)
    return o
OUT.write_text(json.dumps(clean({"meas": meas, "loo": loo, "bands": bands, "check": chk, "stab": stab}), indent=1))
print("LOO Part A (window value pass)")
for k in G.A_ROWS:
    print(f"{k:34s}" + "".join(f"{n}:{loo[n][k][0]:8.3f}{'  ok ' if loo[n][k][1] else ' FAIL'}" for n in real))
print("Part B vs C3 bands; fails per field")
for n in meas:
    fb = [k for k, (v, ok) in chk[n]["B"].items() if not ok]; fa = [k for k, (v, ok) in chk[n]["A"].items() if not ok]
    print(f"{n:16s} A fails {len(fa)} {fa}\n{'':16s} B fails {len(fb)} {fb}")
print("B values"); 
for k in G.B_ROWS:
    print(f"{k:30s} band {bands['B'][k][0]:9.2f} {bands['B'][k][1]:9.2f} | " + " ".join(f"{n[:6]}:{G.value(meas[n]['B'][k]):8.2f}" for n in meas))
print("stab", stab); print("done", round(time.time() - t0))
