"""Form pictures: each form drawn on its field, any number of fields side by side.

Used for the reference (C3, C5) and for generated Patches beside them, drawn the same way.
"""

from __future__ import annotations

from pathlib import Path
from typing import Any

import matplotlib  # type: ignore[import-not-found]

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # type: ignore[import-not-found]
import numpy as np
from common import CELL_M, Arr, hillshade
from measures import OFF

FORMS = ["cuesta", "cliffs", "dip_valleys", "drainage", "floor_east", "west"]
TITLES = {
    "cuesta": "Cuesta: crest (red), scarp foot (orange), dip-slope foot (yellow)",
    "cliffs": "Cliffs: ground steeper than 45 deg (red)",
    "dip_valleys": "Dip-slope valleys: crossings found 400-1200 m west of the crest (cyan)",
    "drainage": "Creek (blue, thick) and channels draining over 0.05 km2 (blue)",
    "floor_east": "Strike-valley floor (green) and eastern hills (purple)",
    "west": "Western lowland (yellow)",
}


def _base(ax: Any, z: Arr, title: str) -> float:
    h, w = z.shape
    ext = (0, w * CELL_M / 1000, h * CELL_M / 1000, 0)
    ax.imshow(hillshade(z), cmap="gray", extent=ext, vmin=0, vmax=1)
    ax.set_title(title, fontsize=9)
    ax.set_xlim(0, ext[1])
    ax.set_ylim(ext[2], 0)
    ax.set_xticks([0, 1, 2, 3, 4])
    ax.set_yticks([0, 1, 2, 3, 4])
    ax.set_yticklabels(["4", "3", "2", "1", "0"])
    return 0.01  # km per cell


def _overlay(ax: Any, form: str, res: dict[str, Any]) -> None:
    k = CELL_M / 1000
    cu = res["cuesta"]
    rows = np.arange(cu["crest_col"].size) * k
    if form == "cuesta":
        ax.plot(cu["crest_col"] * k, rows, "r-", lw=1)
        ax.plot(cu["scarp_foot_col"] * k, rows, "-", color="orange", lw=0.8)
        ax.plot(cu["dip_foot_col"] * k, rows, "y-", lw=0.8)
    elif form == "cliffs":
        ax.imshow(
            np.ma.masked_where(~res["cliffs"]["mask"], np.ones_like(res["cliffs"]["mask"], float)),
            cmap="autumn",
            extent=ax.get_images()[0].get_extent(),
            alpha=0.9,
        )
    elif form == "dip_valleys":
        p = res["dip_valleys"]["points"]
        if p.size:
            ax.plot(p[:, 1] * k, p[:, 0] * k, "c.", ms=3)
        ax.plot(cu["crest_col"] * k, rows, "r-", lw=0.6)
    elif form == "drainage":
        ch = res["drainage"]["channels"]
        ax.imshow(
            np.ma.masked_where(~ch, np.ones_like(ch, float)),
            cmap="winter",
            extent=ax.get_images()[0].get_extent(),
            alpha=0.7,
        )
        pr, pc = res["drainage"]["trunk"]
        ax.plot(pc * k, pr * k, "b-", lw=2)
    elif form == "floor_east":
        ext = ax.get_images()[0].get_extent()
        for m, cm in (
            (res["floor_east"]["floor"], "Greens"),
            (res["floor_east"]["hills"], "Purples"),
        ):
            ax.imshow(
                np.ma.masked_where(~m, np.ones_like(m, float)),
                cmap=cm,
                vmin=0,
                vmax=1.2,
                extent=ext,
                alpha=0.5,
            )
    elif form == "west":
        m = res["west"]["mask"]
        ax.imshow(
            np.ma.masked_where(~m, np.ones_like(m, float)),
            cmap="Wistia",
            vmin=0,
            vmax=1.2,
            extent=ax.get_images()[0].get_extent(),
            alpha=0.5,
        )


def form_sheet(
    fields: dict[str, Arr], results: dict[str, Any], form: str, path: Path, stamp: str = ""
) -> None:
    """One picture: each field with the form drawn on it; for the cuesta also the cross-section."""
    n = len(fields)
    extra = form == "cuesta"
    fig, axs = plt.subplots(
        2 if extra else 1, n, figsize=(4.2 * n, 8.6 if extra else 4.6), squeeze=False
    )
    for i, name in enumerate(fields):
        _base(axs[0, i], fields[name], name)
        _overlay(axs[0, i], form, results[name])
        if extra:
            ax = axs[1, i]
            prof = results[name]["cuesta"]["profile"]
            q = np.nanpercentile(prof, [25, 50, 75], axis=0)
            ax.fill_between(OFF / 1000, q[0], q[2], color="0.8")
            ax.plot(OFF / 1000, q[1], "k-")
            ax.set_ylim(-600, 20)
            ax.set_xlabel("km from crest (west -, east +)")
            ax.set_title("cross-section: median and middle half", fontsize=8)
            ax.grid(alpha=0.3)
    fig.suptitle(TITLES[form] + (f"\n{stamp}" if stamp else ""), fontsize=10)
    fig.savefig(path, dpi=90, bbox_inches="tight")
    plt.close(fig)
