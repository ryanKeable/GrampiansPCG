"""Reference views: C3 and C5 each with their ring of neighbouring cells, and each alone.

Run: Tools/.venv/Scripts/python.exe Tools/m03n/ref_view.py
Writes Tools/m03n/out/ref_ring.png and ref_c3_c5.png.
"""

import matplotlib  # type: ignore[import-not-found]

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # type: ignore[import-not-found]
import numpy as np
from common import OUT, N, load_dem, shaded_relief, window


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    z = load_dem()

    # The strip from C5's ring top to C3's ring bottom, three cells wide.
    r0, r1, c0, c1 = 2800 - N, 4000 + N, 2800 - N, 3200 + N
    strip = z[r0:r1, c0:c1]
    fig, ax = plt.subplots(figsize=(8, 13))
    shaded_relief(
        ax, strip, title="C5 (top box) and C3 (bottom box) with neighbouring cells, 10 m DEM"
    )
    for name, (r, c) in {"C5": (2800, 2800), "C3": (3600, 2800)}.items():
        x0 = (c - c0) * 0.01
        y0 = (r1 - (r + N)) * 0.01
        ax.add_patch(plt.Rectangle((x0, y0), 4, 4, fill=False, ec="red", lw=1.5))
        ax.text(x0 + 0.1, y0 + 3.7, name, color="red", fontsize=12, weight="bold")
    for k in range(1, 3):
        ax.axvline(k * 4, color="k", lw=0.4, ls=":")
    for k in range(1, 5):
        ax.axhline(k * 4, color="k", lw=0.4, ls=":")
    fig.savefig(OUT / "ref_ring.png", dpi=110, bbox_inches="tight")
    plt.close(fig)

    lo = min(np.nanmin(window(z, n)) for n in ("C3", "C5"))
    hi = max(np.nanmax(window(z, n)) for n in ("C3", "C5"))
    fig, axs = plt.subplots(1, 2, figsize=(14, 7))
    for ax, n in zip(axs, ("C3", "C5"), strict=True):
        w = window(z, n)
        shaded_relief(
            ax, w, vmin=lo, vmax=hi, title=f"{n}: {np.nanmin(w):.0f}-{np.nanmax(w):.0f} m"
        )
    fig.savefig(OUT / "ref_c3_c5.png", dpi=110, bbox_inches="tight")
    plt.close(fig)


if __name__ == "__main__":
    main()
