"""C3 at 20 m, read only for comparison and for measuring ridge shape. Bounds from Tools/data/tuning.json."""
import sys
from pathlib import Path

TOOLS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(TOOLS / "landforms"))
sys.path.insert(0, str(TOOLS))
from c3 import load_c3  # noqa: E402,F401  (row 0 = north, as read from the GeoTIFF)
