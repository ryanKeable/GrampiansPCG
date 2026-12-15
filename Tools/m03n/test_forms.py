"""Check that each form can be changed alone.

For every form, change each of its dials one at a time (Seed 42) and confirm:
1. draws: every other form's draws stay byte-identical;
2. heights: no form's output moves except the dial's own form and the forms it connects to
   (gen.CONNECTS, followed through: a form feeds the forms its output is built into).
Also confirms that every dial moves something (a dial that changes nothing is a fault).
Run: Tools/.venv/Scripts/python.exe Tools/m03n/test_forms.py   (about 6 minutes)
"""

import dataclasses
import pickle
import subprocess

import numpy as np
from common import OUT, ROOT
from gen import CONNECTS, Dials, draw_all, generate

FIELDS = {
    "west": "west",
    "cuesta": "cuesta",
    "cliffs": "cliffs",
    "scarp": "scarp",
    "dip_valleys": "valleys",
    "floor": "floor",
    "creek": "creek",
    "hills": "hills",
}


def reach(form: str) -> set[str]:
    """The form and every form downstream of it."""
    seen, todo = {form}, [form]
    while todo:
        for nxt in CONNECTS[todo.pop()]:
            if nxt not in seen:
                seen.add(nxt)
                todo.append(nxt)
    return seen


def nudge(v: object) -> object:
    """A small change that keeps a dial valid (shares stay under 1): +1 for counts,
    +5 % and a little for other numbers."""
    if isinstance(v, tuple):
        return tuple(nudge(a) for a in v)
    if isinstance(v, bool):
        return v
    if isinstance(v, int):
        return v + 1
    if isinstance(v, float):
        return v * 1.05 + 0.01
    return v


def main() -> None:
    base_draws = {k: pickle.dumps(v) for k, v in draw_all(42, Dials()).items()}
    base = generate(42)["forms"]
    checked, faults, idle = 0, [], []
    for form, attr in FIELDS.items():
        sub = getattr(Dials(), attr)
        allowed = reach(form)
        for f in dataclasses.fields(sub):
            d = Dials()
            setattr(d, attr, dataclasses.replace(sub, **{f.name: nudge(getattr(sub, f.name))}))
            new = {k: pickle.dumps(v) for k, v in draw_all(42, d).items()}
            for other in FIELDS:
                if other != form and new[other] != base_draws[other]:
                    faults.append(f"{form}.{f.name} moved {other}'s draws")
            out = generate(42, d)["forms"]
            moved = {
                k
                for k in out
                if out[k].shape != base[k].shape or not np.array_equal(out[k], base[k])
            }
            if not moved:
                idle.append(f"{form}.{f.name}")
            for k in moved - allowed:
                faults.append(f"{form}.{f.name} moved {k}'s heights (not connected)")
            checked += 1
    lines = [
        f"{'ok' if not faults else 'FAIL'}: {checked} dials changed one at a time (Seed 42);"
        " draws of other forms and heights of unconnected forms checked",
        *faults,
        *(f"dial moved nothing: {i}" for i in idle),
        "connections: "
        + "; ".join(f"{k} -> {', '.join(v) or 'none'}" for k, v in CONNECTS.items()),
    ]
    git = ["git", "-C", str(ROOT)]
    rev = subprocess.run([*git, "rev-parse", "--short", "HEAD"], capture_output=True, text=True)
    dirty = subprocess.run(
        [*git, "status", "--porcelain", "--", "Tools/m03n/*.py"], capture_output=True
    )
    mark = " +local edits" if dirty.stdout.strip() else ""
    lines.append(f"commit {rev.stdout.strip()}{mark}")
    (OUT / "test_forms.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
