Approved: author, 2026-12-11, "Yes" (to the page as shown). level: Engineer.

# Move the crest layer out of `.scratch/` into `Tools/pgen/`

1. **Your words:** "Close the comparison card here and move the code out."
2. **Method:** a straight move with no change to behaviour: the try 4 crest code (`.scratch/crest-line/scripts/crest.py`, plus the helpers it needs) becomes the first layer of the package `Tools/pgen/`, with `streams.py` as the only place a random generator is made (the Seed ban already in `Tools/pgen/ruff.toml` expects that file). One pure entry: `generate(seed, dials) -> heights`. The run, picture and measure scripts stay in `.scratch/crest-line/` and import the package. This is the generator-layout card's first part (T1 pure generate, T3 one stream per layer keyed by name); the rest of that card (import contracts, S23, old `Tools/` code) is not in this step.
3. **Hypothesis:** the move changes nothing. Wrong if any Seed's heights differ from try 4's saved `out/seed<N>.npz`.
4. **Tries:** at most 2. Check: heights for Seeds 42, 101, 202 and 303 equal try 4's saved ones (largest difference 0 m, or under 1e-9 m if the order of float sums has to change); ruff with the Seed ban passes on `Tools/pgen/`.
5. **Who judges:** a check (above), since nothing visible changes. No picture for the author.
6. **level: Engineer** (on the `crest-line` branch; no push).
7. **Out of scope:** the crest's shape and dials; the summit-row edge and hairlines left open on the crest card; `Tools/relief/` and the other old `Tools/` folders; `.lint/lint.toml`'s exclude list; Unreal; other cards.
8. **Looks open?** No.
9. **Reviews:** none beyond the check: there is no visible claim. The heights comparison is the proof.
10. **Code:** this session builds it, no subagent. It owns `Tools/pgen/__init__.py`, `Tools/pgen/streams.py`, `Tools/pgen/crest.py` (and a small `Tools/pgen/shape.py` for smoothing helpers if needed), and edits `.scratch/crest-line/scripts/crest.py` into a thin runner. Ponytail: on, switch off? Commits by path.

## Project
- Reading checked: no DEM read in the generator (the measured spreads come from `out/measure.json`, copied in as constants with their source named).
- Judge on the card: `judge: check` (the generator-layout card already says so).
- Seeds: all four, as above.
- m03 lessons: not a method change; none apply.
- Page hash: `tools/ticket.py` doesn't exist yet; the page is approved by the author's reply.
