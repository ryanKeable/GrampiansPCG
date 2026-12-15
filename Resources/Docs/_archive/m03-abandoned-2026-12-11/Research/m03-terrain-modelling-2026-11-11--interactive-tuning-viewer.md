# Interactive viewer for the calibration rounds

> **Research for a frozen route (2026-12-11, clean-harness ticket 20).** This fed an M03 route that has since been frozen (see `Resources/Docs/Retro/m03-lessons.md`). It stays as research, not as a plan.

## Summary

- **The question:** what is the smallest free way to run `Tools/sim` so you can change dial values, press run, and see the comparison table plus the four pictures (real vs simulated height map, overlaid histograms, dial sweep chart, shaded relief)?
- I compared three ways: (1) a plain script that saves PNG files, (2) a Jupyter notebook in VS Code (a notebook is a page of code cells you run one at a time), (3) a small local web app, with Streamlit and Marimo as the two candidates.
- All three are free and open source. Streamlit and Marimo are Apache-2.0; Jupyter's Python parts are BSD and the VS Code Jupyter extension is MIT (sources below).
- Install cost into `Tools/.venv` (measured with a dry run that installed nothing): Jupyter-in-VS-Code about 16 MB of packages plus a 6 MB extension, Streamlit about 53 MB, Marimo about 48 MB. None needs a source build on this machine (every file is a ready-made Windows wheel for Python 3.14).
- **Recommendation: Marimo**, with a Run button so nothing starts until you press it. Reason: it saves as a plain `.py` file (clean to read and keep in git), its docs describe no hidden state between cells, and it has a stop button and a disk cache for slow runs. Close second: Streamlit.
- Keeping tuning and check apart does not depend on the tool. It depends on the viewer code never being given a path to `check.json`. Every option can keep that rule; none enforces it for you.
- The dial log (every dial setting, and how many times the check set was scored) should be written by the simulation runner, not by the viewer, so it is the same whichever tool you pick.
- So what for the Patch: you get a screen where you set dials, press run and see how far the simulated terrain is from the real Grampians window, before approving the next round. Costs one install (~48 MB) and nothing else.
- Not checked, and stated at the end: how Streamlit behaves when you move a widget during a running job, VS Code widget behaviour, and installed (unpacked) sizes.

## The round loop with the viewer in it

```mermaid
flowchart TD
  A["You set dial values in the viewer"] -->|"press Run"| B["Viewer calls the runner (Tools/sim)"]
  B -->|"recipe per run"| C["Simulation writes heightfield + stats"]
  B -->|"one line per run"| L[("dial_log.jsonl")]
  T[("tuning.json: real window A, tuning numbers only")] -->|"target"| D["Viewer builds table + 4 pictures"]
  C -->|"simulated numbers"| D
  D -->|"you read the round"| E{"You approve the next dials?"}
  E -->|"yes: new dials"| A
  E -->|"tuned recipe saved"| F["Separate scoring command (not the viewer)"]
  K[("check.json")] -->|"read here only"| F
  F -->|"one line per scoring run"| S[("check_scores.jsonl")]
```

Simplified and invented: the file names `dial_log.jsonl` and `check_scores.jsonl`, and "the runner" as a separate piece, are my proposal for the `python-sim` and `calibration-run` cards. They are not built. The loop itself (you approve each round, one Seed, 42) is from the `calibration-method` grill.

## Comparison

| | 1. Script + saved PNG/SVG | 2. Jupyter notebook in VS Code | 3a. Marimo (recommended) | 3b. Streamlit |
|---|---|---|---|---|
| Install into `Tools/.venv` | Nothing new (matplotlib already there) | `ipykernel` + `ipywidgets`: 24 packages, ~15.6 MB; plus the VS Code extension `ms-toolsai.jupyter`, ~6.3 MB (not installed yet) | `marimo`: 19 packages, ~48.4 MB (marimo itself 38.5 MB) | `streamlit`: 21 packages, ~52.7 MB (pyarrow 29.1 MB, pydeck 11.2 MB, streamlit 11.0 MB) |
| Licence | n/a (matplotlib is already installed, under its own licence) | ipykernel BSD-3-Clause (PyPI metadata); ipywidgets BSD; VS Code extension MIT, free | Apache-2.0 | Apache-2.0 |
| How you change dials | Edit a recipe JSON, run the command | Edit a dial cell, or sliders via ipywidgets | Form / sliders in the page | Form / sliders in the page |
| Run takes seconds | Command prints and exits | Cell runs, output appears under it | Press Run, outputs update | Press the form button, page reruns |
| Run takes minutes | Blocks the terminal; Ctrl+C stops it; can be started in the background with a plain PowerShell job | Cell blocks the kernel; interrupt button stops it (VS Code docs) | Stop button interrupts the cell (marimo docs); disk cache keeps finished runs | Page reruns from the top on each interaction; cache keeps finished runs; stopping a run mid-way is not in the docs I read (`unverified`) |
| Keeps check.json unreachable | Yes, if the script takes no path to it | Yes, if no cell opens it. Risk: the kernel keeps variables alive and Run All reruns every cell | Yes, same rule. Risk: cells re-run by themselves when something they depend on changes | Yes, same rule. Risk: the whole script reruns on every interaction, so any line that opened it would run each time |
| Reproduce a shown result | Dial log + recipe copied beside the output | Dial log; but a saved picture may come from a cell you have since edited | Dial log; docs say the model removes hidden state | Dial log; cached results must not skip the log write |
| Saved file | `.py` | `.ipynb` (JSON with outputs inside) | `.py` | `.py` |

