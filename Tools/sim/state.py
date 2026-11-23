"""What setup hands to the loop. Orchestrator-owned: tasks read, never edit."""
from dataclasses import dataclass
from typing import Any

import numpy as np


@dataclass
class State:
    grid: Any                  # Landlab RasterModelGrid (n, n); x = east, y = north, row 0 = south.
                               # Has node field "topographic__elevation" (the live heights).
    lith: Any                  # Landlab LithoLayers on that grid; lith["K_sp"] = K of the rock at each node's surface
    granite: np.ndarray        # bool (n*n,), True where the granite body is
    uplift_shape: np.ndarray   # float (n*n,), multiplier on uplift per node; 1 = even
    ring: int                  # ring width in cells (n = 400 + 2 * ring)
