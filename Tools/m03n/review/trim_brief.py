"""Drop untracked files outside M03N from a brief.py brief (brief.py lists the whole repo's).

Run: python trim_brief.py brief.md ...   (rewrites each file in place)
"""

import sys
from pathlib import Path

KEEP = ("Tools/m03n/", "Resources/Docs/Research/m03n", "Resources/Docs/Kanban/m03n")


def trim(p: Path) -> None:
    out, skipping = [], False
    for line in p.read_text(encoding="utf-8").splitlines():
        if line.startswith("New untracked files:"):
            skipping = True
            out.append(line + " (only M03N paths kept; trim_brief.py)")
            continue
        if skipping:
            if line.startswith(("diff --git", "```", "## ")) or not line.strip():
                skipping = False
            elif not line.startswith(KEEP):
                continue
        out.append(line)
    p.write_text("\n".join(out) + "\n", encoding="utf-8")


if __name__ == "__main__":
    for a in sys.argv[1:]:
        trim(Path(a))
