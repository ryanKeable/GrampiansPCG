"""Shared constants. Orchestrator-owned: tasks read, never edit."""
CELL = 20.0            # m; 10 m made nonlinear creep 8-15 min per run (m03-creep-cost.md). Real DEM is averaged to 20 m to match
PATCH = 4000.0         # m, the 4x4 km Patch
EXPONENTS = {"m": 0.5, "n": 1.0}   # pinned, terrain-rules L2
