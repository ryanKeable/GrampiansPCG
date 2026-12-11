"""The Patch generator: layers of feature lines (the comparison step, 2026-12-11).

One pure entry: generate(seed, dials) -> heights. Today the only layer is the crest.
"""

from typing import Any

import numpy as np
from numpy.typing import NDArray

from .crest import Dials, build

__all__ = ["Dials", "build", "generate"]


def generate(seed: int, dials: Dials | None = None) -> NDArray[np.floating[Any]]:
    """Heights in metres, row 0 at the north edge, 10 m a cell."""
    return build(seed, dials or Dials()).z
