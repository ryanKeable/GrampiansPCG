"""Lint runner: the git pre-commit hook (--staged) and the lint half of the full check (--all).

Reads .lint/lint.toml: one table per language that is on ([python], [docs], [cpp], [csharp]),
each with `paths` (include prefixes) and optional `exclude`. Tools come from the hashed lint
environment this runs in (.lint-venv). Blocking checks fail the commit; size limits only flag.
Lints the working-tree copy of each staged file. Every run appends to .lint/trial-log.csv,
so each check can be kept or dropped at the milestone close (06 r2 Q4).
"""

import csv
import os
import shutil
import subprocess
import sys
import time
import tomllib
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BIN = Path(sys.executable).parent
CACHE = ROOT / ".lint-cache"
EXT = {"python": (".py",), "docs": (".md",), "cpp": (".h", ".hpp", ".cpp", ".inl"), "csharp": (".cs",)}
SIZE_RULES = "C901,PLR0913,PLR0915"


def git_files(staged: bool) -> list[str]:
    if staged:
        cmd = ["git", "diff", "--cached", "--name-only", "--diff-filter=ACMR"]
    else:
        cmd = ["git", "ls-files", "--cached", "--others", "--exclude-standard"]
    out = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True, check=True).stdout
    return [f for f in out.splitlines() if (ROOT / f).is_file()]


def pick(files: list[str], lang: str, cfg: dict) -> list[str]:
    inc, exc = cfg.get("paths", [""]), cfg.get("exclude", [])
    if lang == "csharp":
        exc = [*exc, *[f for f in files if f.endswith((".Build.cs", ".Target.cs"))]]
    return [
        f
        for f in files
        if f.endswith(EXT[lang]) and any(f.startswith(p) for p in inc) and not any(f.startswith(p) for p in exc)
    ]


def tool(name: str) -> str:
    found = shutil.which(name, path=str(BIN))
    if not found:
        sys.exit(f"lint: {name} is not in {BIN}; run lint-install.py on this repo")
    return found


def run(cmd: list[str], files: list[str]) -> tuple[int, str]:
    code, out = 0, []
    for i in range(0, len(files), 100):  # Windows command-line length
        p = subprocess.run(cmd + files[i : i + 100], cwd=ROOT, capture_output=True, text=True)
        code = code or p.returncode
        out.append((p.stdout + p.stderr).strip())
    return code, "\n".join(o for o in out if o)


def checks(lang: str, files: list[str], cfg: dict) -> list[tuple[str, str, list[str]]]:
    """(name, kind, command) where kind is block or flag."""
    ruff = tool("ruff")
    if lang == "python":
        mypy = [tool("mypy"), "--config-file", ".lint/mypy.ini", "--cache-dir", str(CACHE / "mypy")]
        if cfg.get("mypy_python"):
            mypy += ["--python-executable", cfg["mypy_python"]]
        return [
            ("ruff-format", "block", [ruff, "format", "--check"]),
            ("ruff-lint", "block", [ruff, "check", "--no-fix", "--output-format", "concise"]),
            ("size-limits", "flag", [ruff, "check", "--no-fix", "--output-format", "concise", "--select", SIZE_RULES]),
            ("mypy", "block", mypy),
            ("vulture", "block", [tool("vulture"), "--min-confidence", "100"]),
        ]
    if lang == "docs":
        return [("doc-lint", "block", [sys.executable, str(ROOT / ".lint" / "doc_lint.py"), str(ROOT)])]
    if lang == "cpp":
        return [("clang-format", "block", [tool("clang-format"), "--dry-run", "--Werror", "--style=file"])]
    dotnet = shutil.which("dotnet") or sys.exit("lint: dotnet is not on PATH")
    return [("dotnet-format", "block", [dotnet, "format", "whitespace", str(ROOT), "--folder", "--verify-no-changes", "--include"])]


def main() -> int:
    mode = "all" if "--all" in sys.argv else "staged"
    conf = tomllib.loads((ROOT / ".lint" / "lint.toml").read_text(encoding="utf-8"))
    os.environ["RUFF_CACHE_DIR"] = str(CACHE / "ruff")
    files = git_files(mode == "staged")
    results, start = [], time.perf_counter()
    for lang, cfg in conf.items():
        mine = pick(files, lang, cfg)
        if not mine:
            continue
        for name, kind, cmd in checks(lang, mine, cfg):
            code, out = run(cmd, mine)
            status = "pass" if code == 0 else kind
            results.append((name, status, len(mine), out))
    blocked = [r for r in results if r[1] == "block"]
    for name, status, n, out in results:
        print(f"lint {status.upper():5} {name} ({n} files)")
        if status != "pass" and out:
            print("  " + out.replace("\n", "\n  "))
    print(f"lint: {len(blocked)} blocking, {time.perf_counter() - start:.1f} s")
    if blocked:
        print("lint: commit stopped. Fix the lines above, then commit again.")
    log = ROOT / ".lint" / "trial-log.csv"
    with log.open("a", newline="", encoding="utf-8") as fh:
        now = datetime.now().isoformat(timespec="seconds")
        csv.writer(fh).writerows([now, mode, name, n, status] for name, status, n, _ in results)
    return 1 if blocked else 0


if __name__ == "__main__":
    sys.exit(main())
