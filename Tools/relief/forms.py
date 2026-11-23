"""Wave 3 form crops: C3 next to Seed 42 (step 5, before erosion), one picture per C3 form, same crop and same markup on both
(python -m relief.forms, from Tools/). Writes Resources/Docs/Visuals/m03-forms/*.jpg and numbers.json; numbers are along the whole form."""
import json
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from scipy import ndimage as ndi

from . import generator as g
from . import schema as sc
from . import steps as s
from .c3_features import flow
from ridges.pictures import hillshade

OUT = g.TOOLS.parent / "Resources" / "Docs" / "Visuals" / "m03-forms"
C, N = s.C, s.N
Y = (N - 1 - np.arange(N)) * C            # m north of the south edge, per row (row 0 = north)


def marks(z):
    """Per-row lines and cell masks the pictures draw. Floor edge = first flat (< 3 deg) cell east of the crest, on a lightly smoothed slope."""
    sl = np.pad(sc.slope_deg(ndi.gaussian_filter(z, 1)), 1, mode="edge")   # Horn slope drops the edge cells
    cr = s.crest(z)
    steep = sl >= sc.STEEP_DEG
    flat = sl < sc.FLAT_FLOOR_DEG
    east = np.arange(N)[None, :] > cr[:, None]
    fe = np.array([cr[i] + (np.argmax(flat[i, cr[i]:]) if flat[i, cr[i]:].any() else N - cr[i]) for i in range(N)])
    fe = ndi.median_filter(fe, 15)                           # one-row jumps to a far flat patch are noise, as in steps.cliff_top
    face = east & (np.arange(N)[None, :] < fe[:, None])
    foot = np.array([np.where(steep[i] & face[i])[0].max() if (steep[i] & face[i]).any() else cr[i] for i in range(N)])
    _, acc, _, _ = flow(z, C)
    return {"crest": cr, "floor_edge": fe, "cliff_foot": foot, "steep": steep & face, "flat": flat,
            "chan": acc >= sc.CHANNEL_M2, "trunk": acc >= sc.TRUNK_M2}


def numbers(z, m):
    """Each form's numbers, read along the whole form (all rows), not as a median of sub-windows."""
    w = s.W                                              # rows 200 to 3200 m north: the crest tracer wanders off at the ends
    cr, yy = m["crest"][w], Y[w]
    h = s.crest_height(z, m["crest"])[w]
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


def crest_profile(z3, m3, z4, m4):
    fig, ax = plt.subplots(figsize=(4.8, 1.8), dpi=100)
    for z, m, lab, col in ((z3, m3, "C3", "k"), (z4, m4, "Seed 42", "tab:red")):
        ax.plot(Y / 1000, s.crest_height(z, m["crest"]), color=col, lw=1, label=lab)
    ax.set_xlabel("km north of the south edge", fontsize=7); ax.set_ylabel("crest height (m)", fontsize=7)
    ax.tick_params(labelsize=6); ax.legend(fontsize=6); fig.tight_layout()
    fig.savefig(OUT / "crest_profile.jpg", pil_kwargs={"quality": 80}); plt.close(fig)


