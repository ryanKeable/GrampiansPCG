"""Stages 1 and 4 of the M03 generator (fresh-start brief). Landlab grids have row 0 = south; everything returned is north-up.
Stage 1: a layered hardness block, hard beds dipping west so they rise to the east (the cuesta's scarp faces east).
Stage 4: uplift + Landlab D8 routing + FastscapeEroder + LinearDiffuser on 400 x 400 at 10 m, near-flat start (<= 1 m, Seed).
A run ends when relief stops changing (brief, Guards), not at a fixed step count.
    Tools/.venv/Scripts/python.exe -m gen.stages            # Seed 42, default dials, writes gen/out/s14_*.npy + checks
"""
import json
import sys
import time
from dataclasses import asdict, dataclass

import numpy as np
from scipy import ndimage as ndi

from gen import common as cm

N, DX = cm.N10, cm.CELL10


@dataclass
class Dials:
    # stage 1 (geology-spec.md; dip fitted to C3 later, start near 10 deg)
    dip_deg: float = 10.0
    strike_deg: float = 0.0          # 0 = beds strike north-south; + turns the strike clockwise
    hard_m: float = 150.0            # hard bed thickness
    period_m: float = 600.0          # one hard + one soft bed
    ratio: float = 30.0              # soft K over hard K
    # stage 4 (independent review values: K 1e-5 cut a cuesta in 1200 steps where 1.5e-6 left a plateau)
    k_soft: float = 1e-5
    uplift: float = 3e-4             # m per model year
    dt: float = 2000.0
    diffusion: float = 0.01
    max_steps: int = 3000
    settle: float = 0.002            # stop when relief changes less than 0.2 % over 100 steps


def hard_mask(z, x, y, cum, d):
    """Stage 1. True where hard rock is at the surface. The rock frame rises with uplift (cum), so beds move with the block."""
    s = np.radians(d.strike_deg)
    across = x * np.cos(s) - y * np.sin(s)               # distance across strike, + to the east
    p = (z - cum) - across * np.tan(np.radians(d.dip_deg))
    return np.mod(p, d.period_m) < d.hard_m


def run(d=Dials(), seed=42, log=print):
    from landlab import RasterModelGrid
    from landlab.components import FastscapeEroder, FlowAccumulator, LinearDiffuser
    rng = np.random.default_rng(seed)
    g = RasterModelGrid((N, N), xy_spacing=DX)
    z = g.add_zeros("topographic__elevation", at="node")
    z += rng.random(z.size)                              # the only randomness: <= 1 m start roughness from the Seed
    g.set_closed_boundaries_at_grid_edges(False, True, False, True)   # east and west open, north and south closed
    K = g.add_ones("K", at="node") * d.k_soft
    g.at_node["K"] = K
    x, y = g.x_of_node, g.y_of_node
    fa = FlowAccumulator(g, flow_director="D8")
    fe = FastscapeEroder(g, K_sp="K", m_sp=0.5, n_sp=1.0)
    ld = LinearDiffuser(g, linear_diffusivity=d.diffusion)
    t0, cum, last, step = time.time(), 0.0, None, 0
    core = g.core_nodes
    for step in range(1, d.max_steps + 1):
        z[core] += d.uplift * d.dt; cum += d.uplift * d.dt
        K[:] = np.where(hard_mask(z, x, y, cum, d), d.k_soft / d.ratio, d.k_soft)
        fa.run_one_step(); fe.run_one_step(d.dt); ld.run_one_step(d.dt)
        if step % 100 == 0:
            rel = float(np.percentile(z[core], 99) - np.percentile(z[core], 1))
            log(f"step {step}: relief {rel:.0f} m ({time.time() - t0:.0f} s)")
            if last is not None and abs(rel - last) / max(last, 1) < d.settle:
                break
            last = rel
    hard = hard_mask(z, x, y, cum, d)
    flip = lambda a: np.flipud(np.asarray(a).reshape(N, N))
    return flip(z), flip(hard), {"steps": step, "seconds": round(time.time() - t0, 1), "uplift_total_m": cum}


def checks(Z, H):
    """Cuesta check (east face steeper than west, at the ridge and by aspect) and cause check (crest and cliff on hard rock
    more often than the Patch as a whole). North-up 10 m fields."""
    from gen import score as sc
    from relief import forms
    gy, gx = np.gradient(Z, DX)
    sl = np.degrees(np.arctan(np.hypot(gx, gy)))
    inner = np.zeros(Z.shape, bool); inner[20:-20, 20:-20] = True
    east, west = (gx < -0.02) & inner, (gx > 0.02) & inner
    crest = ((Z == ndi.maximum_filter(Z, 15)) | (Z >= ndi.maximum_filter(Z, size=(1, 41)) - 0.5)) & (sl < 60) & inner
    cliff = (sl > 30) & inner
    z20 = cm.to20(Z)
    ridge = sc.east_vs_west(z20, forms.marks(z20)["crest"])
    out = {
        "relief_m": float(np.ptp(Z[inner])),
        "slope_east_facing_deg": float(np.median(sl[east])), "slope_west_facing_deg": float(np.median(sl[west])),
        "ridge_east_over_west_fall": ridge,
        "hard_share_patch": float(H[inner].mean()), "hard_share_crest": float(H[crest].mean()),
        "hard_share_cliff": float(H[cliff].mean()) if cliff.any() else float("nan"), "cliff_share": float(cliff.mean()),
    }
    out["cuesta_pass"] = bool(out["slope_east_facing_deg"] > out["slope_west_facing_deg"] and ridge > 1.0)
    out["cause_pass"] = bool(out["hard_share_crest"] > out["hard_share_patch"] + 0.05 and out["hard_share_cliff"] > out["hard_share_patch"] + 0.05)
    return out


def main(tag="s14_seed42", *overrides):
    """overrides: key=value dial settings, e.g. max_steps=1200."""
    d = Dials(**{k: type(getattr(Dials, k))(v) for k, v in (o.split("=") for o in overrides)})
    Z, H, info = run(d)
    out = cm.GEN / "out"; out.mkdir(exist_ok=True)
    np.save(out / f"{tag}_z.npy", Z.astype(np.float32)); np.save(out / f"{tag}_hard.npy", H)
    rep = {"dials": asdict(d), "seed": 42, **info, "checks": checks(Z, H)}
    try:
        from gen import score as sc
        s = sc.score(Z); rep["score"] = {k: s[k] for k in ("total", "texture", "layout", "form")}; rep["terms"] = s["terms"]
    except FileNotFoundError:
        pass
    (out / f"{tag}.json").write_text(json.dumps(rep, indent=1, default=float))
    print(json.dumps({k: rep[k] for k in ("steps", "seconds", "checks", "score") if k in rep}, indent=1, default=float))


if __name__ == "__main__":
    main(*sys.argv[1:])
