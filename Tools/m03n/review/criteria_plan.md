# Review criteria: the M03N plan (steps 1-3)

The card: Resources/Docs/Kanban/m03n-terrain-by-forms-2026-12-11.md. The method objective (the author's words, it wins): Resources/Docs/method-objective.md.
Claimed documents: Resources/Docs/Research/m03n-terrain-by-forms-2026-12-11--research-check.md and Resources/Docs/Kanban/m03n-terrain-by-forms-2026-12-11--forms-and-methods.md. Scripts: Tools/m03n/*.py.

1. The forms list names every form a person can pick out in C3 and C5 (open Tools/m03n/out/ref_c3_c5.png, Tools/m03n/out/ref_ring.png, Tools/m03n/out/geology_map.png), with a picture, a place, measures from a script, and what the neighbouring cells do to it. A missing form, or a measure not made by a script, is a fault.
2. Each form has one named, cited, known method and the geological evidence behind it. A claim marked checked must quote a source read; a claim without a read source must be marked unverified.
3. Each form says how it will be graded against C3/C5 (picture and measures as a loose benchmark).
4. The generator builds form by form (each form its own function, dials and random stream) so a single form can be fixed alone; check this in Tools/m03n/gen.py and by running Tools/m03n/test_forms.py (its result, with the commit it ran on, is in Tools/m03n/out/test_forms.txt).
5. Every dial range has a source or measure; values tuned to C3/C5 are marked fitted.
6. Plans and claims are compared by measuring, not argued; check that the card's Log entries match the scripts and outputs.
