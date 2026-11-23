# Handoff: M03 autopsy (why outcomes missed the brief and needed so much granular input)

The author asked for this on 2026-11-20 after relief part 10. In their words: "perform a complete autopsy on the current work of m03 and identify why the outcomes have not matched the brief and required so much granular input. I am really disappointed and frustrated with this experience."

This project is also a case study of building with AI, so this autopsy is a primary deliverable, not a formality. Be candid about the AI's failures. Don't defend them. Don't pad.

## Goal
Write one autopsy doc for the M03 work so far that answers:
1. **Outcome vs brief.** Where did M03's outcomes diverge from what the ProjectBrief, Scope, Plan and M03 cards asked for, and why? Separate how much of that was the AI's doing and how much came from the process or the brief itself.
2. **Granular input.** Why did the author have to give so much granular input, with so many questions, picture reviews and corrections? Count it, roughly: questions asked, rounds per sub-goal, sessions and parts.
3. **Root causes.** Name the recurring failure patterns. Give each one at least two concrete dated instances from the cards, explainers or transcripts.
4. **What to change.** Concrete changes to rules, process, CLAUDE.md, skills, hooks, memory and milestone design. Each traces to a root cause. Mark each one as a proposal; the author decides.

## Read first (in full; say "partial, lines X-Y" for anything you don't)
- `Resources/ProjectBrief.md`, `Resources/Docs/Scope.md`, `Resources/Docs/Plan.md`
- `Resources/Docs/Journal/PROCESS.md`: the Journal and Autopsy conventions. Follow its autopsy format and location. If it names none, write `Resources/Docs/Journal/m03-terrain-modelling-autopsy.md`.
- The M03 milestone card `Resources/Docs/Kanban/m03-terrain-modelling-2026-11-11.md` and every `m03-terrain-modelling-2026-11-11--*.md` sibling, especially `--procgen-relief--generator.md` (Build notes parts 1 to 10), `--procgen-relief.md`, `--direct-ridges.md`, the `--python-sim*` cards and `--calibration-*`.
- Earlier process reviews: `Resources/Docs/Explainers/m03-research-to-model-drift.md`, `m03-relief4-process-report.md`, `m03-relief5-process-report.md`, plus the other `Resources/Docs/Explainers/m03-*` files as needed.
- The memory feedback files in `C:\Users\minion\.claude\projects\D--Unreal-Projects-PGenAusLandscape\memory\`. Each one is a past correction from the author, so they are evidence.
- Session transcripts (JSONL): `C:\Users\minion\.claude\projects\D--Unreal-Projects-PGenAusLandscape\*.jsonl`. They are large, so don't read them whole.
  - Grep them for the author's own messages (`"type":"user"` lines that hold text, not tool results).
  - Use cheap subagents (haiku for extraction, with an explicit `model`) to pull a dated list of author messages per session, and to count AskUserQuestion calls.
  - The most recent is `e0a6b22f-4729-4b5f-861f-52ca3c089c74.jsonl` (relief part 10).

## One known case (relief part 10, 2026-11-20), already admitted
The author described C3's crest early in the session: a low-frequency sine along a bearing, each peak a different amplitude, layered with constant bump noise. The AI did not build that. Instead it:
- kept patching the Perlin-noise wander, adding an envelope and a bump layer;
- calibrated the dials to the median of 400 random draws rather than to Seed 42's own line, so Seed 42's shape barely changed;
- asked the author many fine-grained questions about measures, bands and options;
- reported "within 7 %" while the picture showed no visible change.

When the author's own model was finally built, with dials read straight off C3, Seed 42 fitted within 10 % on the first try. The memory `feedback_build-the-described-model.md` records this. Check whether the same pattern shows up earlier in M03, for example in the research-to-model drift and in the dial loops.

## Hypotheses to test, not to assume
- Too many process rules (gates, bands, draws, held-out windows, no-fudge, ask-don't-guess) turned simple matching tasks into measurement projects.
- "Ask, don't guess" was applied to granular tuning, not just to design forks, and pushed decisions back onto the author.
- Measures stood in for the picture: the gates passed while the shape still looked wrong to the author.
- Context loss across many sessions and compactions caused re-derivation and drift.
- The milestone was too large, or its acceptance criteria too vague, so "done" kept moving.
- The AI optimised what was easy to measure rather than what the author said.

For each one, confirm it with evidence or reject it.

## Rules for this session
- Write for the author (see CLAUDE.md):
  - start with a plain-language summary of about 10 lines;
  - lead with a picture, such as a timeline of M03 sessions and parts, or a cause-and-effect chain from root causes to symptoms (Mermaid is fine);
  - keep the detail tight;
  - define terms on first use.
- Read-only on code, assets and card `status:`. Change no generator, test or schema. No commits.
- Don't open `Tools/data/**/check.json` or calibration windows A, C2, C4, C5 or C6. This is a standing rule.
- Don't touch working-tree changes you didn't make. Write only the autopsy doc, plus Mermaid or SVG files for its pictures.
- Make no recommendation the author must act on without marking it as a proposal.
- Announce anything that will take over about a minute.
- End with the check you ran: what you read in full and what you only sampled, and claims marked `unverified`.

## Done when
The autopsy doc exists, answers questions 1 to 4 with dated evidence, and its summary tells the author plainly why this went badly and what would make the next milestone different.
