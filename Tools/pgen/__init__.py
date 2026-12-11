"""The Patch generator: layers of feature lines (the comparison step, 2026-12-11).

One pure entry: generate(seed, dials) -> heights. Items today: the crest line (crest.py), the
valley line (valley.py), the sweep (sweep.py) and the dip-slope valleys (dips.py). This is the
only place items are put together (COMPOSITION.md).
"""

from typing import Any, NamedTuple

from . import crest, dips, sweep, valley
from .shape import F, Y
from .valley import Dials

__all__ = ["Crest", "Dials", "build", "generate"]


class Crest(NamedTuple):
    z: F  # heights, m, N x N
    xc: F  # the crest's x per row, m
    h: F  # the trend along the crest per row, m
    info: dict[str, Any]  # every drawn value


def build(seed: int, dials: Dials | None = None) -> Crest:
    ln = crest.line(seed)
    vl = valley.line(seed, dials or Dials())

    def ridge(v: F) -> F:
        out: F = ln.trend(v) - ln.B
        return out

    zs, info = sweep.sweep(seed, ln.xc, ridge, vl.xv, vl.low)
    zd, dinfo = dips.term(seed, ln.xc, ln.pk)
    z = zs + crest.peaks(ln) + zd
    return Crest(z, ln.xc, ln.trend(Y), {"seed": seed, **ln.info, **vl.info, **info, **dinfo})


def generate(seed: int, dials: Dials | None = None) -> F:
    """Heights in metres, row 0 at the north edge, 10 m a cell."""
    return build(seed, dials).z