Also glanced at, not recommended: Panel (wheel 20.1 MB, needs Python 3.12+, plus the bokeh stack), Gradio (wheel 30.7 MB, about 25 direct dependencies), Voila (wheel 4.5 MB but needs a Jupyter server and a notebook anyway). Full dependency sizes for these three were not measured (`unverified`). None offers anything the two candidates lack for this job.

## Recommendation: Marimo, with a Run button

**Why:**
1. It is the only option whose docs state the property you asked for: the notebook is kept consistent with its code, with no hidden state (https://docs.marimo.io/guides/reactivity/). That matters because every table and picture you approve must match the dial values shown beside it.
2. It saves as a plain Python file, so the viewer is readable text you and I can both review and commit (the docs run notebooks as `marimo edit notebook.py`, https://docs.marimo.io/guides/expensive_notebooks/).
3. Slow runs are covered by features in the docs: `mo.ui.run_button` (nothing runs until pressed), `mo.ui.form` (dial values are not sent to Python until Submit), `mo.stop`, lazy mode (cells are marked stale instead of re-run), a stop button, and `mo.persistent_cache` (saves results to disk).
4. `marimo run notebook.py` shows the notebook as an app with the code hidden (https://docs.marimo.io/guides/apps/), which suits a "read the round and decide" screen.

**Why not Streamlit:** it would also work and its form button and `st.cache_data` do the same jobs. It costs about 4 MB more and its model reruns the whole script top to bottom on every interaction (https://docs.streamlit.io/get-started/fundamentals/main-concepts), which is harder to reason about when one rerun means minutes of simulation. If you already know Streamlit and prefer it, it is a fair swap; nothing else in this doc changes.

**Why not a plain script:** zero install and the most controllable, but you asked to change dials and see the screen update. It stays the fallback: the runner is a script anyway, so the viewer is a thin layer on top.

**Why not Jupyter in VS Code:** the smallest install, and you already use VS Code. But a `.ipynb` stores outputs inside the file, the kernel keeps old variables alive, and VS Code's Run All reruns every cell including any that were edited later. The docs I read do not describe any protection against a picture that no longer matches the code. (VS Code: https://code.visualstudio.com/docs/datascience/jupyter-notebooks.)

**What this recommendation leaves out:**
- Nothing here is installed or built. The viewer itself is a follow-up task; I would add it to `calibration-run`'s scope or make a small card.
- The Run button and the table and four pictures are my proposal for what the viewer does, not tested.
- Background batches: Marimo runs a cell in the notebook's own process. For batches that take many minutes, the viewer should start the runner as a separate process and read its output files. How well Marimo shows progress from that is `unverified`.
- Whether Marimo is a good fit for editing by an agent in headless mode is not checked.
- Seed-to-Seed spread, and any decision about when the author approves a round, stay as in the grill.

## Keeping tuning and check apart (all options)

The rule from the grill is that separation is by **script inputs**, not discipline. None of the tools enforces it; each just runs the code you give it. So:

- The viewer takes no path to `check.json` and no window B path. Its only DEM input is `tuning.json`.
- The scoring step is a separate command (`Tools/sim/score.py` or similar) run by hand from PowerShell after a tuned recipe is saved. It is not a cell, button or page in the viewer.
- A cheap guard (my proposal): a one-line test that the viewer file does not contain the text `check`. It catches the obvious slip, not a determined one.
- Per option, the specific risk:
  - **Jupyter:** the kernel keeps variables between cells, so something loaded once stays in memory; and Run All reruns everything. Both are harmless if no cell can load `check.json`.
  - **Marimo:** cells re-run when a variable they use changes (https://docs.marimo.io/guides/reactivity/), and a notebook runs all cells on startup (https://docs.marimo.io/guides/expensive_notebooks/). Both are harmless for the same reason, and the Run button also stops the sim itself auto-starting.
  - **Streamlit:** the whole script reruns on each widget change (https://docs.streamlit.io/get-started/fundamentals/main-concepts). Same reason.
- Check-set numbers are never shown in the viewer, so a screenshot or saved output from a round cannot leak them.

## Dial log and reproducibility (all options)

- Put the logging in the **runner**, outside any cache: one line per run (run id, UTC time, full recipe, Seed, code version) in `dial_log.jsonl`, and one line per scoring run in `check_scores.jsonl`. The count of check scores is then the number of lines. Both are my proposal.
- Why outside any cache: cached functions skip their body when the inputs repeat (Streamlit: https://docs.streamlit.io/develop/concepts/architecture/caching; Marimo `mo.cache`/`mo.persistent_cache`: https://docs.marimo.io/api/caching/). A log line written inside one would be missed on a repeat.
- The python-sim card already copies the recipe beside each heightfield, so any shown result can be rerun from its recipe. Same-machine repeatability is tested there; cross-machine sameness stays `unverified`.

## Detail per option

### 1. Plain script plus saved PNG/SVG
- Install: nothing. matplotlib 3.11.2 is already in `Tools/.venv` (checked with `pip list`).
- Run time: seconds or minutes are the same thing, the terminal waits. Stopping and background running are ordinary operating-system behaviour, not tool features; I did not test them.
- Fit: easiest to keep strict and to review, weakest at "change a dial and see". Each round means edit JSON, run, open four files.

### 2. Jupyter notebook in VS Code
- Needs the VS Code extension `ms-toolsai.jupyter` (not installed here; checked with `code --list-extensions`). Marketplace metadata lists it as Free, its licence file is MIT, source https://github.com/microsoft/vscode-jupyter, package 6,305,909 bytes. The newest build the Marketplace API returned (2026.6.2026071501) was flagged pre-release; I did not check what the stable build is (`unverified`). Page: https://marketplace.visualstudio.com/items?itemName=ms-toolsai.jupyter.
- Needs only `ipykernel` in `Tools/.venv`, not the whole `jupyter` package (https://code.visualstudio.com/docs/datascience/jupyter-kernel-management). The 15.6 MB figure includes `ipywidgets` for sliders; ipykernel alone would be smaller (not measured).
- Run time: VS Code's toolbar can interrupt or restart the kernel and clear outputs (https://code.visualstudio.com/docs/datascience/jupyter-notebooks). `ipywidgets.interact` re-runs on every slider move, which the ipywidgets docs say is "not useful for long running functions"; `interact_manual` adds a button that runs on demand (https://ipywidgets.readthedocs.io/en/stable/examples/Using%20Interact.html).
- Saved file: `.ipynb` holds a list of outputs inside each code cell (https://nbformat.readthedocs.io/en/latest/format_description.html), so pictures from an old run can stay in the file after the code changes.

### 3a. Marimo
- Package: `marimo` 0.25.2, Apache-2.0 (PyPI https://pypi.org/pypi/marimo/json, licence file https://github.com/marimo-team/marimo/blob/main/LICENSE). Python 3.10+. Direct dependencies include jedi, markdown, starlette, uvicorn, websockets, loro, msgspec, pyzmq, psutil. All resolved to Windows wheels.
- Run model: it reads each cell's variables to build a dependency graph; running a cell marks its dependants to run (https://docs.marimo.io/guides/reactivity/). `mo.ui.run_button`: value is True when clicked and cells that use it run (https://docs.marimo.io/api/inputs/run_button/). `mo.ui.form`: UI values are not sent to Python until the button is clicked (https://docs.marimo.io/api/inputs/form/). Disable autorun makes marimo mark dependants stale instead of running them (https://docs.marimo.io/guides/expensive_notebooks/). Stop button interrupts a running cell (https://docs.marimo.io/guides/reactivity/).
- Pictures: matplotlib figures are supported (https://docs.marimo.io/guides/working_with_data/plotting/).
- Caveat in the docs: variable mutations are not tracked, so edit values in the cell that defines them (same reactivity page).

### 3b. Streamlit
- Package: `streamlit` 1.67.0, Apache-2.0 (PyPI https://pypi.org/pypi/streamlit/json, licence https://github.com/streamlit/streamlit/blob/develop/LICENSE). Python 3.11+. Direct dependencies include pyarrow, pydeck, altair, protobuf, starlette, uvicorn, websockets.
- Run model: the script reruns from top to bottom when you edit the source or touch a widget (https://docs.streamlit.io/get-started/fundamentals/main-concepts). `st.form` batches several inputs into one rerun (https://docs.streamlit.io/develop/concepts/architecture/forms). `st.cache_data` checks the inputs and the function's code and reuses the stored result (https://docs.streamlit.io/develop/concepts/architecture/caching). `st.stop()` ends the script early (https://docs.streamlit.io/develop/api-reference/execution-flow/st.stop). Fragments rerun only part of the page (https://docs.streamlit.io/develop/concepts/architecture/fragments).
- Pictures: `st.pyplot` shows a matplotlib figure as a static image (https://docs.streamlit.io/develop/api-reference/charts/st.pyplot).

## Not checked

- What Streamlit does if you change a widget while a long run is in progress, and whether a job can run in the background there: the docs pages I read do not say. `unverified`.
- Installed (unpacked) sizes on disk; the MB figures are download sizes of the wheels pip would fetch (Content-Length), and omit packages already in the venv.
- That Marimo, Streamlit and the VS Code extension actually run on this machine: nothing was installed or launched.
- Whether VS Code shows ipywidgets sliders correctly (not in the docs I read).
- Stable (not pre-release) version of the VS Code Jupyter extension, and Marketplace terms of use.
- Marimo progress display from a separate runner process; Marimo with agent-driven headless use.
- ipykernel's LICENSE file text (BSD-3-Clause is from PyPI metadata only).
- Panel, Gradio and Voila: licences and full dependency size beyond the PyPI metadata (Panel/Gradio/Voila: BSD, Apache-2.0, BSD from PyPI classifiers or expression, not read from the repos).
- Cross-machine reproducibility.

## Sources

PyPI metadata (read 2026-11-18; licence, requires_dist, file sizes):
- https://pypi.org/pypi/streamlit/json (1.67.0, Apache-2.0)
- https://pypi.org/pypi/marimo/json (0.25.2, Apache-2.0)
- https://pypi.org/pypi/ipykernel/json (7.4.0, BSD-3-Clause)
- https://pypi.org/pypi/ipywidgets/json (8.1.9, BSD)
- https://pypi.org/pypi/panel/json, https://pypi.org/pypi/gradio/json, https://pypi.org/pypi/voila/json (wheel sizes only)

Install sizes: `Tools/.venv/Scripts/python.exe -m pip install --dry-run --report` for `streamlit`, `marimo`, and `ipykernel ipywidgets` (nothing installed; `pip list` identical before and after), then Content-Length of each wheel URL in the report. Python 3.14.0 in the venv.

Licences:
- Streamlit: https://github.com/streamlit/streamlit/blob/develop/LICENSE (Apache 2.0 text)
- Marimo: https://github.com/marimo-team/marimo/blob/main/LICENSE (Apache 2.0 text)
- ipywidgets: https://github.com/jupyter-widgets/ipywidgets/blob/main/LICENSE (BSD text)
- VS Code Jupyter extension: https://marketplace.visualstudio.com/items?itemName=ms-toolsai.jupyter and its Marketplace licence asset (MIT text, Microsoft Corporation); source https://github.com/microsoft/vscode-jupyter

Official docs:
- Streamlit: https://docs.streamlit.io/get-started/fundamentals/main-concepts, https://docs.streamlit.io/develop/concepts/architecture/forms, https://docs.streamlit.io/develop/concepts/architecture/caching, https://docs.streamlit.io/develop/concepts/architecture/fragments, https://docs.streamlit.io/develop/api-reference/execution-flow/st.stop, https://docs.streamlit.io/develop/api-reference/charts/st.pyplot
- Marimo: https://docs.marimo.io/guides/reactivity/, https://docs.marimo.io/guides/expensive_notebooks/, https://docs.marimo.io/api/inputs/run_button/, https://docs.marimo.io/api/inputs/form/, https://docs.marimo.io/api/caching/, https://docs.marimo.io/guides/apps/, https://docs.marimo.io/guides/working_with_data/plotting/
- VS Code: https://code.visualstudio.com/docs/datascience/jupyter-notebooks, https://code.visualstudio.com/docs/datascience/jupyter-kernel-management
- Jupyter: https://docs.jupyter.org/en/latest/projects/kernels.html, https://ipywidgets.readthedocs.io/en/stable/examples/Using%20Interact.html, https://nbformat.readthedocs.io/en/latest/format_description.html

Project: `Resources/Docs/Kanban/m03-terrain-modelling-2026-11-11--calibration-method.md` (Build notes), `Resources/Docs/Explainers/m03-calibration-loop.md`, `Resources/Docs/Kanban/m03-terrain-modelling-2026-11-11--python-sim.md`.
