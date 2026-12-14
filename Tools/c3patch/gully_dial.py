"""Gully-depth dial on face 1 of the 1 km walk test (the kept example).

Folds (the ground minus its ~80 m smoothed shape) are scaled up off the valley floor, then closed
pits are filled so every gully drains. Writes the walk mesh as an OBJ and a before/after picture.
Known fault, logged on the card: a flat-bottomed gully gets two channels with a ridge between.

Run from Tools/c3patch: `../.venv/Scripts/python.exe gully_dial.py <out.obj>`.
"""

from __future__ import annotations

import heapq
import sys
from pathlib import Path

import numpy as np
from dem import Arr, load_dem, shaded_relief
from scipy.ndimage import gaussian_filter  # type: ignore[import-untyped]

DEPTH = 2.5
SMOOTH_M = 80
R0, C0, N, PAD = 2875, 2745, 100, 30
OUT = Path(__file__).parent / "out" / "km1"


def fill_pits(a: Arr, step: float = 0.01) -> Arr:
    """Raise closed pits to their spill level plus 1 cm per cell, so every cell drains out."""
    rows, cols = a.shape
    f = a.copy()
    seen = np.zeros(a.shape, bool)
    pq: list[tuple[float, int, int]] = []
    for r in range(rows):
        for k in range(cols):
            if r in (0, rows - 1) or k in (0, cols - 1):
                seen[r, k] = True
                heapq.heappush(pq, (float(a[r, k]), r, k))
    while pq:
        v, r, k = heapq.heappop(pq)
        for rr, kk in ((r + 1, k), (r - 1, k), (r, k + 1), (r, k - 1)):
            if 0 <= rr < rows and 0 <= kk < cols and not seen[rr, kk]:
                seen[rr, kk] = True
                f[rr, kk] = max(a[rr, kk], v + step)
                heapq.heappush(pq, (float(f[rr, kk]), rr, kk))
    return f


def dial(z: Arr) -> tuple[Arr, Arr]:
    """The dialled ground and its smoothed shape, for a padded window of DEM heights."""
    base: Arr = gaussian_filter(z, SMOOTH_M / 10)
    gy, gx = np.gradient(base, 10.0)
    slope = np.degrees(np.arctan(np.hypot(gx, gy)))
    on = np.clip((slope - 3) / 5, 0, 1)  # off under 3 deg (the floor), full past 8 deg
    return fill_pits(base + (z - base) * (1 + (DEPTH - 1) * on)), base


def write_obj(path: str, h: Arr) -> None:
    c = (N - 1) / 2
    with open(path, "w") as f:
        for r in range(N):
            for k in range(N):
                f.write(f"v {(c - r) * 1000:.1f} {(c - k) * 1000:.1f} {h[r, k] * 100:.1f}\n")
        for r in range(N - 1):
            for k in range(N - 1):
                a = r * N + k + 1
                f.write(f"f {a} {a + N} {a + 1}\nf {a + 1} {a + N} {a + N + 1}\n")


def picture(z: Arr, new: Arr) -> None:
    import matplotlib  # type: ignore[import-not-found]

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt  # type: ignore[import-not-found]

    fig, ax = plt.subplots(1, 3, figsize=(18, 6.5))
    top = float(max(z.max(), new.max()))
    for a, w, t in (
        (ax[0], z, "Face 1 as the DEM has it"),
        (ax[1], new, f"Folds x{DEPTH} off the floor"),
    ):
        shaded_relief(a, w, vmin=float(z.min()), vmax=top, title=t)
        levels = np.arange(np.ceil(w.min() / 10) * 10, w.max(), 10)
        a.contour(w, levels, colors="k", linewidths=0.3, alpha=0.5, extent=(0, 1, 1, 0))
        a.axvline(0.6, color="red", lw=1)
    x = np.arange(N) * 10
    ax[2].plot(x, z[::-1, 60], "k", label="DEM")
    ax[2].plot(x, new[::-1, 60], "r", label="with dial")
    ax[2].set_title("Cross-section south to north along the red line, across the spurs")
    ax[2].set_xlabel("m north")
    ax[2].set_ylabel("m")
    ax[2].legend()
    fig.savefig(OUT / "gully_dial.png", dpi=80, bbox_inches="tight")


def main() -> None:
    padded = load_dem()[R0 - PAD : R0 + N + PAD, C0 - PAD : C0 + N + PAD].astype(np.float64)
    new, base = (a[PAD:-PAD, PAD:-PAD] for a in dial(padded))
    z = padded[PAD:-PAD, PAD:-PAD]
    print(
        f"before {z.min():.0f}-{z.max():.0f} m, after {new.min():.0f}-{new.max():.0f} m; "
        f"fold depth {np.abs(z - base).mean():.1f} -> {np.abs(new - base).mean():.1f} m"
    )
    write_obj(sys.argv[1], new - z.min())
    picture(z, new)


if __name__ == "__main__":
    main()
