"""Step 2: the forms of the reference relief, found and measured on the DEM by script.

Run: Tools/.venv/Scripts/python.exe Tools/m03n/forms_ref.py
Writes out/forms_ref/<form>.png (C3 and C5 with the form drawn on) and out/forms_ref/measures.json.
"""

import json

from common import OUT, load_dem, window
from measures import measure_all, numbers
from pictures import FORMS, form_sheet


def main() -> None:
    d = OUT / "forms_ref"
    d.mkdir(parents=True, exist_ok=True)
    z = load_dem()
    fields = {n: window(z, n) for n in ("C3", "C5")}
    res = {n: measure_all(f) for n, f in fields.items()}
    nums = {n: numbers(r) for n, r in res.items()}
    (d / "measures.json").write_text(json.dumps(nums, indent=1))
    for form in FORMS:
        form_sheet(fields, res, form, d / f"{form}.png", stamp="10 m Vicmap DEM")
    print(json.dumps(nums, indent=1))


if __name__ == "__main__":
    main()
