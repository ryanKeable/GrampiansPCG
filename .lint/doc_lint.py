"""Doc lint (06 S22): every Markdown link and picture path resolves to a file in git, inside the repo.

Usage: python doc_lint.py <repo_root> <file.md>...   Exit 1 if any path is broken.
A target must be tracked or staged (git index), so a link that works only on this disk fails.
Covers inline links, linked images ([![i](a.png)](b.md)), <path with spaces>, reference definitions
([x]: path) and <img src>.
Skips web links, mail links, pure #anchors, and anything inside code blocks or inline code.
"""

import re
import subprocess
import sys
from pathlib import Path
from urllib.parse import unquote

LINK = re.compile(r"!?\[[^\]]*\]\(\s*(?:<([^>]+)>|([^)\s]+))(?:\s+\"[^\"]*\")?\s*\)")
LINKED_IMG = re.compile(r"\[!\[[^\]]*\]\([^)]*\)\]\(\s*(?:<([^>]+)>|([^)\s]+))")
REF = re.compile(r"^\s{0,3}\[[^\]]+\]:\s*(?:<([^>]+)>|(\S+))")
IMG = re.compile(r"<img\s[^>]*src=\"([^\"]+)\"", re.IGNORECASE)
FENCE = re.compile(r"^\s*(```|~~~)")
INLINE_CODE = re.compile(r"`[^`]*`")
SKIP = ("http://", "https://", "mailto:", "#", "data:")


def targets(text: str) -> list[tuple[int, str]]:
    found: list[tuple[int, str]] = []
    in_fence = False
    for n, line in enumerate(text.splitlines(), 1):
        if FENCE.match(line):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        line = INLINE_CODE.sub("", line)
        pairs = LINK.findall(line) + LINKED_IMG.findall(line) + REF.findall(line)
        found += [(n, a or b) for a, b in pairs] + [(n, m) for m in IMG.findall(line)]
    return found


def in_git(root: Path) -> set[str]:
    out = subprocess.run(["git", "ls-files", "--cached"], cwd=root, capture_output=True, text=True, check=True).stdout
    files = set(out.splitlines())
    return files | {p.as_posix() for f in files for p in Path(f).parents}  # folders holding tracked files


def check(root: Path, md: Path, tracked: set[str]) -> list[str]:
    errors = []
    for n, raw in targets(md.read_text(encoding="utf-8", errors="replace")):
        if raw.startswith(SKIP):
            continue
        path = unquote(raw.split("#", 1)[0].split("?", 1)[0])
        if not path:
            continue
        target = (root / path.lstrip("/")) if path.startswith("/") else (md.parent / path)
        target = target.resolve()
        if not target.is_relative_to(root):
            errors.append(f"{md}:{n}: points outside the repo: {raw}")
        elif not target.exists():
            errors.append(f"{md}:{n}: no such file: {raw}")
        elif target.relative_to(root).as_posix() not in tracked:
            errors.append(f"{md}:{n}: not in git (untracked; commit it too or drop the link): {raw}")
    return errors


def main(argv: list[str]) -> int:
    root = Path(argv[1]).resolve()
    tracked = in_git(root)
    errors = [e for f in argv[2:] for e in check(root, (root / f).resolve(), tracked)]
    print("\n".join(errors))
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
