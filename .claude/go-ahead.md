# PGenAusLandscape go-ahead lines
Install as `D:\Unreal\Projects\PGenAusLandscape\.claude\go-ahead.md`. The global `go-ahead` skill adds these to its page.

- **Reading checked:** if the work reads the DEM (C3 or C5), the reviewer checks the reading and the "keeps" list on the DEM itself before the page is shown.
- **Judge on the card:** write `judge: author` (anything visible) or `judge: check` into the card's frontmatter when the page is approved.
- **Criteria linked:** each criterion on the page links to a check in the map JSON; a criterion with no check is listed as "no check".
- **Seeds:** results are shown for all four shipped Seeds: 42, 101, 202, 303.
- **m03 lessons:** read `Resources/Docs/Retro/m03-lessons.md` and name each entry that matches the method; say how this try differs from it.
- **Common route:** link the explainer `Resources/Docs/Explainers/m03-terrain-approaches.md` for the usual route.
- **Page hash:** once the page file exists, run `python tools/ticket.py goahead <page>`; it hashes the page, and "yes" approves that hash (`ticket.py goahead --approve <hash>`). The run script refuses a run with no approved go-ahead.
- **Taste file:** `Resources/Docs/taste.md`. `claim-review` passes it with `--taste` for anything seen or played (D14 amended 2026-12-11; trial to the milestone close).
- **Page location:** the page is saved where `ticket.py goahead` expects it (until that exists: `.claude/go-ahead/`).
