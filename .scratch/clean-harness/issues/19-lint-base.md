# Lint base: global and generator lints

Type: build
Status: built; claim-review 1 sent back (7 items), fixed or recorded; review 2 pending (2026-12-11)
judge: check
Go-ahead: [.claude/go-ahead/2026-12-11-lint-base.md](../../../.claude/go-ahead/2026-12-11-lint-base.md) (author: "yes, build it")

## Question

The author (2026-12-11): "before we start touching the engine, even A/B comparing new generator methods, I want to make sure we have our ideal set up of skills, lints, hooks and scripts. ... Plan out LINTS to keep our generator scripts in line and general LINTS for all projects. This can be the last effort of the map. generator items can be moved to new cards"

## What was built

- **Global base** `~/.claude/lint-base/`: Ruff format and lint (with `ERA001` and a `sys.path` ban), `mypy --strict`, Vulture at 100 %, size limits as flags, doc lint (links and pictures resolve inside the repo), clang-format (Epic approximation, `unverified`), `dotnet format whitespace` for C#. Tools pinned in `requirements.lock` with hashes. `run.py` is the git pre-commit hook (`--staged`) and the lint half of the full check (`--all`); it logs each run to `.lint/trial-log.csv`.
- **Installer** `~/.claude/bin/lint-install.py <repo> --langs ... [--seed-ban <folder>]`.
- **PGen**: installed with python, docs, cpp. Python scope is `Tools/` minus the old folders; docs scope is `Resources/Docs/` minus `_archive/`. The Seed ban is in `Tools/pgen/ruff.toml`; only `streams.py` may make generators.
- **Cards**: ticket.py board check, generator layout, generator correctness tests, engine checks, terrain-measures skill, relief-compare sheet (`Resources/Docs/Kanban/backlog-*-2026-12-11.md`).

## Checks

- Try 1, fixture suite `~/.claude/lint-base/tests/run_tests.py`: 23 of 23 (first run 20 of 23, all three faults in my clean fixtures: import order, the namespace comment, and the timing case that used it). Slowest commit 3.7 s.
- Try 2, replay (read-only, diagnostic). PGen old `Tools/` (261 files): ruff-lint 1,937 hits in 67 files (1,659 are long lines), format 66 files, size flags 18, Seed ban 65 hits in 30 files (29 unseeded `default_rng`, 26 `sys.path`, 10 `time.time`), mypy 2,581 errors with no project environment (1,741 are missing imports or untyped calls), Vulture 4. PGen docs (220): 1 broken link (calibration-windows card line 16). PGen C++ (2 files): 1 blank last line. IncrementalFogOfWar's own C# (140 files): 2,341 whitespace hits in 22 files.
- In PGen: a staged `import random` in `Tools/pgen/` was stopped (2.4 s); nothing left staged.
- Claim-review 1 sent back 7 items (departures from the page, C# and C++ narrower than the claim, NumPy files fail mypy in PGen, timing without C# or a cold cache, card links to untracked files, doc-lint gaps). Fixed: the doc lint now requires targets in git (old copy passed the six cards, new copy stopped 7 links; links changed to plain paths), reads reference links, spaced paths and `<img>`; suite 27 of 27, cold-cache commit with C# 4.4 s. Recorded on the page's "As built": file names, C# whitespace only, Epic approximation, the NumPy/mypy block (shown in PGen), the `streams.py` exemption also lifting the `sys.path` ban.

## Not done

- Not installed in other projects; `new-project-kickoff` doesn't call the installer yet.
- `mypy_python` unset in PGen until the generator has its own environment (card), so generator code importing NumPy fails mypy until then.
- C# is whitespace only (no Unity project file); the old broken link and the header's blank line are left as found.
