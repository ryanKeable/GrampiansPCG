"""Print one form's measures for C3, C5 and each Seed as a table: python table.py <dir> [form]."""

import json
import sys
from pathlib import Path


def main(folder: str, only: str = "") -> None:
    nums = json.loads((Path(folder) / "measures.json").read_text())
    names = [k for k in nums if k != "stamp"]
    forms = [only] if only else list(nums["C3"])
    for form in forms:
        print(f"## {form}")
        keys = sorted({k for n in names for k in nums[n].get(form, {})})
        print("measure".ljust(36) + "".join(n.replace("Seed ", "S").ljust(14) for n in names))
        for k in keys:
            row = [str(nums[n][form].get(k, "-")) for n in names]
            print(k[:35].ljust(36) + "".join(v[:13].ljust(14) for v in row))


if __name__ == "__main__":
    main(*sys.argv[1:])
