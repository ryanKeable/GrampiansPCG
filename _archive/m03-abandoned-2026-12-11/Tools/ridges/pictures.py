"""Pictures for each iteration: 1_ridges, 2_erosion, 3_compare. Same sun (from the north-west, 45 deg up), same grey stretch
(hillshade 0 to 1 mapped black to white) and same metres per pixel for the Patch and C3. JPEGs at most 480 px wide and 60 KB."""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from PIL import Image

from .model import CELL

ZLO, ZHI = 250.0, 950.0   # one height scale for every cross-section


def hillshade(z):
    """z row 0 = south. Same formula as Tools/erosion/plot.py."""
    gn, ge = np.gradient(z, CELL)
    az, alt = np.radians(315), np.radians(45)
    return np.clip((-ge * np.sin(az) * np.cos(alt) - gn * np.cos(az) * np.cos(alt) + np.sin(alt)) / np.sqrt(ge**2 + gn**2 + 1), 0, 1)


def shade(ax, z, title):
    n = z.shape[0]
    ax.imshow(hillshade(z), origin="lower", cmap="gray", vmin=0, vmax=1, extent=[0, (n - 1) * CELL, 0, (n - 1) * CELL])
    ax.axhline((n - 1) * CELL / 2, color="tab:orange", lw=0.6, ls="--")
    ax.set_title(title, fontsize=7, loc="left", pad=2)
    ax.set_xticks([0, 2000, 4000]); ax.set_yticks([0, 2000, 4000])
    ax.tick_params(labelsize=5.5, length=2, pad=1)
    ax.set_xlabel("east (m)", fontsize=5.5, labelpad=1); ax.set_ylabel("north (m)", fontsize=5.5, labelpad=1)


def section(ax, zs, labels, title):
    for z, lab in zip(zs, labels):
        n = z.shape[0]
        ax.plot(np.arange(n) * CELL, z[n // 2], lw=0.8, label=lab)
    ax.set_ylim(ZLO, ZHI)
    ax.set_title(title, fontsize=7, loc="left", pad=2)
    ax.tick_params(labelsize=5.5, length=2, pad=1)
    ax.set_xlabel("east (m), along the dashed line", fontsize=5.5, labelpad=1); ax.set_ylabel("height (m)", fontsize=5.5, labelpad=1)
    ax.legend(fontsize=5.5, frameon=False)


def jpeg480(png, limit=60_000):
    jpg = Path(png).with_suffix(".jpg")
    im = Image.open(png).convert("RGB")
    if im.width > 480:
        im = im.resize((480, round(im.height * 480 / im.width)), Image.LANCZOS)
    for q in range(85, 20, -5):
        im.save(jpg, quality=q, optimize=True)
        if jpg.stat().st_size <= limit:
            return jpg
    raise AssertionError(f"{jpg} over {limit} bytes")


def _save(fig, folder, name):
    png = Path(folder) / f"{name}.png"
    fig.savefig(png, dpi=200)
    plt.close(fig)
    return jpeg480(png)


def sheet_ridges(z0, folder, label):
    fig, ax = plt.subplots(1, 2, figsize=(4.8, 2.5), gridspec_kw=dict(width_ratios=[1, 1.3]))
    fig.subplots_adjust(left=0.08, right=0.98, bottom=0.17, top=0.85, wspace=0.35)
    fig.suptitle(f"1. Drawn ridges before erosion ({label})", fontsize=7.5, x=0.02, ha="left")
    shade(ax[0], z0, "hillshade, sun from NW")
    section(ax[1], [z0], ["drawn"], "E-W cross-section (dashed line)")
    return _save(fig, folder, "1_ridges")


def sheet_erosion(frames, folder, label):
    fig, ax = plt.subplots(2, 2, figsize=(4.8, 5.0))
    fig.subplots_adjust(left=0.1, right=0.97, bottom=0.07, top=0.9, wspace=0.3, hspace=0.35)
    fig.suptitle(f"2. Drainage erosion, 25 / 50 / 75 / 100 % ({label})", fontsize=7.5, x=0.02, ha="left")
    for a, (f, z) in zip(ax.ravel(), sorted(frames.items())):
        shade(a, z, f"{int(f * 100)} %")
    return _save(fig, folder, "2_erosion")


def _dots(ax, mask, color):
    r, c = np.nonzero(mask)
    ax.scatter(c * CELL, (mask.shape[0] - 1 - r) * CELL, s=0.6, c=color, linewidths=0)


def sheet_crests(zp, c3, mp, mc, lines, folder, label):
    """Round 2. zp, c3 and the crest masks are north-up 200 x 200; lines are C3's smoothed lines (traced.smooth_lines)."""
    fig, ax = plt.subplots(1, 2, figsize=(4.8, 2.7))
    fig.subplots_adjust(left=0.09, right=0.98, bottom=0.14, top=0.84, wspace=0.3)
    fig.suptitle(f"1. Crest lines, before erosion ({label}). Red: traced crests; blue: C3's smoothed lines", fontsize=6.5, x=0.02, ha="left")
    for a, z, mk, t in ((ax[0], c3, mc, "C3 (real DEM, 20 m)"), (ax[1], zp, mp, "Patch, Seed 42")):
        shade(a, np.flipud(z), t)
        for L in lines:
            y = np.linspace(L["y0"], L["y1"], 50)
            a.plot(L["x"](y), y, lw=0.5, color="tab:blue")
        _dots(a, mk, "red")
        a.set_xlim(0, 3980); a.set_ylim(0, 3980)
    return _save(fig, folder, "1_crests")


def sheet_heights(zp, c3, folder, label):
    """Round 2: main crest height (highest cell in columns 30 to 110, per row) from north to south."""
    fig, ax = plt.subplots(figsize=(4.8, 2.2))
    fig.subplots_adjust(left=0.11, right=0.98, bottom=0.2, top=0.86)
    y = (np.arange(zp.shape[0]))[::-1] * CELL
    for z, lab in ((zp, "Patch"), (c3, "C3")):
        ax.plot(y, z[:, 30:110].max(1), lw=0.8, label=lab)
    ax.set_title(f"2. Main crest height, north (right) to south (left) ({label})", fontsize=7, loc="left", pad=2)
    ax.set_xlabel("north (m)", fontsize=5.5, labelpad=1); ax.set_ylabel("height (m)", fontsize=5.5, labelpad=1)
    ax.tick_params(labelsize=5.5, length=2, pad=1); ax.legend(fontsize=5.5, frameon=False)
    return _save(fig, folder, "2_heights")


def sheet_compare(z, c3, folder, label):
    fig = plt.figure(figsize=(4.8, 4.4))
    gs = fig.add_gridspec(2, 2, left=0.1, right=0.98, bottom=0.08, top=0.9, hspace=0.45, wspace=0.3, height_ratios=[1.25, 0.8])
    fig.suptitle(f"3. Result vs C3, same scale, sun and grey stretch ({label})", fontsize=7.5, x=0.02, ha="left")
    shade(fig.add_subplot(gs[0, 0]), z, "Patch, Seed 42")
    shade(fig.add_subplot(gs[0, 1]), c3, "C3 (real DEM, 20 m)")
    section(fig.add_subplot(gs[1, :]), [z, c3], ["Patch", "C3"], "E-W cross-sections through the middle")
    return _save(fig, folder, "3_compare")