def overview(z3, m3, z4, m4):
    """Whole window, C3 next to Seed 42, each listed form drawn on the spot it refers to. Numbers = form numbers in c3-features.md.
    Red = visibly wrong on Seed 42, green = close, grey = erosion's job, not judged."""
    W_ = np.where(s.W & (Y > 1000))[0]                           # south of 1 km the tracer hooks west as the ridge fades (marked separately)
    jump = np.abs(m4["crest"][W_] - np.roll(m4["crest"], 15)[W_])
    kink = W_[np.argmax(jump)]                                    # Seed 42 row with the biggest crest step over 300 m
    band = (Y > 800) & (Y < 3800)
    gap = band & ~m4["steep"].any(1)                              # rows with no cliff cell on Seed 42's face
    runs, start = [], None
    for i, v in enumerate(np.append(gap, False)):
        if v and start is None: start = i
        if not v and start is not None: runs.append((start, i - 1)); start = None
    g0, g1 = max(runs, key=lambda r: r[1] - r[0]) if runs else (kink, kink)
    red, green, grey = "#ff3030", "#30d050", "#bbbbbb"
    fig, axs = plt.subplots(1, 2, figsize=(9.6, 5.3), dpi=100)
    for ax, z, m, c3 in ((axs[0], z3, m3, True), (axs[1], z4, m4, False)):
        panel(ax, z, m, (0, N * C, 0, N * C), {"crest"}, "C3 (what to look for)" if c3 else "Seed 42, step 5 (what is wrong)")
        col = green if c3 else red
        lab = lambda x, y, t, c, **k: ax.text(x, y, t, color=c, fontsize=8, weight="bold", bbox=dict(fc="black", alpha=0.6, lw=0, pad=1.5), **k)
        box = lambda x0, x1, y0, y1, c: ax.add_patch(plt.Rectangle((x0, y0), x1 - x0, y1 - y0, fill=False, ec=c, lw=1.5, ls="--"))
        # 1 crest: the kink row, and the south end
        ky = Y[kink]; kx = m["crest"][kink] * C
        ax.add_patch(plt.Circle((kx, ky), 250, fill=False, ec=col, lw=2))
        lab(kx + 300, ky - 80, "1 smooth swing" if c3 else "1 crest kinks east", col)
        ax.add_patch(plt.Circle((m["crest"][-12] * C, Y[-12]), 220, fill=False, ec=col, lw=2))
        lab(m["crest"][-12] * C + 250, 80, "1 ridge carries on" if c3 else "1 ridge fades out", col)
        # 3 cliff: the rows where Seed 42 has none
        x = np.median(m["cliff_foot"][g0:g1 + 1]) * C + 120
        ax.plot([x, x], [Y[g1], Y[g0]], color=col, lw=4, solid_capstyle="butt")
        lab(x + 120, Y[(g0 + g1) // 2], "3 cliff continues" if c3 else "3 no cliff here", col)
        # 4 tors, 9 dip valleys, 11 east upland
        box(900, 2300, 2200, 3700, col); lab(1700, 3750, "4 blocky tors" if c3 else "4 no tors", col)
        box(60, 1100, 400, 2000, col); lab(80, 2050, "9 broad hollows" if c3 else "9 narrow grooves", col)
        box(2900, 3960, 60, 2900, col); lab(2950, 2950, "11 upland + hill" if c3 else "11 no upland", col)
        # 10 spur line
        ax.axvline(800, ymin=0.55, ymax=0.95, color=col, lw=1.5, ls=":"); lab(300, 3850, "10 spur line" if c3 else "10 spur not seen", col)
        # 2 face width, north and south: crest to floor edge
        for i in (25, N - 25):
            ax.annotate("", (m["floor_edge"][i] * C, Y[i]), (m["crest"][i] * C, Y[i]), arrowprops=dict(arrowstyle="<->", color=green, lw=1.5))
        lab(m["floor_edge"][25] * C - 600, Y[25] - 260, "2 face width (close)", green)
        lab(1800, 500, "6-8 floor, trunk,\ngullies: erosion,\nnot judged", grey)
    fig.subplots_adjust(0.005, 0.005, 0.995, 0.95, 0.02)
    fig.savefig(OUT / "overview.jpg", pil_kwargs={"quality": 65})   # 65 keeps it under the 60 KB image-read cap
    plt.close(fig)
    return Y[kink], Y[g1], Y[g0]


# Form number, name, the form on C3 in plain words, Seed 42 step 5 against it, verdict. Text from c3-features.md "Forms";
# verdicts as the author agreed on 2026-11-21.
SCHEMA = [
    (1, "Crest line", "One ridge crest that swings gently SSW and falls south (about 100 m per km), with 40 m bumps and saddles at the heads of west valleys.", "kinks east at 1.8 km N; fades out in the south", "wrong"),
    (2, "East face width", "Crest down to flat ground: about 1.7 km wide in the north, 0.65 km in the south (arrows).", "1.6 km north, 0.65 km south", "close"),
    (3, "Cliff band", "Cliff over 30 deg (orange) along nearly the whole crest, strongest in the north, with bays cut back.", "gap at 2.2-2.8 km N; north no stronger than south", "wrong"),
    (4, "Tors", "The north cliff is a cluster of blocky knobs 100-300 m across; the south is one smooth face.", "thin smooth band, no knobs", "wrong"),
    (5, "Apron", "Smooth debris skirt from the cliff foot (dashed) to the floor edge (light blue): wide north, thin south.", "north about 200 m too wide; outer edge too straight", "close"),
    (6, "Flat floor", "Flat ground under 3 deg (blue tint), a fifth of C3, widening south.", "a tilted plain; erosion builds it", "erosion"),
    (7, "Trunk river", "Enters from the north, hugs the apron toe, meanders tightly in the south (dark blue).", "a straight diagonal; erosion builds it", "erosion"),
    (8, "Apron gullies", "Short, straight, parallel gullies down the apron (cyan), bending as they near the trunk.", "none yet; erosion builds them", "erosion"),
    (9, "Dip-slope valleys", "Broad hollows and spurs at right angles to the crest, about 500 m apart, snaking and merging west.", "narrow grooves at an even spacing", "wrong"),
    (10, "Second spur line", "A spur running NNW at about 800 m east (dotted).", "not visible", "wrong"),
    (11, "East upland and hill", "Hills in the south-east cut by NW-SE valleys, and an isolated knob near 3.7 km E, 2.3 km N.", "a smooth plain; its hill falls outside the Patch", "wrong"),
    (12, "Outside the Patch", "Water enters from the north and east (arrows); the west plain drains north.", "built as inflow rules; not judged here", "outside"),
]
VERDICT = {"wrong": ("#ff3030", "#c00000", "wrong on Seed 42"), "close": ("#30d050", "#108030", "close on Seed 42"),
           "erosion": ("#bbbbbb", "#707070", "erosion's job, not judged"), "outside": ("#ffffff", "#707070", "outside C3")}


def schema_map(z3, m3):
    """C3 with each schema form drawn in its sector, number badges coloured by verdict, descriptions in a column beside it."""
    import textwrap
    fig = plt.figure(figsize=(11.6, 6.4), dpi=100)
    ax = fig.add_axes([0.005, 0.01, 0.5, 0.95])
    panel(ax, z3, m3, (0, N * C, 0, N * C), {"crest", "steep", "flat", "trunk", "foot", "edge"}, "C3, 4 x 4 km, north up: the feature schema's 12 forms")
    cr, fe, ft = m3["crest"], m3["floor_edge"], m3["cliff_foot"]
    cols = np.arange(N)[None, :]
    gully = m3["chan"] & ~m3["trunk"] & (cols > ft[:, None]) & (cols < fe[:, None])
    ax.imshow(np.flipud(np.where(gully[..., None], (0.0, 0.9, 0.9, 0.9), 0.0)), origin="lower", extent=[0, N * C, 0, N * C])
    col = {k: VERDICT[v][0] for k, _, _, _, v in SCHEMA}
    row = lambda y: int(np.argmin(np.abs(Y - y)))
    box = lambda k, x0, x1, y0, y1: ax.add_patch(plt.Rectangle((x0, y0), x1 - x0, y1 - y0, fill=False, ec=col[k], lw=1.6, ls="--"))
    badge = lambda k, x, y: ax.text(x, y, str(k), color=col[k], fontsize=9, weight="bold", ha="center", va="center",
                                    bbox=dict(boxstyle="circle,pad=0.25", fc="black", ec=col[k], lw=1.2, alpha=0.8))
    for i in (25, N - 25):                                              # 2: face width, north and south
        ax.annotate("", (fe[i] * C, Y[i]), (cr[i] * C, Y[i]), arrowprops=dict(arrowstyle="<->", color=col[2], lw=1.5))
    box(4, 900, 2300, 2200, 3700); box(9, 60, 1100, 400, 2000); box(11, 2900, 3960, 60, 2900)
    ax.plot([800, 800], [2200, 3800], color=col[10], lw=1.5, ls=":")
    for (x, y, dx, dy) in ((2300, 3990, 0, -260), (3990, 2000, -260, 0)):  # 12: inflow from N and E
        ax.annotate("", (x + dx, y + dy), (x, y), arrowprops=dict(arrowstyle="-|>", color=col[12], lw=2))
    r1, r3, r5, r6, r7 = row(3000), row(2500), row(1500), row(1000), row(500)
    tr = np.where(m3["trunk"][r7])[0]
    for k, x, y in ((1, cr[r1] * C - 180, Y[r1]), (2, (cr[25] + fe[25]) / 2 * C, Y[25] + 130), (3, ft[r3] * C + 140, Y[r3]),
                    (4, 2300, 3700), (5, (ft[r5] + fe[r5]) / 2 * C, Y[r5]), (6, fe[r6] * C + 350, Y[r6]),
                    (7, (tr.mean() if tr.size else fe[r7] + 10) * C, Y[r7] + 150), (8, (ft[r1] + fe[r1]) / 2 * C, Y[r1]),
                    (9, 180, 2070), (10, 800, 3850), (11, 2900, 2900), (12, 2050, 3800)):
        badge(k, x, y)
    tx = fig.add_axes([0.515, 0.01, 0.48, 0.98]); tx.axis("off")
    y = 0.985
    for k, name, form, s42, v in SCHEMA:
        tx.text(0.0, y, f"{k}", fontsize=8, weight="bold", color="white", va="top",
                bbox=dict(boxstyle="circle,pad=0.2", fc=VERDICT[v][1], lw=0))
        tx.text(0.05, y, name, fontsize=8, weight="bold", va="top")
        body = textwrap.fill(form, 96)
        tx.text(0.05, y - 0.024, body, fontsize=6.8, va="top", linespacing=1.15)
        y -= 0.024 + 0.019 * (body.count("\n") + 1)
        tx.text(0.05, y, f"Seed 42 step 5: {s42}  ({VERDICT[v][2]})", fontsize=6.8, va="top", color=VERDICT[v][1], style="italic")
        y -= 0.029
    tx.text(0.0, y - 0.005, "Badge colour: red wrong, green close, grey not judged yet. Lines: red crest; dashed orange cliff foot; "
            "light blue floor edge.\nTints: orange cliff > 30 deg; blue flat < 3 deg; dark blue trunk; cyan apron gullies.", fontsize=6.3, va="top", color="#444444")
    fig.savefig(OUT / "schema_map.jpg", dpi=80, pil_kwargs={"quality": 38})   # keeps it under the 60 KB image-read cap
    plt.close(fig)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    r, st = s.fields(42)
    z3, z4 = s.c3(), s.north_up(r, st["detail"])
    m3, m4 = marks(z3), marks(z4)
    schema_map(z3, m3)
    print("overview: kink at %.0f m N, Seed 42 cliff gap %.0f to %.0f m N" % overview(z3, m3, z4, m4))
    for name, box, show, cap in FORMS:
        w, h = box[1] - box[0], box[3] - box[2]
        fig, axs = plt.subplots(1, 2, figsize=(4.8, 4.8 / 2 * h / w + 0.35), dpi=100)
        panel(axs[0], z3, m3, box, show, "C3"); panel(axs[1], z4, m4, box, show, "Seed 42, step 5")
        fig.suptitle(cap, fontsize=7, y=0.995); fig.subplots_adjust(0.01, 0.01, 0.99, 0.9, 0.04)
        fig.savefig(OUT / f"{name}.jpg", pil_kwargs={"quality": 80}); plt.close(fig)
    crest_profile(z3, m3, z4, m4)
    nums = {"C3": numbers(z3, m3), "Seed 42 step 5": numbers(z4, m4)}
    (OUT / "numbers.json").write_text(json.dumps(nums, indent=1))
    for k in nums["C3"]:
        print(f"{k:50s} C3 {nums['C3'][k]:9.2f}   Seed 42 {nums['Seed 42 step 5'][k]:9.2f}")


if __name__ == "__main__":
    sys.exit(main())
