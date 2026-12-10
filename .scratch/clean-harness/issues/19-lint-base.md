# Lint base: global and generator lints

Type: build
Status: closed (2026-12-11). Claim-review 4 found no fault; the try was run at the author's "do #1" and the commit was stopped; the author: "yes" to marking it tested
judge: check
Go-ahead: [.claude/go-ahead/2026-12-11-lint-base.md](../../../.claude/go-ahead/2026-12-11-lint-base.md) (author: "yes, build it")

`Try this:` in PGen, create `Tools/pgen/probe.py` containing `from numpy.random import RandomState`, then `git add Tools/pgen/probe.py` and `git commit Tools/pgen/probe.py -m probe`. Naming the file commits only it, even when another session has files staged (a plain `git commit` would sweep those in if the hook let it through). The commit should stop with "Seed ban: legacy generator". Then `git rm --cached Tools/pgen/probe.py` and delete the file.

## Question

The author (2026-12-11): "before we start touching the engine, even A/B comparing new generator methods, I want to make sure we have our ideal set up of skills, lints, hooks and scripts. ... Plan out LINTS to keep our generator scripts in line and general LINTS for all projects. This can be the last effort of the map. generator items can be moved to new cards"

## What was built

- **Global base** `~/.claude/lint-base/`: Ruff format and lint (with `ERA001` and a `sys.path` ban), `mypy --strict`, Vulture at 100 %, size limits as flags, doc lint (links and pictures resolve inside the repo), clang-format (Epic approximation, `unverified`), `dotnet format whitespace` for C#. Tools pinned in `requirements.lock` with hashes. `run.py` is the git pre-commit hook (`--staged`) and the lint half of the full check (`--all`); it logs each run to `.lint/trial-log.csv`.
- **Installer** `~/.claude/bin/lint-install.py <repo> --langs ... [--seed-ban <folder>]`.
- **PGen**: installed with python, docs, cpp. Python scope is `Tools/` minus the old folders; docs scope is `Resources/Docs/` minus `_archive/`. The Seed ban is in `Tools/pgen/ruff.toml`; only `streams.py` may make generators.
- **Cards**: ticket.py board check, generator layout, generator correctness tests, engine checks, terrain-measures skill, relief-compare sheet (`Resources/Docs/Kanban/backlog-*-2026-12-11.md`).

## Checks

- Try 1, fixture suite `~/.claude/lint-base/tests/run_tests.py`: 23 of 23 at first build, now 42 of 42 after the reviews (first run 20 of 23, all three faults in my clean fixtures: import order, the namespace comment, and the timing case that used it). Slowest commit 3.7 s.
- Try 2, replay (read-only, diagnostic). PGen old `Tools/` (261 files): ruff-lint 1,937 hits in 67 files (1,659 are long lines), format 66 files, size flags 18, Seed ban 65 hits in 30 files (29 unseeded `default_rng`, 26 `sys.path`, 10 `time.time`), mypy 2,581 errors with no project environment (1,741 are missing imports or untyped calls), Vulture 4. PGen docs (220): 1 broken link (calibration-windows card line 16). PGen C++ (2 files): 1 blank last line. IncrementalFogOfWar's own C# (140 files): 2,341 whitespace hits in 22 files.
- In PGen: a staged `import random` in `Tools/pgen/` was stopped (2.4 s); nothing left staged.
- Claim-review 1 sent back 7 items (departures from the page, C# and C++ narrower than the claim, NumPy files fail mypy in PGen, timing without C# or a cold cache, card links to untracked files, doc-lint gaps). Fixed: the doc lint now requires targets in git (old copy passed the six cards, new copy stopped 7 links; links changed to plain paths), reads reference links, spaced paths and `<img>`; suite 27 of 27, cold-cache commit with C# 4.4 s. Recorded on the page's "As built": file names, C# whitespace only, Epic approximation, the NumPy/mypy block (shown in PGen), the `streams.py` exemption also lifting the `sys.path` ban.
- Claim-review 2 sent back 4 items. Fixed: the Seed ban missed `RandomState` (both import forms), `PCG64`/`Philox` and other bit generators, `time.perf_counter`/`monotonic`, `os.urandom`, `uuid4` and `secrets` (Ruff's `NPY002` covers only the old functions); all are now banned, one fixture each, and a PGen probe with `RandomState` is stopped. The C# base forced CRLF: on 135 real IncrementalFogOfWar files that gave 9,699 hits against 2,352 without it, so the line-ending rule is gone and a clean LF file is a fixture. The size-limit fixture flags and lets the commit through, as the page says; the claim now says "stopped or flagged". Suite 38 of 38.
- Claim-review 3 sent back 6 items; run before fixing, three were confirmed. Fixed (author: "run the fixes"): the exemption is now `./streams.py` (tested: a bare name and `/streams.py` matched a nested `forms/streams.py`, `./` did not); the `np.random.Generator` type is no longer banned, so a form can take `rng: np.random.Generator`, while every maker of one stays banned (a `Generator(PCG64())` fixture is stopped); the doc lint checks a linked image's outer target. The cold timing case now holds a NumPy-importing pair under `mypy_python`: 6.8 s. PGen probes: a nested `streams.py` with `import random` is stopped; a typed form passes the ban. Suite 42 of 42. Left as found (recorded): the cold case clears only `.lint-cache`; PGen's `--all` is red on the two old faults.
- Try run 2026-12-11 (author: "do #1"): the probe commit was stopped by the Seed ban (also F401 and the known mypy block). Another session had about 130 `_archive/` files staged; the try used a plain `git commit`, which would have swept them in had the hook passed. Fixed (author: "apply the fix"): the `Try this:` line names the file.

## Not done

- Not installed in other projects; `new-project-kickoff` doesn't call the installer yet.
- `mypy_python` unset in PGen until the generator has its own environment (card), so generator code importing NumPy fails mypy until then.
- C# is whitespace only (no Unity project file); the old broken link and the header's blank line are left as found.
