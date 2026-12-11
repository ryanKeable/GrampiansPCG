"""Check that each form's draws depend only on the Seed and that form's own dials.

For every form, change each of its dials and confirm every other form's draws stay
byte-identical. Run: Tools/.venv/Scripts/python.exe Tools/m03n/test_forms.py
"""

import dataclasses
import pickle

from gen import Dials, draw_all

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


def nudge(v: object) -> object:
    if isinstance(v, tuple):
        return tuple(type(a)(a * 1.1 + 1) for a in v)
    if isinstance(v, int | float):
        return type(v)(v * 1.1 + 1)
    return v


def main() -> None:
    base = {k: pickle.dumps(v) for k, v in draw_all(42, Dials()).items()}
    checked = 0
    for form, attr in FIELDS.items():
        sub = getattr(Dials(), attr)
        for f in dataclasses.fields(sub):
            d = Dials()
            setattr(d, attr, dataclasses.replace(sub, **{f.name: nudge(getattr(sub, f.name))}))
            new = {k: pickle.dumps(v) for k, v in draw_all(42, d).items()}
            for other in FIELDS:
                if other != form:
                    assert new[other] == base[other], f"{form}.{f.name} moved {other}'s draws"
            checked += 1
    print(f"ok: {checked} dials changed one at a time; no other form's draws moved")


if __name__ == "__main__":
    main()
