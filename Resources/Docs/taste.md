# Taste record

The author's past rulings on how the Patch looks. The reviewer screens a claimed pass against it before the author sees it, and the author still signs every visible pass (ledger D14, amended 2026-12-11: "Claude screens; you still sign").

screen: on (trial to the milestone close, from 2026-12-11)

- **Who reads it:** the `claim-review` reviewer only, passed in with `brief.py review --taste`. It never goes in a builder's brief, because examples narrow what a builder tries.
- **Fail trigger:** the author sees a look send-back on a sheet and says they'd have accepted it. Then this line becomes `screen: off (<date>, <try>)`, and the author sees every try again.
- **Adding a row:** the author's words verbatim, found in the prompt log (`brief.py yardstick`), with the prompt id. Nothing else: no restatement, no verdict label, no reading. Claude's own readings never go in this file.

## Reference picture

- C3 plain hillshade, 20 m: `Resources/Docs/_archive/m03-abandoned-2026-12-11/Visuals/m03-reading/c3_20m_plain.jpg` (archived with M03R; the picture is real ground, still valid)

## Rulings

| # | Date, prompt | The author's words (verbatim, the whole record) | Picture |
|---|---|---|---|
| 1 | 2026-12-08, q-d32ed4 | "X is better" | `D:/clean-vs-harness-sealed/seed42_whole_C3_X_Y.jpg`, `D:/clean-vs-harness-sealed/seed42_se_C3_X_Y.jpg` |
| 2 | 2026-11-28, q-91d507 | "this is being way to fiddly trying to exactly match c3." … "the only issue i see by eye is the ravine: its too straight in bearing and not squigly enough along its shape" | none |
| 3 | 2026-11-28, q-01904a | "Apron looos good. Creek looks like seismograph. The amplitude is too big" | none |
| 4 | 2026-11-20, q-2aed90 | "to my eye the output in step three shows too little amplitude in its waves (the crest is too straight)" | none |

Notes (provenance only; how to read the words is the reviewer's job):
- Row 1 picture file names: `seed42_*_C3_X_Y.jpg`, Seed 42, plain hillshade, 20 m.
- Rows 2-4 name no picture: the logs don't record which file the author was looking at.
- Cut 2026-12-11 (author: "cut"): three rulings on how to compare (blur vs blur, compare images before presenting, "not a visual check"), because they aren't about look.

## Not added

- **Forms 1-5 as accepted shapes.** The map treats them as passed. `Tools/relief/ARCHITECTURE.md` §2.1 marks forms 3, 4, 5 and E1 "**needs author sign-off**", and no sign-off was found in the prompt log. The author, 2026-12-11 (closing ticket 21): "I can't really judge whether the heightfields look correct taste wise. I can only point out perceived discrepancies", then "Which I have done in the past and the changes have reflected that and got us closer to target". So they don't go in as accepted shapes: a signed pass means no discrepancy seen, not correct. The discrepancies the author named are the rows above.
