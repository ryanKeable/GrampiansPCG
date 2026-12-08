"""12-form census of current_2026-11-30, Seeds 42/101/202 (copied from m03-forms-a2/forms_a2.py) (session scratch; adapted from relief/forms.py as of fa808c8~1). Run with Tools/ on sys.path."""
import json, sys
from pathlib import Path
sys.path.insert(0, r"D:/Unreal/Projects/PGenAusLandscape/Tools")
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from scipy import ndimage as ndi
from relief import schema as sc, visual_audit as va
from relief.tracers import C, N, Y, W, marks, crest_height
from ridges.pictures import hillshade
OUT = Path(r"D:/Unreal/Projects/PGenAusLandscape/Resources/Docs/Visuals/m03-census-3seed")

def numbers(z, m):
    """Each form's numbers, read along the whole form (all rows), not as a median of sub-windows."""
    w = W                                              # rows 200 to 3200 m north: the crest tracer wanders off at the ends
    cr, yy = m["crest"][w], Y[w]
    h = crest_height(z, m["crest"])[w]
    fit = np.polyfit(yy, h, 1)
    third = np.array_split(np.arange(N), 3)              # north, middle, south (row 0 = north)
    face_w = (m["floor_edge"] - m["crest"]) * C
    apron_w = (m["floor_edge"] - m["cliff_foot"]) * C
    half = N // 2
    dr = sc.drainage_rows(z)
    east = z[:, 2 * N // 3:]
    return {
        "crest_swing_m (x at 3200 N minus x at 200 N)": float((cr[:15].mean() - cr[-15:].mean()) * C),
        "crest_fall_m_per_km": float(fit[0] * 1000),
        "crest_wobble_std_m (height minus straight fall)": float(np.std(h - np.polyval(fit, yy))),
        "face_width_north_m": float(face_w[third[0]].mean()), "face_width_south_m": float(face_w[third[2]].mean()),
        "cliff_cells_north_over_south": float(m["steep"][:half].sum() / max(m["steep"][half:].sum(), 1)),
        "apron_width_north_m": float(apron_w[third[0]].mean()), "apron_width_south_m": float(apron_w[third[2]].mean()),
        "floor_share": float(m["flat"].mean()),
        "floor_width_north_m": float(m["flat"][third[0]].sum(1).mean() * C), "floor_width_south_m": float(m["flat"][third[2]].sum(1).mean() * C),
        "trunk_angle_to_strike_deg": dr["trunk_angle_deg"], "tributary_bend_deg": dr["tributary_bend_deg"],
        "trunk_cells": int(m["trunk"].sum()),
        "east_third_relief_p90_p10_m": float(np.percentile(east, 90) - np.percentile(east, 10)),
    }


def panel(ax, z, m, box, show, title):
    x0, x1, y0, y1 = box
    ax.imshow(hillshade(np.flipud(z)), origin="lower", cmap="gray", vmin=0, vmax=1, extent=[0, N * C, 0, N * C], interpolation="bicubic")
    tint = lambda mask, rgba: ax.imshow(np.flipud(np.where(mask[..., None], rgba, 0.0)), origin="lower", extent=[0, N * C, 0, N * C])
    if "flat" in show: tint(m["flat"], (0.2, 0.5, 1.0, 0.45))
    if "steep" in show: tint(m["steep"], (1.0, 0.3, 0.1, 0.55))
    if "chan" in show: tint(m["chan"] & ~m["trunk"], (0.0, 0.9, 0.9, 0.9))
    if "trunk" in show: tint(ndi.binary_dilation(m["trunk"]), (0.0, 0.2, 1.0, 1.0))
    if "crest" in show: ax.plot(m["crest"] * C, Y, color="red", lw=1)
    if "edge" in show: ax.plot(m["floor_edge"] * C, Y, color="deepskyblue", lw=1)
    if "foot" in show: ax.plot(m["cliff_foot"] * C, Y, color="orange", lw=0.8, ls="--")
    if "spur" in show: ax.axvline(800, color="yellow", lw=0.8, ls=":")
    ax.set_xlim(x0, x1); ax.set_ylim(y0, y1)
    ax.set_xticks([]); ax.set_yticks([])
    ax.set_title(title, fontsize=7, pad=2)


# name, crop (x0, x1, y0, y1 in m from C3's SW corner), markup, caption
FORMS = [
    ("crest", (400, 2600, 0, 4000), {"crest"}, "Crest line (red)"),
    ("face", (800, 3200, 0, 4000), {"crest", "steep", "edge"}, "East face: crest (red) to floor edge (blue), cliff > 30 deg (orange)"),
    ("tors", (900, 2300, 2200, 3700), {"steep"}, "North cliff close-up: tors, cliff > 30 deg"),
    ("apron", (800, 3400, 0, 4000), {"foot", "edge"}, "Apron: cliff foot (dashed) to floor edge (blue)"),
    ("floor", (1200, 4000, 0, 4000), {"flat", "trunk"}, "Floor: flat < 3 deg (blue tint), trunk river"),
    ("gullies", (1400, 3400, 1200, 4000), {"chan", "trunk", "edge"}, "Apron gullies (cyan), trunk, floor edge"),
    ("meanders", (1500, 3000, 0, 1600), {"trunk", "flat"}, "South trunk close-up: meanders"),
    ("dip", (0, 1800, 0, 4000), {"chan", "crest", "spur"}, "Dip slope: valleys (cyan), crest, 800 E spur line (dotted)"),
    ("upland", (2800, 4000, 0, 3000), {"chan"}, "East upland and remnant hill"),
]


SEEDS = (42, 101, 202)
RUN = r"D:/Unreal/Projects/PGenAusLandscape/Tools/data/relief_out/current_2026-11-30"


def crest_profile(zs, ms, labs):
    fig, ax = plt.subplots(figsize=(6.4, 2.0), dpi=100)
    for z, m, lab, col in zip(zs, ms, labs, ("k", "tab:red", "tab:green", "tab:blue")):
        ax.plot(Y / 1000, crest_height(z, m["crest"]), color=col, lw=1, label=lab)
    ax.set_xlabel("km north of the south edge", fontsize=7); ax.set_ylabel("crest height (m)", fontsize=7)
    ax.tick_params(labelsize=6); ax.legend(fontsize=6, ncol=4); fig.tight_layout()
    fig.savefig(OUT / "crest_profile.jpg", pil_kwargs={"quality": 80}); plt.close(fig)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    zs = [va.windows20(("C3",))["C3"]] + [va.to20(va.load_seed(RUN, s)) for s in SEEDS]
    labs = ["C3"] + [f"Seed {s}" for s in SEEDS]
    ms = [marks(z) for z in zs]
    FORMS.append(("whole", (0, 4000, 0, 4000), {"crest", "steep", "flat", "trunk", "edge", "foot"}, "Whole window: crest, cliff, flat, trunk, floor edge, cliff foot"))
    for name, box, show, cap in FORMS:
        w, h = box[1] - box[0], box[3] - box[2]
        fig, axs = plt.subplots(1, 4, figsize=(14, 14 / 4 * h / w + 0.35), dpi=100)
        for a, z, m, lab in zip(axs, zs, ms, labs):
            panel(a, z, m, box, show, lab)
        fig.suptitle(cap, fontsize=9, y=0.995); fig.subplots_adjust(0.01, 0.01, 0.99, 0.92, 0.04)
        fig.savefig(OUT / f"{name}.jpg", pil_kwargs={"quality": 80}); plt.close(fig)
    crest_profile(zs, ms, labs)
    nums = {lab: numbers(z, m) for lab, z, m in zip(labs, zs, ms)}
    (OUT / "numbers.json").write_text(json.dumps(nums, indent=1))
    print(f"{'':50s}" + "".join(f"{l:>10s}" for l in labs))
    for k in nums["C3"]:
        print(f"{k[:50]:50s}" + "".join(f"{nums[l][k]:10.1f}" for l in labs))

main()
