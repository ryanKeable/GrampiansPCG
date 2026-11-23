---
id: "m03-terrain-modelling-2026-11-11--interactive-tuning-viewer"
status: "verified"
priority: "medium"
assignee: null
epic: "m03-terrain-modelling-2026-11-11"
dueDate: null
created: "2026-11-18T00:00:00.000Z"
modified: "2026-11-18T04:00:00.000Z"
completedAt: "2026-11-18T00:00:00.000Z"
labels: ["m03", "wayfinder:research"]
order: "b11"
---
# Research: interactive viewer for the calibration rounds

Blocked by: none (reads only)

Why: the calibration grill (`calibration-method` Build notes) requires that the author approves each tuning round and sees a comparison table and four pictures (real vs simulated height map, overlaid histograms, dial sweep chart, shaded relief). The author asked whether the Python simulation runs in a tool or app, and wants to explore an interactive option (for example a Jupyter notebook, or a small local web page) where dials can be changed and the pictures and table update.

Question: what is the smallest free or open-source way to run `Tools/sim` interactively so the author can change dial values, re-run, and see the comparison table and pictures? Compare at least: (1) plain script plus saved PNG/SVG files (the current plan), (2) Jupyter notebook in VS Code, (3) a small local app (Streamlit or Marimo or similar). For each: install cost into `Tools/.venv`, licence, how a run time of seconds vs minutes behaves, whether it can keep the tuning/check separation (the viewer must never load check.json before final scoring), and how reproducible a shown result is (dial log). Recommend one.

Output: `Resources/Docs/Research/m03-terrain-modelling-2026-11-11--interactive-tuning-viewer.md`. Starts with a ~10-line plain summary and a comparison table; define terms in one clause; no C++.

## Test & pass requirements

1. **Summary.** Check: ~10 lines plain language and a comparison table of the options on 3+ attributes. Expected: present.
2. **Licences and installs checked.** Check: each option's licence and install size or command taken from its official page or package metadata, source cited. Expected: present; anything not checked marked `unverified`.
3. **Separation kept.** Check: each option says how check.json stays unreachable until final scoring. Expected: present.
4. **Recommendation.** Check: one option recommended with the reason, and what it leaves out. Expected: present. Nothing is installed or built by this card.

## Build notes

Research only; nothing installed or built. Doc: `Resources/Docs/Research/m03-terrain-modelling-2026-11-11--interactive-tuning-viewer.md`.

**Result:** recommend Marimo (with a Run button / form) for the calibration viewer; Streamlit is a fair close second; plain script stays the fallback. Reasons and what is left out are in the doc.

### What I did
- Read the card, calibration-method Build notes, the calibration-loop explainer and the python-sim card.
- Read PyPI JSON for streamlit, marimo, ipykernel, ipywidgets (plus panel, gradio, voila for wheel size only).
- Ran `pip install --dry-run --report` in `Tools/.venv` for each option (nothing installed; `pip list` unchanged) and took wheel sizes from Content-Length.
- Read licence files from the projects' GitHub repos, the VS Code Marketplace metadata and licence asset, and the official Streamlit, Marimo, VS Code, Jupyter and ipywidgets docs.

### Checks run
- Req 1 Summary: doc opens with a 10-bullet plain summary, a labelled Mermaid loop, and a comparison table of 4 options on 7 attributes. Outcome: present.
- Req 2 Licences and installs: licence and install size for each option, each with a URL (PyPI, GitHub LICENSE, Marketplace, dry-run). Outcome: present. Marked unverified: ipykernel LICENSE file text (PyPI metadata only), Panel/Gradio/Voila licences and full dependency sizes, unpacked sizes, stable version of the VS Code extension.
- Req 3 Separation: dedicated section plus a table row and per-option risk (kernel state and Run All; marimo reactive cells and autorun on startup; Streamlit full reruns). Mechanism: viewer takes no path to check.json, scoring is a separate command, optional text-guard test. Outcome: present.
- Req 4 Recommendation: one option (Marimo), reason, why not the others, and what it leaves out. Outcome: present. Nothing installed or built.

### Unverified / gaps
- Streamlit behaviour when a widget is changed mid-run, and background runs there: not stated in the docs pages I read.
- VS Code ipywidgets slider behaviour; Marimo progress display from a separate runner process; none of the tools was launched.
- Proposed `dial_log.jsonl` / `check_scores.jsonl` and the Run-button viewer are proposals for `python-sim` / `calibration-run`, not decided.
- Look and feel of any viewer is the author's call; this card stays `ready-to-test` until they rule on the recommendation.

## Author note (2026-11-18)

Closed by the author's instruction ("move it to complete"): the research is parked, not acted on. Priority is getting into Unreal sooner; this stage only proves prototypes, so no interactive viewer is built now. Plain scripts plus saved PNGs stay the plan. Revisit Marimo (the doc's recommendation) if tuning rounds become painful.
