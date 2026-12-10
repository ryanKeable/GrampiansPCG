"""Pick-old test: quilt detail chosen from the pre-W1 macro, laid on the W1 try 4 macro (generator.hybrid_parts' steps otherwise)."""
import sys, importlib.util
from dataclasses import replace
sys.path.insert(0, r"D:\Unreal\Projects\PGenAusLandscape\Tools")
import numpy as np
from scipy import ndimage
from relief import macro as M0, quilt as Q, generator as G, measures, visual_audit as VA
sp = importlib.util.spec_from_file_location("relief.macro_w1", sys.argv[1]); M1 = importlib.util.module_from_spec(sp); M1.__package__ = "relief"; sp.loader.exec_module(M1)
r = M0.GrampiansRecipe(seed=42)
r1 = M1.GrampiansRecipe(**{k: getattr(r, k) for k in r.__dataclass_fields__})
def finish(z10, p10, r):
    f = G.nodes(r) / z10.shape[0]
    z = ndimage.zoom(z10, f, order=3, mode="nearest")
    vf = ndimage.zoom(p10["valley_floor"], f, order=1, mode="nearest")
    return G._breach(G._rills(z, r.cell_m, r.valley_rill_depth_m, vf), r.cell_m)
old, p0 = M0.macro_parts(replace(r, cell_m=Q.CELL_M))
new, _ = M1.macro_parts(replace(r1, cell_m=Q.CELL_M))
q = Q.quilt(old, r.seed, r.strike_bearing_deg)
A = finish(q, p0, r)
B = finish(new + (q - old), p0, r)
print("macro max change east of the 200 m line? (10 m)", float(np.abs(new - old).max()))
def rep(name, z):
    z = VA.to20(z); s = measures.skeleton(z); rows, cols = measures.crest(z); n = z.shape[0]; out = []
    for t, th in enumerate(measures.THIRDS):
        k = (rows >= t*n//3) & (rows < (t+1)*n//3) & (cols >= 15) & (cols < z.shape[1]-15); rr, c = rows[k], cols[k]
        e = np.median(z[rr, c] - z[rr, c+15]); w = [np.median(z[rr, c] - z[rr, c-o]) for o in (5, 10, 15)]
        out.append(f"{th}: crest {s[th]['crest_height_m']:.0f} lowW {s[th]['lowest_west_m']:.0f} east300 {e:.0f} west {'/'.join(f'{x:.0f}' for x in w)}")
    print(f"{name:9} " + " | ".join(out), flush=True)
    return z
a, b = rep("A now", A), rep("B pick-old", B)
np.save(sys.argv[2], b)
d = np.abs(a - b); print("20 m cells changed >2 m:", f"{(d > 2).mean():.1%}", "max", f"{d.max():.0f}")
