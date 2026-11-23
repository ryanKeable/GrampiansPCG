"""Contact sheets for the erosion card. Run from Tools/: python -m erosion.plot
Sheet 1 (seed42_run): 8 frames. Each frame = cross-section along the squeeze bearing through the Patch centre (rock colours below the
surface line, one height scale in every frame) + a map of rock at the surface shaded by hillshade (frames 1-2: rock at the flat cut, no shading).
Sheet 2 (seed42_gate): the three final fields (50 / 100 / 200 steps) side by side.
"""
from dataclasses import replace
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from PIL import Image
from scipy.ndimage import map_coordinates

from forces.model import Dials
from forces.plot import COL
from .gate import OUT
from .model import CELL, HARD, Params, package_at

ZLO, ZHI = -400.0, 850.0  # one height scale (m above valley floor) for every section in every sheet
NAMES = ["Red Man Bluff (hard)", "Silverband (soft)", "Mount Difficult (hard)"]


def hillshade(z):
    gn, ge = np.gradient(z, CELL)
    nrm = np.sqrt(ge**2 + gn**2 + 1)
    az, alt = np.radians(315), np.radians(45)  # sun from the north-west
    return np.clip((-ge * np.sin(az) * np.cos(alt) - gn * np.cos(az) * np.cos(alt) + np.sin(alt)) / nrm, 0, 1)


def rock_rgb(pkg):
    return np.array(COL)[pkg]


def section(ax, p, bearing, surf_z, u, title):
    """surf_z: height field (row 0 = south) or None for no surface (frames 1-2)."""
    b = np.radians(bearing)
    half = p.cells * CELL / 2
    L = half / max(abs(np.sin(b)), abs(np.cos(b)))
    t = np.linspace(-L, L, 400)
    e, n = half + t * np.sin(b), half + t * np.cos(b)
    zz = np.linspace(ZLO, ZHI, 300)[:, None]
    pkg = package_at(p, bearing, e[None, :], n[None, :], zz, u)
    img = rock_rgb(pkg)
    if surf_z is not None:
        s = map_coordinates(surf_z, [n / CELL, e / CELL], order=1, mode="nearest")
        img[zz > s[None, :]] = 1.0
    ax.imshow(img, origin="lower", extent=[-L, L, ZLO, ZHI], aspect="auto")
    if surf_z is not None:
        ax.plot(t, s, "k-", lw=0.6)
    ax.axhline(0, color="k", ls=":", lw=0.5)
    ax.set_title(title, fontsize=5.5, loc="left", pad=2)
    ax.tick_params(labelsize=4.5, length=2, pad=1)
    ax.set_ylabel("height above valley floor (m)", fontsize=4.2, labelpad=1)
    ax.set_xlabel("distance along squeeze bearing, west to east-ish (m)", fontsize=4.2, labelpad=1)
    return t, e, n


def rockmap(ax, p, bearing, z, u, shade, line):
    nn = p.cells + 1
    e, n = np.meshgrid(np.arange(nn) * CELL, np.arange(nn) * CELL)
    rgb = rock_rgb(package_at(p, bearing, e, n, z, u))
    if shade:
        rgb = rgb * (0.3 + 0.7 * hillshade(z))[..., None]
    ax.imshow(rgb, origin="lower", extent=[0, 4000, 0, 4000], aspect="equal")
    ax.plot(line[0], line[1], "k--", lw=0.5)
    ax.set_xticks([0, 2000, 4000]); ax.set_yticks([0, 2000, 4000])
    ax.tick_params(labelsize=4.5, length=2, pad=1)
    ax.set_xlabel("east (m)", fontsize=4.2, labelpad=1); ax.set_ylabel("north (m)", fontsize=4.2, labelpad=1)
    ax.annotate("N", (3750, 3450), (3750, 2700), arrowprops=dict(arrowstyle="->", lw=0.5, color="w"), fontsize=5, color="w", ha="center")


def jpeg480(png, jpg, limit=60_000):
    im = Image.open(png).convert("RGB")
    im = im.resize((480, round(im.height * 480 / im.width)), Image.LANCZOS)
    for q in range(85, 20, -5):
        im.save(jpg, quality=q, optimize=True)
        if Path(jpg).stat().st_size <= limit:
            return q, Path(jpg).stat().st_size
    return None, Path(jpg).stat().st_size


def check_text(fig):
    """Fail if any text sticks out of the figure, or two long titles / header lines overlap."""
    fig.canvas.draw()
    r = fig.canvas.get_renderer()
    fb = fig.bbox
    boxes = [(t.get_text(), t.get_window_extent(r)) for t in fig.findobj(matplotlib.text.Text) if t.get_visible() and t.get_text().strip()]
    for s, bb in [(s, bb) for s, bb in boxes if len(s) > 12]:  # tick labels outside their axis limits are not drawn
        assert bb.x0 >= fb.x0 and bb.x1 <= fb.x1 and bb.y0 >= fb.y0 and bb.y1 <= fb.y1, f"text outside figure: {s!r}"
    big = [(s, bb) for s, bb in boxes if len(s) > 12]
    for i in range(len(big)):
        for j in range(i + 1, len(big)):
            assert not big[i][1].overlaps(big[j][1]), f"text overlap: {big[i][0]!r} / {big[j][0]!r}"


