"""Wait until the open editor has finished its Mesh Terrain builds.

Run from the shell (not inside the editor) after ``load_level`` and before PIE or a height read-back:
``Tools/.venv/Scripts/python Tools/unreal/wait_idle.py``. Exit 0 when idle, 1 at the timeout or with no editor.

Idle means: no build line in the editor log for ``--quiet`` seconds, and the editor used under ``--max-cores``
cores over the last sample. Build lines are the preview/compiled mesh builds, their collision, and PIE's placeholder
sections; Mesh Terrain warnings and errors are not builds. The log alone isn't enough: a build line is written when
the build finishes, so a long build is silent while it runs; the CPU covers that.
"""

from __future__ import annotations

import argparse
import re
import subprocess
import sys
import time
from collections.abc import Callable
from pathlib import Path

LOG = Path(__file__).resolve().parents[2] / "Saved" / "Logs" / "PGenAusLandscape.log"
BUILD_LINE = re.compile(r"LogMegaMeshEditor: (MegaMeshBuild |Display: ConvertMeshToComplexCollision|Display:\s+ADDED Placeholder)")


def has_build_line(text: str) -> bool:
    """True if any line of editor log text records a Mesh Terrain build step."""
    return any(BUILD_LINE.search(line) for line in text.splitlines())


def is_idle(now: float, last_build: float | None, start: float, cores: float, quiet: float, max_cores: float) -> bool:
    """True when no build line came in the last ``quiet`` seconds (counted from ``start`` if none) and CPU is low."""
    since = now - (last_build if last_build is not None else start)
    return since >= quiet and cores < max_cores


def parse_cpu(stdout: str) -> float | None:
    """Total CPU seconds from the PowerShell query's output, or None when the editor isn't running."""
    try:
        return float(stdout.strip())
    except ValueError:
        return None


def editor_cpu_seconds() -> float | None:
    out = subprocess.run(
        ["powershell", "-NoProfile", "-Command", "(Get-Process UnrealEditor -ErrorAction Stop | Measure-Object CPU -Sum).Sum"],
        capture_output=True,
        text=True,
    )
    return parse_cpu(out.stdout)


def watch(
    log: Path,
    cpu: Callable[[], float | None],
    clock: Callable[[], float],
    sleep: Callable[[float], None],
    quiet: float,
    max_cores: float,
    timeout: float,
    sample: float,
) -> bool:
    """Poll ``log`` (from its current end) and ``cpu`` until idle; False at the timeout or if the editor is gone."""
    start = clock()
    offset = log.stat().st_size
    last_build: float | None = None
    cpu_before = cpu()
    if cpu_before is None:
        print("No UnrealEditor process.", file=sys.stderr)
        return False
    while clock() - start < timeout:
        sleep(sample)
        now = clock()
        with log.open("r", encoding="utf-8", errors="replace") as f:
            f.seek(offset)
            new = f.read()
            offset = f.tell()
        if has_build_line(new):
            last_build = now
        cpu_now = cpu()
        if cpu_now is None:
            print("UnrealEditor exited.", file=sys.stderr)
            return False
        cores = (cpu_now - cpu_before) / sample
        cpu_before = cpu_now
        ago = "none" if last_build is None else f"{now - last_build:.0f} s ago"
        print(f"{now - start:6.0f} s  cores {cores:4.1f}  last build line {ago}")
        if is_idle(now, last_build, start, cores, quiet, max_cores):
            print("Idle.")
            return True
    print(f"Not idle after {timeout:.0f} s.", file=sys.stderr)
    return False


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--quiet", type=float, default=20.0, help="seconds with no build line")
    ap.add_argument("--max-cores", type=float, default=1.0, help="editor CPU, in cores, counted as idle")
    ap.add_argument("--timeout", type=float, default=900.0, help="give up after this many seconds")
    ap.add_argument("--sample", type=float, default=5.0, help="seconds between checks")
    args = ap.parse_args()
    idle = watch(LOG, editor_cpu_seconds, time.monotonic, time.sleep, args.quiet, args.max_cores, args.timeout, args.sample)
    return 0 if idle else 1


if __name__ == "__main__":
    sys.exit(main())
