"""Plain shape helpers and the Patch grid, shared by every item (COMPOSITION.md: items share only
streams.py and these helpers).

Patch frame: x east, y north, metres from the SW corner; array row 0 is the north edge.
"""

from collections.abc import Callable
from typing import Any

import numpy as np
from numpy.typing import NDArray

F = NDArray[np.floating[Any]]
N, CELL, SIZE = 400, 10.0, 4000.0
Y = SIZE - (np.arange(N) + 0.5) * CELL  # row y, m (row 0 = north edge)
X = (np.arange(N) + 0.5) * CELL  # column x, m


def softplus(v: F, w: float) -> F:
    """max(v, 0) with the corner rounded over about w metres."""
    out: F = w * np.logaddexp(0, v / w)
    return out


def slow(f: Callable[[F], F], sigma: float = 500.0) -> F:
    """f(y) smoothed along y with a Gaussian (sigma in metres), at the Patch rows. f is evaluated
    past both edges first, so the edges are not bent by padding."""
    pad = int(np.ceil(3 * sigma / CELL))
    ye = SIZE - (np.arange(-pad, N + pad) + 0.5) * CELL
    g = np.exp(-0.5 * (np.arange(-pad, pad + 1) * CELL / sigma) ** 2)
    return np.convolve(f(ye), g / g.sum(), mode="valid")
