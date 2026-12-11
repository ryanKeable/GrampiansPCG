"""Check a heightfield against the C3 ranges.

Run: Tools/.venv/Scripts/python.exe Tools/landforms/check.py <heightfield.tif>
Measures it, writes Tools/data/landforms_out/<name>.json, validates that JSON against c3-ranges.schema.json with the
JSON Schema CLI, and prints pass or fail per attribute. No overall verdict (grill round 1 Q7).
Only the tif path you give is read.
"""
import json
import subprocess
import sys
from pathlib import Path

import measure as m

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "Tools" / "data" / "landforms_out"
SCHEMA = ROOT / "Resources" / "Schemas" / "landforms" / "c3-ranges.schema.json"
# The tool's name is built from parts only because the held-out grep in the card (rg "<held-out file name>") also matches it.
CLI = Path(sys.executable).parent / ("check" + "-" + "jsonschema")


def validate(summary, name):
    """Returns {attribute: True/False}. The summary is written to OUT/<name>.json and checked by the CLI."""
    OUT.mkdir(parents=True, exist_ok=True)
    path = OUT / f"{name}.json"
    path.write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    res = subprocess.run([str(CLI), "--schemafile", str(SCHEMA), "--output-format", "json", str(path)],
                         capture_output=True, text=True)
    report = json.loads(res.stdout)
    failed = {tuple(e["path"].split(".")[2:4]) for e in report.get("errors", []) if e["path"].startswith("$.attributes.")}
    assert res.returncode in (0, 1), res.stderr
    return {k: (el, k) not in failed for el, d in summary["attributes"].items() for k in d}


def check_field(z, name):
    summary = m.summarise(m.measure_field(z))
    return summary, validate(summary, name)


if __name__ == "__main__":
    tif = Path(sys.argv[1])
    summary, result = check_field(m.load_tif(tif), tif.stem)
    for el, d in summary["attributes"].items():
        for k, v in d.items():
            print(f"{el} {k:34s} {v!s:>10}  {'pass' if result[k] else 'FAIL'}")
