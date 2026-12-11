"""The valley line item: the creek's line across the Patch and its long profile (layer 2, go-ahead
.claude/go-ahead/2026-12-11-valley-line.md; COMPOSITION.md).

Reads only the Seed (its stream valley.line) and its dials, never the crest: the sweep joins the
two. Ranges from the 16 km strip's valley low line (.scratch/clean-harness/assets/04-dem/
steps4_lines.npz, 4 km windows): C3's runs 24 deg east of north against its crest's 5 deg; the
neighbour windows run parallel to their crests, so the pull-away is fitted to C3 ("fit:").
"""

from collections.abc import Callable
from dataclasses import dataclass
from typing import Any, NamedTuple

import numpy as np

from .shape import SIZE, F, Y
from .streams import stream


@dataclass(frozen=True)
class Dials:
    """Author-set, not random: the valley line's long profile."""

    base_south: float = 372.0  # objective: the valley low line, m, at the south edge
    base_north: float = 318.0  # and at the north edge


class Valley(NamedTuple):
    xv: F  # the creek's x per row, m
    low: Callable[[F], F]  # the creek's height at any y, m
    info: dict[str, Any]  # every drawn value


def line(seed: int, dials: Dials) -> Valley:
    r = stream(seed, "valley.line")
    x0 = r.uniform(1700, 2000)  # fit: C3 1880 m at the south edge
    bearing = np.radians(r.uniform(15, 25))  # fit: C3 24 deg (17.5 deg end to end)
    bend = np.zeros_like(Y)
    for _ in range(2):
        lam, ph = r.uniform(2500, 6000), r.uniform(0, 2 * np.pi)  # long: no seismograph
        bend += np.sin(2 * np.pi * Y / lam + ph)
    bend *= r.uniform(75, 140) / max(bend.std(), 1e-6)  # strip windows 75-139 m about a line
    fall = dials.base_south - dials.base_north

    def low(v: F) -> F:
        out: F = dials.base_south - fall * np.asarray(v, float) / SIZE
        return out

    xv = x0 + np.tan(bearing) * Y + bend
    return Valley(xv, low, {"valley_x0": x0, "valley_bearing_deg": np.degrees(bearing)})
