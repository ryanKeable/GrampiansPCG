import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))  # Tools/, so "import relief" works


def pytest_configure(config):
    config.addinivalue_line("markers", "fast: quick check for iterating (pytest -m fast, about 20 s); the full run has no -m")