def legend(fig, y):
    fig.patches.extend([])
    for i, (c, nme) in enumerate(zip(COL, NAMES)):
        x = 0.03 + i * 0.32
        fig.patches.append(plt.Rectangle((x, y), 0.02, 0.006, transform=fig.transFigure, color=c))
        fig.text(x + 0.027, y, nme, fontsize=4.8, va="bottom")


def contact_sheet(p, d200, name):
    b, T = d200["bearing"], p.model_years / 1e6
    flat = replace(p, forces=Dials(dip_deg=0.0, n_thrusts=0))
    frames = [(flat, None, 0.0, "1. flat stack, no squeeze yet", False),
              (p, None, 0.0, "2. 3 thrusts + 25 deg west tilt", False),
              (p, np.full((p.cells + 1,) * 2, p.H), 0.0, f"3. surface cut, H = {p.H:g} m (placeholder)", False)]
    for f in (0.2, 0.4, 0.6, 0.8, 1.0):
        frames.append((p, d200[f"snap_{f}"], float(d200[f"snapu_{f}"]), f"{len(frames) + 1}. erosion {int(f * 100)}%: {f * T:g}/{T:g} Myr, uplift {float(d200[f'snapu_{f}']):.0f} m", True))
    fig = plt.figure(figsize=(4.8, 12.6))
    gs = fig.add_gridspec(4, 2, left=0.09, right=0.98, top=0.925, bottom=0.03, hspace=0.42, wspace=0.42)
    fig.text(0.02, 0.992, f"Erosion stage, Seed 42, squeeze bearing {b:.1f} deg: frames 1-8, left to right then down", fontsize=6, va="top", weight="bold")
    fig.text(0.02, 0.976, f"Dials: H {p.H:g} m, T {T:g} Myr, K hard {p.k_hard:g} / soft {p.k_soft:g} (unverified), m {p.m}, n {p.n:g},", fontsize=4.6, va="top")
    fig.text(0.02, 0.966, f"creep D {p.diffusivity:g} m2/yr, crit slope {p.slope_crit:g} (placeholders), E3 uplift {p.uplift:g} m over last {int(p.uplift_last * 100)}% (placeholder),", fontsize=4.6, va="top")
    fig.text(0.02, 0.956, "20 m cells, 200 x 200, edges at base level. Rock below the line looked up in the stack. Dotted line in 2: the flat cut.", fontsize=4.6, va="top")
    for k, (pp, z, u, title, shade) in enumerate(frames):
        r, c = divmod(k, 2)
        sub = gs[r, c].subgridspec(2, 1, height_ratios=[0.8, 1.35], hspace=0.7)
        axs, axm = fig.add_subplot(sub[0]), fig.add_subplot(sub[1])
        t, e, n = section(axs, pp, b, z, u, title)
        if k == 1:
            axs.axhline(p.H, color="k", ls=":", lw=0.6)
        mz = z if z is not None else np.full((p.cells + 1,) * 2, p.H)
        rockmap(axm, pp, b, mz, u, shade, (e, n))
    legend(fig, 0.012)
    check_text(fig)
    png = OUT / f"{name}.png"
    fig.savefig(png, dpi=200)
    plt.close(fig)
    return png, jpeg480(png, OUT / f"{name}_480.jpg")


def gate_sheet(p, name):
    fig = plt.figure(figsize=(4.8, 3.6))
    gs = fig.add_gridspec(2, 3, left=0.09, right=0.98, top=0.86, bottom=0.12, hspace=0.55, wspace=0.55)
    fig.text(0.02, 0.985, "Gate: same 20 Myr model time at 50, 100, 200 steps (final fields, Seed 42)", fontsize=6, va="top", weight="bold")
    fig.text(0.02, 0.945, "Median |height difference| vs 200 steps: 100 steps 3.7 m (pass, under 10 m), 50 steps 7.6 m. Same height scale as the run sheet.", fontsize=4.4, va="top")
    for k, s in enumerate((50, 100, 200)):
        d = np.load(OUT / f"seed42_steps{s}.npz")
        b = float(d["bearing"])
        axs, axm = fig.add_subplot(gs[0, k]), fig.add_subplot(gs[1, k])
        t, e, n = section(axs, p, b, d["z"], float(d["u_cum"]), f"{s} steps ({p.model_years / s / 1e3:g} kyr each)")
        axs.set_xlabel("distance along bearing (m)", fontsize=4, labelpad=1)
        axs.set_ylabel("height (m)", fontsize=4, labelpad=1)
        rockmap(axm, p, b, d["z"], float(d["u_cum"]), True, (e, n))
    legend(fig, 0.02)
    check_text(fig)
    png = OUT / f"{name}.png"
    fig.savefig(png, dpi=200)
    plt.close(fig)
    return png, jpeg480(png, OUT / f"{name}_480.jpg")


if __name__ == "__main__":
    p = Params(seed=42, steps=200)
    d = np.load(OUT / "seed42_steps200.npz")
    print(contact_sheet(p, d, "seed42_run"))
    print(gate_sheet(p, "seed42_gate"))
